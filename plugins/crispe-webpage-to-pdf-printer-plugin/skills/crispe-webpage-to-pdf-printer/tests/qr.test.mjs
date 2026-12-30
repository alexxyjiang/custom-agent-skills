import test from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import { chromium } from 'playwright';
import { decodeQRImages, targetLevel, toHex } from '../scripts/qr.mjs';

const require = createRequire(import.meta.url);
const QRCode = require('qrcode');

test('level mapping raises only L', () => {
  assert.deepEqual(['L', 'M', 'Q', 'H'].map(targetLevel), ['M', 'M', 'Q', 'H']);
});

test('toHex converts computed colors', () => {
  assert.equal(toHex('rgb(25, 25, 112)'), '#191970ff');
  assert.equal(toHex('rgba(0, 0, 0, 0)'), '#00000000');
});

test('decodes text and error-correction level', async () => {
  const text = 'https://example.com/gm/b450cbb47ac1f93de7a79cb326b02c9f';
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    await page.addScriptTag({ path: require.resolve('jsqr') });
    for (const level of ['L', 'M', 'Q', 'H']) {
      const svg = await QRCode.toString(text, { type: 'svg', errorCorrectionLevel: level, margin: 2, width: 300 });
      const uri = `data:image/svg+xml;base64,${Buffer.from(svg).toString('base64')}`;
      const [result] = await page.evaluate(decodeQRImages, [uri]);
      assert.equal(result?.text, text, level);
      assert.equal(result.level, level);
    }
  } finally { await browser.close(); }
});
