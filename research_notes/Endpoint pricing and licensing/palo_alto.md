# Palo Alto Networks Cortex: endpoint and adjacent pricing, licensing and bundling (as of 7 Dec 2026)

Register: `research/pricing/sources_paloalto.csv` (PA-001 to PA-072). Local copies: `research/pricing/evidence/paloalto/`. Register IDs appear inline as [PA-xxx].

**Main evidence base.** Palo Alto (PANW) publishes no public price list. The best price evidence is two **UK G-Cloud catalogue price files carrying PANW USD list prices**:
- G-Cloud 14, dated 30 Apr 2024 [PA-001 to PA-022]. Saved to Wayback by us: https://web.archive.org/web/20261206195747/https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf
- G-Cloud 15, dated 22 Jan 2026 [PA-023 to PA-033].
- A UK reseller (KHIPU Networks) quote in GBP on G-Cloud 15 [PA-034].

These are government-channel documents that reproduce manufacturer list prices. Everything else (blogs, CostBench, Vendr) is secondary and often conflicts with them.

**Price basis caveat (our inference, confidence H).** The G-Cloud column is headed "USD List Price" and does not name a period. We read it as **annual per unit**:
- The same column lists the monthly Forensics SKU as "120.00" with the note "($10 per month)" [PA-010]. So column values are 12-month amounts.
- Retention add-ons say "Price per Endpoint & per month" in their own descriptions [PA-012]. They are the exception.
- Some secondary sites read $70 as monthly. We reject that reading.

---

## Licensing-structure diagram (Dec 2026)

```mermaid
flowchart TB
  subgraph PLATFORM["Cortex platform (one agent/sensor, one data lake, compute units)"]
    direction TB
    subgraph XDR["Cortex XDR (endpoint-led)"]
      PRV["XDR Prevent  PAN-XDR-PRVT  $40/EP/yr<br/>NGAV, exploit, device ctl, host FW, disk enc<br/>alerts retention 30d (2024) -> 180d (2026)"]
      PRO["XDR Pro per Endpoint  PAN-XDR-ADV-EP  $70/EP/yr<br/>+EDR, analytics, 30d data, 180d alerts"]
      CLD["XDR Pro EP Cloud  PAN-XDR-ADV-EP-CLOUD<br/>$195/host (2024) -> $400/workload incl. CNAPP (2026)"]
      GB["XDR Pro per GB  PAN-XDR-PRO-GB  $400 per GB/day/yr<br/>(was Pro per TB $11,000/TB incl. Data Lake)"]
      ONE["XDR ONE (Oct 2026) = Pro + Agentic Endpoint Security<br/>price not public"]
      PRV --> PRO --> ONE
      PRO -.same tenant.- GB
    end
    subgraph ADD["Per-endpoint add-ons (on Pro/Cloud)"]
      A1["XTH extended threat hunting $20"]
      A2["Host Insights $10"]
      A3["Forensics $50"]
      A4["ITDR $40 (unit n/s)"]
      A5["Retention: +30d cold $2 / hot $7.50 per EP; dataset $1.20/GB"]
      A6["Event forwarding $10-20/EP; $40/GB-day"]
      A7["Compute units $150 (min 50)"]
      A8["Email $40; Cloud Posture $200/workload; AppSec $500/dev"]
    end
    subgraph XSIAM["Cortex XSIAM (SOC platform, per employee + GB/day)"]
      S1["NG SIEM  $60/employee, no endpoints (2026)"]
      S2["Enterprise  $100/employee<br/>3 EPs each (2024) -> 1 EP each (2026)"]
      S3["Premium  $140/employee: 1 EP + TIM + ASM + 30d hot<br/>(replaced Enterprise Plus: 3 EP + 2 cloud EP)"]
      S4["Base ingestion $400 per GB/day/yr; min 100 GB/day"]
    end
    subgraph CC["Cortex Cloud (Feb 2025; ex-Prisma Cloud + CDR)"]
      C1["Posture $200/workload/yr"]
      C2["Runtime $400/workload/yr (min 200 workloads w/ XSIAM)"]
      C3["AppSec $500/developer/yr"]
    end
    AGX["AgentiX (Oct 2025): metered via compute units; no list price"]
    XP["Xpanse / ASM: Expander $60k platform + $7/asset; XSIAM ASM add-on $25"]
  end
  subgraph SVC["Unit 42 managed services"]
    M1["MDR on XDR Pro EP/Cloud (PAN-UNIT42-MDR-EP / XMDR): quote"]
    M2["MDR on XSIAM EP: $160/EP/yr = $70 x 228%"]
    M3["Managed XSIAM (MXSIAM): MDR + MTH + SOC engineering, quote"]
    M4["MTH managed threat hunting: quote"]
  end
  PRO --> M1
  S2 --> M2
  XSIAM --> M3
  MSSP["MSSP / multi-tenant: XDR MSSP parent $25k; XSIAM MSSP parent $125k (+1 child); child $25k"]
  PLATFORM --- MSSP
```

Cheapest-path ladder (list, USD per endpoint per year): Prevent $40, then Pro $70 (EDR), then Pro + XTH $90, then Pro + MDR about $230 (inferred from $70 + $160).

---

## A. Inventory and naming

### Takeaway
Licence lineage: Traps (to 2019), then Cortex XDR Prevent and Pro (2019–20), then XDR Pro per TB, later Pro per GB (by 2024), then XSIAM (2022, re-tiered by 2026), then Cortex Cloud (2025), then XDR ONE and AES (Oct 2026).

What the names tell you:
- "Pro" means EDR plus analytics.
- "ADV" in a SKU means Pro.
- "-CLOUD" means a cloud workload.
- "U42" means a managed service.

The 2025–26 renames fold Prisma Cloud into Cortex and add an "agentic" layer. Most SKUs below appear only in channel and government catalogues.

### Cited findings
- **2019:** "the Traps agent is now the Cortex XDR agent in 7.0 and later agent releases" (Dec 2019) [PA-059]. Cortex XDR 2.0 (Nov 2019) unified prevention and detection management in one console [PA-059 corroboration].
- **XDR 3.x plans:**
  - Prevent: "A comprehensive endpoint protection solution providing multi-layer protection and detection capabilities."
  - Pro per Endpoint and Cloud per Host.
  - Pro per GB, which "works with the Pro per Endpoint license" [PA-039].
- **XDR 5.x/6.x plans:**
  - **Cortex XDR ONE:** "everything in Cortex XDR Pro plus Agentic Endpoint Security (AES)".
  - **Cortex XDR Pro EP:** on-premises hosts.
  - **Cortex XDR EP Cloud:** cloud VMs and any containerised workload, even one running on-premises.
  - **Standalone AES:** SKU `PAN-CORTEX-AES`, "can be purchased with Flex Credits" [PA-043].
  - The base engine is now called "Enterprise Runtime Security" in docs [PA-043][PA-045].
- **XDR 6.0 / XDR One launch:** 19 Oct 2026 [PA-056]. Adds the "Cortex Targeted Sensor", which runs selected modules (AES, AD-SPM) **alongside third-party EDR** [PA-056].
- **SKU inventory, G-Cloud 14 (2024)** [PA-001 to PA-022]:
  - Core: PAN-XDR-PRVT, PAN-XDR-ADV-EP, PAN-XDR-ADV-EP-CLOUD, PAN-XDR-ADV-1TB, PAN-XDR-ADV-NOCDL-1TB, PAN-XDR-PRO-GB, PAN-XDR-1TB-RTN.
  - Add-ons: PAN-XDR-HOST-INST, PAN-XDR-ITDR, PAN-XDR-FRNS/-MNT, PAN-XDR-XTH, PAN-XDR-COMP-UNT, PAN-XDR-DATASET-RTN, *-COLD-RTN/*-HOT-RTN/*-INCDT-*-RTN, *-FRWRD.
  - Services and partner: PAN-XDR-MTH, PAN-XDR-MSSP, PAN-XDR-BKLN (partner-enabled premium support), PAN-XDR-PREM-SUCCESS, PAN-UNIT42-XMDR.
  - XSIAM: PAN-XSIAM-BASE-ENT, -BASE-ENT-PLUS, -BASE-GB, -ADV-EP, -ADV-EP-CLOUD, -ASM, -TIM, -ITDR, -XTH, -FRNS, -HOST-INST, -MTH, -MSSP, -USG-CDS (FedRAMP Moderate).
  - XSOAR (PAN-CORTEXXSOAR-*, PAN-DEMISTO-*) and Xpanse (PAN-EXP-*).
- **SKUs new in G-Cloud 15 (Jan 2026)** [PA-023 to PA-033]:
  - XSIAM tiers: PAN-XSIAM-BASE-SIEM (NG SIEM), PAN-XSIAM-BASE-ENT-PREMIUM (replaces ENT-PLUS).
  - Cortex Cloud and cloud add-ons: PAN-CLOUD-POSTURE, PAN-CLOUD-APPSEC, PAN-XDR-/XSIAM-CLOUD-POSTURE, PAN-XDR-/XSIAM-APPSEC, PAN-XSIAM-ADV-EP-CLOUD-CRS.
  - Other add-ons: PAN-XDR-EMAIL, PAN-XSIAM-EMAIL, PAN-XSIAM-EM (Exposure Mgmt), PAN-XSIAM-ADV-SOC.
  - Multi-tenant and dev: PAN-XDR-ENT-MT/-TEN, PAN-XSIAM-ENT-MT/-TEN, PAN-XSIAM-DEV.
  - Unit 42 services: PAN-UNIT42-MDR-EP, PAN-XSIAM-U42-MDR-EP, -U42-MDR-GB, -U42-MXSIAM.
- **US Government variant:** PAN-XDR-ADV-EP-USG ("includes US Government Premium Support"), list $79 vs $70 [PA-036] (itprice.com search text; site blocked on fetch).
- **Cortex Cloud** was announced 13 Feb 2025. It merges Prisma Cloud with Cortex CDR, and "existing Prisma Cloud customers will experience a seamless upgrade" [PA-055]. In Nov 2026 the CFO still cited "our ongoing Prisma to Cortex Cloud migration" as a margin drag [PA-053].
- **Cortex AgentiX** launched Oct 2025, "available today in Cortex Cloud and Cortex XSIAM" [PA-058].
- **Acquisitions:**
  - The FY26 release names "Network & AI Security, Cortex, and Idira platforms". Idira looks like the identity platform after the CyberArk acquisition (our inference).
  - It cites CyberArk, Koi Security and Console acquisitions; Console "will expand the role of our Cortex platform" [PA-068].
  - Chronosphere (observability) ARR is "up approximately 4x" [PA-053].
  - Applied Compute, $4.5B, announced Nov 2026 [PA-069].

### Inferences
- **Naming:** "Prevent" means EPP only. "Pro" means EDR plus analytics. "ADV" is the internal code for Pro. "ONE" means everything for endpoints including AI agents. "Enterprise / Premium" at XSIAM level mirrors per-employee enterprise SaaS packaging.
- "Pro per TB" became "Pro per GB/day" (PAN-XDR-PRO-GB). This moves from storage-volume to daily-ingest metering, which matches XSIAM's metric (our inference).
- None of the 2025–26 acquisitions (CyberArk, Chronosphere, Koi, Console, Applied Compute) appears as a Cortex endpoint SKU in the Jan 2026 G-Cloud file. Their bundle effects are not yet visible in public price lists.

### Gaps
- Exact date when "Pro per TB" was retired: not public. Searched: TechDocs, G-Cloud 13/14/15, PANW blog.
- XDR ONE and AES SKUs and prices: not public. Searched: TechDocs 5.x/6.x, launch blog, IT Brief, G-Cloud 15 (predates launch).
- Whether Prevent and Pro are being retired in favour of "Enterprise Runtime Security" naming: unclear.

---

## B. Contents (feature by tier)

### Takeaway
- **Prevent:** EPP without EDR.
- **Pro:** adds EDR, analytics and third-party alert ingestion, with 30-day data and 180-day alert retention.
- **Pro per GB:** third-party log ingestion and NTA, priced on volume.
- **Advanced capabilities held back as paid add-ons:** extended hunting telemetry (XTH), Host Insights, Forensics, ITDR, extra retention, forwarding, compute.

The cheapest path to EDR is Pro EP at $70 list. The cheapest path to MDR is Pro EP plus a quoted Unit 42 MDR, which we estimate at about $230 per endpoint per year.

### Feature matrix (from docs and SKU text)

| Capability | Prevent | Pro EP / EP Cloud | Pro per GB | XSIAM NG-SIEM | XSIAM Enterprise | XSIAM Premium | XDR ONE |
|---|---|---|---|---|---|---|---|
| NGAV, exploit, device control, host FW, disk encryption | Yes [PA-039][PA-063] | Yes | n/a (no agent) | add-on | Yes (1 agent per endpoint) [PA-045] | Yes | Yes |
| EDR / detection and response, analytics | No [PA-039] | Yes | Yes | Yes (analytics, UEBA) | Yes | Yes | Yes |
| Third-party security events (alerts) | No | Yes | Yes | Yes | Yes | Yes | Yes |
| Third-party logs, NTA, Prisma/IoT data | No | No | Yes [PA-039] | Yes | Yes | Yes | ? |
| Host Insights, XTH | No | add-on $10 / $20 [PA-008][PA-011] | n/a | add-on | included [PA-045] | included | ? |
| Forensics | No | add-on $50 [PA-010] | n/a | add-on | add-on | add-on | ? |
| ITDR | No | add-on (3.x: Pro per GB only) [PA-039]; $40 [PA-009] | add-on | add-on | add-on | add-on | ? |
| Cloud posture / runtime | No | EP Cloud 2026 = CDR+CWP+WAAS+full CNAPP [PA-025] | No | add-on | add-on | included [PA-045] | ? |
| TIM, ASM | No | No | No | add-on $20 / $25 | add-on | included [PA-027] | No |
| Agentic Endpoint Security | No | No | No | No | No | No | Yes [PA-043] |
| Data retention | 30d data, 180d alerts (docs, "on a minimum of 200 endpoints") [PA-063]; SKU text: 30d alerts (2024) [PA-001], 180d alerts (2026) [PA-023] | 30d data, 180d alerts [PA-002][PA-006] | 30d ingested, 180d alerts [PA-006] | Data Retention add-on per dataset [PA-045] | same | +30d hot included [PA-027] | ? |
| Managed services | No (MDR requires Pro) | MDR, MTH add-on [PA-039] | MDR, MTH add-on | MXSIAM | MDR $160/EP [PA-029] | same | MDR incl. Managed AES [PA-057] |
| Support | "standard success" bundled in base SKUs [PA-002]; Premium Success "PER PANW" [PA-001 to PA-022] | same | same | same | same | same | ? |

### Cited findings
- **Over-licence behaviour:** "Once Pro per Endpoint and Cloud per Host licenses are used up, Cortex XDR falls back to a Cortex XDR Prevent policy" [PA-044].
- **API, automation and AI:** XQL and AgentiX consume compute units. Compute units cost $150 each with a minimum of 50 [PA-013][PA-064]. AgentiX "CU charging enforcement continues to roll out on XSIAM" [PA-058].
- **Unit 42 MDR scope:**
  - 24/7 SLO-driven monitoring, triage, threat hunting, managed response (isolation, removal), posture checks, and access to Unit 42 IR. No SLA numbers or price published (Unit 42 MDR datasheet: https://www.paloaltonetworks.com/resources/datasheets/unit42-managed-detection-and-response).
  - The XMDR SKU says buyers "will also receive the XDR eXtended Threat Hunting (XTH) module" [PA-015].

### Inferences
- What Prevent holds back is the whole EDR/investigation layer. That is the main upsell lever: +$30 per endpoint, +75% (our arithmetic: 70/40 = 1.75).
- Raising Prevent's alert retention from 30 to 180 days at the same $40 [PA-001 vs PA-023] closes a competitive gap at no price change. It also makes Prevent look more like a platform on-ramp (inference).

### Gaps
- Exact Prevent vs Pro split for ITDR in 2026: 3.x docs list ITDR as an add-on only for Pro per GB [PA-039], but G-Cloud sells PAN-XDR-ITDR generically.
- ITDR unit (per user or per endpoint): not stated.
- Premium Success price: "PER PANW" quote only.

---

## C. Licensing mechanics

### Takeaway
There are three metering bases on one platform:
1. Per endpoint or workload per year (XDR, Cloud).
2. Per GB per day of ingestion per year (XDR Pro per GB, XSIAM base).
3. Per employee (XSIAM tiers, from 2024).

Further rules:
- **Overage:** handled by a 14-day grace and fallback to Prevent, not billing.
- **Credits:** Flex Credits appear only for AES. Compute units work as a consumption meter.
- **MSSP:** a separate parent/child tenant fee structure.

### Cited findings
- **Endpoint counting:** Pro EP covers physical machines and non-containerised VMs on on-prem hypervisors. EP Cloud covers cloud VMs and **any containerised workload, even on-premises** [PA-043].
- **VDI:** non-persistent VDI registers at login. Licences return "Immediately after log-off for VDI, otherwise after 90 minutes". Standard devices return after 30 days [PA-044].
- **Overage:** "permits a small grace period over the permitted number" and enforcement begins "after 14 days" [PA-044].
- **Minimums:**
  - Prevent docs mention retention "on a minimum of 200 endpoints" (search-snippet text) [PA-063].
  - Compute units minimum 50 [PA-064].
  - XSIAM Analytics ingestion "minimum of 100 GB/day"; Cortex Data Lake tier minimum 50 GB/day; Cloud Runtime with Premium minimum 200 workloads [PA-045].
- **Per-GB pricing:**
  - XDR Pro per GB costs $400 per daily GB per year and includes 30-day data and 180-day alert retention [PA-006].
  - Legacy per-TB: $11,000 per TB including 1 TB of Data Lake, or $9,000 without Data Lake [PA-004][PA-005].
  - Extra storage: $1,200 per TB [PA-007] or $1.20 per GB per dataset [PA-012].
- **XSIAM basis:**
  - Per employee: Enterprise $100, Premium $140, NG SIEM $60 [PA-026 to PA-028].
  - Plus base ingestion at $400 per GB/day [PA-018], with a 100 GB/day minimum [PA-045].
- **Retention add-ons** (each "an additional 30 days"):
  - Endpoint data: cold $2, hot $7.50 per endpoint. With XTH data: cold $4, hot $15.
  - Alerts/incidents: $0.50 per endpoint, or $1 per daily GB.
  - Non-endpoint data: cold $8, hot $30 per daily GB [PA-012].
- **Forwarding** (to an external SIEM): $10 per endpoint per year ($20 with XTH); $40 per GB/day [PA-014].
- **Credits:** AES can be bought with Flex Credits [PA-043]. Flex Credits are otherwise a software/Cloud NGFW mechanism. Cloud NGFW credits appear in the same G-Cloud file at $94.61 or $9,461 per 100 credits (GC14 file lines, see PA-001 to PA-022 evidence).
- **MSSP:**
  - 2024: MSSP parent was "PER PANW" [PA-015].
  - 2026: XDR MSSP parent $25,000; XSIAM MSSP parent $125,000 (includes 1 child); child tenants $25,000 each; Enterprise multi-tenant parent $125,000 [PA-033].
  - The partner XMDR specialisation (2021) is the MSSP MDR route [PA-071].
- **Term and true-up:** no public doc found. KHIPU says "All prices will remain for the duration of the framework agreement, subject to currency exchange rate fluctuations and manufacturer price list updates" [PA-034].

### Inferences
- **Retention add-on interpretation.** The text "an additional 30 days ... Price per Endpoint & per month" most plausibly means the price per endpoint for each extra 30-day block, sold on an annual subscription.
  - Read that way, 90 days hot = 2 x $7.50 = **+$15 per endpoint per year**.
  - If it literally means per calendar month, 90 days hot = 2 x 7.50 x 12 = $180 per endpoint per year. That is more than 2.5x the Pro licence, which is commercially implausible. Confidence in the first reading: M.
- **XSIAM's floor makes it an enterprise-only product.** Estimate for 250 employees: 250 x $100 = $25,000, plus 100 GB/day x $400 = $40,000, total ~$65,000 per year at list, or about $260 per employee. This assumes ingestion is billed on top of the per-employee fee, which the docs suggest but do not state.

### Gaps
- Term options (1/3/5-year), multi-year SKUs (e.g., -3YR), true-up mechanics, and co-termination: not public. Searched: TechDocs, G-Cloud files, CDW/SHI snippets.
- Whether Cortex can draw on NGFW Flex Credits generally (beyond AES): not found.

---

## D. Prices

### Takeaway
Hard list prices (USD per year) from the PANW price file on G-Cloud are unchanged 2024 to 2026 for core endpoint SKUs:
- Prevent $40
- Pro EP $70
- Pro per GB $400 per GB/day
- Add-ons: XTH $20, Host Insights $10, Forensics $50, ITDR $40

MDR on XSIAM endpoints lists at $160 per endpoint per year (228% of the Pro list).

The only real transaction-like price found is a UK quote of £49.31 for Pro EP. Street "benchmarks" from blogs conflict with list and are low confidence.

### Price table (list unless noted)

| SKU / item | 2024 (GC14) | 2026 (GC15) | Other channel |
|---|---|---|---|
| XDR Prevent PAN-XDR-PRVT | $40 [PA-001] | $40 (alerts 180d) [PA-023] | CDW.ca $186.99 (currency/term unknown) [PA-037] |
| XDR Pro EP PAN-XDR-ADV-EP | $70 [PA-002] | $70 [PA-024] | itprice $70 [PA-035]; USG $79 [PA-036]; KHIPU £49.31 [PA-034]; CDW.ca $537.99 (?) [PA-038] |
| XDR Pro EP Cloud | $195/host [PA-003] | $400/workload incl. CNAPP [PA-025] | |
| XDR Pro per GB/day | $400 [PA-006] | $400 | KHIPU £290.99 [PA-034] |
| XDR Pro per TB (legacy) | $11,000; $9,000 no-CDL [PA-004][PA-005] | not listed | blog repeats $11k [PA-040] |
| XTH / Host Insights / Forensics / ITDR | $20 / $10 / $50 / $40 [PA-008 to PA-011] | same | KHIPU XTH £12.90 to £14.09 [PA-034] |
| Compute unit | $150 [PA-013] | $150 | |
| XSIAM Enterprise / Ent+ or Premium / NG SIEM (per employee) | $100 (3 EP) / $140 (3 EP + 2 cloud) [PA-016][PA-017] | $100 (1 EP) / $140 Premium / $60 [PA-026 to PA-028] | |
| XSIAM ingestion | $400 per GB/day [PA-018] | $400 | |
| Unit 42 MDR on XSIAM EP | n/a | $160/EP = EP x vol disc x $70 x 228% [PA-029] | |
| Unit 42 MDR/XMDR on XDR, MTH, MXSIAM | quote [PA-015] | quote [PA-030] | |
| Cortex Cloud posture / runtime / AppSec | n/a | $200 / $400 per workload / $500 per developer [PA-031][PA-025] | |
| Xpanse Expander | $60,000 platform + $7/asset [PA-021] | | |
| XSOAR | $250k full (4 users) / $125k starter [PA-022] | same | |
| Street (secondary) | | | Pro $81 to $120; Prevent $48 to $72 [PA-040] (L); CostBench Pro $6.75/mo = $81/yr [PA-061] (L); PeerSpot "$55 to $90 per endpoint per month" [PA-062] (L, implausible) |
| Deal size (secondary) | | | Vendr PANW median $41,045, avg savings 14.39% [PA-060]; CostBench Cortex XDR median $46k (n=7) [PA-061] |

### Rung estimates, list USD per year (our arithmetic from PA-023/024/011/029; before discount; 50 may be below the minimum, see PA-063)

| Rung | per EP | 50 EP | 250 EP | 1,000 EP |
|---|---|---|---|---|
| Prevent | 40 | 2,000 | 10,000 | 40,000 |
| Pro EP (EDR) | 70 | 3,500 | 17,500 | 70,000 |
| Pro EP + XTH | 90 | 4,500 | 22,500 | 90,000 |
| Pro EP + XTH + Host Insights + Forensics | 150 | 7,500 | 37,500 | 150,000 |
| Pro EP + Unit 42 MDR (MDR price borrowed from XSIAM MDR SKU, $160) | 230 | 11,500 | 57,500 | 230,000 |
| XSIAM Enterprise (per employee, 1 EP) + 100 GB/day minimum ingest | 100 + floor | 45,000 | 65,000 | 140,000 |

Street adjustment: Vendr's average saving is 14% [PA-060]. KHIPU's £49.31 vs $70 list implies roughly 5–10% off list, assuming 1.26–1.34 USD per GBP. That FX range is our assumption; no FX source was fetched.

### Cited findings (channels searched)
- **UK G-Cloud:** hits [PA-001 to PA-034]. The G-Cloud 13 file returned an XML error (miss).
- **AWS Marketplace:** the Cortex XDR listing shows no public price table [PA-070]. Azure and GCP Marketplace were not found.
- **GSA Advantage, Carahsoft, NASPO ValuePoint, Texas DIR, OMNIA:** no priced Cortex listing surfaced. The SHI Texas and SHI public-sector pages list "Cortex XDR Prevent License" / "Cortex XDR Pro License" without price (https://texas.gs.shi.com/product/39338244/Cortex-XDR-Prevent-License, https://www.publicsector.shidirect.com/product/39684722/Cortex-XDR-Pro-License).
- **CDW US** shows "Call" [PA-072]; the CDW Canada snippets are contradictory [PA-037][PA-038].
- **AI pricing:** AgentiX has no list price. It is metered in compute units [PA-058].

### Inferences
- MDR is priced as a multiple of the endpoint licence (228%), not as a flat per-endpoint fee. Every licence discount therefore flows through to MDR, and MDR more than triples the per-endpoint spend: ($70 + $160) / $70 = 3.3x.
- The street estimates of $81–$120 [PA-040] are above the $70 list. That is implausible for an enterprise vendor that typically discounts. They probably bundle support, retention or XTH. We treat them as L confidence.

### Gaps
- GSA/NASPO/Texas DIR contract prices: not found (sites blocked or not indexed).
- Spendflo, Tropic, SaaSworthy: no Cortex-specific hits.
- Reddit: no direct threads surfaced; only second-hand via CostBench.
- India GeM prices: none (see H).

---

## E. Price movement 2020–2026 and platformization economics

### Takeaway
List prices for core endpoint SKUs held flat at $40 / $70 from 2024 to 2026. Value moved instead, and SIEM-led entry became cheaper:
- Prevent's alert retention went from 30 to 180 days at the same price.
- XSIAM Enterprise went from 3 endpoints per employee to 1 at the same $100, which is effectively less endpoint coverage per dollar.
- Enterprise Plus became Premium (TIM, ASM and hot retention instead of extra endpoints).
- A $60 NG SIEM tier was added.
- EP Cloud more than doubled ($195 to $400) by bundling full CNAPP.

The big commercial move was the **Feb 2024 "platformization" offer**: no-cost Cortex XDR until incumbent contracts expire, plus no-cost migration services. It traded near-term billings for ARR and consolidation. By Nov 2026, platformized customers were two-thirds of NGS ARR.

### Timeline (dated)
- **2019-03-04:** Cortex XDR GA. Dec 2019: Traps agent becomes the Cortex XDR agent (v7.0) [PA-059].
- **2021:** Cortex XMDR partner specialisation (MSSP MDR) [PA-071].
- **2024-02-20 (Q2 FY24):**
  - FY24 billings guidance cut from $10.7–10.8B to $10.1–10.2B; revenue to $7.95–8.0B.
  - The cut was attributed to "activating our accelerated platformization and consolidation strategy". Stock fell about 28% [PA-048].
- **2024-02-21:** Cortex platform offer: "no-cost period of Cortex XDR ... until existing legacy contracts expire", plus a baseline package of "no-cost" professional services [PA-046].
  - Arora (secondary): customers face "spending fatigue"; "We intend to combat that with investing in this space and trying to accelerate platformization and consolidation" [PA-047].
  - An analyst/management estimate put it at "about 6 months' worth of free product ... on a rolling basis" [PA-049].
- **2024-04-30 (G-Cloud 14):** Prevent $40 (30d alerts), Pro $70, Pro per GB $400, per-TB $11k still listed; XSIAM Enterprise $100 with 3 EPs [PA-001 to PA-022].
- **2024-05 (Q3 FY24):** "Across these top 5,000 customers, we have completed about 900" [PA-049].
- **2024-08 (Q4 FY24):** NGS ARR $4.2B (+43%); well over 1,000 platformizations among top 5,000 [PA-050].
- **2025-02-13:** Cortex Cloud announced (Prisma Cloud plus CDR) [PA-055].
- **2025-08 (Q4 FY25):** NGS ARR $5.6B (+32%); about 400 XSIAM customers with average ARR above $1M (analyst) [PA-051].
- **2025-10:** AgentiX launched [PA-058].
- **2026-01-22 (G-Cloud 15):** Prevent alerts retention 180d; XSIAM re-tiered (NG SIEM $60, Enterprise 1 EP, Premium $140); EP Cloud $400 with CNAPP; MSSP fees published [PA-023 to PA-033].
- **2026-09-01 (Q4 FY26):** revenue $3.41B (+34%); NGS ARR $9.10B (+63%); RPO $21.2B [PA-052]. XSIAM ARR above $700M (+70%) and more than 1,000 XSIAM customers (Zacks) [PA-052].
- **2026-10-19:** XDR 6.0 / XDR One; Unit 42 MDR adds Managed AES [PA-056][PA-057].
- **2026-11-18 (Q1 FY27):**
  - XSIAM ARR about $800M (+65%); "net new platformizations hit a record of approximately 170"; "Platformized customers now represent 2/3 of our next-generation security ARR".
  - NGS ARR $9.73B (+66%, CyberArk and Chronosphere inflate the growth); Cortex revenue +53% (+40% pro forma) [PA-053].
  - About 2,670 total platformizations [PA-054].
  - Long-term target: over 4,000 platformizations by FY2030, the base for a $20B NGS ARR target [PA-052, Zacks].

### Inferences
- With no list price increase on Pro EP from at least Apr 2024 to Jan 2026, monetisation growth came from add-ons, ingestion, XSIAM per-employee seats, MDR (2.28x multiplier) and Cloud bundling, not from rate increases.
- The XSIAM endpoint-allocation cut (3 to 1 EP per employee) is a hidden price increase for endpoint-dense organisations. A company with 3 devices per employee now pays for 2 extra endpoints: 2 x $70 = +$140 per employee at list, on top of $100. It was offset by bundling TIM and ASM into Premium.

### Gaps
- Wayback snapshots of a PANW pricing page: none exists, because PANW has no public price page. Searched Wayback for the offer press release (snapshot 2026-05-14, see PA-046 archive).
- Pre-2024 list prices (2020–2023): G-Cloud 13 file not retrievable; no other primary source found.
- Exact accounting effect of the free periods (deferred revenue, financing): not found in fetched transcripts. The Q1 FY27 call noted "Contract durations remained flat year-over-year" [PA-053].

---

## F. Why ladder (5 levels each; quote + URL or "our inference")

**F1. Why price Pro per GB/day (instead of per endpoint only)?**
1. Customers want firewall, cloud and identity logs, which have no endpoints. Pro per GB "ingests numerous data sources" [PA-039].
2. Why does that matter? Ingestion is the metric SIEM incumbents (Splunk and others) charge on, so a GB metric lets PANW price directly against SIEM budgets. Our inference.
3. Why move from per-TB storage ($11k/TB) to per GB/day? It matches XSIAM's $400 per GB/day [PA-018], so an XDR customer can move to XSIAM without re-metering. Our inference from identical $400 pricing [PA-006][PA-018].
4. Why want that migration? XSIAM is the fastest-growing product, at about $800M ARR [PA-053], with larger deals (average above $1M ARR per customer [PA-051]).
5. Why does that matter to PANW? Platformized customers are two-thirds of NGS ARR with NRR above 120% [PA-053][PA-054]. Data gravity in the Cortex data lake raises switching costs. Our inference.

**F2. Why split Prevent ($40) and Pro ($70)?**
1. It lets PANW enter AV-replacement deals at a lower price. Prevent is "a comprehensive endpoint protection solution" without D&R [PA-039].
2. Why not give EDR away? EDR telemetry drives storage and compute cost: Pro includes 30-day data retention, Prevent only alerts [PA-001][PA-002].
3. Why raise Prevent's alert retention to 180 days in 2026 at the same price [PA-023]? To make Prevent a credible on-ramp against competitors' entry tiers. Our inference.
4. Why care about on-ramps? Over-licence installs fall back to Prevent policy [PA-044], so every Prevent seat is a ready Pro upgrade target. Our inference.
5. Why? The upsell (+75%) costs no redeployment because it is the same agent. Our inference.

**F3. Why bundle endpoints into XSIAM per-employee pricing (and then cut from 3 EP to 1)?**
1. Per-employee pricing gives the CISO a predictable number: "XSIAM Enterprise is priced per Employee tier" [PA-016].
2. Why bundle endpoints at all? It makes XDR the default agent inside every SIEM replacement and displaces the CrowdStrike/MDE agent. Our inference.
3. Why reduce to 1 EP per employee (2026) [PA-026]? Three endpoints per employee over-gave value. Re-pricing extra endpoints at $70 lifts revenue per customer. Our inference.
4. Why add a no-endpoint NG SIEM tier at $60 [PA-028]? To win SIEM deals where the customer keeps another EDR. This pairs with the 2026 Targeted Sensor, which runs "alongside third-party EDRs" [PA-056].
5. Why accept coexisting with a rival EDR? Land in the SOC data layer first and convert the agent later. "Customers can move to the full Enterprise XDR sensor later" [PA-056] (paraphrase).

**F4. Why free-switch incentives (Feb 2024)?**
1. To overcome incumbent contract lock-in: free "until existing legacy contracts expire" [PA-046].
2. Why now? Customers showed "spending fatigue" [PA-047], so an incremental tool sale was hard.
3. Why accept the billings hit (guidance cut by about $600M) [PA-048]? Consolidated platform customers are worth more over their lifetime: NRR above 120%, two-thirds of ARR [PA-053].
4. Why use free product rather than discounting? A discount resets the renewal price lower. A free period keeps the list price ($70 unchanged through 2026 [PA-024]) as the anchor for renewal. Our inference.
5. Why protect the anchor? The MDR price is computed as a percentage of the $70 list [PA-029], so list integrity props up services revenue. Our inference.

**F5. Why bundle MDR (and price it as 228% of the endpoint)?**
1. Many buyers lack SOC staff. MDR provides "24/7 monitoring" and response (Unit 42 MDR datasheet).
2. Why tie the price to the endpoint list? It scales automatically with fleet size and licence discount [PA-029].
3. Why include XTH with XMDR [PA-015]? Analysts need extended telemetry, and including it removes a $20 objection.
4. Why add Managed AES in 2026 [PA-057]? To attach services to the new AI-agent risk category and sell XDR ONE. Our inference.
5. Why push services? Services make the Cortex agent stickier (operational dependency) and lift revenue per endpoint about 3.3x. Our inference from (70 + 160) / 70.

---

## G. Buyer side

### Takeaway
Buyers gain consolidation and the free overlap period. Their costs are hidden in metered extras:
- ingestion floors (XSIAM 100 GB/day minimum = $40k list)
- retention blocks
- forwarding fees (paying to send your own endpoint data to another SIEM)
- compute units for queries and AI
- services quoted separately

Public complaint evidence is thin and mostly secondary.

### Cited findings
- **Forwarding:** $10–20 per endpoint per year, or $40 per GB/day [PA-014].
- **Extra retention priced per block:** e.g., hot +30 days at $7.50 per endpoint [PA-012].
- **AgentiX:** consumes compute units at $150 each, minimum 50 [PA-013][PA-058][PA-064].
- **First-year TCO (secondary, L):** blogs claim real first-year cost runs "40–60% above the base license fee" once Data Lake, support and services are added [PA-040].
- **Renewals (secondary, L):** CostBench reports renewal increases of 15–20% [PA-061].
- **SOC staffing:** XSIAM is positioned to automate SOC work, and MXSIAM bundles "MDR, MTH, and SOC Engineering services" [PA-030].

### Inferences
- **Lock-in:** for a buyer who wants to keep a third-party SIEM, the forwarding SKU is an exit tax: 1,000 endpoints x $10 = $10,000 per year.
- **Loss of control:** XSIAM's re-tiering removed 2 free endpoints per employee. Buyers renewing from 2024 terms may see endpoint line items appear.

### Gaps
- Gartner Peer Insights and G2 pricing comments not retrieved (G2: "has not provided pricing information").
- No first-hand Reddit threads found.

---

## H. India and SMB

### Takeaway
No public INR pricing, GeM catalogue entry or Indian tender award for Cortex was found. Palo Alto sells through partners who quote in INR on request.

Cortex is structurally not an SMB endpoint product:
- 200-endpoint retention language in the docs
- 50-unit compute minimum
- XSIAM ingestion floor of 100 GB/day
- MSSP parent at $25k

That said, Prevent at $40 is cheap per seat at list.

### Cited findings
- **GeM:** search found EDR/XDR tenders (StockHolding EDR RFP on GeM; CSIR-NAL SIEM/XDR; NECTAR XDR), but none naming Palo Alto or Cortex [PA-066]. Many GeM bids apply Make-in-India local-content preferences (cited in the same tender documents).
- **Indian partners:** they claim "distributor pricing and can provide formal INR quotations" but publish no numbers [PA-067].
- **Minimums:**
  - Docs mention retention "on a minimum of 200 endpoints" [PA-063].
  - Compute units minimum 50 [PA-064].
  - XSIAM minimum 100 GB/day [PA-045].
  - MSSP parent $25,000 [PA-033].
- **Quotes start at 1,000 users:** the KHIPU G-Cloud sizing starts at "Small / 1000 Users" [PA-034].

### Inferences
- **Effective SMB route:** an MSSP holding a Cortex MSSP parent tenant. The $25k parent fee is amortised across many small clients [PA-033].
- **Positioning against Seqrite:** PANW is unlikely to compete for sub-200-seat Indian SMB deals. Its price ladder and minimums target enterprise and government. The Make-in-India preferences in GeM create a further structural disadvantage versus domestic vendors (inference from PA-066 tender text).

### Gaps
- India distributors (e.g., Ingram Micro, Redington): not confirmed by any source found.
- INR list or street prices: not public. Searched: GeM, CPPP (not reached), partner sites, PANW India site.
- Did not check: India-specific promotions, and whether a PANW India data-residency tenant exists for Cortex.

---

### Source-channel hit/miss log
- **Hits:**
  - G-Cloud 14 and 15 (PANW price files plus KHIPU quote)
  - PANW TechDocs (XDR 3.x/5.x, XSIAM 3.x, licence allocation)
  - PANW press releases and blogs
  - Q1 FY27 transcript (Motley Fool)
  - Zacks, Futurum, SDxCentral, Yahoo summaries
  - CostBench, Vendr, cipherssecurity, edrcost (secondary)
- **Partial (snippet only, fetch blocked):** itprice, CDW US/CA, SHI Texas/public sector, PCNation
- **Misses:**
  - G-Cloud 13 file (XML error)
  - AWS Marketplace prices (no public table)
  - Azure/GCP Marketplace
  - GSA Advantage, Carahsoft, NASPO, Texas DIR, OMNIA
  - Spendflo, Tropic, SaaSworthy
  - Reddit direct threads
  - GeM/CPPP Cortex entries
  - Investor-relations PDFs (403)
  - Insider Monkey Q2 FY24 transcript (paywalled)
