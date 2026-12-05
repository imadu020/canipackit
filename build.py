#!/usr/bin/env python3
"""CanIPackIt — can I pack it? Food & biosecurity checker for travellers.
Static build, fleet pattern. Colour #AD1457. Checked 5 December 2026.
Facts from official biosecurity sources (DAFF/ABF, MPI, CBP/APHIS,
GOV.UK, EU, MAFF, SFA, CFIA, GACC)."""
import os

BASE = "https://canipackit.pages.dev"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "5 December 2026"
DISCLAIMER = ("CanIPackIt gives general guidance from official biosecurity sources. "
              "It is not legal advice, and the officer at the border makes the final decision on every item.")

NAV = [("Checker", "/"), ("Australia", "/australia-food-rules/"), ("UK ban", "/uk-meat-dairy-ban/"),
       ("USA", "/us-food-declaration/"), ("Declare it", "/declare-it/"), ("About", "/about/")]


def head(title, desc, path, ld_extra=""):
    url = BASE + path
    ld = ('{"@context":"https://schema.org","@type":"WebSite","name":"CanIPackIt","url":"' + BASE + '/"}')
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="CanIPackIt">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<link rel="stylesheet" href="/assets/css/style.css">
<script type="application/ld+json">{ld}</script>
{ld_extra}
</head>
<body>
<header class="site-head">
  <a class="brand" href="/">Can<span>IPackIt</span></a>
  <nav>{''.join(f'<a href="{h}">{t}</a>' for t, h in NAV)}</nav>
</header>
<main>
"""


def foot():
    return f"""</main>
<footer class="site-foot">
  <p><strong>CanIPackIt</strong> — pack with your eyes open. Rules checked {CHECKED}.</p>
  <p class="small">{DISCLAIMER}</p>
  <p class="small">Plan the rest of the trip: <a href="https://arrival-atlas.pages.dev">Arrival Atlas</a> (arrival forms) · <a href="https://travel-rules-wire.pages.dev">Travel Rules Wire</a> (rule-change news) · <a href="https://webmintpk.pages.dev">WebMint</a> (all our tools)</p>
  <p class="small"><a href="/about/">About</a> · <a href="/privacy/">Privacy</a></p>
</footer>
</body>
</html>
"""


def page(title, desc, path, body, ld_extra=""):
    return head(title, desc, path, ld_extra) + body + foot()


TOOL_LD = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebApplication",'
           '"name":"CanIPackIt food checker","applicationCategory":"TravelApplication","operatingSystem":"Any",'
           '"offers":{"@type":"Offer","price":"0"},"url":"' + BASE + '/"}</script>')

TOOL_HTML = """<section class="tool" id="checker">
  <h2>The checker</h2>
  <p>Pick the food and the destination. Three answers are possible: pack it, declare it, or do not bring it.</p>
  <div class="tool-grid">
    <label>Food or item
      <select id="cp-item"></select>
    </label>
    <label>Flying to
      <select id="cp-dest"></select>
    </label>
  </div>
  <div id="cp-result" aria-live="polite"></div>
</section>
<script src="/assets/js/tool.js"></script>"""

PAGES = {}

PAGES["index.html"] = page(
    "CanIPackIt — Can I Pack This Food? Checker for 15 Destinations",
    "Check 30 common foods — dates, honey, spices, homemade pickle, meat, cheese — against the biosecurity rules of 15 destinations. Pack it, declare it, or leave it.",
    "/", f"""
<section class="hero">
  <h1>Can you pack it — <span>or will the border take it?</span></h1>
  <p class="lede">Every year, travellers lose food — and sometimes hundreds in fines — over a packet of dates, a jar of honey or a homemade pickle they did not know was banned. Check before you pack: 30 foods, 15 destinations, three plain answers.</p>
</section>
{TOOL_HTML}
<section>
  <h2>The one rule that never changes</h2>
  <p><strong>Declaring is never the offence. Hiding is.</strong> In Australia, New Zealand, the United States and Canada, ticking “yes” on the arrival form costs you an inspection and, at worst, the item. Ticking “no” and being caught is what brings the fine — A$728 to A$7,280 in Australia, NZ$400 on the spot in New Zealand, up to CAD 1,300 in Canada. When you are unsure, declare. <a href="/declare-it/">The fines, country by country →</a></p>
  <h2>The strictest borders</h2>
  <div class="cards">
    <div class="card"><h3>Australia</h3><p>Every food item must be declared; fresh produce, most meat and homemade food are refused. <a href="/australia-food-rules/">Australia rules →</a></p></div>
    <div class="card"><h3>New Zealand</h3><p>Declare everything edible — and leave the honey at home: NZ refuses it outright. <a href="/new-zealand-mpi-rules/">NZ rules →</a></p></div>
    <div class="card"><h3>United Kingdom</h3><p>No meat or dairy from the EU or most of the world since April 2025 — cheese included. <a href="/uk-meat-dairy-ban/">The UK ban →</a></p></div>
    <div class="card"><h3>European Union</h3><p>Meat and dairy from outside the EU are banned in personal luggage, however packaged. <a href="/eu-personal-imports/">EU rules →</a></p></div>
    <div class="card"><h3>United States</h3><p>Declare all food on the customs form; fresh meat is refused from disease-listed countries. <a href="/us-food-declaration/">US rules →</a></p></div>
    <div class="card"><h3>Baby food</h3><p>The one category every border treats gently — formula and baby food rules. <a href="/baby-food-and-formula/">Baby food →</a></p></div>
  </div>
  <h2>Packed by South Asian travellers most</h2>
  <p>Dates, desi ghee, whole spices, homemade achar, mithai, dried fish — each has a different answer in each country, and mithai follows the dairy rule, not the snack rule. <a href="/spices-pickles-homemade/">The South Asian packing list →</a> · <a href="/seeds-plants-honey/">Seeds, plants and honey →</a></p>
</section>""", TOOL_LD)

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
</ul>
<h2>Declare and usually keep</h2>
<p>Dates and dried fruit, cheese (commercially packaged), honey (declare — some origins restricted, and Western Australia has extra rules), spices, rice and lentils, nuts, chocolate and packaged snacks, baby formula, ghee in sealed commercial packaging, dried fish. All of it goes on the card; an officer or a detector dog takes a look; most of it walks through with you.</p>
<h2>The fine scale</h2>
<p>Australia prices undeclared biosecurity goods in penalty units — one unit is A$364 since 1 July 2026. Typical on-the-spot infringements: <strong>2 units (A$728)</strong> for ordinary undeclared goods, <strong>6 units (A$2,184)</strong> for fresh fruit and vegetables, <strong>12 units (A$4,368)</strong> for meat and seeds, <strong>20 units (A$7,280)</strong> for concealed goods. Visitors can also have their <strong>visa cancelled</strong> for serious undeclared items. Declaring the same items costs nothing — worst case, they are destroyed.</p>
<p><a href="/">Check your item in the checker →</a></p>
</section>""")

PAGES["uk-meat-dairy-ban/index.html"] = page(
    "UK Meat & Dairy Ban — What Changed on 12 April 2025",
    "Since 12 April 2025 you cannot bring meat or dairy from the EU into Great Britain — and from most non-EU countries it was already banned. Cheese, butter, ghee, yoghurt, mithai: what is caught, what is exempt.",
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
<li>Fruit, vegetables, nuts, spices, dried fruit, rice — fine, some plant items need declaring.</li>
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
<li>Honey and eggs — products of animal origin under the same regulation (a few nearby territories are exempt; the general rule is no).</li>
<li>Milk-based sweets, and homemade food containing any of the above.</li>
</ul>
<h2>Allowed</h2>
<ul>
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
<tr><td>EU / Japan / China / Korea</td><td>Prohibited items confiscated and destroyed; Japan’s animal-quarantine law adds fines or imprisonment for illegal meat imports</td></tr>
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
<li><strong>EU: banned</strong> from third countries under the animal-products rules (nearby-territory exemptions aside).</li>
<li><strong>Australia: declare</strong> — accepted from many origins, restricted from some; Western Australia adds its own rules.</li>
<li><strong>USA: allowed</strong> for personal use. <strong>Japan: declare</strong> for animal-quarantine inspection.</li>
</ul>
<h2>Seeds for planting</h2>
<p>The hardest-looked-at plant item everywhere: Australia refuses unprocessed seeds unless the species is on its permitted list; China and the US require declaration and refuse prohibited species; the EU asks for plant-health certification for many seeds. A packet of vegetable seeds for the garden is a biosecurity pathway, not a souvenir — check the checker before it goes in the bag.</p>
<h2>Dried herbs and herbal teas</h2>
<p>Declare them where declaration exists: officers look for viable seeds, insects and soil. Loose mixtures with seeds or roots get held longest; factory-sealed herbal tea travels easiest.</p>
<p><a href="/">Check your item in the checker →</a></p>
</section>""")

PAGES["about/index.html"] = page(
    "About CanIPackIt — How the Verdicts Are Decided",
    "CanIPackIt turns official biosecurity rules — Australia's DAFF, MPI, CBP/APHIS, GOV.UK, EU regulations — into pack / declare / don't-bring answers for 30 foods and 15 destinations.",
    "/about/", f"""
<section class="hero"><h1>About <span>CanIPackIt</span></h1></section>
<section>
<p>CanIPackIt exists because the rules that decide whether your food survives the border are scattered across biosecurity agencies in a dozen countries, written for inspectors, not travellers. We read the official sources — Australia’s Department of Agriculture, New Zealand’s MPI, US CBP and APHIS, GOV.UK, EU Regulation 2019/2122, Japan’s MAFF, Singapore’s SFA, Canada’s CFIA, China’s customs lists — and turn them into three plain answers.</p>
<h2>How a verdict is made</h2>
<p>Each food belongs to a category (meat, dairy, produce, seeds…) and each destination’s official rules are applied to that category. Where a country declares everything (Australia, New Zealand, the US, Canada), the floor verdict is “declare”. Where a ban exists (UK/EU meat and dairy, NZ honey, Japan and China meat), the verdict is “do not bring it”, however the item is packaged.</p>
<h2>The limits, honestly</h2>
<p>Verdicts are the general rule for personal quantities. Your <strong>origin country’s</strong> disease status can tighten them — fresh produce and meat are refused by origin as often as by item — and the officer at the border always decides. When the checker and an officer disagree, the officer is right. Rules checked {CHECKED}; we re-check on a rolling basis.</p>
<p>{DISCLAIMER}</p>
</section>""")

PAGES["privacy/index.html"] = page(
    "Privacy — CanIPackIt",
    "CanIPackIt runs the checker in your browser. No account, no uploads, nothing you check is sent anywhere.",
    "/privacy/", """
<section class="hero"><h1>Privacy</h1></section>
<section>
<p>The checker runs entirely in your browser: the food and destination you pick never leave your device, and there is no account to create and nothing to upload. We do not collect, sell or share personal information. If advertising is added later, this page will be updated first with what it does and how to opt out.</p>
</section>""")

PAGES["404.html"] = head("Page not found — CanIPackIt", "That page is not here.", "/404.html") + """
<section class="hero"><h1>404 — <span>not in the bag</span></h1>
<p class="lede">That page does not exist. The checker does:</p>
<p><a class="btn" href="/">Open the checker</a></p></section>""" + foot()


def build():
    for rel, html in PAGES.items():
        path = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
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
