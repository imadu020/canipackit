/* CanIPackIt — ad loader. Adsterra wired 5 Dec 2026 (site 6255118).
   page-top = 728x90 banner · in-content = 300x250 banner (same existing
   unit, second placement: after the checker/results on the homepage and
   at the end of the article on guide pages) · page-bottom = 300x250
   banner + Native banner (below content). Banner/native formats only —
   nothing that opens tabs or floats over content.
   Empty slots remove themselves — nothing shows.
   Per-placement invoke keys wired 9 Dec 2026 (Adsterra harvest): Native 32674534 · Smartlink 32674535 · 300x250 32674536 · 728x90 32674537. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'854f6882b3724ff1e99c9a835dc6a297','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/854f6882b3724ff1e99c9a835dc6a297/invoke.js\"></script>",
    "in-content": "<script>atOptions={'key':'b020c59d040c0a614418199dfcea3645','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/b020c59d040c0a614418199dfcea3645/invoke.js\"></script>",
    "page-bottom": "<script>atOptions={'key':'b020c59d040c0a614418199dfcea3645','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/b020c59d040c0a614418199dfcea3645/invoke.js\"></script><script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/715129d04d122d048368ab27ffa239b6/invoke.js\"></script><div id=\"container-715129d04d122d048368ab27ffa239b6\"></div>"
  }
};
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function fill(slot) {
    var code = cfg.slots[slot.getAttribute("data-slot")];
    if (!code) return false;
    var label = document.createElement("div");
    label.className = "ad-label";
    label.textContent = "Advertisement";
    slot.appendChild(label);
    var box = document.createElement("div");
    box.innerHTML = code;
    slot.appendChild(box);
    /* Adsterra codes are script tags — re-run them so they execute */
    box.querySelectorAll("script").forEach(function (old) {
      var s = document.createElement("script");
      for (var i = 0; i < old.attributes.length; i++) {
        s.setAttribute(old.attributes[i].name, old.attributes[i].value);
      }
      s.textContent = old.textContent;
      old.replaceWith(s);
    });
    slot.classList.add("filled");
    return true;
  }
  function run() {
    document.querySelectorAll(".ad-slot[data-slot]").forEach(function (slot) {
      if (!fill(slot)) {
        /* No code yet: remove the empty slot so no blank box ever shows */
        setTimeout(function () { slot.remove(); }, 4500);
      }
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
