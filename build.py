#!/usr/bin/env python3
"""CanIPackIt — can I pack it? Food & biosecurity checker for travellers.
Static build, fleet pattern. Colour #AD1457. Checked 5 December 2026.
Facts from official biosecurity sources (DAFF/ABF, MPI, CBP/APHIS,
GOV.UK, EU, MAFF, SFA, CFIA, GACC)."""
import json, os, re

BASE = "https://canipackit.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "5 December 2026"
DISCLAIMER = ("CanIPackIt gives general guidance from official biosecurity sources. "
              "It is not legal advice, and the officer at the border makes the final decision on every item.")

NAV = [("Checker", "/"), ("Full matrix", "/matrix/"), ("Australia", "/australia-food-rules/"), ("UK ban", "/uk-meat-dairy-ban/"),
       ("USA", "/us-food-declaration/"), ("Japan", "/japan-food-rules/"), ("Singapore", "/singapore-food-rules/"),
       ("Declare it", "/declare-it/"), ("About", "/about/")]


def head(title, desc, path, ld_extra="", noindex=False):
    url = BASE + path
    ld = ('{"@context":"https://schema.org","@type":"WebSite","name":"CanIPackIt","url":"' + BASE + '/"}')
    robots = '<meta name="robots" content="noindex, follow">' if noindex else ''
    canon = '' if noindex else f'<link rel="canonical" href="{url}">'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}{canon}
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<meta name="msvalidate.01" content="1E87C6B7FD19545AFC1FB12AB9DDC39A">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-WSRVNBKVH6"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', 'G-WSRVNBKVH6');
</script>
<meta property="og:type" content="website">
<meta property="og:site_name" content="CanIPackIt">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="/assets/logo.svg">
<link rel="icon" type="image/png" sizes="48x48" href="/assets/icons/favicon-48.png">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/icons/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/icons/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/icons/apple-touch-icon.png">
<meta name="theme-color" content="#AD1457">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@700;800;900&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/css/style.css?v=rounded18">
<script type="application/ld+json">{ld}</script>
{ld_extra}
</head>
<body>
<header class="site-head">
  <a class="brand" href="/"><img class="brand-mark" src="/assets/logo.svg" alt="" width="30" height="30">Can<span>IPackIt</span></a>
  <nav>{''.join(f'<a href="{h}">{t}</a>' for t, h in NAV)}</nav>
</header>
<main>
<div class="ad-slot leader-slot" data-slot="page-top"></div>
"""


SISTERS = [
    ("Arrival Atlas", "A", "#0066FF", "https://arrival-atlas.pages.dev", "Digital arrival forms for every country, with your personal filing window"),
    ("ETA Atlas", "E", "#FFD500", "https://eta-atlas.pages.dev", "Every electronic travel authorisation (ETIAS, ETA, ESTA) checked for your trip"),
    ("Travel Rules Wire", "T", "#00695C", "https://travel-rules-wire.pages.dev", "Travel rule changes, logged and dated as they happen"),
]


def sisters():
    cards = "".join(
        f'<a class="sister-card" style="--sc:{c}" href="{u}">'
        f'<span class="sister-mark">{m}</span><span class="sister-body"><strong>{n}</strong>'
        f'<span>{d}</span></span><span class="sister-go">Open →</span></a>'
        for n, m, c, u, d in SISTERS)
    return f"""<section class="sisters wrap">
  <p class="eyebrow">More from the fleet</p>
  <h2>Related sites</h2>
  <div class="sister-grid">{cards}</div>
</section>
"""



# ------------------------------------------------------------ fleet directory
# "All our websites" — the complete live fleet (FLEET_DIRECTORY_SPEC, 5 Dec 2026).
# Live since 5 Dec 2026: excluded from its own directory; all other 45 fleet sites listed.
DIRECTORY = [('Study & Scholarships',
  [('ScholarPath', 'https://web.scholarpath.workers.dev', 'Scholarships for Pakistani students'),
   ('Scholarship Deadline Wire',
    'https://scholarship-deadline-wire.pages.dev',
    'Verified scholarship deadlines, dated'),
   ('Meritwala', 'https://meritwala.pages.dev', 'MDCAT merit calculator'),
   ('GradeHisab', 'https://gradehisab.pages.dev', 'GPA & CGPA calculator'),
   ('Typing Test Hub', 'https://typingtesthub.pages.dev', 'Typing speed test & courses'),
   ('FundsProof', 'https://fundsproof.pages.dev', 'Proof-of-funds calculator for visas')]),
 ('Travel & Visas',
  [('ETA Atlas', 'https://eta-atlas.pages.dev', 'ETA, ESTA & ETIAS checker'),
   ('Arrival Atlas', 'https://arrival-atlas.pages.dev', 'Digital arrival forms guide'),
   ('Travel Rules Wire', 'https://travel-rules-wire.pages.dev', 'Travel rules, dated changes'),
   ('Descent Atlas', 'https://citizenship-atlas.pages.dev', 'Citizenship by descent checker'),
   ('Work-Abroad Finder', 'https://work-abroad-finder.pages.dev', 'Work abroad by passport & age'),
   ('UAE Fines Hub', 'https://uae-fines-hub.pages.dev', 'UAE fines & overstay costs'),
   ('Gulf Settlement Wire',
    'https://gulf-settlement-wire.pages.dev',
    'Gulf gratuity & settlement rights'),
   ('PaperChain', 'https://paperchain.pages.dev', 'Apostille & attestation chain builder'),
   ('Family Rights Atlas',
    'https://family-rights-atlas.pages.dev',
    'Spouse & dependant rights abroad'),
   ('CertRoute', 'https://certroute.pages.dev', 'Vaccine certificate checker')]),
 ('Creator Tools',
  [('CreatorFlow', 'https://creatorsflow-ai.pages.dev', 'Free tools for YouTubers'),
   ('SubtitleFlow', 'https://subtitleflow-ai.pages.dev', 'Subtitle tools & converters'),
   ('Creator Money Wire', 'https://creator-money-wire.pages.dev', 'YouTube pay & policy news'),
   ('YT Earnings', 'https://yt-earnings.pages.dev', 'YouTube money calculator'),
   ('PriceMyDeal', 'https://pricemydeal.pages.dev', 'Brand-deal price calculator'),
   ('CutMint', 'https://cutmint.pages.dev', 'Auto video editor in your browser'),
   ('SoundMint', 'https://soundmint-b7t.pages.dev', 'Beat maker & voice studio'),
   ('ToonMint', 'https://toonmint.pages.dev', 'Cartoon & animation maker'),
   ('PhotoMint', 'https://photomint.pages.dev', 'Photo editor & ID photos'),
   ('GuestMint', 'https://guestmint.pages.dev', 'Record podcast guests remotely'),
   ('ClipMint', 'https://clipmint-580.pages.dev', 'Shorts clipping & captions service')]),
 ('Money & Pakistan Tools',
  [('PakCalc', 'https://pakcalc.pages.dev', 'Pakistan income tax calculator'),
   ('BijliHisab', 'https://bijlihisab.pages.dev', 'Electricity bill calculator'),
   ('PhoneHisab', 'https://phonehisab.pages.dev', 'Mobile PTA tax calculator')]),
 ('Everyday Tools',
  [('Data File Workbench', 'https://datafileworkbench.pages.dev', 'Convert & clean data files'),
   ('PDF Tools Hub', 'https://pdftoolshub.pages.dev', 'PDF tools in your browser'),
   ('Image Tools Hub', 'https://imagetoolshub-38j.pages.dev', 'Image tools in your browser'),
   ('Text Tools Hub', 'https://texttoolshub.pages.dev', 'Word counter & text tools'),
   ('DraftMint', 'https://draftmint.pages.dev', 'Writing tools & word finder'),
   ('Datemint', 'https://datemint.pages.dev', 'Age & date calculators'),
   ('Qraftly', 'https://qraftly.pages.dev', 'QR code maker'),
   ('PehchanPhoto', 'https://pehchanphoto.pages.dev', 'ID photo maker')]),
 ('Fun & Entertainment',
  [('Playpocket', 'https://playpocket.pages.dev', '200 free browser games'),
   ('Dreamland', 'https://dreamlandhd.pages.dev', 'Free legal movies & anime'),
   ('Dreamland Audio', 'https://dreamland-audio.pages.dev', 'Free audiobooks read aloud'),
   ('AniMint', 'https://animint.pages.dev', 'Anime charts, seasons & manga'),
   ('Anime Watch-Order Wire',
    'https://anime-watch-order-wire.pages.dev',
    'Anime watch orders & filler skips'),
   ('Whirlpop', 'https://whirlpop.pages.dev', 'Spin wheel & name picker'),
   ('PartyMint', 'https://partymint.pages.dev', 'Multiplayer party games on phones')]),
 ('Hub', [('WebMint', 'https://webmintpk.pages.dev', 'All our sites in one hub')])]


def directory():
    def esc(s):
        return s.replace("&", "&amp;")
    groups = ""
    for gname, entries in DIRECTORY:
        links = "".join(
            f'<li><a href="{u}"><strong>{esc(n)}</strong> — {esc(l)}</a></li>'
            for n, u, l in entries)
        groups += f'<div class="fleet-group"><h3>{esc(gname)}</h3><ul>{links}</ul></div>'
    return ('<section class="fleet-dir" id="all-our-websites">\n'
            '  <p class="eyebrow">The WebMint fleet</p>\n'
            '  <h2>All our websites</h2>\n'
            '  <p class="small">Every free tool and guide in the WebMint fleet — one family, no sign-ups.</p>\n'
            f'  <div class="fleet-grid">{groups}</div>\n'
            '</section>\n')
def foot():
    return f"""<div class="ad-slot" data-slot="page-bottom"></div>
</main>
{sisters()}
<footer class="site-foot">
  <p><strong>CanIPackIt</strong> — pack with your eyes open. Rules checked {CHECKED}.</p>
  <p class="small">{DISCLAIMER}</p>
  <p class="small"><a href="/about/">About</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a> · <a href="https://araplhn.org/4/0110bf495a2c189b9300d76be3d8816a" target="_blank" rel="sponsored noopener">Sponsored</a></p>
</footer>
<script src="/assets/js/ads.js" defer></script>
</body>
</html>
"""



def breadcrumb_ld(title, path):
    label = title.split(" \u2014 ")[0].split(" | ")[0]
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "CanIPackIt", "item": BASE + "/"},
                {"@type": "ListItem", "position": 2, "name": label, "item": BASE + path}]}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>'

def page(title, desc, path, body, ld_extra=""):
    if path != "/":
        ld_extra = ld_extra + breadcrumb_ld(title, path)
        # Kit §7: compact tinted band header with the shared eyebrow component.
        body = body.replace('<section class="hero"><h1>',
                            '<section class="hero"><p class="eyebrow">CanIPackIt guide</p><h1>', 1)
    return head(title, desc, path, ld_extra) + body + (directory() if path == "/" else "") + foot()


TOOL_LD = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebApplication",'
           '"name":"CanIPackIt food checker","applicationCategory":"TravelApplication","operatingSystem":"Any",'
           '"offers":{"@type":"Offer","price":"0"},"url":"' + BASE + '/"}</script>')

CHECKER_HTML = """<section class="tool" id="checker">
  <p class="eyebrow">01 · Check it</p>
  <h2>The checker</h2>
  <p>Pick the food and the destination. Three answers are possible: pack it, declare it, or do not bring it.</p>
  <div class="cp-search-row">
    <label for="cp-search">Search a food (try “achar”, “barfi” or “honey”)
      <input type="search" id="cp-search" placeholder="Type a food name…" autocomplete="off">
    </label>
    <div id="cp-suggest" class="quick-row" aria-live="polite"></div>
    <div class="quick-row"><span class="small">Popular checks:</span><span id="cp-chips" class="quick-row"></span></div>
  </div>
  <div class="tool-grid">
    <label>Food or item
      <select id="cp-item"></select>
    </label>
    <label>Flying to
      <select id="cp-dest"></select>
    </label>
  </div>
  <div id="cp-result" aria-live="polite"></div>
  <p><button type="button" class="btn" id="cp-add">＋ Add this item to my packing list</button></p>
  <p class="small"><strong>Two different gates, two different rules.</strong> This checker answers the <em>customs / biosecurity</em> question at arrival. The <em>airport security</em> question on the way out is separate: liquid and gel foods — honey, jam, yoghurt, sauces, pickle in oil — over 100 ml are restricted in cabin bags on most routes whatever the destination's customs verdict, so wet foods belong in checked baggage. A duty-free shop purchase changes neither answer: Japan's quarantine service states plainly that meat bought at an airport shop is still prohibited without an inspection certificate.</p>
</section>
<script src="/assets/js/tool.js"></script>"""

PACKLIST_HTML = """<section class="tool" id="packing-list">
  <p class="eyebrow">02 · Build your list</p>
  <h2>My packing list<span id="pack-count"></span></h2>
  <p>Building a suitcase? Add each food you check and this list keeps the checker's real verdict attached to it — grouped so the prohibited items cannot be missed. Print it and pack against it.</p>
  <div id="pack-list" aria-live="polite"></div>
  <p>
    <button type="button" class="btn" id="pack-print">Print my list</button>
    <button type="button" class="btn btn-ghost" id="pack-clear">Clear list</button>
  </p>
  <p class="small"><strong>Saved on this device only.</strong> Your list is stored in this browser on this device — it is never uploaded, there is no account, and it disappears if you clear your browser data. Verdicts are guidance from official biosecurity sources (checked 5 December 2026): always confirm with the official customs source named on each verdict — linked where the authority publishes a traveller page — before you travel, because the officer at the border makes the final decision.</p>
</section>
<script src="/assets/js/packlist.js"></script>"""

PAGES = {}

FAQ_LD = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":['
          '{"@type":"Question","name":"Can I bring honey into the EU?","acceptedAnswer":{"@type":"Answer","text":"Yes, up to 2 kg per person. The European Commission lists honey among the other animal products travellers may bring in up to 2 kg under Regulation 2019/2122. Meat and dairy from outside the EU remain banned. New Zealand, by contrast, refuses traveller-carried honey outright."}},'
          '{"@type":"Question","name":"Can I bring meat into Japan?","acceptedAnswer":{"@type":"Answer","text":"No, not without an export inspection certificate issued for Japan. Japan MAFF prohibits meat products — including jerky, ham and sausages — and most fresh fruit and vegetables in passenger baggage. Illegal import can bring up to 3 years imprisonment or a fine of up to 3 million yen."}},'
          '{"@type":"Question","name":"How much meat can I bring into Singapore?","acceptedAnswer":{"@type":"Answer","text":"Up to 5 kg per person, and only from a country the Singapore Food Agency approves for that type of meat. Fish and seafood are allowed up to 5 kg, and shell eggs up to 30 from approved sources only."}},'
          '{"@type":"Question","name":"Is declaring food ever fined?","acceptedAnswer":{"@type":"Answer","text":"No. In Australia, New Zealand, the United States and Canada, declaring an item costs an inspection and at worst the item itself. The fines — A$728 to A$7,280 in Australia, NZ$400 in New Zealand, up to US$1,000 in the US and up to CAD 1,300 in Canada — are for not declaring."}},'
          '{"@type":"Question","name":"Can I bring pet food in my luggage?","acceptedAnswer":{"@type":"Answer","text":"It depends on the destination. Pet food is an animal product in biosecurity law: Great Britain and the EU allow pet food from outside their area only where a pet needs it for medical reasons, up to 2 kg in branded unopened packaging. Australia, New Zealand, the US and Canada require it to be declared."}},'
          '{"@type":"Question","name":"How much food can I bring into Canada for personal use?","acceptedAnswer":{"@type":"Answer","text":"You must declare all food. CFIA personal-use limits are commonly 20 kg per food category per person, with exceptions such as 5 dozen eggs. Undeclared food can bring a monetary penalty of up to CAD 1,300."}}'
          ']}</script>')

FAQ_HTML = """
<section class="sec band-tint bleed"><div class="band-in">
  <p class="eyebrow">Common questions</p>
  <h2>Questions travellers ask most</h2>
  <h3>Can I bring honey into the EU?</h3>
  <p>Yes — up to <strong>2 kg per person</strong>. The European Commission lists honey among the “other animal products” allowed up to 2 kg under Regulation 2019/2122; meat and dairy from outside the EU stay banned. New Zealand is the opposite case: it refuses traveller-carried honey outright.</p>
  <h3>Can I bring meat into Japan?</h3>
  <p>No — not without an export inspection certificate issued for Japan. MAFF prohibits meat products (jerky, ham and sausages included) and most fresh fruit and vegetables in passenger baggage, and duty-free purchases are not an exception. Illegal import can bring up to 3 years’ imprisonment or a fine of up to 3 million yen. <a href="/japan-food-rules/">Japan rules →</a></p>
  <h3>How much meat can I bring into Singapore?</h3>
  <p>Up to <strong>5 kg per person</strong>, and only from a country the Singapore Food Agency approves for that type of meat — the approved list differs for beef, pork and poultry, and Pakistan and India are not on the main meat lists. Fish and seafood: up to 5 kg. Shell eggs: up to 30, approved sources only. <a href="/singapore-food-rules/">Singapore rules →</a></p>
  <h3>Is declaring food ever fined?</h3>
  <p>No. Declaring costs an inspection and, at worst, the item. The fines in this guide — Australia A$728–A$7,280, New Zealand NZ$400, US up to $1,000, Canada up to CAD 1,300 — are for <em>not</em> declaring. <a href="/declare-it/">The fine table →</a></p>
  <h3>Can I bring pet food in my luggage?</h3>
  <p>Pet food is an animal product in biosecurity law, not a souvenir. Great Britain and the EU allow it from outside their area only where a pet needs it for medical reasons — up to 2 kg, branded and unopened. Australia, New Zealand, the US and Canada require it declared; Japan, China and South Korea treat meat-based pet food under their meat bans. It is in the checker above — try it.</p>
  <h3>How much food can I bring into Canada?</h3>
  <p>Declare all of it. CFIA personal-use limits are commonly <strong>20 kg per food category</strong> per person, with exceptions such as 5 dozen eggs — go over the limit and the excess is treated as a commercial import, not a traveller's snack.</p>
</div></section>"""

PAGES["index.html"] = page(
    "CanIPackIt — Can I Pack This Food? Checker for 16 Destinations",
    "Free checker: can you pack honey, dates, spices, pickle, meat or cheese? 34 foods × 16 destinations = 544 verdicts from official biosecurity sources.",
    "/", f"""
<section class="hero-home bleed on-deep">
  <div class="band-in">
  <p class="eyebrow">Free food &amp; biosecurity checker</p>
  <h1>Know before you pack: <span>will the border take your food?</span></h1>
  <p class="lede">34 foods × 16 destinations = <strong>544 combinations</strong>, three plain answers — pack it, declare it, or do not bring it. Every verdict comes from the destination's official biosecurity or customs rules, linked. <strong>Free, no sign-up.</strong></p>
  {CHECKER_HTML}
  <div class="panel-pack">
    <div class="panel-pack-head"><strong>A real packing list</strong><span class="panel-dest">Flying to: United Kingdom</span></div>
    <ul>
      <li><span class="panel-item">Cheese</span><span class="pack-chip chip-banned">Do not bring it</span></li>
      <li><span class="panel-item">Honey</span><span class="pack-chip chip-declare">Declare it</span></li>
      <li><span class="panel-item">Fresh fruit</span><span class="pack-chip chip-banned">Do not bring it</span></li>
      <li><span class="panel-item">Dates</span><span class="pack-chip chip-allowed">Allowed</span></li>
      <li><span class="panel-item">Whole spices (with seeds)</span><span class="pack-chip chip-allowed">Allowed</span></li>
    </ul>
    <p class="panel-note">These are the checker's real verdicts for the United Kingdom, banned first — exactly how <a href="#packing-list">your own packing list</a> will be grouped. Always confirm with the official customs source before you travel: the officer at the border decides.</p>
  </div>
  </div>
</section>
<section class="proof">
  <div class="stats">
    <div class="stat"><b>34</b><span>foods in the checker</span></div>
    <div class="stat"><b>16</b><span>destinations covered</span></div>
    <div class="stat"><b>544</b><span>food × destination verdicts</span></div>
    <div class="stat"><b>3</b><span>plain answers: pack, declare, or don't bring</span></div>
  </div>
  <p class="proof-src">Every verdict is summarised from the destination's official biosecurity or customs authority — Australia's DAFF, New Zealand's MPI, US CBP/APHIS, GOV.UK, the European Commission, Japan's MAFF, Singapore's SFA, Canada's CFIA — named on every result, and linked where the authority publishes a traveller page. Verdicts checked against official sources, December 2026.</p>
</section>
{PACKLIST_HTML}
<section class="sec">
  <p class="eyebrow">The full board</p>
  <h2>Browse it all instead</h2>
  <p>Prefer to scan the whole board at once? The <a href="/matrix/">full matrix</a> shows every food against every destination in one filterable grid — filter by food, by destination or by verdict, then tap any combination to open it pre-filled in the checker above.</p>
</section>
<div class="ad-slot" data-slot="in-content"></div>
{FAQ_HTML}
<section class="sec">
  <p class="eyebrow">The golden rule</p>
  <h2>The one rule that never changes</h2>
  <p><strong>Declaring is never the offence. Hiding is.</strong> In Australia, New Zealand, the United States and Canada, ticking “yes” on the arrival form costs you an inspection and, at worst, the item. Ticking “no” and being caught is what brings the fine — A$728 to A$7,280 in Australia, NZ$400 on the spot in New Zealand, up to CAD 1,300 in Canada. When you are unsure, declare. <a href="/declare-it/">The fines, country by country →</a></p>
  <p class="eyebrow">Destination guides</p>
  <h2>The strictest borders</h2>
  <div class="cards">
    <div class="card"><h3>Australia</h3><p>Every food item must be declared; fresh produce, most meat and homemade food are refused. <a href="/australia-food-rules/">Australia rules →</a></p></div>
    <div class="card"><h3>New Zealand</h3><p>Declare everything edible — and leave the honey at home: NZ refuses it outright. <a href="/new-zealand-mpi-rules/">NZ rules →</a></p></div>
    <div class="card"><h3>United Kingdom</h3><p>No meat or dairy from the EU or most of the world since April 2025 — cheese included. <a href="/uk-meat-dairy-ban/">The UK ban →</a></p></div>
    <div class="card"><h3>European Union</h3><p>Meat and dairy from outside the EU are banned in personal luggage, however packaged. <a href="/eu-personal-imports/">EU rules →</a></p></div>
    <div class="card"><h3>United States</h3><p>Declare all food on the customs form; fresh meat is refused from disease-listed countries. <a href="/us-food-declaration/">US rules →</a></p></div>
    <div class="card"><h3>Baby food</h3><p>The one category every border treats gently — formula and baby food rules. <a href="/baby-food-and-formula/">Baby food →</a></p></div>
    <div class="card"><h3>Japan</h3><p>No meat without a Japan-issued inspection certificate — and no most fresh fruit or vegetables either. <a href="/japan-food-rules/">Japan rules →</a></p></div>
    <div class="card"><h3>Singapore</h3><p>A limits system, not a ban: meat up to 5 kg, but only from SFA-approved countries. <a href="/singapore-food-rules/">Singapore rules →</a></p></div>
    <div class="card"><h3>Canada</h3><p>Declare all food by law — up to CAD 1,300 if you do not. 20 kg per category personal-use limits. <a href="/canada-food-rules/">Canada rules →</a></p></div>
    <div class="card"><h3>China</h3><p>Meat in any form and fresh fruit are prohibited in passenger baggage and confiscated. <a href="/china-food-rules/">China rules →</a></p></div>
    <div class="card"><h3>UAE</h3><p>Most personal foods accepted — but homemade cooked food is on Dubai Customs' banned list. <a href="/uae-food-rules/">UAE rules →</a></p></div>
    <div class="card"><h3>India</h3><p>The arrival declaration asks about meat, dairy and seeds/plants by name — declare them. <a href="/india-food-rules/">India rules →</a></p></div>
  </div>
  <p class="eyebrow">From home</p>
  <h2>Packed by South Asian travellers most</h2>
  <p>Dates, desi ghee, whole spices, homemade achar, mithai, dried fish — each has a different answer in each country, and mithai follows the dairy rule, not the snack rule. <a href="/spices-pickles-homemade/">The South Asian packing list →</a> · <a href="/seeds-plants-honey/">Seeds, plants and honey →</a></p>
</section>
<section class="closing-band bleed sec on-deep">
  <div class="band-in">
  <p class="eyebrow">Before you fly</p>
  <h2>Know before you pack — will the border take your food?</h2>
  <p>Check the food, check the destination, and pack with the answer in hand: pack it, declare it, or do not bring it.</p>
  <p><a class="btn btn-white" href="#checker">Check a food now</a></p>
  <p class="closing-fine">CanIPackIt gives general guidance from official biosecurity sources. It is not legal advice, and the officer at the border makes the final decision on every item.</p>
  </div>
</section>""", TOOL_LD + FAQ_LD)

PAGES["australia-food-rules/index.html"] = page(
    "Australia Food Rules — What You Must Declare (and What Is Refused)",
    "Australia's incoming passenger card makes you declare every food item. What is refused outright, what passes inspection, and the A$728–A$7,280 fine scale.",
    "/australia-food-rules/", """
<section class="hero"><h1>Australia: <span>declare every bite</span></h1>
<p class="lede">Australia’s incoming passenger card asks about food — all food. There is no “too small to matter”: an undeclared apple and an undeclared suitcase of meat start at the same question.</p></section>
<section>
<h2>Refused outright</h2>
<ul>
<li><strong>Fresh fruit and vegetables</strong> — prohibited; fruit-fly risk.</li>
<li><strong>Fresh, cooked, dried and cured meat</strong> — prohibited in personal baggage; the exception is retort-sealed canned meat, which you declare.</li>
<li><strong>Eggs</strong> in shell.</li>
<li><strong>Seeds for planting</strong> — unprocessed seeds are refused unless the species is permitted and inspected.</li>
<li><strong>Homemade cooked food</strong> — unverifiable, and refused.</li>
<li><strong>Raw (uncooked) rice</strong> — not permitted into Australia; it will be destroyed. (Cooked/processed rice products are a different case — declare them.)</li>
</ul>
<h2>Declare and usually keep</h2>
<p>Dates and dried fruit, cheese (commercially packaged), honey (declare — some origins restricted, and Western Australia has extra rules), spices, lentils and dried beans (declare and inspect), nuts, chocolate and packaged snacks, baby formula, ghee in sealed commercial packaging, dried fish. All of it goes on the card; an officer or a detector dog takes a look; most of it walks through with you. Raw rice is the exception in the grains family: do not pack it — DAFF does not permit uncooked rice into Australia, and declared or not, it will be destroyed.</p>
<h2>The fine scale</h2>
<p>Australia prices undeclared biosecurity goods in penalty units — one unit is A$364 since 1 July 2026. Typical on-the-spot infringements: <strong>2 units (A$728)</strong> for ordinary undeclared goods, <strong>6 units (A$2,184)</strong> for fresh fruit and vegetables, <strong>12 units (A$4,368)</strong> for meat and seeds, <strong>20 units (A$7,280)</strong> for concealed goods. Visitors can also have their <strong>visa cancelled</strong> for serious undeclared items. Declaring the same items costs nothing — worst case, they are destroyed.</p>
<p><a href="/">Check your item in the checker →</a></p>
</section>""")

PAGES["uk-meat-dairy-ban/index.html"] = page(
    "UK Meat & Dairy Ban — What Changed on 12 April 2025",
    "Can you bring cheese or meat into the UK? Since 12 April 2025 meat and dairy are banned from the EU too. What is caught — ghee and mithai included — and exempt.",
    "/uk-meat-dairy-ban/", """
<section class="hero"><h1>The UK ban: <span>no meat, no dairy, no exceptions for cheese</span></h1>
<p class="lede">On 12 April 2025, Great Britain extended its personal-import ban to the EU: because of foot-and-mouth disease in Europe, meat and dairy can no longer travel in your luggage from the EU either. From most non-EU countries, the ban was already there.</p></section>
<section>
<h2>What is banned (into Great Britain)</h2>
<ul>
<li>Meat and meat products — fresh, cooked, cured, dried, canned.</li>
<li>Milk and dairy — cheese, butter, ghee, yoghurt, cream.</li>
<li>Milk-based sweets — mithai and barfi are dairy in law.</li>
<li>Eggs and egg products from restricted origins.</li>
</ul>
<h2>What is exempt</h2>
<ul>
<li><strong>Infant milk and baby food</strong>, and foods for medical reasons — within small personal limits (2 kg under the EU-style exemption rules GB applies).</li>
<li>Products with only trace dairy baked in — chocolate and biscuits are fine; they are not “dairy products” for this ban.</li>
<li>Fish — up to 20 kg of fishery products is allowed from most origins.</li>
<li>Nuts, spices, dried fruit and rice — fine, some plant items need declaring.</li>
<li><strong>Fresh fruit and vegetables from outside the EU</strong> — most need a phytosanitary (plant health) certificate, without which they are not allowed in. GOV.UK exempts only a short list from that certificate requirement: pineapple, kiwi, coconut, citrus fruit (such as oranges, lemons, limes and grapefruit), kumquat, persimmon, durian, curry leaves, bananas and plantain, mangoes, dates, passion fruit and guava — plus processed and packaged plant products, peeled and processed nuts or nut butters, and certain grains such as rice. Anything else fresh — apples, peppers, leafy vegetables and the rest — needs the certificate, so for a traveller the practical answer is do not bring it.</li>
</ul>
<h2>Enforcement</h2>
<p>Banned items are seized and destroyed. In serious cases in England, fines reach <strong>£5,000</strong>. Northern Ireland follows EU rules rather than GB rules — the same ban reaches the same result by a different road there.</p>
<p><a href="/">Check your item in the checker →</a></p>
</section>""")

PAGES["us-food-declaration/index.html"] = page(
    "US Food Declaration — What to Declare to CBP (and What Gets Refused)",
    "The US customs form asks about food, fruit, meats and seeds. What CBP and APHIS allow, what is refused by origin country, and the penalty for not declaring.",
    "/us-food-declaration/", """
<section class="hero"><h1>The United States: <span>the form asks — answer yes</span></h1>
<p class="lede">The US customs declaration names food directly: fruits, vegetables, plants, seeds, food, insects, meats, animals. If you are carrying any of them, the honest box to tick is “yes” — it routes you to an agriculture inspection, not to trouble.</p></section>
<section>
<h2>Generally allowed (declare them)</h2>
<p>Cheese, baked goods, chocolate and packaged snacks, coffee and tea, dried fruit, spices (except some seed spices from restricted origins), honey for personal use, canned goods, shelf-stable cooked meat products. Officers check for pests and origin, then release.</p>
<h2>Refused or origin-dependent</h2>
<ul>
<li><strong>Fresh meat</strong> — refused from countries with foot-and-mouth disease or BSE concerns, which covers much of the world including South Asia.</li>
<li><strong>Fresh fruit and vegetables</strong> — allowed or refused item-by-item and origin-by-origin (mangoes from some origins are the famous case).</li>
<li><strong>Eggs</strong> — restricted when avian influenza is active in the origin region.</li>
<li><strong>Seeds for planting</strong> — must be declared; some species prohibited.</li>
</ul>
<h2>The penalty</h2>
<p>Failing to declare agricultural items can bring civil penalties — CBP publishes <strong>up to US$1,000 for a first offence</strong> — and the items are seized either way. Declaring costs an inspection. <a href="/declare-it/">How the fines compare →</a></p>
<p><a href="/">Check your item in the checker →</a></p>
</section>""")

PAGES["new-zealand-mpi-rules/index.html"] = page(
    "New Zealand Food Rules — Declare Everything, Leave the Honey",
    "New Zealand's NZ$400 instant fine for undeclared risk goods, the honey ban, and what MPI lets through after inspection.",
    "/new-zealand-mpi-rules/", """
<section class="hero"><h1>New Zealand: <span>the NZ$400 lesson</span></h1>
<p class="lede">New Zealand fines you NZ$400 on the spot for an undeclared risk item — a forgotten orange in a side pocket is the classic case. The declaration card and the NZ Traveller Declaration ask about all food. Tick yes.</p></section>
<section>
<h2>Refused outright</h2>
<ul>
<li><strong>Honey</strong> — New Zealand refuses traveller-carried honey; it can carry bee diseases NZ does not have.</li>
<li>Fresh fruit and vegetables.</li>
<li>Meat — fresh, cooked, dried or cured; retort-canned meat is the narrow exception, declared.</li>
<li>Eggs in shell.</li>
<li>Homemade cooked food.</li>
</ul>
<h2>Declare and usually keep</h2>
<p>Cheese and dairy (commercially packaged), dried fruit and dates, spices, rice and lentils, nuts, packaged snacks and chocolate, baby formula, dried fish. MPI inspects, sometimes X-rays, and releases most declared items.</p>
<h2>The stakes</h2>
<p><strong>NZ$400</strong> instant fine for undeclared risk goods; deliberate smuggling can reach <strong>NZ$100,000</strong> and deportation for visitors. Declaring is never fined.</p>
<p><a href="/">Check your item in the checker →</a></p>
</section>""")

PAGES["eu-personal-imports/index.html"] = page(
    "EU Personal Food Imports — The Meat & Dairy Ban Explained",
    "EU Regulation 2019/2122 bans meat and dairy in personal luggage from outside the EU. What counts, the small exemptions, and what you can bring instead.",
    "/eu-personal-imports/", """
<section class="hero"><h1>The EU: <span>meat and dairy stop at the border</span></h1>
<p class="lede">Under EU Regulation 2019/2122, travellers entering the EU from a third country may not bring meat, meat products, milk or dairy in their luggage — commercially packaged or not. It is one of the oldest and most absolute rules in this guide.</p></section>
<section>
<h2>Banned from third countries</h2>
<ul>
<li>All meat — fresh, cooked, cured, dried, canned.</li>
<li>All dairy — cheese, butter, ghee, yoghurt.</li>
<li>Milk-based sweets, and homemade food containing any of the above.</li>
</ul>
<h2>Allowed</h2>
<ul>
<li><strong>Other animal products — honey, eggs and similar</strong> — up to 2 kg per person under Regulation 2019/2122 (the European Commission's personal-imports page lists honey expressly). Corrected 5 December 2026: an earlier version of this page grouped honey and eggs with the ban; the Commission's rule is a 2 kg allowance, not a ban.</li>
<li><strong>Fish and fishery products</strong> — up to 20 kg per person.</li>
<li><strong>Infant milk and medical foods</strong> — within a 2 kg personal exemption.</li>
<li>Fruit and vegetables for personal consumption (some items and origins need plant-health certificates — declare if asked), dried fruit, nuts, spices, grains, chocolate, biscuits, tea and coffee.</li>
</ul>
<h2>Why</h2>
<p>The rule exists to keep foot-and-mouth disease and African swine fever out of EU herds; a single contaminated sausage in waste food can start an outbreak. Seized items are destroyed — there is no “pay and keep” option.</p>
<p><a href="/">Check your item in the checker →</a></p>
</section>""")

PAGES["declare-it/index.html"] = page(
    "Declare It — Border Food Fines Compared, Country by Country",
    "The fine table: Australia A$728–A$7,280, New Zealand NZ$400, Canada up to CAD 1,300, US civil penalties — and why declaring is never fined anywhere.",
    "/declare-it/", """
<section class="hero"><h1>Declare it: <span>the fine is for hiding, not for having</span></h1>
<p class="lede">Every biosecurity system in this guide runs on the same deal: declare and the worst outcome is losing the item; hide it and the fine, the record and sometimes the visa follow.</p></section>
<section>
<h2>The fines (verified from official sources, checked 5 December 2026)</h2>
<table>
<tr><th>Destination</th><th>Undeclared food — what it costs</th></tr>
<tr><td>Australia</td><td>On-the-spot fines from A$728 (2 penalty units) to A$7,280 (20 units, concealed goods); visa cancellation possible for visitors</td></tr>
<tr><td>New Zealand</td><td>NZ$400 instant fine; deliberate smuggling up to NZ$100,000</td></tr>
<tr><td>Canada</td><td>Monetary penalty up to CAD 1,300; food must be declared by law</td></tr>
<tr><td>United States</td><td>Civil penalties — CBP publishes up to US$1,000 for a first offence — plus seizure</td></tr>
<tr><td>United Kingdom</td><td>Seizure and destruction; serious cases in England fined up to £5,000</td></tr>
<tr><td>EU / China / Korea</td><td>Prohibited items confiscated and destroyed; fines under local law for deliberate smuggling</td></tr>
<tr><td>Japan</td><td>Illegal import of animal products or plants: imprisonment for up to 3 years or a fine of up to 3 million yen (up to 50 million yen for businesses) — MAFF Animal Quarantine Service / Plant Protection Station</td></tr>
<tr><td>Singapore</td><td>Food from unapproved sources or over the SFA limits (meat 5 kg, fish 5 kg, 30 shell eggs) is seized; no single traveller fine figure is published by SFA — seized / fines under local law</td></tr>
<tr><td>India</td><td>Restricted goods (plants and their produce; meat and dairy are named on the arrival declaration) can be seized and penalised under the Customs Act — no single food fine figure is published for travellers</td></tr>
</table>
<h2>How the inspection actually goes</h2>
<ol>
<li>You tick “yes” — or tell the officer. Nothing about that is an offence.</li>
<li>The item is looked at, sometimes X-rayed or sniffed by a detector dog.</li>
<li>Allowed: it goes back in your bag. Not allowed: it is destroyed, and that is the end of it.</li>
</ol>
<p>The travellers who get fined are the ones who ticked “no”. <a href="/">Run your packing list through the checker →</a></p>
</section>""")

PAGES["baby-food-and-formula/index.html"] = page(
    "Baby Food & Formula at the Border — The Category Every Country Allows",
    "Infant formula, milk powder and baby food are exempt or allowed in almost every system — including inside the UK and EU meat-and-dairy bans. The limits to know.",
    "/baby-food-and-formula/", """
<section class="hero"><h1>Baby food: <span>the exception that proves the rule</span></h1>
<p class="lede">Borders that ban a block of cheese will wave through a tin of formula. Infant feeding is the one category every system in this guide makes room for — with quantity limits worth knowing.</p></section>
<section>
<h2>Country by country</h2>
<ul>
<li><strong>United Kingdom & EU</strong> — infant milk and baby food sit inside a personal exemption (2 kg under the exemption rules) even while other dairy is banned. Travelling with a baby, reasonable journey quantities are accepted in practice; declare if asked.</li>
<li><strong>Australia & New Zealand</strong> — commercially packaged formula and baby food are allowed; declare them like all food.</li>
<li><strong>United States & Canada</strong> — allowed; declare.</li>
<li><strong>China</strong> — formula for personal use allowed within reasonable quantity limits.</li>
<li><strong>Japan, Singapore, Gulf states</strong> — allowed in personal quantities.</li>
</ul>
<h2>Packing rules that help everywhere</h2>
<ul>
<li>Keep formula <strong>sealed in its original tin</strong> — an opened, unlabelled bag of white powder earns a long conversation anywhere.</li>
<li>Carry roughly what the trip needs; a suitcase of formula looks like trade, not feeding.</li>
<li>Baby food pouches and jars: factory-sealed, declared where the form asks about food.</li>
</ul>
<p><a href="/">Check your item in the checker →</a></p>
</section>""")

PAGES["spices-pickles-homemade/index.html"] = page(
    "Spices, Pickles & Homemade Food — The South Asian Packing List, Checked",
    "Dates, desi ghee, whole spices, homemade achar, mithai and dried fish: the items South Asian travellers pack most, and their verdicts in the strict countries.",
    "/spices-pickles-homemade/", """
<section class="hero"><h1>The suitcase from home, <span>item by item</span></h1>
<p class="lede">These are the foods that fill the Lahore–London and Karachi–Toronto suitcases — and the ones officers ask about. Verdicts below are for the strict destinations; use the checker for your exact country.</p></section>
<section>
<table>
<tr><th>Item</th><th>Australia</th><th>UK / EU</th><th>USA / Canada</th></tr>
<tr><td>Dates & dried fruit</td><td>Declare — passes</td><td>Allowed</td><td>Declare — passes</td></tr>
<tr><td>Desi ghee</td><td>Declare — sealed packs pass</td><td><strong>Banned</strong> (dairy)</td><td>Declare — passes</td></tr>
<tr><td>Whole spices</td><td>Declare — inspected for seeds/insects</td><td>Allowed</td><td>Declare — passes</td></tr>
<tr><td>Masala powders</td><td>Declare — passes</td><td>Allowed</td><td>Declare — passes</td></tr>
<tr><td>Homemade achar</td><td>Declare — may be refused (unverifiable)</td><td>Vegetable pickle allowed; meat pickle banned</td><td>Declare — usually passes</td></tr>
<tr><td>Mithai / barfi</td><td>Declare — dairy, inspected</td><td><strong>Banned</strong> (dairy)</td><td>Declare — passes</td></tr>
<tr><td>Dried fish</td><td>Declare — passes</td><td>Declare — within fish limits</td><td>Declare — passes</td></tr>
<tr><td>Homemade biryani / cooked dishes</td><td><strong>Refused</strong></td><td><strong>Banned</strong> (meat/dairy)</td><td>Declare — meat content decides</td></tr>
</table>
<h2>The three lessons</h2>
<ol>
<li><strong>Mithai is dairy.</strong> The sweet box follows the cheese rule, not the chocolate rule.</li>
<li><strong>Homemade is the problem, not the recipe.</strong> The same pickle, factory-sealed with a label, passes borders the homemade jar cannot.</li>
<li><strong>Seeds inside spices count.</strong> Whole spice mixes with viable seeds get the hardest inspection — ground masala travels easier.</li>
</ol>
<p><a href="/">Check your exact item and destination →</a></p>
</section>""")

PAGES["seeds-plants-honey/index.html"] = page(
    "Seeds, Plants & Honey at the Border — The Quiet Confiscations",
    "Seeds for planting, dried herbs and honey cause more surprise confiscations than meat. NZ bans traveller honey outright; seeds get the hardest look anywhere.",
    "/seeds-plants-honey/", """
<section class="hero"><h1>Seeds, herbs and honey: <span>small items, hard rules</span></h1>
<p class="lede">Nobody expects the honey jar to be the problem. It is — in New Zealand it is refused outright, in the EU it falls under the animal-products ban, and everywhere it is declarable.</p></section>
<section>
<h2>Honey</h2>
<ul>
<li><strong>New Zealand: banned</strong> for travellers — bee-disease risk.</li>
<li><strong>EU: allowed up to 2 kg</strong> per person from third countries under Regulation 2019/2122 — the European Commission lists honey among the “other animal products” with a 2 kg allowance (nearby-territory travellers get more).</li>
<li><strong>Australia: declare</strong> — accepted from many origins, restricted from some; Western Australia adds its own rules.</li>
<li><strong>USA: allowed</strong> for personal use. <strong>Japan: declare</strong> for animal-quarantine inspection.</li>
</ul>
<h2>Seeds for planting</h2>
<p>The hardest-looked-at plant item everywhere: Australia refuses unprocessed seeds unless the species is on its permitted list; China and the US require declaration and refuse prohibited species; the EU asks for plant-health certification for many seeds. A packet of vegetable seeds for the garden is a biosecurity pathway, not a souvenir — check the checker before it goes in the bag.</p>
<h2>Dried herbs and herbal teas</h2>
<p>Declare them where declaration exists: officers look for viable seeds, insects and soil. Loose mixtures with seeds or roots get held longest; factory-sealed herbal tea travels easiest.</p>
<p><a href="/">Check your item in the checker →</a></p>
</section>""")

PAGES["japan-food-rules/index.html"] = page(
    "Japan Food Rules — No Meat, No Most Fresh Fruit (MAFF Quarantine)",
    "Can you bring meat or fruit into Japan? MAFF bans meat without a Japan inspection certificate and most fresh produce. Penalty: up to 3 years or ¥3 million.",
    "/japan-food-rules/", """
<section class="hero"><h1>Japan: <span>meat and fresh produce stop at quarantine</span></h1>
<p class="lede">Japan runs two quarantine gates — animal and plant — and both are strict. The rule travellers miss: a small amount, vacuum packing and a duty-free receipt change nothing.</p></section>
<section>
<h2>Prohibited in passenger baggage (MAFF)</h2>
<ul>
<li><strong>Meat and meat products</strong> — raw, cooked, cured, dried or frozen: jerky, ham, sausages, bacon, meat buns and dumplings with meat. The only legal route is an export inspection certificate issued for Japan by the exporting country's government, presented at the Animal Quarantine Counter.</li>
<li><strong>Most fresh fruit and vegetables</strong> — plant-quarantine prohibited or certificate-only; MAFF's traveller notice says plainly: do not bring meat products, vegetables or fruits into Japan.</li>
<li><strong>Eggs from cloven-hoofed / poultry sources</strong> under animal quarantine, and homemade food containing any of the above.</li>
<li>In-flight meal leftovers — MAFF asks travellers not to carry them off the aircraft.</li>
</ul>
<h2>Generally not a quarantine problem</h2>
<p>Factory-made processed foods with no meat and no fresh produce — biscuits, chocolate, packaged snacks, tea and coffee — are the low-risk pile. If you are carrying anything animal or plant, MAFF's instruction is to go to the Animal Quarantine Counter or Plant Protection Counter in the baggage area <em>before</em> customs.</p>
<h2>The penalty</h2>
<p>Illegally importing animal products or plants can bring <strong>imprisonment for up to 3 years or a fine of up to 3 million yen</strong> (up to 50 million yen for businesses), and travellers have been denied entry over illegal animal products. Official source: Japan MAFF Animal Quarantine Service, <a href="https://www.maff.go.jp/aqs/english/product/import.html">Bringing animal products into Japan</a>. Rules checked 5 December 2026.</p>
<p><a href="/">Check your item in the checker →</a></p>
</section>""")

PAGES["singapore-food-rules/index.html"] = page(
    "Singapore Food Rules — SFA Limits: 5 kg Meat, Approved Countries Only",
    "Can you bring food into Singapore? SFA limits: meat up to 5 kg from approved countries only, fish 5 kg, 30 shell eggs. Full limit table inside.",
    "/singapore-food-rules/", """
<section class="hero"><h1>Singapore: <span>a limits system, not a ban</span></h1>
<p class="lede">Singapore is the opposite of Japan: most food can come in for your own consumption — but every category has a quantity limit, and meat has an approved-country list that decides everything.</p></section>
<section>
<h2>The SFA limits (per traveller, private consumption)</h2>
<table>
<tr><th>Category</th><th>Limit &amp; condition</th></tr>
<tr><td>Meat &amp; meat products (all forms containing meat)</td><td>Up to <strong>5 kg</strong>, only from an SFA-approved country for that meat type — the beef, pork, mutton and poultry lists differ, and most South Asian countries are not on them</td></tr>
<tr><td>Fish &amp; seafood products (incl. dried fish, canned tuna)</td><td>Up to <strong>5 kg</strong> from all countries; within that, frozen cooked crabmeat and prawn meat together max <strong>2 kg</strong>; live/frozen oysters only from approved sources</td></tr>
<tr><td>Shell eggs (chicken)</td><td>Up to <strong>30 eggs</strong>, approved sources only</td></tr>
<tr><td>Processed food (not meat, fish, eggs or fresh produce — biscuits, jam, nuts, milk products)</td><td>Allowed from all countries within SFA's processed-food rules</td></tr>
<tr><td>Cleaned dried bird's nest</td><td>Up to <strong>1 kg</strong>, all countries</td></tr>
</table>
<h2>What this means in practice</h2>
<ul>
<li>A cooked meat dish from a non-approved country fails the meat rule however it is packaged — that is why the checker answers “do not bring it” for meat into Singapore: the general traveller case is an unapproved origin.</li>
<li>Dried fish, spices, dates, chocolate and packaged snacks are the easy pile — inside the fish and processed-food limits above.</li>
<li>Over the limit is not a bigger allowance — it is a commercial import, and needs the import route, not a suitcase.</li>
</ul>
<p>Official source: Singapore Food Agency, <a href="https://www.sfa.gov.sg/bringing-food-for-private-consumption-from-overseas/list-of-food---food-products-allowed">List of food &amp; food products allowed</a>. SFA notes the Food Safety and Security Act will phase in more flexibility; the limits above are the ones in force. Rules checked 5 December 2026.</p>
<p><a href="/">Check your item in the checker →</a></p>
</section>""")

PAGES["india-food-rules/index.html"] = page(
    "India Food Rules — What the Customs Declaration Actually Asks",
    "India's customs form asks about meat, dairy, seeds, plants and fruit by name. What to declare, what CBIC restricts, and what packaged food passes.",
    "/india-food-rules/", """
<section class="hero"><h1>India: <span>the form names food twice</span></h1>
<p class="lede">India is not a declare-everything biosecurity state like Australia — but its customs declaration asks two food questions by name, and plant material sits on the restricted-goods list. Answer both honestly.</p></section>
<section>
<h2>What the declaration asks</h2>
<p>India's Customs Baggage Declaration asks arriving passengers directly whether they are bringing <strong>meat and meat products / dairy products / fish / poultry products</strong>, and separately <strong>seeds / plants / fruits / flowers / other planting material</strong>. Carrying either group means a “yes” and a conversation at the red channel — not an automatic seizure.</p>
<h2>Restricted</h2>
<ul>
<li><strong>Plants and their produce — fruits and seeds included</strong> — are listed as restricted goods in CBIC's Guide for Travellers: they can require phytosanitary certification and permits a personal traveller normally does not hold, so fresh produce and planting seeds are the items most likely to be held.</li>
<li>Live birds and animals (including pets) are restricted and follow the separate pet route.</li>
<li>Commercial quantities of anything stop being baggage and become a cargo import.</li>
</ul>
<h2>Generally accepted</h2>
<p>Commercially packaged, factory-sealed processed food in personal quantities — chocolate, biscuits and packaged snacks, tea and coffee — is treated as ordinary baggage. Keep the packaging; an unlabelled homemade item is the one an officer cannot verify.</p>
<h2>The honest limit of this page</h2>
<p>CBIC publishes no single traveller fine figure for food, so this site prints none: restricted or undeclared goods can be seized and penalised under the Customs Act — seized / fines under local law. Rules checked 5 December 2026 from CBIC's Guide for Travellers and the baggage declaration.</p>
<p><a href="/">Check your item in the checker →</a></p>
</section>""")


def faq_ld(pairs):
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}
    return '<script type="application/ld+json">' + json.dumps(data) + '</script>'

PAGES["canada-food-rules/index.html"] = page(
    "Can I Bring Food Into Canada? Declare All Food — Limits & Fines",
    "Canada requires you to declare all food. CFIA personal-use limits are commonly 20 kg per category; undeclared food can cost up to CAD 1,300. What passes.",
    "/canada-food-rules/", """
<section class="hero"><h1>Canada: <span>declare all food, by law</span></h1>
<p class="lede">Canada does not ban most traveller food outright — it makes you declare it. Every food item goes on the declaration, an officer decides, and the fine is for the food you did not mention.</p></section>
<section>
<h2>How much food can I bring into Canada?</h2>
<p>For personal use, CFIA limits are commonly <strong>20 kg per food category per person</strong>, with exceptions such as <strong>5 dozen eggs</strong>. Over the personal-use limit, the excess stops being luggage and is treated as a commercial import. Whatever the amount, <strong>declare it</strong>: undeclared food can bring a monetary penalty of <strong>up to CAD 1,300</strong> and seizure. Declaring is never fined.</p>
<h2>What usually happens to declared food</h2>
<ul>
<li><strong>Packaged snacks, chocolate, tea and coffee, spices, dates and dried fruit</strong> — declare; these are the low-risk pile and normally pass. <a href="/?item=dates&dest=canada#checker">Check dates → Canada</a></li>
<li><strong>Cheese, ghee, honey, mithai</strong> — declare; dairy and animal products are inspected against origin rules. <a href="/?item=honey&dest=canada#checker">Check honey → Canada</a></li>
<li><strong>Meat, homemade dishes, fresh fruit and vegetables, seeds</strong> — declare and expect the closest look; origin-country disease status can refuse them. <a href="/?item=cooked-meat&dest=canada#checker">Check a cooked meat dish → Canada</a></li>
<li><strong>Baby formula and baby food</strong> — declare; commercially packaged infant food is treated gently. <a href="/baby-food-and-formula/">Baby food rules →</a></li>
</ul>
<h2>Questions travellers ask</h2>
<h3>Do I have to declare packaged snacks in Canada?</h3>
<p>Yes. Canada requires all food to be declared, packaged or not. Declaring costs an inspection; not declaring is what can cost up to CAD 1,300.</p>
<h3>Can I bring homemade food into Canada?</h3>
<p>Declare it and expect inspection — homemade food has no label or ingredient list an officer can verify, and meat or dairy content can be refused depending on origin. When in doubt, leave it out or declare it; never hide it.</p>
<p>Official source: <a href="https://www.cbsa-asfc.gc.ca/services/fpa-apa/regs-eng.html">CBSA — Be aware and declare (food, plants and animals)</a>. Rules checked 5 December 2026. The officer at the border decides.</p>
<p><a href="/">Check your item in the checker →</a> · <a href="/declare-it/">Fines compared →</a></p>
</section>""", faq_ld([
    ("Do I have to declare packaged snacks in Canada?", "Yes. Canada requires all food to be declared, packaged or not. Declaring costs an inspection; not declaring can cost a monetary penalty of up to CAD 1,300 and seizure."),
    ("How much food can I bring into Canada for personal use?", "CFIA personal-use limits are commonly 20 kg per food category per person, with exceptions such as 5 dozen eggs. All food must be declared."),
    ("Can I bring homemade food into Canada?", "Declare it and expect inspection. Homemade food cannot be verified by label, and meat or dairy content can be refused depending on origin. Declaring is never fined."),
]))

PAGES["china-food-rules/index.html"] = page(
    "Can I Bring Food Into China? Meat & Fresh Fruit Are Prohibited",
    "China prohibits meat in any form and fresh fruit in passenger baggage — they are confiscated. What to declare instead, and what packaged food passes.",
    "/china-food-rules/", """
<section class="hero"><h1>China: <span>meat and fresh fruit stop at customs</span></h1>
<p class="lede">China's prohibited list for passenger baggage is blunt: meat in any form and fresh fruit do not come in with travellers. Vacuum packing, cooking or a duty-free receipt does not change the answer.</p></section>
<section>
<h2>Prohibited in passenger baggage</h2>
<ul>
<li><strong>Meat in any form</strong> — raw, cooked, dried (jerky), cured (sausages, salami) and canned meat, plus homemade dishes and frozen ready meals containing meat. <a href="/?item=jerky&dest=china#checker">Check jerky → China</a></li>
<li><strong>Fresh fruit and vegetables.</strong> <a href="/?item=fresh-fruit&dest=china#checker">Check fresh fruit → China</a></li>
<li><strong>Eggs in shell, seeds for planting, homemade cooked food, and meat-based pet food.</strong></li>
</ul>
<h2>Declare and usually keep</h2>
<p>Cheese and other dairy, honey, dates and dried fruit, spices and masala, pickle, mithai, rice and lentils, dried herbs, canned vegetables or fish, dried fish and nuts sit in the declare pile in the checker — declare them and expect inspection. <a href="/?item=dates&dest=china#checker">Check dates → China</a></p>
<h2>Generally allowed</h2>
<p>Factory-sealed processed foods — biscuits and packaged snacks, chocolate, tea and coffee — and commercially packaged baby formula and baby food are the low-risk pile. Keep original sealed packaging on everything.</p>
<h2>Questions travellers ask</h2>
<h3>Can I bring canned meat or jerky into China?</h3>
<p>No. China's prohibition covers meat in any form in passenger baggage, including canned and dried meat. It will be confiscated.</p>
<h3>Can I bring honey, dates or spices into China?</h3>
<p>Declare them. In this checker's summary of the official list they are declare-and-inspect items, not prohibited ones — the officer at the border makes the final decision.</p>
<p>Official source: China customs (GACC) prohibited-items list for passenger baggage, via <a href="https://sydney.china-consulate.gov.cn/eng/zlgdt/previous2024b_/202208/t20220825_10752452.htm">MFA consulate guidance</a>. Rules checked 5 December 2026.</p>
<p><a href="/">Check your item in the checker →</a> · <a href="/japan-food-rules/">Japan is stricter still →</a></p>
</section>""", faq_ld([
    ("Can I bring canned meat or jerky into China?", "No. China prohibits meat in any form in passenger baggage, including canned, dried, cooked and cured meat. It will be confiscated."),
    ("Can I bring honey, dates or spices into China?", "Declare them. They are declare-and-inspect items in the official-list summary, not prohibited items; the officer at the border makes the final decision."),
    ("Can I bring fresh fruit into China?", "No. Fresh fruit is on China's prohibited list for passenger baggage and is confiscated."),
]))

PAGES["uae-food-rules/index.html"] = page(
    "Can I Bring Food Into the UAE? Personal Quantities & the Homemade Ban",
    "The UAE accepts personal quantities of most foods, but homemade cooked food is on Dubai Customs' banned list. What to declare, what passes, what to leave.",
    "/uae-food-rules/", """
<section class="hero"><h1>UAE: <span>personal quantities pass — homemade does not</span></h1>
<p class="lede">The UAE is one of the more accepting borders in this checker for packaged food in personal quantities. The surprise is homemade cooked food: Dubai Customs lists cooked and home-made foods among banned items for passenger luggage.</p></section>
<section>
<h2>Do not bring</h2>
<ul>
<li><strong>Homemade cooked food</strong> — home-cooked dishes are on Dubai Customs' banned-items list for passenger luggage. <a href="/?item=homemade-food&dest=uae#checker">Check homemade food → UAE</a></li>
<li><strong>Commercial-looking quantities of anything</strong> — suitcase-scale food is treated as an import and needs permits, whatever it is.</li>
</ul>
<h2>Declare</h2>
<p>Meat in its forms (raw, cooked, dried, cured, canned), fresh fruit and vegetables, rice and lentils, seeds for planting and pet food sit in the declare pile — declare them and expect questions about quantity and packaging. <a href="/?item=rice&dest=uae#checker">Check rice → UAE</a></p>
<h2>Generally allowed in personal quantities</h2>
<p>Dates and dried fruit, cheese and ghee, honey, eggs, whole spices and masala, pickle, mithai, chocolate and packaged snacks, tea and coffee, dried herbs, canned goods, dried fish, nuts, saffron, and baby formula and baby food. Keep factory-sealed packaging where you can — it is what makes an item easy to verify. <a href="/?item=dates&dest=uae#checker">Check dates → UAE</a></p>
<h2>Questions travellers ask</h2>
<h3>Can I bring homemade food into Dubai?</h3>
<p>No — cooked and home-made foods are on Dubai Customs' banned-items list for passenger luggage. The same dish factory-sealed with a label is a different case; check it in the checker.</p>
<h3>Can I bring dates, spices or mithai into the UAE?</h3>
<p>Yes, in personal quantities. Dates, spices and milk sweets are in the allowed pile in this checker's summary of Dubai Customs traveller guidance.</p>
<p>Official source: <a href="https://www.dubaicustoms.gov.ae/en/mobile/Pages/PermittedItems.aspx">Dubai Customs — Permitted Luggage &amp; Items</a>. Rules checked 5 December 2026. Check with your airline for cabin-bag liquid limits, and remember the officer at the border decides.</p>
<p><a href="/">Check your item in the checker →</a> · <a href="/spices-pickles-homemade/">The South Asian packing list →</a></p>
</section>""", faq_ld([
    ("Can I bring homemade food into Dubai?", "No. Cooked and home-made foods are on Dubai Customs' banned-items list for passenger luggage."),
    ("Can I bring dates, spices or mithai into the UAE?", "Yes, in personal quantities. Dates, spices and milk sweets are allowed in the checker's summary of Dubai Customs traveller guidance."),
    ("How much food can I bring into the UAE?", "Personal quantities of most foods are accepted. Commercial-looking quantities are treated as imports and need permits."),
]))

PAGES["matrix/index.html"] = page(
    "Full Matrix — Every Food × Every Destination | CanIPackIt",
    "Browse every food against every destination in one filterable grid: filter by food, by destination or by verdict, and open any combination pre-filled in the checker.",
    "/matrix/", """
<section class="hero"><h1>The full matrix: <span>every food, every destination</span></h1>
<p class="lede">The whole checker on one page. Filter by food, by destination or by verdict — the counts below are worked out live from the checker's own data — then tap any combination to open it pre-filled in the checker, with its official source named — and linked where the authority publishes a traveller page.</p></section>
<section class="tool" id="matrix">
  <h2>Filter the matrix</h2>
  <div class="tool-grid">
    <label>Food or item
      <select id="mx-item"></select>
    </label>
    <label>Flying to
      <select id="mx-dest"></select>
    </label>
    <label>Verdict
      <select id="mx-verdict"></select>
    </label>
  </div>
  <p id="mx-count" aria-live="polite"></p>
  <div id="mx-grid" class="mx-grid"></div>
  <p class="small">Verdicts are guidance from official biosecurity sources (checked 5 December 2026): the officer at the border decides, and rules for travellers from countries with active animal-disease outbreaks can be stricter than the general rule shown here.</p>
</section>
<script src="/assets/js/tool.js"></script>
<script src="/assets/js/matrix.js"></script>""")

PAGES["about/index.html"] = page(
    "About CanIPackIt — How the Verdicts Are Decided",
    "How CanIPackIt decides pack, declare or don't-bring for 34 foods and 16 destinations — from DAFF, MPI, CBP/APHIS, GOV.UK, EU, MAFF, SFA and CBIC rules.",
    "/about/", f"""
<section class="hero"><h1>About <span>CanIPackIt</span></h1></section>
<section>
<p>CanIPackIt exists because the rules that decide whether your food survives the border are scattered across biosecurity agencies in a dozen countries, written for inspectors, not travellers. We read the official sources — Australia’s Department of Agriculture, New Zealand’s MPI, US CBP and APHIS, GOV.UK, EU Regulation 2019/2122, Japan’s MAFF, Singapore’s SFA, Canada’s CFIA and CBSA, China’s customs lists, India’s CBIC traveller guide — and turn them into three plain answers. Every checker result now names — and, where the agency's page was verified, links — the official source the verdict came from.</p>
<h2>How a verdict is made</h2>
<p>Each food belongs to a category (meat, dairy, produce, seeds…) and each destination’s official rules are applied to that category. Where a country declares everything (Australia, New Zealand, the US, Canada), the floor verdict is “declare”. Where a ban exists (UK/EU meat and dairy, NZ honey, Japan and China meat), the verdict is “do not bring it”, however the item is packaged.</p>
<h2>The limits, honestly</h2>
<p>Verdicts are the general rule for personal quantities. Your <strong>origin country’s</strong> disease status can tighten them — fresh produce and meat are refused by origin as often as by item — and the officer at the border always decides. When the checker and an officer disagree, the officer is right. Verdicts checked against official sources, December 2026. Rules checked {CHECKED}; we re-check on a rolling basis.</p>
<p>{DISCLAIMER}</p>
</section>""")

PAGES["privacy/index.html"] = page(
    "Privacy — CanIPackIt",
    "CanIPackIt runs the checker in your browser. No account, no uploads, nothing you check is sent anywhere.",
    "/privacy/", """
<section class="hero"><h1>Privacy</h1></section>
<section>
<p>The checker runs entirely in your browser: the food and destination you pick never leave your device, and there is no account to create and nothing to upload. The packing list is stored only in your own browser's local storage on your device — it is never sent to us or anyone else, and clearing your browser data deletes it. We do not collect, sell or share personal information. This site shows ads served by Adsterra; ad partners may use cookies to show and measure ads.</p>
</section>""")

PAGES["404.html"] = head("Page not found — CanIPackIt", "That page is not here.", "/404.html", noindex=True) + """
<section class="hero"><h1>404 — <span>not in the bag</span></h1>
<p class="lede">That page does not exist. The checker does:</p>
<p><a class="btn" href="/">Open the checker</a></p></section>""" + foot()




# --- Ads/design fix 16 Dec 2026 (batch7b) postprocessor ---
# Sequential-loader placements kept on rebuild: leader below hero,
# Native near tool/result (one/page), 300x250 mid/end, cache-busts.
# Idempotent; existing Adsterra keys only (keys live in ads.js).
from html.parser import HTMLParser as _HTMLParser
LEADER = '<div class="ad-slot leader-slot" data-slot="page-top"></div>'
NATIVE = '<div class="ad-slot native-slot" data-slot="native"></div>'
BOTTOM = '<div class="ad-slot" data-slot="page-bottom"></div>'
SKIP_H2 = ("all our websites", "related sites", "answer in 10 seconds", "related pages")
HOME_ANCHORS = ["Browse it all instead", "Before you choose a country", "Changed recently",
                "Stickman video maker — FAQ"]
VOID = {"meta","link","img","br","hr","input","source","area","base","col","embed","track","wbr"}

class HeroFinder(_HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=False)
        self.html = html
        self.line_starts = [0]
        for m in re.finditer("\n", html): self.line_starts.append(m.end())
        self.stack = []          # (tag, is_hero)
        self.hero_end = None
        self.hero_seen = False
    def off(self):
        line, col = self.getpos()
        return self.line_starts[line-1] + col
    def handle_starttag(self, tag, attrs):
        if tag in VOID: return
        cls = dict(attrs).get("class", "") or ""
        toks = cls.split()
        is_hero = (not self.hero_seen) and any(t in toks for t in
                    ("hero", "hero-home", "hero-band", "page-hero", "showcase"))
        if is_hero: self.hero_seen = True
        self.stack.append((tag, is_hero))
    def handle_startendtag(self, tag, attrs): pass
    def handle_endtag(self, tag):
        # pop to matching tag
        for i in range(len(self.stack)-1, -1, -1):
            if self.stack[i][0] == tag:
                popped = self.stack[i:]
                del self.stack[i:]
                if any(h for _, h in popped) and self.hero_end is None:
                    end = self.html.find(">", self.off())
                    self.hero_end = end + 1 if end >= 0 else self.off()
                break

def hero_end(html):
    p = HeroFinder(html)
    try: p.feed(html)
    except Exception: pass
    if p.hero_end: return p.hero_end
    m = re.search(r"</h1>", html)
    if not m: return None
    end = m.end()
    m2 = re.match(r"\s*<p[^>]*>.*?</p>", html[end:], re.S)
    if m2: end += m2.end()
    return end

def insert_before_h2(html, h2_start):
    """Insert NATIVE before enclosing <section if it starts shortly before the h2."""
    sec = html.rfind("<section", 0, h2_start)
    if sec >= 0 and h2_start - sec < 500 and "</section>" not in html[sec:h2_start] \
       and "<h2" not in html[sec:h2_start]:
        return html[:sec] + NATIVE + "\n" + html[sec:]
    return html[:h2_start] + NATIVE + "\n" + html[h2_start:]

def fix_ads_html(html):
    # cache-bust
    html = re.sub(r'(style\.css|maker\.css|showcase\.css)(\?v=[^"\']*)?', r'\1?v=rounded18', html)
    html = re.sub(r'ads\.js(\?v=[^"\']*)?', 'ads.js?v=adsfix16b7', html)
    title = re.search(r"<title>([^<]*)</title>", html)
    is404 = bool(title and ("404" in title.group(1) or "not found" in title.group(1).lower()))
    he = hero_end(html)
    # --- leader: move below hero / add if missing (404: drop it, page is tiny)
    m = re.search(r'<div class="ad-slot leader-slot" data-slot="page-top"></div>', html)
    if is404 and m:
        html = html[:m.start()] + html[m.end():]
        m = None
    if he:
        if m and m.start() < he:
            html = html[:m.start()] + html[m.end():]
            he = hero_end(html)
            html = html[:he] + "\n" + LEADER + "\n" + html[he:]
        elif not m and not is404:
            html = html[:he] + "\n" + LEADER + "\n" + html[he:]
    # --- native: one per page, near tool/result
    if 'data-slot="native"' not in html and not is404:
        placed = False
        if "<!-- EXPORT -->" in html:  # SoundMint home: before export card, after studio/result
            html = html.replace("<!-- EXPORT -->", NATIVE + "\n  <!-- EXPORT -->", 1)
            placed = True
        if not placed:
            for anchor in HOME_ANCHORS:
                i = html.find(anchor)
                if i >= 0:
                    h2 = html.rfind("<h2", 0, i)
                    if h2 >= 0:
                        html = insert_before_h2(html, h2); placed = True; break
        if not placed:
            he = hero_end(html) or 0
            cands = []
            for m2 in re.finditer(r"<h2[^>]*>(.*?)</h2>", html, re.S):
                txt = re.sub(r"<[^>]+>", "", m2.group(1)).strip().lower()
                if m2.start() > he and not any(s in txt for s in SKIP_H2):
                    cands.append(m2.start())
            # candidate points: 2nd h2 onward, then 1st h2, then before
            # in-content/results, then before page-bottom. Pick the first
            # with real content between it and every other slot.
            points = [(p, True) for p in cands[1:]] + [(cands[0], True)] if cands else []
            for slot in ("in-content", "results", "page-bottom"):
                i = html.find('data-slot="%s"' % slot)
                if i >= 0:
                    points.append((html.rfind("<div", 0, i), False))
            slot_pos = [m3.start() for m3 in re.finditer(r'data-slot=', html)]
            def dist(pos, sp):
                lo, hi = min(pos, sp), max(pos, sp)
                return len(re.sub(r"<[^>]+>", "", html[lo:hi]).strip())
            def separated(pos):
                # ignore the slot this point sits directly in front of
                return all(dist(pos, sp) >= 240 for sp in slot_pos
                           if not (0 <= sp - pos < 80))
            for pos, is_h2 in points:
                if separated(pos):
                    html = insert_before_h2(html, pos) if is_h2 else \
                        html[:pos] + NATIVE + "\n" + html[pos:]
                    placed = True
                    break
            if not placed and points:  # short page: maximise distance to other slots
                def min_dist(pos):
                    ds = [dist(pos, sp) for sp in slot_pos if not (0 <= sp - pos < 80)]
                    return min(ds) if ds else 9999
                pos, is_h2 = max(points, key=lambda pt: min_dist(pt[0]))
                html = insert_before_h2(html, pos) if is_h2 else \
                    html[:pos] + NATIVE + "\n" + html[pos:]
    # --- page-bottom + loader script for pages that had no ads at all
    if 'data-slot="page-bottom"' not in html and not is404:
        i = html.find("</main>")
        if i < 0: i = html.find("<footer")
        if i >= 0: html = html[:i] + BOTTOM + "\n" + html[i:]
    if "ads.js" not in html and not is404 and 'data-slot=' in html:
        html = html.replace("</body>", '<script src="/assets/js/ads.js?v=adsfix16b7" defer></script>\n</body>', 1)
    return html

def build():
    _titles = {}
    for _rel, _h in PAGES.items():
        _m = re.search(r"<title>(.*?)</title>", _h)
        _titles[_rel] = _m.group(1) if _m else _rel
    _order = [_r for _r in PAGES if _r not in ("index.html", "404.html")]
    for rel, html in PAGES.items():
        if rel not in ("index.html", "404.html"):
            _idx = _order.index(rel)
            _picks = [_order[(_idx + _k) % len(_order)] for _k in range(1, len(_order))][:5]
            _links = "".join(
                f'<li><a href="/{_pp.replace("index.html", "")}">{_titles[_pp].split(" \u2014 ")[0].split(" | ")[0]}</a></li>'
                for _pp in _picks)
            _block = f'<section><h2>Related pages</h2><ul class="notes">{_links}</ul></section>\n'
            html = html.replace('<div class="ad-slot" data-slot="page-bottom"></div>',
                                '<div class="ad-slot" data-slot="in-content"></div>\n' + _block + '<div class="ad-slot" data-slot="page-bottom"></div>', 1)
        path = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(fix_ads_html(html))
    urls = [BASE + ("/" if rel == "index.html" else "/" + rel.replace("index.html", "")) for rel in PAGES if rel != "404.html"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"<url><loc>{u}</loc></url>" for u in sorted(urls)]
    sm.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm) + "\n")
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    print(f"CanIPackIt built: {len(PAGES)} pages (incl. 404)")


if __name__ == "__main__":
    build()
