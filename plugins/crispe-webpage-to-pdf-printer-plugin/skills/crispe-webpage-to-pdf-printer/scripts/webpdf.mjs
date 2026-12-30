#!/usr/bin/env node
import { readFile, writeFile, mkdir } from 'node:fs/promises';
import { resolve, dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
import { parseArgs } from 'node:util';
import { captureImageCandidates, layoutImages } from './images.mjs';
import { decodeQRImages, targetLevel, toHex } from './qr.mjs';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const require = createRequire(import.meta.url);
const help = `webpdf — full article to reader-style PDF

Usage: sh scripts/webpdf.sh URL -o article.pdf [options]
       sh scripts/webpdf.sh --setup

  -o, --output PATH    Output PDF (default: article.pdf)
  --selector CSS      Explicit article container (bypass Readability)
  --css PATH          User CSS; author page colors take precedence
  --ready CSS         Wait for a visible content element
  --wait SECONDS      Extra load time (default: 2)
  --timeout SECONDS   Navigation/content timeout (default: 60)
  --paper A4|Letter   Paper size (default: A4)
  --html PATH         Also save the self-contained reader HTML
  --report PATH       JSON extraction, color, assets and font diagnostics
  --compare           Report Readability vs Trafilatura if trafilatura is installed
  -h, --help          Show help

Accepts http(s) and file URLs. Requires Node >=22 and --setup once.
Fonts: Iosevka Aile / Iosevka Etoile / IosevkaAlexJiang + Noto CJK fallbacks.
Colors: page author CSS > user CSS > bundled default, per property.
`;

export function options(args) {
  const { values, positionals } = parseArgs({ args, allowPositionals: true, options: {
    output: { type: 'string', short: 'o', default: 'article.pdf' },
    selector: { type: 'string' }, css: { type: 'string' }, ready: { type: 'string' },
    wait: { type: 'string', default: '2' }, timeout: { type: 'string', default: '60' },
    paper: { type: 'string', default: 'A4' }, html: { type: 'string' }, report: { type: 'string' },
    compare: { type: 'boolean' }, help: { type: 'boolean', short: 'h' }
  } });
  if (values.help) return { help: true };
  if (positionals.length !== 1) throw new Error('Provide exactly one URL. See --help.');
  const url = new URL(positionals[0]);
  if (!['https:', 'http:', 'file:'].includes(url.protocol)) throw new Error('Only http(s) and file URLs are supported.');
  for (const name of ['wait', 'timeout']) {
    values[name] = Number(values[name]);
    if (!Number.isFinite(values[name]) || values[name] < 0 || (name === 'timeout' && values[name] === 0)) {
      throw new Error(`--${name} must be ${name === 'timeout' ? 'positive' : 'nonnegative'} seconds.`);
    }
  }
  if (!['A4', 'Letter'].includes(values.paper)) throw new Error('--paper must be A4 or Letter.');
  return { ...values, url: url.href };
}

const colors = ['color', 'background-color', 'border-top-color', 'border-right-color',
  'border-bottom-color', 'border-left-color', 'text-decoration-color', 'fill', 'stroke'];

// Chrome's matched-styles API supplies CSS origin and inherited author declarations,
// unlike getComputedStyle alone. It also handles loaded cross-origin stylesheets.
export function declared(style, property) {
  return (style?.cssProperties ?? []).some(p => !p.disabled && p.parsedOk !== false &&
    (p.name === property || (property === 'background-color' && p.name === 'background') ||
      (property.startsWith('border-') && property.endsWith('-color') &&
        ['border', 'border-color', property.replace('-color', '')].includes(p.name)) ||
      (property === 'text-decoration-color' && p.name === 'text-decoration')));
}

export function authorDeclared(matched, property) {
  const own = layer => declared(layer.inlineStyle, property) || declared(layer.attributesStyle, property) ||
    (layer.matchedCSSRules ?? []).some(({ rule }) => rule.origin !== 'user-agent' && declared(rule.style, property));
  if (own(matched)) return true;
  // A UA declaration on this element (e.g. blue a:any-link) prevents inherited
  // author color from being the effective value. Do not promote that UA value.
  if ((matched.matchedCSSRules ?? []).some(({ rule }) => rule.origin === 'user-agent' && declared(rule.style, property))) return false;
  return (['color', 'fill', 'stroke'].includes(property) &&
    (matched.inherited ?? []).some(own));
}

async function save(path, content) {
  await mkdir(dirname(resolve(path)), { recursive: true });
  await writeFile(resolve(path), content);
}

function allNodes(node, map = new Map()) {
  const attrs = node.attributes ?? [];
  const at = attrs.indexOf('data-webpdf-id');
  if (at >= 0) map.set(attrs[at + 1], node.nodeId);
  for (const child of node.children ?? []) allNodes(child, map);
  return map;
}

async function main(opts) {
  let chromium;
  try { ({ chromium } = await import('playwright')); }
  catch { throw new Error('Dependencies missing. Run: sh scripts/webpdf.sh --setup'); }
  const browser = await chromium.launch({ headless: true });
  const report = { source: opts.url, extractor: '', warnings: [], colors: {}, assets: {}, fonts: [] };
  try {
    const context = await browser.newContext({ viewport: { width: 1280, height: 900 } });
    const page = await context.newPage();
    const response = await page.goto(opts.url, { waitUntil: 'domcontentloaded', timeout: opts.timeout * 1000 });
    if (response && !response.ok()) throw new Error(`HTTP ${response.status()} loading ${opts.url}`);
    if (opts.ready) await page.locator(opts.ready).first().waitFor({ state: 'visible', timeout: opts.timeout * 1000 });
    await page.waitForTimeout(opts.wait * 1000);
    // Bounded scroll activates ordinary lazy-loaded article images, not infinite crawling.
    await page.evaluate(async () => {
      const height = Math.min(document.documentElement.scrollHeight, 60000);
      for (let y = 0; y < height; y += 800) {
        window.scrollTo(0, y);
        await new Promise(r => setTimeout(r, 60));
      }
      window.scrollTo(0, 0);
      document.querySelectorAll('img').forEach(img => { img.loading = 'eager'; });
    });
    await page.waitForTimeout(400);
    const raw = await page.content();
    await page.evaluate(captureImageCandidates);
    await page.addScriptTag({ path: require.resolve('@mozilla/readability/Readability.js') });
    const extraction = await page.evaluate(({ selector }) => {
      let i = 0;
      // Decorative inline icons (small rendered box, or currentColor glyph without size) are not content.
      document.querySelectorAll('svg').forEach(svg => {
        if (svg.closest('figure, picture')) return;
        const box = svg.getBoundingClientRect();
        const textLevel = svg.closest('a, span, b, strong, em, i, li, p, h1, h2, h3, h4, h5, h6');
        const unsized = !svg.hasAttribute('width') && !svg.hasAttribute('height') && svg.getAttribute('fill') === 'currentColor';
        if (textLevel && ((box.width > 0 && box.height > 0 && box.width <= 48 && box.height <= 48) || unsized)) svg.setAttribute('data-webpdf-icon', '');
      });
      document.querySelectorAll('*').forEach(el => el.setAttribute('data-webpdf-id', String(++i)));
      const h1 = document.querySelector('#firstHeading, h1');
      const cleanTitle = h1?.cloneNode(true);
      cleanTitle?.querySelectorAll('.mw-editsection, a[href*="action=edit"]').forEach(el => el.remove());
      const pageTitle = cleanTitle?.textContent.trim();
      const published = document.querySelector('time[datetime]')?.getAttribute('datetime') ||
        document.querySelector('meta[property="article:published_time"]')?.content ||
        document.body.innerText.match(/Published\s+([A-Z][a-z]+\s+\d{1,2},\s+\d{4})/)?.[1];
      const clone = document.cloneNode(true);
      clone.querySelectorAll('nav, [role="navigation"], script, form, .mw-editsection, .navbox, .vertical-navbox, .catlinks, .related-posts, .related-articles, #comments, .comments, .newsletter, .subscription').forEach(el => el.remove());
      if (/(^|\.)wikipedia\.org$/.test(location.hostname)) {
        clone.querySelectorAll('.ambox, .sistersitebox, .sister-project, .portal, .portalbox, .metadata, .dablink, .hatnote, .mw-disambig, .mw-editsection, .error').forEach(el => el.remove());
      }
      let selected = selector;
      let engine = 'readability';
      if (!selected && /(^|\.)wikipedia\.org$/.test(location.hostname)) {
        selected = '#mw-content-text .mw-parser-output'; engine = 'wikipedia-container';
      }
      let article;
      if (selected) {
        const element = clone.querySelector(selected);
        if (!element) throw new Error(`Article selector not found: ${selected}`);
        article = { title: pageTitle || document.title, content: element.outerHTML,
          textContent: element.textContent, byline: null, publishedTime: null };
        if (selector) engine = 'selector';
      } else {
        article = new Readability(clone, { charThreshold: 100, keepClasses: true }).parse();
      }
      if (!article || !article.textContent?.trim()) throw new Error('No article extracted. Try --selector.');
      if (pageTitle) article.title = pageTitle;
      if (!article.publishedTime && published) article.publishedTime = published;
      const authors = [...document.querySelectorAll('.blog-author-name-item')].map(el => el.innerText.trim()).filter(Boolean);
      const dateNode = document.querySelector('.blog-post-date, .blog-date');
      if (authors.length) article.byline = authors.join(', ');
      if (dateNode?.innerText.trim()) article.publishedTime = dateNode.innerText.trim();
      // Some CMS wrappers concatenate author/date/read-time in their byline.
      if (article.byline) article.byline = article.byline
        .replace(/([a-z])(?=(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d)/g, '$1 · ')
        .replace(/(\d{4})(\d+min)$/, '$1 · $2');
      const takeaways = clone.querySelector('.text-rich-text-v2-key-takeaways');
      if (takeaways && !article.content.includes(takeaways.innerHTML)) {
        article.content = `<section><h2>Key Takeaways</h2>${takeaways.outerHTML}</section>` + article.content;
        article.textContent = takeaways.textContent + '\n' + article.textContent;
      }
      const box = document.createElement('div'); box.innerHTML = article.content;
      // Avoid repeating the title supplied in our generated reader header.
      const firstHeading = box.querySelector('h1');
      if (firstHeading?.textContent.trim() === article.title?.trim()) firstHeading.remove();
      article.content = box.innerHTML;
      const ids = [...new Set([...box.querySelectorAll('[data-webpdf-id]')].map(el => el.dataset.webpdfId))];
      const ancestors = [];
      // Added summaries may live outside the article. Locate the longest paragraph
      // so their panel background is not mistaken for the article paper background.
      const paragraphs = [...box.querySelectorAll('p[data-webpdf-id]')].sort((a, b) => b.textContent.length - a.textContent.length);
      const contentId = paragraphs[0]?.dataset.webpdfId || ids[0];
      let ancestor = document.querySelector(selected || `[data-webpdf-id="${contentId}"]`) || document.body;
      while (ancestor) { ancestors.push(ancestor.dataset.webpdfId); ancestor = ancestor.parentElement; }
      return { article, ids, ancestors, engine, titleId: h1?.dataset.webpdfId,
        source: location.href, lang: document.documentElement.lang || 'en' };
    }, { selector: opts.selector });
    report.source = extraction.source;
    report.extractor = extraction.engine;
    report.title = extraction.article.title;
    report.characters = extraction.article.textContent.trim().length;
    const cdp = await context.newCDPSession(page);
    await cdp.send('DOM.enable'); await cdp.send('CSS.enable');
    const { root: dom } = await cdp.send('DOM.getDocument', { depth: -1 });
    const nodes = allNodes(dom);
    const palette = {};
    const wanted = [...new Set([...extraction.ids, ...extraction.ancestors, extraction.titleId].filter(Boolean))];
    for (let offset = 0; offset < wanted.length; offset += 16) {
      await Promise.all(wanted.slice(offset, offset + 16).map(async id => {
        const nodeId = nodes.get(id);
        if (!nodeId) return;
        const [matched, computed] = await Promise.all([
          cdp.send('CSS.getMatchedStylesForNode', { nodeId }),
          cdp.send('CSS.getComputedStyleForNode', { nodeId })
        ]);
        const css = Object.fromEntries(computed.computedStyle.map(p => [p.name, p.value]));
        palette[id] = Object.fromEntries(colors.filter(prop => authorDeclared(matched, prop)).map(prop => [prop, css[prop]]));
      }));
    }
    const paper = extraction.ancestors.map(id => palette[id]?.['background-color'])
      .find(value => value && !['transparent', 'rgba(0, 0, 0, 0)'].includes(value));
    report.colors = { mechanism: 'Chromium CDP matched author rules + computed values',
      coloredNodes: Object.values(palette).filter(v => Object.keys(v).length).length,
      paperBackground: paper ?? 'user/default', priority: ['page-author', 'user', 'default'] };
    if (opts.compare) {
      const { spawnSync } = await import('node:child_process');
      const result = spawnSync('python3', ['-c',
        'import sys,json,trafilatura; print(json.dumps(trafilatura.extract(sys.stdin.read(),output_format="json",with_metadata=True,include_images=True,include_tables=True,include_links=True,include_formatting=True,include_comments=False)))'],
      { input: raw, encoding: 'utf8', maxBuffer: 16 * 1024 * 1024 });
      report.comparison = { readability: { characters: report.characters, extractor: report.extractor },
        trafilatura: result.status === 0 ? JSON.parse(result.stdout) : { unavailable: true, message: result.stderr?.trim() || 'python3/trafilatura not available' } };
    }
    await page.addScriptTag({ path: join(dirname(require.resolve('dompurify')), 'purify.min.js') });
    const cleaned = await page.evaluate(({ extraction, palette, paper }) => {
      const article = extraction.article;
      const box = document.createElement('div'); box.innerHTML = article.content;
      // Links split into hidden (transparent) and visible parts: keep the visible text only.
      box.querySelectorAll('a .invisible, a .ellipsis:empty').forEach(el => el.remove());
      box.querySelectorAll('svg[data-webpdf-icon]').forEach(el => el.remove());
      box.querySelectorAll('*').forEach(el => {
        // Remove original layout and executable HTML, but transfer only author colors.
        const id = el.getAttribute('data-webpdf-id');
        el.removeAttribute('style');
        for (const attr of ['width', 'height', 'hidden']) el.removeAttribute(attr);
        for (const [name, value] of Object.entries(palette[id] || {})) el.style.setProperty(name, value, 'important');
        if (el.tagName === 'A' && el.hasAttribute('href')) el.setAttribute('href', new URL(el.getAttribute('href'), extraction.source).href);
        el.removeAttribute('data-webpdf-id');
      });
      box.querySelectorAll('iframe, video, audio, button, input, source').forEach(el => el.remove());
      const safe = DOMPurify.sanitize(box.innerHTML, { ADD_TAGS: ['math'], FORBID_TAGS: ['style', 'script', 'form'], FORBID_ATTR: ['srcset'] });
      const escape = text => { const el = document.createElement('span'); el.textContent = text || ''; return el.innerHTML; };
      const titleColor = palette[extraction.titleId]?.color;
      const bodyColor = extraction.ancestors.map(id => palette[id]?.color).find(Boolean);
      const titleStyle = titleColor ? ` style="color:${titleColor} !important"` : '';
      const bodyStyle = [paper ? `background-color:${paper} !important` : '', bodyColor ? `color:${bodyColor} !important` : ''].filter(Boolean).join(';');
      return { body: `<main><header><h1${titleStyle}>${escape(article.title)}</h1><div class="webpdf-meta">${[article.byline, article.publishedTime].filter(Boolean).map(escape).join(' · ')}${/^file:/i.test(extraction.source) ? '' : `<br><a href="${escape(extraction.source)}">${escape(extraction.source)}</a>`}</div></header><article>${safe}</article></main>`, bodyStyle };
    }, { extraction, palette, paper });
    const css = await readFile(join(root, 'assets/reader.css'), 'utf8');
    const userCSS = opts.css ? await readFile(resolve(opts.css), 'utf8') : '';
    const escapeAttr = s => s.replaceAll('&', '&amp;').replaceAll('"', '&quot;').replaceAll('<', '&lt;');
    const escapeStyle = s => s.replace(/<\/style/gi, '<\\/style');
    const fontCSS = css.slice(css.indexOf('/* Font contract'));
    let html = `<!doctype html><html lang="${escapeAttr(extraction.lang)}"${paper ? ` style="background-color:${escapeAttr(paper)} !important"` : ''}><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="script-src 'none'; object-src 'none'; base-uri 'none'"><title>${escapeAttr(report.title)}</title><style>${css}</style><style>${escapeStyle(userCSS)}</style><style>${fontCSS}</style></head><body style="${escapeAttr(cleaned.bodyStyle)}">${cleaned.body}</body></html>`;
    // New inert page: no source JS, forms or original layout styles.
    const reader = await context.newPage();
    await reader.setContent(html, { waitUntil: 'load', timeout: opts.timeout * 1000 });
    // Embed article images to make the optional HTML portable; reuse same session.
    const images = await reader.locator('article img').evaluateAll(els => els.map(el => ({
      src: el.src, candidates: JSON.parse(el.dataset.webpdfCandidates || '[]')
    })));
    const embedded = {};
    const missing = [];
    const sourceChoices = [];
    const cache = new Map();
    const loadImage = async url => {
      if (cache.has(url)) return cache.get(url);
      const promise = (async () => {
        if (url.startsWith('data:')) return url;
        let bytes, mime;
        if (url.startsWith('file:')) {
          bytes = await readFile(fileURLToPath(url));
          const ext = new URL(url).pathname.split('.').pop().toLowerCase();
          mime = ({ svg: 'image/svg+xml', jpg: 'image/jpeg', jpeg: 'image/jpeg', png: 'image/png', gif: 'image/gif', webp: 'image/webp', avif: 'image/avif' })[ext];
        } else {
          const res = await context.request.get(url, { timeout: opts.timeout * 1000, headers: { referer: extraction.source } });
          if (!res.ok()) throw new Error(`HTTP ${res.status()}`);
          mime = res.headers()['content-type']?.split(';')[0]; bytes = await res.body();
        }
        if (!mime?.startsWith('image/')) throw new Error('Not an image response');
        const data = `data:${mime};base64,${bytes.toString('base64')}`;
        await reader.evaluate(async data => { const image = new Image(); image.src = data; await image.decode(); }, data);
        return data;
      })();
      cache.set(url, promise);
      return promise;
    };
    for (const [index, image] of images.entries()) {
      const attempts = [];
      let chosen;
      for (const url of [...new Set([...image.candidates, image.src])]) {
      try {
          embedded[index] = await loadImage(url); chosen = url; break;
        } catch (err) { attempts.push({ url, error: err.message }); }
      }
      if (!chosen) missing.push({ index, src: image.src, attempts });
      sourceChoices.push({ index, displayedSource: image.src, chosenSource: chosen, fallbackAttempts: attempts });
    }
    await reader.locator('article img').evaluateAll((els, embedded) => els.forEach((el, index) => {
      if (embedded[index]) el.src = embedded[index];
      el.removeAttribute('data-webpdf-candidates');
    }), embedded);
    // QR images: decode, re-render with reader colors at the mapped level, print decoded text below.
    const qrReport = [];
    {
      const QRCode = require('qrcode');
      await page.addScriptTag({ path: require.resolve('jsqr') });
      const uris = images.map((_, index) => embedded[index] || '');
      const decoded = await page.evaluate(decodeQRImages, uris);
      const theme = await reader.evaluate(() => {
        const heading = document.querySelector('h1') || document.body;
        const solid = value => value && !/^(transparent|rgba\(0, 0, 0, 0\))$/.test(value);
        const paper = [document.querySelector('article'), document.body, document.documentElement]
          .map(el => el && getComputedStyle(el).backgroundColor).find(solid);
        return { dark: getComputedStyle(heading).color, light: paper || 'rgb(255, 255, 255)' };
      });
      const replacements = [];
      for (const [index, item] of decoded.entries()) {
        if (!item) continue;
        const entry = { index, text: item.text, version: item.version, detectedLevel: item.level };
        qrReport.push(entry);
        if (!item.level) { entry.rendered = false; entry.note = 'Error-correction level unreadable; original image kept.'; report.warnings.push(`QR image ${index}: level not detected, original kept.`); continue; }
        entry.renderedLevel = targetLevel(item.level);
        const svg = await QRCode.toString(item.text, { type: 'svg', errorCorrectionLevel: entry.renderedLevel,
          margin: 2, width: Math.max(item.width, 1), color: { dark: toHex(theme.dark), light: toHex(theme.light) } });
        entry.rendered = true; entry.colors = theme;
        replacements.push({ index, text: item.text, src: `data:image/svg+xml;base64,${Buffer.from(svg).toString('base64')}` });
      }
      await reader.locator('article img').evaluateAll((els, replacements) => replacements.forEach(({ index, text, src }) => {
        const img = els[index]; img.src = src; img.alt = `QR code: ${text}`;
        const block = img.closest('figure') || img.closest('p') || img;
        const next = block.nextElementSibling;
        if (next && next.textContent.includes(text)) return; // decoded text already follows the image
        const line = document.createElement('p'); line.className = 'webpdf-qr-text';
        if (/^https?:\/\//i.test(text)) { const a = document.createElement('a'); a.href = text; a.textContent = text; line.append(a); }
        else line.textContent = text;
        block.after(line);
      }), replacements);
    }
    await reader.evaluate(async () => {
      await document.fonts.ready;
      await Promise.all([...document.images].map(img => img.decode().catch(() => {})));
    });
    report.assets = await reader.locator('img').evaluateAll(els => ({ total: els.length,
      loaded: els.filter(img => img.complete && img.naturalWidth > 0).length }));
    report.assets.qr = qrReport;
    report.assets.failedFetches = missing;
    report.assets.sources = sourceChoices;
    report.assets.layout = await layoutImages(reader, opts.paper);
    if (report.assets.loaded !== report.assets.total) report.warnings.push('Some article images failed to load; see assets.');
    const fontSession = await context.newCDPSession(reader);
    await fontSession.send('DOM.enable'); await fontSession.send('CSS.enable');
    const { root: readerDOM } = await fontSession.send('DOM.getDocument');
    for (const selector of ['h1', 'article p', 'article h2', 'pre code']) {
      const { nodeId } = await fontSession.send('DOM.querySelector', { nodeId: readerDOM.nodeId, selector });
      if (!nodeId) continue;
      const { fonts } = await fontSession.send('CSS.getPlatformFontsForNode', { nodeId });
      report.fonts.push({ selector, fonts });
    }
    const requested = ['Iosevka Aile', 'Iosevka Etoile', 'IosevkaAlexJiang', 'Noto Sans CJK SC', 'Noto Serif CJK SC', 'Noto Sans Mono CJK SC'];
    report.fontAvailability = {};
    for (let index = 0; index < requested.length; index++) {
      const name = requested[index];
      await reader.evaluate(async ({ name, index }) => {
        const span = document.createElement('span'); span.id = `webpdf-font-probe-${index}`;
        span.style.cssText = `position:absolute;left:-10000px;font-family:"${name}",monospace !important`;
        span.textContent = 'iiiWWW中文安息日'; document.body.append(span);
        await document.fonts.ready;
        span.getBoundingClientRect();
        await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
      }, { name, index });
      const { nodeId } = await fontSession.send('DOM.querySelector', { nodeId: readerDOM.nodeId, selector: `#webpdf-font-probe-${index}` });
      const { fonts } = await fontSession.send('CSS.getPlatformFontsForNode', { nodeId });
      report.fontAvailability[name] = fonts.some(font => font.familyName === name);
    }
    await reader.evaluate(() => document.querySelectorAll('[id^="webpdf-font-probe-"]').forEach(el => el.remove()));
    const absent = requested.filter(name => !report.fontAvailability[name]);
    if (absent.length) report.warnings.push(`Requested fonts unavailable: ${absent.join(', ')}. CSS fallback applies.`);
    await reader.emulateMedia({ media: 'print' });
    await mkdir(dirname(resolve(opts.output)), { recursive: true });
    await reader.pdf({ path: resolve(opts.output), format: opts.paper, printBackground: true,
      margin: { top: '15mm', bottom: '15mm', left: '14mm', right: '14mm' } });
    if (opts.html) {
      html = await reader.content();
      await save(opts.html, html);
    }
    report.output = resolve(opts.output);
    if (opts.report) await save(opts.report, JSON.stringify(report, null, 2) + '\n');
    console.log(JSON.stringify(report, null, 2));
  } finally { await browser.close(); }
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  try {
    const opts = options(process.argv.slice(2));
    if (opts.help) console.log(help);
    else await main(opts);
  } catch (err) { console.error(`webpdf: ${err.message}`); process.exitCode = 1; }
}
