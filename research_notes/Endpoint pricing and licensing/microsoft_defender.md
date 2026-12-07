# Microsoft Defender: endpoint security pricing, licensing and bundling (as of 7 Dec 2026)

Register: `research/pricing/sources_microsoft.csv` (IDs MS-002…MS-058; a letter suffix such as MS-012a is another fact taken from the same evidence file). Local copies: `research/pricing/evidence/microsoft/<ID>*.html|json` (data only). All prices are USD per user per month, annual commitment, list, unless stated otherwise. "Our inference" marks reasoning that no source states.

Licensing structure (Dec 2026):

```
                          MICROSOFT ENDPOINT-SECURITY LADDER (USD list, per user/month, annual)
 SMB (<=300 users)                                     ENTERPRISE (any size)
 ---------------------------------------------         ------------------------------------------------------------
 Defender for Business standalone  $3   [MS-002]       Defender for Endpoint P1  $3 (reseller/CSP list) [MS-049]
   = MDE P1 + EDR + AIR + core TVM + disruption          = NGAV + ASR + device control. Included in M365 E3 ($39)
   + DfB servers add-on $3/server (<=60) [MS-042]      Defender for Endpoint P2  $5.20 (reseller/CSP list) [MS-049/050]
 Microsoft 365 Business Premium   $22  [MS-002a]         = P1 + EDR + AIR + hunting + 180-day retention + core TVM
   = DfB + Intune P1 + Entra P1 + MDO P1 + Purview        Included in M365 E5 ($60) / Defender Suite ($12 on E3)
 + Defender Suite for BP          +$10 [MS-022]        Defender Suite (ex-"M365 E5 Security") $12, needs E3 [MS-012a]
   = MDE P2, MDO P2, MDI, MDCA, Entra P2 (BP add-on)     = MDE P2 + MDO P2 + MDI + MDCA + Entra ID P2 (XDR)
 + Purview Suite for BP +$10 | both +$15 [MS-022a]     Microsoft 365 E5 $60 (no-Teams $51.45) [MS-012]
                                                         = E3 + Defender Suite + Purview + Teams Phone + Power BI
                                                         + Security Copilot 400 SCU/1,000 users/month [MS-023a]
                                                       Microsoft 365 E7 $99 = E5 + M365 Copilot + Agent 365 + Entra Suite [MS-051]
 ------------------------------- ADD-ONS / CONSUMPTION (any customer) ------------------------------------------------
 Defender Vulnerability Mgmt add-on $2 (needs MDE P2/E5/DfB)  [MS-012b]
 Defender for Servers (Defender for Cloud, Azure meter): P1 $0.00672/h = $4.91/mo; P2 $0.02/h = $14.60/mo [MS-015]
 MDE Server SKU $5.20/server (reseller list) [MS-049]
 Sentinel SIEM: $4.30/GB PAYG; 100 GB/day tier $296/day; Defender XDR data meter = $0 [MS-016]
 Security Copilot: $4/provisioned SCU-hour (min 1) + $6/overage or PAYG SCU [MS-017, MS-023]
 Defender Experts Suite P1/P2 (MDR + IR + designated engineering): per user, price NOT public, min 1,500 seats [MS-039]
 Defender XDR: NOT sold standalone, unlocked by owning several Defender workloads [MS-012d]
```

## A. Inventory and naming: every current plan and SKU, retired names, 2025–26 changes

### Takeaway
By Dec 2026 Microsoft sells endpoint security in four ways. (1) Per-user endpoint SKUs: Defender for Business, MDE P1 and MDE P2. (2) Suites that contain them: Business Premium, M365 E3/E5/E7 and the Defender Suite (the 2025 rename of "M365 E5 Security"). (3) Azure consumption meters: Defender for Servers, Sentinel and Security Copilot. (4) A managed service: the Defender Experts Suite, launched 1 Jan 2026. The renames trace a move from point products ("ATP") to one platform brand ("Defender XDR"), and the 2025–26 changes push AI (Security Copilot) and SMB upsell (Defender Suite for Business Premium) into the bundles.

### Cited Findings
- **Sep 2020:** Defender ATP was renamed Defender for Endpoint, Microsoft Threat Protection became Microsoft 365 Defender, and Office 365 ATP became Defender for Office 365. Quote: "Microsoft Defender for Endpoint (previously Microsoft Defender Advanced Threat Protection)" — [Microsoft Security blog, 22 Sep 2020](https://www.microsoft.com/en-us/security/blog/2020/09/22/microsoft-unified-siem-xdr-modernize-security-operations/) [MS-057]
- **Aug 2021:** MDE Plan 1 was introduced, "As a standalone SKU licensed per user… on up to five concurrent devices. Included as part of Microsoft 365 E3/A3" — [Tech Community](https://techcommunity.microsoft.com/blog/microsoftdefenderatpblog/introducing-microsoft-defender-for-endpoint-plan-1/2636641) [MS-056]
- **2022:** Defender for Business was on sale at $3 by May 2022 (Wayback snapshot: "Microsoft Defender for Business new price $3.00") — [Wayback 2 May 2022](http://web.archive.org/web/20220502195529/https://www.microsoft.com/en-us/security/business/endpoint-security/microsoft-defender-business) [MS-034]. The exact GA date (we believe early March 2022) was not confirmed from a primary source in this pass.
- **Nov 2023:** Microsoft 365 Defender was renamed Defender XDR: "Microsoft Defender XDR, the new name for Microsoft 365 Defender" — [Tech Community, Ignite 2023](https://techcommunity.microsoft.com/t5/microsoft-defender-xdr-blog/ignite-news-xdr-in-an-era-of-end-user-to-cloud-cyberattacks-and/ba-p/3982002) [MS-053]
- **2025:** "Microsoft 365 E5 Security" was renamed Microsoft Defender Suite, and the Business Premium add-ons launched. Quote: "Customers currently using the Microsoft 365 E5 Security add-on… can transition to the new Defender Suite" and "Microsoft Defender Suite for Business Premium: $10/user/month" — [Tech Community](https://techcommunity.microsoft.com/t5/microsoft-security-community/introducing-new-security-and-compliance-add-ons-for-microsoft/ba-p/4449297) [MS-048]. Microsoft's own Learn FAQ still uses the old name "Microsoft 365 E5 Security" — [Learn](https://learn.microsoft.com/en-us/defender-business/mdb-faq) [MS-042a]. In parallel, M365 E5 Compliance became the Purview Suite ($12) and M365 F5 became the "Defender and Purview Suite for Frontline Workers" — [SAMexpert](https://samexpert.com/microsoft-defender-experts-suite-licensing-pricing/) [MS-044]; [Microsoft security suites](https://www.microsoft.com/en-us/security/pricing/enterprise/security-suites) [MS-026]
- **18 Nov 2025 (Ignite):** Security Copilot was added to E5/E7: "400 Security Compute Units (SCUs) per month for every 1000 user licenses, up to 10,000 SCUs per month" — [Security Copilot pricing](https://www.microsoft.com/en-us/security/pricing/microsoft-security-copilot) [MS-023a]
- **4 Dec 2025:** Microsoft announced the price and packaging update effective 1 Jul 2026, adding Defender for Office 365 P1, Intune Plan 2, Remote Help, Advanced Analytics, EPM and Cloud PKI to the suites by 1 Aug 2026 — [Microsoft Licensing news](https://www.microsoft.com/en-us/licensing/news/2026-m365-packaging-pricing-updates) [MS-024]; [FAQ](https://www.microsoft.com/en-us/licensing/news/2026-m365-packaging-pricing-updates-faq) [MS-025]
- **1 Jan 2026:** the Defender Experts Suite launched (P1 = Defender Experts MDR [ex-"for XDR"] + Incident Response + Designated Engineering; P2 adds Unified Enterprise support) — [Microsoft Defender pricing](https://www.microsoft.com/en-us/security/microsoft-defender-pricing) [MS-012e]; [Microsoft Security blog 6 Jan 2026](https://www.microsoft.com/en-us/security/blog/2026/01/06/introducing-the-microsoft-defender-experts-suite-elevate-your-security-with-expert-led-services/) [MS-047]. Product Terms now call the service "Microsoft Defender Experts MDR" — [Product Terms](https://www.microsoft.com/licensing/terms/en-US/productoffering/MicrosoftDefenderExperts/EES) [MS-039a]
- **9 Mar 2026:** M365 E7 ("Frontier Suite") was announced, GA 1 May 2026 at $99 — [The Register](https://www.theregister.com/2026/03/09/microsoft_adds_a_premium_tier/) [MS-051]. Microsoft names E7 on its own Copilot pricing page — [MS-023a]
- **Defender XDR is not a SKU:** "Microsoft Defender XDR is not a standalone offering… for standalone offerings, Defender for Endpoint Plan 2 and Defender for Office 365 Plan 2 are required" — [Microsoft Defender pricing](https://www.microsoft.com/en-us/security/microsoft-defender-pricing) [MS-012d]
- **SKUs not shown on microsoft.com:**
  - MDE P1, MDE P2 and the MDE Server SKU have no public microsoft.com price card. Six Wayback snapshots of the MDE product page from 2022 to 2026 show no price [MS-030…MS-033].
  - These SKUs appear only in partner/CSP price lists, for example P2 SKU CFQ7TTC0LGV0-1-P1Y at $5.20 — [Secureframe](https://secureframe.com/marketplace/microsoft/microsoft-defender-for-endpoint-p2/commercial) [MS-050]
  - Frontline variants are MDE F1 $2.00 and F2 $3.50 — [o365hq](https://o365hq.com/blog/defender-for-business-vs-defender-for-endpoint-plan-1-vs-plan-2-which-one-for-your-size) [MS-049]
  - Government SKUs (GCC 7KB-00001, GCC High 7K8-00001) appear only in government/reseller catalogues [MS-054]

### Inferences
- Each rename widens scope. "ATP" (a feature) became "Defender for X" (a product family), then "Defender XDR" (a platform), then "Defender Suite" (one SKU). Our inference: Microsoft is training buyers to compare its suite with CrowdStrike/SentinelOne platforms, not with point EDR.
- Keeping MDE P1/P2 off public price cards, while publishing suite prices, nudges buyers toward suites (our inference).

### Gaps
- An exact primary date for Defender for Business GA (2022) and for the Defender Suite rename was not located on a primary page in this pass. Searched: Learn, Tech Community, Wayback.
- A primary statement of the date of global Teams unbundling (no-Teams SKUs exist in all current price tables [MS-024]) was not fetched.

## B. Contents: feature-by-plan matrix, what is held back, cheapest paths to EDR and MDR

### Takeaway
MDE P1 is prevention only (NGAV, ASR, device control). EDR, automated investigation, attack disruption, core vulnerability management and threat analytics live in Defender for Business and MDE P2. Advanced hunting with six months of retention, and Microsoft Threat Experts, are P2-only. The cheapest EDR is Defender for Business at $3 (≤300 users). The cheapest Microsoft-run MDR needs 1,500 seats, so for anyone smaller, Microsoft MDR is in practice partner-delivered.

### Cited Findings
- **Matrix** from [Learn: What is Defender for Business, updated 5 Dec 2026](https://learn.microsoft.com/en-us/defender-business/mdb-overview) [MS-043]:

| Capability | DfB ($3) | MDE P1 ($3) | MDE P2 ($5.20) |
|---|---|---|---|
| Next-gen protection, ASR, APIs, central mgmt, cross-platform, multitenant/Lighthouse | Yes | Yes | Yes |
| EDR | Yes ("optimized") | No | Yes |
| Automated investigation & remediation | Yes | No | Yes |
| Automatic attack disruption | Yes | No | Yes |
| Threat analytics | Yes ("optimized") | No | Yes |
| Vulnerability management (core) | Yes | No | Yes |
| Monthly security summary | Yes | No | Yes |
| 30-day advanced hunting / 6-month retention | No | No | Yes |
| Microsoft Threat Experts | No | No | Yes |
| Simplified firewall/AV config | Yes | No | No |
| Servers | extra licence | extra licence | extra licence |

- Learn also states: "Defender for Endpoint Plan 2 extends Plan 1 capabilities with core vulnerability management capabilities, EDR, automated investigation & remediation, threat hunting, and six months of data retention" — [Learn FAQ](https://learn.microsoft.com/en-us/defender-business/mdb-faq) [MS-042]
- **Held back from DfB:**
  - No custom ASR rules: "You can't create custom ASR rules in Defender for Business. You need Microsoft Intune"
  - One web-filtering policy per tenant
  - No mixed licensing with P2
  - Source: [MS-042]
- **Held back from P2 (sold as add-ons):** premium Defender Vulnerability Management at $2, requiring MDE P2, E5 or DfB [MS-012b]. Automatic attack disruption scenarios scale with the number of Defender workloads owned: "The more solutions an organization has deployed, the more disruption scenarios are unlocked" [MS-012f].
- **Servers:**
  - DfB servers add-on: "$3 per server instance… If you have more than 60 servers, you need a different kind of license" (MDE Server or Defender for Servers) [MS-042]
  - Defender for Servers P1/P2 is Azure-metered; P2 includes "six months of data retention and the Microsoft Threat Experts service" [MS-042]
- **Cheapest path to EDR:** Defender for Business standalone at $3 (≤300 users) [MS-002]. Above 300 users, MDE P2 at $5.20 (reseller list) [MS-049], or Defender Suite at $12 on top of E3 [MS-012a].
- **Cheapest path to MDR:**
  - Microsoft's own service is the Defender Experts Suite, priced "Per user per month… Pricing varies by plan" [MS-012e]
  - Minimum is 1,500 licences, "maintained through the term" [MS-039]
  - Prerequisite is E5/E7, the Defender Suite or the Frontline suites [MS-039a]
  - Defender Experts for Hunting requires MDE P2, E5/A5/E7 or the Defender Suite [MS-039a]
- **Retention, support and API:** P2 keeps 6 months of data and 30 days of advanced hunting [MS-043]. DfB uses the "Defender for Endpoint APIs for all available capabilities" and integrates with Lighthouse and RMM/PSA tools [MS-042].

### Inferences
- The matrix shows deliberate fencing. The SMB SKU (DfB) gets nearly P2 detection at P1 price but no hunting or retention, and a 300-user ceiling stops enterprises from arbitraging it (our inference).
- At $3, DfB sets a reference price that any SMB EDR (including Seqrite) is compared against (our inference).

### Gaps
- The 1,500-seat minimum is stated for the Defender Experts Suite. Whether standalone Defender Experts for XDR/Hunting (legacy SKUs) still has its own minimum is not public. Searched: Product Terms, microsoft.com services pages, SAMexpert [MS-044].
- Microsoft does not publish an API rate or retention difference for DfB.

## C. Licensing mechanics

### Takeaway
User-based endpoint licences (5 devices per user) sit next to server- or hour-metered server licences. SMB SKUs are hard-capped at 300 users, and DfB/P2 licences cannot be mixed in one tenant. Annual commitment is the default: monthly billing of an annual term costs +5% (from Apr 2025), and monthly-term NCE is reported at about +20%. Since 1 Nov 2025, EA/MPSA online-services pricing equals microsoft.com list (volume levels B–D removed). Security Copilot uses provisioned hourly SCUs plus capped overage.

### Cited Findings
- **Device entitlements:**
  - MDE: "up to 5 devices per user license. This does not include servers" [MS-012c]
  - M365 E3/E5 Intune: "up to 15 devices enrolled in Microsoft Intune" — [Microsoft featured security products](https://www.microsoft.com/en-us/security/pricing/enterprise/featured-security-products) [MS-020a]
- **Caps:** DfB "up to 300 users… no minimum device requirement" [MS-002b]. Business Premium is "designed for up to 300 employees" [MS-036/037]. A secondary source says the Defender/Purview Suites for BP need 25–300 seats ([themissinglink.com.au](https://www.themissinglink.com.au/news/microsoft-365-business-premium-security-add-ons)); not corroborated by a primary source.
- **No mixed licensing:** "An organization with Defender for Business… and with Defender for Endpoint Plan 2… defaults to the Defender for Business experience." To get P2 you must license all users and call Support [MS-042a]. The same rule applies to the Defender Suite for BP [MS-048].
- **Term and billing:**
  - Microsoft cards say "paid yearly (Annual subscription—auto renews)" [MS-002]
  - Monthly billing of annual subscriptions is "5 percent higher, and an annual contract will still be required" (effective Apr 2025) — [The Register](https://www.theregister.com/2024/11/14/microsoft_365_copilot_monthly/) [MS-052]
  - Monthly term is about +20% (secondary, L) [MS-058]
  - The July 2026 increase "will apply to both annual and monthly billing plans" [MS-025a]
- **EA/MPSA:** "Beginning November 1, 2025… This new pricing will align with the pricing published on Microsoft.com", applied at renewal. "U.S. Government and worldwide Education price lists are excluded" — [Microsoft Licensing](https://www.microsoft.com/licensing/news/online-services-pricing-consistency-update) [MS-041]. Directions on Microsoft says volume customers previously got about 6–12% — [Directions](https://www.directionsonmicrosoft.com/microsoft-is-dropping-ea-volume-discounts-starting-in-november-2025) (secondary); [The Register](https://www.theregister.com/2025/08/15/microsoft_swats_volume_discounts_for/) [MS-055]
- **Defender Experts:** a 1,500-licence minimum for the Suite (both plans) and the Unified variant [MS-039]. The 2026 promo requires 1,500 seats plus E5 or Defender and Purview Suite FLW [MS-047].
- **Security Copilot:**
  - "Provisioned capacity (minimum 1 provisioned SCU) is priced per hour and billed monthly. Overage capacity is billed for on-demand usage… customers can specify a maximum number of overage SCUs allowed in an hour" [MS-023]
  - E5 inclusion: 400 SCUs/month per 1,000 licences, capped at 10,000 [MS-023a]
  - A new $6 "Pay As You Go Security Compute Unit" meter took effect 2026-08-01 [MS-017a]
- **Sentinel commitment tiers** carry a "minimum commitment period… 31 days" — [Sentinel pricing](https://azure.microsoft.com/en-us/pricing/details/microsoft-sentinel/) [MS-007]
- **Defender for Servers** bills per server-hour: P1 "1/Hour" at $0.00672 [MS-015]

### Inferences
- The +5% and +20% premiums, plus the EA level flattening, move price risk onto the buyer and reward 12-month or longer commitments (our inference).
- The no-mixing rule turns an SMB's first P2 purchase into an all-users upgrade, a step-function upsell (our inference).

### Gaps
- An EA true-up mechanism specific to security SKUs was not re-verified (standard EA annual true-up assumed, not sourced in this pass).
- A primary NCE monthly-term premium (Partner Center) was not fetched; it needs partner login.
- MCA-E vs CSP list differences: not public beyond "Prices may vary based on your Microsoft agreement" [MS-012].

## D. Price

### Takeaway
Current US list: DfB $3; MDE P1 $3 and P2 $5.20 (partner list); Business Premium $22 (+$10 Defender Suite for BP); M365 E3 $39; E5 $60 (from 1 Jul 2026, up from $57); Defender Suite $12; DVM add-on $2; E7 $99. Defender for Servers costs $4.91 (P1) or $14.60 (P2) per server-month. Sentinel is $4.30/GB, and Security Copilot $4 provisioned or $6 overage per SCU. India list prices are USD × ~83.2 + GST. Defender Experts pricing is not public.

### Cited Findings

**Endpoint and suite list prices (USD/user/month, annual)**

| SKU | Price | Source |
|---|---|---|
| Defender for Business | $3.00 | [MS-002], unchanged since 2022 [MS-034, MS-035] |
| MDE P1 | $3.00 (partner list) | [MS-049] |
| MDE P2 | $5.20 (= $62.40/yr) | [MS-049], [MS-050] |
| MDE Server | $5.20/server | [MS-049] |
| DfB servers | $3/server | [MS-042] |
| DVM add-on | $2.00 | [MS-012b] |
| Business Premium | $22.00 (no-Teams $18.79), unchanged in Jul 2026 | [MS-002a], [MS-024a] |
| Defender Suite for BP | $10; Purview Suite for BP $10; both $15 | [MS-022] |
| M365 E3 | $39 (was $36) | [MS-024] |
| M365 E5 | $60 (was $57); no-Teams $51.45 (was $48.45) | [MS-012], [MS-024] |
| Defender Suite (enterprise) | $12, unchanged | [MS-012a], [MS-024b] |
| EMS E5 | $18 (was $16.40) | [MS-024b] |
| Entra P2 | $10 (was $9) | [MS-024b] |
| M365 E7 | $99 | [MS-051] |
| Intune P1 | $8 | [MS-037] |
| MDO P1 | $2 | [MS-037] |

**Azure consumption (Azure Retail Prices API, East US, accessed 7 Dec 2026)** [MS-015…MS-017]
- Defender for Servers P1 $0.00672/h. Estimate: ×730 h = $4.91/server-month.
- Defender for Servers P2 $0.02/h (×730 = $14.60). A "MDATP Benefit" P2 meter is $0.0137/h (= $10.00).
- Sentinel:
  - PAYG $4.30/GB; Basic Logs $1/GB; auxiliary $0.05/GB
  - Tiers: 50 GB/day $161.25; 100 GB/day $296 (= $2.96/GB, 31% below PAYG); 1 TB/day $2,480; 5 TB/day $11,550
  - "Free Benefit – M365 Defender" meter $0/GB
  - Data lake: ingestion $0.05/GB, storage $0.026/GB-month
- Security Copilot: provisioned $4/SCU-hour (since 2024-04-01); overage $6 (since 2025-04-01); PAYG $6 (since 2026-08-01). Microsoft's worked example: 4 provisioned + 3.2 overage SCUs = $35.20 for the hour [MS-023].

**Price history (primary)**
- 1 Mar 2022: BP $20→$22; M365 E3 $32→$36; O365 E3 $20→$23; O365 E5 $35→$38; E1 $8→$10; Basic $5→$6. M365 E5 was not on the list (it stayed at $57 until 2026, per the "old price" column in [MS-024]) — [Microsoft 365 blog 19 Aug 2021](https://www.microsoft.com/en-us/microsoft-365/blog/2021/08/19/new-pricing-for-microsoft-365/) [MS-040]
- Apr 2025: +5% for monthly billing [MS-052]. Nov 2025: EA levels flattened [MS-041]. 1 Jul 2026: E3/E5/EMS/Entra/Frontline increases of 5–43%; BP and Defender Suite flat [MS-024].
- Government: "NCOE prices will reflect the same changes plus the additional 10% adjustment" [MS-025a]. MDE P2 GCC MSRP $6.30 (reseller) [MS-054]; another catalogue shows $6.24 ([o365hq gov](https://o365hq.com/subscriptions/microsoft-defender-for-endpoint-p2-government)). Conflict, both L/M.
- Defender Experts: "Per user per month pricing. Pricing varies by plan" [MS-012e]. SAMexpert says "Microsoft has not published prices for either the promotional or standard rates" [MS-044]. Promo is "save up to 66%" in 2026 [MS-047].
- Street and reseller: Secureframe lists P2 at $5.04 vs $5.20 MSRP (search summary); Pax8 reportedly lists Defender Suite for BP at $10.50 vs $10 ([Pax8 blog via search](https://www.pax8.com/blog/?p=5761)), unverified. Directions on Microsoft models a 20% negotiated discount on best-of-breed alternatives vs E5 step-up [MS-045].
- **India (en-in, INR + GST)** [MS-021, MS-028, MS-029, MS-036, MS-038]:
  - DfB ₹250
  - BP ₹1,830 (no-Teams ₹1,565)
  - Defender Suite for BP ₹830; Defender+Purview for BP ₹1,250
  - Defender Suite ₹1,000
  - E5 (without Audio Conferencing) ₹4,990; E5 no-Teams ₹4,280
  - DVM ₹165; Intune P1 ₹665; MDO P1 ₹165; Entra P1 ₹580
  - Azure INR: Servers P1 ₹0.6243/h (≈ ₹456/month), P2 ₹1.8582/h (≈ ₹1,357/month), Copilot PAYG ₹557.45/SCU, Sentinel ₹559.31/GB [MS-018, MS-019]

**Price per rung (estimate; list, annual; arithmetic = users × price)**

| Option | 50 users /mo | 250 users /mo | 1,000 users /mo |
|---|---|---|---|
| DfB standalone $3 | $150 | $750 | not eligible (>300) |
| MDE P1 $3 | $150 | $750 | $3,000 |
| MDE P2 $5.20 | $260 | $1,300 | $5,200 |
| Business Premium $22 | $1,100 | $5,500 | not eligible |
| BP + Defender Suite for BP $32 | $1,600 | $8,000 | not eligible |
| M365 E3 $39 + Defender Suite $12 = $51 | $2,550 | $12,750 | $51,000 |
| M365 E5 $60 | $3,000 | $15,000 | $60,000 |

Monthly billing of an annual term adds 5% (e.g. BP $23.10). Monthly term adds about 20% (BP ≈ $26.40, L).

### Inferences
- **India exchange rate:** India list prices use about ₹83.2/$ (250/3, 1,830/22, 1,000/12, 4,990/60). Azure INR meters use about ₹92.9/$ (0.6243/0.00672; 557.45/6). Sentinel INR (₹559.31 vs $4.30) implies about ₹130/$, which suggests a regional uplift for Central India. Our arithmetic; the cause is not stated by Microsoft.
- **Value of the E5 Copilot allowance:** 400 SCU per 1,000 users at $4–$6 per SCU ≈ $1.60–$2.40 per user per month of "included" value. The allowance equals about 0.55 of a continuously provisioned SCU (400/730). Estimate.
- **Security-only premium:** E5 minus E3 = $21, vs Defender Suite at $12. The $9 gap buys Purview, Teams Phone and Power BI [MS-045, MS-024].

### Gaps
- MDE P1/P2 list prices are not on any microsoft.com page. Searched: microsoft.com Defender, enterprise and SMB pricing pages, six Wayback snapshots from 2022 to 2026, Learn. The partner price list needs Partner Center login.
- GSA Advantage, Carahsoft, UK G-Cloud: no fetchable listing found. Searched via web search, which surfaced only reseller GCC catalogue prices.
- CDW, SHI, Insight per-SKU pages and Vendr benchmarks: not retrieved in this pass.
- Reddit street prices (r/sysadmin, r/msp): searched; no threads surfaced.
- Defender Experts dollar price: not public. Searched: microsoft.com services pages, Product Terms, SAMexpert, web.

## E. Movement: bundling history, price changes, revenue

### Takeaway
Microsoft has repeatedly put new security into suites and raised suite prices. Security SKUs themselves stay flat: DfB $3 since 2022, Defender Suite $12 even after the 2026 increase. Microsoft security revenue doubled from about $10B (2021) to over $20B (TTM Jan 2023), which Nadella attributed to customers "consolidating on our security stack". No newer revenue figure surfaced.

### Cited Findings
- **Timeline:**
  - Sep 2020: Defender rebrand [MS-057]
  - Aug 2021: MDE P1 created and put into M365 E3 [MS-056]
  - Mar 2022: suite price rises [MS-040]
  - 2022: DfB launched at $3 [MS-034]
  - Nov 2023: Defender XDR rename [MS-053]
  - Apr 2024: Security Copilot metered at $4/SCU-hr [MS-017]
  - 2025: Defender Suite for BP [MS-048]
  - Nov 2025: Copilot added to E5 [MS-023a]
  - Jul 2026: MDO P1 and the Intune Suite components folded into suites as justification for 5–43% increases [MS-025]
  - Jan 2026: Defender Experts Suite [MS-047]
  - May 2026: E7 [MS-051]
- **Revenue:** "Microsoft surpassed $20 billion in revenue from its cybersecurity business over the past 12 months, double the total reached just two years ago." Nadella: "Customers are consolidating on our security stack, in order to reduce risk, complexity and cost" — [Cybersecurity Dive, Jan 2023](https://www.cybersecuritydive.com/news/microsoft-20b-security-revenue/641498/) [MS-046]
- Channel Futures gives $10B (2021) and $15B (2022) — [Channel Futures](https://www.channelfutures.com/security/microsoft-security-now-20-billion-business-with-tremendous-momentum)
- Microsoft's blog cites ">860,000 customers" — [Microsoft Security blog](https://www.microsoft.com/en-us/security/blog/?p=125648) (search snippet; not opened)
- Microsoft's FAQ ties the 2026 rise to "security (ex. Microsoft Defender for Office P1)… IT management (ex. Intune Suite)" [MS-025]

### Inferences
- Pattern: add the security feature to the suite, raise the suite price, keep the standalone security SKU flat. Over time, the standalone EDR market is benchmarked against a "free in E3/E5/BP" Defender (our inference). The flat $3 DfB price for four years, while BP rose, supports this.

### Gaps
- Security revenue after FY23 and E5 seat counts were not found. Searched: earnings snippets for FY26 Q4 and FY27 Q1 via web search; transcripts not opened.
- No quantitative study of bundling's effect on the standalone EDR market was found.

## F. Why ladder (≥5 levels; quote or "our inference")

### Takeaway
Every pricing choice traces back to one goal: make Microsoft the default security vendor by putting security into the productivity licence the customer already pays for. That converts the competitive question from "best EDR?" to "why pay twice?".

### Cited Findings and chains
1. **Why put security inside E5 and Business Premium?**
   - (1) To sell a bundle priced "below the sum of its parts" — [Directions](https://www.directionsonmicrosoft.com/microsofts-e5-step-up-does-it-make-sense-for-your-org/) [MS-045].
   - (2) Why? Because customers are "consolidating on our security stack, in order to reduce risk, complexity and cost" [MS-046a].
   - (3) Why does consolidation favour Microsoft? Identity, email and endpoint telemetry already sit in its tenant, and attack disruption improves as "more solutions an organization has deployed" [MS-012f].
   - (4) Why does that matter commercially? Each added workload raises switching cost, because XDR value is not sold standalone [MS-012d] (our inference).
   - (5) Why accept lower per-feature revenue? Because suite price rises ($57→$60) monetise the added security across every seat [MS-024], [MS-025] (our inference).
2. **Why per-user licensing (5 devices per user)?**
   - (1) Microsoft licenses the person, matching M365 [MS-012c].
   - (2) Why? So endpoint security can ride on the same SKU and seat count as productivity [MS-056].
   - (3) Why? Seat-based bundling hides the marginal price of EDR (our inference).
   - (4) Why do servers differ? Servers have no "user", so they move to per-server or per-hour Azure meters [MS-015, MS-042].
   - (5) Why Azure meters? They pull server security into Azure consumption and Defender for Cloud (our inference).
3. **Why the P1/P2 split?**
   - (1) P1 puts prevention into E3 [MS-056].
   - (2) Why? So that E3 is "secure enough" and competitors' NGAV loses its slot (our inference).
   - (3) Why hold back EDR, hunting and retention? To create the E3→E5 or Defender Suite step-up ($21 or $12) [MS-024, MS-012a].
   - (4) Why then give EDR to DfB at $3? SMBs (≤300) won't buy E5, and partners and Lighthouse need an SMB EDR [MS-043] (our inference).
   - (5) Why cap at 300 users and block mixing? To stop enterprise arbitrage of the cheap SKU [MS-042a].
4. **Why include Security Copilot in E5?**
   - (1) Microsoft says "agentic capabilities will be built directly" into products [MS-025].
   - (2) Why? Usage drives habit, and paid overage at $6/SCU follows once included SCUs run out [MS-023] (our inference).
   - (3) Why tie it to E5? To raise E5's value relative to E3 plus third-party EDR, and to justify the 2026 increase (our inference).
   - (4) Why cap at 10,000 SCUs? To bound the cost of the giveaway on large tenants [MS-023a].
   - (5) Why also a PAYG $6 meter (Aug 2026)? To capture non-E5 and burst demand [MS-017a] (our inference).
5. **Why price Defender Experts the way it is priced?**
   - (1) Per user, with a 1,500-seat minimum [MS-039].
   - (2) Why per user? It mirrors E5 seat counts, so the service can be quoted as an E5 uplift (our inference).
   - (3) Why 1,500 seats? Microsoft-run MDR targets the enterprise and leaves SMB MDR to partners, protecting the partner channel (our inference).
   - (4) Why hide the price? Deal-based discounting ("save up to 66%") [MS-047] signals negotiation room.
   - (5) Why require E5 or the Defender Suite? It forces the suite purchase first [MS-039a].

### Inferences
- All chains converge on ecosystem lock-in through shared identity and telemetry. For a challenger, the opening is the buyer who is not on E5 (E3 or Business Basic/Standard), or who runs a non-Microsoft or multi-OS estate (our inference).

### Gaps
- Microsoft's internal pricing rationale is not public beyond the FAQ statements [MS-025].

## G. Buyer side

### Takeaway
Bundled Defender looks "free" but is paid for through suite increases, all-users upgrade rules and Microsoft-only prerequisites. The real security cost of a Microsoft stack is E5 ($60) or E3 + Defender Suite ($51), plus Sentinel ingestion, Copilot overage, and SOC staff or MDR. Microsoft's own MDR is inaccessible below 1,500 seats.

### Cited Findings
- **Gains:**
  - One bill
  - A bundle below the sum of its parts: $252/user/yr step-up vs about $354 for four best-of-breed vendors, about $1M/yr on 10,000 seats [MS-045]
  - Free Sentinel ingestion of Defender data [MS-016b]
  - Included Copilot SCUs [MS-023a]
- **Losses and complaints:**
  - The mixed-licensing rule [MS-042a]
  - Opaque MDR pricing: "Promotional pricing in 2026 comes with strict prerequisites, high seat minimums, and opaque pricing" [MS-044]
  - Loss of EA volume discounts [MS-041, MS-055]
  - Estates on prior Level D pricing face an effective increase near 20% [MS-045], secondary and unverified arithmetic
  - Microsoft "doesn't offer an E5 discount for existing E3 customers" (Microsoft FAQ, per search summary; not re-quoted from page)
- **Licensing complexity:** XDR needs several workloads [MS-012d]. Attack disruption depends on the product mix [MS-012f]. DVM needs P2 [MS-012b]. Defender Experts for Servers needs Defender for Servers plus Entra P2 [MS-039a].
- **Total cost example for 1,000 users (estimate):**
  - E5 $60,000/month
  - Sentinel 100 GB/day tier ≈ $296 × 30.4 ≈ $9,000/month [MS-016a]
  - 1 always-on Copilot SCU = $4 × 730 = $2,920/month [MS-017]
  - MDR not purchasable from Microsoft at this size (min 1,500) [MS-039]
- **Best-of-breed argument:** alternatives are claimed "superior in cross-platform data security and cross-domain detection" [MS-045] (Directions; secondary).

### Inferences
- For Quick Heal/Seqrite, the strongest wedge is the 50–1,000-seat India buyer on Business Basic/Standard or E3, who has no DfB/P2 EDR. Microsoft's step to EDR there is +$3 (DfB, ≤300) or +$12–21 (above 300) (our inference).

### Gaps
- Systematic complaint data (Reddit, G2) were not retrieved in this pass.
- SOC staffing cost benchmarks were not gathered.

## H. India and SMB

### Takeaway
Microsoft publishes full INR list prices (GST extra) at about ₹83.2/$, so DfB is ₹250 and BP ₹1,830. Azure security meters price at a higher implied rate. No GeM listing for Defender or BP was found.

### Cited Findings
- **INR list (+GST):** DfB ₹250; BP ₹1,830; BP no-Teams ₹1,565; Business Standard ₹860; Defender Suite for BP ₹830; Defender Suite ₹1,000; E5 ₹4,990; DVM ₹165 — [en-in SMB pricing](https://www.microsoft.com/en-in/security/pricing/small-medium-business) [MS-036]; [en-in Defender pricing](https://www.microsoft.com/en-in/security/microsoft-defender-pricing) [MS-038]; [en-in add-ons](https://www.microsoft.com/en-in/security/pricing/small-medium-business/security-add-on-plans) [MS-028]
- **Azure INR (Central India):** Defender for Servers P1 ₹0.6243/h, P2 ₹1.8582/h; Copilot PAYG ₹557.45/SCU; Sentinel ₹559.31/GB [MS-018, MS-019]
- **Indian resellers:** web search surfaced advertisers of BP at ₹1,830 + GST with a 25-licence minimum, and another listing at ₹2,196 (e.g. [cloudfysystems](https://cloudfysystems.com/blog/microsoft-365-business-premium-india), [medhacloud](https://medhacloud.com/microsoft-365-business-premium/)). These are secondary (L) and not saved as evidence.
- **GeM:** a GeM bid document lists M365 Business Basic/Standard/Apps and Defender for Office 365 P1 as items, but no BP or Defender for Endpoint price ([GeM bid PDF via search](https://tamilnadugrama.bank.in/public/tenders/GeM-Bidding-5913435.pdf)), not opened.

### Inferences
- At today's FX, the M365 INR list (₹83.2/$) is cheaper in USD terms than the US list, while Azure INR meters are not. The SMB endpoint price anchor in India is ₹250/user/month for DfB EDR (our inference).

### Gaps
- DfB/BP seat counts or SMB adoption in India: not public. Searched: microsoft.com en-in, web.
- Named Indian CSP partner list: not retrieved.
- GeM catalogue: not accessible via fetch.

**Hits and misses log:**
- **Fetched successfully (saved):** microsoft.com en-us/en-in Defender, SMB, add-on, suites and Copilot pages; Licensing news and FAQ; Product Terms; Learn DfB FAQ/overview; Azure Retail Prices API; Wayback 2022–2026.
- **Blocked or 404 (not saved):** microsoft.com/microsoft-365 plan pages (en-us and en-in, bot-blocked); old MDE pricing URL (404); Learn MDE plan-comparison URL (404).
- **Azure HTML pricing pages:** saved but prices JS-rendered (MS-006, MS-007).
- **Not attempted, or no result:** GSA Advantage, Carahsoft, G-Cloud, CDW/SHI, Vendr, Reddit, 10-K text.
