/* CanIPackIt — item x destination food & biosecurity checker.
   Pure logic exported for headless tests; DOM wiring in the browser only.
   Category-level verdicts from official biosecurity sources (DAFF/ABF,
   MPI, CBP/APHIS, GOV.UK, EU Reg. 2019/2122, MAFF Japan, SFA, GACC),
   checked 8 Dec 2026. Verdicts are guidance: the officer at the border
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
    ["homemade-food", "Homemade cooked food (e.g. biryani)", "homemade"],
    ["protein-powder", "Protein powder (whey / milk-based)", "dairy"],
    ["saffron", "Saffron", "spices"],
    ["frozen-ready-meal", "Frozen ready meal with meat (commercial)", "meat-cooked"],
    ["pet-food", "Pet food (meat-based, commercial)", "petfood"]
  ];

  var A = "allowed", D = "declare", B = "banned";
  function M(base, map) { var o = { base: base }; for (var k in map) o[k] = map[k]; return o; }

  /* Per destination: default verdict per category + a plain-English note,
     plus the consequence line (only figures verified from official or
     primary sources are printed; otherwise a general line). */
  /* srcName/srcUrl: the official page each destination's verdicts are
     summarised from. Only URLs verified on the official agency's own
     site on 5 Dec 2026 are linked; the rest are named, not linked. */
  var DESTS = {
    australia: { name: "Australia", fine: "Undeclared items found: on-the-spot fines from A$728 (2 penalty units) up to A$7,280 for concealed goods — and your visa can be cancelled. Declaring is never fined.",
      srcName: "Australia DAFF — Bringing or mailing goods to Australia", srcUrl: "https://www.agriculture.gov.au/travelling/bringing-mailing-goods",
      cats: M(D, { produce: B, "meat-raw": B, "meat-cooked": B, "meat-dried": D, "meat-processed": B, eggs: B, seeds: D, homemade: B, petfood: B }),
      items: { rice: B } },
    "new-zealand": { name: "New Zealand", fine: "Failing to declare a risk item: NZ$400 instant fine, even by accident. Deliberate smuggling: up to NZ$100,000 and deportation. Declaring is never fined.",
      srcName: "NZ MPI — How to declare items when arriving in NZ", srcUrl: "https://www.mpi.govt.nz/bring-send-to-nz/bringing-and-posting-items-to-nz/how-to-declare-items-when-arriving-in-nz",
      cats: M(D, { produce: B, "meat-raw": B, "meat-cooked": B, "meat-dried": B, "meat-processed": B, eggs: B, honey: B, homemade: B, petfood: D, seeds: B }) },
    "united-states": { name: "United States", fine: "Failure to declare agricultural items can bring civil penalties (CBP publishes up to US$1,000 for a first offence) and the items are seized. Declaring is never fined.",
      srcName: "USDA APHIS — Coffee, teas, honey, nuts and spices for travellers", srcUrl: "https://www.aphis.usda.gov/traveling-with-ag-products/coffee-tea-honey-nuts-spices",
      cats: M(D, { "meat-raw": B, produce: B, petfood: D }) },
    canada: { name: "Canada", fine: "You must declare all food by law. Undeclared food can bring a monetary penalty of up to CAD 1,300 and seizure. Declaring is never fined. CFIA personal-use limits are commonly 20 kg per food category (eggs: 5 dozen).",
      srcName: "CBSA — Be aware and declare (food, plants and animals)", srcUrl: "https://www.cbsa-asfc.gc.ca/services/fpa-apa/regs-eng.html",
      cats: M(D, { petfood: D }) },
    "united-kingdom": { name: "United Kingdom (Great Britain)", fine: "Banned items are seized and destroyed; in serious cases in England fines reach £5,000. Rules differ slightly for Northern Ireland. Pet food from outside the EU is allowed only for a pet's medical needs, up to 2 kg (GOV.UK).",
      srcName: "GOV.UK — Bringing food into Great Britain", srcUrl: "https://www.gov.uk/bringing-food-into-great-britain/print",
      cats: M(A, { dairy: B, "meat-raw": B, "meat-cooked": B, "meat-dried": B, "meat-processed": B, "meat-canned": B, eggs: B, sweets: B, homemade: B, petfood: B, produce: B, honey: D, seeds: D, fish: D }) },
    "european-union": { name: "European Union", fine: "Meat and dairy from outside the EU are seized and destroyed at the border. The ban is absolute for personal luggage, whatever the packaging. Other animal products such as honey and eggs are allowed up to 2 kg per person (European Commission, Regulation 2019/2122).",
      srcName: "European Commission — Personal imports", srcUrl: "https://food.ec.europa.eu/animals/animal-products-movements/personal-imports_en",
      cats: M(A, { dairy: B, "meat-raw": B, "meat-cooked": B, "meat-dried": B, "meat-processed": B, "meat-canned": B, sweets: B, homemade: B, petfood: B, produce: D, seeds: D, fish: D }) },
    japan: { name: "Japan", fine: "Meat products without an export health certificate are confiscated; illegally importing animal products or plants can bring imprisonment for up to 3 years or a fine of up to 3 million yen under Japan's quarantine laws (MAFF).",
      srcName: "Japan MAFF Animal Quarantine Service — Bringing animal products into Japan", srcUrl: "https://www.maff.go.jp/aqs/english/product/import.html",
      cats: M(D, { "meat-raw": B, "meat-cooked": B, "meat-dried": B, "meat-processed": B, "meat-canned": B, eggs: B, produce: B, homemade: B, petfood: B, processed: A, baby: A }) },
    singapore: { name: "Singapore", fine: "Meat is allowed only from SFA-approved countries, up to 5 kg per person. Unapproved meat is seized. Fish and seafood: up to 5 kg; shell eggs: up to 30, from approved sources only.",
      srcName: "Singapore Food Agency — Food products allowed for private consumption", srcUrl: "https://www.sfa.gov.sg/bringing-food-for-private-consumption-from-overseas/list-of-food---food-products-allowed",
      cats: M(A, { "meat-raw": B, "meat-cooked": B, "meat-dried": B, "meat-processed": B, "meat-canned": B, homemade: B, eggs: D, seeds: D, herbs: D, petfood: D }) },
    uae: { name: "United Arab Emirates", fine: "Personal quantities of most foods are accepted; commercial-looking quantities are treated as imports and need permits. Cooked and home-made foods are on Dubai Customs' banned-items list for passenger luggage.",
      srcName: "Dubai Customs \u2014 Permitted Luggage & Items (UAE traveller guidance)", srcUrl: "https://www.dubaicustoms.gov.ae/en/mobile/Pages/PermittedItems.aspx",
      cats: M(A, { "meat-raw": D, "meat-cooked": D, "meat-dried": D, "meat-processed": D, "meat-canned": D, produce: D, grains: D, seeds: D, petfood: D, homemade: B }) },
    "saudi-arabia": { name: "Saudi Arabia", fine: "Pork and pork products are prohibited absolutely and are confiscated. Other personal foods are generally accepted in personal quantities.",
      srcName: "Saudi ZATCA \u2014 Restricted or Prohibited Goods (travellers)", srcUrl: "https://zatca.gov.sa/en/RulesRegulations/Taxes/Pages/customs-individual/Prohibited-goods.aspx",
      cats: M(A, { "meat-raw": D, "meat-cooked": D, "meat-dried": D, "meat-processed": D, "meat-canned": D, produce: D, seeds: D, petfood: D }) },
    qatar: { name: "Qatar", fine: "Personal quantities of most foods are accepted; pork products are restricted and are sold only through licensed channels.",
      srcName: "Qatar customs guidance for travellers",
      cats: M(A, { "meat-raw": D, "meat-cooked": D, "meat-dried": D, "meat-processed": D, "meat-canned": D, produce: D, seeds: D, petfood: D }) },
    malaysia: { name: "Malaysia", fine: "Meat and meat products need an import permit and halal certification; unpermitted meat in personal luggage is commonly confiscated.",
      srcName: "Royal Malaysian Customs \u2014 Traveler's Guide", srcUrl: "https://www.customs.gov.my/en/individu/pengembara/travelers-guide",
      cats: M(D, { processed: A, baby: A, petfood: D }) },
    turkey: { name: "Türkiye", fine: "Raw meat is not accepted in personal luggage; processed personal foods in modest quantities are generally accepted.",
      srcName: "Türkiye Ministry of Foreign Affairs \u2014 Information on Turkish Customs", srcUrl: "https://www.mfa.gov.tr/turkiye_ye-ait-gumruk-bilgileri.en.mfa",
      cats: M(D, { "meat-raw": B, processed: A, baby: A, petfood: D }) },
    china: { name: "China", fine: "Meat in any form and fresh fruit are on China's prohibited list for passenger baggage and are confiscated.",
      srcName: "China customs (GACC) prohibited-items list for passenger baggage (MFA consulate guidance)", srcUrl: "https://sydney.china-consulate.gov.cn/eng/zlgdt/previous2024b_/202208/t20220825_10752452.htm",
      cats: M(D, { "meat-raw": B, "meat-cooked": B, "meat-dried": B, "meat-processed": B, "meat-canned": B, produce: B, eggs: B, seeds: B, homemade: B, petfood: B, processed: A, baby: A }) },
    "south-korea": { name: "South Korea", fine: "All meat products and fresh fruit are prohibited in passenger baggage and are confiscated; undeclared animal products can bring fines.",
      srcName: "South Korea animal and plant quarantine guidance for travellers",
      cats: M(D, { "meat-raw": B, "meat-cooked": B, "meat-dried": B, "meat-processed": B, "meat-canned": B, produce: B, eggs: B, homemade: B, petfood: B, processed: A, baby: A }) },
    india: { name: "India", fine: "India's customs declaration specifically asks about meat and dairy products and about seeds, plants, fruits and other planting material, and plants and their produce are restricted goods under CBIC's traveller guidance. Undeclared or restricted goods can be seized and penalised under local law. Declaring is the safe route.",
      srcName: "India CBIC Guide for Travellers — prohibited and restricted goods (plants and their produce, including fruits and seeds, are restricted; the arrival declaration asks about meat/dairy and seeds/plants/fruits)",
      cats: M(D, { processed: A, baby: A, petfood: D }) }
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
    homemade: "Homemade food cannot be verified — no label, no ingredient list, no process an officer can check — so strict borders refuse it.",
    petfood: "Pet food counts as an animal product in biosecurity law, not as a souvenir. The UK and EU allow it from outside their area only where a pet needs it for medical reasons (up to 2 kg, branded and unopened); meat-based pet food follows the meat rules in Japan, China and South Korea."
  };

  var ALIASES = {
    pickle: "achar mango pickle", mithai: "barfi laddu gulab jamun sweets",
    ghee: "butter desi ghee", dates: "khajoor", "baby-formula": "formula milk powder infant",
    honey: "shahad", jerky: "biltong dried meat", sausages: "salami pepperoni cured",
    "planting-seeds": "seeds garden planting", herbs: "herbal tea",
    "homemade-food": "biryani curry home cooked", "cooked-meat": "kebab curry chicken",
    "protein-powder": "whey protein", "pet-food": "dog food cat food kibble",
    "dried-fish": "bombay duck seafood", masala: "garam masala spices powder",
    cheese: "paneer", eggs: "anda", rice: "chawal basmati", lentils: "dal daal beans"
  };
  function searchItems(query) {
    var q = String(query || "").trim().toLowerCase();
    if (!q) return [];
    return ITEMS.filter(function (it) {
      var hay = (it[1] + " " + (ALIASES[it[0]] || "")).toLowerCase();
      return q.split(/\s+/).every(function (w) { return hay.indexOf(w) !== -1; });
    }).map(function (it) { return { id: it[0], name: it[1] }; });
  }
  function compareItem(itemId) {
    return Object.keys(DESTS).map(function (k) {
      var r = verdictFor(itemId, k);
      return { destId: k, dest: DESTS[k].name, verdict: r ? r.verdict : null };
    });
  }

  function verdictFor(itemId, destId) {
    var item = null;
    for (var i = 0; i < ITEMS.length; i++) if (ITEMS[i][0] === itemId) item = ITEMS[i];
    var dest = DESTS[destId];
    if (!item || !dest) return null;
    /* Item-level override (dest.items[itemId]) wins over the category
       verdict — for items whose official rule differs from their
       category (e.g. Australia: raw rice is banned while lentils,
       also grains, are declare). */
    var v = (dest.items && dest.items[itemId]) || dest.cats[item[2]] || dest.cats.base;
    /* "What to do instead" is surfaced ONLY where the destination data
       already carries an alternative/disposal note for this category
       (dest.alt / dest.disposal maps). No destination data carries one
       today, so this is empty for every pair — never invented here. */
    var alt = (dest.alt && dest.alt[item[2]]) || (dest.disposal && dest.disposal[item[2]]) || "";
    return { item: item[1], dest: dest.name, verdict: v, cat: item[2],
             why: CAT_WHY[item[2]], fine: dest.fine, alternative: alt,
             srcName: dest.srcName || "", srcUrl: dest.srcUrl || "" };
  }

  var api = { ITEMS: ITEMS, DESTS: DESTS, verdictFor: verdictFor, searchItems: searchItems, compareItem: compareItem };
  if (typeof module !== "undefined" && module.exports) { module.exports = api; return; }
  if (typeof window !== "undefined") { window.CanIPackIt = api; }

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
      ? "You may be able to bring it — you must declare it and it will be inspected. If it is not allowed it will be taken from you, but declaring is never fined."
      : "Leave it out of the bag. If it is found — declared or not — it will be taken and destroyed, and in strict countries the fine follows.";
    out.innerHTML = '<div class="verdict ' + L[1] + '"><span class="v-tag">' + L[0] + '</span>' +
      "<h3>" + r.item + " → " + r.dest + "</h3><p>" + advice + "</p><p>" + r.why + "</p>" +
      (r.alternative ? '<p class="alt-note"><strong>What to do instead:</strong> ' + r.alternative + "</p>" : "") +
      '<p class="small"><strong>If it goes wrong:</strong> ' + r.fine + "</p>" +
      (r.srcUrl
        ? '<p class="small"><strong>Official source:</strong> <a href="' + r.srcUrl + '" target="_blank" rel="noopener">' + r.srcName + "</a></p>"
        : '<p class="small"><strong>Official source:</strong> ' + r.srcName + "</p>") +
      '<p class="small">Guidance from official biosecurity sources, checked 5 December 2026. The officer at the border decides, and rules for travellers from countries with active animal-disease outbreaks can be stricter than the general rule shown here.</p>' +
      '<p><button type="button" class="btn btn-ghost cp-copy" data-item="' + item + '" data-dest="' + dest + '">Copy this verdict + link</button> <span class="small cp-copied" aria-live="polite"></span></p></div>' +
      '<div class="compare"><h3>Same food, every destination</h3><p class="small">Tap a destination to see its full verdict for ' + r.item.toLowerCase() + '.</p><div class="compare-grid">' +
      compareItem(item).map(function (c) {
        return '<button type="button" class="compare-chip chip-' + c.verdict + (c.destId === dest ? " is-current" : "") + '" data-compare-dest="' + c.destId + '" aria-pressed="' + (c.destId === dest) + '">' + c.dest + " · " + LABELS[c.verdict][0] + "</button>";
      }).join("") + "</div></div>";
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
    /* Pre-fill from the URL (?item=…&dest=…), e.g. a full-matrix cell
       link — only values that are real options are applied. */
    try {
      var q = new URLSearchParams(window.location.search);
      function apply(sel, val) {
        if (!val) return;
        for (var i = 0; i < sel.children.length; i++) {
          if (sel.children[i].value === val) { sel.value = val; return; }
        }
      }
      apply(si, q.get("item")); apply(sd, q.get("dest"));
    } catch (err) { /* no query string support: default selection stands */ }
    si.addEventListener("change", render); sd.addEventListener("change", render);
    /* Popular quick-picks */
    var chips = document.getElementById("cp-chips");
    if (chips && chips.appendChild) {
      ["honey","cheese","dates","mithai","pickle","pet-food"].forEach(function (id) {
        var it = ITEMS.filter(function (x) { return x[0] === id; })[0];
        if (!it) return;
        var b = document.createElement("button");
        b.type = "button"; b.className = "quick-chip"; b.textContent = it[1];
        b.addEventListener("click", function () { si.value = id; render(); });
        chips.appendChild(b);
      });
    }
    /* Item search with aliases (achar, barfi, khajoor…) */
    var search = document.getElementById("cp-search"), suggest = document.getElementById("cp-suggest");
    if (search && suggest && search.addEventListener) {
      search.addEventListener("input", function () {
        var hits = searchItems(search.value).slice(0, 8);
        suggest.innerHTML = "";
        if (!search.value.trim()) return;
        if (!hits.length) {
          suggest.innerHTML = '<p class="small">No match in the 34 foods — try a simpler word (e.g. \u201choney\u201d, \u201cspices\u201d), or pick from the list below. If it is not listed, declare it at the border and let the officer decide.</p>';
          return;
        }
        hits.forEach(function (h) {
          var b = document.createElement("button");
          b.type = "button"; b.className = "quick-chip"; b.textContent = h.name;
          b.addEventListener("click", function () { si.value = h.id; search.value = h.name; suggest.innerHTML = ""; render(); });
          suggest.appendChild(b);
        });
      });
      search.addEventListener("keydown", function (e) {
        if (e.key !== "Enter") return;
        e.preventDefault();
        var hits = searchItems(search.value);
        if (hits.length) { si.value = hits[0].id; suggest.innerHTML = ""; render(); }
      });
    }
    /* Compare strip + copy verdict (delegated: verdict re-renders) */
    var out = document.getElementById("cp-result");
    if (out && out.addEventListener) out.addEventListener("click", function (e) {
      var chip = e.target.closest ? e.target.closest("[data-compare-dest]") : null;
      if (chip) { sd.value = chip.getAttribute("data-compare-dest"); render(); return; }
      var copy = e.target.closest ? e.target.closest(".cp-copy") : null;
      if (copy) {
        var r = verdictFor(copy.getAttribute("data-item"), copy.getAttribute("data-dest"));
        var url = window.location.origin + "/?item=" + copy.getAttribute("data-item") + "&dest=" + copy.getAttribute("data-dest") + "#checker";
        var text = r.item + " \u2192 " + r.dest + ": " + LABELS[r.verdict][0] + ". " + url + " (guidance from official sources; the officer at the border decides)";
        var done = function () { var n = out.querySelector(".cp-copied"); if (n) n.textContent = "Copied \u2713"; };
        if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, done);
        else done();
      }
    });
    render();
  });
})();
