# CrowdStrike Falcon: endpoint pricing, licensing and bundling (as of 7 Dec 2026)

Register: `research/pricing/sources_crowdstrike.csv` (IDs CS-001…CS-107). Local evidence: `research/pricing/evidence/crowdstrike/` (files prefixed with register ID; Wayback captures in `evidence/crowdstrike/wayback/`). Builds on `research/03_crowdstrike.md` and the deep-dive notes; it does not repeat them.
Confidence: H = primary source, or two independent secondaries that agree; M = one credible secondary; L = forum post, anecdote or aggregator. Any calculation is labelled **[calc]**. Anything not stated by a source is labelled **our inference**.

---

## A. Inventory and naming: every current SKU, renamed or retired names, and what each name signals

### Takeaway
In Dec 2026 the public ladder has four rungs: **Falcon Go → Pro → Enterprise → Complete (MDR)**. **Falcon Flex** is the sales-led wrapper that holds every other module. **Falcon Elite** was removed from the pricing page in Dec 2024 but still survives as an add-on reference in the FAQ and in reseller SKUs. Names have moved from product codenames (Prevent/Insight/OverWatch/Falcon X) to outcome tiers (Go/Pro/Enterprise) and outcome labels ("Next-Gen", "Agentic").

### Cited Findings
- **Current self-serve tiers (pricing page, captured 7 Dec 2026):** Falcon Go ("Security Essentials"), Falcon Pro ("Enhanced Protection"), Falcon Enterprise ("Advanced Protection") and Falcon Complete ("Fully Managed Protection"). Flex sits below them: "Access the entire CrowdStrike product portfolio. Swap modules annually. Deploy and pay for what you need." — [CrowdStrike pricing](https://www.crowdstrike.com/en-us/pricing/) (CS-001, H)
- **Falcon Elite** has no rung any more. The FAQ still says "Express Support is also available as an add-on for Falcon Elite and Falcon Complete MDR". The old Elite URL now redirects to /pricing — [pricing FAQ](https://www.crowdstrike.com/en-us/pricing/) (CS-001g); the Wayback CDX shows the Elite page returning 200 in 2022–Jan 2024 and 301 by 13 Mar 2025 — [Wayback Elite 2024](https://web.archive.org/web/20240111180417/https://www.crowdstrike.com/products/bundles/falcon-elite/) (CS-008, H). A tracker dates the removal to Dec 2024: "Crowdstrike Removes Falcon Elite Plan from Pricing Page, Enhancing Falcon Go and Pro Plans with New Features" — [PricingSaaS/Pulse](https://pricingsaas.com/companies/crowdstrike/diffs/2026W42) (CS-095, M)
- **Elite contents (2023):** "Get everything in Enterprise, plus: IT Hygiene [Falcon Discover] … Identity protection" — [Wayback Dec 2023](https://web.archive.org/web/20231202214923/https://www.crowdstrike.com/products/) (CS-005, H)
- **The 2022 ladder used product codenames:** Falcon Prevent (NGAV), **Falcon X** (threat intelligence), Device Control, Firewall Management, **Falcon Insight** (EDR), **Falcon OverWatch** (threat hunting), **Falcon Discover** (IT hygiene), Falcon Identity Protection. Each was marked "Available with Falcon Enterprise and Falcon Elite" or "Available with Falcon Elite" — [Wayback Mar 2022](https://web.archive.org/web/20220314023245/https://www.crowdstrike.com/products/) (CS-003, H)
- **Rename trail visible in Wayback** (H unless noted):
  - Falcon X became **Falcon Intelligence**. By 2023 the trial text reads "Falcon Prevent, Falcon Device Control, Falcon Intelligence" (CS-009).
  - Falcon Insight became **Falcon Insight XDR** by Dec 2023 (CS-005).
  - OverWatch became **Falcon Adversary OverWatch** by May 2024 (CS-006).
  - Falcon Complete became "Falcon Complete Next-Gen MDR" and then **Falcon Complete** again. The "Next-Gen MDR" label was dropped on 11 Oct 2026 (CS-095, M). The UK G-Cloud 15 document dated Jan 2026 still uses "Falcon Complete Next-Gen MDR" (CS-030, H).
- **Falcon Go launch:** the Falcon Go page was live by 28 Sep 2022 at "$59.99/yr" — [Wayback Falcon Go](https://web.archive.org/web/20220928161939/https://www.crowdstrike.com/products/bundles/falcon-go/) (CS-007, H)
- **Adjacent modules sold on the same sensor and licence (2026):**
  - Next-Gen Identity Security: Identity Threat Detection, Identity Threat Protection, Falcon Privileged Access, ISPM, Non-Human Identities, FalconID MFA — [identity pricing](https://www.crowdstrike.com/en-us/platform/next-gen-identity-security/pricing/) (CS-074, H)
  - Charlotte Agentic SOAR, in Essentials and full editions — (CS-070, H)
  - Next-Gen SIEM; Cloud Security; Falcon Shield (SaaS); Exposure Management; Data Protection; AIDR/Falcon Guardian; Seraphic browser — see the deep-dive notes and [CS-025 SEC 8-K](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000029/crwd-20260826xex991.htm). AIDR "is another module and it is priced separately … still using the same agent" — [Q2 FY27 call](https://www.fool.com/earnings/call-transcripts/2026/08/31/crowdstrike-crwd-q2-2027-earnings-call-transcript/) (CS-098, H)
- **Names that appear only in government, reseller or marketplace catalogues:**
  - "Falcon Endpoint Protection Pro/Elite **Flexible Bundles**" and "Falcon Complete with Threat Graph Standard" appear in CDW listings (CS-050, L; snippet only, because CDW blocked automated access).
  - "Falcon Endpoint Protection Premium" (a bundle of six modules including Insight) appears in an AWS listing snippet and on G2 (search snippet, L).
  - "Endpoint Protection (Per Unit of the Complete Platform)" appears in the Carahsoft AWS private offer (CS-081, M).
  - "Falcon IR Retainer" and "Falcon Express/Essential Support" appear on the DoD ESI BPA (CS-032, H).
  - "Falcon Cloud & Container Security Complete Upgrade", "Falcon for Managed Container Reserved Complete Upgrade" and "Falcon Complete NG-SIEM Upgrade" appear on UK G-Cloud 15 (CS-030, H).
  - Support tiers on G-Cloud are named **Express / Essential / Elite** (CS-030).

### Inferences
- **What each name signals (our inference):**
  - Go: a self-serve SMB buyer (≤100 devices, no SOC).
  - Pro: an SMB or mid-market IT generalist who wants AV plus host firewall.
  - Enterprise: an organisation with a security analyst who needs EDR.
  - Complete: an organisation without a SOC that buys the outcome plus a warranty.
  - Flex: a CISO-level consolidation buyer.
  - Removing Elite (identity plus IT hygiene) from the public ladder pushes those modules into Flex, where they are priced in negotiation rather than anchored publicly.
- "Flexible Bundles" is the reseller-side name for the "Included / Elective component" structure shown on the 2022 page (CS-003). The 2022 page labelled components "Elective Component", so bundles were configurable even before Flex.

### Gaps
- No primary CrowdStrike notice dates the Spotlight/Discover → "Exposure Management" / "Falcon for IT" consolidation. Searched: crowdstrike.com, Wayback, web search. Falcon Discover still appears as a product line on the 2026 DoD ESI BPA (CS-032).
- Full SKU part numbers (e.g. the CS.PREVENT-style codes on GSA) are not public. Searched: GSA Advantage (blocked, CS-040), Carahsoft (CS-033 miss), CDW (blocked).

---

## B. Contents: feature-by-tier matrix, what is held back, cheapest path to EDR and MDR, retention, support and API

### Takeaway
EDR (Insight XDR) and human threat hunting (OverWatch) are held back to **Enterprise** ($184.99). Identity, IT hygiene and SIEM sit outside all three self-serve tiers. MDR is sales-only. The cheapest path to EDR is Enterprise list $184.99/device/yr ($92.49 with the year-one promo). The cheapest *published* MDR path is ~$325/endpoint/yr with a 299-endpoint minimum (AWS Smart Business) or £240/endpoint/yr for 50 endpoints on a 2-year term (UK G-Cloud).

### Cited Findings
**Tier matrix (pricing page Dec 2026, CS-001; inclusion read from which rows carry a description in the rendered page, so inclusion is partly our inference; the Dec 2023 and May 2024 snapshots confirm it, CS-005/CS-006):**

| Capability | Go | Pro | Enterprise | Complete | (Elite, retired Dec 2024) |
|---|---|---|---|---|---|
| NGAV (Prevent) | ✓ | ✓ | ✓ | ✓ | ✓ |
| Device Control (USB/SD/Thunderbolt) | ✓ | ✓ | ✓ | ✓ | ✓ |
| Mobile Device Protection (iOS/Android) | ✓ | ✓ | ✓ | ✓ | – |
| Firewall Management | ✗ | ✓ | ✓ | ✓ | ✓ |
| Integrated threat intel | ✗ | ✓ (2023–24 pages: "Falcon Pro includes integrated intelligence") | ✓ | ✓ | ✓ |
| EDR/XDR (Insight XDR) | ✗ | ✗ | ✓ | ✓ (managed) | ✓ |
| Threat hunting (OverWatch) | ✗ | ✗ | ✓ | ✓ | ✓ |
| Identity Protection | ✗ | ✗ | ✗ | add-on ("Next-Gen Identity Security") | ✓ |
| IT Hygiene (Discover) | ✗ | ✗ | ✗ | – | ✓ |
| Next-Gen SIEM | ✗ | ✗ | free 10 GB/day 3rd-party ingest via Insight (CS-097) | add-on | – |
| Express Support | incl. | incl. | incl. | add-on | add-on |
| 24/7 MDR plus Breach Prevention Warranty | ✗ | ✗ | ✗ | ✓ (up to $1M with EDR; $2M with EDR plus Identity Threat Protection, CS-099) | ✗ |

- **Go and Pro in 2022–23:** Pro was "NGAV and integrated threat intelligence and immediate response". Enterprise was "Unified NGAV, EDR, managed threat hunting and integrated threat intelligence" (CS-003, H).
- **Free trial:** in 2023–24 the trial was a full Falcon Pro subscription ("Falcon Prevent, Falcon Device Control, Falcon Intelligence, and Falcon Firewall Management") (CS-009, H). In 2026 it is 15 days of Prevent, Device Control and Express Support, with "Try out more modules at no extra cost" (CS-001g, H). The trial was narrowed from Pro features to Go features.
- **Support:** "Falcon Go, Pro, and Enterprise include Express Support … extended coverage hours and direct access to technical account managers" (CS-001g, H). In sales-led deals support is a % uplift (UK G-Cloud): **Express 12% of annual subscription (max £12,000; <2,500 employees); Essential 12% (min £12,000; >2,500 employees); Elite 25% (min £120,000, includes TAM)** (CS-030, H). On the NC state contract, maintenance and support are 12% of the net application total (CS-031, M).
- **Retention:** UK G-Cloud MDR pricing "is based upon a 7-day retention period (unless otherwise stated)" (CS-030, H). The free NG-SIEM tier also has 7-day retention, per the search summary of the CrowdStrike datasheet (CS-097, M). A Vendr-sourced anecdote says moving retention from 30 to 90 days raised cost 10% (CS-090, L).
- **Platforms covered by one sensor:** Windows/Server (back to 2008 R2 SP1 and legacy 2003 variants), macOS, Linux, ChromeOS (agentless, via Google telemetry), iOS 16+ and Android 9+. Identity needs the sensor on domain controllers — [FAQ](https://www.crowdstrike.com/en-us/products/faq/) (CS-060, H)
- **Cheapest MDR:** AWS Smart Business "CrowdStrike Falcon Complete MDR $325.36 … 299 endpoint minimum order required" (CS-083, M; the unit is not stated). G-Cloud: £240 per endpoint per annum based on "a 2-year term with an order of 50 endpoints" (CS-030, H).

### Inferences
- What is held back maps to who pays. EDR and hunting go only to buyers who have analysts or will pay for Complete. Identity and IT hygiene, the Elite components, became Flex or Complete add-ons once Elite was removed. **Our inference:** this keeps the public price anchor low (≤$185) while the high-ARPU modules are negotiated.
- The narrowing of the trial (Pro to Go features) and the 2026 monthly billing both point to a self-serve funnel optimised for small-device conversion.

### Gaps
- Default EDR telemetry retention per tier (e.g. 7/15/30/90 days) is not published. Searched: pricing page, FAQ, Insight XDR page, G-Cloud. Only the 7-day assumption in CS-030 was found.
- API access per tier (OAuth2 API, Event Streams, Falcon Data Replicator) is not public. Aggregator claims of FDR at "10–20% of base licence" are L (CS-090).

---

## C. Licensing mechanics: unit, counting, minimums, term, true-up, Flex and MSP

### Takeaway
The core metric is **per device (endpoint) per year, paid upfront**. Monthly billing was added in early 2026. Identity is **per active identity** (authenticated in the last 90 days). SIEM is **per GB/day** or per MB on PAYG. Cloud is per host-hour, node-hour or pod. MDR has minimums of 50–300 endpoints depending on channel. Overage must be cured by buying **co-terminous** licences. Renewal is automatic at the **then-standard price**. Flex is a pre-negotiated multi-year commitment drawn down across any module, with swap rights. Unused balance and expiry terms are not public.

### Cited Findings
- **Online terms:** "If Customer exceeds the license metric quantities … Customer agrees to purchase additional co-terminous licenses to cover such overages." Orders auto-renew, with reminder emails at 60 and 30 days for terms of 12 months or more. Renewal fees use "CrowdStrike's then-standard price for the renewing subscription". If offerings "have been renamed, upgraded or replaced … CrowdStrike may modify Customer's Order to include those new Offering(s), and charge … then-standard prices". There is a 30-day full refund, except on month-to-month terms — [Online Order Terms](https://www.crowdstrike.com/en-us/legal/online-order-terms/) (CS-075, H)
- **Minimums and caps:**
  - 2022: bundle pricing "for 5–250 endpoints" (CS-003).
  - 2023: "minimum purchase of 5 devices … up to a maximum of 100 devices for … Falcon Go and Falcon Pro" (CS-004).
  - Dec 2023: all bundles have a 5-device minimum; only Go is capped at 100 (CS-005).
  - May 2024 onward: the 5-device minimum disappears and only the Go cap of 100 remains (CS-006, CS-001).
  - MDR minimums: 299 endpoints on AWS Smart Business (CS-083); 300 on the NC contract (CS-031); 50 endpoints on G-Cloud, with a "minimum order of 299" for Endpoint Protection and Cloud (CS-030).
- **Identity unit:** "Licensed per active identity … accounts that have authenticated in the last 90 days. Includes human and service accounts. Hybrid identities … counted only once" (CS-074, H).
- **Containers, VMs and nodes:** G-Cloud prices Cloud & Container Complete per node (£367), Cloud Security Complete per VM (£145) and managed containers per pod/container (£76) (CS-030, H). AWS PAYG charges $0.023/hr per cloud host (EC2, WorkSpaces), $0.054/hr per worker node and $0.01/hr per Fargate instance (CS-086, H).
- **SIEM:** PAYG at $0.00595/MB of non-Falcon data with 13-month retention (CS-086, H). On G-Cloud, the Complete NG-SIEM upgrade is £1,900 per GB/day per year (CS-030, H). Insight XDR customers get 10 GB/day free (CS-097, H).
- **Charlotte AI:** "Flexible, credit-based pricing". It is "available standalone or included in … Next-Gen SIEM. Credit allotment for Falcon Next-Gen SIEM customers is based on data ingestion." SOAR executions are subject to fair use (CS-070, H).
- **Falcon Flex mechanics (all CS-010/011/012p, H):**
  - "pre-negotiated commitment that can be drawn down over time"
  - "Get larger discounts for larger pre-negotiated commitments … multi-year commitments"
  - "The commitment balance can be used to … expand access to additional CrowdStrike offerings … including newly released modules and services"
  - "swap one module for another during their agreement"
  - "Plan long-term investment by locking in renewal rates"
  - "draw down your balance at any time"
  - "Incident Response and other professional services may require separate agreement"
  - US Government variant: "mission-driven activation rather than fixed entitlements"
- **Flex in management's words:** "The more they commit, the bigger the discounts … within five months … they can consume that flex license" (Kurtz, Q1 FY26, CS-100, H). "When a customer burns through all of their flex, they're gonna come back to us and say … We wanna reflex", and that is where new ARR appears (Podbere, Q1 FY26, CS-100, H). The analyst's question in that exchange used the phrase "contracted credits", but management did not define credit expiry.
- **Flex for Services (2026):** extends Flex to the services portfolio and adds a "Zero Dollar Flex Fund" entry point for first-time customers — [CRWD release](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-launches-flex-services-bringing-flexible) (CS-084, M; search snippet only, local copy blocked with a 403).
- **Hyperscaler procurement:** "customers can use [Azure consumption commitments] for Falcon purchases" after CrowdStrike opened on the Microsoft Marketplace in early 2026 (CS-093). AWS Marketplace TCV was ~$1.5B in FY26 (CS-087, H). The AWS listings are private-offer or custom (CS-080, CS-082, H).
- **MSSP:** the MSSP business went "from a sub-$100 million … to more than $1.3 billion" (CS-104, M). The partner programmes (CPSP, Falcon Complete for Service Providers) are in the deep-dive notes.

**Licensing structure diagram**

```mermaid
flowchart TB
  S["One Falcon sensor + one cloud console<br/>(every rung = licence switch, no redeploy)"]
  subgraph SelfServe["Self-serve web store (USD, per device; annual upfront or monthly since early 2026)"]
    G["Falcon Go $59.99/yr | $7.99/mo<br/>NGAV + Device Ctrl + Mobile + Express<br/>MAX 100 devices"]
    P["Falcon Pro $99.99/yr | $14.99/mo<br/>+ Firewall Mgmt (+ intel)"]
    E["Falcon Enterprise $184.99/yr | $19.99/mo<br/>+ Insight XDR EDR + OverWatch hunting<br/>+ 10 GB/day free 3rd-party SIEM ingest"]
    G --> P --> E
  end
  subgraph Sales["Sales-led / partner / marketplace / government"]
    C["Falcon Complete MDR - contact sales<br/>~£240 (G-Cloud, 50 ep, 2-yr) | $325 (AWS SMB, 299 min) | $394/unit (Carahsoft AWS)<br/>Warranty up to $1M (EDR) / $2M (+Identity)"]
    F["Falcon Flex - pre-negotiated multi-year commitment<br/>draw down across ~30 modules; swap; new releases;<br/>bigger commit = bigger discount; Reflex when exhausted"]
    M["Metered add-ons inside Flex or standalone:<br/>Identity (per active identity, 90 days) | NG-SIEM (GB/day; $0.00595/MB PAYG)<br/>Charlotte Agentic SOAR (credits) | Cloud (host-hr / node / pod)<br/>Exposure Mgmt, Data Protection, Falcon Shield, AIDR (separately priced)"]
    SUP["Support uplift: Express 12% (max £12k) | Essential 12% (min £12k) | Elite 25% (min £120k)"]
  end
  S --> G
  E --> C
  E --> F
  F --> M
  C --> M
  F -.services.-> FS["Flex for Services (2026) + Zero Dollar Flex Fund"]
  S -.channel.-> MSSP["MSSP / CPSP / Falcon Complete for Service Providers"]
```

### Inferences
- "Swap modules annually" (pricing page) combined with "draw down any time" (Flex page) suggests module entitlement re-plans on an annual cadence within a multi-year dollar commitment. **Our inference**; the contract text is not public.
- The renaming clause in CS-075 lets CrowdStrike move a renewing customer onto a renamed SKU at the new standard price. It is a contractual route to price increases at renewal.

### Gaps
- Whether unused Flex balance expires, rolls over or is forfeited at term end is **not public**. Searched: Flex page, 2024 and 2026 datasheets, US Gov datasheet, earnings Q2 FY25–Q2 FY27, CRN Asia.
- The formal Flex trial ("try before you buy" period) is **not public**. Same channels searched.
- VDI/non-persistent counting rules are **not public**. Searched: FAQ, pricing page, terms.
- Falcon for MSSPs PAYG rates are **not public**. Searched: CrowdStrike partner pages via the baseline, Pax8 (no listing found by web search).

---

## D. Price: list, marketplace, government, reseller, street, MDR, Charlotte AI, India; 50/250/1,000-device costs

### Takeaway
Self-serve list prices are fully public and have been flat since 2023: **$59.99 / $99.99 / $184.99 per device per year**. Monthly is $7.99/$14.99/$19.99, a 30–80% premium. A recurring 50%-off year-one promo runs. MDR clusters around **$310–395 per endpoint per year at list** across three independent public sources. Statewide public-sector contracts and street deals go far below list. Charlotte AI and Flex have no public price.

### Cited Findings
- **List (Dec 2026):** Go $59.99/yr or $7.99/mo; Pro $99.99 or $14.99; Enterprise $184.99 or $19.99. Promo of 50% off the first year, 23 Nov–7 Dec 2026, new customers, annual only, Go limited to 100 devices (CS-001…001e, H).
- **Monthly premium [calc]:**
  - Go: $7.99×12 = $95.88, which is +59.8% vs annual.
  - Pro: $14.99×12 = $179.88, +79.9%.
  - Enterprise: $19.99×12 = $239.88, +29.7%.
- **MDR (Falcon Complete):**
  - UK G-Cloud 15: £240/endpoint/yr (2-yr term, 50 endpoints, 7-day retention, transacted in USD) (CS-030, H). [calc] At an assumed 1.30 USD/GBP this is ≈ $312.
  - AWS Smart Business: $325.36, min 299 endpoints (CS-083, M).
  - Carahsoft AWS private offer: $393.99 per "unit of the Complete Platform" per 12 months (CS-081, M).
  - NC statewide contract ceiling: $131.25/endpoint/yr, min 300 (CS-031, M; aggregated state contract, signed around 2019–24).
  - Secondary estimates: $200–400 (Flamingo, CS-101, L); "$18–19 a month per user" (PeerSpot, CS-102, L); Ogma India $300–400+ (CS-091, L).
- **Complete-adjacent upgrades (G-Cloud):** Cloud & Container £367/node; Cloud Security £145/VM; managed container £76/pod; NG-SIEM £1,900 per GB/day (CS-030, H).
- **Government:**
  - GSA MAS 47QSWA18D008F (Aug 2018–Aug 2028) via Carahsoft. The DoD ESI BPA N66001-24-A-0048 gives a **2.4% discount off GSA**, and "All final pricing is negotiated per Opportunity" (CS-032, H).
  - NC contract 208M (DLT) ceilings per endpoint per year including support: **AV-only $5.25; additional modules $18.25; all CrowdStrike modules $35.75; managed $131.25**. "These numbers represent the highest cost amount per endpoint any entity purchasing off of this contract would have to pay" (CS-031, M).
- **Marketplace:**
  - AWS "CrowdStrike Falcon Platform" (prodview-te5h2groku6aw): custom/private offer (CS-080).
  - prodview-mwudoxdwqgmhu: $0.001 placeholder (CS-082).
  - Carahsoft prodview-43n4i7ogkrwem: $393.99/$208.70 (CS-081).
  - PAYG prodview-isonykagcvwdm: SIEM $0.00595/MB; host $0.023/hr; node $0.054/hr; Fargate $0.01/hr (CS-086).
  - Azure "CrowdStrike Falcon Platform" (crowdstrike1726000395811.falconcloudsecurity): no public price (CS-085).
  - GCP: not checked in depth (gap).
- **Reseller:** CDW.ca Elite "Flexible Bundles" 1-yr per endpoint at $204.99 (currency unstated, snippet, CS-050, L). CDW US Charlotte AI at $87.99 per licence (unit/term unclear, CS-051, L). CDW/SHI/Insight/Connection direct pages were blocked or not found.
- **Street (all L/M):**
  - Vendr via CostBench: median contract $55,106/yr (n=616); average savings 14%; renewal uplift 5–8%. One buyer quote: "Despite the outage earlier this year, Crowdstrike proposed an 8% uplift at renewal for the same scope."
  - Reddit via CostBench: Pro Flexible Bundle $43.60/unit at 300 units (56% below the $99.99 list [calc]); Identity Threat Protection $8,912.50 for 300 accounts (≈$29.71/account/yr [calc]); "negotiating 40% off XDR Overwatch" (CS-090).
- **Charlotte AI:** credit-based; no list price (CS-070, H). It is bundled into NG-SIEM with credits scaled to ingestion. The only number found is CDW's $87.99 (CS-051, L).
- **India:** see H.

**Cost at 50 / 250 / 1,000 devices (annual list, USD) [calc]**

| Rung | 50 devices | 250 devices | 1,000 devices | Notes / source |
|---|---|---|---|---|
| Go ($59.99) | $2,999.50 (promo $1,499.50) | n/a (cap 100) | n/a | CS-001 |
| Pro ($99.99) | $4,999.50 | $24,997.50 | $99,990 | CS-001; street at 300u $43.60 → $13,080 for 300 (CS-090, L) |
| Enterprise ($184.99) | $9,249.50 | $46,247.50 | $184,990 | CS-001; at Vendr's average −14% → $159,091 for 1,000 [calc, L] |
| Enterprise, monthly ($239.88/yr) | $11,994 | $59,970 | $239,880 | CS-001e |
| Complete (G-Cloud £240) | £12,000 (≈$15,600) + support | £60,000 (≈$78,000) | £240,000 (≈$312,000) | CS-030; USD at an assumed 1.30 |
| Complete (AWS SMB $325.36, min 299) | n/a (<299) | 299 × $325.36 = $97,283 | $325,360 | CS-083 |
| Complete (Carahsoft $393.99/unit) | $19,700 | $98,498 | $393,990 | CS-081 (unit definition unclear) |
| "All modules" ceiling, NC state | $1,788 | $8,938 | $35,750 | CS-031 (statewide aggregate, not comparable to SMB) |

- **Ratio [calc]:** Complete at ~$325 is ≈1.76× Enterprise list ($184.99). Enterprise is 1.85× Pro and 3.08× Go.
- **Value of the free SIEM ingest [calc]:** 10 GB/day × 365 = 3,650 GB/yr. At $5.95/GB PAYG that is ≈ $21,700/yr of ingest "given" to every Insight customer (CS-086, CS-097).

### Inferences
- The three independent MDR price points (UK government, AWS SMB, Carahsoft private offer) agree within ±12% around ~$340. That is a sound working list price for Complete at small-to-mid scale. **H by convergence of primary marketplace and government documents, though each defines the unit slightly differently.**
- The NC "all modules $35.75" ceiling is ~5× below Enterprise list. It shows how far CrowdStrike will go for large aggregated public-sector volume. **Our inference:** list prices are an anchor for SMB self-serve, not a price floor.

### Gaps
- GSA Advantage per-SKU prices: not public via automated access (CS-040). Searched: GSA Advantage API, Carahsoft price list PDF (no CrowdStrike lines, CS-033), web search.
- NASPO/Texas DIR/OMNIA: not searched in depth (time). Amazon.com retail listing: not searched. GCP Marketplace: not searched.
- Flex price per $ of module: not public. Searched: Flex pages, datasheets, earnings.

---

## E. Movement 2020–2026: list price history, the shift to Flex, CCP, ARR/NRR/module adoption

### Takeaway
List prices fell slightly in 2023 when pricing moved from "$/endpoint/month billed annually" to per-device annual pricing (Pro −7.3%, Enterprise −3.6%). They have been flat since. Go has been $59.99 since its Sep 2022 launch. The real movement is in the model:
- Flex appeared publicly in late 2023, reached $1.69B ARR at FY26 year-end and >$2.29B by Q2 FY27.
- The post-outage CCP folded affected customers into Flex-style deals that included a legal release of claims.
- NRR fell from 125% (FY23) to 115% and has since steadied.

### Cited Findings
**List price timeline (Wayback, all H):**

| Snapshot | Go | Pro | Enterprise | Elite | Complete | Source |
|---|---|---|---|---|---|---|
| Jan 2019 | – | – | – | – | listed, no price | [Wayback 2019](https://web.archive.org/web/20190128001256/https://www.crowdstrike.com/products/) |
| Mar 2022 | – | $8.99/ep/mo billed annually (5–250 ep) = $107.88/yr | $15.99/mo = $191.88/yr | inquire | inquire | [CS-003](https://web.archive.org/web/20220314023245/https://www.crowdstrike.com/products/) |
| Sep 2022 | $59.99/yr (launch) | – | – | – | – | [CS-007](https://web.archive.org/web/20220928161939/https://www.crowdstrike.com/products/bundles/falcon-go/) |
| Jan 2023 | – | $8.99/mo | $15.99/mo | – | – | [CS-003b](https://web.archive.org/web/20230110150251/https://www.crowdstrike.com/products/) |
| Jun 2023 | $299.95 per 5 devices ($59.99) | $499.95 per 5 ($99.99); Go and Pro capped at 100 | – | – | – | [CS-004](https://web.archive.org/web/20230602200409/https://www.crowdstrike.com/products/) |
| Sep–Dec 2023 | $299.95/5 | $499.95/5 | $924.95/5 ($184.99) | contact | contact; **Flex added Dec 2023** | [CS-005](https://web.archive.org/web/20231202214923/https://www.crowdstrike.com/products/) |
| May 2024 | $59.99 (shown as $4.99/mo) | $99.99 ($8.33/mo equiv.) | $184.99 | listed | contact | [CS-006](https://web.archive.org/web/20240506024109/https://www.crowdstrike.com/products/) |
| May 2025 – Jan 2026 | $59.99 | $99.99 | $184.99 | removed (Dec 2024) | contact | [CS-002](https://web.archive.org/web/20250522015830/https://www.crowdstrike.com/en-us/pricing/) |
| Dec 2025 | promo $29.99 | promo $49.99 | promo $92.49 | – | – | [Wayback Dec 2025](https://web.archive.org/web/20251205145641/https://www.crowdstrike.com/en-us/pricing/) |
| Mar 2026 → | + monthly $7.99 | + $14.99 | + $19.99 | – | contact | [Wayback Mar 2026](https://web.archive.org/web/20260303152105/https://www.crowdstrike.com/en-us/pricing/) |
| Nov–Dec 2026 | $59.99 / promo $29.99 | $99.99 / $49.99 | $184.99 / $92.49 | – | "Falcon Complete" (Next-Gen MDR label dropped Oct 2026) | CS-001, CS-095 |

- **[calc] 2022 → 2023 per-device annual change:** Pro $107.88 → $99.99 (−7.3%); Enterprise $191.88 → $184.99 (−3.6%). No list increase 2023–2026 (CS-002).
- **Monthly billing** was first visible between the 13 Jan 2026 and 3 Mar 2026 snapshots (CS-002). The tracker detected it on 3 Apr 2026 (CS-095).
- **Flex timeline:** Flex was absent from the pricing page on 2 Nov 2023 and present on 2 Dec 2023 (CS-005b, H). In Aug 2024 an analyst described it as "$700 million of deal value was created with just one year in the market" (CS-094). Kurtz: "we started down this journey a while back" (CS-094, H).
- **Flex disclosures:**
  - Q2 FY25: >$700M total deal value (CS-094).
  - Q3 FY25: >150 Flex transactions, >$600M deal value in the quarter (Morningstar via search, M).
  - Q1 FY26: $3.2B total account deal value across >820 accounts; $774M added in the quarter; 39 customers exhausted Flex within ~5 months (CS-100).
  - Q4 FY26: **Flex ARR $1.69B (+120%)**; >1,600 Flex customers (+350 in Q4); average Flex customer ARR >$1M; 380+ reflexed (23%, up from 5% in Q1); +26% ARR lift per reflex within ~7 months; repeat reflexers +48% (CS-024, H).
  - Q2 FY27: Flex account ARR >$2.29B (+101%); 935+ accounts added; Flex new-logo ARR = 34% of NNARR; standard → Flex conversion = 40%+ ARR uplift (CS-025, H).
- **July 2024 outage CCP:**
  - **Contents:** "discounting, module adds, professional services flexible payment terms, as well as adding duration to a customer subscription". It "takes traditional module-by-module licensing into our Falcon Flex model" (Kurtz, CS-021, H).
  - **Cost:** "impact net new ARR and subscription revenue by approximately $60 million" ($30M in Q3 and $30M in Q4 FY25) plus high-single-digit $M in services. Expected effects: "temporarily muted upsell", "elongated subscription terms" and "increased flexible payment terms" (Podbere, CS-021, H).
  - **Legal:** accepting a CCP = a full release of "all claims related to the Channel File 291 incident" plus confidentiality of the terms (CS-020, H).
  - **End:** the CCP "concluded in Q4 of FY2025 … one-time ability to choose more product, more time, or both". A limited partner programme amortises against revenue (CS-023, H).
  - **Revenue drag in FY26:** ~$11M in Q1 FY26, with $10–15M/quarter expected (baseline: Briefing.com / Fool).
  - **Outcome:** the "$80 million of ARR value we provided" has been expanded "more than twice". CCP accounts' GRR and NRR are above the company average. Identity "was a fan favorite in the days of CCP" (CS-022, H).
- **ARR:** FY21 $1.05B → FY22 $1.73B → FY23 $2.56B → FY24 $3.44B → FY25 $4.24B → FY26 $5.25B → Q2 FY27 $5.84B (CS-105; FY25+ H from SEC 8-K in the baseline, FY21–24 M from IR releases, not re-fetched). NNARR: FY26 record $1.01B; Q2 FY27 $332.8M (+51%) (baseline, H).
- **Retention:**
  - DBNRR 125% (FY23 YE), 119% (FY24 YE; FY24 quarterly target was 120% and is tied to executive pay) (CS-029, M/H).
  - 115% (31 Oct 2024) (10-Q snippet, M); 115% (Q4 FY26) (CS-028, H).
  - GRR 98% (Q2 FY25) and 97% (Q4 FY26) (CS-094, CS-028, H).
- **Module adoption:**
  - Q2 FY25: 5+ 65%, 6+ 45%, 7+ 29% (CS-027).
  - FY25 YE: 5+ 67%, 6+ 48%, 7+ 32%, 8+ 21%, excluding Falcon Go customers (CS-026, H).
  - Q4 FY26: 6+ 50%, 7+ 34%, 8+ 24%; the 5+ figure is no longer given (CS-028, H).

### Inferences
- The flat list price combined with rising ARR per customer means pricing power is being taken through **module count and Flex commitment size**, not list increases. **Our inference**, supported by the +26% reflex lift and the +40% standard → Flex uplift.
- Excluding Falcon Go from the module-adoption base (CS-026) shows that Go is treated as a separate, low-ARPU funnel. Including it would dilute the platform metrics.

### Gaps
- Pre-2022 bundle prices (2020–21): the 2019 snapshot shows no prices, and 2020–21 snapshots of /products/ were not retrieved. Searched: Wayback CDX (no 2020–21 captures listed for /products/), web search.
- GRR/NRR per quarter for FY27 beyond "both … at record/above" is not quoted numerically in the fetched text.

---

## F. Why ladders: each packaging choice traced 5+ levels to its financial driver

### Takeaway
Every packaging choice traces back to one engine. The economics of a single agent let CrowdStrike sell modules at near-zero deployment cost, so packaging is designed to (1) land cheaply and publicly and (2) expand through commitment vehicles (Flex, Complete, CCP) that raise ARR per customer and lock in multi-year renewal. Those are the drivers of NNARR, NRR and FCF, which the market and executive pay reward.

### 1. Public three-tier ladder with flat list prices
1. Why publish Go/Pro/Enterprise prices? To give SMB buyers a self-serve purchase path ("Add to cart", 30-day refund) (CS-001).
2. Why serve SMB self-serve? Because sales-led coverage of 100-device accounts is uneconomic. **Our inference**, consistent with Go being excluded from module metrics (CS-026).
3. Why hold EDR back to Enterprise? It creates a price step of +85% from Pro to Enterprise [calc] and pulls buyers who need detection up the ladder (CS-001).
4. Why keep list flat since 2023? Expansion is monetised through modules: "once a customer engages with a module, it is an extremely high likelihood that they are going to continue to renew" (Kurtz, CS-093).
5. Financial driver: module stacking raises DBNRR, which is a compensation-linked target of 120% (CS-029), and NNARR.

### 2. The 100-device cap on Go
1. Why cap Go? To stop mid-market buyers from buying the cheapest SKU at scale (CS-001: "limited to a maximum of 100 devices").
2. Why does that matter? A 250-device buyer must then pay Pro at $99.99 or above, 67% more [calc].
3. Why exclude Go from module metrics? Go customers are, by design, low-module accounts (CS-026).
4. Why keep Go at all? It is a funnel and MSP/telco vehicle (BT Business powered by Falcon Go, baseline), plus a defence against Microsoft Defender at the low end. **Our inference.**
5. Driver: new-logo acquisition at low CAC, which feeds later Pro/Enterprise/Flex conversion. **Our inference.**

### 3. Falcon Flex
1. Why Flex? "Customers unlock greater economic value for making multi-year commitments" (CS-010).
2. Why multi-year? It locks in renewal ("locking in renewal rates") and pre-commits spend (CS-010).
3. Why let customers swap and add new modules? To remove the procurement step for cross-sell: "skip or reduce lengthy procurement cycles or legal reviews for out-of-cycle purchases" (CS-010).
4. Why does removing procurement matter? Customers consume faster and come back: "within five months … they can consume that flex license … it just incents them to use more and more" (CS-100). Reflex gives a +26% ARR lift (CS-024).
5. Driver: "Flex is now how we go to market" (CS-024). Flex ARR is $2.29B (+101%), and Flex new logos are 34% of NNARR (CS-025). Kurtz to partners: "take a deal that's $5 million and turn it into $50 million" (CS-103).

### 4. Bundling MDR (Complete) with a warranty
1. Why sell Complete as a bundle with a warranty? Buyers without a SOC buy outcomes, and the warranty de-risks the purchase: up to $1M, or $2M with Identity (CS-099).
2. Why tie the $2M tier to Identity Threat Protection? It pulls the identity module into MDR accounts (CS-099).
3. Why a 299–300 endpoint minimum in SMB channels? Analyst coverage has fixed costs. **Our inference** from CS-083/CS-031.
4. Why price at ~1.8× Enterprise? It captures the labour value. One customer: "For less money, we have an entire team … protecting our systems 24/7" (CS-072).
5. Driver: higher ARPU per endpoint, plus MDR as a retention moat (the service is hard to rip out). **Our inference.**

### 5. Charlotte AI on credits
1. Why credits rather than per-seat? Agent actions vary with workload: "credit-based pricing to power agentic actions" (CS-070).
2. Why bundle credits into NG-SIEM scaled to ingestion? It ties AI consumption to the data CrowdStrike already meters (CS-070).
3. Why an Essentials edition that excludes the triage and response agents? It creates an upgrade step to full Agentic SOAR (CS-070).
4. Why not seat pricing? Analysts asked about "fewer knowledge worker seats … due to AI". Kurtz answered by pointing to "90 AI agents" per worker as the new surface (CS-093).
5. Driver: hedge seat-based revenue against AI-driven seat compression and capture usage growth. **Our inference** from CS-093.

### 6. Customer Commitment Packages (post-outage)
1. Why offer CCPs? To retain customers after the 19 Jul 2024 Channel File 291 crash (CS-021).
2. Why in the form of modules, time and Flex rather than cash refunds? It "takes traditional module-by-module licensing into our Falcon Flex model" (CS-021). Value is delivered as product, at marginal COGS ("products … will have an impact more on COGS").
3. Why require a release? The CCP T&C makes acceptance a full release of all Channel File 291 claims, with confidentiality (CS-020).
4. Why accept the $60M revenue hit? It converts at-risk accounts into wider, longer contracts. "encouraging customers to commit to more of the Falcon platform for longer periods of time" (CS-021).
5. Driver: GRR held at 97–98% (CS-028, CS-094). The $80M of ARR value given was expanded more than 2× (CS-022), so a litigation and churn exposure was turned into NRR. Legal liability was also capped (CS-020).

### 7. Monthly billing and the recurring 50% promo
1. Why add monthly pricing in 2026? It lowers the entry commitment for SMBs (CS-002).
2. Why a 30–80% monthly premium? It pushes buyers back to annual (best value), while monthly removes the refund (CS-075).
3. Why a 50% year-one promo, standard price on renewal? It wins the logo and then renews at list (CS-001: "Standard pricing applies upon renewal").
4. Why now? Microsoft Defender and SentinelOne compete at the low end. **Our inference** (baseline).
5. Driver: new-logo NNARR ("Net new ARR contribution from new logos, an all time record", Q2 FY27, CS-098).

### Inferences
- The common thread is that marginal cost per added module is near zero (one agent) while customer switching cost rises with each module. Packaging therefore subsidises entry and monetises breadth.

### Gaps
- Internal pricing rationale documents are not public. Steps marked "our inference" could not be sourced. Searched: earnings calls, datasheets, CRN.

---

## G. Buyer side: gains, losses, complaints, total cost

### Takeaway
Buyers gain predictability (public SMB prices, multi-year locked rates, one agent) and frictionless module adds. They lose to add-on sprawl, auto-renewal at "then-standard" prices, 5–8% renewal uplifts, and deepening lock-in as modules stack. Flex can create shelfware if forecasts overshoot. The reflex data shows the more common outcome is under-buying followed by re-commitment at higher ARR.

### Cited Findings
- **Gains:**
  - Published self-serve prices, a 30-day refund and monthly billing (CS-001, CS-075).
  - Flex: "lock in renewal rates", swap modules, access new modules without procurement (CS-010).
  - 10 GB/day of free SIEM ingest with Insight (≈$21.7k/yr value [calc], CS-097/CS-086).
  - Warranty with Complete (CS-099).
- **Losses and complaints:**
  - "every function is behind another add-on subscription" (TrustRadius via CostBench, CS-090, L).
  - Renewal uplift of 5–8%, including "Despite the outage … proposed an 8% uplift at renewal for the same scope" (Vendr via CostBench, CS-090, L).
  - Auto-renew at "then-standard price", with possible substitution of renamed SKUs (CS-075, H).
  - Overage must be bought co-terminously (CS-075, H).
  - G2 cons: high price, paid add-ons, budgeting complexity (baseline).
  - Multi-year upfront payment demanded: "the only option was to pay for multi-year agreements upfront" (Vendr via CostBench, CS-090, L).
- **Negotiation outcomes (L):** 10–26% saved via competing reseller quotes; 15–40% by threatening a competitor evaluation; 12–15% for 2–3 year terms (CS-090).
- **Lock-in evidence:** "once a customer engages with a module … extremely high likelihood that they are going to continue to renew" (CS-093, H).

### Inferences
- **TCO for parity with a typical Seqrite EPS/XDR-style suite** (AV, device control, firewall, EDR, asset/IT hygiene, patch/vulnerability visibility), worked example at 250 devices, our construction:
  - Enterprise list $46,247.50 [calc] **plus** IT hygiene/Exposure Management and Identity via Flex (no list price; the Elite step was historically +$20–90/device per CS-050 and Ogma CS-091, L).
  - **Plus either** a SOC analyst to run EDR (Enterprise assumes in-house triage) **or** Complete at ~$325/endpoint, which means 299 × $325.36 = $97,283 at the AWS SMB minimum (CS-083).
  - Monitoring-inclusive parity is therefore roughly **$97k–110k/yr** for ~250–300 endpoints at list. [calc, estimate; L/M]
- Shelfware risk under Flex is real but largely self-correcting in CrowdStrike's favour: 23% of Flex customers reflexed within ~7 months (CS-024). The aggregate pattern is under-provisioning, not unused balance. The fate of individual unused balances is unknown.

### Gaps
- No primary or independent dataset of Flex unused-balance write-offs. Searched: earnings calls, Vendr (403), Reddit (blocked to tooling).

---

## H. India and SMB: INR pricing, distributors, GeM, self-serve availability

### Takeaway
CrowdStrike publishes **no INR prices** and, per a partner, **does not sell direct in India**. Distribution is through **Redington** (since Sep 2025) and partners such as Ogma. No GeM or CPPP listing with a CrowdStrike price was found. At USD list, Go converts to ~₹5,600/device/yr, several times Indian SMB endpoint norms.

### Cited Findings
- "CrowdStrike does not sell direct in India. All sales go through authorised partners." Partner estimates per endpoint per year:
  - Go ~₹5,600; Pro ~₹9,300; Enterprise ~₹17,200.
  - Elite ~₹21,000–25,600 (est. $225–275); Complete ~₹28,000–37,200 (est. $300–400+).
  - Negotiated at 100 endpoints: Pro $7.5–8.5k (₹7.0–7.9 lakh); Enterprise $14–16k (₹13.0–14.9 lakh).
  - Source: [Ogma, 10 Apr 2026](https://ogma.in/blog/crowdstrike-falcon-pricing-in-india-2026-falcon-go-vs-pro-vs-enterprise-vs-elite-compared) (CS-091, L; vendor-partner estimates). [calc] The implied FX is ≈ ₹93.3/USD (5,600/60).
- **Redington distribution agreement** (3–4 Sep 2025): Falcon for "enterprise, SMB, mid-market, and government customers", tier 1–3 markets, promoted via Redington's "digital e-commerce platform" — [CXOToday](https://cxotoday.com/press-release/redington-and-crowdstrike-announce-new-distribution-agreement-to-accelerate-cybersecurity-transformation-across-india/) (CS-092, M)
- **GeM/CPPP:** no CrowdStrike listing or price found. The only GeM hit was an unrelated NIEPA bid (CS-106, L-miss).
- **Self-serve locale list:** the pricing-page language selector offers EN-US/UK/AU, DE, ES, FR, IT, PT-BR, AR, JA, ZH-TW and KO, with **no India locale** (CS-001).

### Inferences
- Self-serve Go/Pro/Enterprise may not be purchasable by Indian entities through the US web store. That is consistent with the "no direct sales" claim, but the checkout was not tested. **Our inference.**
- The Redington SMB/e-commerce route is CrowdStrike's answer to India SMB reach. Price parity with local vendors is unlikely at a USD list of ₹5,600+ for AV-only Go. **Our inference**, consistent with the baseline.

### Gaps
- Official INR price list: not public. Searched: crowdstrike.com, Ogma, Redington release, web search.
- GeM catalogue entries: not found. Searched: web search (GeM pages are not well indexed); direct GeM portal search was not performed.
- Whether the web-store checkout accepts Indian billing addresses: not tested.
