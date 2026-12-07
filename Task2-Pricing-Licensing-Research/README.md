# Task 2: Endpoint security pricing and licensing research

How the research was planned, run and checked, with every question we asked.

**Status:** research done; red-team corrections applied (7 Dec 2026). The report has not been turned into a PDF or slides yet.

---

## 1. What the task is about

In the case-study presentation (Task 1), we looked at vendor pricing pages briefly, while switching between live tabs. This task goes deep on **how endpoint security is licensed, bundled and priced**, and **why**.

Vendors covered:

| # | Vendor | Platform / product family |
|---|---|---|
| 1 | CrowdStrike | Falcon (Go, Pro, Enterprise, Elite, Complete, Flex) |
| 2 | Trend Micro (now TrendAI) | Vision One, credits / TrendAI Flex, Worry-Free |
| 3 | Palo Alto Networks | Cortex XDR, XSIAM, Unit 42 MDR |
| 4 | Microsoft | Defender for Endpoint / Business, M365 E3/E5, Defender Suite, Security Copilot |
| 5 | SentinelOne ("Sentinel AI") | Singularity Core / Control / Complete / Commercial / Enterprise, Purple AI |
| 6 | Quick Heal Seqrite (our baseline) | EPS editions, EPS Cloud, XDR, MDR |

For each vendor we wanted to know:
- what every licence and bundle is called, and what is inside it;
- how it is licensed (per device, per user, per GB, credits, committed spend);
- what customers actually pay, not just the list price;
- how pricing has moved from 2020 to 2026;
- **why** each vendor packages it the way it does.

On names: "CrowdStrike Vision Pro" mixes two vendors. **Falcon Pro** is a CrowdStrike tier; **Vision One** is Trend's platform.

---

## 2. What was done (in order)

| Step | What happened | Output |
|---|---|---|
| 1. Plan | Wrote a 30-question bank, a 12-channel source list and an evidence standard. You asked for more depth, so the plan was rewritten around questions, why-ladders and sources. | Plan (approved) |
| 2. Round 1 research | 7 researchers ran in parallel: one per vendor, plus one cross-vendor researcher. | `notes/<vendor>.md`, `sources/sources_<vendor>.csv`, `evidence/<vendor>/` |
| 3. Round 2 gap-fill | 3 more researchers went after what round 1 couldn't find: street prices (via your Chrome), MDR and AI pricing, and India and government prices. | `notes/gapfill_*.md`, `sources/sources_gapfill_*.csv` |
| 4. Report | All notes combined into one report. Every price carries a register ID. | `report/Endpoint pricing and licensing.md` (~20,000 words) |
| 5. Red-team | The gap-challenger agent checked 120+ prices, the arithmetic and like-for-like fairness, and logged 54 findings. | `red-team/11_pricing_report_challenge.md` |
| 6. Fixes | All 54 findings applied (37 as written, 17 adapted). Two register rows corrected. | Updated report and registers |

### Size of the evidence base

| Item | Count |
|---|---|
| Source-register rows (facts and prices, each with URL, date and quote) | ~540 across 10 CSV files |
| Saved local copies of sources (pages, PDFs, text captures) | ~520 files |
| Words of notes, report and red-team | ~75,000 |
| Red-team findings | 54 (all resolved) |

---

## 3. How we approached it

### 3.1 The evidence standard ("we own our data")

Every fact or price went into a **source register** (CSV) with these fields:

`id, vendor, sku, fact_or_price, currency, unit, term, price_type, source_url, source_type, date_published, date_accessed, exact_quote, archive_url, confidence, corroborated_by`

- **Price type** tells you which kind of price it is: `list` (vendor site), `marketplace` (AWS/Azure/GCP), `government` (GSA, GeM, G-Cloud, state contracts), `reseller` (CDW, Insight), `street` (what buyers paid), or `estimate` (our arithmetic, shown).
- **Confidence:**
  - **H**: a primary source, or two independent secondary sources that agree.
  - **M**: one credible secondary source.
  - **L**: a forum post or a single anecdote. Never used without a label.
- **Archive:** each source is saved locally in `evidence/`, plus a Wayback Machine link where one was possible, so a number can be proved even if the page changes.
- **Conflicts:** kept side by side. Never averaged.
- **Rule:** a price from a blog, a competitor or a forum is *secondary* until a vendor, marketplace or government price confirms it.

ID prefixes: `CS` CrowdStrike, `TM` Trend, `PA` Palo Alto, `MS` Microsoft, `S1` SentinelOne, `SQ` Seqrite, `XV` cross-vendor, `GS` street-price gap-fill, `GM` MDR/AI gap-fill, `GI` India/government gap-fill.

### 3.2 The why ladder

For every packaging choice we asked "why?" at least **five levels deep**, until we reached the business or financial reason. Each step is either a sourced quote or marked *"our inference"*. Example:

> Why does CrowdStrike sell Falcon Flex? → So customers can switch on extra modules without a new purchase order → Why does that matter? Module attach drives net retention → Why does it need retention? Core endpoint growth is slowing → Why? The market is saturated and Microsoft bundles Defender into E5 → So: Flex lowers the cost of moving into adjacent categories (SIEM, identity) and raises lock-in.

---

## 4. Every question we asked

### 4.1 Round 1: the 30-question bank (asked of every vendor)

**A. Inventory and naming**
1. What licences, tiers, bundles, add-ons, services and programmes exist today, under their exact official names?
2. Which were renamed, merged or retired, when, and why?
3. What does each name signal: buyer type, company size, maturity?
4. Which SKU names appear only in reseller, marketplace or government catalogues?

**B. What is inside each bundle**

5. Which modules or features sit in each tier? (feature-by-tier matrix)
6. What is deliberately held back from the lower tiers (EDR, threat hunting, retention days, identity, device control, firewall)?
7. What is the cheapest path to EDR? To MDR? How many steps lie in between?
8. What data retention, support level and API access come with each tier?

**C. Licensing mechanics**

9. What is the unit: endpoint, user, server, workload, GB/TB ingested, credits, committed spend?
10. How are devices, users, servers, VDI and containers counted? Can mobile be added?
11. What are the minimum seats, term (1/3/5 years), true-up/down rules, overage handling and co-terming?
12. For credit and flex models: what is the conversion rate, do credits expire, can they move between modules, and what happens at renewal?
13. Monthly or annual billing? Is there an MSP pay-as-you-go option?

**D. Price, at every level**

14. List price on the vendor's site (USD and INR)?
15. Marketplace price (AWS, Azure, GCP; 12/24/36-month contracts)?
16. Street price: what buyers actually paid, typical discounts by deal size, multi-year and competitive-switch discounts?
17. Government price (GSA, GeM, G-Cloud, state contracts)?
18. MSP or distributor buy price versus resale price, and margins?
19. MDR price per endpoint, and how it scales with size?
20. AI price: included, a per-seat add-on, or consumption-based?
21. Price for 50, 250 and 1,000 devices at each rung (EPP, EDR, XDR, MDR)?

**E. Movement over time (2020–2026)**

22. Which list prices changed, and when? (Wayback snapshots)
23. When did the model shift (per device → modules → platform → credits/flex → consumption), and what triggered it?
24. What do earnings calls disclose: Flex ARR, attach rates, net retention, the platformisation free periods, the post-outage packages, E5 price rises?
25. How do the vendor's own pricing FAQs explain "why credits" or "why bundles"?

**F. Why (five levels deep):** asked for every major packaging choice of every vendor.

**G. The buyer's side**

26. What does the customer gain and lose under each model (predictability, shelfware, lock-in, negotiating leverage)?
27. What do buyers complain about?
28. What is the total cost: deployment, extra modules needed to do the same job, and the SOC staff a non-MDR tier assumes?

**H. India and SMB**

29. INR pricing, Indian distributors, GeM listings, SMB self-serve?
30. How does Seqrite compare at each rung?

### 4.2 Extra questions for specific vendors (round 1)
- **CrowdStrike:**
  - How does Falcon Flex work (committed spend, swap rights, expiry)?
  - What did the July 2024 outage packages give away, and what did they cost?
  - What is Falcon Complete's price on any public channel?
- **Trend:**
  - What is one Vision One credit worth in dollars?
  - How many credits does each module use?
  - When did credits become the only licence?
- **Palo Alto:**
  - What are Cortex's real list prices (UK G-Cloud price files)?
  - How did "platformisation" free periods work?
  - What is the XSIAM floor price?
- **Microsoft:**
  - Why are Defender for Endpoint P1/P2 not priced on microsoft.com?
  - What did the July 2026 E3/E5 price rise change?
  - How is Security Copilot metered and bundled?
- **SentinelOne:**
  - What is the dated price history from Wayback?
  - When was Purple AI bundled into a tier?
  - How are agentic investigations charged?
- **Seqrite:**
  - Did Seqrite ever publish prices?
  - What do GeM catalogue entries and bid awards show?
  - What do resellers charge?
- **Cross-vendor:**
  - How did pricing models evolve?
  - Which third-party comparisons quote 2+ vendors, and do they agree?
  - What government price lists exist?

### 4.3 Round 2: gap-fill questions (asked because round 1 couldn't answer them)
- **Street prices:**
  - What do Vendr, CDW, Insight, GSA Advantage, Texas DIR and G2 show, now that we can read them in your Chrome?
  - What volume-tier prices appear on the US federal schedule?
- **MDR and AI:**
  - What does each vendor's MDR cost on any public channel?
  - What do independent MDR providers charge (Huntress, Red Canary, eSentire, Sophos, Arctic Wolf)?
  - How are Charlotte AI, Purple AI, Security Copilot, AgentiX and Trend Companion priced?
- **India and government:**
  - What INR prices exist for each vendor and for local rivals (K7, eScan, Kaspersky, Sophos)?
  - What do GeM bid awards show per endpoint per year?
  - What do the North Carolina state contract, the Texas DIR discount appendices and UK G-Cloud 15 say?

### 4.4 Red-team questions (the gap-challenger agent)
1. Does every cited register ID exist, and does each number, currency, unit, term and label match its register row?
2. Is every cross-vendor comparison like for like (same rung, unit, term and price type)? Are there any list-vs-street or USD-vs-GBP mismatches?
3. Is the arithmetic right (price ladder, % off list, ₹ per endpoint per year, credit conversions, AI cost)?
4. Which why-ladder steps are presented as fact but are really inference?
5. Do chapters contradict each other, or contradict the notes?
6. Do any Seqrite claims overreach (for example, "published then removed")?

---

## 5. What sources we found

### 5.1 Source channels searched (12)

| # | Channel | Most useful finds |
|---|---|---|
| 1 | Vendor pricing pages, datasheets, terms | CrowdStrike pricing page; Microsoft price pages (US and India); Trend credit rate card; Seqrite edition tables |
| 2 | Wayback Machine | SentinelOne price history from 2020; Seqrite's 2025 price list (since removed); CrowdStrike's 2022 prices |
| 3 | Cloud marketplaces | Trend credits at $1.00 (AWS); SentinelOne pay-as-you-go $13/month; Seqrite $24.99; Falcon Complete $325–394 |
| 4 | Government price lists | US GSA tiered prices (all five global vendors); North Carolina contract 208M; Texas DIR discounts; UK G-Cloud (Palo Alto's own list prices, Falcon Complete £240); India GeM catalogue and awards |
| 5 | Resellers | CDW, Insight, Techjockey, LT Online Store (India) |
| 6 | Procurement benchmarks | Vendr median contracts and average savings |
| 7 | Forums and MSP sources | Mostly blocked (Reddit is blocked for the browser extension); a few partner price ranges |
| 8 | Comparison articles | Used only as secondary; often confused monthly and annual prices |
| 9 | Earnings calls, 10-K/20-F, investor decks | Flex ARR, net retention, platformised customers, Purple AI attach, Trend credit ARR |
| 10 | Press and analysts | CRN, The Register, Heise, public excerpts |
| 11 | Review sites | G2 pricing tabs (thin; some mislabelled) |
| 12 | Licensing-specialist blogs | Microsoft licensing guides |

### 5.2 Biggest finds
- **Real prices sit far below list for large buyers.**
  - On US state contracts, big public buyers pay about $20–40 per endpoint per year for CrowdStrike EDR, against a $185 list price.
  - On GSA, CrowdStrike, SentinelOne and Trend go 40–80% below list at volume. Microsoft and Palo Alto stay within 2–6% of list.
- **Trend credits:** $1.00 each, so Core is about $45, Essentials $65 and Pro $300 per endpoint per year.
- **Palo Alto:** its own price files show $40 (Prevent) and $70 (Pro), unchanged 2024–2026. MDR on XSIAM is priced at $70 × 228% = $160.
- **SentinelOne:**
  - It raised Complete 25% since 2020 (now $179.99).
  - An AI investigation costs $28.80 at the overage rate. A 250-seat company running 10 a day would pay about 2.2× its seat licence in AI credits.
- **Seqrite:**
  - It published an INR price list with online checkout through 2025, then removed it by April 2026. Every product now says "Enquire".
  - GeM prices: ₹581 per licence before GST, ₹686 with GST (award); ₹1,003 (catalogue).
- **MDR:** none of the six vendors publishes a list price for its managed service. A clearly priced MDR rung is open territory.

---

## 6. How deep we went

| Depth measure | What we did |
|---|---|
| Questions | 30 standard questions × 6 vendors, plus vendor-specific and gap-fill questions |
| Why ladders | 5 levels deep for every major packaging choice (30+ ladders) |
| Price levels | List → marketplace → government → reseller → street, with % off list |
| History | Dated Wayback snapshots from 2020 to 2026 |
| Rounds | Round 1 (7 researchers) → round 2 gap-fill (3 researchers) → red-team → fixes |
| Verification | 120+ prices rechecked by the red-team; ~10 spot-checked against live pages or saved evidence |
| Honesty about gaps | Every "not public" item lists the channels searched |

### What we still couldn't find (searched, not public)
- Defender for Endpoint P1/P2 list prices; any vendor's MDR list price.
- A dollar price per Charlotte AI credit or per AgentiX compute unit.
- Brand-named GeM award prices for CrowdStrike, SentinelOne, Palo Alto or Microsoft. More would need a logged-in look at GeM bid results.
- Reddit buyer quotes (blocked).

### Open questions only Quick Heal can answer
1. Does the GeM NECTAR XDR estimate (₹933 per endpoint per year) cover the whole EPS Cloud Premium + XDR bundle, or only XDR?
2. When did Seqrite's 2025 price chart go live, did it include GST, and why was it removed?
3. Is Seqrite's on-prem EDR actively sold, and to how much of the base?
4. Is SentinelOne's Wayfinder MDR sold on the Complete tier? (Needs a manual browser check.)

---

## 7. Folder map

```
Task2-Pricing-Licensing-Research/
├── README.md                      ← this file
├── report/
│   └── Endpoint pricing and licensing.md   ← the final report (start here)
├── notes/                         ← researcher notes, one per vendor + gap-fills
│   ├── crowdstrike.md  trend_micro.md  palo_alto.md
│   ├── microsoft_defender.md  sentinelone.md  seqrite.md
│   ├── cross_vendor_models.md
│   └── gapfill_street_prices.md  gapfill_mdr_ai.md  gapfill_india_gov.md
├── sources/                       ← source registers (CSV), one row per fact
│   └── sources_<vendor>.csv, sources_gapfill_*.csv
├── evidence/                      ← saved copies of every source, named by register ID
│   └── crowdstrike/ trend/ paloalto/ microsoft/ sentinelone/ seqrite/ crossvendor/ gapfill_*/
└── red-team/
    └── 11_pricing_report_challenge.md      ← 54 findings + revision note
```

The earlier case study (deck, live-tab guide, concept site, deploy zip, competitive research) is in `../Task1-Endpoint-Case-Study/`.
