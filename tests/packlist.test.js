/* CanIPackIt — packing list tests.
   Run: node tests/packlist.test.js
   Verifies (a) the checker data's real coverage and sampled verdicts,
   (b) list entries carry the data's TRUE verdicts, (c) persistence,
   (d) the rendered (print) list groups by verdict with prohibited
   items unmistakable. */
"use strict";
const assert = require("assert");
const fs = require("fs");
const path = require("path");

const checker = require("../assets/js/tool.js");
const pack = require("../assets/js/packlist.js");

let passed = 0;
function ok(name, fn) { fn(); passed++; console.log("ok - " + name); }

/* --- coverage: real counts only --- */
ok("coverage is 34 items x 16 destinations = 544 combinations", () => {
  assert.strictEqual(checker.ITEMS.length, 34);
  assert.strictEqual(Object.keys(checker.DESTS).length, 16);
  assert.strictEqual(checker.ITEMS.length * Object.keys(checker.DESTS).length, 544);
});

/* --- sampled verdicts are the data's true verdicts --- */
const SAMPLES = [
  ["honey", "new-zealand", "banned"],     // NZ refuses traveller honey outright
  ["honey", "european-union", "allowed"], // EU: up to 2 kg
  ["cheese", "united-kingdom", "banned"], // UK dairy ban
  ["chocolate", "united-states", "declare"], // US: ALL food must be declared (was wrongly "allowed")
  ["raw-meat", "japan", "banned"],
  ["dates", "australia", "declare"],
  ["pet-food", "united-kingdom", "banned"],
  ["baby-formula", "japan", "allowed"]
];
ok("sampled verdicts match the checker data", () => {
  for (const [item, dest, want] of SAMPLES) {
    assert.strictEqual(checker.verdictFor(item, dest).verdict, want, item + " -> " + dest);
  }
});

/* --- add / dedupe / remove --- */
ok("add, dedupe and remove behave", () => {
  let e = [];
  e = pack.addEntry(e, "honey", "new-zealand");
  e = pack.addEntry(e, "dates", "australia");
  e = pack.addEntry(e, "honey", "new-zealand"); // duplicate
  assert.strictEqual(e.length, 2);
  e = pack.addEntry(e, "honey", "european-union"); // same item, other destination is a new entry
  assert.strictEqual(e.length, 3);
  e = pack.removeEntry(e, "honey", "new-zealand");
  assert.strictEqual(e.length, 2);
  assert.ok(!e.some(x => x.item === "honey" && x.dest === "new-zealand"));
});

/* --- persistence round-trip --- */
function fakeStorage() {
  const m = new Map();
  return { getItem: k => (m.has(k) ? m.get(k) : null), setItem: (k, v) => m.set(k, String(v)) };
}
ok("list persists through storage and reloads identically", () => {
  const s = fakeStorage();
  let e = pack.addEntry([], "cheese", "united-kingdom");
  e = pack.addEntry(e, "chocolate", "united-states");
  pack.saveEntries(s, e);
  assert.deepStrictEqual(pack.loadEntries(s), e);
});
ok("corrupt or missing storage yields an empty list, never a crash", () => {
  const s = fakeStorage();
  assert.deepStrictEqual(pack.loadEntries(s), []);
  s.setItem(pack.KEY, "{not json");
  assert.deepStrictEqual(pack.loadEntries(s), []);
  s.setItem(pack.KEY, JSON.stringify([{ item: 5 }, { item: "dates", dest: "australia" }]));
  assert.deepStrictEqual(pack.loadEntries(s), [{ item: "dates", dest: "australia" }]);
});

/* --- entries carry the data's true verdicts --- */
ok("grouped list entries carry verdictFor's true verdicts", () => {
  let e = [];
  for (const [item, dest] of SAMPLES.map(([i, d]) => [i, d])) e = pack.addEntry(e, item, dest);
  const groups = pack.groupEntries(e, checker.verdictFor);
  for (const [item, dest, want] of SAMPLES) {
    const row = groups[want].find(r => r.itemId === item && r.destId === dest);
    assert.ok(row, item + " -> " + dest + " must be in the " + want + " group");
    assert.strictEqual(row.verdict, checker.verdictFor(item, dest).verdict);
  }
  // every one of the 544 combinations groups under its true verdict
  for (const [itemId] of checker.ITEMS) {
    for (const destId of Object.keys(checker.DESTS)) {
      const g = pack.groupEntries([{ item: itemId, dest: destId }], checker.verdictFor);
      const v = checker.verdictFor(itemId, destId).verdict;
      assert.strictEqual(g[v].length, 1, itemId + " -> " + destId);
    }
  }
});

/* --- rendered list (what Print prints) --- */
ok("rendered list groups by verdict and makes prohibited unmistakable", () => {
  let e = [];
  e = pack.addEntry(e, "honey", "new-zealand");
  e = pack.addEntry(e, "dates", "australia");
  // chocolate -> US is now "declare" (all food must be declared there),
  // so the allowed-group example uses chocolate -> EU (still allowed).
  e = pack.addEntry(e, "chocolate", "european-union");
  const html = pack.renderListHTML(e, checker.verdictFor);
  assert.ok(html.includes("pack-banned"), "banned group styling present");
  assert.ok(html.includes("⛔ DO NOT PACK — prohibited"), "banned group headline present");
  assert.ok(html.includes("chip-banned"), "banned chip present");
  assert.ok(html.indexOf("pack-banned") < html.indexOf("pack-declare"), "banned group comes first");
  assert.ok(html.indexOf("pack-declare") < html.indexOf("pack-allowed"), "declare before allowed");
  assert.ok(html.includes("Honey") && html.includes("New Zealand"));
  assert.ok(pack.renderListHTML([], checker.verdictFor).includes("Your list is empty"));
});

/* --- built page + print stylesheet wiring --- */
ok("built homepage ships the list UI and print view", () => {
  const html = fs.readFileSync(path.join(__dirname, "..", "index.html"), "utf8");
  for (const needle of ['id="packing-list"', 'id="pack-list"', 'id="cp-add"', 'id="pack-print"',
                        "/assets/js/packlist.js", "Saved on this device only", "544 combinations"]) {
    assert.ok(html.includes(needle), "index.html missing: " + needle);
  }
  const css = fs.readFileSync(path.join(__dirname, "..", "assets", "css", "style.css"), "utf8");
  assert.ok(css.includes("@media print"), "print stylesheet present");
  assert.ok(css.includes("#packing-list"), "print rules target the packing list");
  assert.ok(css.includes("#AD1457"), "site colour #AD1457 untouched");
});

/* --- ads wiring: real keys only, in-content placement, no banned formats --- */
ok("ads are wired with the existing unit key and in-content placement", () => {
  const ads = fs.readFileSync(path.join(__dirname, "..", "assets", "js", "ads.js"), "utf8");
  assert.ok(ads.includes("715129d04d122d048368ab27ffa239b6"), "existing Adsterra unit key present");
  assert.ok(ads.includes('"in-content"'), "in-content slot registered");
  const srcs = ads.match(/src=\\"https:[^\\"]+/g) || [];
  assert.ok(srcs.length > 0 && srcs.every(s => s.includes("bauval.org")),
    "every ad script source is the existing unit host — no extra formats loaded");
  const home = fs.readFileSync(path.join(__dirname, "..", "index.html"), "utf8");
  assert.ok(home.includes('data-slot="in-content"'), "homepage carries the in-content slot");
  assert.ok(home.indexOf('data-slot="in-content"') > home.indexOf('id="packing-list"'),
    "homepage in-content slot sits after the results/packing-list area");
  const guide = fs.readFileSync(path.join(__dirname, "..", "australia-food-rules", "index.html"), "utf8");
  assert.ok(guide.includes('data-slot="in-content"'), "guide pages carry the in-content slot");
  assert.ok(guide.includes('data-slot="page-top"') && guide.includes('data-slot="page-bottom"'),
    "existing top/bottom slots intact");
});

console.log("\n" + passed + " test groups passed");
