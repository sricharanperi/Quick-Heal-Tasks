# Seqrite (Quick Heal Technologies): enterprise endpoint pricing, licensing and bundling, as of 7 Dec 2026

How to read this file:
- **Register IDs** (SQ-xxx) refer to `research/pricing/sources_seqrite.csv` (64 rows). Local copies are in `research/pricing/evidence/seqrite/`, named by ID.
- **Prices are in INR** unless marked otherwise. Where the source does not say whether GST is included, the price is shown as given. GST in India is 18%.
- **Labels.** "Our inference" marks reasoning that no source states. "Estimate" marks a number we calculated, with the arithmetic shown.
- **Biggest new finding.** seqrite.com published a first-party per-endpoint price list (MRP plus a "website price @30% discount") and a self-serve checkout for most of 2025. Both were removed between Dec 2025 and Apr 2026 (SQ-004 to SQ-007). The baseline deep-dive said Seqrite pricing had always been opaque. That was true only from 2026.

---

## A. Inventory and naming: every current edition and SKU, plus renamed and retired names

### Takeaway
- **What is sold today.** Seqrite sells about 20 named SKUs. They fall into three groups:
  - On-prem EPP: 5 editions plus SOHO.
  - Cloud EPP: 3 editions.
  - Separately quoted products: EDR, XDR, MDR, ZTNA, MDM/BYOD, Data Privacy, NOVA, MAP, Threat Intel, DRPS, RRaaS, MSSP Portal and CSM.
- **The "Hawkk" naming ran FY22 to Apr 2024.** It was then dropped for generic category names ("Seqrite XDR").
- **Two SKUs appear only in channel catalogues:**
  - The government **"Seqrite EPS Cloud Premium + XDR Bundle"**, found on GeM.
  - The FastSpring paths "Regular" (1 year) and "Standard" (3 years).

### Cited findings

**Current edition and SKU list**

| Family | Current name (Dec 2026) | Earlier or alternate names, with dates | Evidence |
|---|---|---|---|
| On-prem EPP | SME, Business, Total, Enterprise Suite, EDR (the EDR tier first appears in the 2025 matrix) | 2020: "Endpoint Security SME / Business / Total / Enterprise Suite", 4 editions, no EDR tier. 2017: "EPS Business Plus" (IISER tender). The docs table merges "Business Total" into one column | SQ-001, SQ-052, SQ-018, SQ-023 |
| On-prem versions | EPP 9.0, 8.6, 8.5, 8.4, 8.3 (renamed "Endpoint **Protection**" from 8.3). "Endpoint **Security**" 8.2 and 7.6 are still documented | EPS 7.0: end of sale 12 Sep 2023. EPS 7.2: end of sale 18 Jan 2024. Live tenders still name "EPS 7.6 Total" (2024) | SQ-032, SQ-030, SQ-031, SQ-013, SQ-017 |
| Cloud EPP | EPP Cloud Standard, Advanced, Premium. Called "EPS Cloud" on GeM and in tenders, "EPP CLD" on AWS | Standard/Advanced/Premium has been unchanged since at least Oct 2020. Techjockey still shows legacy "Business ₹9,900 / SME ₹5,700" cloud text | SQ-003, SQ-052, SQ-008, SQ-012, SQ-041 |
| Small business | SOHO Total Edition: 100 or fewer endpoints, Windows only, cloud or on-prem fixed at activation | Not in the 2025 nav. Present in 2026 docs and nav (launch date not found) | SQ-021, SQ-022 |
| EDR | Seqrite EDR (Cloud), "EDR Prime" (on-prem), "EDR Platform" (on-prem docs) | HawkkHunt, launched as a beta in FY22 | SQ-032, SQ-046 |
| XDR | Seqrite XDR (v3.0, Apr 2026 per the deep-dive) | HawkkHunt XDR, then HawkkHunt XDR 2.0. Renamed in the XDR 2.1.5 release notes, 6 Apr 2024 | SQ-027 |
| MDR | Seqrite MDR | HawkkWatch MDR, launched 22 May 2023 "as an add-on to HawkkHunt XDR" | SQ-025, SQ-026 |
| Central console | Seqrite Centralized Security Management (CSM) | HawkkEye: FY22 beta, "centralized security management platform" ([docs](https://docs.seqrite.com/?p=18579), per the deep-dive) | SQ-046, SQ-028 |
| ZTNA | Seqrite ZTNA: Trial, Standard and Enterprise editions | HawkkProtect / "ZTUA". A homepage case study still says "SEQRITE HawkkProtect ZTUA" in Dec 2026 | SQ-029, SQ-028, SQ-026b |
| Mobile | Seqrite MDM (Standard/Advanced variants per docs search) and BYOD | mSuite, then "Enterprise Mobility Management" and "Workspace" (Feb 2025 nav), then "Mobile Device Management" and "BYOD" (2026 nav) | SQ-028, SQ-004 file nav vs SQ-001 file nav |
| Agent | Seqrite Universal Agent: "single deployment workflow for EPP + EDR/XDR + ZTNA + DP" | Not found before 2026 | SQ-053 |
| Data privacy | Seqrite Data Privacy (cloud and on-prem) and NOVA Data Privacy (Lite / Essentials / Professional) | HawkkScan (in the MSSP datasheet). Its mapping to Data Privacy is our inference | SQ-020, SQ-028 |
| Multi-tenant | MSSP Portal: "any combination" of products | Built on HawkkEye | SQ-028 |
| Services | Threat Intel, DRPS, RRaaS, DPDP Compliance, MDR, awareness training | DRPS and RRaaS launched Dec 2025 (deep-dive) | SQ-001 nav |
| Channel-only SKUs | "Seqrite EPS Cloud Premium + XDR Bundle" (GeM, 2026). FastSpring paths `seqrite-endpoint-security-sme-regular-1-year`, `eps-standard-business`, `seqrite-endpoint-security-cloud-regular-1-year`. SKU codes CLR/CLS/CIR/CIS/CTR/CTS/CENR/CENS. Reseller SKUs SBE25S and STE25R | Not visible on seqrite.com product pages | SQ-016, SQ-007, SQ-004a–h, SQ-035 |

**What the names signal**
- **"Regular" means a 1-year term and "Standard" means a 3-year term.** Seqrite's price chart uses these words for term, not tier (SQ-004). This clashes with the cloud tier also called "Standard", which is a source of buyer confusion (our inference).
- **Why "Hawkk" was dropped.** Seqrite said the names were dropped "to align with industry standards, offering users a clearer understanding" (SQ-027). The brand refresh came on 8 Apr 2024 (SQ-026).
- **The EPS-to-EPP rename tracks the 8.3 platform.** "Endpoint Security" ends at 8.2; "Endpoint Protection" starts at 8.3 (SQ-032).

### Inferences
- **The 7.0 and 7.2 end-of-sale notices force a paid move.** They pushed the installed base onto 8.x EPP, which is where the EDR tier, XDR Connector and add-ons live (SQ-030, SQ-031, SQ-054).
- **Old 7.6 names are still in procurement.** Government renewals in 2024 still specified "EPS 7.6 Total", so legacy SKUs live on in government buying long after they leave the website.

### Gaps
- **SOHO and NOVA launch dates.** Not public. Searched: seqrite.com newsroom, docs, Wayback nav (Feb 2025 has neither).
- **HawkkScan's successor name.** Not public. Searched: rebrand page (it now redirects to the homepage, SQ-026b), MSSP datasheet, search engines.
- **MDM Standard vs Advanced contents.** Docs search snippet only; not verified.

---

## B. Contents: feature-by-edition matrix, what is held back, cheapest path to EDR and MDR, retention and support

### Takeaway
- **On-prem is a clean five-step ladder.** Each step adds a control family:
  - SME: core protection.
  - Business: adds control and visibility.
  - Total: adds application control and patching.
  - Enterprise Suite: adds encryption, SaaS access control and DLP.
  - EDR: adds hunting.
- **Add-ons.** DLP is an add-on on Business and Total. File Sandboxing is an add-on everywhere.
- **Cheapest path to EDR.** On-prem, it is the top edition ("EDR"). In the cloud, it is a separate EDR or XDR SKU.
- **Cheapest path to MDR.** MDR is sold only on top of XDR.

### Cited findings

**On-prem EPP matrix, live Dec 2026 (SQ-001)**

Y = included, — = not available.

| Feature | SME | Business | Total | Ent. Suite | EDR |
|---|---|---|---|---|---|
| Core (AV, IDS/IPS, email, phishing, browsing, SMS notification, vulnerability scan, roaming, firewall), anti-ransomware, multi-site, central quarantine | Y | Y | Y | Y | Y |
| Asset management, web filtering, advanced device control, SIEM integration, 3rd-party AV remover | — | Y | Y | Y | Y |
| Application control (blocklist and safelist), file activity monitoring, patch management | — | — | Y | Y | Y |
| YouTube / Google / Microsoft* access control, disk encryption management, Secure API | — | — | — | Y | Y |
| Rapid query, automated IoC, real-time IoC, Enterprise File Search, Remote Shell* | — | — | — | — | Y |
| DLP | — | add-on | add-on | Y | Y |
| File Sandboxing | — | add-on | add-on | add-on | add-on |

*v8.6 only. DLP Shadow Copy is also v8.6 only. The XDR Connector links on-prem EPP to cloud XDR (SQ-054).

**Cloud EPP matrix, live Dec 2026 (SQ-003)**
- **Standard:** AV, anti-ransomware, email, IDS/IPS, firewall, browsing, phishing, 3rd-party AV remover, vulnerability scan, SIEM, virtual patch, quarantine.
- **Advanced:** adds spam, web filtering, advanced device control, and application control (blocklist and safelist).
- **Premium:** adds disk encryption, asset management, tune-up, YouTube/Google/Microsoft access control, and patch management.
- **Add-on packs:** DLP and File Sandboxing, on Advanced and Premium only.
- **AWS mirrors this.** Premium is listed with DLP Pack and Sandbox Pack add-ons; DLP units must be no more than the EPP endpoints (SQ-008 to SQ-010).

**How the matrix changed (2020 → 2025 → 2026)**
- **2020 (SQ-052):**
  - DLP existed only in Enterprise Suite.
  - There was no EDR tier, no SIEM row, and no sandbox.
  - Cloud Advanced and Premium had a "DLP Add On Pack".
- **Feb 2025 (SQ-004 file):**
  - EDR tier added.
  - DLP became an add-on for Business and Total (so it was sold down-ladder).
  - File Sandboxing added as an add-on.
  - SIEM added to Business.
- **Dec 2026 (SQ-001):**
  - Secure API and Microsoft Access Control added to Enterprise Suite.
  - Remote Shell added to the EDR tier.
  - Centralized Quarantine and the 3rd-party AV remover pushed down to SME and Business.
  - "Tuneup" dropped from the on-prem table.

**SOHO Total Edition (SQ-022, SQ-023)**
- **Contents:** asset management, spam, device control, application control, tune-up and encryption, plus a "Basic DLP (Add-on)".
- **Not included:** SIEM, file activity monitoring and patch management.
- **Limits:** 100 or fewer endpoints, Windows only.

**What is held back**
- **Encryption and SaaS access control** are held for Enterprise Suite on-prem and Premium in the cloud (SQ-001, SQ-003).
- **Patch management** needs Total on-prem or Premium in the cloud.
- **DLP and sandbox** are paid add-ons below Enterprise Suite, and always paid add-ons in the cloud.
- **Hunting features** (IoC, query, EFS) appear only in the EDR edition.

**Cheapest path to EDR**
- **On-prem:** buy the "EDR" edition, the top of the ladder. It is not separable from Enterprise Suite features (SQ-001). It was never in the 2025 public price chart, which went only to Enterprise Suite (SQ-004).
- **Cloud:** buy Seqrite EDR Cloud or XDR as a separate SKU. No public price.
- **Government:** buys the "EPS Cloud Premium + XDR Bundle" (SQ-016). The NECTAR bid prices XDR on its own at an estimated ₹2,799 per endpoint for 3 years (SQ-015, estimate).

**Cheapest path to MDR**
- MDR "acts promptly on suspicious activities reported in Seqrite XDR" (SQ-024). It was launched "as an add-on to HawkkHunt XDR" (SQ-025).
- So the minimum stack is EPP + XDR + MDR. There is no EPP+MDR or EDR+MDR path.

**Retention and support**
- **Lifecycle after end of sale** (SQ-030, SQ-031):
  - Software maintenance ends about 8–11 months later.
  - On-ground support ends about 2 years later.
  - Phone and remote support ends about 3 years later.
- **XDR and EDR telemetry retention** is not published on the pages fetched.

### Inferences
- **The ladder is built around compliance-relevant controls.** Encryption, DLP and patching sit at the top, so DPDP readiness becomes the upsell trigger.
- **Moving DLP to an add-on from Business up (2020 → 2025) widened the market.** DLP could be sold without forcing an Enterprise Suite upgrade.

### Gaps
- **EDR, XDR and MDR data retention, SLAs and MDR tiers.** Not public. Searched: seqrite.com MDR, XDR and EDR pages, FAQs page (accordion content not in HTML), datasheets, docs.
- **Cloud EDR vs XDR feature split.** Not public as a matrix.

---

## C. Licensing mechanics

### Takeaway
- **Unit and term.** Licences are per endpoint, on 1-year ("Regular") or 3-year ("Standard") terms.
- **Pricing structure.** There are volume slabs of 1–50 and 51–100; above 100, pricing is by quote. Packs come in multiples of 5. GeM has a 25-unit minimum.
- **Channel.** Purchase is now channel-only. First-party checkout existed only for SME, Business and Cloud Standard, and only up to 100 endpoints, until late 2025.

### Cited findings
- **Unit.** "Licencing Option Per Endpoint" on GeM for EPP Cloud Premium and XDR (SQ-012, SQ-015). AWS counts units per endpoint (SQ-008). Resellers sell "N user" packs (SQ-035), so "user" and "endpoint" are used interchangeably in the channel.
- **Terms.** 1 year (Regular) or 3 years (Standard) (SQ-004). AWS sells 12-month contracts only (SQ-008). ZTNA is sold on 1-year or 3-year terms (SQ-029). GeM XDR is a "3 Year Subscription" (SQ-015).
- **Pack sizes.** The 2025 checkout offered 5 to 100 endpoints in steps of 5 (SQ-004j). Resellers sell 5, 10, 15 and 25-user packs (SQ-035). GeM sets a minimum of 25 per consignee (SQ-012). One partner says the "minimum purchase is typically 10 endpoints" (SQ-044, low confidence).
- **Volume slabs.** 1–50 and 51–100 are the only published slabs. The 51–100 slab is 4–8% cheaper (SQ-004).
- **Multi-year discount.** The 3-year MRP is 2.44–2.53 times the 1-year MRP, about 16–19% off per year (arithmetic on SQ-004: Total 4,250 ÷ 1,700 = 2.50; Business 3,050 ÷ 1,250 = 2.44; SME 2,400 ÷ 950 = 2.53; Enterprise Suite 6,300 ÷ 2,550 = 2.47).
- **New vs renewal.** Reseller SKUs are labelled "NEW & RENEWAL PACK" at one price (SQ-038). Government renewals are bid separately and name the brand (SQ-013, SQ-016, SQ-017). No separate renewal price list was found.
- **Upgrades.** A partner says upgrades are pro-rata (SQ-044, low confidence).
- **Servers.** No separate server price in the 2025 chart. GeM lists Windows Server among the supported operating systems under the same per-endpoint licence (SQ-012). Separate server SKUs are not public.
- **Add-on licensing.** DLP and Sandbox are add-on packs, capped at the EPP endpoint count (SQ-009, SQ-010). ZTNA network-app (TCP/UDP) access is an "additional license pack" (SQ-029).
- **MSSP.** A multi-tenant portal across any product combination (SQ-028). The commercial model (pay-as-you-go vs term) is not public.
- **Channel-only purchase.** Dec 2026 product pages carry only "Enquire" or "Contact Sales" (SQ-002, SQ-024). Checkout was removed from the cloud page between 13 Sep and 11 Dec 2025 (SQ-007), and from the on-prem page between 5 Dec 2025 and 18 Apr 2026 (SQ-005, SQ-006).
- **Refunds.** AWS: "non-refundable under any circumstances" (SQ-011).

### Licensing-structure diagram

```
                        SEQRITE LICENSING (Dec 2026)
                        unit = per endpoint · term = 1 yr ("Regular") / 3 yr ("Standard")

 ON-PREM EPP (v8.x/9.0 server)                  CLOUD EPP (SaaS, CSM console)
 ┌──────────────────────────────┐               ┌────────────────────────────┐
 │ EDR edition (IoC, query, EFS,│               │ Premium  (encryption,      │
 │  remote shell) ─ quote only  │               │  patch, asset, SaaS ctrl)  │──► AWS $24.99/yr
 ├──────────────────────────────┤               ├────────────────────────────┤    GeM ₹1,003/yr (min 25)
 │ Enterprise Suite (+encrypt,  │ MRP '25 ₹2,550│ Advanced (web/device/app)  │
 │  SaaS ctrl, Secure API, DLP) │               ├────────────────────────────┤
 ├──────────────────────────────┤               │ Standard (core)            │
 │ Total (+app ctrl, patch, FAM)│ MRP '25 ₹1,700└────────────┬───────────────┘
 ├──────────────────────────────┤                    add-on packs: DLP ($9.99 AWS) · Sandbox ($0.25 AWS)
 │ Business (+asset, web, device│ MRP '25 ₹1,250
 │  control, SIEM)              │   add-ons: DLP, Sandbox
 ├──────────────────────────────┤
 │ SME (core)                   │ MRP '25 ₹950
 └──────────────────────────────┘
 SOHO Total Edition: ≤100 endpoints, Windows only, cloud OR on-prem chosen at activation
             │ XDR Connector                           │ Seqrite Universal Agent (EPP+EDR/XDR+ZTNA+DP)
             ▼                                          ▼
     ┌──────────────── SEPARATE SKUs, quote only ─────────────────┐
     │ EDR Cloud │ XDR (3.0) ──► MDR (add-on, needs XDR)            │
     │ ZTNA: Trial 30d / Standard / Enterprise (+TCP/UDP pack)      │
     │ MDM / BYOD │ Data Privacy │ NOVA Lite (₹15,000 store) / Ess. / Pro │
     │ Threat Intel │ DRPS │ RRaaS │ MAP │ DPDP compliance services   │
     └──────────────────────────────────────────────────────────────┘
     Government bundle on GeM: "EPS Cloud Premium + XDR Bundle"
     Management plane: Centralized Security Management (ex-HawkkEye) · MSSP Portal (multi-tenant)
     Routes to buy: partner (Elite/Gold/Business) · VAD M.Tech · GeM resellers · AWS Marketplace · e-commerce packs
```

### Inferences
- **Slabs that stop at 100 endpoints show who self-serve was for.** It targeted SMBs. Everything above 100 endpoints was always partner-quoted.
- **The single "new & renewal" pack price** suggests no structural renewal uplift or discount in the SMB channel.

### Gaps
- **Server licence price, MSSP commercial model, renewal-vs-new price difference, and minimum packs for EDR/XDR/ZTNA.** Not public. Searched: seqrite.com product pages and FAQs, datasheets (MSSP, ZTNA, SOHO), docs, AWS, GeM, reseller sites.

---

## D. Price

### Takeaway
- **Per endpoint per year, Seqrite EPP costs about:**
  - ₹950–2,550 at list (2025 MRP).
  - ₹665–1,785 at the old website price.
  - ₹560–870 on the street, including GST, for SME, Business and Total packs.
  - ₹686 in a 2024 government renewal (EPS Total).
  - ₹1,003 on the GeM catalogue (Cloud Premium).
  - US$24.99 on AWS (Cloud Premium).
- **No public price exists for EDR, XDR, MDR, ZTNA, MDM, Data Privacy or SOHO.** The one exception is a government XDR estimate of about ₹933 per endpoint per year.

### Cited findings

**1. First-party list: seqrite.com price chart, live Feb–Dec 2025, removed by Apr 2026 (SQ-004, SQ-005, SQ-006)**

₹ per endpoint. "Web" is the "Website price @30% discount" column.

| Edition | 1 yr MRP (1–50) | 1 yr web | 1 yr MRP (51–100) | 1 yr web | 3 yr MRP (1–50) | 3 yr web | 3 yr MRP (51–100) | 3 yr web |
|---|---|---|---|---|---|---|---|---|
| SME | 950 | 665 | 900 | 684* | 2,400 | 1,680 | 2,300 | 1,610 |
| Business | 1,250 | 875 | 1,150 | 805 | 3,050 | 2,135 | 2,900 | 2,030 |
| Total | 1,700 | 1,190 | 1,600 | 1,120 | 4,250 | 2,975 | 4,050 | 2,835 |
| Enterprise Suite | 2,550 | 1,785 | 2,400 | 1,680 | 6,300 | 4,410 | 6,000 | 4,200 |

\*Source error: 30% off ₹900 is ₹630 (SQ-004i).

The chart does not say whether GST is included. Only SME and Business had "Buy Now"; Total and Enterprise Suite showed "NA Enquire" (SQ-004j).

**2. Cloud EPP list (secondary; probably mirrors first-party MRP)**
- **Techjockey prices, excluding tax** (SQ-041):

| Edition | 1 year | 3 years |
|---|---|---|
| Standard | ₹1,600 | ₹4,000 |
| Advanced | ₹1,800 | ₹4,500 |
| Premium | ₹2,050 | ₹5,050 |

- **Why we treat these as near-first-party.** Techjockey's on-prem figures match Seqrite's 2025 MRP exactly (₹950 / 1,250 / 2,550 / 2,400 / 3,050 / 6,300) (SQ-040).
- **What was captured first-party.** Seqrite's own cloud checkout sold Standard only, and its price loaded by script, so it was not captured (SQ-007).

**3. Marketplace**
- **AWS:** EPP Cloud Premium **$24.99** per endpoint per 12 months; DLP Pack **$9.99**; Sandbox Pack **$0.25**; free trial (SQ-008 to SQ-011).
  - $24.99 at an assumed ₹82–88 per US$ is about ₹2,050–2,200, roughly the Techjockey ₹2,050 MRP. That points to one global list price (our inference).
- **No other AWS Seqrite listing was found.** No Azure or GCP listing either. Searched: AWS search results, Azure/GCP web search.

**4. Government (GeM and tenders)**
- **GeM catalogue:** EPP Cloud Premium 1 year **₹1,003** per endpoint, minimum 25, MII 100%, "MeitY Empanelled Public Cloud-SaaS", 120 in stock, sold by OEM-verified resellers (SQ-012). That is 49% of the ₹2,050 MRP.
- **GeM bid GEM/2024/B/5423227** (Ministry of Ports, Shipping and Waterways, closed 30 Sep 2024): renewal of EPS 7.6 Total.
  - The contract lines are 380 × ₹260,680 and 1,250 × ₹857,500, which is **₹686 per licence for 1 year**. The contract value is ₹1,118,180 = 1,630 × ₹686, which reconciles exactly (SQ-013).
  - The financial evaluation on the same page shows an L1 of ₹947,610.17, which does not reconcile (SQ-014, conflict, low confidence).
  - All three bidders offered Quick Heal/Seqrite.
- **NECTAR (DST) GeM XDR bid**, dated 21 Aug 2026: 120 endpoints, 3-year subscription, estimated bid value ₹335,881.20 (SQ-015).
  - That is ₹2,799 per endpoint for 3 years, or about ₹933 per endpoint per year (estimate).
  - Bidders said the estimate "appears to be significantly lower than the prevailing market rate". NECTAR set no ceiling (SQ-016).
  - These are renewals of a "Seqrite EPS Cloud Premium + XDR Bundle".
- **West Bengal:** EPS Total 7.6, 555 nodes, 1 year, Aug 2024. Value "refer document", not public (SQ-017).

**5. Reseller and e-commerce (secondary; actual selling listings)**
- **LT Online Store,** including 18% GST (SQ-035):

| Edition | 5 u × 1 y | 10 u × 1 y | 15 u × 1 y | 25 u × 1 y | 5 u × 3 y | 10 u × 3 y | 15 u × 3 y | 25 u × 3 y |
|---|---|---|---|---|---|---|---|---|
| Business | — | 6,650 | 9,990 | 19,380 | — | 14,250 | 21,390 | 38,290 |
| Total | 4,020 | 8,700 | — | 19,100 | 8,040 | 17,450 | — | 41,500 |

  - Per user per year, including GST: Total 25u × 1y = ₹764; Total 25u × 3y = ₹553; Business 10u × 1y = ₹665.
  - Anomaly: 25u × 1y Business (₹19,380) costs more than Total (₹19,100).
  - The store's MRPs (e.g. 10u × 1y Total ₹21,250 = ₹2,125 per user) do not match Seqrite's MRP (₹1,700). Treat reseller "MRP" as unreliable.
- **live-tech.in:** Business 10u × 1y ₹7,849 (SQ-038).
- **Visionforsoft:** SME ₹1,249–4,999; Total ₹7,999–45,890, including GST (SQ-039).
- **Amazon.in** (search snippets only; the pages returned a captcha):
  - Business 5u × 1y ₹4,300; 10u × 1y ₹8,300; 10u × 3y ₹19,990.
  - "Complete" 10u × 1y ₹11,500 (MRP ₹17,000).
  - (SQ-042, low confidence.)
- **IndiaMART 3F Magnus:** Total 5u × 3y ₹7,900 (snippet; SQ-045, low confidence).
- **Techjockey:** "EPS Total Standard (10 users for 3 years)" ₹19,700, excluding tax, or ₹657 per user per year (SQ-040).
- **Flipkart:** not re-verified. The deep-dive cites a "Seqrite Ultimate Security 10 user 3 years" URL, which looks like a consumer-class SKU.

**6. Street and estimates**
- **Cynet:** SME $150 and Business $195 per year for 5 endpoints, i.e. $30 and $39 per endpoint (SQ-043, low confidence).
- **PeerSpot reviewer:** about $55 per licence per year (SQ-056, low confidence).
- **Cloudfy snippet:** "Antivirus from ₹550/user/yr, Total from ₹850" (SQ-044, low confidence). Cloudfy's own 2026 page describes tiers that do not exist.

**7. NOVA, SOHO and MDR**
- **NOVA Data Privacy Lite:** **₹15,000** schema.org offer on quickheal.co.in (options 1 or 2 users, 1 or 3 years). The per-option price was not visible (SQ-019).
  - seqrite.com says NOVA is priced on request (SQ-020). This is a conflict.
- **SOHO Total Edition:** no price anywhere (SQ-021).
- **MDR:** "Contact Sales" only (SQ-024).
- **ZTNA:** shown only as "$" (Standard) and "$$$" (Enterprise) (SQ-029).

**Price per rung (estimates; arithmetic shown)**

| Rung | EPS Total on-prem, 1 yr | EPP Cloud Premium, 1 yr |
|---|---|---|
| 50 devices | MRP 50 × 1,700 = **₹85,000**. Website 50 × 1,190 = **₹59,500**. Street (LT 25u pack ₹19,100 × 2, incl. GST) = **₹38,200** | MRP 50 × 2,050 = **₹1,02,500**. GeM 50 × 1,003 = **₹50,150**. AWS 50 × 24.99 = **$1,249.50** |
| 250 devices | No public slab. Ceiling at the 51–100 web price: 250 × 1,120 = **₹2,80,000**. Government reference: 250 × 686 = **₹1,71,500** | GeM 250 × 1,003 = **₹2,50,750**. AWS **$6,247.50** (+ DLP 250 × 9.99 = $2,497.50) |
| 1,000 devices | Quote only. Government reference: 1,000 × 686 = **₹6,86,000**. Ceiling: 1,000 × 1,120 = ₹11,20,000 | GeM **₹10,03,000**. AWS **$24,990** |

Add XDR at the NECTAR estimate of about ₹933 per endpoint per year: at 1,000 endpoints, that is about **₹9.3 lakh** a year on top (estimate).

### Inferences
- **Street price is about 38–45% of MRP**, before GST (₹647 ÷ ₹1,700 = 38% for Total; ₹564 ÷ ₹1,250 = 45% for Business). The government award (₹686) sits at the street level, and GeM Cloud Premium at 49% of MRP.
- **So the 2025 "website price @30% discount" was well above street.** That alone made direct checkout uncompetitive (see F).

### Gaps
- **EDR, XDR, MDR, ZTNA, MDM, BYOD, Data Privacy, Threat Intel and SOHO prices; the cloud first-party price; the 2020–2024 list prices; GeM award prices for XDR.**
  - Searched: seqrite.com and Wayback; the quickheal.co.in store; AWS; Azure and GCP web search; GeM (mkp and bidplus via aggregators sigmatenders and westbengal-tenders); NECTAR documents; Techjockey; IndiaMART; Amazon.in (blocked); LT Online Store; live-tech; Visionforsoft; Cynet; PeerSpot; Cloudfy.
  - Not done: probing the FastSpring storefront API (declined by the permission system).
- **Whether GeM prices include GST.** GeM catalogue prices are generally all-inclusive (our understanding; not stated on this listing).

---

## E. Movement, 2020–2026

### Takeaway
- **The edition skeleton has been stable since 2020.** Value was added inside tiers instead.
- **List price did not move during 2025.** No earlier first-party chart was found.
- **The real change is in route to market.** Seqrite went from self-serve checkout (≤2025) to Enquire-only (2026), while management shifted from "innovation" to "protect install base, improve renewals".

### Cited findings (timeline)

| Date | Change | ID |
|---|---|---|
| 2017 | "EPS Business Plus" edition in a government tender | SQ-018 |
| Aug–Oct 2020 | On-prem SME/Business/Total/Enterprise Suite (DLP only in Enterprise Suite). Cloud Standard/Advanced/Premium | SQ-052 |
| FY22 (call of 6 May 2022) | HawkkEye and HawkkHunt launched as betas. Enterprise + government = 23% of Q4 FY22 revenue | SQ-046 |
| 22 May 2023 | HawkkWatch MDR launched as an XDR add-on | SQ-025 |
| 12 Sep 2023 | EPS 7.0 end of sale | SQ-030 |
| 18 Jan 2024 | EPS 7.2 end of sale and renewal | SQ-031 |
| 2 Apr 2024 | M.Tech appointed India VAD (enterprise and government) | SQ-034 |
| 6–8 Apr 2024 | "Hawkk" names retired (XDR 2.1.5 notes; brand refresh) | SQ-027, SQ-026 |
| Sep 2024 | GeM renewal of EPS Total at ₹686 per licence | SQ-013 |
| Feb 2025 | seqrite.com shows MRP chart, 30%-off web prices and FastSpring checkout (SME, Business, Cloud Standard). EDR tier and DLP/sandbox add-ons in matrix | SQ-004, SQ-007 |
| May–Dec 2025 | Price chart unchanged (identical hash) | SQ-005 |
| 13 Sep → 11 Dec 2025 | Cloud Buy Now removed | SQ-007 |
| 5 Dec 2025 → 18 Apr 2026 | On-prem chart and Buy Now removed. All "Enquire" | SQ-005, SQ-006 |
| FY26 | Cloud share of EPP/EDR deployments ~20% → 40% over two years. Partner credit tightened | SQ-047 |
| 2026 | SOHO Total Edition and NOVA packs appear. Universal Agent. Enterprise Suite gains Secure API and Microsoft access control | SQ-021, SQ-020, SQ-053, SQ-001 |
| Aug 2026 | Government buys a "Seqrite EPS Cloud Premium + XDR Bundle" | SQ-016 |
| Oct 2026 | New CEO: endpoint focus is "protecting the install base, improving renewals, and increasing profit" | SQ-048 |

**Investor commentary on pricing**
- **Q4 FY22, Kailash Katkar:** "even in endpoint security we have a range of prices with the layer of protection… without reducing or increasing the price of the product" (SQ-046).
- **Q4 FY22, CFO Navin Sharma:** "our products are already priced at premium… our larger focus is to shift the market from cost conscious to premium products" (SQ-046).
- **Earlier calls** (search summaries; low confidence):
  - "for Enterprise product there is no MOP" (Q4 FY18).
  - On government tenders: "competition to get the deal and then the price drops" (Q3 FY19).
  - About 20% of enterprise revenue came from government (2022).
  - (SQ-049.)
- **Q4 FY26:** "we have tightened our control on the credit cycles with the partners, thereby impacting our top line" (SQ-047).
- **Enterprise revenue trajectory** (from the deep-dive, not re-verified here):
  - FY25: ₹121 Cr.
  - FY26: ₹148 Cr (+22.5%).
  - Q2 FY27: ₹35 Cr (−4% YoY).

### Inferences
- **No evidence of list-price increases in 2025.** Realisation management happens through edition mix, add-ons (DLP, sandbox) and channel discount, as the FY22 quote describes.
- **Removing public prices in 2026 coincides with three things:** credit tightening, a new sales-led CEO, and the focus on renewals.

### Gaps
- **Price charts for 2020–2024.** Wayback snapshots of the old URLs show matrices but no prices. The 2024 `/endpoint-protection` snapshot was unreadable.
- **IndiaMART historical listings.** Not retrieved.
- **Annual-report or transcript numbers on realisation per endpoint, or GeM share.** Not found. Searched: transcripts Q4 FY22, Q2 FY26, Q4 FY26, Q2 FY27, and AR FY26.

---

## F. Why ladder: why Seqrite packages and prices this way

Each step is backed by a quote and source, or labelled "our inference".

**F1. Good-better-best on-prem editions**
1. **Why several editions?** To serve every budget without changing price: "we do not want to leave any customer and that is the reason we have a range of products… even in endpoint security" (SQ-046).
2. **Why not move price instead?** "in place of increasing price of any of the products our larger focus is to shift the market from cost conscious to premium products" (SQ-046).
3. **Why does mix matter?** ARPU "keeps on varying because the number of license sold… vary" (SQ-046). Mix is the realisation lever.
4. **Why push mix now?** Endpoint is a mature category where the goal is "protecting the install base, improving renewals, and increasing profit" (SQ-048). Total revenue has been stagnant for a decade (deep-dive, Q4 FY26 transcript).
5. **Why put encryption, DLP and patching at the top?** These are the controls a DPDP-driven buyer needs. Gating them turns the May 2027 DPDP deadline into an upgrade trigger (our inference; deadline per the deep-dive).

**F2. Channel-led "Enquire" (self-serve removed in 2025–26)**
1. **What happened?** Checkout and MRP were removed between Sep 2025 and Apr 2026 (SQ-006, SQ-007).
2. **Why?** The direct "30% off" price (₹1,190 for Total) was far above what partners actually charge (₹647–764 per user), so the direct channel neither sold nor helped partners (our inference from SQ-004 vs SQ-035).
3. **Why protect partners?** Partners are the route to market: "nationwide partner network" (baseline) and tiered rebates (SQ-033). The company was also tightening partner credit at the same time (SQ-047). Publishing a price that undercut nobody but anchored buyers was a source of friction (our inference).
4. **Why accept opacity?** Enterprise heritage says there is "no MOP" (SQ-049). Above 100 endpoints, prices were always quoted (SQ-004j).
5. **Why now?** A new CEO from Check Point sales put "commercial execution" and "channel discipline" first (SQ-048; deep-dive). Deal-by-deal pricing keeps discount control with sales (our inference).

**F3. GeM pricing (₹1,003 catalogue; ₹686 awards)**
1. **Why list on GeM?** Government buyers must buy through GeM. The listing advertises "MII 100%" and "MeitY Empanelled" (SQ-012). Make in India purchase preference is written into GeM bids (SQ-015).
2. **Why so low?** GeM runs reverse-auction or L1 evaluation, where the "price drops" (SQ-049). The 2024 renewal cleared at ₹686 (SQ-013).
3. **Why accept low margins?** Government is strategic: about 20% of enterprise revenue (SQ-049), named as a growth engine, and home to a ₹64 Cr government-linked order (deep-dive).
4. **Why is the low price survivable?** Renewal bids name the brand and allow "no alternate products" (SQ-016). All 2024 bidders were Seqrite resellers (SQ-013). Price competition is between resellers of the same brand, not between vendors (our inference).
5. **Therefore** the government moat is installed-base lock-in, not price. That fits the "protect install base" strategy (SQ-048; our inference).

**F4. Cloud editions on AWS (Premium only, $24.99)**
1. **Why AWS?** It reaches buyers outside India who buy on cloud commitments, and international growth (Italy, the Philippines, Latin America) is a stated lever (deep-dive). The AWS reach motive is our inference.
2. **Why only Premium plus packs?** It keeps one top-tier SKU at the highest ARPU. Its DLP and Sandbox packs mirror the website's "Add On Pack" (SQ-003, SQ-009, SQ-010).
3. **Why $24.99?** It is roughly equal to the ₹2,050 India MRP (SQ-041), so there is one global list price (our inference).
4. **Why push cloud at all?** Cloud share rose from ~20% to 40% (SQ-047). Cloud enables the Universal Agent cross-sell to EDR, XDR, ZTNA and DP (SQ-053).
5. **Why it matters for cost?** It avoids on-prem servers (the EDR server spec is 64 cores / 128 GB, per the deep-dive) and on-ground support (SQ-031 lifecycle) (our inference).

**F5. Separate EDR, XDR and MDR SKUs**
1. **Why separate?** They are distinct layers: "XDR doesn't replace EDR but extends it"; XDR is the platform and MDR the managed service (Seqrite XDR FAQ, cited in the deep-dive). MDR began "as an add-on" (SQ-025).
2. **Why not fold them into EPP?** New products need "stronger customer references… repeatable sales motions", and investment scales "as customer validation strengthens" (SQ-048). Separate SKUs make that traction measurable. The FY25 deck tracks "new-product billing" separately (baseline).
3. **Why then a government bundle?** Large buyers want one line item and one renewal. The "EPS Cloud Premium + XDR Bundle" is how XDR rides EPP renewals (SQ-016).
4. **Why an EDR tier inside on-prem EPP?** On-prem and sovereignty buyers cannot simply attach cloud XDR. The XDR Connector exists for those who can (SQ-054). The motive is our inference.
5. **Why does MDR require XDR?** The analysts work XDR alerts (SQ-024). Requiring XDR guarantees the platform sale under every service sale (our inference).

---

## G. Buyer side: gains, losses, complaints, total cost

### Takeaway
- **What buyers gain.** Seqrite is among the cheapest enterprise EPP options in India: street about ₹550–870 per endpoint per year, government ₹686–1,003. Buyers get INR and GST invoicing, Make in India preference, and on-prem or cloud.
- **What buyers lose.** Transparency (no public price since 2026). Clarity, because naming and edition tables conflict. And they pay extra for DLP and sandbox below the top tier.

### Cited findings
- **Gains:**
  - Low unit price (D).
  - Packs of 5 endpoints (SQ-004j).
  - Free trial on AWS (SQ-011).
  - MII 100% and MeitY-empanelled SaaS for government (SQ-012).
  - GST invoices from partners (SQ-044).
  - Same price for new and renewal packs (SQ-038).
- **Losses and friction:**
  - Every product says "Enquire" (SQ-002).
  - Edition tables conflict between website and docs (SQ-023).
  - "Standard" means both a 3-year term and a cloud tier (SQ-004, SQ-003).
  - SOHO deployment type cannot be changed after activation (SQ-022).
  - The EOL policy forces migration off 7.x (SQ-030, SQ-031).
  - Refunds are not available on AWS (SQ-011).
  - Reseller listings are inconsistent (Business priced above Total; inflated MRPs) (SQ-035).
- **Reviews:**
  - G2: 3.9/5 on 6 reviews. Gartner Peer Insights: about 4.2 on 11–14 ratings.
  - Praise: ease of use and price. Complaints: support, stability, ransomware detection.
  - One PeerSpot reviewer said a renewal took two days (SQ-055; deep-dive).
  - No Justdial or IndiaMART reviews found.
- **Government buyers** complain that estimates sit below market (SQ-016), which signals price compression in public procurement.

**Total cost of ownership (estimates)**
- **250 endpoints, EPS Total, 3 years:**
  - Street: LT 25u × 3y pack ₹41,500 × 10 = **₹4,15,000** including GST (₹553 per endpoint per year).
  - Government-style: 250 × ₹686 × 3 = **₹5,14,500**.
  - 2025 website: 250 × ₹2,835 (3-year, 51–100 slab, as a ceiling) = **₹7,08,750**.
- **1,000 endpoints, Cloud Premium + XDR, 1 year:**
  - GeM ₹10.03 lakh + XDR estimate (₹933 × 1,000) ₹9.33 lakh = **about ₹19.4 lakh**, or about ₹1,936 per endpoint per year.
  - Excludes MDR, which is unpriced.

### Gaps
- **Buyer-published quotes for XDR or MDR, and renewal uplift experiences.** Not found. Searched: G2, PeerSpot and rfp.wiki (via search), reseller sites, tender sites.

---

## H. India and SMB: distribution, margins, regional pricing

### Takeaway
- **Route to market.** Seqrite sells through a three-tier partner programme (Elite / Gold / Business), one India VAD (M.Tech, since Apr 2024), GeM resellers, and e-commerce pack sellers.
- **Margins.** Not published. The gap between MRP and street implies a channel spread of roughly 55–62% off MRP.

### Cited findings
- **Partner tiers:**
  - Elite: priority pre-sales, co-branded campaigns.
  - Gold: sales and pre-sales resources, partner listing.
  - Business: "demo licenses, rebate programs, and collateral support".
  - No margin percentages (SQ-033).
- **Distributors:**
  - India VAD: M.Tech Solutions, for enterprise and government (SQ-034).
  - Southeast Asia: Terrabyte (deep-dive).
  - No evidence that Ingram, Redington or Supertron distribute Seqrite in India (search).
- **GeM:** sold by "Resellers OEM verified" (SQ-012). Bidders in 2024 included Smartnet Informatics, Netlinks and Appsline (SQ-013).
- **E-commerce:** e-licence packs (5, 10, 15, 25 users) sold on reseller sites with HSN 997331 (SQ-035). Amazon.in listings exist (SQ-042).
- **Regional pricing:** India INR list vs AWS USD. These are roughly equal (₹2,050 vs $24.99) (SQ-041, SQ-008). No country price lists were found.

### Inferences
- **Implied channel spread.** Street ex-GST of ₹647 for Total vs MRP ₹1,700 is 62% below MRP. Business ₹564 vs ₹1,250 is 55% below. Partner margin must fit inside that, along with any Seqrite distributor discount. The discount waterfall itself is not public.
- **SMB is served by both packs and SOHO.** Pack-based e-licences and SOHO Total (≤100 endpoints) are the self-serve-like SMB routes left after checkout was removed.

### Gaps
- **Partner margin percentages, distributor price lists, regional or state price differences, MDF and rebate levels.** Not public. Searched: seqrite.com partner programme, newsroom, search engines (distributor names), reseller sites.
