// Walks the site as a signed-out visitor, on phones, tablet and desktop, with real taps and clicks.
const P = require('puppeteer-core'), fs = require('fs');
const B = 'http://localhost:8802', log = [];
let fail = 0;
const ck = (ok, m) => { if (!ok) { fail++; log.push('FAIL ' + m); } return ok; };
const wait = ms => new Promise(r => setTimeout(r, ms));
const save = extra => { fs.writeFileSync('/tmp/out/visitor.txt', log.join('\n') + '\n' + (extra || '')); console.log(log.join('\n')); };

(async () => {
  const b = await P.launch({executablePath: process.env.CHROME_PATH, args: ['--no-sandbox']});
  const paths = ['', 'products/', 'masroof/', 'sirr/', 'ishtirakati/', 'curadex/', 'about/', 'support/', 'privacy/', 'terms/'].flatMap(x => ['/' + x, '/en/' + x]);
  const D = {
    small: {width: 320, height: 640, isMobile: true, hasTouch: true},
    phone: {width: 390, height: 844, isMobile: true, hasTouch: true, deviceScaleFactor: 2},
    tablet: {width: 768, height: 1024, isMobile: true, hasTouch: true},
    laptop: {width: 1280, height: 800},
    desktop: {width: 1920, height: 1080},
  };
  const open = async v => {
    const c = await b.createBrowserContext();   // a clean visitor every time: no cookies, no sign-in
    const g = await c.newPage();
    await g.setViewport(v);
    g.errs = []; g.ext = [];
    g.on('pageerror', e => g.errs.push('' + e));
    g.on('console', m => m.type() === 'error' && g.errs.push(m.text()));
    g.on('request', r => { if (!r.url().startsWith(B) && !r.url().startsWith('data:')) g.ext.push(r.url()); });
    return [c, g];
  };

  const all = new Map();
  let n = 0;
  for (const [d, v] of Object.entries(D)) for (const u of paths) {
    const [c, g] = await open(v);
    const r = await g.goto(B + u, {waitUntil: 'networkidle0'});
    n++;
    const i = await g.evaluate(async () => {
      for (const m of document.images) { m.loading = 'eager'; await m.decode().catch(() => {}); }
      const e = document.documentElement;
      return {over: e.scrollWidth - e.clientWidth, broken: [...document.images].filter(m => !m.naturalWidth).length,
        h1: document.querySelectorAll('h1').length, lang: e.lang, dir: e.dir,
        links: [...document.querySelectorAll('a[href]')].map(a => a.href)};
    });
    for (const l of i.links) all.set(l, (all.get(l) || new Set()).add(u));
    const en = u.startsWith('/en/');
    const ok = r.status() === 200 && i.over <= 0 && !i.broken && i.h1 === 1 && i.lang === (en ? 'en' : 'ar') && i.dir === (en ? 'ltr' : 'rtl') && !g.errs.length && !g.ext.length;
    ck(ok, `${d} ${u} ${r.status()} overflow=${i.over} brokenImages=${i.broken} h1=${i.h1} ${i.lang}/${i.dir} errors=${g.errs} thirdParty=${g.ext}`);
    await c.close();
  }
  log.push(`pages: ${n} loads (20 pages on ${Object.keys(D).length} screen sizes)`);

  let clicks = 0;
  for (const d of ['phone', 'laptop']) for (const s of ['/', '/en/']) {
    const [c, g] = await open(D[d]);
    const aria = () => g.$eval('.menu-btn', x => x.getAttribute('aria-expanded'));
    for (const sel of ['.nav-links a', 'a.lang', '.site-footer a[href^="/"]', '.product-card a.stretched', '.eco a']) {
      await g.goto(B + s, {waitUntil: 'networkidle0'});
      const hs = await g.$$eval(sel, a => a.map(x => x.getAttribute('href')));
      ck(hs.length, `${d} ${s}: nothing matches ${sel}`);
      for (let k = 0; k < hs.length; k++) {
        await g.goto(B + s, {waitUntil: 'networkidle0'});
        if (d === 'phone' && (sel === '.nav-links a' || sel === 'a.lang')) {
          await g.tap('.menu-btn');
          ck(await aria() === 'true', `${s} menu did not open`);
          await wait(350);
        }
        const el = (await g.$$(sel))[k];
        await el.evaluate(e => e.scrollIntoView({block: 'center', behavior: 'instant'}));
        await wait(700);
        const nav = g.waitForNavigation({timeout: 5000}).catch(() => null);
        if (d === 'phone') await el.tap(); else await el.click();
        await nav;
        clicks++;
        const got = new URL(g.url()).pathname, want = new URL(hs[k], B).pathname;
        ck(got === want, `${d} ${s} ${sel}[${k}] wanted ${want} got ${got}`);
      }
    }
    if (d === 'phone') {
      await g.goto(B + s, {waitUntil: 'networkidle0'});
      await g.tap('.menu-btn');
      await g.keyboard.press('Escape');
      ck(await aria() === 'false', 'Escape does not close the menu');
    }
    await c.close();
  }
  log.push(`navigation: ${clicks} real taps and clicks (menu, language, footer, product cards, home tiles)`);

  for (const u of paths) {
    const [c, g] = await open(D.laptop);
    await g.goto(B + u);
    const h = await g.$eval('a.lang', a => a.getAttribute('href'));
    ck(h === (u.startsWith('/en/') ? u.slice(3) : '/en' + u), `language switch on ${u} goes to ${h}`);
    await c.close();
  }
  log.push('language switch: checked on 20 pages');

  let I = 0, X = 0, M = 0;
  const UA = 'Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Mobile Safari/537.36';
  for (const [l, from] of all) {
    if (l.startsWith('mailto:')) { M++; continue; }
    const [url, hash] = l.split('#');
    if (l.startsWith(B)) {
      I++;
      const r = await fetch(url);
      ck(r.ok && (!hash || (await r.text()).includes(`id="${hash}"`)), `broken internal link ${l} on ${[...from]}`);
    } else {
      X++;
      let s = 0;
      for (let a = 0; a < 3 && !(s >= 200 && s < 400); a++) s = await fetch(url, {headers: {'user-agent': UA}}).then(r => r.status, () => 0);
      ck(s >= 200 && s < 400, `external link ${s} ${l} on ${[...from]}`);
      log.push(`  external ${s} ${l}`);
    }
  }
  log.push(`links: ${I} internal, ${X} external, ${M} email`);

  {
    const [c, g] = await open(D.phone);
    const r = await g.goto(B + '/no-such-page/');
    ck(r.status() === 404 && (await g.$$('.actions a')).length === 2, 'the 404 page');
    await c.close();
  }
  const c = await b.createBrowserContext(), q = await c.newPage();
  await q.setJavaScriptEnabled(false);
  for (const u of paths) { await q.goto(B + u); ck(await q.$('main h1'), 'without JavaScript ' + u); }
  log.push('without JavaScript: 20 pages');
  log.push(`FAILURES: ${fail}`);
  save();
  await b.close();
})().catch(e => { save('CRASH ' + e.stack); process.exit(1); });
