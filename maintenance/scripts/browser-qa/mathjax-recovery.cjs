'use strict';
const { chromium } = require('playwright');
const assert = require('assert').strict;
const { pathToFileURL } = require('url');

(async () => {
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    const context = await browser.newContext();
    await context.route(/^https?:/, route => route.abort());
    const page = await context.newPage();
    const stem = '/repo/primer_retrieval_rag/primer_retrieval_rag';
    console.log(`Playwright ${require('playwright/package.json').version}; Chromium ${browser.version()}`);
    for (const suffix of ['.html', '.mathjax.html']) {
      await page.goto(pathToFileURL(stem + suffix).href);
      const alert = page.locator('#math-rendering-failed');
      await alert.waitFor({ state: 'visible', timeout: 15000 });
      assert.match(await alert.innerText(), /Equations could not be rendered|Maths rendering or speech may be unavailable/);
      await alert.getByRole('link', { name: 'Read the MathML version' }).click();
      await page.waitForURL(pathToFileURL(stem + '.mathml.html').href);
      assert((await page.locator('math').count()) > 0, 'MathML destination contains no equations');
      console.log(`PASS ${suffix}: blocked network exposes link to native MathML equations`);
    }
    await context.close();
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
