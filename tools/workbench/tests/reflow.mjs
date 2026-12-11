import { chromium, firefox, webkit } from 'playwright';
import assert from 'node:assert/strict';
import { mkdir, writeFile } from 'node:fs/promises';
import { appURL } from './browser-support.mjs';
const engine = process.env.TEST_BROWSER || 'chromium';
const type = { chromium, chrome: chromium, firefox, webkit }[engine];
if (!type) throw new Error('TEST_BROWSER must be chromium, chrome, firefox or webkit.');
const out = process.env.WORKBENCH_OUTPUT || `test-results/workbench-reflow/${engine}`;
await mkdir(out, { recursive: true });
const browser = await type.launch({ headless: true, ...(engine === 'chrome' ? { channel: 'chrome' } : {}) });
const results = [];
try {
  const page = await browser.newPage({ viewport: { width: 320, height: 640 } });
  await page.goto(appURL('workbench/'));
  const start = page.locator('.start-guide');
  const actions = [
    start.getByRole('button', { name: 'Describe my task', exact: true }),
    start.getByRole('link', { name: 'Or try the fictional example', exact: true }),
    start.getByText('Use fictional or non-sensitive notes. Nothing saves automatically. Save a local draft before leaving.', { exact: true }),
  ];
  await start.waitFor({ state: 'visible' });
  const bounds = await Promise.all(actions.map(action => action.boundingBox()));
  const viewport = await page.evaluate(() => ({
    width: innerWidth,
    height: innerHeight,
    scrollWidth: document.documentElement.scrollWidth,
    scrollY,
  }));
  const warning = bounds[2];
  const spaceBelowWarning = warning && viewport.height - warning.y - warning.height;
  await writeFile(`${out}/short-start.json`, JSON.stringify({ engine, version: browser.version(), viewport, bounds, spaceBelowWarning }, null, 2));
  await page.screenshot({ path: `${out}/320-short-start.png` });
  assert.equal(viewport.scrollY, 0, 'start must be checked before scrolling');
  assert.equal(viewport.scrollWidth, viewport.width, 'short start must reflow without horizontal scrolling');
  for (const box of bounds) {
    assert.ok(box && box.x >= 0 && box.y >= 0 && box.x + box.width <= viewport.width && box.y + box.height <= viewport.height,
      `${engine}: both start actions and the full warning must fit at 320 x 640`);
  }
  assert.ok(spaceBelowWarning >= 24, `${engine}: expected at least 24 CSS pixels below the warning, measured ${spaceBelowWarning}`);
  await page.close();

  for (const width of [320, 390]) for (const textSize of [100, 200]) {
    const context = await browser.newContext({ viewport: { width, height: 900 } });
    const page = await context.newPage();
    await page.goto(appURL('workbench/'));
    await page.locator('#workbench').waitFor({ state: 'visible' });
    await page.evaluate(size => { document.documentElement.style.fontSize = `${size}%`; }, textSize);
    const dimensions = await page.evaluate(() => {
      const file = document.querySelector('#reopen-draft');
      const button = getComputedStyle(file, '::file-selector-button');
      return { viewport: innerWidth, scroll: document.documentElement.scrollWidth, fileName: file.labels[0]?.textContent, nativeButton: { whiteSpace: button.whiteSpace, maxWidth: button.maxWidth, overflowWrap: button.overflowWrap }, inputWithinViewport: file.getBoundingClientRect().right <= innerWidth };
    });
    results.push({ width, textSize, ...dimensions });
    await writeFile(`${out}/results.json`, JSON.stringify({ engine, cases: results }, null, 2));
    await page.locator('.draft-tools').screenshot({ path: `${out}/${width}-text-${textSize}.png` });
    assert.equal(dimensions.scroll, dimensions.viewport, `${engine}: ${width}px at ${textSize}% text must not make the page overflow`);
    assert.equal(dimensions.fileName, 'Reopen draft');
    assert.equal(dimensions.inputWithinViewport, true);
    // Native shadow button geometry is not exposed. Check the applied wrapping
    // mechanism; retain screenshots for visual review of the actual label.
    if (textSize === 200) {
      assert.equal(dimensions.nativeButton.whiteSpace, 'normal');
      assert.equal(dimensions.nativeButton.maxWidth, '100%');
      assert.equal(dimensions.nativeButton.overflowWrap, 'anywhere');
    }
    for (let index = 0; index < 6; index++) {
      await page.locator('#steps button').nth(index).click();
      assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width, `step ${index + 1} reflows`);
    }
    await context.close();
  }
  console.log(`${engine}: short start fits with ${spaceBelowWarning.toFixed(1)}px below the warning. Reflow passed (${results.length} combinations, all six steps).`);
} finally { await browser.close(); }
