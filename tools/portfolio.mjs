// Run against a docs/ server, or set BASE_URL to the deployed project root.
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { chromium, firefox, webkit } from 'playwright';
import AxeBuilder from '@axe-core/playwright';

const root = new URL((process.env.BASE_URL || 'http://localhost:8765').replace(/\/?$/, '/'));
const portfolio = new URL('portfolio/', root);
const repo = 'https://github.com/shaunmarsden/practical-ai-adoption/blob/main/';

for (const engine of [chromium, firefox, webkit]) {
  const browser = await engine.launch();
  try {
    for (const width of [320, 1280]) {
      const context = await browser.newContext({ viewport: { width, height: 850 } });
      const page = await context.newPage();
      const errors = [];
      page.on('pageerror', error => errors.push(error.message));
      page.on('response', response => {
        if (response.status() >= 400) errors.push(response.url());
      });
      page.on('request', request => {
        if (!request.url().startsWith(root.href)) errors.push(request.url());
      });
      await page.goto(root.href);
      await page.locator('a[href="portfolio/"]').click();
      await page.waitForURL(portfolio.href);
      await page.getByRole('heading', { level: 1, name: 'Organisational AI portfolio' }).waitFor();
      if (process.env.CAPTURE && engine === chromium)
        await page.screenshot({ path: process.env.CAPTURE + width + '.png', fullPage: true });
      for (const id of ['cases', 'resources', 'evidence']) {
        await page.locator('nav a[href="#' + id + '"]').click();
        assert.equal(await page.locator('section:target').getAttribute('id'), id);
      }
      const cases = page.locator('#cases article');
      assert.equal(await cases.count(), 3);
      for (const [i, name] of ['bramble', 'kestrel', 'mere'].entries()) {
        const card = cases.nth(i);
        assert.equal(await card.locator('a').getAttribute('href'), repo + 'case-studies/engagements/' + name + '.md');
        await card.locator('summary').press('Enter');
        assert.ok(await card.locator('details p').isVisible());
      }
      assert.equal(await page.locator('.feature a').getAttribute('href'), repo + 'case-studies/rillford.md');
      for (const href of await page.locator('a').evaluateAll(nodes => nodes.map(a => a.href))) {
        if (href.startsWith(repo)) await readFile(href.slice(repo.length));
        else assert.ok(href.startsWith(portfolio.href + '#') || href === root.href || href === new URL('workbench/', root).href, href);
      }
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
      const results = await new AxeBuilder({ page }).analyze();
      assert.deepEqual(results.violations.map(v => [v.id, v.nodes.map(n => n.target)]), []);
      assert.deepEqual(errors, []);
      console.log(engine.name(), width, 'passed');
      await context.close();
    }
  } finally {
    await browser.close();
  }
}
