# Trend Micro (TrendAI): endpoint pricing, licensing and bundling dossier (as of 7 Dec 2026)

Scope: TrendAI Vision One endpoint rungs (EPP → EDR → XDR → MDR) plus the adjacent modules that draw on the same credit pool, and the Worry-Free SMB line. USD is the primary currency, with AUD, GBP and INR where found. Register: `research/pricing/sources_trend.csv` (TM-001…TM-069). Local copies: `research/pricing/evidence/trend/TM-xxx.*`, with unprocessed downloads in `evidence/trend/_raw/`. Confidence: **H** = primary source, or two secondaries that agree. **M** = one credible secondary, or a primary seen only through a search summary. **L** = forum, estimate or snippet only.

**Headline finding.** Trend publishes **no per-credit price on its own site**. However, the public AWS Marketplace contract dimension for "TrendAI Flex (credits)" is **US$1.00 per credit per 12-month contract** (TM-015). That figure is corroborated by a 2023 review that found US$1.05 per credit (TM-016) and by CDW's *list* price of **$299.25** for a 300-credit Endpoint Security Pro seat (TM-022). Applying the official credit rate card (TM-001) gives an effective list price of **Core $45, Essentials $65 and Pro $300 per endpoint per year**, with a standalone EDR sensor at $20. Street prices run about 8–25% below list (TM-022–025, TM-048).

---

## A. Inventory and naming: what does Trend sell in the endpoint space, and what have the names meant?

### Takeaway
Since 5 Jan 2026 everything enterprise-side has been sold as one SKU, **TrendAI Flex (credits)**, which is spent on Vision One "packages". Endpoint has four packages: XDR sensor, Core, Essentials and Pro. Legacy names (Apex One, Cloud One, Deep Security, "Trend Vision One Credits") are being retired into that one SKU. Worry-Free (SMB, per-user) survives as a separate ladder, but it is being pushed toward the Vision One console.

### Cited findings
**Platform and licence**
- The enterprise business was renamed **TrendAI** on 23–24 Mar 2026 ("not a cosmetic change"), and consumer moved to TrendLife ([Trend newsroom](https://newsroom.trendmicro.com/2026-03-23-Trend-Micros-Enterprise-Business-is-now-TrendAI-TM)). This is carried from the baseline report.
- From **January 2026** "the TrendAI Flex (credits) license became the only license available for purchase" for Vision One. Existing licences auto-converted to credits (TM-013).
- "Effective January 5, 2026, TrendAI introduced a new 'TrendAI Flex License / Platform Usage and Credits' app…" and "Beginning February 2026, regional price is renamed from 'Trend Vision One Credits' to 'TrendAI Flex (credits)' for the SKU and in the credit calculator." Flex was announced publicly on 25 Feb 2026 (TM-045).
- Flex "applies to all customers purchasing TrendAI Vision One SaaS solutions and packages, though the model is **not yet available for on-premises or customer-hosted solutions**" (TM-012).

**Endpoint packages (current, from the Vision One rate card)** (TM-001–TM-008)

| Package | What it is | Credits/endpoint/month | Credits/endpoint/year |
|---|---|---|---|
| XDR for Endpoints (EDR) | EDR sensor only, which can sit beside third-party EPP | 1.67 | 20 |
| Endpoint Security **Core** | Anti-malware, web reputation, firewall, device control, DLP, application control, IPS for laptops/PCs "and more" | 3.75 | 45 |
| Endpoint Security **Essentials** | Core + XDR for Endpoints (EDR) | 5.42 | 65 |
| Endpoint Security **Pro** | Essentials + integrity monitoring, log inspection, server IPS, recommendation scan, container protection (critical servers/workloads) | 25 | 300 |
| Add-on: Sandbox auto-submission | Core/Essentials only; units must equal device count | 0.58 | 7 |
| Add-on: Data Security for Endpoints | Data-lineage sensor | 2.5 | 30 |
| Add-on: SAP Scanner (Pro only) | NetWeaver VSI | 400 per SAP host | 4,800 |

- Server & Workload Protection (the former Deep Security / Cloud One Workload Security agent) bills through the same packages, and enabling recommendation scans moves an endpoint to the Pro rate (TM-009). Pay-as-you-go sizes (Essentials, Small, Medium, Large, Not Cloud) exist only for SWP-managed agents (TM-017–020).
- A Japanese KB (updated 28 May 2024) shows the three-tier V1ES structure already existed in 2024 under the product names "Standard Endpoint Protection" (Apex One lineage), "Server & Workload Protection" (Deep Security lineage) and "XDR Sensor" (TM-051).

**Legacy and retiring**
- **Apex One as a Service**: end of sale 31 Dec 2025, end of life 31 Dec 2027, migrating to Vision One Endpoint Security. Apex One (Mac) SaaS reached end of sale in Nov 2025 (TM-052). No on-prem Apex One EOL date was found (third-party endoflife.ai, unverified).
- Transitional reseller SKUs still on CDW include "Cloud One for Government Endpoint Security Vision One EDR" (VONN0091/0092), "Cloud One Endpoint Security with XDR" (CXRA0069), "Apex One as a Service: Endpoint Sensor XDR Edition" (SKNN0010), "XDR Endpoint and Server" (SKNI0001), "XDR Endpoint, Server and Cloud Workloads" (SKRF0040) and "Vision One XDR AddOn – Endpoint Server and Cloud Workload" (SKNA0096) (evidence `_raw/raw-cdw-*.html`; see TM-022–039 for priced ones). These SKU families show the naming lineage: Apex One/Cloud One SKUs, then "XDR" SKUs (2021–23), then "Vision One Endpoint Security" (VONN/VORN) SKUs.
- CDW SKU prefixes as observed: **VONN** = new, **VORN** = renewal, **VONA/VORA** = the "A" variant (seen on explicitly *Academic* SKUs such as VONA0041; whether every VONA SKU is academic is unconfirmed), **WFNN/WBNM** = Worry-Free new, and **MDNN** = Managed XDR.

**Adjacent modules on the same credits** (TM-067, TM-061, TM-062)
- Email & Collaboration Core/Essentials/Pro: 25/50/105 credits per user per year. XDR for Email: 5.
- CREM Core/Essentials: 20/50 per assessed device. Cloud account assessment: from 1,000 per account per year.
- ZTSA Private Access 50, Internet Access 60, Internet + AI Secure Access 85 per user per year.
- Mobile Security: 5 per device. Container Security: 1,100 per node. NDR: 12,500 per 500 Mbps. Threat Intelligence Hub: 80,000 per tenant.
- Agentic SIEM: 3 credits/GB third-party analytic ingestion and 1/GB archival.
- AI Application Security: 800 credits per 150k API calls, or 600 per self-hosted instance per month (credit charging began 23 Mar 2026).
- Forensics evidence: 400 credits/GB. Data Pipeline outbound: 800 credits/TB.

**Services and SMB**
- **Service One Complete**: "24/7/365 high alerts monitoring, priority support case handling, full advanced managed detection and response, a designated service manager, and guaranteed access to global Incident Response team, including 40 hours" ([Trend Service One](https://trendmicro.com/en/business/services/service-one.html), via search summary). **Service One Essentials** = Managed XDR in Japanese pages ([JP](https://www.trendmicro.com/ja_jp/business/services/managed-xdr.html)). MDR/Service One does **not** appear in the public credit rate card (TM-001).
- **Worry-Free ladder** (per user): Worry-Free Services (Standard) → Worry-Free Services Advanced (adds Hosted Email Security / Cloud App Security for M365) → Worry-Free XDR → Worry-Free with Managed XDR → Worry-Free with Co-Managed XDR (MSP). The upgrade path is "Update your Worry-Free Services console to TrendAI Vision One and add… CREM" (TM-042; baseline `research/04_trendmicro.md`). A WFS EDR add-on SKU also exists (TM-036).
- **MSP**: Trend Micro Remote Manager plus Licensing Management Platform (LMP), with monthly PAYG billing (TM-065). Vision One for MSP bills on the same endpoint credit table (TM-010).

**"One License. Infinite Access."** The phrase was not found on any current Trend page, the Flex release or the docs. The closest wording is "TrendAI Flex provides one license to easily manage them all" (Rachel Jin, TM-045) and "all with one license" (TM-044).

### Inferences
- **What the names signal (our inference):** "Apex One" and "Deep Security" were product brands. "Vision One Endpoint Security Core/Essentials/Pro" makes endpoint a *package* inside a platform. "TrendAI Flex" removes product names from the order form entirely, so the buyer purchases a currency, not a product. The TrendAI rebrand signals an AI-security company rather than an AV company.
- Essentials is priced at exactly Core + EDR (3.75 + 1.67 = 5.42/month). **There is no bundle discount for EDR**, so the tier is a convenience label, not a price incentive.

### Gaps
- Exact date the "Trend Micro One" / "Trend Vision One" names and the original 2022–23 credits launched: not found. Searched the Trend newsroom, docs and web. The doc "introducing-credit-based-licensing" now returns "unavailable".
- On-prem Apex One EOL: not public (Trend lifecycle list seen only via search summary).
- Worry-Free Co-Managed XDR SKU and price: not public. Searched CDW, Trend MSP pages and web.

---

## B. Contents: feature-by-tier matrix, holdbacks, cheapest paths to EDR/XDR/MDR, retention, support, API

### Takeaway
The meaningful split is **desktop (Core/Essentials) vs critical server (Pro)**. EDR is held back from Core but sold as a 20-credit add-on. The cheapest EDR path is Essentials (65 credits ≈ $65) or EDR-only beside another EPP (20 ≈ $20). The cheapest MDR path is the SMB Worry-Free Managed XDR SKU (~$94/user street). Workbench retention is a fixed 180 days, and anything longer costs SIEM credits.

### Cited findings
Feature matrix (TM-051 KA-0016193, 2024-05-28; consistent with TM-001):

| Feature | Core (EPP) | Essentials (EPP+EDR) | Pro (servers) |
|---|---|---|---|
| Primary target | Desktops, basic servers | Desktops, basic servers | Critical servers/workloads |
| Win/Linux/macOS | ✓ | ✓ | ✓ |
| AM, behaviour, ML, web reputation | ✓ | ✓ | ✓ |
| Device control | ✓ | ✓ | ✓ |
| **DLP** | ✓ | ✓ | **N/A** |
| Firewall, app control, OS-level IPS, virtual env. protection | ✓ | ✓ | ✓ |
| **EDR/XDR** | **Option (+20 credits)** | ✓ | ✓ |
| Server-application IPS | – | – | ✓ |
| Integrity monitoring / log inspection | – | – | ✓ |
| Container protection, recommendation scan | – | – | ✓ (TM-001) |
| Sandbox auto-submission | +7 credits | +7 credits | not compatible (TM-006) |

- **Holdbacks:** EDR (Core), server-application IPS, FIM and log inspection (Pro only), automatic sandboxing (paid add-on), data lineage (paid add-on), and SIEM retention beyond the defaults (credits) (TM-001, TM-063).
- **Retention:** "Data from Workbench has a fixed retention period of 180 days." Retention for Agentic SIEM & XDR data "can be extended… by using credits." Older docs gave a 30-day default for Search and Observed Attack Techniques, with endpoint data retention as a separate licence (TM-063). Analytic retention costs 0.2 credits/GB-month and archival 0.05 (TM-062).
- **Free tier:** "Essential Access" gives "limited but powerful apps and features… at no extra cost" to holders of a supported product licence (TM-068).
- **Trial:** 30-day trial. In 2023 it carried 28 free credits (TM-016). Trial licences do not convert to credits (TM-049).
- **Cheapest MDR, SMB:** Worry-Free Managed XDR, CDW advertised $93.99/user versus $73.99 for WF XDR. The managed layer is therefore ≈ $20/user/yr on top of WF XDR at street (TM-034, TM-035). **Enterprise:** legacy "Managed XDR Detection & Response for Users Advanced" at $37.99/user (251–500 band; TM-037) on top of an XDR licence.
- **Support/API per tier:** no per-tier difference is documented. Priority support and a service manager are bundled into Service One Complete (see A).

### Inferences
- DLP being N/A in Pro reflects the Deep Security lineage: Pro is a server SKU, not "Essentials-plus". Buyers who want desktop DLP and FIM need two packages on different endpoints. One package applies per endpoint (TM-010).
- 180-day Workbench retention is generous compared with EDR-only competitors. Raw telemetry beyond the defaults is monetised through SIEM credits, so **retention is the hidden upsell** (our inference).

### Gaps
- Service One Essentials/Complete price and credit draw: not public. Searched the rate card, CDW, AWS, G-Cloud and web.
- Per-tier API rate limits and support SLAs: not public in the docs searched.

---

## C. Licensing mechanics: how credits work

### Takeaway
Credits are bought upfront for a term at ~$1 list each. They are **drawn down monthly** (since Jan 2026) based on the 85th-percentile daily device count, can be **moved between modules within the term**, and **expire at term end**. Before 2026 the rule was "allocated, not consumed." Worry-Free and the MSP products remain per-user and per-seat.

### Cited findings
- Units by module: endpoint, user, GB, 500 Mbps, cloud account, node, 500,000 scans (TM-049, TM-001).
- **Billing math:** "Your credit drawdown is determined based on the snapshot that falls at the **85th percentile** of your usage distribution for active usage days that month (disregarding the highest 15% of usage days)… deducts… on the first of the following month." Volume packages bill cumulatively, and drawdowns are rounded to the nearest credit (TM-011). Trend frames it as lowering "the risk of overpaying for short-term spikes such as incident response or onboarding" (TM-011).
- **Which endpoints count:** active endpoints (reported in the last hour) and long-lived ones (>7 days between first and last report, even if now offline). Inactive non-long-lived endpoints are free. Trend advises deleting stale endpoints or setting auto-removal (TM-010).
- **Expiry and reallocation:** "Credits expire at the end of your contract term." "You can shift unused credits to another… solution at any time during your contract term" (TM-012).
- **Old vs new model (movement):** Sept 2025: "Credits are not consumed but allocated throughout your contract term" (TM-043). Dec 2026: "purchased for a set term, and drawn down monthly based on actual usage" (TM-044).
- **Conversion tables:**
  - Legacy seats: Core 45, Essentials 65, Pro 300 credits/seat (TM-009).
  - Other licences: units × monthly rate × remaining months, rounded up. Example: 100 CREM Core × 1.67 × 9 = 1,503.
  - Existing Flex licences: 12,000 credits bought 1 Oct 2025 became 9,000 after 1 Jan 2026 (TM-013).
  - On-prem and trial licences do not convert (TM-049).
- **Overage:** the balance can go negative and service continues. The rep then asks for a top-up, and under the Global Products Agreement the customer is "liable for excess usage fees". Fees are non-refundable (TM-049, secondary summary of the GPA). The calculator's "recommended purchase" adds back overused credits (TM-014).
- **Calculator:** in-console (Platform Usage and Credits → All available solutions → Estimate credit usage). It outputs credits, not dollars (TM-014).
- **Minimums / term:** AWS public contract = 12 months, per-credit dimension, Private Offers for custom terms (TM-015). Ciphers Security claims a "one-credit minimum" (TM-050, secondary, L). No published enterprise minimum.
- **Channels:** sales rep, AWS Marketplace, or Microsoft Marketplace, where "each 'user' equates to one credit" (TM-060). PAYG via AWS only, for SWP agents, containers, CREM cloud, File Security and XDR for Cloud (TM-017–021).
- **Per-user vs per-endpoint:** endpoint packages are per endpoint (VMs, VDI and cloud instances included). Email/ZTSA are per user. Worry-Free is per user (TM-029–034). The 2020 MSP FAQ says WF bundles cannot mix seat counts (TM-065).
- **MSP monthly:** "monthly pay-as-you-go billing, aggregate license discounts, and no minimum license requirements" (Westcon datasheet, TM-065). Vision One for MSP uses the same endpoint credit table (TM-010). MSP use of Vision One requires partner terms (TM-049).

### Licensing-structure diagram

```mermaid
flowchart LR
  subgraph BUY["How you buy"]
    Q["Trend quote / partner"]:::b
    AWS["AWS Marketplace<br/>Flex (credits) $1.00/credit/12m<br/>(TM-015)"]:::b
    AZ["Microsoft Marketplace<br/>1 'user' = 1 credit (TM-060)"]:::b
    PAYG["AWS PAYG hourly<br/>SWP agents $0.007–0.047/h<br/>(TM-017–020)"]:::p
  end
  Q --> POOL
  AWS --> POOL
  AZ --> POOL
  LEG["Legacy licences<br/>Apex One SaaS, SWP seats, Flex 2025<br/>auto-convert Jan 2026 (TM-013)"]:::g --> POOL
  POOL(("TrendAI Flex<br/>credit balance<br/>expires at term end<br/>can go negative")):::r
  POOL -->|"monthly drawdown<br/>85th-pct snapshot (TM-011)"| EP
  POOL --> ADJ
  POOL --> SOC
  subgraph EP["Endpoint packages / yr"]
    E0["EDR sensor 20"]
    E1["Core 45"]
    E2["Essentials 65 = Core+EDR"]
    E3["Pro 300 (servers)"]
    E4["+Sandbox 7 · +Data 30 · +SAP 4,800"]
  end
  subgraph ADJ["Adjacent on same pool / yr"]
    A1["Email 25/50/105 per user"]
    A2["CREM 20/50 per device"]
    A3["ZTSA 50–85 per user"]
    A4["Mobile 5 · NDR 12,500/500Mbps"]
  end
  subgraph SOC["SecOps / AI"]
    S1["Agentic SIEM 3 cr/GB"]
    S2["AI App Sec 800/150k calls"]
    S3["Retention 0.2 cr/GB-mo"]
  end
  PAYG -.separate bill.-> EP
  subgraph SMB["Separate per-user ladder (not credits)"]
    W1["WFS ~$25"] --> W2["WFS Adv ~$42–60"] --> W3["WF XDR ~$74"] --> W4["WF Managed XDR ~$94"] --> W5["Co-Managed via MSP<br/>LMP monthly"]
  end
  W4 -.console upgrade.-> POOL
  classDef r fill:#fde2e2,stroke:#c00;
  classDef b fill:#e3efff,stroke:#36c;
  classDef p fill:#fff4d6,stroke:#c90;
  classDef g fill:#eee,stroke:#888;
```

### Inferences
- The 85th-percentile rule is lenient on spikes but **strict on idle devices**: a laptop that reported once more than seven days after its first check-in stays billable until deleted (TM-010). Hygiene becomes a cost lever (our inference).
- The switch from "allocated" to "drawn down monthly, expiring" moves Trend from a seat-entitlement model to a **use-it-or-lose-it consumption commitment**, similar to cloud committed-spend contracts (our inference from TM-043 vs TM-044).

### Gaps
- Credit price at volume, multi-year discounts and committed-spend tiers: not public. Searched the AWS listing (public dimension only), Azure (JS-rendered, not retrieved), Trend docs, Vendr (403) and Reddit (no relevant threads found).
- Remote Manager / LMP monthly per-seat MSP price: not public. Searched Trend MSP pages, the Westcon datasheet and web.

---

## D. Price: list, marketplace, government, reseller, street

### Takeaway
At list, an **endpoint costs ~$45 (EPP), $65 (EPP+EDR) and $300 (server)** per year. Street pricing is ~$50 for Essentials at 500–1,000 seats and $239–265 for Pro. SMB Worry-Free runs ~$25–60 per user per year, ~$74 with XDR and ~$94 with managed XDR. Government contracts take ~5% off GSA. Indian street prices for Worry-Free are far lower (₹950–2,000 ≈ $11–23).

### Cited findings
**Marketplace (primary)**
- AWS `prodview-u2in6sa3igl7c` "TrendAI Vision One™": 12-month contract dimension "TrendAI Flex (credits)… **$1.00**". It also notes "Trend provides custom pricing via Private Offer". Additional usage: Endpoint Essentials $0.007/h, Small $0.011, Medium $0.032, Large and Non-Cloud $0.047; Container $0.168/node-h and $0.017/pod-h; CREM $0.12 per 500 resources-h; File $0.013/scan and $1.155/bucket-h (TM-015, TM-017–021).
- AWS `prodview-rs3ffi5ouun3g` "Vision One Endpoint Security Agent" (EC2 Image Builder component) is listed free; billing goes via the platform (`_raw/raw-aws-rs3ff.html`).
- 2023: credits at $1.05 on AWS (TechRadar, TM-016). The ~5% drop from $1.05 to $1.00 is an inference from two points with differing scope.
- Microsoft Marketplace: price not retrieved (JS). One marketplace "user" = 1 credit (TM-060). GCP Marketplace: no Trend Vision One credit listing found (searched web; gap).

**Reseller (CDW US, advertised, Dec 2026; term usually 12 months, not always stated)**

| SKU | Product | Band | CDW list | Advertised | Credit-list equivalent | Register |
|---|---|---|---|---|---|---|
| VONN0052 | V1 Endpoint Security Pro | 51–250 | $299.25 | $264.99 | $300 | TM-022 |
| VORN0051 | Pro renewal | 51–250 | $299.25 | $264.99 | $300 | TM-024 |
| VONN0054 | Pro | 501–1000 | $270.07 | $238.99 | $300 | TM-023 |
| VONA0042 | Pro (possibly academic) | 1–50 | $236.25 | $209.99 | – | TM-026 |
| VORN0044 | Essentials renewal | 501–1000 | $54.01 | $49.99 | $65 | TM-025 |
| VONA0041 | Essentials Academic 12m | 25,001+ | – | $23.99 | – | TM-028 (L) |
| VONA0026 | Core (possibly academic) | ? | – | $29.99 | $45 | TM-027 (L) |
| WFNM0021 | Worry-Free Services | 2–25 | $26.55 | $24.99 | – | TM-033 |
| WBNM0011 | WFS Advanced | 5–25 | $62.86 | $59.99 | – | TM-029 |
| WBNM0012 | WFS Advanced | 26–50 | $52.50 | $49.99 | – | TM-030 |
| WBNM0013 | WFS Advanced | 51–250 | $48.56 | $45.99 | – | TM-031 |
| WBNM0014 | WFS Advanced | 251–500 | $44.02 | $41.99 | – | TM-032 |
| WBNI0014 | WFS Adv + Hosted Email | 251–500 | $33.01 | $31.99 | – | TM-038 |
| WFNN0166 | Worry-Free XDR 1yr | 51–250 | $78.47 | $73.99 | – | TM-034 |
| WFNN0195 | WF Managed XDR | (251?) | $99.75 | $93.99 | – | TM-035 |
| WFRN0080 | WFS EDR add-on renewal 1yr | 51–250 | $29.90 | $28.99 | – | TM-036 |
| MDNN0076 | Managed XDR for Users Advanced | 251–500 | – | $37.99 | – | TM-037 |
| CMNN0103 | WFBS Advanced (on-prem) +1yr | 51–250 | $62.29 | $58.99 | – | TM-039 |

- Other resellers: CDW-G WF XDR $73.81 against a $78.47 reference; Newegg WF XDR renewal $64.99 (51-unit minimum) (TM-066). TrustRadius reseller: $178.99 Pro, $26.99 Core (TM-050, L). SHI, Insight and Amazon were searched without a usable hit (gap).

**List / vendor store**
- Trend AU SMB shop (Wayback): 2021–22 WFS Standard AU$56.19, WFS Advanced AU$102.45, WF Advanced on-prem AU$92.30 per user per year (TM-040). Dec 2023 and Dec 2024: WFS AU$59.00, WFSA AU$93.56 (TM-041). **By Dec 2026 the shop URL serves the Vision One SMB page with no prices** (TM-042).
- US/UK/IN Worry-Free pricing pages: the en_us/en_gb product-comparison URLs return 404 (`_raw/raw-us-wf-compare.html`). No public US/UK/IN list was found.
- 2020 US switch promo: XDR for Users $30 (501+) and $35 (101–500) per user (TM-064, L).

**Government**
- US: Carahsoft GSA MAS 47QSWA18D008F. DoD ESI BPA N660101-23-A-0049 (2023-07-15 to 2032-09-04) carries an "ESI Catalog Discount from GSA = 5.4%" and "final pricing is negotiated 'per Opportunity'" (TM-046). GSA Advantage unit prices were not retrieved (JS site; gap). NASPO and Texas DIR were not checked this session (gap).
- UK G-Cloud 14 (search summaries): Computacenter "Trend Micro One" £10.50/licence; Phoenix MXDR £10.50/unit; others MXDR £29.17/licence or user. The listings now sit under G-Cloud 15 with no price shown (TM-059, L). The Vision One Enterprise Security Platform listing shows only consultancy day rates of £500–£1,050 (`_raw/raw-gcloud-303500277886690.html`).
- India GeM/CPPP: tenders found, but no unit prices (ECGC 750 Apex One renewals plus 50 new, Jan 2024; ECIL Apex One + DLP+ renewal, EMD ₹23,000, Oct 2025) (TM-058).

**Street / benchmarks**
- Vendr: median Trend contract $30,132/yr, range $10,171–$50,394, n≈6 (TM-047, L).
- VendorBenchmark: Vision One deals close at a median 24% off list, 18% under $250k (TM-048, L).
- CDW advertised versus CDW list shows 5–12% off. Pro list at 501–1,000 is 10% below the 51–250 list (TM-022, TM-023).

**Worked price ladder (estimates, labelled)**

| Rung (per year) | 50 devices | 250 devices | 1,000 devices | Basis |
|---|---|---|---|---|
| Core (EPP) list | $2,250 | $11,250 | $45,000 | 45 cr × $1 × n (TM-002, TM-015) |
| Essentials (EPP+EDR) list | $3,250 | $16,250 | $65,000 | 65 × $1 × n |
| Essentials street | ~$2,665 | ~$13,325 | **$49,990** (CDW $49.99) | 18% off <$250k (TM-048); CDW (TM-025) |
| Pro (servers) list | $15,000 | $75,000 | $300,000 | 300 × $1 × n |
| Pro street | ~$13,250 | **$66,248** | **$238,990** | CDW $264.99 / $238.99 (TM-022/023) |
| Essentials + MDR (enterprise) | ~$5,150 | ~$25,700 | ~$103,000 | $65 + $37.99 legacy MDR SKU (TM-037), L |
| WFS Advanced (per user) | **$2,500** | **$11,498** | n/a (no band) | CDW $49.99 / $45.99 (TM-030/031) |
| Worry-Free XDR | ~$3,700 | **$18,498** | n/a | CDW $73.99 (51–250 band used for 50) (TM-034) |
| WF Managed XDR (MDR) | ~$4,700 | **$23,498** | n/a | CDW $93.99 (TM-035) |
| PAYG Essentials (always-on server) | $3,066 | $15,330 | $61,320 | $0.007 × 8,760 h × n (TM-017) |

- Cross-check: always-on PAYG Essentials comes to $61.32/yr, close to 65 credits ($65). That agreement suggests the $1/credit list price is internally consistent (our arithmetic).

**MDR / Companion**
- MDR per-endpoint price: not public for Service One. Only the SKU proxies above exist (TM-035, TM-037).
- TrendAI Companion price: not public and absent from the rate card (TM-001). Searched docs, the rate card, AWS and web.

### Inferences
- CDW's $299.25 Pro list price ≈ 300 credits × $1, which suggests the **reseller price book is now derived from credits at ~$1**. On that reading, Essentials should be ~$65 list; CDW's $54.01 at 501–1,000 implies ~17% volume discount (our inference).
- The withdrawal of the AU self-serve shop between Dec 2024 and Dec 2026 means **Trend no longer exposes any SMB list price directly** (TM-042).

### Gaps
- GSA Advantage, NASPO, Texas DIR unit prices; SHI, Insight, Amazon US; GCP Marketplace listing ID: not retrieved (JS-only or no hit).
- Microsoft Marketplace credit price: not retrieved.
- JPY prices: JP AWS price page holds only the tier matrix, no yen figures (`_raw/raw-jp-aws-price.html`).

---

## E. Movement 2020–2026

### Takeaway
List prices have barely moved. The **unit of sale** has: seats (2020–22), then allocatable credits (2023–25), then expiring monthly-drawn credits as the only licence (Jan 2026). SMB list prices became invisible. Financially, Vision One/SaaS is growing 37–46% inside a 6%-growth company, and 2026 AI token costs are squeezing margin.

### Cited findings — timeline
| Date | Event | Register |
|---|---|---|
| Jul 2020 | US switch promo: XDR for Users $30–35/user | TM-064 |
| May 2020 | MSP model: partner is customer, LMP seat counting, monthly PAYG | TM-065 |
| 2021–22 | AU list: WFS AU$56.19, WFSA AU$102.45 | TM-040 |
| c.2023 | Vision One credits at $1.05 on AWS; 28-credit trial | TM-016 |
| 2023–25 | Old credit rates: EDR sensor 20, Advanced Endpoint Security 45, Advanced SWP 235 per deployment | TM-050 |
| Jul 2023 | Carahsoft DoD ESI BPA starts (5.4% off GSA) | TM-046 |
| Dec 2023–Dec 2024 | AU list: WFS AU$59.00 (+5.0%), WFSA AU$93.56 (−8.7%) | TM-041 |
| May 2024 | V1ES Core/Essentials/Pro matrix published (JP KB) | TM-051 |
| Feb 2025 | Reuters: Bain/Advent/EQT/KKR vie to take Trend private (~¥1.32tn); no deal reported since | TM-054 |
| Sep 2025 | Credits "not consumed but allocated" | TM-043 |
| 31 Dec 2025 | Apex One as a Service end of sale | TM-052 |
| 5 Jan 2026 | Monthly drawdown begins; Flex is the only licence; auto-conversion | TM-011, TM-013, TM-045 |
| Feb 2026 | SKU renamed "TrendAI Flex (credits)" | TM-045 |
| 25 Feb 2026 | TrendAI Flex press launch | TM-045 |
| 23 Mar 2026 | TrendAI rebrand; AI Application Security starts charging credits | baseline; TM-061 |
| Dec 2026 | AU shop gone; AWS public credit $1.00 | TM-042, TM-015 |
| 31 Dec 2027 | Apex One SaaS end of life | TM-052 |

- **Server price step-up (estimate):** old Advanced SWP 235 → new Pro 300 credits (+27.7%). Pro now includes EDR, and old SWP + EDR (235 + 20 = 255) → 300 is +17.6%. Desktop Core held at 45 (= old "Advanced Endpoint Security") (TM-050 vs TM-004; L because the old rates come from a secondary source).

**Financials (Trend Micro Inc., TSE 4704)**
- Q3 2026 (12 Nov 2026):
  - Company ARR US$1.76B (+6%); Enterprise (TrendAI) ARR US$1.292B (+8%); consumer US$463M.
  - **SaaS ARR US$564M (+46%)**; NRR 119%; services ARR US$88M (+25%).
  - **MSP platform ARR +155%**; >420 strategic MSPs; US$1B cumulative AWS Marketplace sales (Aug 2026).
  - FY26 guidance: net sales ¥301.5B, operating income ¥44.4B (TM-053). Credits are not mentioned in the release.
- Q3 2026 slides: Vision One ARR ≈ US$796M (+37%), 61% of TrendAI ARR. India +66%, Japan +53%, Germany +40%, US +20% ([Investing.com](https://in.investing.com/news/stock-market-news/trend-micro-q3-2026-slides-record-sales-platform-surge-margins-compress-93CH-5700712), baseline). **Conflict:** $796M "Vision One ARR" vs $564M "SaaS ARR" are probably different scopes (Vision One including sovereign/on-prem-connected vs pure SaaS). Unreconciled.
- Q2 2026: operating-income guidance cut from ¥56.4B to ¥44.4B because "cloud-related costs, including AI token costs, have risen well above projections". Gross retention 87% ([Q2 release](https://newsroom.trendmicro.com/2026-08-13-Trend-Micro-Reports-Earnings-Results-for-Q2-2026), baseline).
- FY2025: net sales ¥275,984M (+1%), operating income ¥57,777M ([FY2025 release](https://newsroom.trendmicro.com/2026-02-18-Trend-Micro-Reports-Earnings-Results-for-Q4-2025-and-FY-2025), baseline).

### Inferences
- The Jan 2026 conversion fell **between the Feb 2025 buyout interest and the 2026 margin squeeze**. Expiring, monthly-drawn credits improve revenue predictability and reduce stranded "free" entitlements. That is what a PE-scrutinised, margin-pressured vendor would want (our inference; no Trend statement links them).
- NRR of 119% against GRR of 87% says the model works for expansion (credits make upsell frictionless) but not for keeping the legacy base (our inference).

### Gaps
- Vision One customer counts: not disclosed in the Q3 2026 release. FY2023–FY2025 earnings statements specifically about credits were not retrieved (searched newsroom releases only; earnings decks not opened this session).
- Wayback snapshots of Worry-Free US/UK pricing pages: none found (CDX returned none for the en_us comparison URL).

---

## F. Why ladder (≥5 levels)

Each step is a quote with its source, or is marked as our inference.

**F1. Why credits (a universal currency)?**
1. To avoid per-product licence keys: "One unified SKU and activation process simplifies procurement and quoting" (TM-012).
2. Why does that matter? Because faster procurement shortens time-to-deploy: Vodafone says credits enable "quick product acquisition within one or two days" (TM-045).
3. Why does fast deployment matter to Trend? Because each module switched on is incremental ARR without a new sales cycle. NRR is 119% (TM-053) (our inference on causality).
4. Why push expansion over new logos? Because total ARR grows only 6% while legacy gross retention is 87%, so growth must come from cross-sell into the installed base (TM-053; Q2 release) (our inference).
5. Why is cross-sell existential? Because platform competitors (CrowdStrike Falcon Flex, SentinelOne credits) sell consolidation, and a point-product vendor loses the consolidation RFP (baseline deep dive) (our inference).
6. Business driver: **shift valuation from a legacy-AV multiple to a platform/ARR multiple**. That matters with PE bidders circling (TM-054) (our inference).

**F2. Why change from "allocated" to "drawn down monthly, expiring" (Jan 2026)?**
1. Trend's stated reason: "designed for predictability and scaling, assisting with forecasting, budgeting, and margin planning" (TM-011).
2. Whose margin planning? Partly the customer's and MSPs', but also Trend's: allocated credits could sit unused indefinitely within a term, whereas monthly drawdown measures actual use (TM-043 vs TM-044) (our inference).
3. Why does Trend need usage measurement? Because new modules (Agentic SIEM, AI App Security) have real variable costs. "AI token costs have risen well above projections" (Q2 2026 release).
4. Why credits rather than separate metered bills? Because one currency lets Trend reprice modules by changing credit rates without re-papering contracts (our inference; the rate card is a single doc, TM-001).
5. Business driver: **convert entitlements into consumption so gross margin tracks cost-to-serve**, while keeping upfront prepaid cash (TM-012 "purchase credits upfront") (our inference).

**F3. Why flex licensing ("move credits any time")?**
1. "Shift resources across solutions instantly… without rigid licenses or sunk costs" (TM-012).
2. Why do customers value that? To shift coverage "from legacy virtual machines to cloud workloads… or integrating assets from mergers" (TM-045).
3. Why does Trend give it away? Because a customer who can try a module with existing credits is more likely to adopt it ("explore features without long-term lock-in", analyst quote on TM-044).
4. Why does adoption matter more than the lost upsell? Because adopted modules raise switching costs at renewal (our inference).
5. Business driver: **land-and-expand plus lock-in at renewal**, with expiring credits ensuring flexibility never becomes a carried-forward discount (TM-012) (our inference).

**F4. Why keep Worry-Free per-user?**
1. SMB buyers and MSPs price per user, and Trend's MSP model bills monthly by seat through LMP (TM-065).
2. Why not move SMB to credits? Flex is "not yet available for on-premises or customer-hosted solutions" (TM-012), and SMBs cannot model credits easily. Reviewers already complain about this (G).
3. Why keep SMB at all? Worry-Free claims 500K+ customers and 250M endpoints (baseline), a large renewal base.
4. Why is it being pushed to the Vision One console? To upsell CREM and XDR: "Update your Worry-Free Services console to TrendAI Vision One™ and add… CREM" (TM-042).
5. Business driver: **monetise the SMB tail through MSPs (MSP ARR +155%, TM-053) without making SMBs learn credits** (our inference).

**F5. Why bundle XDR into SMB (Worry-Free XDR, Managed XDR)?**
1. To differentiate from free Microsoft Defender in the SMB base (baseline) (our inference).
2. Why XDR rather than just EDR? Because email plus endpoint correlation uses Trend's email strength (WFSA includes email) (TM-029 description; baseline).
3. Why managed? SMBs lack SOC staff, so a managed SKU at ~$20/user over WF XDR (TM-034 vs TM-035) converts a feature into an outcome.
4. Why so cheap? MSP co-managed delivery spreads the analyst cost (TM-065) (our inference).
5. Business driver: **raise ARPU per SMB seat from ~$25–60 to ~$74–94** (CDW, TM-029–035) and defend against Defender and Huntress-style MDR (our inference).

**F6. Why is Companion AI not separately priced (yet)?**
1. Companion does not appear in the credit rate card (TM-001).
2. Why give it away? AI assistants are table stakes in platform RFPs (CrowdStrike Charlotte, Microsoft Copilot) (our inference).
3. Why might that change? Pre-release features "will not necessarily remain free after official release" (TM-069), and AI token costs are pressuring margin (Q2 2026). AI Application Security started charging credits on 23 Mar 2026 (TM-061).
4. Why credits for AI? Usage-based credits (800 per 150k API calls) map directly to token cost (TM-061) (our inference).
5. Business driver: **use free Companion to win platform deals, and monetise AI where cost scales with volume** (our inference).

### Gaps
- No Trend executive statement links credits to the buyout interest or to the margin cut; those links are inference.

---

## G. Buyer side: gains, losses, complaints, total cost

### Takeaway
Buyers gain one SKU, fast module trials and spike-tolerant billing. They lose price transparency, carry-forward of unused value and simple per-device budgeting. The commonest complaint is that credits are hard to estimate.

### Cited findings
- **Gains:**
  - Fast procurement ("within one or two days", TM-045).
  - Spike tolerance through 85th-percentile billing (TM-011).
  - No charge for inactive endpoints (TM-010).
  - Reallocation within term (TM-012).
  - A pharma buyer on AWS reviews says it runs 350+ desktops on Essentials and servers on Pro "to keep resource and credit overhead light… keeping the credit drawdown predictive" (TM-015 page, PeerSpot-sourced review).
- **Losses:**
  - Credits expire (TM-012).
  - Fees are non-refundable, and excess usage is billable (TM-049).
  - Long-lived offline endpoints keep billing until deleted (TM-010).
  - Enabling recommendation scans silently moves a server to the Pro rate (TM-009).
  - The GPA warns that enabling other functions "may result in overuse" (TM-049).
  - On-prem is excluded from Flex (TM-012).
- **Complaints:**
  - TechRadar: "it's hard to know exactly which apps will use how many credits, nor if the price of credits remain the same" (TM-016).
  - Ciphers Security: "the Endpoint Security Essentials tier appears with conflicting rates across Trend's own documents" (TM-050). This conflict is real: per-month (5.42) and per-year (65) figures are both published, and older docs used 20/45/235.
  - G2: credits are harder to estimate than per-user pricing ([G2](https://www.g2.com/products/trend-vision-one-endpoint-security/pricing), baseline).
  - Peer reviews cite credit licensing that complicates scaling ([Gartner Peer Insights](https://www.gartner.com/reviews/product/trend-vision-one-endpoint-security), baseline).
- **Total cost example (estimate):** a 500-employee firm on Essentials plus Email Pro needs 500 × 65 + 500 × 105 = **85,000 credits ≈ $85k list**, or ~$70k at 18% off. UsagePricing's 57,500-credit example used Email Essentials at 50 credits (500 × 65 + 500 × 50) ([UsagePricing](https://www.usagepricing.com/blueprint/trend-micro)).

### Inferences
- Price opacity is partly real (no $/credit on trendmicro.com) and partly an artefact: the public AWS dimension at $1.00 (TM-015) makes the list price derivable. Buyers who know this can anchor negotiation at $1/credit and push for the 18–24% median discount (TM-048) (our inference).

### Gaps
- r/msp and r/sysadmin: searched, but no credit-specific Trend pricing threads were surfaced by the search tool. Forum evidence is thin.

---

## H. India / SMB

### Takeaway
Trend has **no INR list price**. India is 100% channel, and INR street prices for Worry-Free (₹950–2,000/user/yr) sit far below US equivalents. Vision One is hosted in Mumbai on AWS since June 2026, and Vision One India ARR grew 66%. PSU tenders on GeM confirm Apex One installed bases, but publish no unit prices.

### Cited findings
- INR street prices:
  - ITforSME: WFS Advanced "from ₹1,800/endpoint/yr"; Apex One ₹1,200–2,000 (earlier snippet) or "from ₹2,200 (250+)". The live page now says "Quoted in INR… 18% GST", with 10% off from 25 endpoints and 15–20% off for multi-year (TM-055, L).
  - Cloudfy: WFS ₹1,000–1,500, WFSA ₹1,500–2,000, minimum ~5 devices (TM-056, L).
  - IndiaMART: WFS 1yr ₹950 (TM-057, L).
- Comparison (estimate at an assumed ₹88/US$): Essentials at 65 credits × $1 ≈ ₹5,720/endpoint/yr list. US CDW WFSA $45.99 ≈ ₹4,047. India WFSA street ₹1,500–2,000 is ~55–65% below US street. Either regional price books are much lower or these are distributor-margin-thin quotes (our inference; L).
- GeM/CPPP: ECGC (Jan 2024) renewed 750 Apex One plus 50 new. ECIL (Oct 2025) renewed Apex One + DLP+, EMD ₹23,000. No BoQ prices (TM-058).
- Channel: Country Manager Sharda Tickoo says "100% of our business in India" goes through partners. Focus verticals are BFSI, government, CI, manufacturing and IT ([APAC News Network](https://apacnewsnetwork.com/2026/04/trendai-is-redefining-enterprise-security-for-the-ai-era-sharda-tickoo-country-manager-india-saarc-trendai/), baseline).
- Hosting: Vision One Mumbai region; India moved from Azure to AWS on 18 Jun 2026 ([KA-0015959](https://success.trendmicro.com/en-US/solution/KA-0015959); [KA-0023460](https://success.trendmicro.com/en-US/solution/KA-0023460), baseline).
- The `trendmicro.com/en_in/business` page serves UK content with no INR pricing (verified 26 Nov 2026, baseline).

### Inferences
- With a Mumbai region and DPDP pressure, Trend can bid India-resident Vision One. Its lack of an INR list price and its credit opacity leave Seqrite room for a **transparent rupee price ladder** (our inference). Indian Worry-Free street prices (~₹1,000–2,000) are the real price anchor Seqrite competes against in SMB, not US list.

### Gaps
- Indian distributors (Redington, Ingram Micro India, iValue) and their Trend price lists: not verified this session; no public pages found.
- Trend Vision One listing on GeM (catalogue, not bids): not found. The only GeM catalogue hit was a TippingPoint IPS appliance (mkp.gem.gov.in).
- INR pricing for Vision One credits: not public. Searched itforsme, cloudfy, IndiaMART, Trend en_in and GeM.
