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
    "page-bottom": "<script>atOptions={'key':'b020c59d040c0a614418199dfcea3645','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/b020c59d040c0a614418199dfcea3645/invoke.js\"></script>",
    "native": "<script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/715129d04d122d048368ab27ffa239b6/invoke.js\"></script><div id=\"container-715129d04d122d048368ab27ffa239b6\"></div>"
  }
};
/* 16 Dec ads fix: Native split out of page-bottom into its own "native"
   slot near the tool/result; sequential loader below. Existing keys only. */
/* Loader (16 Dec fix): slots load ONE AT A TIME. The banner units share the
   global `atOptions`; injecting them together let a later unit's config
   overwrite an earlier one before its script ran, so at most one banner
   could show. Sequential loading keeps each config with its script.
   - "Advertisement" label only when an ad actually fills (.filled).
   - A slot whose ad never fills removes itself after 20s (was 4.5s /
     never, which deleted slow ads or left labelled empty boxes).
   - A slot hidden by CSS at this width (728px leader on phones) is
     not loaded at all — no invisible impressions. */
(function () {
  var cfg = window.ADS_CONFIG;
  if (!cfg || !cfg.slots) return;
  function filled(el) {
    var ok = false;
    el.querySelectorAll("iframe").forEach(function (f) {
      if (f.offsetHeight > 0) ok = true;
    });
    if (!ok) {
      el.querySelectorAll("[id^='container-']").forEach(function (c) {
        if (c.childElementCount > 0 && c.offsetHeight > 0) ok = true;
      });
    }
    return ok;
  }
  function watch(el) {
    var tries = 0;
    var t = setInterval(function () {
      tries++;
      if (filled(el)) { el.classList.add("filled"); clearInterval(t); }
      else if (tries >= 40) { clearInterval(t); el.remove(); } /* 20s */
    }, 500);
  }
  function run() {
    var queue = Array.prototype.slice.call(document.querySelectorAll(".ad-slot[data-slot]"));
    (function loadNext() {
      var el = queue.shift();
      if (!el) return;
      var code = cfg.slots[el.getAttribute("data-slot")];
      if (!code) { el.remove(); loadNext(); return; }
      if (getComputedStyle(el).display === "none") { loadNext(); return; }
      var label = document.createElement("div");
      label.className = "ad-label";
      label.textContent = "Advertisement";
      var body = document.createElement("div");
      body.className = "ad-body";
      body.innerHTML = code;
      el.appendChild(label);
      el.appendChild(body);
      watch(el);
      var scripts = Array.prototype.slice.call(body.querySelectorAll("script"));
      (function runScript() {
        var old = scripts.shift();
        if (!old) { loadNext(); return; }
        var s = document.createElement("script");
        for (var i = 0; i < old.attributes.length; i++) {
          s.setAttribute(old.attributes[i].name, old.attributes[i].value);
        }
        if (old.textContent) s.textContent = old.textContent;
        var advanced = false;
        function advance() { if (!advanced) { advanced = true; runScript(); } }
        if (s.src) {
          s.onload = advance;
          s.onerror = advance;
          setTimeout(advance, 4000); /* never stall the queue */
        }
        old.replaceWith(s);
        if (!s.src) advance();
      })();
    })();
    
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
