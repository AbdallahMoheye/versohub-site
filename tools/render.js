// Renders the brand images from their sources with headless Chrome.
// Usage (from the repo root, with the site served on :8802 and puppeteer-core installed):
//   node tools/render.js http://localhost:8802
const puppeteer = require('puppeteer-core');
(async () => {
  const base = process.argv[2] || 'http://localhost:8802';
  const b = await puppeteer.launch({executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox']});
  const pg = await b.newPage();
  await pg.setViewport({width: 1200, height: 630});
  await pg.goto(base + '/tools/og.html', {waitUntil: 'networkidle0'});
  await pg.screenshot({path: 'assets/img/og.jpg', type: 'jpeg', quality: 88});
  for (const id of ['masroof', 'sirr', 'ishtirakati', 'curadex', 'darsi']) for (const l of ['ar', 'en']) {
    await pg.goto(base + '/tools/og.html?p=' + id + '&l=' + l, {waitUntil: 'networkidle0'});
    await pg.waitForSelector('body[data-ready]');
    await pg.screenshot({path: 'assets/img/og-' + id + '-' + l + '.jpg', type: 'jpeg', quality: 88});
  }
  for (const [size, file] of [[180, 'apple-touch-icon.png'], [512, 'logo-512.png']]) {
    await pg.setViewport({width: size, height: size});
    await pg.goto(base + '/tools/icon.html?' + size, {waitUntil: 'networkidle0'});
    await pg.screenshot({path: 'assets/img/' + file});
  }
  await b.close();
})();
