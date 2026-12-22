// Checks every page: script errors, broken links, missing disclaimers, sideways scrolling.
// Run: node tools/check.js
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path");
const root = path.join(__dirname, "..") + "/";
const pages = fs.readdirSync(root).filter(f => f.endsWith(".html") && f !== "doa-website.html");
const problems = [];
(async () => {
  for (const file of pages) {
    const html = fs.readFileSync(root + file, "utf8");
    if (!html.includes("This is a fictional website") || !html.includes("work of fan fiction")) problems.push(`${file}: disclaimer missing`);
    for (const [, target, id] of html.matchAll(/href="([\w-]+\.html)(?:#([\w-]+))?"/g)) {
      if (!pages.includes(target)) problems.push(`${file}: broken link to ${target}`);
      else if (id && !fs.readFileSync(root + target, "utf8").includes(`id="${id}"`)) problems.push(`${file}: ${target} has no #${id}`);
    }
  }
  const browser = await chromium.launch();
  await Promise.all([320, 390, 840, 1200].flatMap(width => ["public", "cleared"].map(async view => {
    const context = await browser.newContext({ viewport: { width, height: 800 } });
    await context.addInitScript(v => localStorage.setItem("doa-view", v), view);
    const page = await context.newPage();
    page.on("pageerror", e => problems.push(`${page.url()}: ${e.message}`));
    for (const file of pages.filter(f => f !== "404.html")) { // 404.html uses the live address
      await page.goto("file://" + root + file);
      const extra = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
      if (extra > 0) problems.push(`${file}: ${extra}px too wide at ${width}px, ${view} view`);
    }
  })));
  await browser.close();
  console.log(problems.length ? problems.join("\n") : `All ${pages.length} pages passed.`);
  process.exitCode = problems.length ? 1 : 0;
})();
