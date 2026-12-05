/* CanIPackIt — item x destination food & biosecurity checker.
   Pure logic exported for headless tests; DOM wiring in the browser only.
   Category-level verdicts from official biosecurity sources (DAFF/ABF,
   MPI, CBP/APHIS, GOV.UK, EU Reg. 2019/2122, MAFF Japan, SFA, GACC),
   checked 5 Dec 2026. Verdicts are guidance: the officer at the border
   decides, and origin-country disease rules can tighten any verdict. */
(function () {
  "use strict";

  var ITEMS = [
    ["fresh-fruit", "Fresh fruit", "produce"],
    ["fresh-vegetables", "Fresh vegetables", "produce"],
    ["dried-fruit", "Dried fruit (raisins, apricots)", "dried"],
    ["dates", "Dates", "dried"],
    ["cheese", "Cheese", "dairy"],
    ["ghee", "Ghee / butter", "dairy"],
    ["baby-formula", "Baby formula / milk powder", "baby"],
    ["baby-food", "Baby food pouches & jars", "baby"],
    ["honey", "Honey", "honey"],
    ["raw-meat", "Raw / fresh meat", "meat-raw"],
    ["cooked-meat", "Cooked meat dish (curry, kebabs)", "meat-cooked"],
    ["jerky", "Beef jerky / dried meat", "meat-dried"],
    ["sausages", "Sausages / salami / cured meat", "meat-processed"],
    ["canned-meat", "Canned meat", "meat-canned"],
    ["eggs", "Eggs (in shell)", "eggs"],
    ["whole-spices", "Whole spices (with seeds)", "spices"],
    ["masala", "Spice mixes / masala powders", "spices"],
    ["pickle", "Homemade pickle (achar)", "pickle"],
    ["mithai", "Milk sweets (mithai, barfi)", "sweets"],
    ["chocolate", "Chocolate", "processed"],
    ["snacks", "Biscuits & packaged snacks", "processed"],
    ["tea-coffee", "Tea & coffee (packaged)", "processed"],
    ["rice", "Rice (uncooked)", "grains"],
    ["lentils", "Lentils & dried beans", "grains"],
    ["planting-seeds", "Seeds for planting", "seeds"],
    ["herbs", "Dried herbs / herbal tea", "herbs"],
    ["canned-veg", "Canned vegetables / fish", "canned-veg"],
    ["dried-fish", "Dried fish / seafood", "fish"],
    ["nuts", "Nuts (shelled or roasted)", "nuts"],
    ["homemade-food", "Homemade cooked food (e.g. biryani)", "homemade"]
  ];

  var A = "allowed", D = "declare", B = "banned";
  function M(base, map) { var o = { base: base }; for (var k in map) o[k] = map[k]; return o; }

  /* Per destination: default verdict per category + a plain-English note,
     plus the consequence line (only figures verified from official or
     primary sources are printed; otherwise a general line). */
  var DESTS = {
    australia: { name: "Australia", fine: "Undeclared items found: on-the-spot fines from A$728 (2 penalty units) up to A$7,280 for concealed goods — and your visa can be cancelled. Declaring is never fined.",
      cats: M(D, { produce: B, "meat-raw": B, "meat-cooked": B, "meat-dried": B, "meat-processed": B, eggs: B, seeds: B, homemade: B }) },
    "new-zealand": { name: "New Zealand", fine: "Failing to declare a risk item: NZ$400 instant fine, even by accident. Deliberate smuggling: up to NZ$100,000 and deportation. Declaring is never fined.",
      cats: M(D, { produce: B, "meat-raw": B, "meat-cooked": B, "meat-dried": B, "meat-processed": B, eggs: B, honey: B, homemade: B }) },
    "united-states": { name: "United States", fine: "Failure to declare agricultural items can bring civil penalties (CBP publishes up to US$1,000 for a first offence) and the items are seized. Declaring is never fined.",
      cats: M(D, { "meat-raw": B, processed: A, baby: A, honey: A }) },
    canada: { name: "Canada", fine: "You must declare all food by law. Undeclared food can bring a monetary penalty of up to CAD 1,300 and seizure. Declaring is never fined.",
      cats: M(D, {}) },
    "united-kingdom": { name: "United Kingdom (Great Britain)", fine: "Banned items are seized and destroyed; in serious cases in England fines reach £5,000. Rules differ slightly for Northern Ireland.",
      cats: M(A, { dairy: B, "meat-raw": B, "meat-cooked": B, "meat-dried": B, "meat-processed": B, "meat-canned": B, eggs: B, sweets: B, homemade: B, produce: D, honey: D, seeds: D, fish: D }) },
    "european-union": { name: "European Union", fine: "Meat and dairy from outside the EU are seized and destroyed at the border. The ban is absolute for personal luggage, whatever the packaging.",
      cats: M(A, { dairy: B, "meat-raw": B, "meat-cooked": B, "meat-dried": B, "meat-processed": B, "meat-canned": B, eggs: B, honey: B, sweets: B, homemade: B, produce: D, seeds: D, fish: D }) },
    japan: { name: "Japan", fine: "Meat products without an export health certificate are confiscated; bringing them in illegally can bring fines or imprisonment under Japan's animal quarantine law.",
      cats: M(D, { "meat-raw": B, "meat-cooked": B, "meat-dried": B, "meat-processed": B, "meat-canned": B, eggs: B, homemade: B, processed: A, baby: A }) },
    singapore: { name: "Singapore", fine: "Meat is allowed only from SFA-approved countries, up to 5 kg per person. Unapproved meat is seized.",
      cats: M(A, { "meat-raw": B, "meat-cooked": B, "meat-dried": B, "meat-processed": B, "meat-canned": B, homemade: B, eggs: D, seeds: D, herbs: D }) },
    uae: { name: "United Arab Emirates", fine: "Personal quantities of most foods are accepted; commercial-looking quantities are treated as imports and need permits.",
      cats: M(A, { "meat-raw": D, "meat-cooked": D, "meat-dried": D, "meat-processed": D, "meat-canned": D, produce: D, grains: D, seeds: D }) },
    "saudi-arabia": { name: "Saudi Arabia", fine: "Pork and pork products are prohibited absolutely and are confiscated. Other personal foods are generally accepted in personal quantities.",
      cats: M(A, { "meat-raw": D, "meat-cooked": D, "meat-dried": D, "meat-processed": D, "meat-canned": D, produce: D, seeds: D }) },
    qatar: { name: "Qatar", fine: "Personal quantities of most foods are accepted; pork products are restricted and are sold only through licensed channels.",
      cats: M(A, { "meat-raw": D, "meat-cooked": D, "meat-dried": D, "meat-processed": D, "meat-canned": D, produce: D, seeds: D }) },
    malaysia: { name: "Malaysia", fine: "Meat and meat products need an import permit and halal certification; unpermitted meat in personal luggage is commonly confiscated.",
      cats: M(D, { processed: A, baby: A }) },
    turkey: { name: "Türkiye", fine: "Raw meat is not accepted in personal luggage; processed personal foods in modest quantities are generally accepted.",
      cats: M(D, { "meat-raw": B, processed: A, baby: A }) },
    china: { name: "China", fine: "Meat in any form and fresh fruit are on China's prohibited list for passenger baggage and are confiscated.",
      cats: M(D, { "meat-raw": B, "meat-cooked": B, "meat-dried": B, "meat-processed": B, "meat-canned": B, produce: B, eggs: B, seeds: B, homemade: B, processed: A, baby: A }) },
    "south-korea": { name: "South Korea", fine: "All meat products and fresh fruit are prohibited in passenger baggage and are confiscated; undeclared animal products can bring fines.",
      cats: M(D, { "meat-raw": B, "meat-cooked": B, "meat-dried": B, "meat-processed": B, "meat-canned": B, produce: B, eggs: B, homemade: B, processed: A, baby: A }) }
  };

  var CAT_WHY = {
    produce: "Fresh produce carries plant pests and fruit fly — the thing strict borders exist to stop.",
    dried: "Dried fruit is low-risk but is inspected for insects and seeds.",
    dairy: "Dairy can carry foot-and-mouth disease; rules turn on where it was made.",
    baby: "Commercially packaged infant food is treated gently almost everywhere — it is the one category borders make room for.",
    honey: "Honey can carry bee diseases; some countries refuse it outright.",
    "meat-raw": "Raw meat is the highest-risk category at every border on earth.",
    "meat-cooked": "Cooking helps in some systems and counts for nothing in others — the strict borders treat cooked meat like raw.",
    "meat-dried": "Dried and cured meats still count as meat to biosecurity law.",
    "meat-processed": "Sausages and cured meats are meat products in law, however they are packaged.",
    "meat-canned": "Retort-sealed canned meat is the one meat form several strict borders accept — the canning process is the difference.",
    eggs: "Eggs can carry avian influenza and are restricted almost everywhere.",
    spices: "Whole spices can contain viable seeds and insects; ground mixes are lower-risk but still inspected.",
    pickle: "Pickles are inspected for their ingredients and for home packaging, which officers cannot verify.",
    sweets: "Milk-based sweets are dairy in law — they follow the dairy rule, not the snack rule.",
    processed: "Factory-sealed processed foods are the lowest-risk category — allowed almost everywhere.",
    grains: "Grains and pulses are inspected for insects and weed seeds.",
    seeds: "Seeds for planting are a direct biosecurity pathway and get the hardest look of any plant item.",
    herbs: "Dried herbs are inspected for seeds, insects and soil.",
    "canned-veg": "Sealed canned vegetables and fish are low-risk and widely accepted.",
    fish: "Dried and preserved fish is accepted in many systems but is always declarable where declaration exists.",
    nuts: "Shelled, roasted nuts are low-risk; nuts in shell are inspected more closely.",
    homemade: "Homemade food cannot be verified — no label, no ingredient list, no process an officer can check — so strict borders refuse it."
  };

  function verdictFor(itemId, destId) {
    var item = null;
    for (var i = 0; i < ITEMS.length; i++) if (ITEMS[i][0] === itemId) item = ITEMS[i];
    var dest = DESTS[destId];
    if (!item || !dest) return null;
    var v = dest.cats[item[2]] || dest.cats.base;
    return { item: item[1], dest: dest.name, verdict: v, cat: item[2],
             why: CAT_WHY[item[2]], fine: dest.fine };
  }

  var api = { ITEMS: ITEMS, DESTS: DESTS, verdictFor: verdictFor };
  if (typeof module !== "undefined" && module.exports) { module.exports = api; return; }

  var LABELS = { allowed: ["Allowed", "v-allowed"], declare: ["Declare it", "v-declare"], banned: ["Do not bring it", "v-banned"] };

  function render() {
    var item = document.getElementById("cp-item").value;
    var dest = document.getElementById("cp-dest").value;
    var out = document.getElementById("cp-result");
    var r = verdictFor(item, dest);
    if (!r) { out.innerHTML = ""; return; }
    var L = LABELS[r.verdict];
    var advice = r.verdict === "allowed"
      ? "You can pack it. Keep it in its original sealed packaging — that is what makes it low-risk."
      : r.verdict === "declare"
      ? "You can usually bring it, but you must declare it on your arrival form and let an officer inspect it. Declaring costs you a few minutes and possibly the item. Not declaring is the offence."
      : "Leave it out of the bag. If it is found — declared or not — it will be taken and destroyed, and in strict countries the fine follows.";
    out.innerHTML = '<div class="verdict ' + L[1] + '"><span class="v-tag">' + L[0] + '</span>' +
      "<h3>" + r.item + " → " + r.dest + "</h3><p>" + advice + "</p><p>" + r.why + "</p>" +
      '<p class="small"><strong>If it goes wrong:</strong> ' + r.fine + "</p>" +
      '<p class="small">Guidance from official biosecurity sources, checked 5 December 2026. The officer at the border decides, and rules for travellers from countries with active animal-disease outbreaks can be stricter than the general rule shown here.</p></div>';
  }

  document.addEventListener("DOMContentLoaded", function () {
    var si = document.getElementById("cp-item"), sd = document.getElementById("cp-dest");
    if (!si) return;
    ITEMS.forEach(function (it) {
      var o = document.createElement("option"); o.value = it[0]; o.textContent = it[1]; si.appendChild(o);
    });
    Object.keys(DESTS).forEach(function (k) {
      var o = document.createElement("option"); o.value = k; o.textContent = DESTS[k].name; sd.appendChild(o);
    });
    si.addEventListener("change", render); sd.addEventListener("change", render);
    render();
  });
})();
