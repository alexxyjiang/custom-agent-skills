// Pure geometry, shared by browser layout and tests. Sizes use CSS pixels (96/in).
export function imageSize(width, height, pageWidth, pageHeight) {
  if (![width, height, pageWidth, pageHeight].every(n => Number.isFinite(n) && n > 0)) {
    throw new Error('Image and printable-page dimensions must be positive.');
  }
  const minWidth = pageWidth / 2;
  let scale = 1;
  if (width < minWidth || width > pageWidth || height > pageHeight) {
    scale = Math.max(minWidth / width, Math.min(1, pageWidth / width, pageHeight / height));
  }
  const result = { width: width * scale, height: height * scale, scale };
  result.slices = Math.max(1, Math.ceil((result.height - 0.00001) / pageHeight));
  return result;
}

// Executed in the source page before Readability removes links/responsive markup.
export function captureImageCandidates() {
  const isImageURL = url => /\.(?:avif|gif|jpe?g|png|svg|webp|bmp|tiff?)(?:$|[?#])/i.test(url);
  document.querySelectorAll('img').forEach(img => {
    const candidates = [];
    const add = value => {
      if (!value) return;
      try {
        const url = new URL(value, document.baseURI);
        if (['http:', 'https:', 'file:', 'data:'].includes(url.protocol) && !candidates.includes(url.href)) candidates.push(url.href);
      } catch { /* Invalid metadata is not an image URL. */ }
    };
    const link = img.closest('a[href]');
    if (link && isImageURL(link.href) && !/\/wiki\/File:/i.test(link.href)) add(link.href);
    for (const attr of ['data-original', 'data-orig-file', 'data-full-url', 'data-full', 'data-zoom-image', 'data-large-file']) add(img.getAttribute(attr));
    const src = img.currentSrc || img.src;
    // Wikimedia original: /.../thumb/a/ab/File.jpg/240px-File.jpg → /.../a/ab/File.jpg
    try {
      const url = new URL(src);
      if (['upload.wikimedia.org', 'thumb.wikimedia.org'].includes(url.hostname) && url.pathname.includes('/thumb/')) {
        url.hostname = 'upload.wikimedia.org';
        url.pathname = url.pathname.replace('/thumb/', '/').replace(/\/[^/]+$/, '');
        add(url.href);
      }
    } catch { /* Keep ordinary candidates below. */ }
    const responsive = [];
    for (const el of [img, ...img.closest('picture')?.querySelectorAll('source') || []]) {
      for (const attr of ['srcset', 'data-srcset']) {
        const value = el.getAttribute(attr);
        if (!value || value.includes('data:')) continue;
        for (const entry of value.split(',')) {
          const [url, descriptor] = entry.trim().split(/\s+/);
          responsive.push({ url, size: parseFloat(descriptor) || 1 });
        }
      }
    }
    responsive.sort((a, b) => b.size - a.size).forEach(item => add(item.url));
    add(img.getAttribute('data-src')); add(img.src); add(src);
    img.dataset.webpdfCandidates = JSON.stringify(candidates);
    img.src = src;
    img.removeAttribute('srcset'); img.removeAttribute('sizes');
  });
}

// Executed after embedding/decoding images. Tall images are actual clipped slices:
// browsers otherwise shrink replaced elements to one printed page or cut them off.
export async function layoutImages(page, paper) {
  const [widthMm, heightMm] = paper === 'Letter' ? [215.9, 279.4] : [210, 297];
  const printable = { width: (widthMm - 28) * 96 / 25.4, height: (heightMm - 30) * 96 / 25.4 - 1 };
  await page.emulateMedia({ media: 'print' });
  await page.setViewportSize({ width: Math.ceil(printable.width), height: Math.ceil(printable.height) });
  const sizes = await page.locator('article img').evaluateAll(imgs => imgs.map(img => ({ width: img.naturalWidth, height: img.naturalHeight })));
  const plans = sizes.map(size => size.width && size.height ? imageSize(size.width, size.height, printable.width, printable.height) : null);
  return page.evaluate(({ printable, plans }) => {
    const result = [];
    [...document.querySelectorAll('article img')].forEach((img, index) => {
      const plan = plans[index];
      if (!plan) return;
      // Remove ancestor layout constraints; source colors are retained separately.
      let ancestor = img.parentElement;
      while (ancestor && ancestor.tagName !== 'ARTICLE') {
        for (const [name, value] of Object.entries({ 'max-width': 'none', 'max-height': 'none', height: 'auto', 'overflow': 'visible' })) ancestor.style.setProperty(name, value, 'important');
        if (plan.slices > 1) ancestor.style.setProperty('break-inside', 'auto', 'important');
        ancestor = ancestor.parentElement;
      }
      const sourceWidth = img.naturalWidth, sourceHeight = img.naturalHeight;
      const applySize = node => {
        for (const [name, value] of Object.entries({ width: `${plan.width}px`, height: `${plan.height}px`,
          'min-width': `${plan.width}px`, 'max-width': 'none', 'max-height': 'none',
          display: 'block', 'margin-left': 'auto', 'margin-right': 'auto', 'object-fit': 'fill' })) node.style.setProperty(name, value, 'important');
      };
      applySize(img);
      if (plan.slices > 1) {
        const group = document.createElement('span'); group.className = 'webpdf-image-pages';
        group.setAttribute('role', 'group'); group.setAttribute('aria-label', img.alt || 'Article image');
        for (let part = 0; part < plan.slices; part++) {
          const slice = document.createElement('span'); slice.className = 'webpdf-image-slice';
          const offset = part * printable.height;
          slice.style.cssText = `display:block!important;position:relative!important;overflow:hidden!important;width:${plan.width}px!important;height:${Math.min(printable.height, plan.height - offset)}px!important;margin:0 auto!important;break-inside:avoid!important;${part ? 'break-before:page!important;' : ''}`;
          const copy = img.cloneNode(true); copy.removeAttribute('id');
          copy.style.setProperty('position', 'absolute', 'important');
          copy.style.setProperty('top', `${-offset}px`, 'important');
          copy.style.setProperty('left', '0', 'important');
          copy.style.setProperty('margin', '0', 'important');
          copy.style.setProperty('break-inside', 'auto', 'important');
          if (part > 0) { copy.alt = ''; copy.setAttribute('aria-hidden', 'true'); }
          slice.append(copy); group.append(slice);
        }
        img.replaceWith(group);
      }
      result.push({ index, naturalWidth: sourceWidth, naturalHeight: sourceHeight,
        ...plan, minimumWidth: printable.width / 2, pageHeight: printable.height });
    });
    return { printable, images: result };
  }, { printable, plans });
}
