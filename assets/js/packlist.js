/* CanIPackIt — My packing list.
   A device-only trip packing list built from the checker's own verdicts.
   Entries store only an item id + destination id; the verdict shown is
   always recomputed live from the checker data (window.CanIPackIt /
   tool.js), so a list entry can never drift from the checker's answer.
   The list lives in this browser's localStorage only — nothing is
   uploaded, there is no account, and clearing browser data clears it. */
(function () {
  "use strict";

  var KEY = "canipackit-packlist-v1";

  var GROUPS = [
    { verdict: "banned", title: "⛔ DO NOT PACK — prohibited at this destination", note: "Leave these out of the bag entirely. Found at the border, they are taken and destroyed — and in strict countries the fine follows." },
    { verdict: "declare", title: "Declare on arrival", note: "You can usually bring these, but you must declare them on the arrival form and let an officer inspect them. Declaring is never the offence — hiding is." },
    { verdict: "allowed", title: "Allowed — pack it", note: "Keep items in their original sealed packaging where you can — that is what makes them low-risk." }
  ];

  function loadEntries(storage) {
    try {
      var raw = storage.getItem(KEY);
      if (!raw) return [];
      var arr = JSON.parse(raw);
      if (!Array.isArray(arr)) return [];
      return arr.filter(function (e) {
        return e && typeof e.item === "string" && typeof e.dest === "string";
      });
    } catch (err) { return []; }
  }

  function saveEntries(storage, entries) {
    try { storage.setItem(KEY, JSON.stringify(entries)); } catch (err) { /* storage full/blocked: list simply does not persist */ }
  }

  function addEntry(entries, itemId, destId) {
    for (var i = 0; i < entries.length; i++) {
      if (entries[i].item === itemId && entries[i].dest === destId) return entries.slice();
    }
    return entries.concat([{ item: itemId, dest: destId }]);
  }

  function removeEntry(entries, itemId, destId) {
    return entries.filter(function (e) { return !(e.item === itemId && e.dest === destId); });
  }

  /* Enrich each stored entry with the checker's live verdict and group
     by verdict: banned first, then declare, then allowed. Entries whose
     item/destination no longer resolve are dropped, never guessed. */
  function groupEntries(entries, verdictFor) {
    var groups = { banned: [], declare: [], allowed: [] };
    entries.forEach(function (e) {
      var r = verdictFor(e.item, e.dest);
      if (!r || !groups[r.verdict]) return;
      groups[r.verdict].push({ itemId: e.item, destId: e.dest, item: r.item, dest: r.dest, verdict: r.verdict });
    });
    return groups;
  }

  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  var CHIP = { banned: "⛔ DO NOT PACK", declare: "Declare it", allowed: "Allowed" };

  function renderListHTML(entries, verdictFor) {
    if (!entries.length) {
      return '<p class="pack-empty">Your list is empty. Check an item above, then tap <strong>＋ Add to my packing list</strong> — the verdict travels with the item.</p>';
    }
    var groups = groupEntries(entries, verdictFor);
    var html = "";
    GROUPS.forEach(function (g) {
      var rows = groups[g.verdict];
      if (!rows.length) return;
      html += '<div class="pack-group pack-' + g.verdict + '"><h3>' + g.title + "</h3><p class=\"small\">" + g.note + "</p><ul>";
      rows.forEach(function (r) {
        html += '<li><span class="pack-chip chip-' + r.verdict + '">' + CHIP[r.verdict] + "</span> " +
          "<strong>" + esc(r.item) + "</strong> → " + esc(r.dest) +
          ' <button type="button" class="pack-remove" data-item="' + esc(r.itemId) + '" data-dest="' + esc(r.destId) + '" aria-label="Remove ' + esc(r.item) + ' for ' + esc(r.dest) + '">Remove</button></li>';
      });
      html += "</ul></div>";
    });
    return html;
  }

  var api = { KEY: KEY, GROUPS: GROUPS, loadEntries: loadEntries, saveEntries: saveEntries,
              addEntry: addEntry, removeEntry: removeEntry, groupEntries: groupEntries,
              renderListHTML: renderListHTML };
  if (typeof module !== "undefined" && module.exports) { module.exports = api; return; }

  document.addEventListener("DOMContentLoaded", function () {
    var host = document.getElementById("pack-list");
    var addBtn = document.getElementById("cp-add");
    if (!host || !window.CanIPackIt) return;
    var storage = window.localStorage;
    var entries = loadEntries(storage);

    function paint() {
      host.innerHTML = renderListHTML(entries, window.CanIPackIt.verdictFor);
      var count = document.getElementById("pack-count");
      if (count) count.textContent = entries.length ? " (" + entries.length + (entries.length === 1 ? " item" : " items") + ")" : "";
    }

    if (addBtn) {
      addBtn.addEventListener("click", function () {
        var si = document.getElementById("cp-item"), sd = document.getElementById("cp-dest");
        if (!si || !sd) return;
        var before = entries.length;
        entries = addEntry(entries, si.value, sd.value);
        if (entries.length !== before) { saveEntries(storage, entries); paint(); }
        var list = document.getElementById("packing-list");
        if (list) list.scrollIntoView({ behavior: "smooth", block: "nearest" });
      });
    }

    host.addEventListener("click", function (ev) {
      var b = ev.target && ev.target.closest ? ev.target.closest(".pack-remove") : null;
      if (!b) return;
      entries = removeEntry(entries, b.getAttribute("data-item"), b.getAttribute("data-dest"));
      saveEntries(storage, entries);
      paint();
    });

    var clearBtn = document.getElementById("pack-clear");
    if (clearBtn) clearBtn.addEventListener("click", function () {
      entries = []; saveEntries(storage, entries); paint();
    });
    var printBtn = document.getElementById("pack-print");
    if (printBtn) printBtn.addEventListener("click", function () { window.print(); });

    paint();
  });
})();
