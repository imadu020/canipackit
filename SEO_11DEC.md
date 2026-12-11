# CanIPackIt — Enhancement + SEO/Query Pass, 11 Dec 2026

Live: https://canipackit.pages.dev (verified 200 before starting) · Brand #AD1457 · Scope kept: food & biosecurity only (34 foods × 16 destinations = 544 verdicts). Aviation/cabin expansion NOT touched — owner's pending decision.

**GSC/Bing query data: PARKED** (websites login unavailable). This pass used keyword/competitor web research instead; no query volumes are claimed. Ranking #1 is the aim, never promised.

## Evidence / competitor notes (web research, 11 Dec)
- Official pages (DAFF Australia, GOV.UK, MPI NZ) rank for "can I bring food into X" — they answer one country, in inspector language. Third-party guides (NZ Pocket Guide, Things To Bring Back, Australia Backpackers Guide) and single-country checkers (e.g. a UK-only food checker) fill the plain-English gap.
- Query intent patterns targeted: "can I bring [food] into [country]", "how much food can I bring into Canada", "what food must I declare", "is [food] banned in [country]", South-Asian suitcase items (achar, barfi, mithai, dates, ghee).
- Our gap vs competitors: no item search (34-item dropdown only), no same-food-across-countries view, no shareable verdict, and 8 of 16 destinations had no guide page (Canada, China, UAE among them).

## Changes shipped
1. **Item search** in the checker with aliases (achar→pickle, barfi→mithai, khajoor→dates, whey→protein powder, dog food→pet food…), live suggestion chips, Enter picks first match, honest no-match guidance ("declare it and let the officer decide").
2. **Popular checks** quick-pick chips: Honey, Cheese, Dates, Milk sweets, Homemade pickle, Pet food.
3. **"Same food, every destination" compare strip** under every verdict: all 16 destinations colour-coded by verdict, tap to switch destination. Verdicts are the checker's own data (test-asserted).
4. **Copy this verdict + link** button (shareable `?item=&dest=#checker` deep link with verdict text).
5. **Contrast bug fix (release-blocking class):** the checker panel sits inside the deep hero band and was inheriting hero white text — "The checker" heading, field labels and verdict advice were white-on-white/pink. Screenshot-verified before/after; ink text forced on the white panel.
6. **Three new destination guides** (existing scope/data only, facts from the checker's already-verified official sources, checked 5 Dec 2026):
   - `/canada-food-rules/` — "Can I Bring Food Into Canada? Declare All Food — Limits & Fines" (20 kg/category, CAD 1,300, CBSA link)
   - `/china-food-rules/` — "Can I Bring Food Into China? Meat & Fresh Fruit Are Prohibited" (GACC list via MFA consulate link)
   - `/uae-food-rules/` — "Can I Bring Food Into the UAE? Personal Quantities & the Homemade Ban" (Dubai Customs link; no alcohol promotion)
   Each: query-led title, ~150-char meta, canonical, OG/Twitter (shared head), BreadcrumbList + FAQPage schema matching visible FAQ, checker deep links, internal links, standard 3 ad slots.
7. **Meta descriptions trimmed** to ~143–160 chars where they were 208–360: home (338→149), about (360→151), UK (208→160), Japan (234→155), Singapore (240→143), India (239→146).
8. Homepage destination cards added for Canada/China/UAE; sitemap now exactly 19 indexable pages (auto-generated); internal-link audit clean (0 bad links); every page 1×H1, 3 ad slots.
9. **Ads byte-untouched:** `assets/js/ads.js` not modified; no new formats, no Popunder/Social Bar, one Native max as settled.

## Verification (own-result)
- Tests: `node tests/seo11dec.test.js` 4/4 (search aliases, compare verdicts = checker verdicts for sampled foods, new pages in sitemap with FAQ schema/canonical/ads/meta, homepage search+chips+meta) + existing `beyond.test.js` 10/10 + `packlist.test.js` 9/9.
- Headless Chromium screenshots (local build): `?item=honey&dest=new-zealand` renders "DO NOT BRING IT — Honey → New Zealand" with readable advice, search box, popular chips, copy button, compare strip heading; Canada guide at 390px renders cleanly, no overflow seen.
- Live verification after push: see commit report (pages return 200 with new content).

## IndexNow
Submitted changed/new URLs after live verification (result in commit report).

## Top how-to queries for the tutorial-video lane
1. Can I bring honey into New Zealand / the EU / Australia? (checker demo)
2. How much food can I bring into Canada — and what must I declare?
3. Can I bring cheese, ghee or mithai into the UK after the April 2025 ban?
4. What food do I have to declare in Australia — and what is the fine if I don't?
5. Can I bring homemade food (biryani/achar) into Dubai, Australia or the UK?

## Deferrals (honest)
- Aviation/cabin scope expansion: owner's decision, untouched.
- Remaining destinations without guide pages: Saudi Arabia, Qatar, Malaysia, Türkiye, South Korea (Qatar/Korea sources are name-only — guide pages wait for a verifiable official traveller page).
- Origin-country input, airline selector, bag-size checker: competitor gaps from 8 Dec review, still open.
- Live GSC query data parked until websites login returns; re-target then.
- Physical-device pass + owner's rendered-eye verdict remain final acceptance. All completions agent-claimed awaiting Imad's verdict.
