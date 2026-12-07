# SentinelOne (Singularity platform, Purple AI): endpoint pricing, licensing and bundling, 2020–Dec 2026

Scope note: the user wrote "Sentinel AI"; this file treats that as SentinelOne. USD unless stated. Register: `research/pricing/sources_sentinelone.csv` (S1-001 to S1-057). Local copies: `research/pricing/evidence/sentinelone/` (named by ID; raw Wayback captures and a scan log are in `_wayback_raw/`). Live sentinelone.com returned a Vercel bot checkpoint / HTTP 429 on 2026-12-07 (S1-057), so "current" list prices come from the **2026-10-05 Wayback capture** of the pricing page (S1-001 to S1-006). Spot checks on Sep 2026 and Dec 2025 captures show the same prices.

## Licensing-structure diagram (Dec 2026)

```
                       SINGULARITY PLATFORM  (priced per agent = endpoint / server / VM / host; S1-030)
                       List price shown only for 5-100 workstations; all sales go through partners (S1-006, S1-034)
 ┌───────────────────────────────── PER-AGENT ANNUAL TIERS (list, USD/endpoint/yr) ──────────────────────────────────┐
 │ Core $69.99 ─► Control $79.99 ─► Complete $179.99 ─────► Commercial $229.99 ─────► Enterprise "Contact sales"     │
 │ NGAV/EPP,      + device ctrl,    + EDR/XDR, CWPP,         + Identity (ITDR),         + Agentic AI SOC Analyst,      │
 │ 1-click        firewall ctrl,    14-day retention,        90-day retention,          network discovery, forensic    │
 │ rollback       remote shell      Purple AI assistant      managed threat hunting     data collection, onboarding    │
 │                                  ("Includes Purple AI")   Agentic SOC = add-on       + training; MDR = add-on       │
 │                                  Agentic SOC = add-on     MDR = add-on                                              │
 │ (Oct 2026: Core and Control moved into a dropdown; the three headline cards are Complete/Commercial/Enterprise)    │
 └──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
        │ add-ons / modules (quote-only)                 │ consumption meters                     │ commercial wrappers
        ▼                                                ▼                                        ▼
 Extended retention (30/90/365d → 3 yrs)       Singularity Credits (Jun 2026):           Singularity Flex: upfront annualised
 Ranger / Network Discovery                    80 credits per Purple AI Agentic          commitment spread across modules
 Singularity Identity (ITDR)                   Investigation; overage $3.60/10 credits   (>$200M TCV in 3 quarters) (S1-040)
 RemoteOps Forensics, Cloud Funnel             (= $28.80 per investigation) (S1-025)     AWS Marketplace PAYG: Complete
 CNAPP / Cloud (per VM, host, pod)             AI SIEM / Data Lake: per daily ingest;    $13/workstation/mo incl. Purple AI
 Prompt Security (AI security)                 10 GB/day 3rd-party included in           (S1-021); private offers 12/24/36 mo
 Wayfinder MDR Essentials / Elite              Complete+ (S1-052); AWS entry             Pax8 "Managed AI Defense" single
   (ex-Vigilance Respond / Respond Pro)        $125k/yr (S1-024)                         per-endpoint SKU for MSPs (S1-028)
 Wayfinder Threat Hunting (ex-WatchTower)
```

```mermaid
flowchart LR
  Core["Core $69.99"] --> Control["Control $79.99"] --> Complete["Complete $179.99 (+Purple AI assistant, EDR, 14d)"] --> Commercial["Commercial $229.99 (+ITDR, 90d, threat hunting)"] --> Enterprise["Enterprise: quote (+Agentic SOC, network/forensics, services)"]
  Complete -. add-on .-> Agentic["Agentic AI SOC Analyst / Agentic Investigations via Singularity Credits"]
  Commercial -. add-on .-> MDR["Wayfinder MDR Essentials/Elite"]
  Enterprise -. add-on .-> MDR
  Complete -. 10GB/day incl .-> DL["Data Lake / AI SIEM (per-ingest)"]
  Flex["Singularity Flex commitment"] --- Complete
  Flex --- DL
  AWS["AWS PAYG $13/wks/mo"] --- Complete
  Pax8["Pax8 Managed AI Defense (MSP)"] --- Complete
```

---

## A. Inventory and naming: every current and retired package, and what the names signal

### Takeaway
There have been three naming eras. (1) 2020–22: Core / Control / Complete sold per agent per month. (2) Early 2024 onward: Commercial and Enterprise added above Complete, with per-year pricing. (3) 2025–26: AI rebrand. Complete became "Complete AI" with Purple AI included. Vigilance and WatchTower became Wayfinder (Nov 2025). Skylight became Data Lake and then AI SIEM. Flex (2025) and Singularity Credits (Jun 2026) were added as consumption layers. In Oct 2026 the page itself was re-ranked: Core and Control are now hidden in a dropdown.

### Cited Findings
- 2020–22 packages: "Cloud-Native NGAV" = Core ($6/agent/mo), "Security with Suite Features" = Control ($8), "The Future's Enterprise Security Platform" = Complete ($12) — [S1-007/008/009 Wayback 2020-12-21](http://web.archive.org/web/20201221154200/https://www.sentinelone.com/platform-packages/).
- 2020 services names on the matrix: "Vigilance MDR", "Vigilance MDR Pro – MDR + DFIR", "Vigilance IR Retainer", "SentinelOne Readiness", "Ranger Network Asset Inventory / Attack Surface Control / Ranger Hunter", "Cloud Data Lake Streaming". By 2021 these were renamed "Vigilance Respond", "Vigilance Respond Pro", and "WatchTower – Intel-based threat hunting" was added — [S1-007](http://web.archive.org/web/20201221154200/https://www.sentinelone.com/platform-packages/); [S1-010 2021-06](http://web.archive.org/web/20210621152553/https://www.sentinelone.com/platform-packages/).
- 2023 matrix (no prices) lists: "Skylight platform data analytics interface", Open XDR ingest, Ranger AD, Ranger AD Protect, Singularity Identity, Hologram (deception), Ranger, RemoteOps, Cloud Funnel, Binary Vault, GO onboarding, Vigilance Respond / Respond Pro, WatchTower / WatchTower Pro, and Vigilance IR Retainer — [S1-015 2023-06-07](http://web.archive.org/web/20230607082206/https://www.sentinelone.com/platform-packages/).
- Commercial ("Foundational security") and Enterprise ("Comprehensive security") first appear between the 2023-10-03 and 2024-02-15 captures — [S1-016](http://web.archive.org/web/20240215211347/https://www.sentinelone.com/platform-packages/). By 2024-05 the navigation lists "PinnacleOne Strategic Advisory Group", "WatchTower Threat Hunting", "Vigilance Respond MDR", "Vigilance Respond Pro MDR + DFIR", "Singularity Data Lake", "Purple AI", "Singularity RemoteOps Forensics", "Singularity Identity", "Singularity Hologram", and "Singularity Cloud Native Security" (CNAPP) — [S1-016b capture 2024-05-14](http://web.archive.org/web/20240514235927/https://www.sentinelone.com/platform-packages/).
- 2025 taglines: Complete = "AI-Powered Endpoint and Cloud Security", later "AI-Powered First Line of Defense"; Commercial = "Foundational AI Security"; Enterprise = "Comprehensive AI Security" — [S1-019b 2025-05-29](http://web.archive.org/web/20250529011357/https://www.sentinelone.com/platform-packages/); [S1-020 2026-05-29](http://web.archive.org/web/20260529234951/https://www.sentinelone.com/platform-packages/).
- 10-K FY26 defines five tiers: Core ("entry level ... replace antivirus"), Control ("security suite features ... USB and Bluetooth ... rogue devices"), Complete ("flagship ... comprehensive suite of EDR"), Commercial ("AI-powered foundational protection for identities, endpoints, and the cloud"), and Enterprise ("comprehensive protection ... as well as cost-effective services") — [S1-030 10-K](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf).
- CEO (Q4 FY26): "we took our Complete bundle and made it a Complete AI bundle, basically adding in some of the Purple AI capability" — [S1-039](https://www.fool.com/earnings/call-transcripts/2026/03/12/sentinelone-s-q4-2026-earnings-call-transcript/).
- Wayfinder Threat Detection & Response (MDR Essentials, MDR Elite, threat hunting, incident readiness) was launched 2025-11-05 with Google Threat Intelligence. The 10-K now describes MDR under Wayfinder — [S1-029](https://sentinelone.com/press/sentinelone-introduction-of-wayfinder-threat-detection-and-response-in-partnership-with-google-cloud/); [S1-030](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf). The Oct 2026 navigation shows "Wayfinder Threat Detection and Response / Threat Hunting / Managed Detection and Response / Incident Readiness and Response" and no longer shows Vigilance or WatchTower — [S1-001 capture](http://web.archive.org/web/20261005104824/https://www.sentinelone.com/platform-packages/).
- Current product navigation (Oct 2026) also shows AI-SIEM, AI Data Pipelines (Observo AI), Hyperautomation, Prompt Security, Cloud Security (CNAPP/CWS/CDS/CSPM) and Singularity Identity — [S1-001](http://web.archive.org/web/20261005104824/https://www.sentinelone.com/platform-packages/); the AWS listing is titled "Singularity AI SIEM, Hyperautomation, Purple AI & Observo AI" — [S1-024](https://aws.amazon.com/marketplace/pp/prodview-ochmswxqijkl4).
- Consumption names: "SentinelOne Flex" (CEO: crossed $200M TCV within 3 quarters of launch) — [S1-040](https://www.fool.com/earnings/call-transcripts/2026/05/28/sentinelone-s-q1-2027-earnings-call-transcript/). "Singularity Credits" ("standardized unit for measuring and billing AI-driven work") — [S1-025](http://web.archive.org/web/20260803143229/https://www.sentinelone.com/notice/purple-ai/).
- SKUs seen only in catalogues: the Carahsoft AWS private-offer listing has dimensions "SentinelOne Core/Control/Complete", "CWPP Core/Control/Complete", "Ranger", "Readiness Remote Deploy", "Vigilance Respond (MDR)" and "1 Mon Ext Data Retention" — [S1-023](https://aws.amazon.com/marketplace/pp/prodview-lghzrcmm543og). The CDW manufacturer part for Singularity Complete 1-yr is 4L40Z56546 — [S1-045](http://web.archive.org/web/20230529210521/https://www.cdw.ca/product/sentinelone-singularity-complete-subscription-license-1-year-1-licens/6951791). Pax8 "Managed AI Defense" is an MSP-only single SKU — [S1-028](https://www.sentinelone.com/press/sentinelone-to-bring-enterprise-grade-ai-defense-to-small-and-mid-sized-businesses-through-the-pax8-marketplace/). SHI still lists the legacy "Complete Protection Platform" SKUs — [S1-047](https://www.shi.com/product/46234092/SentinelOne-Complete-Protection-Platform).

### Inferences
- What the names signal (our inference): the 2020 names describe the product (NGAV, suite, platform). The 2024 names describe the buyer (Commercial = mid-market, Enterprise = large). The 2025–26 names put "AI" in every tagline. Hiding Core and Control in Oct 2026 tells buyers that Complete is now the entry point. That is the "Complete AI" bundle the CEO described.
- The service brands follow the same pattern. Vigilance and WatchTower were human-SOC brands. Wayfinder is presented as an AI-plus-human service (10-K: "Wayfinder uses agentic AI"; S1-030).

### Gaps
- Purple AI's first commercial SKU name and price at GA (2024) are not public. Searched: sentinelone.com press, Wayback of the pricing page, earnings transcripts, G2.
- Retirement dates for Hologram, Ranger AD, Ranger Pro and WatchTower Pro as SKUs: not public. Searched: Wayback pricing captures, the 10-K, and partner catalogues.

---

## B. Contents: feature matrix, what each tier holds back, cheapest path to EDR and MDR

### Takeaway
EDR (Storyline, Deep Visibility, threat hunting) has always started at **Complete**. Core is EPP only. Control adds device control, firewall control and remote shell. Retention is the main lever on the upper rungs: Complete 14 days, Commercial and Enterprise 90 days (30 days in early 2024), with paid upgrades up to 365 days or 3 years. Commercial adds identity (ITDR) and managed threat hunting. Enterprise adds the agentic SOC analyst, network discovery, forensics and services. MDR is an add-on on every tier.

### Cited Findings
**Feature-by-package matrix (2026, from S1-020 / S1-001 captures; "AO" = add-on):**

| Capability | Core | Control | Complete | Commercial | Enterprise |
|---|---|---|---|---|---|
| RBAC, multi-tenant console | ✓ | ✓ | ✓ | ✓ | ✓ |
| EPP (static + behavioral AI NGAV, 1-click remediation/rollback) | ✓ | ✓ | ✓ | ✓ | ✓ |
| Advanced EPP controls (device control, firewall control, remote shell) | – | ✓ | ✓ | ✓ | ✓ |
| EDR/XDR (Storyline, threat hunting) and CWPP | – | – | ✓ | ✓ | ✓ |
| Purple AI "AI Security Assistant" | – | – | ✓ ("Includes Purple AI") | ✓ | ✓ |
| Agentic AI SOC Analyst | – | – | AO | AO | ✓ |
| Data retention | – (Core 14d EDR data was listed 2024) | – | 14 days | 90 days | 90 days |
| ITDR (Singularity Identity) | – | – | – | ✓ | ✓ |
| Managed threat hunting | – | – | – | ✓ | ✓ |
| MDR (Wayfinder) | – | – | – | AO | AO |
| Network Discovery (Ranger), Forensic Data Collection (RemoteOps) | – | – | – | – | ✓ |
| Guided onboarding & training | – | – | – | – | ✓ |

- Matrix source text: Complete "AI Security Assistant (New) Add On Agentic AI SOC Analyst (New) Data 14 Day Data Retention"; Commercial "90 Day Data Retention ... Managed Threat Hunting Add On Managed Detection and Response"; all tiers carry the "Includes Purple AI" badge from Complete upward — [S1-020](http://web.archive.org/web/20260529234951/https://www.sentinelone.com/platform-packages/). The Oct 2026 cards: Complete "AI-driven endpoint and cloud workload protection; Real-time threat detection and response; 14 days of Data Retention; AI Security Assistant". Commercial "+ Identity Detection & Response; 90-Day Data Retention; Managed Threat Hunting". Enterprise "+ Agentic AI SOC Analyst for automated triage; Full Visibility & Forensics for deep network data collection; Expert-led onboarding and training" — [S1-003/004/005](http://web.archive.org/web/20261005104824/https://www.sentinelone.com/platform-packages/).
- Retention history: 2021 "retains 14 days of benign EDR data out of the box. Affordable data retention upgrades to 30, 90, and even 365 days" — [S1-013](http://web.archive.org/web/20210621152553/https://www.sentinelone.com/platform-packages/). 2023: "14 days default. Upgradable to 3 years"; "Threat triage & investigation: 1 year lookback" — [S1-015](http://web.archive.org/web/20230607082206/https://www.sentinelone.com/platform-packages/). Feb 2024: 14 / 30 / 30 days (Complete/Commercial/Enterprise); Sep 2024: 14 / 90 / 90 — [S1-016](http://web.archive.org/web/20240215211347/https://www.sentinelone.com/platform-packages/), [S1-017](http://web.archive.org/web/20240908121548/https://www.sentinelone.com/platform-packages/).
- 2020 matrix lists under EDR: "Deep Visibility ActiveEDR with Storyline context; MITRE ATT&CK; STAR Custom Detection Rules; Secure Remote Shell; BinaryVault; File Integrity Monitoring; 14-day EDR Hunting Data Retention; Extended ... up to 365 days; Cloud Data Lake Streaming". Under endpoint control: Firewall Control, USB and Bluetooth device control, Rogue Device Discovery, Application Inventory — [S1-007](http://web.archive.org/web/20201221154200/https://www.sentinelone.com/platform-packages/). The per-tier ✓ marks were rendered as images and cannot be read from the text.
- 2023 platform features: "Open XDR data ingestion of 10 GB/day from any external, non-native ... source. Upgradable to multi-terabyte/day"; native SentinelOne telemetry is "Unmetered"; "STAR Custom Detection Rules. 100 default" — [S1-015](http://web.archive.org/web/20230607082206/https://www.sentinelone.com/platform-packages/). Data Lake: Complete, Commercial and Enterprise customers get "up to 10GB per day of third-party data" — [S1-052](https://www.sentinelone.com/platform/data-lake/).
- Support (2021 matrix): "Professional Support 5x9", "Enterprise Support 24/7/365", "Enterprise Support + Technical Account Manager" were options — [S1-010](http://web.archive.org/web/20210621152553/https://www.sentinelone.com/platform-packages/). The AWS PAYG price "includ[es] Purple AI & Standard Support" — [S1-021](https://aws.amazon.com/marketplace/pp/prodview-5voek5zej3c4e). A reseller AWS listing: "Beyond the standard 8x5 support ... option for 24x7 MDR" — [S1-055](https://aws.amazon.com/marketplace/pp/prodview-myy77atboaaxe).
- Cheapest EDR path: Complete at $179.99 list ([S1-003](http://web.archive.org/web/20261005104824/https://www.sentinelone.com/platform-packages/)), or the AWS PAYG Complete at $13/workstation/month = $156/yr including Purple AI ([S1-021](https://aws.amazon.com/marketplace/pp/prodview-5voek5zej3c4e)). For MSPs, Pax8 Managed AI Defense = "EDR, the Purple AI security analyst, managed threat hunting, and vulnerability management" in a single per-endpoint SKU — [S1-028](https://www.sentinelone.com/press/sentinelone-to-bring-enterprise-grade-ai-defense-to-small-and-mid-sized-businesses-through-the-pax8-marketplace/).
- Cheapest MDR path: MDR is an add-on, not included in any tier (S1-020). On Pax8 it is an "optional add-on" to Managed AI Defense (S1-028). Wayfinder MDR is priced by custom private offer (S1-029).

### Inferences
- Each rung adds a different kind of value (our inference). Core to Control (+$10) adds control features. Control to Complete (+$100) adds detection and response plus the AI assistant, and this is where the margin sits. Complete to Commercial (+$50) adds retention, identity and managed hunting (labour). Enterprise adds labour and agentic AI.
- The +$100 step from Control to Complete is the largest jump. Bundling Purple AI into Complete (2025) gives buyers a reason to pay it.
- "Retention as upsell" is still in place: 14 days on the $179.99 tier pushes SOC-mature buyers to Commercial or to paid retention.

### Gaps
- Per-tier ✓ marks for 2020–23 (images) could not be extracted. A manual screenshot of the Wayback captures would close this.
- API limits, STAR rule quotas per tier, and Remote Ops per-tier entitlement in 2026: not public. Searched: pricing page captures, AWS listings, the datasheet page (gated behind a form).

---

## C. Licensing mechanics

### Takeaway
The core licence is per agent per year on a 1–3-year term, sold through partners. Public list prices cover only 5–100 workstations, and larger deals are negotiated. Around the core sit three consumption layers. Data Lake / AI SIEM is priced on daily ingest, with 10 GB/day of third-party data included from Complete up. Singularity Credits meter AI work (80 credits per agentic investigation). Flex is an upfront annualised commitment that can be drawn across modules. AWS also offers true monthly PAYG.

### Cited Findings
- Unit: "priced on a per agent basis, which generally corresponds with an endpoint, server, virtual machine, or host" — [S1-030](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf). AWS splits units into workstation, server, container host and Fargate pod/task — [S1-021](https://aws.amazon.com/marketplace/pp/prodview-5voek5zej3c4e). In 2021, cloud was "$36 per VM ... per Kubernetes worker node ... Unlimited auto-scaled containers" — [S1-011](http://web.archive.org/web/20210621152553/https://www.sentinelone.com/platform-packages/).
- Minimums: 2021–22: "Includes bundled features at minimum quantity 100-500 for commercial accounts. Billed Annually." — [S1-010](http://web.archive.org/web/20210621152553/https://www.sentinelone.com/platform-packages/). 2024–26: "Price displayed for 5-100 workstations" — [S1-006](http://web.archive.org/web/20261005104824/https://www.sentinelone.com/platform-packages/). No 100-endpoint minimum for Commercial is stated on the page.
- Term: contract terms "range from one to three years"; "consumption and usage-based contracts with non-cancelable commitments" — [S1-033](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf). ARR includes "subscription, consumption and usage-based agreements" — [S1-035](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf).
- Channel: "Substantially all of our sales are fulfilled through our channel partners" — [S1-034](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf). "Where pricing ... provided by the authorized partner conflict, the authorized partner pricing shall control" — [S1-006](http://web.archive.org/web/20261005104824/https://www.sentinelone.com/platform-packages/).
- Credits: "Each Agentic Investigation consumes 80 Singularity Credits. Credits expire at the end of your contract term or 12 months from purchase"; buy as "Prepaid Credits" or "Pay As You Go ... billed monthly in arrears". Overage must be enabled by the admin: "invoiced ... in increments of 10 Credits, at $3.60 per 10 Credits". If the subscription lapses, credits are forfeited — [S1-025](http://web.archive.org/web/20260803143229/https://www.sentinelone.com/notice/purple-ai/). A free trial ran to 2026-08-15 for Complete and Commercial — [S1-026](http://web.archive.org/web/20260803143229/https://www.sentinelone.com/notice/purple-ai/).
- Flex: "Customers can choose upfront, annualized SentinelOne Flex commitments that provide cost visibility and preferred economics ... SentinelOne Flex and prepaid structures create a durable hybrid model" — [S1-040](https://www.fool.com/earnings/call-transcripts/2026/05/28/sentinelone-s-q1-2027-earnings-call-transcript/).
- Ingest: AI SIEM AWS listing: "Daily ingestion starting from $721"; 12-month entry $125,000 — [S1-024](https://aws.amazon.com/marketplace/pp/prodview-ochmswxqijkl4). Data Lake is billed on monthly-average ingestion rather than daily caps (vendor page via search summary) — [S1-052](https://www.sentinelone.com/platform/data-lake/).
- MSP: Pax8 Managed AI Defense, "per-endpoint pricing as a single product code (SKU)" (Sep 2025), "plans to extend availability to other aggregators and Master MSPs" — [S1-028](https://www.sentinelone.com/press/sentinelone-to-bring-enterprise-grade-ai-defense-to-small-and-mid-sized-businesses-through-the-pax8-marketplace/). The 10-Q counts "MSPs, MSSPs, MDRs, and OEMs ... as a single customer" — [S1-037](https://s28.q4cdn.com/399982429/files/content_files/SentinelOne-Inc-Q2-27-10Q_filed.pdf).
- AWS PAYG: monthly charges by actual usage. The listing says both "may be canceled any time" and "non-cancellable and non-refundable", which conflict — [S1-021](https://aws.amazon.com/marketplace/pp/prodview-5voek5zej3c4e). The AWS private-offer listing marks 24-month terms "save up to 50%" and 36-month terms "save up to 66%". This is AWS UI wording, not a SentinelOne commitment — [S1-023](https://aws.amazon.com/marketplace/pp/prodview-lghzrcmm543og).

### Inferences
- True-up and overage on endpoint seats are not documented publicly. Credits are the only published overage mechanism. Seat overage is probably handled through the partner, and the PAYG listing implies metering by actual agent count (our inference).
- The AI SIEM figures do not reconcile: $721/day × 365 = $263,165 a year against a $125,000 12-month entry. The "$721" may be a per-unit-of-GB/day rate. Treat both as illustrative (M).

### Gaps
- Credit pack sizes and prepaid discounts, per-GB AI SIEM rates, Flex burn-down rates, and Pax8 per-endpoint wholesale price: not public. Searched: sentinelone.com notice/pricing pages, AWS listings, the Pax8 press release, MSSP Alert (403), r/msp (search tool blocks reddit.com), CostBench.

---

## D. Price: list, marketplace, government, reseller, street, India, and 50/250/1000 rungs

### Takeaway
List prices are public and stable at $69.99 / $79.99 / $179.99 / $229.99 / quote (Dec 2026, 5–100 seats). The cheapest public primary price for Complete is AWS PAYG at $156/yr including Purple AI. Street evidence is thin and secondary: Vendr shows about 16% average savings, and others claim 25–50% off at volume. Government vehicles exist (GSA MAS 47QSWA18D008F, NASPO, Texas DIR) but publish no prices that could be retrieved.

### Cited Findings
- **List (current):** Core $69.99, Control $79.99, Complete $179.99, Commercial $229.99, Enterprise "Contact Sales", per endpoint annually — [S1-001..005](http://web.archive.org/web/20261005104824/https://www.sentinelone.com/platform-packages/).
- **List (history):** see E.
- **Marketplace:** AWS `prodview-5voek5zej3c4e` (product prod-otnpj4uqh3djm), Singularity Complete PAYG: $13.00/workstation/mo, $16.50/server/mo, $52.75/container host/mo, $9.90/Fargate pod or task/mo, all "including Purple AI & Standard Support" — [S1-021](https://aws.amazon.com/marketplace/pp/prodview-5voek5zej3c4e). AWS `prodview-snyh35hk3226e` Singularity Platform: $10,000/month placeholder, custom private offers — [S1-022](https://aws.amazon.com/marketplace/pp/prodview-snyh35hk3226e). AWS `prodview-ochmswxqijkl4` AI SIEM: $125,000/12 mo entry — [S1-024](https://aws.amazon.com/marketplace/pp/prodview-ochmswxqijkl4). Carahsoft `prodview-lghzrcmm543og`: private offer only, nominal placeholder prices — [S1-023](https://aws.amazon.com/marketplace/pp/prodview-lghzrcmm543og). Other AWS listings: `prodview-pmib5vdf6rmys` (custom), `prodview-myy77atboaaxe` (MyDigitals, custom), `prodview-okr5zutzqcob4` (Wayfinder, custom) — [S1-055](https://aws.amazon.com/marketplace/pp/prodview-myy77atboaaxe), [S1-029](https://aws.amazon.com/marketplace/pp/prodview-okr5zutzqcob4).
- **Government:** Carahsoft vehicles: GSA MAS 47QSWA18D008F (to 2028-08-21), NASA SEWP V NNG15SC03B/27B, ITES-SW2 W52P1J-20-D-0042, NASPO cloud (many states, to 2036), Texas DIR-CPO-5687, E&I, OMNIA, TIPS — no prices on the page — [S1-048](https://www.carahsoft.com/sentinelone/contracts). The North Carolina 208M endpoint reseller price list (Oct 2024) has no SentinelOne rows. It covers Symantec, Sophos, Trellix, CrowdStrike and Cisco, which is useful to the CrowdStrike researcher — [S1-049](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open). UK G-Cloud 14 (Barrier Networks) "£27.22 a device a year". This comes from a search snippet; the page now returns 404 — [S1-044](https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/services/331501557611151) (L).
- **Reseller:** CDW.ca, May 2023: "Singularity Complete - subscription license (1 year) - 1 license, Mfg.Part 4L40Z56546 ... $136.99", tagged "U.S. Federal only, volume 2001-5000 licenses" (currency probably CAD) — [S1-045](http://web.archive.org/web/20230529210521/https://www.cdw.ca/product/sentinelone-singularity-complete-subscription-license-1-year-1-licens/6951791) (M). CDW.ca now shows $199.99 per a search snippet (page returned 403) — [S1-046](https://www.cdw.ca/product/sentinelone-singularity-complete-subscription-license-1-year-1-licens/6951791) (L). SHI legacy "Complete Protection Platform" lists $118.00/workstation at the 2,001–5,000 federal tier — [S1-047](https://www.shi.com/product/46234092/SentinelOne-Complete-Protection-Platform) (L).
- **Street:** Vendr: "Based on data from 88 purchases ... saving 16% on average. Median: $25,382" — [S1-041](https://vendr.com/buyer-guides/sentinelone) (M; the marketplace page shows $25,635 and 15.65%). VendorBenchmark: "25–45% off list"; "median negotiated discount ... 50% off list" — [S1-042](https://vendorbenchmark.com/vendors/sentinelone-pricing) (L; conflicts with Vendr). Pax8: "MSPs report $2.50-3.60/endpoint" (likely per month) — [S1-043](https://costbench.com/software/cybersecurity/sentinelone/) (L, uncorroborated).
- **MDR:** price not public. Third-party estimates: Wayfinder Essentials ~$17–35 and Elite ~$35–50 per endpoint/yr — [S1-056](https://mdrcost.com/sentinelone-vigilance) (L).
- **Purple AI:** the assistant is included from Complete up (S1-019). Agentic investigations cost $3.60 per 10 credits on overage, i.e. $28.80 per investigation — [S1-025](http://web.archive.org/web/20260803143229/https://www.sentinelone.com/notice/purple-ai/).
- **India:** no INR price published. The pricing page is USD-only and "may not be available in your region" — [S1-006](http://web.archive.org/web/20261005104824/https://www.sentinelone.com/platform-packages/). See H.

**Per-rung price estimates (labelled ESTIMATE; arithmetic shown):**

| Seats | Core | Control | Complete | Commercial | Basis |
|---|---|---|---|---|---|
| 50 | 50×69.99 = **$3,500** | 50×79.99 = **$4,000** | 50×179.99 = **$9,000** | 50×229.99 = **$11,500** | List applies to 5–100 (S1-006) |
| 250 | ~$14.7k–$13.1k | ~$16.8k–$15.0k | 250×179.99×0.84 = **$37,798** (≈$151/ep); range at 25–45% off: $24,749–$33,748 | 250×229.99×0.84 = **$48,298**; at 25–45% off: $31,624–$43,123 | Vendr 16% (S1-041) vs VendorBenchmark 25–45% (S1-042) |
| 1,000 | ~$52.5k–$38.5k | ~$60k–$44k | at 25–45% off: **$98,995–$134,993** ($99–$135/ep); cross-check CDW federal 2,001–5,000 band $136.99 (S1-045), SHI legacy $118 (S1-047) | at 25–45% off: $126,495–$172,493 | Secondary discount ranges; low confidence |
| AWS PAYG (any) | n/a | n/a | $13×12 = **$156/ep/yr** incl. Purple AI and support | n/a | S1-021 |

Core and Control at 250 and 1,000 seats apply the same 16% / 25–45% discount brackets to list. These are illustrative only.

### Inferences
- The AWS PAYG price ($156) is 13.3% below Complete list ($179.99) and still includes Purple AI and standard support. This suggests SentinelOne will discount about 13% for marketplace procurement (customers can burn down AWS committed spend). That fits a "meet buyers where their budget is" strategy (our inference).
- Vendr's median contract ($25,382) equals about 141 Complete seats at list (25,382 / 179.99) or about 168 seats at 16% off (25,382 / 151.19). The typical Vendr-tracked buyer is mid-market.

### Gaps
- GSA Advantage price, Texas DIR price sheet, and SHI/CDW/Insight US current prices: not retrievable (GSA not indexed; CDW/SHI returned 403; no Wayback copy for SHI). Searched: Carahsoft, GSA via search, NC price list, CDW.ca and CDW.com Wayback.
- Azure and GCP Marketplace SentinelOne price cards were not checked in depth; nothing surfaced in search. Still open.
- Amazon.com retail listing: none found.

---

## E. Movement: price history, packaging changes, financials, competitive discounting

### Takeaway
Complete has risen +25% in six years ($144 to $179.99), while the entry tiers were flat or cut (Control −17%). The public ladder was pulled in Aug–Sep 2022, at the height of the "enterprise downsizing" period. It returned in early 2024 with two new upper tiers. Prices rose again in Feb–Mar 2025, followed by Purple AI bundling (by Jun 2025). ARR rose from $724M (Jan 2024) to $1.276B (Oct 2026), and growth is slowing from about 22% to 21%. Gross margin is steady at about 78%. No public CrowdStrike-outage "switch" promotion was found.

### Cited Findings
**Dated list-price timeline (annual per endpoint; monthly × 12 for 2020–22):**

| Capture date | Core | Control | Complete | Commercial | Enterprise | Notes | Source |
|---|---|---|---|---|---|---|---|
| 2020-12-21 → 2022-08-15 | $6/mo ($72) | $8/mo ($96) | $12/mo ($144) | – | – | min qty 100–500, billed annually | [S1-007](http://web.archive.org/web/20201221154200/https://www.sentinelone.com/platform-packages/), [S1-010](http://web.archive.org/web/20210621152553/https://www.sentinelone.com/platform-packages/) |
| 2022-09-22 → 2023-10-03 | not shown | not shown | not shown | – | – | prices removed | [S1-014](http://web.archive.org/web/20220922152742/https://www.sentinelone.com/platform-packages/) |
| 2024-02-15 | $69.99 | $79.99 | $159.99 | $209.99 | call | retention 14/30/30 | [S1-016](http://web.archive.org/web/20240215211347/https://www.sentinelone.com/platform-packages/) |
| 2024-09-08 → 2025-02-03 | $69.99 | $79.99 | $159.99 | $209.99 | call | retention 14/90/90 | [S1-017](http://web.archive.org/web/20240908121548/https://www.sentinelone.com/platform-packages/) |
| 2025-03-05 | $69.99 | $79.99 | **$179.99** | **$229.99** | call | +12.5% / +9.5% | [S1-018](http://web.archive.org/web/20250305173057/https://www.sentinelone.com/platform-packages/) |
| 2025-06-16 | same | same | same "Includes Purple AI" | same "Includes Purple AI" | call "Includes Purple AI" | Agentic SOC = add-on | [S1-019](http://web.archive.org/web/20250616182411/https://www.sentinelone.com/platform-packages/) |
| 2026-10-05 | $69.99 (dropdown) | $79.99 (dropdown) | $179.99 | $229.99 | Contact Sales | 3 headline cards | [S1-001..005](http://web.archive.org/web/20261005104824/https://www.sentinelone.com/platform-packages/) |

- Changes (arithmetic): Core 72 → 69.99 = −2.8%. Control 96 → 79.99 = −16.7%. Complete 144 → 159.99 = +11.1%, → 179.99 = +12.5%; cumulative +25.0%. The Core-to-Complete multiple went from 2.0× to 2.57×.
- Financials: ARR $724.4M (FY24), $920.1M (FY25), $1,119.1M (FY26, +22%) — [S1-035](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf). $1,218.1M at Jul-2026 — [S1-037](https://s28.q4cdn.com/399982429/files/content_files/SentinelOne-Inc-Q2-27-10Q_filed.pdf). $1,276.1M (+21%) at Oct-2026, Q3 net new ARR $58M, Q3 revenue $314.7M — [S1-038](https://stockanalysis.com/news/sentinelone-q3-fy2027-earnings-outlook-raised/) (M, secondary report of the 2026-12-03 press release). $100k+ customers: 1,411 → 1,667 (+18%) → 1,715 at Jul-2026 (+13% YoY) — [S1-036](https://s28.q4cdn.com/399982429/files/content_files/SentinelOne-Inc-Q2-27-10Q_filed.pdf).
- Q4 FY26 call: net new ARR "record $64 million"; "dollar-based net retention rate ... 109%"; "gross margin ... 78%"; "over 60% ACV growth with our top 20 MSSP partners"; Purple AI "record attach rate of over 50% on licenses sold in Q4" — [S1-039](https://www.fool.com/earnings/call-transcripts/2026/03/12/sentinelone-s-q4-2026-earnings-call-transcript/). Purple attach was about 40% in Q3 FY25 (Dec 2024) — [S1-054](https://www.crnasia.com/news-network/2025/sentinelone-ceo-siem) (M).
- Q1 FY27 call: "Total ARR growth accelerated to 23%"; "$44 million in net new ARR ... 55% increase"; "ARR from Purple AI's end to end deployment can outgrow a customer's core endpoint footprint"; Flex >$200M TCV — [S1-040](https://www.fool.com/earnings/call-transcripts/2026/05/28/sentinelone-s-q1-2027-earnings-call-transcript/). The source flags a conflict: Q4 net new ARR was said to be "6% year-over-year growth" alongside 22% ARR growth. These are different metrics (net new ARR growth vs ARR growth), not a contradiction.
- 10-K statements on pricing: "we may be unable to effectively optimize our prices through increases or decreases ... increased pricing pressures"; competitors "may offer lower pricing than we do or bundle certain competing products and services at lower prices" — [S1-031](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf). Macro: "decline in usage and consumption patterns ... longer sales cycles, and deal downsizing" — [S1-032](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf).
- CrowdStrike outage (Jul 2024): CEO cited a "significant pipeline pickup" but warned that "sale cycles typically last nine to 12 months". No free-months or switch-offer terms were found — [S1-053](https://msspalert.com/news/sentinelone-ceo-talks-crowdstrike-outage-as-customers-look-at-alternatives). Q4 FY26: a seven-figure Cloudflare deal "to replace our closest competitor" (unnamed) — [S1-039](https://www.fool.com/earnings/call-transcripts/2026/03/12/sentinelone-s-q4-2026-earnings-call-transcript/).

### Inferences
- The Feb–Mar 2025 rise on Complete and Commercial came shortly before the Purple AI bundling (badge by Jun 2025). Our inference: the uplift paid for bundling the AI assistant. The CEO's framing "Complete AI bundle" (S1-039) supports this.
- Pulling list prices in Aug–Sep 2022 lines up with the macro "deal downsizing" language and a sales-led enterprise push. Bringing them back in 2024 with a 5–100 seat band signals a renewed SMB and channel push (our inference).
- $100k+ customer growth (+13%) is slower than ARR growth (~21%). Expansion within existing accounts (modules, Purple AI, data) is carrying growth, consistent with Flex and credits.

### Gaps
- ASP per endpoint and the discount mix are not disclosed. Searched: 10-K, 10-Q, Q4 FY26 and Q1 FY27 transcripts.
- The exact launch date of Flex is uncertain. A secondary source says FY2025 launch, while the CEO's "3 quarters" (May 2026) implies roughly Q2 FY26 (mid-2025). Treat as mid-2025 (M).

---

## F. Why ladder (each step: quote+URL or "our inference")

### Takeaway
All five commercial choices aim at one thing: grow ARR per customer beyond the endpoint seat count while the seat price itself stays defended. Evidence: the CEO says Purple AI ARR "can outgrow a customer's core endpoint footprint" (S1-040), and the 10-K flags pricing pressure (S1-031).

### Cited Findings
**F1. Why a five-rung tier ladder with EDR gated at Complete?**
1. Why gate EDR? It separates AV-replacement buyers (Core: "replace antivirus tools") from EDR buyers (Complete: "flagship") — [S1-030](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf).
2. Why separate those buyers? To land low and expand: "land-and-expand strategy remains a driver" — [10-K](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf).
3. Why does expansion matter so much? Most growth comes from the installed base: "growth in the ARR of existing customers from additional purchases" — [S1-036](https://s28.q4cdn.com/399982429/files/content_files/SentinelOne-Inc-Q2-27-10Q_filed.pdf).
4. Why add Commercial and Enterprise above Complete (2024)? To sell identity, retention and services in one SKU instead of modules. Our inference, based on the 10-K wording "as well as cost-effective services" (S1-030).
5. Why hide Core and Control in 2026? To move the entry anchor to Complete at $179.99, where Purple AI is included. Our inference from the Oct 2026 page layout (S1-001) and the CEO's "Complete AI bundle" (S1-039).

**F2. Why Purple AI as add-on (2024) → bundled into Complete (2025) → metered credits (2026)?**
1. Why bundle the assistant? To drive adoption: attach rose from ~40% (Dec 2024, S1-054) to "over 50% on licenses sold in Q4" (S1-039).
2. Why does adoption matter? Purple AI is the basis for consumption expansion: "Usage based metering creates a natural growth engine ... as customers expand their use of ... security data lake and Purple AI" — [S1-040](https://www.fool.com/earnings/call-transcripts/2026/05/28/sentinelone-s-q1-2027-earnings-call-transcript/).
3. Why meter agentic investigations rather than bundle them? Each investigation calls third-party models ("combining Anthropic PBC's Claude, OpenAI Group PBC's GPT and SentinelOne's own 'Ultraviolet' models") — [S1-027](https://siliconangle.com/2026/06/17/sentinelone-turns-purple-ai-loose-investigate-threats/). Variable inference cost suggests variable price (our inference).
4. Why protect margin? The 10-K warns that AI "may negatively impact our gross margins" — [10-K](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf). Q4 gross margin was 78% (S1-039).
5. Why call the unit "credits" rather than a per-investigation price? So the unit can be reused across features ("may be applied to other eligible AI features"; "pricing ... subject to change") — [S1-025](http://web.archive.org/web/20260803143229/https://www.sentinelone.com/notice/purple-ai/). This gives price flexibility without re-papering contracts (our inference).

**F3. Why price data on ingest (with 10 GB/day included)?**
1. Why include 10 GB/day? To seed AI SIEM adoption inside the endpoint base (S1-015, S1-052).
2. Why seed SIEM? CEO: "rising demand for our AI SIEM"; aim to "make the SIEM something that is less mandatory" — [S1-039](https://www.fool.com/earnings/call-transcripts/2026/03/12/sentinelone-s-q4-2026-earnings-call-transcript/).
3. Why ingest-based? Data volume grows faster than endpoint count, so revenue scales with telemetry. Our inference, supported by "ARR ... can outgrow a customer's core endpoint footprint" (S1-040).
4. Why monthly-average billing? To counter the incumbent "SIEM bill shock" objection (vendor page, S1-052). Displacing Splunk-type SIEMs is our inference.
5. Why the $125k AWS entry? It points AI SIEM at enterprise budgets and lets buyers use marketplace commitments (S1-024). Our inference.

**F4. Why MSP channel pricing (Pax8 single SKU, multi-tenant)?**
1. Why a single SKU? "intended to streamline licensing for partners, simplify billing for end customers" — [S1-028](https://securitybrief.co.uk/story/sentinelone-brings-ai-powered-security-to-smbs-via-pax8-launch).
2. Why MSPs at all? "Substantially all of our sales are fulfilled through our channel partners" — [S1-034](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf).
3. Why do they matter now? "over 60% ACV growth with our top 20 MSSP partners"; "MSP partners are standardizing on SentinelOne" — [S1-039](https://www.fool.com/earnings/call-transcripts/2026/03/12/sentinelone-s-q4-2026-earnings-call-transcript/).
4. Why bundle managed hunting into the MSP SKU? SMBs lack SOC staff. Our inference, consistent with "enterprise-grade AI defense to small and mid-sized businesses" (S1-028).
5. Why per-endpoint monthly? It matches MSP billing (per seat, monthly) and Pax8 marketplace economics (our inference).

**F5. Why displacement plays (CrowdStrike outage, "closest competitor")?**
1. Why lean on the outage? Customers sought vendor diversity: "significant pipeline pickup" — [S1-053](https://msspalert.com/news/sentinelone-ceo-talks-crowdstrike-outage-as-customers-look-at-alternatives).
2. Why no public switch offer? Sales cycles are "nine to 12 months" (S1-053), so discounts are negotiated deal by deal (our inference).
3. Why negotiate privately? It keeps the public list price intact while the partner price "shall control" (S1-006).
4. Why protect list? The 10-K cites "increased pricing pressures" and lower-priced bundling by larger competitors (S1-031).
5. Why compete on bundle, not price? Bundling Purple AI and services (e.g., the Cloudflare deal "included endpoint security, Purple, and our Wayfinder Elite services", S1-039) raises the value per dollar without cutting the seat price (our inference).

### Inferences
- Taken together: SentinelOne has moved from a seat-price war to "seat plus meters". The list seat price is held (Core has been unchanged since 2024). Value is added through AI and services, and AI and data are monetised through consumption.

### Gaps
- No primary statement explains the 2022 removal of public prices or the 2025 rise. Searched: transcripts (FY26 Q4, FY27 Q1), 10-K, press.

---

## G. Buyer side: gains, losses, complaints, total cost

### Takeaway
Buyers gained a public, comparable list price (5–100 seats), Purple AI included from Complete, PAYG via AWS, and an MSP-friendly SKU. They lost price transparency above 100 seats and gained a new variable AI meter (credits) that can exceed the seat cost. Retention on Complete is still only 14 days.

### Cited Findings
- Gains: "Includes Purple AI" at no extra line item on Complete and above since mid-2025 — [S1-019](http://web.archive.org/web/20250616182411/https://www.sentinelone.com/platform-packages/). PAYG at $13/mo including Purple AI and support — [S1-021](https://aws.amazon.com/marketplace/pp/prodview-5voek5zej3c4e). Minimum shown is 5 workstations (it was 100–500) — [S1-006](http://web.archive.org/web/20261005104824/https://www.sentinelone.com/platform-packages/), [S1-010](http://web.archive.org/web/20210621152553/https://www.sentinelone.com/platform-packages/).
- Losses: Complete list up 25% since 2020 (E). The 14-day retention on Complete is unchanged since 2021 (S1-013, S1-003). Credits are "Non-Refundable" and "forfeit[ed]" on expiry or lapse (S1-025). Agentic SOC is an add-on below Enterprise (S1-020).
- CEO on value: "If you are using one of these things, you are actually saving money, and the economics are favorable for customers" — [S1-039](https://www.fool.com/earnings/call-transcripts/2026/03/12/sentinelone-s-q4-2026-earnings-call-transcript/).
- 10-K: customers are downsizing deals and consumption is declining at some large enterprises (S1-032). This is buyer-side cost pressure.
- A G2 reviewer notes that extended data retention is an add-on (reported in the AWS listing fetch, S1-021 context; L).

**TCO example (ESTIMATE):** 250-endpoint company on Commercial at Vendr-like 16% off = $48,298/yr (D). Add Agentic Investigations at 10/day × 365 × 80 credits × $0.036 per credit (overage rate) = 10 × 365 × $28.80 = **$105,120/yr**, i.e. 2.2× the seat licence. With MDR add-on at an estimated $17–50/ep/yr (L, S1-056): +$4,250–$12,500. Prepaid credit packs are presumably cheaper but not public.

### Inferences
- The credit meter is the new cost risk. Admins must enable overage, and auto-triage on "eligible incoming alerts" can scale with alert volume (S1-025). Budget predictability is the likely complaint (our inference). Flex "cost visibility" is positioned as the answer (S1-040).

### Gaps
- Systematic G2 or Gartner Peer Insights pricing complaints were not harvested. r/msp and r/sysadmin are blocked to the search tool (reddit.com not accessible). Searched: Capterra comparisons (no price comments retrieved), Vendr, CostBench.
- May 2025 service outage as a buyer-risk factor: Axios reported "services restored after hours-long outage" (2025-05-29), seen only in a search listing and not fetched ([Axios](https://www.axios.com/2025/05/29/sentinelone-outage-cybersecurity-update)) (L).

---

## H. India and SMB

### Takeaway
No INR list price or GeM listing that names SentinelOne was found. India is served through distributors (Redington from 2026, iValue) and a Mumbai cloud region (2023), and pricing is partner-set in USD terms. SMB access has improved: 5-seat list band, Pax8 Managed AI Defense, AWS PAYG, and an "SMB & Startups" solution page.

### Cited Findings
- Redington signed to distribute SentinelOne in India for managed and recurring security practices (2026) — [S1-050](https://www.crnasia.com/india/news/2026/redington-adds-sentinelone-to-help-partners-build-managed-security-and-recurring-services-practices); iValue cited as an Indian partner ([CRN India](https://www.crn.in/?p=46463), M). Mumbai datacenter (Jul 2023) for in-country log residency — [BusinessWire](https://www.businesswire.com/news/home/20230713274739/en/SentinelOne-Bolsters-Indias-Cyber-Defenses).
- GeM: EDR and endpoint catalogues are vendor-neutral and carry local-content rules ("Minimum 50% and 20% Local Content required for qualifying as Class 1 and Class 2 Local Supplier") — [S1-051](https://bidplus.gem.gov.in/bidding/bid/showCatalogue/B6laQ1O3f97Rd0KVQfetEWFs8YqVGB3kK1dECQdp2q4). No SentinelOne-named bid was found.
- Pricing page: USD only; "may not be available in your region or through a specific authorized partner" — [S1-006](http://web.archive.org/web/20261005104824/https://www.sentinelone.com/platform-packages/).
- SMB: "SMB & Startups — Enterprise-Grade Defense for Fast Teams" appears in the Oct 2026 navigation — [S1-001 capture](http://web.archive.org/web/20261005104824/https://www.sentinelone.com/platform-packages/). Pax8 Managed AI Defense for "small and mid-sized businesses" — [S1-028](https://www.sentinelone.com/press/sentinelone-to-bring-enterprise-grade-ai-defense-to-small-and-mid-sized-businesses-through-the-pax8-marketplace/). Management says "Our move upmarket continues to yield excellent results" — [S1-040](https://www.fool.com/earnings/call-transcripts/2026/05/28/sentinelone-s-q1-2027-earnings-call-transcript/).

### Inferences
- For Quick Heal/Seqrite: SentinelOne's cheapest list EDR (Complete, $179.99 ≈ ₹15,000/ep/yr at ₹84/USD, an illustrative FX assumption) sits far above Indian SMB price points. GeM's local-content clauses structurally disadvantage a US vendor in Indian public tenders. Both are our inference; the INR conversion is arithmetic only, not an observed price.
- The company is moving upmarket (S1-040) while using MSP and marketplace channels for SMB. Direct Indian SMB competition is therefore likely to come through MSSPs and distributors rather than list price (our inference).

### Gaps
- INR price lists, Redington/iValue price books, GeM catalogue entries, and Indian street prices: not public. Searched: GeM bid portal via search, CRN India, Analytics India Mag, Capterra.in, the sentinelone.com India press release.
