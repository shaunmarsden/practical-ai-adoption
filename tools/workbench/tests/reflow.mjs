import { chromium, firefox, webkit } from 'playwright';
import assert from 'node:assert/strict';
import { mkdir, readFile, writeFile } from 'node:fs/promises';
import { appURL } from './browser-support.mjs';
const engine = process.env.TEST_BROWSER || 'chromium';
const type = { chromium, chrome: chromium, firefox, webkit }[engine];
if (!type) throw new Error('TEST_BROWSER must be chromium, chrome, firefox or webkit.');
const out = process.env.WORKBENCH_OUTPUT || `test-results/workbench-reflow/${engine}`;
await mkdir(out, { recursive: true });
const browser = await type.launch({ headless: true, ...(engine === 'chrome' ? { channel: 'chrome' } : {}) });
const results = [];

async function saveFile(page, button) {
  const pending = page.waitForEvent('download');
  await page.getByRole('button', { name: button, exact: true }).click();
  const download = await pending;
  return { name: download.suggestedFilename(), mimeType: 'application/json', buffer: await readFile(await download.path()) };
}

async function checkReopenLinks(page, links) {
  const work = page.locator('#work');
  const observation = page.locator('#result-C3-expected');
  const resumeResults = page.locator('#resume-test-results');
  assert.equal(await resumeResults.isVisible(), false, 'the recovery shortcut starts hidden');
  const readNotes = async () => [await work.inputValue(), await observation.inputValue()];
  const saved = ['FICTIONAL: Birch Quay allotment rota', 'FICTIONAL: count rota gaps before a trial'];
  const newer = ['FICTIONAL: newer allotment notes', 'FICTIONAL: newer test expectations'];
  await work.fill(saved[0]);
  await observation.fill(saved[1]);
  const files = [await saveFile(page, 'Save draft'), await saveFile(page, 'Save results JSON')];
  await work.fill(newer[0]);
  await observation.fill(newer[1]);

  let choice = 'dismiss';
  const dialogs = [];
  page.on('dialog', async dialog => {
    dialogs.push(dialog.type());
    await dialog[dialog.type() === 'confirm' ? choice : 'dismiss']();
  });
  const destinations = [
    { id: 'reopen-draft', status: '#draft-status', rejected: /Could not reopen draft/, opened: /Draft reopened locally/ },
    { id: 'reopen-test-results', status: '#test-results-status', rejected: /Could not reopen results/, opened: /Local test observations reopened/ },
  ];
  const expected = [...newer];
  for (const [index, { id, status, rejected, opened }] of destinations.entries()) {
    choice = 'dismiss';
    const picker = page.locator(`#${id}`);
    const message = page.locator(status);
    if (index === 1) {
      assert.equal(await page.evaluate(() => document.activeElement.id), 'step-0', 'reopening a draft focuses step 1');
      const box = await resumeResults.boundingBox();
      assert.ok(box && box.x >= 0 && box.x + box.width <= 320 && box.y >= 0 &&
        box.y + box.height <= 640 && box.height >= 44, 'the recovery shortcut is visible beside the reopened draft');
      await page.screenshot({ path: `${out}/320-reopen-results-after-draft.png` });
    }
    await (index === 0 ? links[0] : resumeResults).focus();
    await page.keyboard.press('Enter');
    await page.waitForURL(`**/#${id}`);
    assert.equal(await page.evaluate(() => document.activeElement.id), id, 'Enter focuses the corresponding picker');
    const label = await page.locator(`label[for="${id}"]`).boundingBox();
    const input = await picker.boundingBox();
    assert.ok(label && label.y >= 0 && input && input.y + input.height <= 640, 'jump shows the picker and its label');
    assert.deepEqual(await readNotes(), expected, 'following a reopen link preserves both sets of notes');
    assert.equal(dialogs.length, index * 2, 'a jump opens neither a native warning nor a replacement prompt');

    const pending = page.waitForEvent('filechooser');
    await page.keyboard.press('Space');
    const chooser = await pending;
    assert.equal(await chooser.element().getAttribute('id'), id);
    await chooser.setFiles(files[1 - index]);
    await message.filter({ hasText: rejected }).waitFor();
    assert.deepEqual(await readNotes(), expected, 'rejecting the other JSON preserves both sets of notes');
    assert.equal(dialogs.length, index * 2, 'wrong-file rejection needs no confirmation');

    await picker.setInputFiles(files[index]);
    await message.filter({ hasText: /Reopening cancelled/ }).waitFor();
    assert.deepEqual(await readNotes(), expected, 'cancelling replacement preserves both sets of notes');
    if (index === 0) assert.equal(await resumeResults.isVisible(), false, 'cancelling the draft reopen leaves the shortcut hidden');

    choice = 'accept';
    await picker.setInputFiles(files[index]);
    await message.filter({ hasText: opened }).waitFor();
    expected[index] = saved[index];
    assert.deepEqual(await readNotes(), expected, 'reopening replaces only its own set of notes');
  }
  await links[1].focus();
  await page.keyboard.press('Enter');
  assert.equal(await page.evaluate(() => document.activeElement.id), 'reopen-test-results', 'opening link also reaches the results picker');
  assert.deepEqual(dialogs, ['confirm', 'confirm', 'confirm', 'confirm']);
}

async function checkDraftControlLinks(page) {
  await page.goto(appURL('workbench/'));
  await page.getByRole('button', { name: 'Describe my task', exact: true }).click();
  const observation = page.locator('#result-C3-expected');
  const observationNote = 'FICTIONAL: check tool tags before the trial';
  await observation.fill(observationNote);
  const draftState = page.locator('#changes-status');
  const resultState = page.locator('#test-results-changes');
  const save = page.getByRole('button', { name: 'Save draft', exact: true });
  const draftStatus = page.locator('#draft-status');
  const readNotes = () => page.locator('#panels [name]').evaluateAll(fields =>
    Object.fromEntries(fields.map(field => [field.name, field.value])));
  const downloads = [];
  const dialogs = [];
  page.on('download', file => downloads.push(file.suggestedFilename()));
  page.on('dialog', async dialog => {
    dialogs.push(dialog.type());
    await dialog.dismiss();
  });

  const shots = [
    { field: '#work', note: 'FICTIONAL: Red Cove tool library stock check', area: '#panels', name: 'first-field' },
    { field: '#issues', note: 'FICTIONAL: Red Cove counts are incomplete', area: '#notes > .actions', name: 'later-field' },
  ];
  for (const [index, { field, note, area, name }] of shots.entries()) {
    if (index === 1) await page.getByRole('button', { name: '4. Measure results' }).click();
    const input = page.locator(field);
    await input.fill(note);
    await input.evaluate(el => el.scrollIntoView({ block: 'center' }));
    const snapshot = await readNotes();
    assert.equal(snapshot[field.slice(1)], note);
    const beforeStatus = await draftStatus.textContent();
    assert.equal(await draftState.getAttribute('data-changed'), 'true');
    const link = page.locator(area).getByRole('link', { name: 'Go to draft controls', exact: true });
    const bounds = await link.boundingBox();
    assert.ok(bounds && bounds.x >= 0 && bounds.x + bounds.width <= 320 && bounds.y >= 0 &&
      bounds.y + bounds.height <= 640 && bounds.height >= 44, `${name}: the jump fits on screen`);
    await page.screenshot({ path: `${out}/320-draft-${name}.png` });

    if (index === 0) {
      await link.focus();
      await page.keyboard.press('Enter');
    } else {
      await link.click();
    }
    await page.waitForURL('**/#save-draft');
    assert.equal(await save.evaluate(el => document.activeElement === el), true, 'jump focuses the existing Save draft button');
    assert.equal(downloads.length, index, 'jump requests no download');
    assert.equal(await draftStatus.textContent(), beforeStatus, 'jump does not announce a new save');
    assert.equal(await draftState.getAttribute('data-changed'), 'true', 'jump does not change the save checkpoint');
    assert.deepEqual(await readNotes(), snapshot, 'jump preserves all workflow notes');
    assert.equal(await observation.inputValue(), observationNote, 'jump preserves the separate test observations');
    assert.match(await resultState.textContent(), /edits are only in this page/);

    const pending = page.waitForEvent('download');
    await page.keyboard.press('Enter');
    const file = await pending;
    assert.equal(file.suggestedFilename(), 'ai-adoption-workbench-draft.json');
    const payload = JSON.parse(await readFile(await file.path(), 'utf8'));
    assert.deepEqual(payload.notes, snapshot, 'the separate save action downloads all current workflow notes');
    assert.equal(await draftState.getAttribute('data-changed'), 'false');
    assert.equal(await observation.inputValue(), observationNote);
    assert.match(await resultState.textContent(), /edits are only in this page/, 'saving the draft leaves the observations unsaved');
  }
  assert.deepEqual(downloads, ['ai-adoption-workbench-draft.json', 'ai-adoption-workbench-draft.json']);
  assert.deepEqual(dialogs, [], 'no leave or replacement prompt appeared');
}

async function checkResultsSaveLink(page) {
  await page.goto(appURL('workbench/'));
  await page.getByRole('button', { name: 'Describe my task', exact: true }).click();
  const work = page.locator('#work');
  const workflowNote = 'FICTIONAL: West Fen library queue notes';
  await work.fill(workflowNote);
  const activeCase = page.locator('fieldset').filter({ has: page.locator('#case-C3') });
  const expected = activeCase.getByRole('textbox', { name: 'Expected behaviour and unacceptable result' });
  const actual = activeCase.getByRole('textbox', { name: 'What actually happened' });
  const expectedNote = 'FICTIONAL: Every ticket names a collection desk.';
  const actualNote = 'FICTIONAL: One ticket omitted the desk.';
  await activeCase.getByLabel('Reported status').selectOption('Observed - problem (reported)');
  await expected.fill(expectedNote);
  await actual.fill(actualNote);
  const link = activeCase.getByRole('link', { name: 'Go to results save controls', exact: true });
  for (const field of [expected, actual]) {
    await field.evaluate(el => el.scrollIntoView({ block: 'center' }));
    const box = await link.boundingBox();
    assert.ok(box && box.y >= 0 && box.y + box.height <= 640 && box.height >= 44,
      'results save link fits while editing the expectation or observation');
  }
  await page.screenshot({ path: `${out}/320-results-save-link.png` });

  const downloads = [];
  page.on('download', file => downloads.push(file.suggestedFilename()));
  const resultState = page.locator('#test-results-changes');
  const draftState = page.locator('#changes-status');
  await link.focus();
  await page.keyboard.press('Enter');
  await page.waitForURL('**/#save-test-results');
  const save = page.getByRole('button', { name: 'Save results JSON', exact: true });
  assert.equal(await save.evaluate(el => el === document.activeElement), true, 'the link focuses the existing results save button');
  assert.deepEqual(downloads, [], 'following the link does not request a download');
  assert.equal(await work.inputValue(), workflowNote);
  assert.equal(await expected.inputValue(), expectedNote);
  assert.equal(await actual.inputValue(), actualNote);
  assert.match(await resultState.textContent(), /edits are only in this page/);
  assert.equal(await draftState.getAttribute('data-changed'), 'true');

  const pending = page.waitForEvent('download');
  await page.keyboard.press('Enter');
  const file = await pending;
  const results = JSON.parse(await readFile(await file.path(), 'utf8'));
  const observation = results.cases.find(entry => entry.id === 'C3');
  assert.equal(observation?.status, 'Observed - problem (reported)');
  assert.equal(observation.expected, expectedNote);
  assert.equal(observation.actual, actualNote);
  assert.ok(!Object.hasOwn(results, 'notes') && !JSON.stringify(results).includes(workflowNote));
  assert.match(await resultState.textContent(), /No newer test-result edits/);
  assert.equal(await draftState.getAttribute('data-changed'), 'true', 'saving results leaves workflow edits unsaved');
  assert.equal(await work.inputValue(), workflowNote);
  const draft = JSON.parse((await saveFile(page, 'Save draft')).buffer.toString('utf8'));
  assert.equal(draft.notes.work, workflowNote);
  assert.ok(!Object.hasOwn(draft, 'cases') && !JSON.stringify(draft).includes(actualNote));
  assert.deepEqual(downloads, ['ai-adoption-test-results.json', 'ai-adoption-workbench-draft.json']);
}

async function checkDecisionExportLinks() {
  const cases = [
    {
      name: 'no-trial', work: 'FICTIONAL: Birchmere Archive checks the room noticeboard.',
      decision: 'Use a non-AI route', rationale: 'A written checklist covers the work. No trial took place.',
      next: 'Keep the written checklist and share the reasons with the team.',
      target: 'export', label: 'Export text record', filename: 'ai-adoption-decision-record.txt',
    },
    {
      name: 'pilot', work: 'FICTIONAL: Alderwash Tool Library checks shelf labels.',
      decision: 'Gather evidence, repeat or narrow', rationale: 'One reported check went well. Another missed an unresolved label fault.',
      next: 'Ask a reviewer to inspect the notes and observations. No expansion decision.',
      target: 'export-review-pack', label: 'Export complete review pack', filename: 'ai-adoption-complete-review-pack.txt',
    },
  ];
  const success = 'FICTIONAL: The check caught a duplicated shelf label.';
  const problem = 'FICTIONAL: The check missed one incorrect shelf label.';
  for (const scenario of cases) {
    const page = await browser.newPage({ viewport: { width: 320, height: 640 } });
    try {
      await page.goto(appURL('workbench/'));
      await page.getByRole('button', { name: 'Describe my task', exact: true }).click();
      const options = page.locator('#decision-exports');
      const summary = options.getByText('See export options', { exact: true });
      assert.equal(await summary.isVisible(), false, 'export options belong to the decision step');
      await page.locator('#work').fill(scenario.work);
      if (scenario.name === 'pilot') {
        await page.locator('#result-C2-status').selectOption('Observed - acceptable (reported)');
        await page.locator('#result-C2-actual').fill(success);
        await page.locator('#result-C3-status').selectOption('Observed - problem (reported)');
        await page.locator('#result-C3-actual').fill(problem);
      }
      await page.getByRole('button', { name: '6. Record a human decision' }).click();
      await page.locator('#decision').selectOption(scenario.decision);
      await page.locator('#rationale').fill(scenario.rationale);
      const next = page.locator('#next');
      await next.fill(scenario.next);
      await next.evaluate(el => el.scrollIntoView({ block: 'center' }));
      const bounds = await summary.boundingBox();
      assert.ok(bounds && bounds.x >= 0 && bounds.x + bounds.width <= 320 && bounds.y >= 0 &&
        bounds.y + bounds.height <= 640 && bounds.height >= 44, 'export options fit beside the final editing position');
      await page.screenshot({ path: `${out}/320-export-${scenario.name}.png` });

      const downloads = [];
      page.on('download', file => downloads.push(file.suggestedFilename()));
      const link = options.getByRole('link', { name: scenario.label, exact: true });
      const button = page.getByRole('button', { name: scenario.label, exact: true });
      assert.equal(await link.isVisible(), false);
      await summary.focus();
      await page.keyboard.press('Enter');
      await link.waitFor({ state: 'visible' });
      await link.focus();
      await page.keyboard.press('Enter');
      await page.waitForURL(`**/#${scenario.target}`);
      assert.equal(await button.evaluate(el => document.activeElement === el), true, 'link focuses its matching export button');
      assert.deepEqual(downloads, [], 'opening the options and following a link do not download anything');

      const pending = page.waitForEvent('download');
      await page.keyboard.press('Enter');
      const file = await pending;
      assert.equal(file.suggestedFilename(), scenario.filename);
      const text = await readFile(await file.path(), 'utf8');
      for (const note of [scenario.work, scenario.decision, scenario.rationale, scenario.next]) {
        assert.ok(text.includes(note), `download retains ${note}`);
      }
      assert.match(text, /Not a validated assessment, independent verification or approval to deploy/);
      assert.equal(await next.inputValue(), scenario.next);
      assert.equal(await page.locator('#changes-status').getAttribute('data-changed'), 'true', 'export leaves workflow edits unsaved');
      if (scenario.name === 'pilot') {
        const acceptableCase = text.match(/^C2 - [^\n]+\n([\s\S]*?)(?=^C3 - )/m)?.[1];
        const problemCase = text.match(/^C3 - [^\n]+\n([\s\S]*?)(?=^C4 - )/m)?.[1];
        assert.ok(acceptableCase?.includes(success) && problemCase?.includes(problem), 'pack preserves both reported observations in their own cases');
        assert.match(acceptableCase, /^Reported status:\s*Observed - acceptable \(reported\)$/m);
        assert.match(problemCase, /^Reported status:\s*Observed - problem \(reported\)$/m);
        assert.match(text, /Keep the two source JSON files separately/);
        assert.match(await page.locator('#test-results-changes').textContent(), /edits are only in this page/);
      } else {
        assert.match(text, /^AI Adoption Workbench decision record/m);
        assert.doesNotMatch(text, /combined review pack|REPORTED TEST OBSERVATIONS/);
      }
      assert.deepEqual(downloads, [scenario.filename], 'only the separate export action downloads a file');
      await writeFile(`${out}/${scenario.filename}`, text);
    } finally {
      await page.close();
    }
  }
}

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
  const reopenLinks = ['Reopen Workbench draft', 'Reopen test results'].map(name => start.getByRole('link', { name, exact: true }));
  for (const link of reopenLinks) {
    const box = await link.boundingBox();
    assert.ok(box && box.y >= warning.y + warning.height && box.y + box.height <= 2 * viewport.height,
      'reopen links follow the warning and fit within the first two screens');
    assert.ok(box.height >= 44, 'reopen links have comfortably sized touch targets');
  }
  await checkReopenLinks(page, reopenLinks);
  console.log(`${engine}: reopen links focused the existing pickers; wrong-file rejection, cancellation and separate restoration passed.`);
  await page.close();

  const draftPage = await browser.newPage({ viewport: { width: 320, height: 640 } });
  await checkDraftControlLinks(draftPage);
  console.log(`${engine}: both draft links focused Save draft without saving or changing notes; the separate save downloaded the latest notes.`);
  await draftPage.close();

  const resultsPage = await browser.newPage({ viewport: { width: 320, height: 640 } });
  await checkResultsSaveLink(resultsPage);
  console.log(`${engine}: the case link focused Save results JSON without saving; each button downloaded only its own notes.`);
  await resultsPage.close();

  await checkDecisionExportLinks();
  console.log(`${engine}: the decision-step links focused the matching export buttons; both text downloads retained the expected evidence and approval caveats.`);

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
    await page.getByText('See export options', { exact: true }).click();
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), width, 'expanded export options reflow');
    await context.close();
  }
  console.log(`${engine}: short start fits with ${spaceBelowWarning.toFixed(1)}px below the warning. Reflow passed (${results.length} combinations, all six steps).`);
} finally { await browser.close(); }
