# Builds the tab launcher, the backup link list and the run-of-show from ONE list of stops,
# so tab numbers, URLs and the script always match.
import os, urllib.parse, html, json

HERE = os.path.dirname(os.path.abspath(__file__))
PRES = os.path.dirname(HERE)
ROOT = os.path.dirname(PRES)

def file_url(p):
    return "file://" + urllib.parse.quote(p)

DECK = file_url(os.path.join(PRES, "Seqrite_Endpoint_CaseStudy_v2.html"))
REDESIGN = file_url(os.path.join(ROOT, "concept", "index.html"))

def frag(url, text):
    if not text:
        return url
    enc = urllib.parse.quote(text, safe="").replace("-", "%2D")
    return f"{url}#:~:text={enc}"

# ---------------------------------------------------------------- STOPS (website window, in order)
# each: site, page, url, opens_on (text fragment, exact on-page text), point, say
W = [
# ---- slide 4 · story
dict(site="CrowdStrike", page="Homepage", url="https://www.crowdstrike.com/en-us/", opens_on="", where="Top of page. Nothing to scroll.", find="",
 point="Top-right of the header: the red <b>Start free trial</b> button. Then the big hero headline (right now: <b>“CrowdStrike to Acquire Zscaler…”</b>; it's a carousel, so it may show another slide). Then scroll down about one screen to <b>“CrowdStrike Falcon Platform: One unified platform to secure the agentic enterprise”</b>. If the red <b>“Last chance! 50% off…”</b> bar is still at the very top, you can point at it too.",
 say="This is CrowdStrike today. <i>(point at the header)</i> Start free trial, top right, on every page they have. The first thing they ask you to do is try it.<br>The hero right now is news: they're buying Zscaler. <i>(scroll down one screen)</i> And then their one line: one unified platform to secure the agentic enterprise. One platform, one sentence."),
dict(site="Trend Micro", page="Homepage (TrendAI)", url="https://www.trendaisecurity.com/", opens_on="", where="Top of page. Nothing to scroll.", find="",
 point="The hero headline <b>“Thrive in the AI Age, Securely.”</b> Then the red <b>Start Free Trial</b> button, top-right of the header.",
 say="Trend Micro, which now calls its business side TrendAI. Thrive in the AI age, securely. A different story from CrowdStrike: it's about risk, aimed at the board.<br>But look, <i>(point, top right)</i> Start free trial, again, in the header."),
dict(site="Seqrite", page="Homepage, top", url="https://www.seqrite.com/", opens_on="", where="Top of page. Nothing to scroll.", find="",
 point="The hero banner. It rotates; right now it's <b>“India Cyber Threat Report 2027 · Pre-Book Your Copy”</b>. Then top-right of the header: <b>Under Attack?</b> and the red <b>Contact Sales</b> button.",
 say="And this is us. To be fair, the first thing you see is good. <i>(hero)</i> We lead with something only we have: our own research on India's threat landscape. That's a real strength.<br>But look at the header. <i>(point)</i> Under attack, and Contact Sales. CrowdStrike and Trend put Start free trial up there. We put Contact Sales.<br>To be fair, we do have trials, on some of our product pages. But a buyer has to go looking for them, and there's no price anywhere."),
dict(site="Seqrite", page="Homepage, the platform wheel", url="https://www.seqrite.com/", opens_on="AI-Driven Cybersecurity on a Single, Unified Platform", where="About 1 screen down, just under the hero.", find="AI-Driven Cybersecurity",
 point="The heading <b>“AI-Driven Cybersecurity on a Single, Unified Platform”</b>, then the red <b>wheel</b> under it. Circle the cursor slowly around the product names.",
 say="A bit further down: a single, unified platform. And then this wheel, with seventeen product names on it.<br>If I'm an IT head with no security team, I don't know which of these I need, or where to start."),
dict(site="Seqrite", page="Homepage, the product list", url="https://www.seqrite.com/", opens_on="We Protect Your Organization Anywhere, Anytime", where="About 3 screens down.", find="We Protect Your Organization",
 point="The heading <b>“We Protect Your Organization Anywhere, Anytime”</b>. Then run the cursor down the <b>list of product buttons on the left</b>, from Endpoint Protection down to SOHO Total Edition.",
 say="And here, thirteen products in a list. Each one has its own page and its own demo button.<br>It's a catalogue. It tells me what we sell. It doesn't tell me what to do first."),
# ---- slide 5 · ladder
dict(site="CrowdStrike", page="Pricing", url="https://www.crowdstrike.com/en-us/pricing/", opens_on="", where="About half a screen down, so the four plan cards fill the screen.", find="Security Essentials",
 point="The four plan cards: <b>Falcon Free Trial · Falcon Go · Falcon Pro · Falcon Enterprise</b>. The struck-through list prices <b>$59.99 · $99.99 · $184.99</b> “per device, billed annually” (with the 50%-off price next to them while the promotion runs). Then the red <b>Add to cart</b> buttons.",
 say="Here's CrowdStrike's ladder, and it's just their pricing page. A free trial, then Go, Pro and Enterprise. Each one adds a bit more on the same sensor, and each one has a price per device.<br>And look: <i>(point)</i> Add to cart. A small company can buy this online, today, without talking to anyone. <i>(if the offer is still up)</i> They're even running fifty percent off right now."),
dict(site="Trend Micro", page="Worry-Free suites", url="https://www.trendmicro.com/en_in/small-business/worry-free-services-suites.html", opens_on="Choose your level of Worry", where="About 2½ screens down.", find="Choose your level",
 point="First the <b>address bar</b>: you typed the India address, and it now says <b>en_gb</b>. Then the dark-red panel <b>“Choose your level of Worry-Free protection”</b>: a vertical ladder <b>Services → Services Advanced → Co-Managed XDR Services → XDR</b>. Click two or three of the levels to show the panel changing.",
 say="Trend's ladder for smaller companies. And they literally draw it as a ladder: <i>(click up the levels)</i> Services, then Advanced, then Co-Managed, where their team helps run it, then XDR. Sold through partners, so no prices here.<br>And one small thing: <i>(point at the address bar)</i> I opened the India page, and it sent me to the UK page. That comes back later."),
dict(site="Trend Micro", page="Small-business platform", url="https://www.trendmicro.com/en_in/small-business/platform.html", opens_on="Are you a current", where="About 4½ screens down.", find="Are you a current",
 point="The block <b>“Are you a current TrendAI™ Worry-Free™ Services customer? Elevating your security is easy.”</b>, the line <b>“Update your Worry-Free Services console to TrendAI Vision One…”</b> under it, and the <b>See Worry-Free Services</b> button.",
 say="And the step after that. <i>(point)</i> If you're already on Worry-Free, you update your console to Vision One. Moving up is a console update, not a new install. Same idea as CrowdStrike."),
dict(site="Seqrite", page="Endpoint Protection, top", url="https://www.seqrite.com/endpoint-protection/", opens_on="", where="Top of page. Nothing to scroll.", find="",
 point="Under the heading <b>Seqrite Endpoint Protection</b>: the only button is <b>Request A Demo</b>. There's no Try Now button on this page. Next to it, the AV-TEST line <b>“Top Score in AV-TEST's Advanced Threat Protection Test…”</b>.",
 say="Now ours. This is our main endpoint page. Good proof right there, a top AV-TEST score. But the only button is Request a demo.<br>Now, to be fair, CrowdStrike's trial is a form too. Everyone uses a form. The difference is what you get at the end of it. A demo means we show you the product, at a time we set. A trial means you use it yourself, on your own laptops, and see what it finds on your network. For a company with no security team, that second one is what builds trust. And on our main endpoint page, there's no trial at all."),
dict(site="Seqrite", page="Endpoint Protection, tier table", url="https://www.seqrite.com/endpoint-protection/", opens_on="Enterprise Suite", where="About 6½ screens down, with the table's header row at the top of the screen.", find="Enterprise Suite",
 point="The table header: <b>Features · SME · Business · Total · Enterprise Suite · EDR</b>. Point at <b>EDR</b> as a tier name. Then scroll down slowly (the table is about 1½ screens tall) to the last row: <b>ENQUIRE · ENQUIRE · ENQUIRE · ENQUIRE · ENQUIRE</b>.",
 say="And this is the tier table. Five tiers. <i>(point at EDR)</i> And notice the last tier is called EDR, which is also the name of a separate product.<br><i>(scroll to the bottom row)</i> And at the bottom: enquire, enquire, enquire, enquire, enquire. I can't see a price. I can't see what the next tier would cost me. So I just renew what I have."),
dict(site="Seqrite", page="Endpoint Protection Cloud, Universal Agent", url="https://www.seqrite.com/endpoint-protection-cloud/", opens_on="Seqrite Universal Agent Integration", where="About 2½ screens down.", find="Universal Agent",
 point="The feature card <b>“Seqrite Universal Agent Integration”</b> and its line <b>“Single deployment workflow for EPP + EDR/XDR + ZTNA + DP…”</b>. Hover on it.",
 say="Now here's the good news, and I want to be fair about this. <i>(point)</i> This card says one agent deploys protection, EDR, XDR, zero trust and data privacy. That's a real platform. It's what CrowdStrike sells.<br>It's just sitting in one feature card, halfway down one product page. We've built the ladder. We're not showing it."),
# ---- slide 6 · audit
dict(site="Seqrite", page="Homepage, “What Sets us Apart?”", url="https://www.seqrite.com/", opens_on="What Sets us Apart?", where="About 5 screens down.", find="What Sets us Apart",
 point="The dark-red block <b>“What Sets us Apart?”</b>. Hover across the seven cards and end on <b>“1,000+ Cybersecurity Experts”</b>.",
 say="This is how we describe ourselves on the homepage. Seven reasons: cloud and on-prem, patented AI, the malware lab, support, a unified platform, thirty years, and a thousand-plus experts.<br>Now read them as that IT head with an audit next month. Not one of them is about my audit, my data, or my price."),
dict(site="Seqrite", page="XDR page, the numbers", url="https://www.seqrite.com/extended-detection-and-response-xdr/", opens_on="40-70% fewer false positives", where="About 4½ screens down.", find="40-70%",
 point="The line <b>“…results in 40-70% fewer false positives than traditional SIEM…”</b> on the right, and <b>“…with 50% fewer SOC resources…”</b> just below on the left.",
 say="And on the XDR page, numbers like this: forty to seventy percent fewer false positives, fifty percent fewer SOC resources.<br>They may well be true. But there's no source, no test, no customer behind them. A buyer can't check them, so they don't count for much."),
# ---- slide 7 · TRY
dict(site="CrowdStrike", page="Free trial", url="https://www.crowdstrike.com/en-us/products/trials/try-falcon/", opens_on="", where="Top of page. Nothing to scroll.", find="",
 point="Left: the headline <b>“Try CrowdStrike Falcon® free for 15 days”</b>. Right, above the form: <b>“No credit card. No commitment.”</b> and <b>“Confirmation of access and next steps will be emailed within 24 hours…”</b>.",
 say="First test: can I try it? CrowdStrike: free for fifteen days. It's a form, yes. But read what's above it. No credit card, no commitment. Access within twenty-four hours.<br>That's a promise."),
dict(site="Trend Micro", page="Free trial", url="https://www.trendmicro.com/en_in/business/products/trials.html", opens_on="", where="Top of page. Nothing to scroll.", find="",
 point="The headline <b>“Experience Proactive Security for the AI Age”</b> and the red button <b>“Claim your 30-day free trial now”</b>. The browser tab title says <b>“TrendAI (GB)”</b>.",
 say="Trend: claim your thirty-day free trial, right on the button. Clear about what you get.<br>And again, I asked for India, and the tab says GB."),
dict(site="Seqrite", page="EPP Cloud trial form", url="https://www.seqrite.com/epp-cloud-trial/", opens_on="consent to be contacted by Seqrite", where="Top of page; the small print is just below the form (scroll a little).", find="consent to be contacted",
 point="The form: <b>Name, Work Email, Phone, Company, company size, country, state, city, remarks</b>. Then the small print under the button: <b>“…consent to be contacted by Seqrite and its partners”</b>. Don't submit.",
 say="And ours. Nine fields. And there's no trial length, nothing about when I get access. The only promise is in the small print: <i>(point)</i> you'll be contacted by Seqrite and its partners.<br>And this is one of eight separate trial forms, one per product. Same kind of form as CrowdStrike's. No promise."),
# ---- PRICE
dict(site="Trend Micro", page="Pricing and Licensing", url="https://www.trendaisecurity.com/en/platform/flex-licensing", opens_on="", where="Top of page. Nothing to scroll.", find="",
 point="The tab title <b>“Pricing and Licensing | TrendAI”</b>, the headline <b>“One License. Infinite Access.”</b>, and the <b>Contact us</b> button under it. Scroll once: there are no prices anywhere on the page.",
 say="Second test: can I see a price? CrowdStrike, we just saw: in dollars, but on the page, with a cart.<br>Trend: this is their pricing page. One license, infinite access. And the button is <i>(point)</i> contact us. No actual price. You talk to a partner."),
dict(site="Seqrite", page="AWS Marketplace listing", url="https://aws.amazon.com/marketplace/pp/prodview-7nesywndkqr7o", opens_on="$24.99", where="Further down the page, in the pricing table. Use ⌘F.", find="24.99",
 point="The listing title <b>Seqrite EPP Cloud</b>. Then, in the pricing table under <b>“Cost/12 months”</b>: <b>SEQRITE EPP CLD PREMIUM · $24.99</b> (and the DLP Pack at $9.99 just below).",
 say="And here's something interesting about us. We do have a public price. It's on Amazon's marketplace: twenty-four ninety-nine a device, for twelve months, in dollars.<br>It's just not on our own website, and not in rupees for an Indian buyer. Neither competitor gives an Indian buyer a rupee price either. That's the opening."),
# ---- MANAGED
dict(site="CrowdStrike", page="Falcon Complete (managed)", url="https://www.crowdstrike.com/en-us/services/falcon-complete-mdr/", opens_on="Falcon Complete is backed by warranty coverage", where="Start at the top. The warranty is far down (about 13 screens): use ⌘F during the talk, or set the tab there beforehand.", find="warranty coverage",
 point="At the top: <b>“Agentic MDR that stops breaches”</b> and <b>“Stop breaches with 24/7 managed detection and response…”</b>. Then ⌘F <b>warranty coverage</b> to jump to <b>“Falcon Complete Warranty and FAQs · Falcon Complete is backed by warranty coverage of up to $2 million.”</b>",
 say="Third test: if I don't have a security team, can someone watch for me? CrowdStrike: Falcon Complete. Twenty-four-seven, their people.<br><i>(jump down)</i> And it's backed by a warranty of up to two million dollars. To be fair, the price here is also contact us. But the offer itself is very clear."),
dict(site="Trend Micro", page="Managed Detection and Response", url="https://www.trendmicro.com/en_in/business/services/managed-xdr.html", opens_on="", where="Top of page; scroll about one screen for the 24/7 line.", find="24/7 analysis",
 point="The headline <b>“Managed Detection and Response (MDR)”</b>. Scroll one screen to <b>“Take advantage of 24/7 analysis and monitoring…”</b>. The address bar and tab title again say <b>UK</b>.",
 say="Trend: managed detection and response. <i>(scroll)</i> Twenty-four-seven analysis and monitoring, across email, endpoints, servers and cloud. Clear about what it is."),
dict(site="Seqrite", page="MDR", url="https://www.seqrite.com/managed-detection-and-response-mdr/", opens_on="", where="Top of page; the 99.9% line is about 2½ screens down.", find="99.9",
 point="Under the heading <b>Seqrite MDR</b>: the only button, <b>CONTACT OUR EXPERT</b>. Then scroll about 2½ screens to the line with <b>“(boasting a 99.9% …)”</b>.",
 say="And ours. We have a managed service, which is good. But there's no tier, no price, no response time. Just <i>(point)</i> contact our expert. <i>(scroll)</i> And a ninety-nine point nine percent figure with nothing behind it.<br>For a company with no security team, this is the product they need most. And it's the hardest one to understand."),
# ---- PROVE: HOSTING
dict(site="CrowdStrike", page="Press release: India cloud", url="https://www.crowdstrike.com/en-us/press-releases/crowdstrike-announces-new-regional-clouds-to-expand-secure-data-sovereignty/", opens_on="", where="Top of page. Nothing to scroll.", find="",
 point="The italic line under the title: <b>“New in-country cloud deployments in Saudi Arabia, India, and the UAE…”</b>, and the date <b>“January 20, 2026”</b> just below.",
 say="Fourth test: can I prove where my data lives? This matters because CERT-In wants logs kept in India.<br>CrowdStrike announced an India cloud in January. Announced. I couldn't confirm it's live yet."),
dict(site="Trend Micro", page="Support article: data-centre locations", url="https://success.trendmicro.com/en-US/solution/KA-0015959", opens_on="means India site", where="About 1¼ screens down for the India line; the table is about 2 screens down.", find="means India site",
 point="The list item <b>“https://portal.in.xdr.trendmicro.com/ · “IN” means India site.”</b> Then scroll down to the table <b>Site · Data Center Name</b> and the row <b>IN Site → India</b>.",
 say="Trend is already there. This is their own support article. <i>(point)</i> portal dot I-N, the India site. <i>(scroll)</i> And in the table: IN site, data centre India.<br>So I'd first thought India hosting was our big opening. It isn't. Trend got there first. For us, it's catch-up."),
dict(site="Seqrite", page="NOVA Data Privacy (DPDP)", url="https://www.seqrite.com/seqrite-nova-data-privacy/", opens_on="", where="Top of page. Nothing to scroll.", find="",
 point="Under <b>Seqrite NOVA Data Privacy</b>: <b>“Fastrack Your DPDP compliance with AI-powered privacy solution”</b>, and just below, <b>“The DPDP clock is ticking. Is your business ready?”</b>",
 say="And us. We talk about DPDP a lot, like here: the DPDP clock is ticking. That instinct is right. But I couldn't find anywhere on our site that says where our security data is stored, or for how long.<br>We may well host in India already. We just don't say it, and a buyer can't prove what we don't say."),
# ---- before the redesign
dict(site="Seqrite", page="SOHO Total Edition", url="https://www.seqrite.com/soho-total-edition/", opens_on="Plugging in unknown USB drives", where="About 4 screens down for the USB line; “Why Choose SOHO Total Edition?” is about 6 screens down.", find="Plugging in unknown USB",
 point="<b>“Plugging in unknown USB drives can bring viruses.”</b> Then scroll to <b>“Why Choose SOHO Total Edition?”</b> and point at <b>“Plug & Play · Deploy in minutes, no IT expertise needed.”</b>",
 say="One last page before I show you the redesign. This is our SOHO page, for small offices. Look at how it talks: plugging in unknown USB drives can bring viruses. <i>(scroll)</i> Plug and play, deploy in minutes, no IT expertise needed.<br>Plain words, the buyer's problem first. It's the best-written page we have. So the voice I needed was already in our own house. I took it and applied it to the whole endpoint story."),
dict(site="Our redesign", page="Seqrite Endpoint Platform (home)", url=REDESIGN, opens_on="", where="Top of page.", find="",
 point="See Part 4 for the full walk-through.", say=""),
]

for i, s in enumerate(W, 1):
    s["n"] = i
    s["open"] = frag(s["url"], s["opens_on"]) if s["site"] != "Our redesign" else s["url"]

def W_(n): return W[n-1]

# ---------------------------------------------------------------- launcher (.command)
urls = " ".join(json.dumps(s["open"]) for s in W)
cmd = f'''#!/bin/bash
# Opens two Chrome windows:
#   Window 1: your deck (v2)
#   Window 2: every live page in the order you'll show them, each scrolled to and highlighting the line you point at.
# Switch windows with Cmd+` (the key above Tab). Move to the next page with Ctrl+Tab.
open -na "Google Chrome" --args --new-window {json.dumps(DECK)}
sleep 2
open -na "Google Chrome" --args --new-window {urls}
'''
p = os.path.join(HERE, "Open_All_Tabs.command")
open(p, "w").write(cmd); os.chmod(p, 0o755)

# ---------------------------------------------------------------- backup list (html)
col = {"CrowdStrike": "#231F20", "Trend Micro": "#D71920", "Seqrite": "#DA343A", "Our redesign": "#2E8540"}
rows = "".join(f'<tr><td class="n">{s["n"]}</td><td><span class="s" style="background:{col[s["site"]]}">{s["site"]}</span></td><td><a href="{html.escape(s["open"])}" target="_blank">{s["page"]}</a><div class="o">{s["where"]}{(" · ⌘F “"+html.escape(s["find"])+"”") if s["find"] else ""}</div></td></tr>' for s in W)
open(os.path.join(HERE, "All_Tabs_List.html"), "w").write(f'''<!doctype html><html><head><meta charset="utf-8"><title>Live tabs, in order</title>
<style>body{{font-family:Poppins,system-ui,sans-serif;max-width:900px;margin:30px auto;padding:0 16px;color:#231F20}}h1{{font-size:24px}}table{{width:100%;border-collapse:collapse}}td{{padding:8px;border-bottom:1px solid #eee;vertical-align:top}}.n{{font-weight:700;color:#DA343A;width:30px}}.s{{color:#fff;font-size:11px;font-weight:700;padding:3px 8px;border-radius:5px;white-space:nowrap}}a{{color:#231F20;font-weight:600}}.o{{font-size:12px;color:#6D6E70}}p{{color:#5A5A5A}}</style></head>
<body><h1>Live tabs, in the order you'll show them</h1><p>Backup if the launcher doesn't run: click each link in order (they open in new tabs, already scrolled to the right line). Deck: <a href="{html.escape(DECK)}" target="_blank">open the v2 deck</a>.</p><table>{rows}</table></body></html>''')

# ---------------------------------------------------------------- run of show (html -> pdf)
def deck(slide, title, t, do, say, pt=""):
    return f'<div class="cue deck"><div class="hd">DECK · {slide} · {title}<span class="t">{t}</span></div><div class="bd"><div class="do">{do}</div><div class="say">{say}</div>{f"<div class=pt>{pt}</div>" if pt else ""}</div></div>'

def web(n, t, extra_do=""):
    s = W_(n)
    cls = {"CrowdStrike": "cs", "Trend Micro": "tm", "Seqrite": "sq"}[s["site"]]
    opens = f'Set-up position: <b>{s["where"]}</b>' + (f' &nbsp;·&nbsp; ⌘F: <b>“{html.escape(s["find"])}”</b>' if s["find"] else '')
    return (f'<div class="cue web {cls}"><div class="hd"><span class="tab">TAB {n}</span>{s["site"]} · {s["page"]}<span class="t">{t}</span></div>'
            f'<div class="bd"><div class="url">{html.escape(s["url"].replace("https://",""))}</div><div class="pos">{opens}</div>'
            f'<div class="do"><b>Point at:</b> {s["point"]}{extra_do}</div><div class="say">{s["say"]}</div></div></div>')

def new(title, t, do, say, fixes=""):
    return f'<div class="cue new"><div class="hd">REDESIGN · {title}<span class="t">{t}</span></div><div class="bd"><div class="do">{do}</div><div class="say">{say}</div>{f"<div class=pt>Fixes: {fixes}</div>" if fixes else ""}</div></div>'

def go_web(first): return f'<div class="sw">→ <span class="k">⌘`</span> to the websites window. You land on <b>Tab {first}</b>. Then <span class="k">⌃Tab</span> for each next tab.</div>'
def go_deck(): return '<div class="sw back">← <span class="k">⌘`</span> back to the deck. It\'s on the same slide where you left it.</div>'

P = []  # pages
P.append(f'''<section class="page cover"><div>
<div class="eb">Run of show · v2 deck · live websites · redesign</div>
<h1>The full walk-through,<br><span style="color:#FF8A8E">tab by tab.</span></h1>
<p style="font-size:12pt;opacity:.85;max-width:155mm">Every live page is opened before you start, already scrolled to the line you'll point at. You never search for anything. You switch between two windows and press one key to move forward.</p></div>
<div><div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px">
<span class="chip" style="background:#3a3536">DECK · your slides</span><span class="chip" style="background:#231F20;border:1px solid #777">CrowdStrike</span><span class="chip" style="background:#B8242A">Trend Micro</span><span class="chip" style="background:#DA343A">Seqrite</span><span class="chip" style="background:#2E8540">Our redesign</span></div>
<p style="opacity:.8">About 25 minutes: deck ~10, live pages ~11, redesign ~4. For every test the order is always the same: <b>CrowdStrike → Trend Micro → Seqrite</b>.</p></div></section>''')

P.append(f'''<section class="page"><div class="eb">Set-up · 30 minutes before</div><h2>Two windows. One key to go forward.</h2>
<p class="lead">Double-click <b>presentation/live_tabs/Open_All_Tabs.command</b>. It opens two Chrome windows:</p>
<div class="grid2"><div class="box"><b>Window 1: the deck</b><br>Your v2 deck, on slide 1.</div><div class="box"><b>Window 2: the websites</b><br>{len(W)} tabs, in the exact order you'll show them. Each opens scrolled to the line you point at, with that line highlighted in yellow. The last tab is our redesign.</div></div>
<h3>The only three keys you need</h3>
<table><tr><th style="width:22%">Key</th><th>What it does</th></tr>
<tr><td><span class="k">⌘</span> + <span class="k">`</span></td><td>Switch between the deck window and the websites window. (The <b>`</b> key is above Tab, left of 1.)</td></tr>
<tr><td><span class="k">⌃</span> + <span class="k">Tab</span></td><td>Next website tab. Because the tabs are in talk order, you only ever go forward.</td></tr>
<tr><td><span class="k">→</span> / <span class="k">Space</span></td><td>Next slide or build, in the deck.</td></tr></table>
<h3>Do this once, before the call</h3>
<ul>
<li><b>Put every tab in its starting position (the most important step).</b> Click through all {len(W)} tabs once and accept every cookie banner. Then, for each tab, use the <b>Set-up position</b> shown on its card and on the map page: scroll that far, or press <span class="k">⌘</span>+<span class="k">F</span>, type the phrase, and press <span class="k">Esc</span>. Leave it there. Chrome keeps each tab where you left it, so during the talk you only switch tabs, you don't scroll or search. (The launcher also tries to jump to the right line, but some sites ignore that, so don't rely on it.)</li>
<li><b>End on Tab 1</b> in the websites window, then <span class="k">⌘`</span> back to the deck.</li>
<li><b>Maximise both windows; don't use full screen.</b> Full screen puts each window in its own space and the switch becomes a slow slide animation. In the deck window, press <span class="k">⌘</span>+<span class="k">⇧</span>+<span class="k">B</span> to hide the bookmarks bar.</li>
<li><b>In the video call, share your entire screen,</b> not one window. Otherwise the room won't see the switch.</li>
<li><b>Zoom the website tabs to 110–125%</b> (<span class="k">⌘</span>+<span class="k">+</span>) so people can read what you point at. Move the cursor slowly; it is your pointer.</li>
<li><b>Backup:</b> if the launcher won't run, open <b>live_tabs/All_Tabs_List.html</b> and click each link in order.</li></ul>
<h3>The rhythm, every time you leave the deck</h3>
<div class="grid4"><div class="box"><b>1. Say why.</b><br>“Let me show you the live page.”</div><div class="box"><b>2. Point at one thing.</b><br>It's already highlighted.</div><div class="box"><b>3. Be fair.</b><br>Say what's good when something is.</div><div class="box"><b>4. Bridge back.</b><br>“So that's the page. Back to the slide.”</div></div>
<p class="small">Each page gets 15–40 seconds. The deck is the spine; the websites are the evidence.</p></section>''')

# PART 1
P.append('<section class="page"><div class="act"><span>Part 1</span> · Set the scene · deck only · ~2½ min</div>' +
deck("Slide 1", "Cover", "0:00 · 40 s", "Wait for the buyer's question to finish typing on screen. Then speak.",
"Good afternoon. I'm going to present this as Quick Heal's product manager for endpoint security.<br>The question I took on is simple. Our endpoint customers buy basic protection. Why don't more of them move up to detection, response and a managed service? And what should we do about it?<br>I compared us with CrowdStrike and Trend Micro, looking at it the way an Indian company of fifty to a thousand people would, one that doesn't have its own security team.<br>The short version: we've built the stack. We haven't packaged it, and we haven't packaged the proof.<br>I'll go through the market, where we stand, the problem, what I'd build, and a ninety-day plan. And as I go, I'll show you the live websites, ours and theirs, side by side. Always CrowdStrike first, then Trend, then us.",
"Land the answer in the first minute.") +
deck("Slide 2", "Market", "0:40 · 55 s", "Let the chevrons light up. Point at the four numbers, then the bars on the right.",
"First, the market. Buyers went from antivirus, to detection and response, to someone watching for them, and now to platforms where you buy credits and switch modules on.<br>The money follows that. More than half of CrowdStrike's subscription customers use six or more modules. India is Trend's fastest-growing named country.<br>Now us. <i>(point at the bars)</i> Enterprise is now about half of Quick Heal, mostly because consumer shrank. And last quarter, enterprise fell four percent.<br>Our CEO put it simply: protect the install base and monetise the breadth of the portfolio. So the product question is: how do we sell the next step, not just renew the first one?") +
deck("Slide 3", "Direction", "1:35 · 45 s", "Let the arrows draw. Point at the pulsing corner last.",
"Where is everyone heading? This map is my judgement. Up means a more mature platform with more proof. Right means a better fit for an Indian company of our target size.<br>CrowdStrike is going up and away. It has agreed to buy Zscaler, and everything is priced in dollars. Trend is going into AI security, through partners.<br>Our own leadership says we're going after small and mid-sized firms, not big Gartner-led deals. So this top-right corner is open, and it's closest to us.<br>So why aren't we winning it? Let's look at what a buyer actually sees when they go looking.",
"Bridge: the last line sets up the first website visit.") + '</section>')

# PART 2: story
P.append('<section class="page"><div class="act"><span>Part 2</span> · What a buyer sees · deck + live · ~13 min</div>' +
'<h3 class="sub">A · The first impression (slide 4)</h3>' +
deck("Slide 4", "Story", "2:20 · 10 s", "Show the three homepage screenshots for a moment. Don't click yet.",
"These are the three homepages. Rather than screenshots, let me show you them live.") +
go_web(1) + web(1, "25 s") + web(2, "20 s") + web(3, "30 s") + web(4, "20 s") + web(5, "20 s") + '</section>')

P.append('<section class="page">' + go_deck() +
deck("Slide 4", "Story, click", "30 s", "Click once: the story pattern appears under each screenshot.",
"So, side by side. <i>[click]</i> CrowdStrike tells a story: the attacker, the platform, the proof, and then a trial and a warranty, so you take no risk. Trend talks about risk, for the board. We list what we have.<br>Their homepage answers: what happens to me? Ours answers: what do you sell?") +
'<h3 class="sub">B · Can the buyer see the next step? (slide 5)</h3>' +
deck("Slide 5", "Ladder", "40 s", "Let the three ladders build. Point at the green lines, then our broken red steps. Don't click yet.",
"Next, the connection ladder: how a customer climbs from basic protection up to a managed service.<br>On the slide, CrowdStrike and Trend each have one clean line. We have two ladders, one on-prem and one cloud, and a few broken steps. The top on-prem tier is called EDR, which is also the name of a separate product, and the datasheet lists a sixty-four-core server for on-prem EDR.<br>Let me show you what this looks like to a buyer.") +
go_web(6) + web(6, "30 s") + web(7, "25 s") + web(8, "15 s") + '</section>')

P.append('<section class="page">' + web(9, "35 s") + web(10, "25 s") + web(11, "30 s", " <b>Slow down here. This is the most important fair moment in the talk.</b>") + go_deck() +
deck("Slide 5", "Ladder, click", "20 s", "Click once: the other ladders fade and our tier table fades in.",
"<i>[click]</i> So, for their customers, the next step is a switch. For ours, it's often a project. My guess, and it's a guess, is that this is a big part of why our customers renew the base and stop there.") +
'<h3 class="sub">C · What we say about ourselves (slide 6)</h3>' +
deck("Slide 6", "Audit", "10 s", "Show the slide before the stamps land.", "Then I looked at what we say about ourselves. Here's the section on the homepage.") +
go_web(12) + web(12, "25 s") + web(13, "20 s") + '</section>')

P.append('<section class="page">' + go_deck() +
deck("Slide 6", "Audit, stamps, click", "50 s", "Let the stamps land one by one; a few words per stamp. Then click for the “missing” cards.",
"So I tested each claim. Cloud and on-prem: partly true; they're two separate stacks. Patented AI: built, but no measured result. The malware lab: real, and honestly our best India asset. Support: no published response time. Unified platform: no platform name, and eight separate trial forms. Thirty years: true, but nobody buys on it. And a thousand-plus experts: our own annual report says nine hundred and fifty-six people, in the whole company. That one we should fix first.<br><i>[click]</i> What's missing matters more. Nothing a buyer could hand to an auditor. No rupee price. Nothing about where our data lives.") +
'<h3 class="sub">D · The fair test, row by row (slide 7)</h3>' +
deck("Slide 7", "The test", "40 s", "Let the grid fill row by row. Point at the verdict column.",
"Before I call anything a gap, I check whether the competitors actually do it, for an Indian buyer. If nobody does it, it isn't a gap. It's an opening.<br>This grid is the result. Let me take you through the rows live, the same way each time: CrowdStrike, then Trend, then us. First: can I try it?") +
go_web(14) + web(14, "20 s") + web(15, "15 s") + web(16, "25 s") + '</section>')

P.append('<section class="page">' + web(17, "20 s") + web(18, "25 s") + web(19, "25 s") + web(20, "15 s") + web(21, "25 s") + '</section>')

P.append('<section class="page">' + web(22, "20 s") + web(23, "30 s", " Scroll slowly from the highlighted line down to the table.") + web(24, "25 s") + go_deck() +
deck("Slide 7", "The test, recap and click", "25 s", "Point at each row's verdict as you say it. Then click once to show the two trial forms.",
"So, back to the grid. Seeing, trying, a managed tier, and India hosting: they're ahead, and we catch up. A public rupee price, and a report the auditor will accept: nobody has those. That's where we can lead.<br><i>[click]</i> And the trials, side by side. Two forms. The difference is the promise.") + '</section>')

# PART 3
P.append('<section class="page"><div class="act"><span>Part 3</span> · The problem and the fix · deck only · ~5 min</div>' +
deck("Slide 8", "The problem", "40 s", "Dark slide. Let the lines fade in. Pause before you speak, and after the question.",
"So here's the problem. CrowdStrike and Trend win the first look: easy to see, easy to try, a managed tier you can understand.<br>But neither of them gives an Indian company a public rupee price, or a report its auditor will accept.<br>We're behind on the first part. We haven't claimed the second, and we're the company best placed to own it.<br>So: how might we make Seqrite the endpoint platform an Indian firm can see, try, price and prove, in its first week?",
"Two seconds of silence after the question.") +
deck("Slide 9", "Recommendation", "75 s", "Point at “Already built”, the four steps, the hybrid strip, the two boxes and “Not doing”. Then click for the Evidence Pack.",
"Here's what I'd do. One named platform, four steps: Protect, Detect, Respond, Managed. Each one is a licence switch on what we've already built, the Universal Agent card you saw on the cloud page, and the one console.<br>On-prem customers don't have to move. The XDR Connector becomes the official in-between step.<br>The work splits in two. Where they're ahead, we catch up: a name, a visible ladder, one thirty-day trial with no card, a managed tier with a price, and saying where our data lives. Where nobody is, we lead: rupee prices, and a Compliance Evidence Pack from Detect upwards.<br>And just as important, what we won't do: chase big Gartner-led deals, rebuild on-prem, or undercut our partners on price.<br><i>[click]</i> This is the idea inside our own XDR console: a CERT-In report drafted inside the six-hour window, logs kept in India, and a DPDP safeguards map. Most of this is packaging. The Evidence Pack is the one real new build.") +
deck("Slide 10", "Go-to-market", "60 s", "Follow the red line left to right with the cursor.",
"How we'd take it to market, left to right.<br>Find: companies of fifty to a thousand people, in regulated sectors, with no security team. We find them where the deadline is: DPDP from May 2027, CERT-In audits, their auditors, and our own India Cyber Threat Report.<br>Land: a rupee price and a thirty-day trial, with something useful inside a day: the first detection, and a compliance score.<br>Expand on triggers, not on the calendar: a first detection, an audit date, an incident, a renewal.<br>Manage: our partners deliver Seqrite Managed through the MSSP portal we already have, billed monthly.<br>Renew: we track how many customers are on two or more steps. That's our version of CrowdStrike's six-plus modules.") + '</section>')

P.append('<section class="page">' +
deck("Slide 11", "Plan", "60 s", "Point at the three phases, then the headline number, then “Risks to watch”.",
"And the ninety-day plan.<br>First thirty days, I'd check what I couldn't see from outside: where our cloud data lives and for how long, our real attach rate, whether XDR can already export a CERT-In report, and whether the channel is fine with a public price.<br>Days thirty to sixty: package it. Name the platform, publish the ladder and the prices, one trial.<br>Days sixty to ninety: the Evidence Pack with ten customers, and Seqrite Managed with five partners.<br>The number I'd watch most is the share of customers on two or more steps. And the risks: partners pushing back on public prices, not enough partners ready to run Managed, and buyers who still buy on a partner's quote rather than a web price.") +
deck("Slide 12", "Close", "25 s", "Dark slide. Let the lines draw. Say it slowly. Don't say thank you yet.",
"To sum up. CrowdStrike and Trend win the first look today, and we can catch up with packaging we mostly already own. And we can lead on the one thing neither of them gives an Indian buyer: a rupee price, and proof the auditor accepts.<br>Catch up on the first look. Lead on the proof.") +
'<div class="act"><span>Part 4</span> · How I’d redesign it · ~4½ min</div>' +
'<div class="box r"><b>Bridge (still on slide 12):</b> “Before questions, one more thing. I wanted to see what this would actually look like for a buyer. So I redesigned our website around it, in our own design. But first, one page from our current site.”</div>' +
go_web(25) + web(25, "30 s") +
'<div class="sw">→ <span class="k">⌃Tab</span> once more: <b>Tab 26, our redesign.</b> It opens on the home page.</div>' + '</section>')

P.append('<section class="page">' +
new("Home, top", "40 s", "Pause on the hero for three seconds, silent. Then point at the headline, the two buttons, the three small facts under them, and “Start free trial” in the header.",
"Same company. Same colours, same logo. Imagine you're that IT head, and you land here.<br>In five seconds you know three things. It's for you: companies that don't have a security team. <i>(point at the facts)</i> You can see the price: from one thousand nine hundred and ninety-nine rupees a device. And you can start today, with no card.<br><i>(point at the header)</i> Start free trial is in the header now, on every page. Contact sales is still there. It's just not the only door.",
"“Contact Sales” as the only door (Tab 3); no price; no starting point.") +
new("Home, “Which of these sounds like you?”", "25 s", "Scroll down one section. Hover over the three cards.",
"Instead of thirteen products in a list, one question. Which of these sounds like you? No one is watching for attacks. An audit is coming. Or your antivirus missed something.<br>You pick your situation, and it takes you to the right page. You don't need to know what XDR means.",
"the 13-product list (Tab 5) and the wheel (Tab 4).") +
new("Home, the four steps", "30 s", "Scroll to the four coloured cards. Run the cursor left to right; point at the price on each. Then the “Already on Seqrite?” strip.",
"And this is the ladder. Four steps, one agent, a price on every step: Protect, Detect, Respond, Managed.<br>And for our on-prem customers, <i>(point at the strip)</i> keep your server and add the cloud on top. That's the Universal Agent card from the cloud page, now on the homepage, where a buyer will actually see it.",
"five “Enquire” buttons (Tab 10); the hidden Universal Agent (Tab 11).") +
new("Home, the Evidence Pack band", "30 s", "Scroll to the dark band. Point at the white card: “Draft ready · 4 h 12 m left”, “Where logs are stored: India”, “Export PDF”.",
"This is the part nobody else has. When the auditor asks, you send one export. A CERT-In report already drafted, with the clock showing how much time you have. Where your logs are. How long they're kept. One button.<br>This replaces “What sets us apart”. Instead of telling people we're different, we give them something they can hand to their auditor.",
"seven claims with nothing about the audit (Tab 12); no word on where data lives (Tab 24).") +
new("Pricing page", "30 s", "Click <b>Pricing</b> in the menu. Point at the four prices. Click <b>Monthly</b>, then <b>Yearly</b>. Point at the two boxes under the plans.",
"Pricing. In rupees, on the page, yearly or monthly. <i>(toggle)</i><br>And here: up to a hundred devices, you can buy online. Above that, a partner handles it. So partners keep the bigger deals, and the small buyer doesn't get stuck at Enquire.",
"no public price (Tabs 10, 18). Answers the channel question before it's asked.") + '</section>')

P.append('<section class="page">' +
new("CERT-In &amp; DPDP page, the readiness check", "40 s", "Click <b>CERT-In &amp; DPDP</b> in the menu. Point at the four numbers at the top. Scroll to the 2-minute check and answer live: <b>Yes, No, No, Yes, No, No</b>. Let the score appear.",
"This page puts the rules in plain numbers. Six hours to report an incident. A hundred and eighty days of logs, kept in India. A year for DPDP.<br>And this <i>(scroll)</i> is a two-minute check. Let me answer it the way a typical mid-sized company would. <i>(click through)</i><br>Two out of six. And it tells you what to do first, and which step fits. A buyer who came in worried leaves with a next step.",
"DPDP as a banner, not a tool (Tab 24).") +
new("Free trial page", "25 s", "Click <b>Start free trial</b> in the header. Point at the four fields, then the day 0 to day 30 timeline on the right.",
"And the trial. Four fields. And on the right, exactly what happens: day zero, your console. Day one, you install. By day seven, your compliance score.<br>Remember our form that only promised someone would contact you? Same form. Now with a promise.",
"the form with no promise (Tab 16), next to CrowdStrike's (Tab 14).") +
new("Seqrite Managed page", "25 s", "Click <b>Seqrite Managed</b>. Scroll to the three response times, then the four-step incident flow.",
"And the managed service, which today says contact our expert. Now it tells you what you get: we start on a critical alert within thirty minutes, we call you within two hours, and you have the CERT-In draft within four.",
"“Contact Our Expert” (Tab 21), next to Falcon Complete (Tab 19).") +
new("Back to Home", "20 s", "Click the Seqrite logo. Stop on the hero.",
"So that's it. Same company, same products, mostly the same technology. What changes is that a buyer can see it, try it, price it and prove it, in their first week.<br>Thank you. I'm happy to take questions.") +
'''<div class="box dark"><b>If they ask “are these real prices?”</b><br>“No, they're my proposal. I started from the one public price we have, twenty-four ninety-nine on AWS, which you saw, and kept Detect well under CrowdStrike's EDR tier. The response times are my proposal too. Our current MDR datasheet says six hours, so thirty minutes would need the analyst capacity to back it.” <span style="opacity:.7">(Reasoning: concept/COPY.md)</span></div>
<div class="box"><b>If a live page has changed on the day</b><br>Say “this has changed since I captured it” and move on. Slides 3, 4, 5 and 7 already carry the 27 November screenshots as backup.</div>
</section>''')

# tab map page
trs = "".join(f'<tr><td class="tn">{s["n"]}</td><td><span class="sc {dict(CrowdStrike="cs",**{"Trend Micro":"tm"},Seqrite="sq").get(s["site"],"rd")}">{s["site"]}</span></td><td>{s["page"]}</td><td class="small">{s["where"]}{(" · ⌘F “"+html.escape(s["find"])+"”") if s["find"] else ""}</td><td class="small">{ {1:"4",2:"4",3:"4",4:"4",5:"4",6:"5",7:"5",8:"5",9:"5",10:"5",11:"5",12:"6",13:"6",14:"7 · Try",15:"7 · Try",16:"7 · Try",17:"7 · Price",18:"7 · Price",19:"7 · Managed",20:"7 · Managed",21:"7 · Managed",22:"7 · Hosting",23:"7 · Hosting",24:"7 · Hosting",25:"after 12",26:"after 12"}[s["n"]] }</td></tr>' for s in W)
P.append(f'''<section class="page"><div class="eb">One-page map</div><h2>All {len(W)} tabs, in order</h2><p class="lead">Print this page and keep it next to your laptop.</p>
<table class="map"><tr><th>Tab</th><th>Site</th><th>Page</th><th>Set-up position</th><th>Slide</th></tr>{trs}</table>
<h3>Timing</h3><table><tr><th>Part</th><th>What</th><th>Time</th></tr>
<tr><td>1</td><td>Slides 1–3</td><td>~2½ min</td></tr><tr><td>2</td><td>Slides 4–7 with 24 live tabs</td><td>~13 min</td></tr><tr><td>3</td><td>Slides 8–12</td><td>~5 min</td></tr><tr><td>4</td><td>SOHO page + redesign walk-through</td><td>~4½ min</td></tr><tr><td></td><td><b>Total</b></td><td><b>~25 min</b></td></tr></table>
<p class="small">If you're asked to keep it shorter, drop tabs 2, 7, 8, 13, 17, 20 and 22 first (each is a supporting point the slide already makes). That saves about 2½ minutes.</p></section>''')

CSS = '''@page{size:A4;margin:13mm}
:root{--red:#DA343A;--deep:#941A1D;--ink:#231F20;--g:#5A5A5A;--g2:#6D6E70;--p:#F4F4F4;--line:#E4E4E4}
*{box-sizing:border-box}body{margin:0;font-family:Poppins,system-ui,sans-serif;color:var(--ink);font-size:9.6pt;line-height:1.48}
h1{font-size:28pt;line-height:1.1;margin:0 0 8px}h2{font-size:16pt;margin:0 0 4px}h3{font-size:11pt;margin:12px 0 6px}h3.sub{color:var(--red);margin:10px 0 4px}
p{margin:0 0 6px}.page{page-break-after:always}.page:last-child{page-break-after:auto}
.eb{font-weight:600;font-size:8pt;letter-spacing:.16em;color:var(--red);text-transform:uppercase;display:flex;align-items:center;gap:8px;margin-bottom:5px}.eb:before{content:"";width:8px;height:8px;background:var(--red)}
.lead{font-size:10.5pt;color:var(--g);margin-bottom:10px}
.cover{height:268mm;display:flex;flex-direction:column;justify-content:space-between;background:linear-gradient(135deg,#231F20 0%,#231F20 55%,#941A1D 100%);color:#fff;margin:-13mm;padding:24mm 20mm}
.cover .eb{color:#FF8A8E}.cover .eb:before{background:#FF8A8E}.chip{color:#fff;border-radius:6px;padding:4px 10px;font-size:9pt}
table{width:100%;border-collapse:collapse;margin:6px 0;font-size:9pt}th{background:var(--ink);color:#fff;text-align:left;padding:5px 7px;font-weight:600}td{padding:4px 7px;border-bottom:1px solid var(--line);vertical-align:top}
.box{background:var(--p);border-radius:9px;padding:9px 11px;margin:7px 0}.box.r{background:#FDECEC;border-left:4px solid var(--red)}.box.dark{background:var(--ink);color:#fff}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:9px}.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:7px}.grid4 .box{font-size:8.6pt}
.cue{border:1px solid var(--line);border-radius:9px;margin:6px 0;overflow:hidden;break-inside:avoid}
.cue .hd{display:flex;align-items:center;gap:8px;padding:5px 10px;font-weight:600;font-size:9.2pt;color:#fff}
.cue.deck .hd{background:#3a3536}.cue.web.cs .hd{background:#231F20}.cue.web.tm .hd{background:#B8242A}.cue.web.sq .hd{background:#DA343A}.cue.new .hd{background:#2E8540}
.cue .hd .t{margin-left:auto;font-weight:500;font-size:8.3pt;opacity:.85}
.tab{background:#fff;color:var(--ink);border-radius:4px;padding:0 6px;font-size:8pt;font-weight:700}
.cue .bd{padding:7px 10px}.url{font-size:8pt;color:var(--g2);margin-bottom:2px;word-break:break-all}.pos{font-size:8.6pt;color:#1F4E86;background:#EEF3F9;border-radius:5px;padding:3px 7px;margin-bottom:5px}
.do{font-size:8.8pt;color:var(--g);margin-bottom:5px}.do b{color:var(--ink)}
.say{font-size:9.6pt;line-height:1.55;border-left:3px solid var(--red);padding-left:9px;margin:3px 0}.say i{color:var(--g2);font-style:normal;font-size:8.4pt}
.pt{font-size:8.5pt;color:var(--deep);font-weight:600;margin-top:4px}
.sw{background:#EEF3F9;border-radius:7px;padding:5px 10px;font-size:8.8pt;margin:6px 0;color:#1F4E86}.sw.back{background:#F4F4F4;color:var(--ink)}
.k{display:inline-block;border:1px solid #bbb;border-bottom-width:2px;border-radius:4px;padding:0 5px;font-size:8.3pt;font-weight:600;background:#fff;color:var(--ink)}
ul{margin:3px 0 7px 16px;padding:0}li{margin-bottom:3px}.small{font-size:8.3pt;color:var(--g2)}
.act{background:var(--p);border-radius:8px;padding:6px 10px;margin:4px 0 6px;font-weight:600;font-size:10.5pt}.act span{color:var(--red)}
.map td{font-size:8.5pt;padding:3px 6px}.tn{font-weight:700;color:var(--red)}.sc{color:#fff;font-size:7.5pt;font-weight:700;padding:1px 6px;border-radius:4px;white-space:nowrap}.sc.cs{background:#231F20}.sc.tm{background:#B8242A}.sc.sq{background:#DA343A}.sc.rd{background:#2E8540}'''

out = os.path.join(PRES, "_guide", "run_of_show_v2.html")
open(out, "w").write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Run of Show v2</title><link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>{"".join(P)}</body></html>')
print(len(W), "tabs; wrote", out)
