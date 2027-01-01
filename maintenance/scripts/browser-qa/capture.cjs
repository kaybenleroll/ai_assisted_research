'use strict';
const { chromium } = require('playwright');
const fs = require('fs');
const crypto = require('crypto');
const path = require('path');
const { pathToFileURL } = require('url');

(async () => {
  const [name, id] = process.argv.slice(2);
  const file = path.resolve('/repo', name);
  const report = { input: name, sha256: crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex'),
    headingId: id, playwright: require('playwright/package.json').version, runs: [] };
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  report.chromium = browser.version();
  try {
    for (const width of [390, 1440]) {
      const page = await browser.newPage({ viewport: { width, height: 844 } });
      try {
        page.setDefaultNavigationTimeout(15000);
        await page.goto(pathToFileURL(file).href, { waitUntil: 'load' });
        await page.evaluate(async () => {
          await document.fonts.ready;
          const script = [...document.scripts].some(s => /mathjax/i.test(s.src));
          if (window.MathJax?.startup?.promise) {
            await Promise.race([window.MathJax.startup.promise,
              new Promise((_, reject) => setTimeout(() => reject(Error('MathJax startup timed out')), 15000))]);
          } else if (script || document.querySelector('.math.display')) {
            throw Error('MathJax startup unavailable');
          }
        });
        const measurement = await page.evaluate(id => {
          const heading = document.getElementById(id);
          if (!heading || !/^H[1-6]$/.test(heading.tagName)) throw Error('Heading not found: ' + id);
          const level = Number(heading.tagName[1]);
          const heads = [...document.querySelectorAll('h1,h2,h3,h4,h5,h6')];
          const end = heads.slice(heads.indexOf(heading) + 1).find(h => Number(h.tagName[1]) <= level);
          const top = e => e.getBoundingClientRect().top + scrollY;
          const startY = top(heading), endY = end ? top(end) : document.documentElement.scrollHeight;
          const nodes = [...document.querySelectorAll('math[display="block"],mjx-container[display="true"],.math.display')]
            .filter(e => !e.parentElement.closest('math[display="block"],mjx-container[display="true"],.math.display'))
            .filter(e => top(e) >= startY && top(e) < endY);
          const equations = nodes.map((e, index) => {
            let a = e, regions = [];
            while (a && a !== document.body) {
              const style = getComputedStyle(a);
              if (a.scrollWidth > a.clientWidth + 1) regions.push({ tag: a.tagName, class: String(a.className),
                clientWidth: a.clientWidth, scrollWidth: a.scrollWidth, overflowX: style.overflowX });
              a = a.parentElement;
            }
            const rect = e.getBoundingClientRect();
            return { index, y: top(e), width: rect.width, height: rect.height, regions };
          });
          const localOverflow = [...document.querySelectorAll('body *')].filter(e => {
            const y = top(e), style = getComputedStyle(e);
            return y >= startY && y < endY && e.clientWidth > 0 && e.scrollWidth > e.clientWidth + 1 &&
              /^(auto|scroll|hidden|clip)$/.test(style.overflowX);
          }).map((e, index) => ({ index, tag: e.tagName, id: e.id || null, class: String(e.className),
            y: top(e), clientWidth: e.clientWidth, scrollWidth: e.scrollWidth,
            overflowX: getComputedStyle(e).overflowX, text: e.textContent.trim().slice(0, 100) }));
          return { heading: heading.textContent.trim(), nextHeading: end?.textContent.trim() || null,
            startY, endY, documentWidth: document.documentElement.scrollWidth,
            viewportWidth: document.documentElement.clientWidth, equations, localOverflow };
        }, id);
        const run = { viewport: { width, height: 844 }, ...measurement, tiles: [] };
        report.runs.push(run);
        const step = 684; // 160 px overlap, leaving room for fixed navigation.
        for (let desired = Math.max(0, measurement.startY - 100);;) {
          await page.evaluate(y => window.scrollTo({ top: y, behavior: 'instant' }), desired);
          await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
          const actual = await page.evaluate(() => scrollY);
          const maxScroll = await page.evaluate(() => document.documentElement.scrollHeight - innerHeight);
          if (Math.abs(actual - Math.min(desired, maxScroll)) > 1) throw Error('Could not scroll to requested tile');
          const filename = `${width}-${String(run.tiles.length + 1).padStart(3, '0')}.png`;
          await page.screenshot({ path: `/evidence/${filename}` });
          run.tiles.push({ path: filename, top: actual, bottom: actual + 844 });
          if (actual + 844 >= measurement.endY) break;
          const next = desired + step;
          if (next <= actual) throw Error('Unable to progress through section tiles');
          desired = next;
        }
        console.log(`${width}px: ${run.tiles.length} tiles, ${run.equations.length} display equations`);
      } finally { await page.close(); }
    }
  } catch (error) {
    report.error = error.message;
    console.error('Capture failed:', error.message);
    process.exitCode = 1;
  } finally {
    await browser.close();
    fs.writeFileSync('/evidence/manifest.json', JSON.stringify(report, null, 2) + '\n');
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
