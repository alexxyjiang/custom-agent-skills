// QR handling / 二维码处理: decode an article QR image, detect its error-correction
// level, and re-render it with the reader's colors using the level mapping below.
// 解码正文二维码、检测纠错级别，并按下方映射用阅读器配色重新生成。

// Source level -> rendered level / 原级别 -> 重排级别 (L is raised to M).
export const LEVEL_MAP = { L: 'M', M: 'M', Q: 'Q', H: 'H' };
export const targetLevel = level => LEVEL_MAP[level];

// "rgb(r, g, b)" / "rgba(r, g, b, a)" / "#rrggbb" -> "#rrggbbaa" accepted by qrcode.
export function toHex(color) {
  const hex = n => Math.max(0, Math.min(255, Math.round(n))).toString(16).padStart(2, '0');
  const m = String(color).match(/rgba?\(\s*([\d.]+)[,\s]+([\d.]+)[,\s]+([\d.]+)(?:[,\s/]+([\d.]+%?))?\s*\)/i);
  if (m) {
    const alpha = m[4] === undefined ? 1 : m[4].endsWith('%') ? parseFloat(m[4]) / 100 : parseFloat(m[4]);
    return `#${hex(m[1])}${hex(m[2])}${hex(m[3])}${hex(alpha * 255)}`;
  }
  return /^#[0-9a-f]{6}([0-9a-f]{2})?$/i.test(color) ? color : '#000000ff';
}

// Self-contained: runs in a browser page (via page.evaluate) after jsQR is injected.
// Returns, per data URI, null (no QR found) or { text, version, level, width, height }.
export async function decodeQRImages(uris) {
  const FORMAT_EC = { 1: 'L', 0: 'M', 3: 'Q', 2: 'H' }; // 2-bit field in format info
  const bchFormat = data => {
    let rem = data << 10;
    for (let bit = 14; bit >= 10; bit--) if (rem & (1 << bit)) rem ^= 0x537 << (bit - 10);
    return ((data << 10) | rem) ^ 0x5412;
  };
  const popcount = n => { let c = 0; for (; n; n &= n - 1) c++; return c; };
  const load = uri => new Promise(resolve => {
    const image = new Image(); image.onload = () => resolve(image); image.onerror = () => resolve(null); image.src = uri;
  });
  return Promise.all(uris.map(async uri => {
    if (!uri) return null;
    const image = await load(uri);
    if (!image || !image.naturalWidth) return null;
    // Rasterize at a decodable size; tiny images are upscaled, huge ones capped.
    const scale = Math.min(Math.max(1, 480 / Math.max(image.naturalWidth, image.naturalHeight)), 3000 / Math.max(image.naturalWidth, image.naturalHeight));
    const w = Math.round(image.naturalWidth * scale), h = Math.round(image.naturalHeight * scale);
    const canvas = document.createElement('canvas'); canvas.width = w; canvas.height = h;
    const ctx = canvas.getContext('2d', { willReadFrequently: true });
    ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, w, h);
    ctx.imageSmoothingEnabled = false; ctx.drawImage(image, 0, 0, w, h);
    const { data } = ctx.getImageData(0, 0, w, h);
    const code = window.jsQR(data, w, h, { inversionAttempts: 'attemptBoth' });
    if (!code || !code.data) return null;
    const result = { text: code.data, version: code.version, level: null, width: image.naturalWidth, height: image.naturalHeight };
    // Read the 15-bit format information from the sampled module grid.
    const dim = 17 + 4 * code.version;
    const { topLeftCorner: tl, topRightCorner: tr, bottomLeftCorner: bl } = code.location;
    const gray = (x, y) => {
      const px = Math.min(w - 1, Math.max(0, Math.round(x))), py = Math.min(h - 1, Math.max(0, Math.round(y)));
      const i = (py * w + px) * 4; return 0.299 * data[i] + 0.587 * data[i + 1] + 0.114 * data[i + 2];
    };
    const sample = (col, row) => {
      const u = (col + 0.5) / dim, v = (row + 0.5) / dim;
      return gray(tl.x + u * (tr.x - tl.x) + v * (bl.x - tl.x), tl.y + u * (tr.y - tl.y) + v * (bl.y - tl.y));
    };
    // Finder patterns: center (3,3) and outer ring are one polarity, ring (1,1) the other.
    const centers = [sample(3, 3), sample(dim - 4, 3), sample(3, dim - 4)];
    const rings = [sample(1, 1), sample(dim - 2, 1), sample(1, dim - 2)];
    const mean = values => values.reduce((a, b) => a + b, 0) / values.length;
    const threshold = (mean(centers) + mean(rings)) / 2, inverted = mean(centers) > threshold;
    const bit = (col, row) => (sample(col, row) < threshold) !== inverted ? 1 : 0;
    const positions = [];
    for (let i = 0; i <= 5; i++) positions.push([i, 8]);
    positions.push([7, 8], [8, 8], [8, 7]);
    for (let j = 5; j >= 0; j--) positions.push([8, j]);
    let bits = 0;
    for (const [col, row] of positions) bits = (bits << 1) | bit(col, row);
    let best = { distance: 99, ec: null };
    for (let ec = 0; ec < 4; ec++) for (let mask = 0; mask < 8; mask++) {
      const distance = popcount(bits ^ bchFormat((ec << 3) | mask));
      if (distance < best.distance) best = { distance, ec };
    }
    if (best.distance <= 3) result.level = FORMAT_EC[best.ec];
    return result;
  }));
}
