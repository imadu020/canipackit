/* CanIPackIt — Full matrix browse.
   Renders every food x destination combination from the checker's own
   data (window.CanIPackIt / tool.js): 34 foods x 16 destinations.
   Every count on the page is computed here from that data at render
   time — nothing is typed in. Every cell links to the homepage checker
   pre-filled for that pair (/?item=…&dest=…#checker), so the verdict a
   visitor lands on is the checker's own, recomputed there.
   A cell shows "what to do instead" text ONLY when the checker's data
   for that pair already carries an alternative/disposal note; the data
   currently carries none, so no such text is rendered. */
(function () {
  "use strict";

  var LABELS = { allowed: "Allowed", declare: "Declare it", banned: "Do not bring it" };

  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  /* The alternative/disposal note for a verdict result, if — and only
     if — the checker data carries one for that pair. */
  function alternativeOf(r) {
    if (!r) return "";
    return r.alternative || r.disposal || r.altNote || "";
  }

  function buildCells(items, dests, verdictFor) {
    var cells = [];
    items.forEach(function (it) {
      Object.keys(dests).forEach(function (destId) {
        var r = verdictFor(it[0], destId);
        if (!r) return;
        cells.push({ itemId: it[0], item: r.item, destId: destId, dest: r.dest,
                     verdict: r.verdict, alternative: alternativeOf(r) });
      });
    });
    return cells;
  }

  function filterCells(cells, f) {
    f = f || {};
    return cells.filter(function (c) {
      if (f.item && c.itemId !== f.item) return false;
      if (f.dest && c.destId !== f.dest) return false;
      if (f.verdict && c.verdict !== f.verdict) return false;
      return true;
    });
  }

  function countByVerdict(cells) {
    var counts = { allowed: 0, declare: 0, banned: 0, total: cells.length };
    cells.forEach(function (c) { if (counts[c.verdict] !== undefined) counts[c.verdict]++; });
    return counts;
  }

  function checkerHref(c) {
    return "/?item=" + encodeURIComponent(c.itemId) + "&dest=" + encodeURIComponent(c.destId) + "#checker";
  }

  function renderMatrixHTML(cells) {
    var html = "";
    cells.forEach(function (c) {
      html += '<a class="mx-cell mx-' + c.verdict + '" data-item="' + esc(c.itemId) + '" data-dest="' + esc(c.destId) +
        '" data-verdict="' + c.verdict + '" href="' + checkerHref(c) + '">' +
        '<span class="mx-pair"><strong>' + esc(c.item) + "</strong> → " + esc(c.dest) + "</span>" +
        '<span class="mx-tag tag-' + c.verdict + '">' + LABELS[c.verdict] + "</span>" +
        (c.alternative ? '<span class="mx-alt"><strong>What to do instead:</strong> ' + esc(c.alternative) + "</span>" : "") +
        "</a>";
    });
    return html;
  }

  function countText(shown, all) {
    var s = countByVerdict(shown), t = countByVerdict(all);
    return "Showing " + s.total + " of " + t.total + " combinations — " +
      s.allowed + " allowed · " + s.declare + " declare · " + s.banned + " do not bring";
  }

  var api = { LABELS: LABELS, buildCells: buildCells, filterCells: filterCells,
              countByVerdict: countByVerdict, checkerHref: checkerHref,
              renderMatrixHTML: renderMatrixHTML, countText: countText, alternativeOf: alternativeOf };
  if (typeof module !== "undefined" && module.exports) { module.exports = api; return; }

  document.addEventListener("DOMContentLoaded", function () {
    var grid = document.getElementById("mx-grid");
    if (!grid || !window.CanIPackIt) return;
    var apiData = window.CanIPackIt;
    var cells = buildCells(apiData.ITEMS, apiData.DESTS, apiData.verdictFor);
    var si = document.getElementById("mx-item"), sd = document.getElementById("mx-dest"), sv = document.getElementById("mx-verdict");
    var count = document.getElementById("mx-count");

    function addOption(sel, value, text) {
      var o = document.createElement("option"); o.value = value; o.textContent = text; sel.appendChild(o);
    }
    if (si) { addOption(si, "", "All foods"); apiData.ITEMS.forEach(function (it) { addOption(si, it[0], it[1]); }); }
    if (sd) { addOption(sd, "", "All destinations"); Object.keys(apiData.DESTS).forEach(function (k) { addOption(sd, k, apiData.DESTS[k].name); }); }
    if (sv) { addOption(sv, "", "All verdicts"); Object.keys(LABELS).forEach(function (k) { addOption(sv, k, LABELS[k]); }); }

    function paint() {
      var shown = filterCells(cells, { item: si ? si.value : "", dest: sd ? sd.value : "", verdict: sv ? sv.value : "" });
      grid.innerHTML = shown.length ? renderMatrixHTML(shown) : '<p class="pack-empty">No combinations match those filters.</p>';
      if (count) count.textContent = countText(shown, cells);
    }
    [si, sd, sv].forEach(function (sel) { if (sel) sel.addEventListener("change", paint); });
    paint();
  });
})();
