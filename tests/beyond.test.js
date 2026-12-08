/* CanIPackIt — Beyond-Winners Wave B tests.
   Run: node tests/beyond.test.js
   Verifies (a) the full matrix renders exactly 544 cells and its filter
   counts match hand-computed subsets of the checker data, (b) the trip
   risk summary counts for a seeded list match the checker's per-item
   verdicts exactly, (c) "what to do instead" text is surfaced only
   where checker data carries an alternative/disposal note (currently
   none — so none is rendered from the real data), and (d) the checker
   pre-fills from matrix links (?item=…&dest=…). */
"use strict";
const assert = require("assert");
const fs = require("fs");
const path = require("path");

const checker = require("../assets/js/tool.js");
const pack = require("../assets/js/packlist.js");
const matrix = require("../assets/js/matrix.js");

let passed = 0;
function ok(name, fn) { fn(); passed++; console.log("ok - " + name); }

const cells = matrix.buildCells(checker.ITEMS, checker.DESTS, checker.verdictFor);

/* --- matrix completeness --- */
ok("matrix builds exactly 544 cells, one per food x destination pair", () => {
  assert.strictEqual(cells.length, 544);
  const seen = new Set(cells.map(c => c.itemId + "|" + c.destId));
  assert.strictEqual(seen.size, 544);
  for (const c of cells) {
    assert.strictEqual(c.verdict, checker.verdictFor(c.itemId, c.destId).verdict,
      c.itemId + " -> " + c.destId + " verdict must be the checker's own");
  }
});

ok("matrix rendered HTML has exactly 544 linked cells, each pre-filling the checker", () => {
  const html = matrix.renderMatrixHTML(cells);
  assert.strictEqual((html.match(/class="mx-cell /g) || []).length, 544);
  for (const c of cells) {
    assert.ok(html.includes('href="/?item=' + c.itemId + "&dest=" + c.destId + '#checker"'),
      "cell link missing for " + c.itemId + " -> " + c.destId);
  }
});

/* --- filter counts vs hand-computed subsets ---
   Hand-computed from the checker data (counted by hand from the
   category maps in tool.js and cross-checked below against a direct
   verdictFor sweep):
     all 544:            allowed 156 · declare 294 · banned 94 (UAE homemade-food banned per Dubai Customs list, coordinator fix 8 Dec)
     honey (16 dests):   allowed 5 · declare 10 · banned 1 (NZ only)
     Australia (34):     allowed 0 · declare 24 · banned 10
     Japan allowed:      5      cheese banned: 2      banned total: 94 */
ok("matrix filter counts match hand-computed subsets", () => {
  assert.deepStrictEqual(matrix.countByVerdict(cells), { allowed: 156, declare: 294, banned: 94, total: 544 });
  assert.deepStrictEqual(matrix.countByVerdict(matrix.filterCells(cells, { item: "honey" })),
    { allowed: 5, declare: 10, banned: 1, total: 16 });
  assert.deepStrictEqual(matrix.countByVerdict(matrix.filterCells(cells, { dest: "australia" })),
    { allowed: 0, declare: 24, banned: 10, total: 34 });
  assert.strictEqual(matrix.filterCells(cells, { dest: "japan", verdict: "allowed" }).length, 5);
  assert.strictEqual(matrix.filterCells(cells, { item: "cheese", verdict: "banned" }).length, 2);
  assert.strictEqual(matrix.filterCells(cells, { verdict: "banned" }).length, 94);
  assert.strictEqual(matrix.filterCells(cells, { item: "honey", dest: "new-zealand", verdict: "banned" }).length, 1);
  assert.strictEqual(matrix.filterCells(cells, { item: "honey", dest: "new-zealand", verdict: "allowed" }).length, 0);
  // cross-check the hand numbers against a direct verdictFor sweep
  const sweep = { allowed: 0, declare: 0, banned: 0 };
  for (const [id] of checker.ITEMS) for (const d of Object.keys(checker.DESTS)) sweep[checker.verdictFor(id, d).verdict]++;
  assert.deepStrictEqual(sweep, { allowed: 156, declare: 294, banned: 94 });
  assert.ok(matrix.countText(cells, cells).startsWith("Showing 544 of 544 combinations"));
  assert.ok(matrix.countText(matrix.filterCells(cells, { item: "honey" }), cells)
    .startsWith("Showing 16 of 544 combinations"));
});

/* --- trip risk summary: seeded list vs the checker's per-item verdicts --- */
const SEEDED = [
  { item: "honey", dest: "new-zealand" },     // banned
  { item: "honey", dest: "european-union" },  // allowed
  { item: "dates", dest: "australia" },       // declare
  { item: "cheese", dest: "united-kingdom" }, // banned
  { item: "chocolate", dest: "united-states" }, // declare (was wrongly "allowed": US requires declaring ALL food)
  { item: "raw-meat", dest: "japan" }         // banned
];
ok("summary counts for a seeded list match the checker's per-item verdicts exactly", () => {
  const s = pack.summarizeEntries(SEEDED, checker.verdictFor);
  assert.strictEqual(s.total, 6);
  assert.strictEqual(s.allowed, 1);
  assert.strictEqual(s.declare, 2);
  assert.strictEqual(s.banned, 3);
  // independently recomputed from verdictFor, item by item
  const want = { allowed: 0, declare: 0, banned: 0 };
  for (const e of SEEDED) want[checker.verdictFor(e.item, e.dest).verdict]++;
  assert.deepStrictEqual({ allowed: s.allowed, declare: s.declare, banned: s.banned }, want);
  // restricted entries carry the checker's published note verbatim
  // (2 restricted now: dates->AU and chocolate->US, both declare)
  assert.strictEqual(s.restricted.length, 2);
  assert.strictEqual(s.restricted[0].itemId, "dates");
  assert.strictEqual(s.restricted[0].why, checker.verdictFor("dates", "australia").why);
  assert.strictEqual(s.restricted[0].fine, checker.verdictFor("dates", "australia").fine);
  // per-destination breakdown covers every seeded destination once
  assert.strictEqual(s.byDest.length, 6);
  assert.strictEqual(s.byDest.reduce((n, d) => n + d.total, 0), 6);
});

ok("summary for a single-destination list matches hand counts", () => {
  const au = [
    { item: "dates", dest: "australia" },       // declare
    { item: "cheese", dest: "australia" },      // declare
    { item: "fresh-fruit", dest: "australia" }  // banned
  ];
  const s = pack.summarizeEntries(au, checker.verdictFor);
  assert.deepStrictEqual(
    { total: s.total, allowed: s.allowed, declare: s.declare, banned: s.banned },
    { total: 3, allowed: 0, declare: 2, banned: 1 });
  assert.strictEqual(s.byDest.length, 1);
  assert.strictEqual(s.byDest[0].dest, "Australia");
  const html = pack.renderListHTML(au, checker.verdictFor);
  assert.ok(html.includes("pack-summary"), "summary header rendered");
  assert.ok(html.indexOf("pack-summary") < html.indexOf("pack-banned"), "summary header comes first");
  assert.ok(html.includes("3 items:</strong> 0 fine · 2 restricted · 1 do-not-pack"), "summary line is the computed counts");
  assert.ok(html.includes(checker.verdictFor("dates", "australia").why), "restricted condition is the checker's published note");
  assert.deepStrictEqual(pack.summarizeEntries([], checker.verdictFor),
    { total: 0, allowed: 0, declare: 0, banned: 0, restricted: [], byDest: [] });
  assert.strictEqual(pack.renderSummaryHTML([], checker.verdictFor), "");
});

/* --- "what to do instead": only where the data carries a note --- */
ok("real checker data carries no alternative note, so none is ever rendered", () => {
  for (const c of cells) assert.strictEqual(c.alternative, "", c.itemId + " -> " + c.destId);
  assert.ok(!matrix.renderMatrixHTML(cells).includes("What to do instead"));
  assert.ok(!pack.renderListHTML(SEEDED, checker.verdictFor).includes("What to do instead"));
  for (const [id] of checker.ITEMS) {
    for (const d of Object.keys(checker.DESTS)) {
      assert.strictEqual(checker.verdictFor(id, d).alternative, "");
    }
  }
});

ok("an alternative note in the data WOULD be surfaced verbatim (stub proof)", () => {
  const stub = (item, dest) => item === "honey" && dest === "new-zealand"
    ? { item: "Honey", dest: "New Zealand", verdict: "banned", why: "w", fine: "f", alternative: "STUB-NOTE" }
    : { item: "X", dest: "Y", verdict: "allowed", why: "w", fine: "f", alternative: "" };
  const stubCells = matrix.buildCells([["honey", "Honey", "honey"]], { "new-zealand": { name: "New Zealand" } }, stub);
  assert.ok(matrix.renderMatrixHTML(stubCells).includes("What to do instead:</strong> STUB-NOTE"));
  const stubList = pack.renderListHTML([{ item: "honey", dest: "new-zealand" }], stub);
  assert.ok(stubList.includes("What to do instead:</strong> STUB-NOTE"));
});

/* --- checker pre-fill from a matrix link (DOM-stub smoke, vm) --- */
const vm = require("vm");
function runBrowserScript(file, sandbox) {
  const src = fs.readFileSync(path.join(__dirname, "..", "assets", "js", file), "utf8");
  vm.runInNewContext(src, sandbox, { filename: file });
}
ok("checker pre-fills item + destination from ?item=&dest= and renders that verdict", () => {
  const listeners = {};
  const mkSelect = () => ({
    value: "", children: [],
    appendChild(o) { this.children.push(o); if (this.children.length === 1) this.value = o.value; },
    addEventListener() {}
  });
  const si = mkSelect(), sd = mkSelect(), out = { innerHTML: "" };
  const byId = { "cp-item": si, "cp-dest": sd, "cp-result": out };
  const sandbox = {
    window: { location: { search: "?item=honey&dest=new-zealand" } },
    document: {
      addEventListener(ev, fn) { listeners[ev] = fn; },
      getElementById: id => byId[id] || null,
      createElement: () => ({ value: "", textContent: "" })
    },
    URLSearchParams, console
  };
  sandbox.window.document = sandbox.document;
  runBrowserScript("tool.js", sandbox);
  listeners["DOMContentLoaded"]();
  assert.strictEqual(si.value, "honey");
  assert.strictEqual(sd.value, "new-zealand");
  assert.ok(out.innerHTML.includes("Do not bring it"), "pre-filled pair renders its true verdict");
  assert.ok(out.innerHTML.includes("Honey → New Zealand"));
  assert.ok(!out.innerHTML.includes("What to do instead"), "no invented alternative text");
});

/* --- matrix page DOM smoke (stub, vm): renders 544 cells + live counts --- */
ok("matrix page script renders 544 cells and computed counts under a DOM stub", () => {
  const listeners = {};
  const mkSelect = () => ({
    value: "", children: [],
    appendChild(o) { this.children.push(o); },
    addEventListener(ev, fn) { this.onchange = fn; }
  });
  const si = mkSelect(), sd = mkSelect(), sv = mkSelect();
  const grid = { innerHTML: "" }, count = { textContent: "" };
  const byId = { "mx-item": si, "mx-dest": sd, "mx-verdict": sv, "mx-grid": grid, "mx-count": count };
  const sandbox = {
    window: { CanIPackIt: checker },
    document: {
      addEventListener(ev, fn) { listeners[ev] = fn; },
      getElementById: id => byId[id] || null,
      createElement: () => ({ value: "", textContent: "" })
    },
    console
  };
  runBrowserScript("matrix.js", sandbox);
  listeners["DOMContentLoaded"]();
  assert.strictEqual((grid.innerHTML.match(/class="mx-cell /g) || []).length, 544);
  assert.ok(count.textContent.startsWith("Showing 544 of 544 combinations"));
  si.value = "honey"; si.onchange();
  assert.strictEqual((grid.innerHTML.match(/class="mx-cell /g) || []).length, 16);
  assert.ok(count.textContent.startsWith("Showing 16 of 544 combinations"));
});

/* --- built pages wiring --- */
ok("built site ships the matrix page, homepage link, and untouched colour/ads/footer", () => {
  const root = path.join(__dirname, "..");
  const mx = fs.readFileSync(path.join(root, "matrix", "index.html"), "utf8");
  for (const needle of ['id="mx-grid"', 'id="mx-count"', 'id="mx-item"', 'id="mx-dest"', 'id="mx-verdict"',
                        "/assets/js/tool.js", "/assets/js/matrix.js", 'data-slot="page-top"', 'data-slot="page-bottom"']) {
    assert.ok(mx.includes(needle), "matrix page missing: " + needle);
  }
  assert.ok(!mx.includes("544"), "matrix page types in no count — counts are computed from the data");
  const home = fs.readFileSync(path.join(root, "index.html"), "utf8");
  assert.ok(home.includes('href="/matrix/"'), "homepage links to the matrix");
  const sitemap = fs.readFileSync(path.join(root, "sitemap.xml"), "utf8");
  assert.ok(sitemap.includes("https://canipackit.pages.dev/matrix/"), "sitemap includes the matrix page");
  const css = fs.readFileSync(path.join(root, "assets", "css", "style.css"), "utf8");
  assert.ok(css.includes("#AD1457"), "site colour #AD1457 untouched");
  const ads = fs.readFileSync(path.join(root, "assets", "js", "ads.js"), "utf8");
  assert.ok(ads.includes("715129d04d122d048368ab27ffa239b6"), "existing ad unit untouched");
});

console.log("\n" + passed + " test groups passed");
