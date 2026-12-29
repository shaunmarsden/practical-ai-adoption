// Run with docs/ served locally or set BASE_URL to the Pages project root.
import assert from 'node:assert/strict';
import { chromium, firefox, webkit } from 'playwright';
import AxeBuilder from '@axe-core/playwright';

const root = new URL((process.env.BASE_URL || 'http://localhost:8765').replace(/\/?$/, '/'));
const repo = 'https://github.com/shaunmarsden/practical-ai-adoption';
const routes = ['portfolio/', repo + '#find-the-guide-you-need', 'workbench/', 'pilot-readiness/'];

for (const engine of [chromium, firefox, webkit]) {
  const browser = await engine.launch();
  try {
    for (const width of [320, 768, 1366]) {
      const context = await browser.newContext({viewport: {width, height: 900}});
      const page = await context.newPage();
      const errors = [];
      page.on('pageerror', e => errors.push(e.message));
      page.on('response', r => { if (r.status() >= 400) errors.push(r.url()); });
      await page.goto(root.href);
      if (process.env.CAPTURE && engine === chromium)
        await page.screenshot({path: process.env.CAPTURE + width + '.png'});
      const links = page.locator('#routes a');
      assert.deepEqual(await links.evaluateAll(nodes => nodes.map(a => a.href)),
        routes.map(target => new URL(target, root).href));
      assert.equal(await page.locator('.starter').getAttribute('href'),
        repo + '/blob/main/guides/you-have-been-given-ai-at-work.md');
      assert.ok(await page.locator('.hero img').evaluate(img => img.naturalWidth > 0));
      const checkWidth = async () => assert.ok(await page.evaluate(
        () => document.documentElement.scrollWidth <= innerWidth), 'Horizontal overflow at ' + width);
      await checkWidth();
      const report = await new AxeBuilder({page}).analyze();
      assert.deepEqual(report.violations.map(v => [v.id, v.nodes.map(n => n.target)]), []);
      for (const i of [0, 2, 3]) {
        const link = i === 2 ? page.getByRole('link', { name: 'Open the AI Adoption Workbench' }) : links.nth(i);
        await link.click();
        await page.waitForURL(new URL(routes[i], root).href);
        await page.locator('h1').first().waitFor();
        await page.goto(root.href);
      }
      await page.locator('a[href="#exercise"]').press('Enter');
      await page.waitForURL(root.href + '#exercise');
      for (let i = 1; i <= 9; i++) {
        assert.equal(await page.locator('#progress').textContent(), 'Claim ' + i + ' of 9');
        await page.locator('.choices button').first().press('Enter');
        assert.ok(await page.locator('.verdict').isVisible());
        await page.locator('#next').press('Enter');
      }
      assert.match(await page.locator('.scoreline').textContent(), /out of 9/);
      await checkWidth();
      await page.locator('#restart').click();
      assert.equal(await page.locator('#progress').textContent(), 'Claim 1 of 9');
      assert.deepEqual(errors, []);
      console.log(engine.name(), width, 'passed');
      await context.close();
    }
  } finally {
    await browser.close();
  }
}
