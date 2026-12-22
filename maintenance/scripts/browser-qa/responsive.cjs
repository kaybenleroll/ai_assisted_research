'use strict';
const { chromium } = require('playwright');
const assert = require('assert').strict;
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');

const viewports = [
  { width: 320, height: 800 },
  { width: 390, height: 844 },
  { width: 768, height: 1024 },
  { width: 769, height: 1024 },
  { width: 1100, height: 900 },
  { width: 1101, height: 900 },
  { width: 1440, height: 900 },
];
const mobileLimit = 768;
const narrowLimit = 1100;
const touchSize = 44;

async function measure(page) {
  return page.evaluate(() => {
    const root = document.documentElement;
    function box(element) {
      const rect = element.getBoundingClientRect();
      const style = getComputedStyle(element);
      return {
        x: rect.x, y: rect.y, right: rect.right, width: rect.width, height: rect.height,
        clientWidth: element.clientWidth, scrollWidth: element.scrollWidth,
        clientHeight: element.clientHeight, scrollHeight: element.scrollHeight,
        colour: style.color, background: style.backgroundColor, fontSize: style.fontSize,
        position: style.position, overflowX: style.overflowX,
      };
    }
    const inner = document.querySelector('.content-inner');
    const innerBox = box(inner);
    const contained = bounds => bounds.x >= innerBox.x - 1 && bounds.right <= innerBox.right + 1;
    const figureElements = Array.from(inner.querySelectorAll('figure'));
    const figures = figureElements.map((figure, index) => {
      const bounds = box(figure);
      const captions = Array.from(figure.querySelectorAll('figcaption')).map(caption => ({
        text: caption.textContent.trim(), bounds: box(caption),
      }));
      return {
        index, id: figure.id, bounds, captions,
        contained: contained(bounds) && captions.every(caption => contained(caption.bounds)),
      };
    });
    const images = Array.from(inner.querySelectorAll('img')).map((image, index) => {
      const bounds = box(image);
      const figure = image.closest('figure');
      const owner = image.parentElement;
      const trigger = image.nextElementSibling?.matches('.figure-expand') ? image.nextElementSibling : null;
      const source = image.currentSrc || image.src;
      let inspectionWidth = image.naturalWidth;
      if (source.startsWith('data:image/svg+xml') && image.naturalWidth <= 300) {
        const comma = source.indexOf(',');
        const xml = source.slice(0, comma).includes(';base64') ? atob(source.slice(comma + 1)) :
          decodeURIComponent(source.slice(comma + 1));
        const svg = new DOMParser().parseFromString(xml, 'image/svg+xml').documentElement;
        const width = svg.getAttribute('width');
        if (svg.localName === 'svg' && svg.hasAttribute('viewBox') && (!width || width.includes('%'))) {
          const drawingWidth = Number(svg.getAttribute('viewBox').trim().split(/[\s,]+/)[2]);
          if (Number.isFinite(drawingWidth)) inspectionWidth = Math.max(inspectionWidth, drawingWidth);
        }
      }
      let region = image.parentElement;
      while (region !== inner && !/^(auto|scroll)$/.test(getComputedStyle(region).overflowX)) {
        region = region.parentElement;
      }
      return {
        index, bounds, alt: image.getAttribute('alt'), ariaLabel: image.getAttribute('aria-label'),
        figure: figureElements.indexOf(figure),
        naturalWidth: image.naturalWidth, naturalHeight: image.naturalHeight, inspectionWidth,
        complete: image.complete, contained: contained(bounds),
        originalLink: image.closest('a')?.getAttribute('href') ?? null,
        excluded: image.matches('[usemap], [ismap], [role="presentation"], [role="none"]') ||
          !!image.closest('[aria-hidden="true"]'),
        nativeFallback: owner === figure || (owner.matches('p') && image.getAttribute('role') === 'img' &&
          !Array.from(owner.children).some(node => node !== image && node !== trigger)),
        standalone: owner === figure || (owner.matches('p') &&
          !Array.from(owner.childNodes).some(node => node !== image && node !== trigger &&
            (node.nodeType === Node.ELEMENT_NODE ? !node.matches('.math.display, math[display="block"], mjx-container[display="true"]') : node.textContent.trim()))),
        region: region === inner ? null : box(region),
        expand: !!trigger?.getClientRects().length,
      };
    });
    const tables = Array.from(inner.querySelectorAll('table')).map((table, index) => {
      let region = table;
      while (region !== inner && !/^(auto|scroll)$/.test(getComputedStyle(region).overflowX)) {
        region = region.parentElement;
      }
      const tableBox = box(table);
      const regionBox = region === inner ? null : box(region);
      const hints = (table.getAttribute('aria-describedby') || '').split(/\s+/)
        .map(id => document.getElementById(id))
        .filter(element => element?.classList.contains('table-scroll-hint'));
      return {
        index, className: table.parentElement.className,
        wrapperTableCount: table.parentElement.querySelectorAll(':scope > table').length,
        table: tableBox, region: regionBox,
        sharedRegion: !!regionBox && region !== table &&
          Array.from(region.querySelectorAll('table, h1, h2, h3, h4, h5, h6')).some(element => !table.contains(element)),
        contained: (regionBox || tableBox).x >= innerBox.x - 1 &&
          (regionBox || tableBox).right <= innerBox.right + 1,
        scrollable: !!regionBox && regionBox.scrollWidth > regionBox.clientWidth,
        hints: hints.map(hint => ({ text: hint.textContent.trim(), bounds: box(hint), visible: hint.getClientRects().length > 0 })),
      };
    });
    const codeBlocks = Array.from(inner.querySelectorAll('pre')).map((element, index) => {
      let region = element;
      while (region !== inner && !/^(auto|scroll)$/.test(getComputedStyle(region).overflowX)) {
        region = region.parentElement;
      }
      const block = box(element);
      const regionBox = region === inner ? null : box(region);
      return {
        index, block, region: regionBox,
        contained: (regionBox || block).x >= innerBox.x - 1 &&
          (regionBox || block).right <= innerBox.right + 1,
        scrollable: !!regionBox && regionBox.scrollWidth > regionBox.clientWidth,
      };
    });
    const inlineCodes = Array.from(inner.querySelectorAll('code'))
      .filter(code => !code.closest('pre, table') && code.getClientRects().length)
      .map(code => ({
        text: code.textContent, length: code.textContent.length,
        lines: code.getClientRects().length,
        contained: Array.from(code.getClientRects()).every(rect =>
          rect.left >= innerBox.x - 1 && rect.right <= innerBox.right + 1),
      }));
    const longestCode = inlineCodes.reduce((longest, code) =>
      !longest || code.length > longest.length ? code : longest, null);
    return {
      innerWidth: window.innerWidth, clientWidth: root.clientWidth, scrollWidth: root.scrollWidth,
      bodyScrollWidth: document.body.scrollWidth,
      nav: box(document.querySelector('.navbar')), main: box(document.querySelector('main')),
      title: box(document.querySelector('#document-title')), sidebar: box(document.querySelector('.sidebar')),
      resizer: box(document.querySelector('.sidebar-resizer')),
      sectionHeading: box(inner.querySelector('h1:not(#document-title), h2, h3')),
      tocVisible: document.querySelector('#TOC').getClientRects().length > 0,
      tocToggle: document.getElementById('contents-toggle')?.getAttribute('aria-expanded') ?? null,
      inner: innerBox, figures, images, tables, codeBlocks, inlineCodeCount: inlineCodes.length, longestCode,
      overflowingCodes: inlineCodes.filter(code => !code.contained),
    };
  });
}

async function tabTo(page, target) {
  for (let attempt = 0; attempt < 300; attempt++) {
    if (await target.evaluate(el => el === document.activeElement)) return;
    await page.keyboard.press('Tab');
  }
  throw Error('Control was not reached by Tab');
}

async function touchTargets(page) {
  return page.locator('#contents-toggle:visible, #TOC a:visible, #TOC button:visible').evaluateAll(elements =>
    elements.map(el => {
      const rect = el.getBoundingClientRect();
      return { label: el.getAttribute('aria-label') || el.textContent.trim(), width: rect.width, height: rect.height };
    }));
}

async function opening(page, file) {
  await page.goto('about:blank');
  await page.goto(pathToFileURL(file).href, { waitUntil: 'load' });
  await page.waitForSelector('#TOC.collapsible-ready', { state: 'attached' });
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
  await page.evaluate(() => window.scrollTo({ top: 0, behavior: 'instant' }));
}

function currentFromGeometry() {
  const readingLine = document.querySelector('.navbar').getBoundingClientRect().bottom + 24;
  const headings = Array.from(document.querySelectorAll('#TOC a[href^="#"]')).map(link => ({
    href: link.getAttribute('href'),
    heading: document.getElementById(decodeURIComponent(link.hash.slice(1))),
  })).filter(entry => entry.heading);
  const passed = headings.filter(entry => entry.heading.getBoundingClientRect().top <= readingLine);
  const atEnd = scrollY > 0 && scrollY + innerHeight >= document.documentElement.scrollHeight - 2;
  const expected = atEnd ? headings.at(-1)?.href : passed.at(-1)?.href;
  return { scrollY, expected: expected ?? null, passed: passed.length };
}

async function waitForCurrent(page, expected) {
  await page.waitForFunction(expected => {
    const links = Array.from(document.querySelectorAll('#TOC a[aria-current="location"]'));
    return expected === null ? links.length === 0 :
      links.length === 1 && links[0].getAttribute('href') === expected;
  }, expected);
}

async function capture(page, result, name, output) {
  const filename = `${result.edition}-${result.viewport.width}-${name}.png`;
  if (result.edition === 'after') {
    // Scripted jumps can queue an observer notification and a CSS transition.
    // Capture the settled section highlight, not the outgoing highlight.
    const { expected } = await page.evaluate(currentFromGeometry);
    await waitForCurrent(page, expected);
    await page.evaluate(async () => {
      await new Promise(resolve => requestAnimationFrame(resolve));
      const animations = document.querySelector('.sidebar').getAnimations({ subtree: true })
        .filter(animation => animation.playState === 'running' && Number.isFinite(animation.effect.getComputedTiming().endTime));
      await Promise.allSettled(animations.map(animation => animation.finished));
    });
  }
  await page.screenshot({ path: path.join(output, filename), animations: 'disabled' });
  result.screenshots.push(filename);
}

// Record a failed check and continue capturing evidence for the other checks.
async function check(result, name, action) {
  try {
    const detail = await action();
    result.checks.push({ name, status: 'pass', detail });
  } catch (error) {
    result.checks.push({ name, status: 'fail', detail: error.message });
  }
}

async function checkTables(page, result, output) {
  const { tables } = result.layout;
  const contained = tables.every(table => table.contained);
  const wide = tables.filter(table => table.scrollable && table.region.scrollWidth > table.region.clientWidth + 1);
  const sharedRegions = wide.filter(table => table.sharedRegion).map(table => table.index);
  const multiTableWrappers = tables.filter(table => table.wrapperTableCount > 1).map(table => table.index);
  if (!wide.length) {
    assert(contained, 'A table or its scroll region escapes the content measure');
    return { count: tables.length, scrollable: 0, multiTableWrappers, sharedRegions };
  }
  // Exercise both broad and compact wrappers, if present, plus an ordinary
  // table that needs scrolling. Pick the widest overflow in each group.
  const samples = [];
  for (const kind of ['broad-table', 'compact-table', 'ordinary']) {
    const candidates = wide.filter(table => kind === 'ordinary'
      ? !/\b(?:broad-table|compact-table)\b/.test(table.className)
      : table.className.split(/\s+/).includes(kind));
    candidates.sort((a, b) => (b.region.scrollWidth - b.region.clientWidth) - (a.region.scrollWidth - a.region.clientWidth));
    if (!candidates.length) continue;
    const table = page.locator('.content-inner table').nth(candidates[0].index);
    await table.evaluate(element => {
      let region = element;
      while (!/^(auto|scroll)$/.test(getComputedStyle(region).overflowX)) region = region.parentElement;
      const hint = (element.getAttribute('aria-describedby') || '').split(/\s+/)
        .map(id => document.getElementById(id))
        .find(node => node?.matches('.table-scroll-hint') && node.getClientRects().length);
      (hint || region).scrollIntoView({ block: 'start', behavior: 'instant' });
      window.scrollBy({ top: -document.querySelector('.navbar').offsetHeight - 8, behavior: 'instant' });
      region.scrollLeft = 0;
    });
    await capture(page, result, `${kind}-start`, output);
    const scroll = await table.evaluate(element => {
      let region = element;
      while (!/^(auto|scroll)$/.test(getComputedStyle(region).overflowX)) region = region.parentElement;
      const heading = element.previousElementSibling?.matches('h1, h2, h3, h4, h5, h6')
        ? element.previousElementSibling : null;
      const headingBefore = heading?.getBoundingClientRect().x ?? null;
      const before = region.scrollLeft;
      region.scrollLeft = region.scrollWidth;
      return {
        before, after: region.scrollLeft, available: region.scrollWidth - region.clientWidth,
        headingBefore, headingAfter: heading?.getBoundingClientRect().x ?? null,
      };
    });
    assert(scroll.after > scroll.before && Math.abs(scroll.after - scroll.available) <= 1,
      `${kind} table cannot scroll to its last column`);
    await capture(page, result, `${kind}-scrolled`, output);
    samples.push({ kind, ...scroll, index: candidates[0].index });
  }
  assert(contained, 'A table or its scroll region escapes the content measure');
  if (result.viewport.width <= narrowLimit) {
    assert.deepEqual(sharedRegions, [], 'A horizontal table scroll region includes other tables or headings');
    assert(samples.every(sample => sample.headingBefore === sample.headingAfter), 'Table scrolling moved an adjacent heading');
  }
  return { count: tables.length, scrollable: wide.length, multiTableWrappers, sharedRegions, samples };
}

async function checkTableCues(page, result) {
  const narrow = result.viewport.width <= narrowLimit;
  const tables = result.layout.tables;
  const wide = tables.filter(table => table.scrollable && table.region.scrollWidth > table.region.clientWidth + 1);
  for (const table of tables) {
    const visible = table.hints.filter(hint => hint.visible);
    if (narrow && wide.includes(table)) {
      assert.equal(visible.length, 1, `Table ${table.index} has no associated visible scroll hint`);
      const hint = visible[0];
      assert(hint.text && hint.bounds.height > 0 && hint.bounds.x >= result.layout.inner.x - 1 &&
        hint.bounds.right <= result.layout.inner.right + 1, `Table ${table.index} hint is empty or overflows`);
    } else {
      assert.equal(visible.length, 0, `Table ${table.index} has an unnecessary scroll hint`);
    }
  }
  if (!narrow || !wide.length) return { count: tables.length, scrollable: wide.length };
  const table = page.locator('.content-inner table').nth(wide[0].index);
  assert(await table.evaluate(element => element.tabIndex >= 0), 'Scrollable table is not keyboard focusable');
  await table.focus();
  await table.evaluate(element => { element.scrollLeft = 0; });
  await page.keyboard.press('ArrowRight');
  await page.waitForFunction(element => element.scrollLeft > 0, await table.elementHandle());
  return { count: tables.length, scrollable: wide.length, keyboardScroll: await table.evaluate(element => element.scrollLeft) };
}

function needsExpansion(image, layout, width) {
  return (width <= narrowLimit || layout.inner.clientWidth <= mobileLimit) &&
    image.standalone && !image.originalLink && !image.excluded &&
    (image.ariaLabel || image.alt || '').trim() && image.inspectionWidth >= image.bounds.width * 1.25 &&
    image.inspectionWidth - image.bounds.width >= 80;
}

async function checkFigures(page, result, output) {
  const { images, figures } = result.layout;
  const visible = images.filter(image => image.bounds.width > 0);
  if (!visible.length) return { count: 0 };
  const sample = visible.reduce((a, b) => a.naturalWidth - a.bounds.width >= b.naturalWidth - b.bounds.width ? a : b);
  const image = page.locator('.content-inner img').nth(sample.index);
  await image.evaluate(element => (element.closest('figure') || element).scrollIntoView({
    block: 'center', behavior: 'instant',
  }));
  await capture(page, result, 'figure-inline', output);
  assert(visible.every(image => image.complete && image.naturalWidth && image.naturalHeight),
    'An inline image is unavailable');
  assert(visible.every(image => image.contained), 'An inline image escapes the content measure');
  assert(figures.every(figure => figure.contained), 'A figure or its caption escapes the content measure');
  if (result.edition === 'after') {
    for (const image of visible) {
      assert.equal(image.expand, !!needsExpansion(image, result.layout, result.viewport.width),
        `Figure image ${image.index} has an incorrect expansion control state`);
    }
  }
  return { count: visible.length, figures: figures.length, expandable: visible.filter(image => image.expand).length };
}

async function checkFigureViewer(page, result, output) {
  const { images } = result.layout;
  const sample = images.find(image => image.expand);
  if (!sample) return { skipped: 'No eligible scaled-down images at this width' };
  const image = page.locator('.content-inner img').nth(sample.index);
  const trigger = page.locator('.figure-expand:visible').first();
  const dialog = page.locator('.figure-viewer');
  const close = dialog.locator('.figure-viewer-close');
  const scroll = dialog.locator('.figure-viewer-scroll');
  const enlarged = dialog.locator('.figure-viewer-image');
  const triggerBox = await trigger.boundingBox();
  assert(triggerBox.width >= touchSize && triggerBox.height >= touchSize,
    'Figure expansion control is smaller than the touch target');
  await tabTo(page, trigger);
  await page.keyboard.press('Enter');
  await dialog.waitFor({ state: 'visible' });
  assert(await dialog.evaluate(element => element.matches(':modal')), 'Figure viewer is not modal');
  assert(await close.evaluate(element => element === document.activeElement), 'Viewer did not focus its close button');
  await enlarged.evaluate(image => image.decode());
  const bounds = await dialog.boundingBox();
  assert(bounds.x >= -1 && bounds.y >= -1 && bounds.x + bounds.width <= result.viewport.width + 1 &&
    bounds.y + bounds.height <= result.viewport.height + 1, 'Viewer escapes the viewport');
  const detail = await enlarged.evaluate(element => ({
    naturalWidth: element.naturalWidth, naturalHeight: element.naturalHeight,
    width: element.getBoundingClientRect().width, height: element.getBoundingClientRect().height,
    alt: element.getAttribute('alt'),
  }));
  assert.equal(detail.naturalWidth, sample.naturalWidth, 'Viewer opened the wrong image');
  assert.equal(detail.naturalHeight, sample.naturalHeight);
  assert.equal(detail.alt, sample.alt || sample.ariaLabel || '');
  const inspectionHeight = detail.naturalHeight * sample.inspectionWidth / detail.naturalWidth;
  assert(Math.abs(detail.width - sample.inspectionWidth) <= 1 && Math.abs(detail.height - inspectionHeight) <= 1,
    'Viewer does not expose the original image size');
  assert.equal(await image.getAttribute('src'), await enlarged.getAttribute('src'));
  await capture(page, result, 'figure-viewer-open', output);
  await tabTo(page, scroll);
  const pan = await scroll.evaluate(element => ({
    availableX: element.scrollWidth - element.clientWidth, availableY: element.scrollHeight - element.clientHeight,
  }));
  if (pan.availableX > 1 || pan.availableY > 1) {
    const horizontal = pan.availableX > 1;
    await page.keyboard.press(horizontal ? 'ArrowRight' : 'ArrowDown');
    await page.waitForFunction(({ element, horizontal }) =>
      (horizontal ? element.scrollLeft : element.scrollTop) > 0,
      { element: await scroll.elementHandle(), horizontal });
    await scroll.evaluate(element => {
      element.scrollLeft = element.scrollWidth;
      element.scrollTop = element.scrollHeight;
    });
    const end = await scroll.evaluate(element => ({ x: element.scrollLeft, y: element.scrollTop }));
    assert(Math.abs(end.x - pan.availableX) <= 1 && Math.abs(end.y - pan.availableY) <= 1,
      'Viewer cannot pan to the far image edges');
    await capture(page, result, 'figure-viewer-scrolled', output);
  }
  await page.keyboard.press('Escape');
  await dialog.waitFor({ state: 'hidden' });
  assert(await trigger.evaluate(element => element === document.activeElement), 'Escape did not restore figure control focus');
  if (result.viewport.width <= mobileLimit) await trigger.tap();
  else await trigger.click();
  await dialog.waitFor({ state: 'visible' });
  await close.click();
  await dialog.waitFor({ state: 'hidden' });
  assert(await trigger.evaluate(element => element === document.activeElement), 'Close did not restore figure control focus');
  return { index: sample.index, inlineWidth: sample.bounds.width, ...detail, pan };
}

async function checkCodes(page, result, output) {
  const longest = result.layout.longestCode;
  if (!longest) return { count: 0 };
  await page.evaluate(text => {
    const code = Array.from(document.querySelectorAll('main code')).find(element =>
      element.textContent === text && !element.closest('table, pre') && element.getClientRects().length);
    code.scrollIntoView({ block: 'center', behavior: 'instant' });
  }, longest.text);
  await capture(page, result, 'inline-code', output);
  assert.deepEqual(result.layout.overflowingCodes, [], 'Inline code overflows the content measure');
  return { count: result.layout.inlineCodeCount, longest };
}

async function checkLongInlineCode(page, result, output) {
  // The actual document may not contain an unusually long token. Insert a
  // disposable prose sample to exercise wrapping independently of its text.
  const probe = 'responsive-qa-inline-probe';
  const metrics = await page.evaluate(id => {
    const paragraph = document.createElement('p');
    paragraph.id = id;
    paragraph.append('Long inline token: ');
    const code = document.createElement('code');
    code.textContent = 'a'.repeat(120);
    paragraph.append(code);
    document.querySelector('.content-inner').append(paragraph);
    paragraph.scrollIntoView({ block: 'center', behavior: 'instant' });
    const bounds = paragraph.getBoundingClientRect();
    const lines = Array.from(code.getClientRects());
    return {
      length: code.textContent.length, lines: lines.length,
      contained: lines.every(rect => rect.left >= bounds.left - 1 && rect.right <= bounds.right + 1),
      scrollWidth: document.documentElement.scrollWidth, clientWidth: document.documentElement.clientWidth,
    };
  }, probe);
  try {
    await capture(page, result, 'inline-code-probe', output);
    assert(metrics.lines > 1 && metrics.contained, 'A long unbroken inline token does not wrap within the paragraph');
    assert.equal(metrics.scrollWidth, metrics.clientWidth, 'Long inline token creates document overflow');
    return metrics;
  } finally {
    await page.evaluate(id => document.getElementById(id).remove(), probe);
  }
}

async function checkCodeBlocks(page, result, output) {
  const blocks = result.layout.codeBlocks.filter(block => block.block.width > 0);
  assert(blocks.every(block => block.contained), 'A code block escapes the content measure');
  const wide = blocks.filter(block => block.scrollable);
  if (!wide.length) return { count: blocks.length, scrollable: 0 };
  const sample = wide.reduce((a, b) => a.region.scrollWidth - a.region.clientWidth > b.region.scrollWidth - b.region.clientWidth ? a : b);
  const block = page.locator('.content-inner pre').nth(sample.index);
  const scroll = await block.evaluate(element => {
    let region = element;
    while (!/^(auto|scroll)$/.test(getComputedStyle(region).overflowX)) region = region.parentElement;
    region.scrollIntoView({ block: 'center', behavior: 'instant' });
    region.scrollLeft = region.scrollWidth;
    return { position: region.scrollLeft, available: region.scrollWidth - region.clientWidth };
  });
  assert(scroll.position > 0 && Math.abs(scroll.position - scroll.available) <= 1, 'Code block cannot scroll to its end');
  await capture(page, result, 'code-block-scrolled', output);
  return { count: blocks.length, scrollable: wide.length, sample: scroll };
}

async function checkMobile(page, result, file, output) {
  const toggle = page.getByRole('button', { name: 'Contents', exact: true });
  const nav = page.getByRole('navigation', { name: 'Table of contents' });
  const sidebar = page.locator('.sidebar');
  assert(await toggle.isVisible(), 'Contents button missing');
  const id = await toggle.getAttribute('aria-controls');
  assert.equal(await sidebar.getAttribute('id'), id, 'Contents button does not control the sidebar');
  function expectExpanded(expected) {
    return Promise.all([
      toggle.getAttribute('aria-expanded').then(value => assert.equal(value, String(expected))),
      sidebar.isVisible().then(value => assert.equal(value, expected)),
      nav.isVisible().then(value => assert.equal(value, expected)),
    ]);
  }
  await expectExpanded(false);
  await page.keyboard.press('Tab');
  assert(await page.getByRole('link', { name: 'Skip to main content' }).evaluate(el => el === document.activeElement));
  await page.keyboard.press('Enter');
  assert(await page.locator('main').evaluate(el => el === document.activeElement));
  await opening(page, file);
  await tabTo(page, toggle);
  await page.keyboard.press('Enter');
  await expectExpanded(true);
  const link = nav.locator('a[href^="#"]:visible').first();
  await tabTo(page, link);
  await page.keyboard.press('Escape');
  await expectExpanded(false);
  assert(await toggle.evaluate(el => el === document.activeElement), 'Escape did not restore focus to Contents');
  await toggle.tap();
  await expectExpanded(true);
  const targets = await touchTargets(page);
  const sidebarBox = await sidebar.boundingBox();
  assert(sidebarBox.y >= 0 && sidebarBox.y + sidebarBox.height <= result.viewport.height + 1,
    'Open contents extends below the viewport');
  await capture(page, result, 'contents-open', output);
  // Verify a nested disclosure can be operated independently before following
  // a section link with the keyboard.
  const sectionToggle = nav.locator('button.toc-toggle:visible').first();
  if (await sectionToggle.count()) {
    await sectionToggle.tap();
    const expanded = await sectionToggle.getAttribute('aria-expanded');
    if (expanded === 'true') targets.push(...await touchTargets(page));
    await sectionToggle.tap();
    if (expanded === 'false') targets.push(...await touchTargets(page));
    assert.notEqual(await sectionToggle.getAttribute('aria-expanded'), expanded);
  }
  const undersized = targets.filter(target => target.height < touchSize - 0.1 || target.width < touchSize - 0.1);
  assert.deepEqual(undersized, [], 'Mobile contents touch target is below 44×44 CSS pixels');
  if (result.viewport.width === mobileLimit) {
    await page.mouse.click(result.viewport.width - 10, result.viewport.height / 2);
    await expectExpanded(false);
    await toggle.tap();
    await expectExpanded(true);
  }
  await page.keyboard.press('Escape');
  await expectExpanded(false);
  await page.keyboard.press('Enter');
  await expectExpanded(true);
  await tabTo(page, link);
  const href = await link.getAttribute('href');
  await page.keyboard.press('Enter');
  await expectExpanded(false);
  assert.equal(new URL(page.url()).hash, href);
  const focused = await page.evaluate(() => document.activeElement.id);
  assert.equal(focused, decodeURIComponent(href.slice(1)), 'Contents navigation did not focus the heading');
  return { targets, sidebarBox, destination: href, focused };
}

async function checkBreakpoint(page, result, file) {
  await opening(page, file);
  const toggle = page.getByRole('button', { name: 'Contents', exact: true });
  const sidebar = page.locator('.sidebar');
  await toggle.tap();
  assert(await sidebar.isVisible());
  await page.setViewportSize({ width: mobileLimit + 1, height: result.viewport.height });
  await toggle.waitFor({ state: 'hidden' });
  assert(await sidebar.isVisible(), 'Sidebar disappeared on entering desktop layout');
  await page.setViewportSize(result.viewport);
  await toggle.waitFor({ state: 'visible' });
  await sidebar.waitFor({ state: 'hidden' });
  assert.equal(await toggle.getAttribute('aria-expanded'), 'false');
  assert(await toggle.evaluate(el => el === document.activeElement), 'Viewport transition lost focus');
}

async function checkScroll(page, result, output) {
  // Discover two separated headings with room for their heading to cross the
  // fixed header. A wheel event changes document scroll without changing hash.
  const targets = await page.evaluate(() => {
    const top = document.querySelector('.navbar').getBoundingClientRect().bottom;
    const headings = Array.from(document.querySelectorAll('#TOC a[href^="#"]')).map(link => {
      const id = decodeURIComponent(link.hash.slice(1));
      const target = document.getElementById(id);
      return target && { id, y: target.getBoundingClientRect().top + scrollY };
    }).filter(Boolean).sort((a, b) => a.y - b.y);
    return headings.filter((heading, index) => heading.y > 200 &&
      heading.y < document.documentElement.scrollHeight - innerHeight &&
      (headings[index + 1]?.y ?? Infinity) > heading.y + 120)
      .slice(0, 3).map(heading => ({ ...heading, top }));
  });
  assert(targets.length >= 2, 'Need at least two separated TOC headings for scroll tracking');
  const samples = [];
  const initialHash = new URL(page.url()).hash;
  for (const target of [targets[0], targets[1], targets[0]]) {
    const location = await page.evaluate(({ id, top }) => {
      const heading = document.getElementById(id);
      // Scroll near the heading; wheel past it so it is unambiguously the
      // current section, without navigating to its fragment.
      window.scrollTo({ top: heading.getBoundingClientRect().top + scrollY - top - 120, behavior: 'instant' });
      return scrollY;
    }, target);
    const box = await page.locator('main').boundingBox();
    await page.mouse.move(Math.min(box.x + box.width / 2, result.viewport.width - 10), result.viewport.height / 2);
    await page.waitForFunction(id => decodeURIComponent(document.querySelector('#TOC a[aria-current="location"]')?.hash.slice(1) ?? '') !== id, target.id);
    await page.mouse.wheel(0, 112);
    await page.waitForFunction(({ id, y }) => {
      const current = Array.from(document.querySelectorAll('#TOC a[aria-current="location"]'));
      return scrollY > y && current.length === 1 && decodeURIComponent(current[0].hash.slice(1)) === id;
    }, { id: target.id, y: location });
    assert.equal(new URL(page.url()).hash, initialHash, 'Scrolling changed the URL fragment');
    samples.push(await page.evaluate(id => ({
      id, scrollY, headingTop: document.getElementById(id).getBoundingClientRect().top,
      current: document.querySelector('#TOC a[aria-current="location"]').getAttribute('href'),
    }), target.id));
  }
  if (result.viewport.width <= mobileLimit) await page.getByRole('button', { name: 'Contents', exact: true }).tap();
  assert(await page.locator('#TOC a[aria-current="location"]').isVisible(), 'Current section is hidden in the TOC');
  await capture(page, result, 'scroll-highlight', output);
  const style = await page.locator('#TOC a[aria-current="location"]').evaluate(element => {
    const current = getComputedStyle(element);
    const other = getComputedStyle(Array.from(document.querySelectorAll('#TOC a')).find(link => link !== element));
    return { current: current.backgroundColor, other: other.backgroundColor, border: current.borderLeftColor };
  });
  assert.notEqual(style.current, style.other, 'Current section has no distinct background highlight');
  return { samples, style };
}

async function checkFastScroll(page) {
  const initialHash = new URL(page.url()).hash;
  const samples = [];
  // Jump across many headings in one frame, move backwards, and exercise both
  // boundaries. Compute the expected link independently of observer callbacks.
  for (const fraction of [0.8, 0.2, 1, 0]) {
    await page.evaluate(fraction => {
      const limit = document.documentElement.scrollHeight - window.innerHeight;
      window.scrollTo({ top: limit * fraction, behavior: 'instant' });
    }, fraction);
    const sample = { fraction, ...await page.evaluate(currentFromGeometry) };
    await waitForCurrent(page, sample.expected);
    assert.equal(new URL(page.url()).hash, initialHash, 'Fast scrolling changed the URL fragment');
    samples.push(sample);
  }
  assert(samples[0].passed > samples[1].passed + 1, 'Scroll jump did not cross multiple headings');
  return samples;
}

async function runEdition(browser, file, edition, viewport, output) {
  const result = { edition, viewport, screenshots: [], checks: [] };
  const mobile = viewport.width <= mobileLimit;
  const context = await browser.newContext({ viewport, hasTouch: mobile, isMobile: mobile, deviceScaleFactor: 1 });
  await context.route(/^https?:/, route => route.abort());
  const page = await context.newPage();
  page.setDefaultTimeout(5000);
  page.setDefaultNavigationTimeout(30000);
  const errors = [];
  page.on('pageerror', error => errors.push(error.message));
  try {
    await opening(page, file);
    result.layout = await measure(page);
    await capture(page, result, 'opening', output);
    await check(result, 'no document horizontal overflow', () => {
      assert.equal(result.layout.scrollWidth, result.layout.clientWidth);
      assert.equal(result.layout.clientWidth, viewport.width);
    });
    await check(result, 'responsive layout', () => {
      const { nav, main, title, sidebar, tocVisible, resizer, tocToggle } = result.layout;
      assert(main.x >= 0 && main.right <= viewport.width + 1);
      if (mobile) {
        assert(!tocVisible && tocToggle === 'false', 'Mobile TOC starts expanded');
        assert.equal(resizer.width, 0);
        assert(title.y >= nav.height && title.y < nav.height + 120, 'Document title is pushed below the opening view');
      } else {
        assert(tocVisible && sidebar.width > 0 && resizer.width > 0, 'Desktop sidebar is unavailable');
        assert.equal(sidebar.position, 'sticky');
        assert(main.x >= sidebar.right);
      }
    });
    await check(result, 'figure and image containment', () => checkFigures(page, result, output));
    if (edition === 'after') {
      await opening(page, file);
      await check(result, 'natural-size figure viewer, keyboard and focus', () => checkFigureViewer(page, result, output));
    }
    await check(result, 'table containment and horizontal scrolling', () => checkTables(page, result, output));
    if (edition === 'after') await check(result, 'table scroll cue and keyboard', () => checkTableCues(page, result));
    await check(result, 'inline code containment', () => checkCodes(page, result, output));
    if (mobile) await check(result, 'long inline code wrapping probe', () => checkLongInlineCode(page, result, output));
    await check(result, 'code block containment and horizontal scrolling', () => checkCodeBlocks(page, result, output));
    await opening(page, file);
    if (mobile) await check(result, 'mobile contents keyboard, focus and touch', () => checkMobile(page, result, file, output));
    if (edition === 'after' && viewport.width === mobileLimit) await check(result, 'live breakpoint transition', () => checkBreakpoint(page, result, file));
    if (edition === 'after' || await page.locator('#TOC a[aria-current]').count()) {
      await opening(page, file);
      await check(result, 'real scroll current-section tracking', () => checkScroll(page, result, output));
      await opening(page, file);
      await check(result, 'fast scroll jumps and document boundaries', () => checkFastScroll(page));
    }
    if (!mobile) {
      await opening(page, file);
      await check(result, 'desktop keyboard contents', async () => {
        const toggle = page.locator('#TOC button.toc-toggle:visible').first();
        if (!await toggle.count()) return { skipped: 'No nested subsections' };
        await tabTo(page, toggle);
        const before = await toggle.getAttribute('aria-expanded');
        await page.keyboard.press('Enter');
        assert.notEqual(await toggle.getAttribute('aria-expanded'), before);
        const id = await toggle.getAttribute('aria-controls');
        assert.equal(await toggle.getAttribute('aria-expanded'), String(await page.locator(`[id="${id}"]`).isVisible()));
      });
      if ([1101, 1440].includes(viewport.width)) await check(result, 'desktop sidebar resizing', async () => {
        const resizer = await page.locator('.sidebar-resizer').boundingBox();
        const sidebar = page.locator('.sidebar');
        const initial = await sidebar.boundingBox();
        await page.mouse.move(resizer.x + resizer.width / 2, 200);
        await page.mouse.down();
        await page.mouse.move(resizer.x + resizer.width / 2 + 60, 200, { steps: 4 });
        await page.mouse.up();
        const final = await sidebar.boundingBox();
        assert(final.width > initial.width, 'Sidebar did not respond to drag');
        await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
        const layout = await measure(page);
        assert.equal(layout.scrollWidth, layout.clientWidth, 'Sidebar resize causes document overflow');
        assert(layout.images.filter(image => image.bounds.width > 0).every(image => image.contained),
          'Sidebar resize causes image overflow');
        if (edition === 'after') assert(layout.images.filter(image => image.bounds.width > 0)
          .every(image => image.expand === !!needsExpansion(image, layout, viewport.width)),
          'Figure expansion controls did not update after sidebar resizing');
        return { before: initial.width, after: final.width, scrollWidth: layout.scrollWidth,
          innerWidth: layout.inner.clientWidth, expandable: layout.images.filter(image => image.expand).length };
      });
    }
  } catch (error) {
    result.checks.push({ name: 'load and measure', status: 'fail', detail: error.message });
  } finally {
    result.pageErrors = errors;
    await context.close();
  }
  return result;
}

async function checkNoScriptFigures(page, layout, scripted, viewport, output) {
  const semantics = layout => ({
    figures: layout.figures.map(figure => ({ id: figure.id, captions: figure.captions.map(caption => caption.text) })),
    images: layout.images.map(image => ({
      alt: image.alt, ariaLabel: image.ariaLabel, figure: image.figure, originalLink: image.originalLink,
      naturalWidth: image.naturalWidth, naturalHeight: image.naturalHeight,
    })),
  });
  assert.deepEqual(semantics(layout), semantics(scripted), 'Image, caption, or link semantics changed after enhancement');
  assert.equal(layout.scrollWidth, viewport.width, 'No-JavaScript page has document overflow');
  assert(layout.figures.every(figure => figure.contained), 'No-JavaScript figure or caption is outside the content measure');
  const eligible = viewport.width <= narrowLimit ? scripted.images.filter(image =>
    needsExpansion(image, scripted, viewport.width) && image.nativeFallback &&
    image.naturalWidth > layout.inner.clientWidth + 1) : [];
  if (!eligible.length) return { count: layout.images.length, scrollable: 0 };
  const samples = layout.images.filter(image => eligible.some(eligible => eligible.index === image.index) &&
    image.region && image.region.scrollWidth > image.region.clientWidth + 1);
  assert(samples.length, 'Scaled-down images have no native no-JavaScript scrolling fallback');
  assert(await page.locator('.figure-fallback-hint').isVisible(), 'No-JavaScript scrolling guidance is missing');
  const sample = samples[0];
  const image = page.locator('.content-inner img').nth(sample.index);
  const region = await image.evaluateHandle(element => {
    let node = element.parentElement;
    while (!/^(auto|scroll)$/.test(getComputedStyle(node).overflowX)) node = node.parentElement;
    return node;
  });
  assert(sample.bounds.width >= sample.naturalWidth - 1, 'No-JavaScript fallback image is downscaled');
  assert(sample.region.x >= layout.inner.x - 1 && sample.region.right <= layout.inner.right + 1,
    'No-JavaScript image scroll region escapes the content measure');
  // Chromium allows scrollable, otherwise non-interactive regions into the
  // natural tab order. Move to the first fallback and test the actual keyboard.
  await tabTo(page, region.asElement());
  await region.evaluate(element => {
    element.scrollIntoView({ block: 'center', behavior: 'instant' });
    element.scrollLeft = 0;
  });
  await page.screenshot({ path: path.join(output, `after-${viewport.width}-no-js-figure.png`) });
  await page.keyboard.press('ArrowRight');
  // The keyboard action animates scrolling. With JavaScript disabled a
  // page-side requestAnimationFrame polling function cannot run.
  await page.waitForTimeout(200);
  assert(await region.evaluate(element => element.scrollLeft > 0),
    'No-JavaScript figure does not scroll with the keyboard');
  const pan = await region.evaluate(element => {
    const keyboardScroll = element.scrollLeft;
    const available = element.scrollWidth - element.clientWidth;
    const caption = element.querySelector('figcaption');
    const before = caption?.getBoundingClientRect().x;
    element.scrollLeft = element.scrollWidth;
    return { keyboardScroll, end: element.scrollLeft, available, captionBefore: before,
      captionAfter: caption?.getBoundingClientRect().x };
  });
  assert(Math.abs(pan.end - pan.available) <= 1, 'No-JavaScript figure cannot scroll to its last edge');
  if (pan.captionBefore !== undefined) assert(Math.abs(pan.captionBefore - pan.captionAfter) <= 1,
    'No-JavaScript image scrolling displaces the caption');
  await page.screenshot({ path: path.join(output, `after-${viewport.width}-no-js-figure-scrolled.png`) });
  return { count: layout.images.length, scrollable: samples.length, index: sample.index, ...pan };
}

async function withoutJavaScript(browser, file, viewport, scripted, output) {
  const mobile = viewport.width <= mobileLimit;
  const context = await browser.newContext({ viewport, hasTouch: mobile, isMobile: mobile, javaScriptEnabled: false });
  try {
    await context.route(/^https?:/, route => route.abort());
    const page = await context.newPage();
    page.setDefaultTimeout(5000);
    await page.goto(pathToFileURL(file).href);
    await page.evaluate(() => document.fonts.ready);
    const layout = await measure(page);
    const nav = page.getByRole('navigation', { name: 'Table of contents' });
    assert(await nav.isVisible());
    const link = nav.locator('a[href^="#"]').first();
    await tabTo(page, link);
    const destination = await link.getAttribute('href');
    await page.keyboard.press('Enter');
    assert.equal(new URL(page.url()).hash, destination);
    const figures = await checkNoScriptFigures(page, layout, scripted, viewport, output);
    return { status: 'pass', destination, figures };
  } catch (error) { return { status: 'fail', detail: error.message }; }
  finally { await context.close(); }
}

function compareDesktop(before, after) {
  const comparison = { unchanged: {}, differences: {} };
  const fields = {
    nav: ['colour', 'background', 'fontSize'],
    title: ['colour', 'fontSize'],
    sectionHeading: ['colour', 'fontSize'],
    sidebar: ['x', 'width', 'background'],
    main: ['x', 'width', 'colour', 'background'],
  };
  for (const [element, properties] of Object.entries(fields)) {
    for (const property of properties) {
      const previous = before.layout?.[element]?.[property];
      const current = after.layout?.[element]?.[property];
      const key = `${element}.${property}`;
      if (previous !== undefined && previous === current) comparison.unchanged[key] = current;
      else comparison.differences[key] = { before: previous, after: current };
    }
  }
  comparison.status = Object.keys(comparison.differences).length ? 'fail' : 'pass';
  return comparison;
}

// Exercise cases not guaranteed to appear in the selected document while
// using exactly the CSS and scripts of its rendered HTML.
function fixtureHTML(html) {
  const svg = (width, height) => {
    const dimensions = width ? `width="${width}" height="${height}"` : '';
    const markup = `<svg xmlns="http://www.w3.org/2000/svg" ${dimensions} viewBox="0 0 920 180">
      <rect width="920" height="180" fill="#dbeafe"/>
      <text x="12" y="95" font-size="24">Left edge</text>
      <text x="790" y="95" font-size="24">Right edge</text></svg>`;
    return 'data:image/svg+xml,' + encodeURIComponent(markup);
  };
  const wide = svg(920, 180);
  const viewBox = svg(null, null);
  const small = svg(120, 24);
  const fragment = `<section id="responsive-figure-fixtures">
      <figure id="qa-captioned"><img src="${wide}" alt="Detailed chart" width="920" height="180">
        <figcaption>Chart caption with <a href="#qa-link-target">a link</a>.</figcaption></figure>
      <p id="qa-standalone"><img src="${wide}" role="img" alt="Standalone chart"></p>
      <p id="qa-after-math"><span class="math display">x = 1</span>
        <img src="${wide}" role="img" alt="Chart following a display equation"></p>
      <figure id="qa-viewbox"><img src="${viewBox}" alt="ViewBox-only chart" style="width: 100%">
        <figcaption>Chart without intrinsic width or height attributes.</figcaption></figure>
      <figure id="qa-linked"><a href="#qa-link-target"><img src="${wide}" alt="Linked chart"></a>
        <figcaption>Linked chart.</figcaption></figure>
      <figure id="qa-small"><img src="${small}" alt="Small chart"><figcaption>Small chart.</figcaption></figure>
      <p id="qa-decorative"><img src="${wide}" alt=""></p>
      <p id="qa-inline">Inline content <img src="${small}" alt="Inline marker"> and text.</p>
      <p id="qa-link-target" tabindex="-1">Link destination.</p>
    </section>`;
  const marker = '<div class="content-inner">';
  assert(html.includes(marker), 'Could not insert figure fixture into published template');
  return html.replace(marker, marker + fragment);
}

async function checkFigureFixtures(browser, file, output) {
  const fixture = path.join(output, 'figure-fixture.html');
  fs.writeFileSync(fixture, fixtureHTML(fs.readFileSync(file, 'utf8')));
  const url = pathToFileURL(fixture).href;
  const report = [];
  for (const width of [390, 769]) {
    const viewport = { width, height: 900 };
    const context = await browser.newContext({ viewport });
    await context.route(/^https?:/, route => route.abort());
    const page = await context.newPage();
    const result = { viewport, checks: [], edition: 'after', screenshots: [] };
    report.push(result);
    try {
      await page.goto(url, { waitUntil: 'load' });
      await page.waitForSelector('#TOC.collapsible-ready', { state: 'attached' });
      await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
      await check(result, 'linked, standalone, viewBox-only and excluded images', async () => {
        const fixture = page.locator('#responsive-figure-fixtures');
        const metrics = await fixture.locator('img').evaluateAll(elements => elements.map(image => {
          const owner = image.closest('figure, p');
          const control = owner.querySelector('.figure-expand');
          return {
            id: owner.id, alt: image.getAttribute('alt'), width: image.getBoundingClientRect().width,
            naturalWidth: image.naturalWidth, control: !!control?.getClientRects().length,
            link: image.closest('a')?.getAttribute('href') ?? null,
            contained: image.getBoundingClientRect().right <= owner.getBoundingClientRect().right + 1,
          };
        }));
        assert(metrics.every(image => image.contained && image.naturalWidth > 0),
          'Fixture image is broken or escapes its container');
        for (const id of ['qa-captioned', 'qa-standalone', 'qa-after-math']) {
          assert(metrics.find(image => image.id === id).control, `${id} has no inspection control`);
        }
        for (const id of ['qa-linked', 'qa-small', 'qa-decorative', 'qa-inline']) {
          assert(!metrics.find(image => image.id === id).control, `${id} gains an unnecessary inspection control`);
        }
        const viewBox = metrics.find(image => image.id === 'qa-viewbox');
        assert(viewBox.control, 'ViewBox-only SVG loses the inspection control');
        await fixture.locator('#qa-viewbox .figure-expand').click();
        const enlarged = page.locator('.figure-viewer-image');
        await enlarged.evaluate(image => image.decode());
        assert(Math.abs((await enlarged.boundingBox()).width - 920) <= 1,
          'ViewBox-only SVG cannot be viewed at its drawing width');
        await page.keyboard.press('Escape');
        await page.locator('.figure-viewer').waitFor({ state: 'hidden' });
        const linked = fixture.locator('#qa-linked a');
        await linked.focus();
        await page.keyboard.press('Enter');
        assert.equal(new URL(page.url()).hash, '#qa-link-target');
        return metrics;
      });
      await check(result, 'print hides controls and keeps figure content', async () => {
        await page.emulateMedia({ media: 'print' });
        const fixture = page.locator('#responsive-figure-fixtures');
        assert.equal(await fixture.locator('.figure-expand:visible').count(), 0);
        assert.equal(await page.locator('.table-scroll-hint:visible').count(), 0);
        assert(await fixture.locator('#qa-captioned figcaption').isVisible());
        const layout = await measure(page);
        assert(layout.images.every(image => image.contained), 'Print figure escapes the content measure');
        await fixture.locator('#qa-captioned').scrollIntoViewIfNeeded();
        const filename = `figure-fixture-${width}-print.png`;
        await page.screenshot({ path: path.join(output, filename) });
        result.screenshots.push(filename);
      });
    } finally {
      await context.close();
    }
    const noJS = await browser.newContext({ viewport, javaScriptEnabled: false });
    try {
      const page = await noJS.newPage();
      await page.goto(url, { waitUntil: 'load' });
      await check(result, 'standalone figure no-JavaScript keyboard scrolling', async () => {
        const standalone = page.locator('#qa-standalone');
        const metrics = await standalone.evaluate(element => ({
          available: element.scrollWidth - element.clientWidth,
          width: element.querySelector('img').getBoundingClientRect().width,
        }));
        assert(metrics.available > 0 && Math.abs(metrics.width - 920) <= 1,
          'Standalone no-JavaScript image lacks full-size scrolling');
        await tabTo(page, standalone);
        await page.keyboard.press('ArrowRight');
        await page.waitForTimeout(200);
        assert(await standalone.evaluate(element => element.scrollLeft > 0),
          'Standalone no-JavaScript image does not scroll with the keyboard');
        return { ...metrics, keyboardScroll: await standalone.evaluate(element => element.scrollLeft) };
      });
      await check(result, 'linked image usable without JavaScript', async () => {
        const linked = page.locator('#qa-linked a');
        await linked.focus();
        await page.keyboard.press('Enter');
        assert.equal(new URL(page.url()).hash, '#qa-link-target');
        assert.equal(await page.locator('#qa-linked img').getAttribute('alt'), 'Linked chart');
      });
      await check(result, 'viewBox-only fallback remains contained without JavaScript', async () => {
        const viewBox = page.locator('#qa-viewbox img');
        const metrics = await viewBox.evaluate(image => ({
          naturalWidth: image.naturalWidth, displayedWidth: image.getBoundingClientRect().width,
          pageWidth: document.documentElement.scrollWidth,
        }));
        assert(metrics.naturalWidth > 0 && metrics.displayedWidth >= metrics.naturalWidth - 1);
        assert.equal(metrics.pageWidth, width);
        return metrics;
      });
    } finally {
      await noJS.close();
    }
  }
  return report;
}

(async () => {
  const [beforeFile, afterFile, output] = process.argv.slice(2);
  if (!afterFile || !output) throw Error('Supply before (or empty), after and output paths via responsive.py');
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const report = { playwright: require('playwright/package.json').version, chromium: browser.version(), runs: [], desktopComparison: [] };
  try {
    for (const viewport of viewports) {
      const before = beforeFile ? await runEdition(browser, beforeFile, 'before', viewport, output) : null;
      if (before) report.runs.push(before);
      const after = await runEdition(browser, afterFile, 'after', viewport, output);
      report.runs.push(after);
      if (before && viewport.width > mobileLimit) report.desktopComparison.push({ viewport, ...compareDesktop(before, after) });
      after.noJavaScript = await withoutJavaScript(browser, afterFile, viewport, after.layout, output);
      console.log(`${viewport.width}px: ${after.checks.filter(check => check.status === 'pass').length}/${after.checks.length} checks passed; no-JavaScript ${after.noJavaScript.status}`);
      for (const check of after.checks.filter(check => check.status === 'fail')) console.log(`  FAIL ${check.name}: ${check.detail}`);
      if (after.noJavaScript.status === 'fail') console.log(`  FAIL no-JavaScript: ${after.noJavaScript.detail}`);
    }
    report.figureFixtures = await checkFigureFixtures(browser, afterFile, output);
    for (const result of report.figureFixtures) {
      for (const check of result.checks.filter(check => check.status === 'fail')) console.log(`  FAIL ${result.viewport.width}px fixture ${check.name}: ${check.detail}`);
    }
  } finally {
    await browser.close();
    fs.writeFileSync(path.join(output, 'results.json'), JSON.stringify(report, null, 2) + '\n');
  }
  const failures = [...report.runs.filter(run => run.edition === 'after'), ...report.figureFixtures].flatMap(run =>
    [...run.checks, run.noJavaScript].filter(check => check?.status === 'fail'));
  process.exitCode = failures.length || report.desktopComparison.some(comparison => comparison.status === 'fail') ? 1 : 0;
})().catch(error => { console.error(error); process.exitCode = 1; });
