'use strict';
// Run against freshly rendered sample.html and sample.mathml.html in /repo.
// Network is restricted to the version-matched MathJax font and SRE packages.
const { chromium } = require('playwright');
const assert = require('assert').strict;
const { pathToFileURL } = require('url');
const path = require('path');
const fs = require('fs');
const crypto = require('crypto');
const cache = process.env.MATHJAX_ASSET_DIR;
const capture = process.env.MATHJAX_CAPTURE === '1';

(async () => {
  const stem = process.argv[2];
  if (!stem) throw new Error('Provide the absolute container path to the rendered fixture stem');
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  console.log(`Playwright ${require('playwright/package.json').version}; Chromium ${browser.version()}`);
  try {
    const cases = process.env.MATHJAX_CAPTURE === '1' ? [null] : [null, 'delayed', 'speech-worker.js', 'base.json'];
    for (const blocked of cases) {
      const page = await browser.newPage();
      const failures = [];
      let delayedWorker = false;
      await page.route('**/*', async route => {
        try {
          const url = new URL(route.request().url());
          if (url.protocol === 'file:') return route.continue();
          if (url.origin === 'https://cdn.jsdelivr.net' &&
              (/^\/npm\/@mathjax\/mathjax-newcm-font@4\.1\.3\//.test(url.pathname) ||
               /^\/npm\/mathjax@4\.1\.3\/sre\//.test(url.pathname))) {
            if (blocked === 'delayed' && !delayedWorker && url.pathname.endsWith('/sre/speech-worker.js')) {
              delayedWorker = true;
              await new Promise(resolve => setTimeout(resolve, 20000));
            }
            if (blocked && url.pathname.endsWith('/' + blocked)) return route.abort();
            if (!cache) return route.continue();
            const key = crypto.createHash('sha256').update(url.href).digest('hex');
            const file = path.join(cache, key + '.json');
            if (capture) {
              const response = await route.fetch();
              const body = await response.body();
              fs.writeFileSync(file, JSON.stringify({ status: response.status(), headers: response.headers(), body: body.toString('base64') }));
              return route.fulfill({ response, body });
            }
            const saved = JSON.parse(fs.readFileSync(file));
            delete saved.headers['content-encoding'];
            delete saved.headers['content-length'];
            delete saved.headers['transfer-encoding'];
            return route.fulfill({ status: saved.status, headers: saved.headers, body: Buffer.from(saved.body, 'base64') });
          }
          failures.push(url.href);
          return await route.abort();
        } catch (error) {
          // Navigation to MathML cancels pending requests from the failed page.
          if (!blocked || blocked === 'delayed') throw error;
        }
      });
      page.on('pageerror', error => { if (!blocked || blocked === 'delayed') failures.push(error.message); });
      page.on('requestfailed', request => { if (!blocked || blocked === 'delayed') failures.push(request.url() + ': ' + request.failure()?.errorText); });
      page.on('response', response => { if ((!blocked || blocked === 'delayed') && response.status() >= 400) failures.push(response.url() + ': ' + response.status()); });
      await page.goto(pathToFileURL(stem + '.html').href);
      const alert = page.locator('#math-rendering-failed');
      if (blocked && blocked !== 'delayed') {
        await alert.waitFor({ state: 'visible', timeout: 35000 });
        await alert.getByRole('link', { name: 'Read the MathML version' }).click();
        await page.waitForURL(pathToFileURL(stem + '.mathml.html').href);
        assert((await page.locator('math').count()) > 0);
        console.log(`PASS missing ${blocked} exposes working MathML link`);
      } else {
        if (blocked === 'delayed') {
          await page.waitForTimeout(17000);
          assert.equal(await alert.isHidden(), true, 'pending startup with available resources must not trigger the fallback');
        }
        await page.evaluate(() => Promise.race([MathJax.startup.promise,
          new Promise((_, reject) => setTimeout(() => reject(new Error('MathJax startup timed out')), 35000))]));
        assert.equal(await alert.isHidden(), true);
        const math = page.locator('mjx-container').first();
        assert.match(await math.getAttribute('data-semantic-speech-none'), /x squared plus 1/i);
        assert.equal(await math.getAttribute('data-braille-attached'), 'true');
        assert.equal(await page.locator('mjx-merror, .MathJax_Error, merror, [data-mjx-error]').count(), 0);
        assert.equal(await page.locator('mjx-container').count(), 2);
        assert.equal(await page.locator('mjx-container').nth(1).locator('mjx-mi').getAttribute('data-semantic-font'), 'bold-italic');
        assert.deepEqual(failures, []);
        console.log(`PASS ${blocked || 'normal'} startup, speech, Braille, boldsymbol and hidden fallback`);
      }
      await page.unrouteAll({ behavior: 'wait' });
      await page.close();
    }
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
