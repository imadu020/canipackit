/* CanIPackIt — 11 Dec enhancement + SEO pass tests.
   Run: node tests/seo11dec.test.js */
"use strict";
const assert = require("assert");
const fs = require("fs");
const path = require("path");
const checker = require("../assets/js/tool.js");
const root = path.join(__dirname, "..");
let passed = 0;
function ok(name, fn) { fn(); passed++; console.log("ok - " + name); }

ok("search finds foods by name and alias, empty for nonsense", () => {
  assert.deepStrictEqual(checker.searchItems("achar").map(x => x.id), ["pickle"]);
  assert.deepStrictEqual(checker.searchItems("barfi").map(x => x.id), ["mithai"]);
  assert.deepStrictEqual(checker.searchItems("khajoor").map(x => x.id), ["dates"]);
  assert.ok(checker.searchItems("honey").some(x => x.id === "honey"));
  assert.deepStrictEqual(checker.searchItems("zzzz"), []);
  assert.deepStrictEqual(checker.searchItems(""), []);
});

ok("compare strip: same food across all 16, verdicts are checker's own", () => {
  for (const item of ["honey", "cheese", "dates", "pet-food"]) {
    const rows = checker.compareItem(item);
    assert.strictEqual(rows.length, 16);
    for (const r of rows) assert.strictEqual(r.verdict, checker.verdictFor(item, r.destId).verdict);
  }
  const honey = Object.fromEntries(checker.compareItem("honey").map(r => [r.destId, r.verdict]));
  assert.strictEqual(honey["new-zealand"], "banned");
  assert.strictEqual(honey["european-union"], "allowed");
});

ok("new destination guides exist, in sitemap, with FAQ schema + checker links + standard ads", () => {
  const sitemap = fs.readFileSync(path.join(root, "sitemap.xml"), "utf8");
  for (const slug of ["canada-food-rules", "china-food-rules", "uae-food-rules"]) {
    const html = fs.readFileSync(path.join(root, slug, "index.html"), "utf8");
    assert.ok(sitemap.includes("https://canipackit.pages.dev/" + slug + "/"), slug + " in sitemap");
    assert.ok(html.includes('"FAQPage"'), slug + " FAQ schema");
    assert.ok(html.includes('rel="canonical" href="https://canipackit.pages.dev/' + slug + '/"'), slug + " canonical");
    assert.ok(html.includes("?item=") && html.includes("#checker"), slug + " checker deep links");
    assert.strictEqual((html.match(/data-slot=/g) || []).length, 3, slug + " standard 3 ad slots");
    const desc = html.match(/name="description" content="([^"]*)"/)[1];
    assert.ok(desc.length >= 120 && desc.length <= 165, slug + " meta length " + desc.length);
  }
  assert.strictEqual((sitemap.match(/<url>/g) || []).length, 19, "sitemap = 19 indexable pages");
});

ok("homepage ships search, quick-picks and trimmed meta", () => {
  const html = fs.readFileSync(path.join(root, "index.html"), "utf8");
  assert.ok(html.includes('id="cp-search"') && html.includes('id="cp-chips"') && html.includes('id="cp-suggest"'));
  const desc = html.match(/name="description" content="([^"]*)"/)[1];
  assert.ok(desc.length <= 165, "home meta " + desc.length);
  for (const slug of ["canada-food-rules", "china-food-rules", "uae-food-rules"])
    assert.ok(html.includes("/" + slug + "/"), "home links " + slug);
});

console.log(passed + " test groups passed");
