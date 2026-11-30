// Renders the app icons in docs/icons from design/logo.svg (cream logo on the green background).
// Run: node make-icons.js   (needs Playwright)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const logo = fs.readFileSync(path.join(__dirname, 'design/logo.svg'), 'utf8').replace('color="#1E5A4C"', 'color="#F1F3F1"');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  for (const [size, scale] of [[180, 0.66], [192, 0.66], [512, 0.58]]) { // 512 is maskable: keep the logo inside the safe zone
    await p.setViewportSize({ width: size, height: size });
    await p.setContent(`<body style="margin:0;width:${size}px;height:${size}px;background:#1E5A4C;display:grid;place-items:center">
      <div style="width:${size * scale}px;height:${size * scale}px">${logo.replace('<svg ', '<svg width="100%" height="100%" ')}</div></body>`);
    await p.screenshot({ path: path.join(__dirname, `docs/icons/icon-${size}.png`) });
  }
  await b.close(); console.log('icons written');
})();
