'use strict';
const { chromium } = require('playwright');
const assert = require('assert').strict;
const fs = require('fs');
const path = require('path');
const { fileURLToPath, pathToFileURL } = require('url');

(async () => {
  const catalogue = pathToFileURL(path.resolve(__dirname, '../../../catalogue.html')).href;
  const pages = 'https://kaybenleroll.github.io/ai_assisted_research/catalogue.html';
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  console.log(`Playwright ${require('playwright/package.json').version}; Chromium ${browser.version()}`);
  try {
    const staticContext = await browser.newContext({ javaScriptEnabled: false });
    const staticPage = await staticContext.newPage();
    await staticPage.goto(catalogue);
    const total = await staticPage.locator('tbody tr:visible').count();
    assert(total > 0);
    assert.equal(await staticPage.locator('#result-count').innerText(), `${total} primers`);
    assert(!await staticPage.locator('#catalogue-controls').isVisible());
    assert.equal(await staticPage.locator('thead button').count(), 0);
    const links = await staticPage.locator('tbody a').evaluateAll(items => items.map(item => item.href));
    const editionLinks = await staticPage.locator('tbody th a').count();
    assert.equal(await staticPage.locator('tbody th a:first-child').count(), total);
    const ragRow = staticPage.locator('tbody tr').filter({ has: staticPage.getByRole('rowheader', { name: 'Information Retrieval, Embeddings, and Retrieval-Augmented Generation', exact: false }) });
    assert.equal(await ragRow.getByRole('link', { name: 'Knowledge Graphs' }).getAttribute('href'), './primer_knowledge_graph/primer_knowledge_graph.html');
    assert.equal(await staticPage.getByRole('link', { name: 'Agent Architecture Quick Reference' }).count(), 1);
    for (const link of links) {
      assert(link.startsWith('file:'), `Catalogue link is not local: ${link}`);
      assert(fs.existsSync(fileURLToPath(link)), `Missing linked file: ${link}`);
    }
    async function checkPagesLinks(page) {
      await page.route(pages, route => route.fulfill({ path: fileURLToPath(catalogue), contentType: 'text/html' }));
      await page.goto(pages);
      assert.equal(await page.locator('tbody tr:visible').count(), total);
      const pageLinks = await page.locator('tbody a').evaluateAll(items => items.map(item => item.href));
      const localRoot = new URL('.', catalogue).href;
      const pagesRoot = new URL('.', pages).href;
      assert.deepEqual(pageLinks.sort(), links.map(link => pagesRoot + link.slice(localRoot.length)).sort());
      assert(!pageLinks.some(link => /gaming_silo_rpg|workbook_catmodel_elt_documents/.test(link)));
    }
    await checkPagesLinks(staticPage);
    await staticContext.close();
    console.log(`PASS JavaScript off: ${total} primer rows and ${links.length} local links, including ${editionLinks} edition links`);

    const context = await browser.newContext({ viewport: { width: 1280, height: 900 } });
    let externalRequests = 0;
    await context.route(/^https?:/, route => { externalRequests++; return route.abort(); });
    const page = await context.newPage();
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    await page.goto(catalogue);
    const search = page.getByRole('searchbox', { name: 'Search primers' });
    const category = page.getByRole('combobox', { name: 'Category' });
    const clear = page.getByRole('button', { name: 'Clear filters and sort' });
    const count = page.getByRole('status');
    const visible = page.locator('tbody tr:visible');
    assert.equal(await count.innerText(), `${total} of ${total} primers`);
    assert.equal(await visible.count(), total);

    await page.keyboard.press('Tab'); // Navigation link.
    await page.keyboard.press('Tab');
    assert(await search.evaluate(element => element === document.activeElement));
    await page.keyboard.type('sampling FOURIER');
    const matches = await visible.count();
    assert(matches > 0 && matches < total);
    assert((await visible.allTextContents()).some(text => text.includes('Digital Signal Processing')));
    await page.keyboard.press('Tab');
    assert(await category.evaluate(element => element === document.activeElement));
    await category.selectOption('AI Agents and Coding Tools');
    assert.equal(await visible.count(), 0);
    assert.match(await count.innerText(), /No matching primers/);
    await category.selectOption('Mathematics, Statistics and Engineering');
    assert(matches >= await visible.count());
    assert((await visible.allTextContents()).some(text => text.includes('Digital Signal Processing')));
    await page.keyboard.press('Tab');
    assert(await clear.evaluate(element => element === document.activeElement));
    await page.keyboard.press('Enter');
    assert.equal(await visible.count(), total);
    assert.equal(await search.inputValue(), '');
    assert.equal(await category.inputValue(), '');
    for (const option of await category.locator('option:not([value=""])').all()) {
      const value = await option.getAttribute('value');
      await category.selectOption(value);
      assert(await visible.count() > 0);
      assert((await visible.locator('td:nth-child(2)').allTextContents()).every(text => text.split(' · ').includes(value)));
    }
    const secondary = [
      ['The Evaluation Loop', 'Machine Learning and AI Systems', 'AI Agents and Coding Tools'],
      ['Information Retrieval, Embeddings, and Retrieval-Augmented Generation', 'Machine Learning and AI Systems', 'Programming and Developer Tools'],
      ['Running LLMs Locally', 'Machine Learning and AI Systems', 'Programming and Developer Tools'],
      ['Building Knowledge Graphs: From Sources to Verifiable Queries', 'Programming and Developer Tools', 'Machine Learning and AI Systems'],
      ['Optimisation for Machine Learning', 'Machine Learning and AI Systems', 'Mathematics, Statistics and Engineering'],
    ];
    for (const [title, ...subjects] of secondary) {
      for (const subject of subjects) {
        await category.selectOption(subject);
        assert.equal(await visible.filter({ has: page.getByRole('rowheader', { name: title, exact: false }) }).count(), 1);
      }
    }
    await clear.click();
    console.log('PASS keyboard search, combined filters, result status and reset');

    await search.fill('comput');
    await page.keyboard.press('Tab');
    assert(await category.evaluate(element => element === document.activeElement));
    await category.selectOption('Mathematics, Statistics and Engineering');
    const matchingTitles = (await visible.locator('th').allTextContents()).sort();
    assert(matchingTitles.length > 1, 'Expected multiple matching primers to exercise sorting');
    assert.equal(await count.innerText(), `${matchingTitles.length} of ${total} primers`);
    const reviewHeading = page.getByRole('columnheader', { name: 'Last reviewed' });
    const reviewButton = reviewHeading.getByRole('button');
    for (let i = 0; i < 10; i++) {
      await page.keyboard.press('Tab');
      if (await reviewButton.evaluate(element => element === document.activeElement)) break;
    }
    const sortedTitles = [];
    for (const direction of ['ascending', 'descending']) {
      assert(await reviewButton.evaluate(element => element === document.activeElement));
      await page.keyboard.press('Enter');
      assert.equal(await reviewHeading.getAttribute('aria-sort'), direction);
      assert.equal(await search.inputValue(), 'comput');
      assert.equal(await category.inputValue(), 'Mathematics, Statistics and Engineering');
      const titles = await visible.locator('th').allTextContents();
      assert.deepEqual([...titles].sort(), matchingTitles);
      assert.equal(await count.innerText(), `${matchingTitles.length} of ${total} primers`);
      const matchingDates = await visible.locator('td.date').evaluateAll(cells => cells.map(cell => cell.dataset.sort));
      const expectedDates = [...matchingDates].sort();
      if (direction === 'descending') expectedDates.reverse();
      assert.deepEqual(matchingDates, expectedDates);
      sortedTitles.push(titles);
    }
    assert.notDeepEqual(sortedTitles[0], sortedTitles[1], 'Descending review date did not reorder the filtered rows');
    await clear.click();
    console.log('PASS Tab and Enter sort the filtered results without losing filters or count');

    const sortState = await page.locator('thead th').evaluateAll(headers => headers.map(h => h.getAttribute('aria-sort')));
    assert.deepEqual(sortState, ['ascending', null, null, null]);
    for (const heading of ['Primer', 'Categories', 'Last reviewed', 'Description']) {
      const header = page.getByRole('columnheader', { name: heading });
      const button = header.getByRole('button');
      const directions = new Set();
      for (let attempt = 0; attempt < 2; attempt++) {
        await button.focus();
        await page.keyboard.press('Enter');
        const direction = await header.getAttribute('aria-sort');
        directions.add(direction);
        assert(direction === 'ascending' || direction === 'descending');
        assert.equal(await page.locator('thead th[aria-sort]').count(), 1);
        assert(await header.evaluate((element, direction) => {
          const collator = new Intl.Collator('en-GB', { sensitivity: 'base', numeric: true });
          const values = Array.from(document.querySelectorAll('tbody tr'), row => {
            const cell = row.cells[element.cellIndex];
            return cell.dataset.sort ?? cell.textContent;
          });
          return values.every((value, i) => i === 0 ||
            collator.compare(values[i - 1], value) * (direction === 'ascending' ? 1 : -1) <= 0);
        }, direction), `${heading} sort is not ${direction}`);
      }
      assert.deepEqual(directions, new Set(['ascending', 'descending']));
    }
    await clear.click();
    assert.equal(await page.getByRole('columnheader', { name: 'Primer' }).getAttribute('aria-sort'), 'ascending');
    assert.equal(await visible.count(), total);
    const reviewDate = await visible.first().locator('time').getAttribute('datetime');
    await search.fill(reviewDate);
    assert(await visible.count() > 0);
    assert((await visible.locator('time').allTextContents()).every(value => value.includes(reviewDate)));
    await clear.click();
    console.log('PASS both directions on every heading, review-date search and sort reset');

    await page.setViewportSize({ width: 360, height: 780 });
    assert(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
    assert(await page.locator('.table-region').evaluate(element => element.scrollWidth > element.clientWidth));
    assert(await search.isVisible());
    assert(await category.isVisible());
    assert.equal(externalRequests, 0, 'Catalogue requested network resources');
    assert.deepEqual(errors, [], 'Browser JavaScript errors');
    console.log('PASS mobile-width controls, scrollable table and zero network requests');
    const localLinks = await page.locator('tbody a').evaluateAll(items => items.map(item => item.href));
    assert.deepEqual(localLinks.sort(), links.sort());
    await checkPagesLinks(page);
    assert(await search.isVisible());
    assert.equal(externalRequests, 0, 'Catalogue requested additional network resources');
    assert.deepEqual(errors, [], 'Browser JavaScript errors');
    console.log('PASS relative edition links under the simulated Pages project URL, JavaScript on and off');
    await context.close();
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
