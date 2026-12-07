# Endpoint vendors sell commitments, not seats, now

Every global endpoint vendor in this set now prices the *seat* as an anchor and makes its money on the *commitment* wrapped around it. CrowdStrike publishes the clearest seat ladder in the market (Falcon Go $59.99, Pro $99.99, Enterprise $184.99 per device per year, flat since 2023) but grows through Falcon Flex, a pre-negotiated multi-year dollar pool that reached **$1.69B ARR at FY26 year-end and more than $2.29B by Q2 FY27**. Trend Micro went furthest: since 5 January 2026 **TrendAI Flex (credits) is the only Vision One licence you can buy**, credits expire at term end, and the only public dollar anchor is an AWS contract dimension of **$1.00 per credit**, which turns the rate card into roughly **$45 (EPP), $65 (EPP+EDR) and $300 (server) per endpoint per year at list**. Palo Alto publishes nothing on its own site, but its UK G-Cloud price files show **Cortex XDR Prevent $40 and Pro $70 per endpoint per year, unchanged 2024–2026**, with value moved into add-ons, GB/day ingestion and a 228% MDR multiplier. Microsoft prices per user and hides endpoint security inside suites (Defender for Business $3, MDE P2 $5.20 per user per month; E5 rose from $57 to $60 on 1 July 2026 while the security SKUs stayed flat). SentinelOne raised Complete 25% since 2020 to $179.99, bundled Purple AI into it, and then metered agentic AI at **$28.80 per investigation**. Seqrite is the outlier in the other direction: it *published* a first-party INR price chart with checkout through 2025 (₹950–2,550 per endpoint per year MRP) and **removed it by April 2026**, while street and government prices clear at **₹500–1,000 per endpoint per year**, a tenth or less of global list. For Seqrite the implication is not "be cheaper": it already is. It is that buyers in every comparable market now buy a priced *ladder that ends in a managed outcome*, and Seqrite currently sells neither a visible ladder nor a priced MDR rung.

**How to read this report.** Every price carries its register ID, price type and confidence, written as ([ID](URL), type, confidence). Price types: *list* (vendor's own published price), *marketplace* (AWS/Azure/Vendr-style platforms), *government* (framework or award), *reseller* (advertised channel price), *street* (reported transaction or benchmark), *estimate* (our arithmetic or a third-party guess). Confidence: **H** = primary source or two agreeing secondaries; **M** = one credible secondary or a primary seen only via summary; **L** = forum, snippet or aggregator. Our arithmetic is marked **[calc]**; reasoning no source states is marked **our inference**. Registers live in `research/pricing/sources_*.csv`. FX conversions use an assumed rate stated at each use; no FX source was fetched.

---

## CrowdStrike: a public $60–185 ladder that exists to feed Falcon Flex

### Inventory and naming

The public ladder in December 2026 has four rungs: **Falcon Go** ("Security Essentials"), **Falcon Pro** ("Enhanced Protection"), **Falcon Enterprise** ("Advanced Protection") and **Falcon Complete** ("Fully Managed Protection", the MDR). Beneath them the pricing page offers **Falcon Flex**: "Access the entire CrowdStrike product portfolio. Swap modules annually. Deploy and pay for what you need" ([CS-001](https://www.crowdstrike.com/en-us/pricing/), fact, H). **Falcon Elite** (Enterprise plus IT hygiene and identity) was removed from the pricing page in December 2024; the Elite URL now redirects, though the FAQ still mentions Express Support "for Falcon Elite" ([CS-008](https://www.crowdstrike.com/products/bundles/falcon-elite/), fact, H; [CS-095](https://pricingsaas.com/companies/crowdstrike/diffs/2026W42), fact, M). The naming arc runs from product codenames (Prevent, Insight, OverWatch, Falcon X, Discover in the 2022 page, [CS-003](https://www.crowdstrike.com/products/), H) to outcome tiers. Renames visible in Wayback: Falcon X became **Falcon Intelligence**; Insight became **Insight XDR** (Dec 2023); OverWatch became **Adversary OverWatch** (May 2024); Complete became "Complete Next-Gen MDR" and dropped that label on 11 Oct 2026 ([CS-005](https://www.crowdstrike.com/products/), H; [CS-095](https://pricingsaas.com/companies/crowdstrike/diffs/2026W42), M). Falcon Go launched by 28 Sep 2022 at $59.99 ([CS-007](https://www.crowdstrike.com/products/bundles/falcon-go/), list, H).

Adjacent modules run on the same sensor and licence: Next-Gen Identity Security (licensed per active identity), Charlotte Agentic SOAR (Essentials and full), Next-Gen SIEM, Cloud Security, Falcon Shield, Exposure Management, Data Protection, AIDR/Falcon Guardian and the Seraphic browser. Management says AIDR "is another module and it is priced separately … still using the same agent" ([CS-074](https://www.crowdstrike.com/en-us/platform/next-gen-identity-security/pricing/), fact, H; [CS-070](https://www.crowdstrike.com/en-us/platform/charlotte-ai/agentic-soar/pricing/), fact, H). Some names exist only in channel catalogues: "Falcon Endpoint Protection Pro/Elite **Flexible Bundles**" (CDW), "Falcon Endpoint Protection Premium", "Falcon Complete with Threat Graph Standard", and the Texas DIR file's "Falcon Endpoint Protection Enterprise (Formerly Flexible Bundle)" ([CS-050](https://www.cdw.ca/product/crowdstrike-falcon-ep-prot-elite/7953756), reseller, L; [GI-009](https://www.insight.com/content/dam/insight/en_US/pdfs/ips/Texas-Docs/dir-cpo-4877/CrowdStrike-20260600.pdf), government, H). UK G-Cloud 15 adds "Complete NG-SIEM Upgrade" and cloud/container Complete upgrades, and names support tiers Express / Essential / Elite ([CS-030](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92299/878511377697716-pricing-document-2026-01-09-1217.pdf), government, H).

### Contents matrix

| Capability | Go | Pro | Enterprise | Complete | Elite (retired Dec 2024) |
|---|---|---|---|---|---|
| NGAV (Prevent), device control | ✓ | ✓ | ✓ | ✓ | ✓ |
| Mobile (iOS/Android) | ✓ | ✓ | ✓ | ✓ | – |
| Firewall management | ✗ | ✓ | ✓ | ✓ | ✓ |
| Integrated threat intel | ✗ | ✓ | ✓ | ✓ | ✓ |
| EDR/XDR (Insight XDR) | ✗ | ✗ | ✓ | ✓ managed | ✓ |
| Threat hunting (OverWatch) | ✗ | ✗ | ✓ | ✓ | ✓ |
| Identity protection | ✗ | ✗ | ✗ | add-on | ✓ |
| IT hygiene (Discover) | ✗ | ✗ | ✗ | – | ✓ |
| 3rd-party SIEM ingest | ✗ | ✗ | 10 GB/day free | add-on | – |
| Express Support | incl. | incl. | incl. | add-on | add-on |
| 24/7 MDR + Breach Prevention Warranty | ✗ | ✗ | ✗ | ✓ ($1M EDR; $2M with Identity) | ✗ |

Sources: [CS-001](https://www.crowdstrike.com/en-us/pricing/) (fact, H; inclusion partly read from rendered rows, confirmed by Dec 2023 and May 2024 snapshots [CS-005](https://www.crowdstrike.com/products/)/[CS-006](https://www.crowdstrike.com/products/)); [CS-097](https://www.crowdstrike.com/en-us/platform/endpoint-security/free-third-party-data-ingest/) (fact, H); [CS-099](https://www.crowdstrike.com/en-us/legal/crowdstrike-falcon-complete-warranty/) (fact, H).

EDR and human hunting are held back to Enterprise; identity, IT hygiene and SIEM sit outside every self-serve tier. The free trial narrowed from Pro features in 2023–24 to 15 days of Go features in 2026 ([CS-009](https://www.crowdstrike.com/products/), H; [CS-001g](https://www.crowdstrike.com/en-us/pricing/), H). In sales-led deals support is a percentage uplift: **Express 12% (max £12k, <2,500 employees), Essential 12% (min £12k), Elite 25% (min £120k, includes TAM)** ([CS-030](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92299/878511377697716-pricing-document-2026-01-09-1217.pdf), government, H). G-Cloud MDR pricing assumes 7-day retention. The cheapest EDR is Enterprise at $184.99 ($92.49 with the year-one promo); the cheapest published MDR is ~$325 at a 299-endpoint minimum (AWS) or £240 at 50 endpoints on a 2-year term (G-Cloud).

### Licensing mechanics

The core unit is **per device per year, paid upfront**; monthly billing appeared between January and March 2026 ([CS-002](https://web.archive.org/web/20250522015830/https://www.crowdstrike.com/en-us/pricing/), H). Go is capped at 100 devices. The 5-device minimum of 2023 disappeared by May 2024 ([CS-004](https://www.crowdstrike.com/products/), [CS-006](https://www.crowdstrike.com/products/), H). Identity is licensed "per active identity … accounts that have authenticated in the last 90 days", human and service accounts, hybrid counted once ([CS-074](https://www.crowdstrike.com/en-us/platform/next-gen-identity-security/pricing/), H). SIEM is per GB/day, or $0.00595/MB PAYG with 13-month retention; cloud is per host-hour ($0.023), node-hour ($0.054) or Fargate instance ($0.01) on AWS ([CS-086](https://aws.amazon.com/marketplace/pp/prodview-isonykagcvwdm), marketplace, H). Charlotte AI uses "flexible, credit-based pricing", with NG-SIEM credit allotment "based on data ingestion" ([CS-070](https://www.crowdstrike.com/en-us/platform/charlotte-ai/agentic-soar/pricing/), H), and eligible Insight XDR/NG-SIEM customers get 50 free credits a month ([GM-013](https://go.crowdstrike.com/charlotte-ai-50-free-credits.html), fact, H).

The online terms do three things buyers should notice: overage must be cured by buying "additional co-terminous licenses"; renewal is automatic at "CrowdStrike's then-standard price"; and if offerings "have been renamed, upgraded or replaced … CrowdStrike may modify Customer's Order to include those new Offering(s)" at then-standard prices. A 30-day refund applies except on month-to-month terms ([CS-075](https://www.crowdstrike.com/en-us/legal/online-order-terms/), fact, H). MDR minimums vary by channel: 50 (G-Cloud), 299 (AWS Smart Business), 300 (North Carolina).

**Falcon Flex** is "a pre-negotiated commitment that can be drawn down over time"; "larger discounts for larger pre-negotiated commitments … multi-year commitments"; the balance can be used for "newly released modules and services"; customers can "swap one module for another during their agreement" and "lock in renewal rates"; IR and professional services "may require separate agreement" ([CS-010](https://crowdstrike.com/wp-content/uploads/2024/09/Falcon-Flex-Data-Sheet.pdf), fact, H; [CS-012p](https://www.crowdstrike.com/en-us/pricing/falcon-flex/), H). Kurtz: "The more they commit, the bigger the discounts … within five months … they can consume that flex license"; when customers burn through it they "reflex", which is where new ARR appears ([CS-023](https://www.fool.com/earnings/call-transcripts/2025/06/03/crowdstrike-crwd-q1-2026-earnings-transcript/), fact, H). Flex for Services (24 Mar 2026) added a "Zero Dollar Flex Fund" of 200 free service hours ([XV-037](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-launches-flex-services-bringing-flexible), fact, H). What is not public: whether unused Flex balance expires, rolls over or is forfeited; Flex trial terms; VDI counting; MSSP PAYG rates.

```mermaid
flowchart TB
  S["One Falcon sensor + one console<br/>(every rung = licence switch, no redeploy)"]
  subgraph SelfServe["Self-serve web store (USD per device; annual or monthly since 2026)"]
    G["Falcon Go $59.99/yr | $7.99/mo<br/>NGAV + device ctl + mobile + Express<br/>MAX 100 devices"]
    P["Falcon Pro $99.99/yr | $14.99/mo<br/>+ firewall mgmt + intel"]
    E["Falcon Enterprise $184.99/yr | $19.99/mo<br/>+ Insight XDR + OverWatch<br/>+ 10 GB/day free SIEM ingest"]
    G --> P --> E
  end
  subgraph Sales["Sales-led / partner / marketplace / government"]
    C["Falcon Complete MDR: contact sales<br/>£240 (G-Cloud, 50 ep, 2 yr) | $325 (AWS SMB, 299 min)<br/>$394/unit (Carahsoft AWS) | $286.66 (GSA)<br/>Warranty $1M (EDR) / $2M (+Identity)"]
    F["Falcon Flex: pre-negotiated multi-year commitment<br/>draw down across modules; swap; new releases;<br/>bigger commit = bigger discount; reflex when exhausted"]
    M["Metered add-ons: Identity (per active identity) | NG-SIEM (GB/day; $0.00595/MB)<br/>Charlotte Agentic SOAR (credits) | Cloud (host-hr/node/pod)<br/>Exposure Mgmt, Data Protection, Shield, AIDR"]
    SUP["Support uplift: Express 12% | Essential 12% | Elite 25%"]
  end
  S --> G
  E --> C
  E --> F
  F --> M
  C --> M
  F -.services.-> FS["Flex for Services (2026) + Zero Dollar Flex Fund"]
  S -.channel.-> MSSP["MSSP / Falcon Complete for Service Providers"]
```

### Price evidence ladder

| Rung | List | Marketplace | Government | Reseller | Street |
|---|---|---|---|---|---|
| Go | **$59.99** ([CS-001](https://www.crowdstrike.com/en-us/pricing/), list, H); promo $29.99 (−50%) | – | NC "AV only" $5.25 ceiling (−91%) ([CS-031](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open), government, M) | – | Ogma India ~₹5,600 ([CS-091](https://ogma.in/blog/crowdstrike-falcon-pricing-in-india-2026-falcon-go-vs-pro-vs-enterprise-vs-elite-compared), estimate, L) |
| Pro | **$99.99** (H) | – | GSA Pro Bundle T1 $119.22 (**+19%**) / T17 $22.09 (−78%); Pro Flexible T3 $55.85 (−44%) / T17 $12.77 (−87%) ([GS-014](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8crowdstrike%20falcon%20pro&db=0&searchType=0), government, H); Texas DIR MSRP Pro T1 $70.56 (−29%) ([GI-009](https://www.insight.com/content/dam/insight/en_US/pdfs/ips/Texas-Docs/dir-cpo-4877/CrowdStrike-20260600.pdf), government, H) | – | Reddit-via-CostBench Pro Flexible Bundle $43.60 at 300 units (−56%) ([CS-090](https://costbench.com/software/cybersecurity/crowdstrike/), street, L) |
| Enterprise | **$184.99** (H); monthly $239.88/yr | – | GSA Enterprise Bundle T1 $206.58 (**+12%**) / T17 $38.28 (−79%); Enterprise Flexible T1 $119.54 (−35%) / T13 $33.76 (−82%) ([GS-012](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8crowdstrike%20falcon%20enterprise&db=0&searchType=0), government, H); Texas DIR MSRP T1 $122.31 → T17 $22.67, less 11% = $108.86 / $20.18 ([GI-009](https://www.insight.com/content/dam/insight/en_US/pdfs/ips/Texas-Docs/dir-cpo-4877/CrowdStrike-20260600.pdf), [GI-010](https://www.insight.com/content/dam/insight/en_US/pdfs/ips/Texas-Docs/dir-cpo-4877/CrowdStrike-20260600.pdf), government/estimate, H/M); NC "all modules" $35.75 (−81%), SHI yrs 4/5 $39.98/$41.98 ([XV-007a](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open), [XV-007b](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open), government, H) | CDW Enterprise 1-yr bundle $76.99 (−58% if per device); 3-yr $165.99 = $55.33/yr (−70%) ([GS-007](https://www.cdw.com/product/crowdstrike-falcon-enterprise-1-year-cybersecurity-software-bundle/8232982), [GS-007a](https://www.cdw.com/product/crowdstrike-falcon-enterprise-3-year-cybersecurity-software-bundle/8232985), reseller, M; unit quantity unstated) | "negotiating 40% off XDR OverWatch" ([CS-090](https://costbench.com/software/cybersecurity/crowdstrike/), L) |
| Complete (MDR) | contact sales | AWS Smart Business **$325.36**, 299 min ([CS-083](https://aws.amazon.com/smart-business/solutions/crowdstrike-falcon-complete-for-smbs), marketplace, M); Carahsoft AWS private offer $393.99 per "unit of the Complete Platform" ([CS-081](https://aws.amazon.com/marketplace/pp/prodview-43n4i7ogkrwem), marketplace, M) | G-Cloud 15 **£240**/endpoint/yr, 2-yr, 50 endpoints ([CS-030](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92299/878511377697716-pricing-document-2026-01-09-1217.pdf), [GM-025](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92299/878511377697716-pricing-document-2026-01-09-1217.pdf), government, H); GSA $286.66 ([GS-019](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8falcon%20complete&db=0&searchType=0), government, H); Texas DIR MSRP $324.41 ([GI-009](https://www.insight.com/content/dam/insight/en_US/pdfs/ips/Texas-Docs/dir-cpo-4877/CrowdStrike-20260600.pdf), H); NC ceiling $131.25, min 300 ([CS-031](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open), M) | – | $200–400 ([CS-101](https://flamingo.run/blog/crowdstrike-pricing), estimate, L); "$18–19 a month per user" ([CS-102](https://origin.peerspot.com/questions/what-is-your-experience-regarding-pricing-and-costs-for-crowdstrike-falcon-complete), street, L) |
| Modules | Identity, SIEM, Charlotte: no list | SIEM PAYG $0.00595/MB ([CS-086](https://aws.amazon.com/marketplace/pp/prodview-isonykagcvwdm), H) | G-Cloud: Identity Threat Protection £46 / Detection £19 per active account ([XV-009](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/862741286724780-pricing-document-2026-01-08-1448.pdf), H); Data Protection £21 ([XV-008](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/718960/188222190397101-pricing-document-2024-04-29-1232.pdf), H); NG-SIEM upgrade £1,900 per GB/day; OverWatch Elite on GSA $14.43–8.51 ([GS-012b](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8crowdstrike%20falcon&db=0&searchType=0), H) | Charlotte AI $87.99 per licence ([CS-051](https://www.cdw.com/product/crowdstrike-charlotte-ai-subscription-license-1-license/7868569), reseller, L; conflicts with credit model); Insight: Falcon for IT $44.99, Exposure Mgmt $15.99 ([GS-010](https://www.insight.com/en_US/search.html?qtype=all&q=crowdstrike%20falcon&tabType=products), M) | Identity Threat Protection $8,912.50 for 300 accounts ≈ $29.71 each [calc] ([CS-090](https://costbench.com/software/cybersecurity/crowdstrike/), L) |

**Contract-level street data, with the conflict kept visible.** Three rounds of Vendr-derived medians disagree slightly: **$55,892/yr from 641 purchases, 14.21% average saving** ([GS-001](https://www.vendr.com/marketplace/crowdstrike), marketplace, M; same as [XV-003](https://www.vendr.com/marketplace/crowdstrike), street, H); $55,892 from 638 purchases as of Feb 2026 ([XV-004](https://www.flamingo.run/blog/crowdstrike-pricing), M); $55,300 from 623 ([XV-006](https://casrai.org/guides/crowdstrike-pricing), L, page now 410); and **$55,106 from 616, with 14% savings and 5–8% renewal uplift** ([CS-090](https://costbench.com/software/cybersecurity/crowdstrike/), L). These look like the same Vendr series sampled at different dates, so the median sits at ~$55–56k and is rising slowly. CostBench's own "$8,912 median" from 21 community mentions is not comparable. Insight's catalogue shows nine whole-deal Falcon/Flex quotes from $2.9k to $4.7M, median $200.7k ([GS-010a](https://www.insight.com/en_US/search.html?qtype=all&q=crowdstrike%20falcon&tabType=products), street, L).

Two readings follow. First, the web list is **not** a ceiling: GSA "Bundle" T1 prices sit 12–19% *above* web list, implying a separate enterprise price book, while "Flexible" (Flex-eligible) SKUs run ~40% below "Bundle" SKUs (our inference from GS-012/GS-014). Second, large public buyers land at **$20–40 per endpoint for EDR-class bundles**, about 80% below web list. Three independent MDR points (G-Cloud £240 ≈ $312 at an assumed 1.30, AWS $325, Carahsoft $394) converge around **~$340 per endpoint per year** within ±12%, a sound working list for Complete at small-to-mid scale.

### History, 2020–2026

| Date | Event | Source |
|---|---|---|
| Jan 2019 | Products page lists bundles, no prices | Wayback ([CS-003](https://www.crowdstrike.com/products/) series) |
| Mar 2022 | Pro $8.99/ep/mo billed annually (=$107.88/yr), Enterprise $15.99 (=$191.88), 5–250 endpoints | [CS-003](https://www.crowdstrike.com/products/), list, H |
| Sep 2022 | Falcon Go launches at $59.99/yr | [CS-007](https://www.crowdstrike.com/products/bundles/falcon-go/), H |
| Jun–Dec 2023 | Per-device annual pricing: Go $59.99, Pro $99.99 (−7.3%), Enterprise $184.99 (−3.6%) [calc]; **Flex appears on the page between 2 Nov and 2 Dec 2023** | [CS-004](https://www.crowdstrike.com/products/), [CS-005](https://www.crowdstrike.com/products/), [CS-005b](https://www.crowdstrike.com/products/), H |
| 19 Jul 2024 | Channel File 291 outage; Customer Commitment Packages (discounts, modules, duration, flexible payment) cost ~$60M NNARR/subscription revenue in H2 FY25; acceptance = full release of claims | [CS-021](https://www.fool.com/earnings/call-transcripts/2024/08/28/crowdstrike-crwd-q2-2025-earnings-call-transcript/), [CS-020](https://www.crowdstrike.com/en-us/customer-commitment-package-terms-conditions/), H |
| Sep 2024 | Flex data sheet published | [XV-038](https://crowdstrike.com/wp-content/uploads/2024/09/Falcon-Flex-Data-Sheet.pdf), M |
| Dec 2024 | Falcon Elite removed from pricing page | [CS-095](https://pricingsaas.com/companies/crowdstrike/diffs/2026W42), M |
| Jun 2025 | CCPs still reducing revenue ~$11M/quarter | [XV-026](https://briefing.com/story-stocks/archive/2025/6/4/crowdstrike-takes-a-hit-as-lingering-effects-of-customer-commitment-packages-weigh-on-outlook-(crwd)), M |
| Jan–Mar 2026 | Monthly billing added ($7.99/$14.99/$19.99) | [CS-002](https://web.archive.org/web/20250522015830/https://www.crowdstrike.com/en-us/pricing/), H |
| Q4 FY26 (Mar 2026) | Flex ARR $1.69B (+120%); >1,600 Flex customers; 23% reflexed; +26% ARR per reflex | [CS-024](https://www.fool.com/earnings/call-transcripts/2026/03/03/crowdstrike-crwd-q4-2026-earnings-transcript/), H |
| Mar 2026 | Flex for Services | [XV-037](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-launches-flex-services-bringing-flexible), H |
| Q2 FY27 (Aug 2026) | Flex account ARR >$2.29B (+101%); standard→Flex conversion = 40%+ ARR uplift | [CS-025](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000029/crwd-20260826xex991.htm), H |
| 11 Oct 2026 | "Next-Gen MDR" label dropped from Complete | [CS-095](https://pricingsaas.com/companies/crowdstrike/diffs/2026W42), M |
| Q3 FY27 (Nov 2026) | ARR $6.26B (+27%); discounts, extensions and flexible terms "increased customer contraction and reduced upsell values"; Flex ARR ">$2.79B" (secondary recaps, unverified) | [XV-024](https://www.panabee.com/news/crowdstrike-earnings-q3-2027), M |

NRR fell from 125% (FY23) to 115% and has steadied; GRR held at 97–98% ([CS-029](https://www.sec.gov/Archives/edgar/data/1535527/000110465924057456/tm247201d2_ars.pdf), M; [CS-028](https://www.fool.com/earnings/call-transcripts/2026/03/03/crowdstrike-crwd-q4-2026-earnings-transcript/), H). Module adoption: 6+ modules 50%, 7+ 34%, 8+ 24% at Q4 FY26, with Falcon Go customers excluded from the base ([CS-026](https://www.sec.gov/Archives/edgar/data/1535527/000110465925045047/tm252455-2_def14a.htm), [CS-028](https://www.fool.com/earnings/call-transcripts/2026/03/03/crowdstrike-crwd-q4-2026-earnings-transcript/), H). Flat list plus rising ARR per customer means pricing power is taken through module count and commitment size, not rate increases.

### Why ladder

**Why a public three-tier ladder with flat list prices?** (1) To give SMBs a self-serve "add to cart" path with a 30-day refund ([CS-001](https://www.crowdstrike.com/en-us/pricing/)). (2) Because sales-led coverage of 100-device accounts is uneconomic (our inference, consistent with Go being excluded from module metrics, [CS-026](https://www.sec.gov/Archives/edgar/data/1535527/000110465925045047/tm252455-2_def14a.htm)). (3) EDR is held back to Enterprise to create an **+85% step** from Pro [calc]. (4) List stays flat because expansion is monetised through modules: "once a customer engages with a module, it is an extremely high likelihood that they are going to continue to renew" ([CS-087](https://www.fool.com/earnings/call-transcripts/2026/03/03/crowdstrike-crwd-q4-2026-earnings-transcript/) call). (5) Driver: module stacking raises DBNRR, a compensation-linked 120% target ([CS-029](https://www.sec.gov/Archives/edgar/data/1535527/000110465924057456/tm247201d2_ars.pdf)), and net new ARR.

**Why cap Go at 100 devices?** (1) To stop mid-market buyers scaling the cheapest SKU. (2) A 250-device buyer must pay Pro, 67% more [calc]. (3) Go customers are low-module by design and excluded from platform metrics. (4) Go remains as a funnel, an MSP/telco vehicle and a low-end defence against Defender (our inference). (5) Driver: low-CAC new logos that later convert to Pro, Enterprise or Flex (our inference).

**Why Falcon Flex?** (1) "Customers unlock greater economic value for making multi-year commitments" ([CS-010](https://crowdstrike.com/wp-content/uploads/2024/09/Falcon-Flex-Data-Sheet.pdf)). (2) Multi-year locks renewal rates and pre-commits spend. (3) Swap and new-module rights remove procurement: "skip or reduce lengthy procurement cycles or legal reviews for out-of-cycle purchases" ([CS-010](https://crowdstrike.com/wp-content/uploads/2024/09/Falcon-Flex-Data-Sheet.pdf)). (4) Customers consume faster and come back; reflex lifts ARR 26% ([CS-024](https://www.fool.com/earnings/call-transcripts/2026/03/03/crowdstrike-crwd-q4-2026-earnings-transcript/)). (5) Driver: "Flex is now how we go to market"; Kurtz told partners Flex can "take a deal that's $5 million and turn it into $50 million" ([CS-103](https://www.crnasia.com/news-network/2025/crowdstrike-ceo-george-kurtz-on-aws), M).

**Why bundle MDR with a warranty, at ~1.8× Enterprise?** (1) SOC-less buyers buy outcomes; the warranty de-risks the purchase ([CS-099](https://www.crowdstrike.com/en-us/legal/crowdstrike-falcon-complete-warranty/)). (2) Tying the $2M tier to Identity Threat Protection pulls identity into MDR accounts. (3) 299–300 minimums cover fixed analyst cost (our inference). (4) The price captures labour value. (5) Driver: higher ARPU per endpoint and a hard-to-rip-out service (our inference).

**Why credits for Charlotte AI?** (1) Agent actions vary with workload ([CS-070](https://www.crowdstrike.com/en-us/platform/charlotte-ai/agentic-soar/pricing/)). (2) Credits scaled to SIEM ingestion tie AI to data CrowdStrike already meters. (3) An Essentials edition creates an upgrade step. (4) Seat pricing is exposed to AI-driven seat compression. (5) Driver: hedge seat revenue and capture usage growth (our inference).

**Why Customer Commitment Packages rather than refunds?** (1) To retain customers after the 19 July 2024 crash. (2) Value delivered as product at marginal COGS "takes traditional module-by-module licensing into our Falcon Flex model" ([CS-021](https://www.fool.com/earnings/call-transcripts/2024/08/28/crowdstrike-crwd-q2-2025-earnings-call-transcript/)). (3) Acceptance released all Channel File 291 claims ([CS-020](https://www.crowdstrike.com/en-us/customer-commitment-package-terms-conditions/)). (4) The $60M hit converted at-risk accounts into wider, longer contracts. (5) Driver: GRR held at 97–98%, and the $80M of ARR value given was expanded more than 2× ([CS-022](https://www.fool.com/earnings/call-transcripts/2026/03/03/crowdstrike-crwd-q4-2026-earnings-transcript/)); the cost reappeared as "customer contraction" in Q3 FY27 ([XV-024](https://www.panabee.com/news/crowdstrike-earnings-q3-2027)).

**Why monthly billing and a recurring 50% promo?** (1) Monthly lowers the SMB entry commitment. (2) A 30–80% monthly premium [calc: Go +59.8%, Pro +79.9%, Enterprise +29.7%] pushes buyers back to annual. (3) "Standard pricing applies upon renewal", so the promo wins the logo and renews at list. (4) Defender and SentinelOne compete at the low end (our inference). (5) Driver: new-logo NNARR.

### Buyer trade-offs

Buyers gain the market's most transparent SMB list, monthly billing, a refund window, 10 GB/day of free SIEM ingest (≈$21.7k/yr at PAYG rates [calc]), Flex rate locks and frictionless module adds. They lose to add-on sprawl ("every function is behind another add-on subscription", TrustRadius via [CS-090](https://costbench.com/software/cybersecurity/crowdstrike/), L), auto-renewal at then-standard prices with SKU substitution, co-terminous overage, 5–8% renewal uplifts ("Despite the outage … proposed an 8% uplift", [CS-090](https://costbench.com/software/cybersecurity/crowdstrike/), L) and rising lock-in. Reported negotiation outcomes: 10–26% via competing reseller quotes, 15–40% by threatening a competitor evaluation, 12–15% for 2–3-year terms (L). Monitoring-inclusive parity with a Seqrite-style suite at ~250–300 endpoints runs roughly **$97–110k/yr at list** (299 × $325.36 = $97,283 [calc], estimate, L/M).

### India and SMB

CrowdStrike publishes no INR prices and "does not sell direct in India"; partner estimates are Go ~₹5,600, Pro ~₹9,300, Enterprise ~₹17,200, Complete ~₹28,000–37,200 per endpoint per year, implying ≈₹93/USD ([CS-091](https://ogma.in/blog/crowdstrike-falcon-pricing-in-india-2026-falcon-go-vs-pro-vs-enterprise-vs-elite-compared), estimate, L). Redington became a distributor in September 2025 for enterprise, SMB and government, including its e-commerce platform ([CS-092](https://cxotoday.com/press-release/redington-and-crowdstrike-announce-new-distribution-agreement-to-accelerate-cybersecurity-transformation-across-india/), M). No GeM listing was found ([CS-106](https://gem.gov.in/), L-miss), and the pricing page has no India locale. At AV-only Go, CrowdStrike already costs 5–10× Seqrite's street price in India.

---

## Trend Micro (TrendAI): one currency replaces every product licence

### Inventory and naming

Since **5 January 2026**, "the TrendAI Flex (credits) license became the only license available for purchase" for Vision One; existing licences auto-converted to credits ([TM-013](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-license-calculated-credits), fact, H). The SKU was renamed from "Trend Vision One Credits" to "TrendAI Flex (credits)" in February 2026 and launched publicly on 25 Feb 2026 ([TM-045](https://newsroom.trendmicro.com/2026-02-25-TrendAI-Flex-Delivers-Flexibility,-Scalability-and-Control-to-Streamline-Licensing), fact, H). Flex covers Vision One SaaS but is "not yet available for on-premises or customer-hosted solutions" ([TM-012](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-what-is-trendai-flex-faq), fact, H). The enterprise business was renamed TrendAI on 23–24 March 2026.

The marketing line for Flex licensing, **"One License. Infinite Access."**, was observed live on trendaisecurity.com/en/platform/flex-licensing in the user's Chrome during the earlier case-study session. The automated research pass for this report did not retrieve that page; the nearest wording it captured is "TrendAI Flex provides one license to easily manage them all" (Rachel Jin, [TM-045](https://newsroom.trendmicro.com/2026-02-25-TrendAI-Flex-Delivers-Flexibility,-Scalability-and-Control-to-Streamline-Licensing)) and "all with one license" ([TM-044](https://www.trendmicro.com/en/business/products/one-platform/credits.html)). Both observations stand; the slogan is real and current on the TrendAI domain.

Endpoint has four packages on the credit rate card ([TM-001](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-req-for-apps-services)–[TM-008](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-req-for-apps-services), fact, H):

| Package | Contents | Credits/endpoint/month | Credits/endpoint/year |
|---|---|---|---|
| XDR for Endpoints (EDR sensor, can sit beside third-party EPP) | EDR only | 1.67 | 20 |
| Endpoint Security **Core** | Anti-malware, web reputation, firewall, device control, DLP, app control, IPS | 3.75 | 45 |
| Endpoint Security **Essentials** | Core + EDR | 5.42 | 65 |
| Endpoint Security **Pro** | Essentials + integrity monitoring, log inspection, server IPS, recommendation scan, container protection | 25 | 300 |
| Add-ons | Sandbox auto-submission 7; Data Security for Endpoints 30; SAP Scanner 4,800 per SAP host | | |

Essentials equals Core plus EDR exactly (3.75 + 1.67 = 5.42), so **there is no bundle discount for EDR**; the tier is a label, not an incentive. Adjacent modules draw on the same pool: Email & Collaboration Core/Essentials/Pro 25/50/105 credits per user per year; CREM 20/50 per device; ZTSA 50–85 per user; Mobile 5; Container 1,100 per node; NDR 12,500 per 500 Mbps; Agentic SIEM 3 credits/GB analytic ingest; AI Application Security 800 credits per 150k API calls (charging from 23 Mar 2026) ([TM-067](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-req-for-apps-services), [TM-061](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-req-for-apps-services), [TM-062](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-req-for-apps-services), fact, H).

Legacy names are retiring: **Apex One as a Service** reached end of sale 31 Dec 2025 and end of life 31 Dec 2027 ([TM-052](https://success.trendmicro.com/en-US/solution/KA-0004690), fact, M). CDW SKU families show the lineage: Apex One/Cloud One, then "XDR" SKUs (2021–23), then "Vision One Endpoint Security" (VONN new, VORN renewal, VONA academic variants). MDR sits outside the credit card as **Service One Essentials/Complete** ("full advanced managed detection and response, a designated service manager", [GM-022](https://www.trendmicro.com/en_us/business/services/service-one.html), fact, H). The SMB line survives per user: **Worry-Free Services → Services Advanced → Worry-Free XDR → Worry-Free with Managed XDR → Co-Managed XDR (MSP)**, with the console being pushed into Vision One ([TM-042](https://shop.trendmicro.com.au/smb/Default.asp), fact, H).

### Contents matrix

| Feature | Core | Essentials | Pro (servers) |
|---|---|---|---|
| Win/Linux/macOS, AM, ML, web reputation, device control | ✓ | ✓ | ✓ |
| DLP | ✓ | ✓ | **N/A** |
| Firewall, app control, OS IPS, virtual env. | ✓ | ✓ | ✓ |
| EDR/XDR | +20 credits | ✓ | ✓ |
| Server-application IPS, FIM, log inspection, containers | – | – | ✓ |
| Sandbox auto-submission | +7 | +7 | not compatible |

Source: [TM-051](https://success.trendmicro.com/ja-JP/solution/KA-0016193) (fact, H, May 2024 KB) consistent with [TM-001](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-req-for-apps-services). Workbench retention is a fixed **180 days**; longer Agentic SIEM/XDR retention costs credits (0.2 credits/GB-month analytic, 0.05 archival) ([TM-063](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-agentic-siem-xdr-data-retention), fact, M). The real split is desktop (Core/Essentials) versus critical server (Pro). Cheapest EDR: the 20-credit sensor beside another EPP (~$20) or Essentials (~$65). Cheapest MDR: Worry-Free Managed XDR at ~$94/user street. A free "Essential Access" tier gives limited apps to licence holders ([TM-068](https://www.trendmicro.com/en_gb/business/vision-one-essential-access.html), M).

### Licensing mechanics

Credits are bought upfront for a term and, since January 2026, **drawn down monthly** on "the snapshot that falls at the 85th percentile of your usage distribution for active usage days that month (disregarding the highest 15%)" ([TM-011](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-drawdown-calculation), fact, H). Billable endpoints are active ones plus "long-lived" ones (>7 days between first and last report, even if now offline) ([TM-010](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-for-msp-credit-calculation-v1es), H). "Credits expire at the end of your contract term"; "You can shift unused credits to another … solution at any time during your contract term" ([TM-012](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-what-is-trendai-flex-faq), H). The model changed in substance: September 2025 said "Credits are not consumed but allocated throughout your contract term" ([TM-043](https://www.trendmicro.com/en_us/business/products/one-platform/credits.html), H); December 2026 says "purchased for a set term, and drawn down monthly based on actual usage" ([TM-044](https://www.trendmicro.com/en/business/products/one-platform/credits.html), H). Conversion: legacy seats became Core 45 / Essentials 65 / Pro 300 credits ([TM-009](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-allocation-swp), H); a 12,000-credit Flex balance bought 1 Oct 2025 became 9,000 after 1 Jan 2026 ([TM-013](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-license-calculated-credits), H). The balance can go negative; customers are "liable for excess usage fees" and fees are non-refundable ([TM-049](https://wiki.licenseware.io/wiki/trend-micro-vision-one-credits/), fact, M). The in-console calculator outputs credits, not dollars ([TM-014](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-using-credit-calculator), H). Channels: Trend quote, AWS Marketplace (12-month per-credit dimension plus private offers), Microsoft Marketplace where "each 'user' equates to one credit" ([TM-060](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-purchase-from-azure), M), and AWS PAYG hourly for SWP agents. MSPs bill monthly PAYG with "no minimum license requirements" ([TM-065](https://www.westconcomstor.com/content/dam/wcgcom/Global/CorpSite/pdfs/Trend-Micro-MSP-Programme-Datasheet.pdf), M). No enterprise minimum is published.

```mermaid
flowchart LR
  subgraph BUY["How you buy"]
    Q["Trend quote / partner"]
    AWS["AWS Marketplace<br/>Flex (credits) $1.00/credit/12m (TM-015)"]
    AZ["Microsoft Marketplace<br/>1 'user' = 1 credit (TM-060)"]
    PAYG["AWS PAYG hourly<br/>SWP agents $0.007–0.047/h"]
  end
  Q --> POOL
  AWS --> POOL
  AZ --> POOL
  LEG["Legacy licences (Apex One SaaS, SWP seats, Flex 2025)<br/>auto-convert Jan 2026"] --> POOL
  POOL(("TrendAI Flex credit balance<br/>'One License. Infinite Access.'<br/>expires at term end; can go negative"))
  POOL -->|"monthly drawdown<br/>85th-pct snapshot"| EP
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
    W1["WFS ~$25"] --> W2["WFS Adv ~$42–60"] --> W3["WF XDR ~$74"] --> W4["WF Managed XDR ~$94"] --> W5["Co-Managed via MSP"]
  end
  W4 -.console upgrade.-> POOL
  SVC["Service One Essentials / Complete (MDR)<br/>not on credit card; price not public"] -.-> POOL
```

### Price evidence ladder

Trend publishes no per-credit price on its own site. The AWS listing's public 12-month dimension is **"TrendAI Flex (credits) … $1.00"** with private offers for custom terms ([TM-015](https://aws.amazon.com/marketplace/pp/prodview-u2in6sa3igl7c), marketplace, H), against $1.05 in a 2023 review ([TM-016](https://www.techradar.com/pro/trend-vision-one-review), marketplace, M). CDW's *list* of $299.25 for a 300-credit Pro seat corroborates ~$1/credit. Always-on PAYG Essentials ($0.007/h × 8,760 = $61.32/yr [calc], [TM-017](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-payg-pricing-info), marketplace, H) lands within 6% of 65 credits, so the $1 anchor is internally consistent.

| Rung (per endpoint/user/yr) | List (credits × $1) | Marketplace | Government | Reseller (CDW unless noted) | Street |
|---|---|---|---|---|---|
| EDR sensor | $20 | – | GSA Government EDR add-on $56.09 (251–500) / $32.24 (25,001+) ([GS-017b](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8trend%20micro%20vision%20one&db=0&searchType=0), government, H) | WFS EDR add-on renewal $28.99 ([TM-036](https://www.cdw.com/product/trend-micro-worry-free-services-endpoint-detection-and-response-add-on-su/5528842), M) | – |
| Core | **$45** ([TM-002](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-req-for-apps-services) + [TM-015](https://aws.amazon.com/marketplace/pp/prodview-u2in6sa3igl7c), estimate, H) | – | GSA $37.90 (251–500, −16%), $21.03 (10,001–25,000, −53%), $17.85 (25,001+, −60%) ([GS-017](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8trend%20micro%20vision%20one&db=0&searchType=0), government, H) | $29.99 possibly academic ([TM-027](https://m.cdw.com/product/trend-micro-vision-one-endpoint-security-core-subscription-license-1-de/7546422), L); TrustRadius reseller $26.99 ([TM-050](https://cipherssecurity.com/trend-micro-vision-one-pricing-2026/), L) | – |
| Essentials | **$65** | – | GSA $45.62 (1,001–2,000; −30% vs $65, −16% vs CDW list) ([GS-017a](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8trend%20micro%20vision%20one&db=0&searchType=0), H) | CDW list $54.01, advertised **$49.99** (501–1,000; −23% vs credit list) ([TM-025](https://www.cdw.com/product/trend-vision-one-ep-sec-ess/7530065), M); academic $23.99 (25,001+) ([TM-028](https://www.cdw.com/product/trend-micro-vision-one-endpoint-security-essentials-academic-25-001-de/7546370), L) | VendorBenchmark: Vision One closes at median 24% off list, 18% under $250k ([TM-048](https://vendorbenchmark.com/price-check/trend-micro), L) |
| Pro (servers) | **$300** | – | GSA $188.00 (5,001–10,000; −37%) ([GS-017a](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8trend%20micro%20vision%20one&db=0&searchType=0), H) | List $299.25 → **$264.99** (51–250, −12%) ([TM-022](https://www.cdw.com/product/trend-vision1-ep-sec-pro-51-250/7538769), M); renewal same ([TM-024](https://www.cdw.com/product/trend-micro-vision-one-endpoint-security-pro-subscription-license-renewal/7546221)); list $270.07 → **$238.99** (501–1,000, −20%) ([TM-023](https://www.cdw.com/product/trend-vision-one-endpt-sec-pro/7528222), M) | TrustRadius $178.99 ([TM-050](https://cipherssecurity.com/trend-micro-vision-one-pricing-2026/), L) |
| Worry-Free Services | no current list (AU shop gone) | – | – | $24.99 (2–25) ([TM-033](https://www.cdw.com/product/-/3967125), M) | India ₹950–1,500 (below) |
| WFS Advanced | AU list 2021–22 AU$102.45; Dec 2023–24 AU$93.56 ([TM-040](https://shop.trendmicro.com.au/smb/Default.asp), [TM-041](https://shop.trendmicro.com.au/smb/Default.asp), list, H) | – | – | $59.99 (5–25) → $49.99 (26–50) → $45.99 (51–250) → $41.99 (251–500) ([TM-029](https://www.cdw.com/product/trend-micro-worry-free-services-advanced-license-1-user/2136754)–[TM-032](https://www.cdw.com/product/trend-micro-worry-free-services-advanced-license-1-user/2136757), M), ~5% below CDW list | India "from ₹1,800" ([TM-055](https://itforsme.in/pricing/trend-micro-india), L) |
| Worry-Free XDR | – | Newegg renewal $64.99 (51 min) ([TM-066](https://www.cdwg.com/product/trend-micro-worry-free-xdr-subscription-license-1-year-1-user/5830730), M) | CDW-G $73.81 ([TM-066](https://www.cdwg.com/product/trend-micro-worry-free-xdr-subscription-license-1-year-1-user/5830730), M) | list $78.47 → **$73.99** (−5.7%) ([TM-034](https://www.cdw.com/product/trend-micro-worry-free-xdr-subscription-license-1-year-1-user/5830730), M) | – |
| MDR | Service One: not public; not on rate card ([GM-022](https://www.trendmicro.com/en_us/business/services/service-one.html), H) | – | G-Cloud 14 partner MXDR £29.17/user; "Trend Micro One" £10.50/licence ([TM-059](https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/752759446199709), L) | WF Managed XDR list $99.75 → **$93.99** ([TM-035](https://www.cdw.com/product/trend-wf-mgd-xdr-251-users/6603284), M); legacy Managed XDR for Users Advanced $37.99 (251–500) ([TM-037](https://cdw.com/product/trend-micro-managed-xdr-detection-and-response-for-users-advanced-subscri/6020230), M) | third-party +$18–32/endpoint ([GM-023](http://xdrcost.com/trend-micro-pricing), estimate, L) |

Government framework: Carahsoft DoD ESI BPA carries an "ESI Catalog Discount from GSA = 5.4%", final pricing "per Opportunity" ([TM-046](https://static.carahsoft.com/concrete/files/3517/8351/5704/Carahsoft_ESI_Reference_External_Guide_-_Trend_Micro.pdf), government, H); Texas DIR minimum is 5% ([GS-020](https://www.presidio.com/wp-content/uploads/2024/12/DIR-CPO-5532_Appendix_C_Pricing_Index.pdf), government, H). **Vendr medians conflict across rounds and are both thin:** $30,132/yr (range $10,171–50,394, n≈6) ([TM-047](https://www.vendr.com/marketplace/trend-micro), street, L) versus $43,277/yr with no deal count or savings shown ([GS-004](https://www.vendr.com/marketplace/trend-micro), marketplace, M); Vendr also estimates Apex One Advanced at $25–45, or $18–30 at 2,500+ ([GS-004a](https://www.vendr.com/marketplace/trend-micro), estimate, L). Neither is reliable enough to anchor a contract size. CDW's Pro list falling 10% between bands and the GSA Core curve (−16% to −60%) show Trend competes through steep volume tiers.

### History, 2020–2026

| Date | Event | Source |
|---|---|---|
| May–Jul 2020 | MSP model: monthly PAYG via LMP; US switch promo, XDR for Users $30–35/user | [TM-065](https://www.westconcomstor.com/content/dam/wcgcom/Global/CorpSite/pdfs/Trend-Micro-MSP-Programme-Datasheet.pdf), M; [TM-064](https://resources.trendmicro.com/rs/945-CXD-062/images/Customer_Facing_Trend_Micro_Exclusive_Switch_Offer_Flyer_200713US.pdf), L |
| 2021–22 | AU list: WFS AU$56.19, WFSA AU$102.45 | [TM-040](https://shop.trendmicro.com.au/smb/Default.asp), H |
| c.2023 | Vision One credits $1.05 on AWS; 28-credit trial; old rates EDR 20, Advanced Endpoint 45, Advanced SWP 235 | [TM-016](https://www.techradar.com/pro/trend-vision-one-review), M; [TM-050](https://cipherssecurity.com/trend-micro-vision-one-pricing-2026/), M |
| Dec 2023–Dec 2024 | AU list: WFS AU$59.00 (+5.0%), WFSA AU$93.56 (−8.7%) [calc] | [TM-041](https://shop.trendmicro.com.au/smb/Default.asp), H |
| May 2024 | Core/Essentials/Pro matrix published | [TM-051](https://success.trendmicro.com/ja-JP/solution/KA-0016193), H |
| Feb 2025 | Reuters: PE firms vie to take Trend private | [TM-054](https://www.thestar.com.my/tech/tech-news/2025/02/13/exclusive-buyout-firms-vie-for-cybersecurity-firm-trend-micro-sources-say), M |
| Sep 2025 | Credits "allocated, not consumed" | [TM-043](https://www.trendmicro.com/en_us/business/products/one-platform/credits.html), H |
| 31 Dec 2025 | Apex One SaaS end of sale | [TM-052](https://success.trendmicro.com/en-US/solution/KA-0004690), M |
| 5 Jan 2026 | Monthly drawdown; Flex the only licence; auto-conversion | [TM-011](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-drawdown-calculation), [TM-013](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-license-calculated-credits), H |
| 25 Feb 2026 | TrendAI Flex press launch | [TM-045](https://newsroom.trendmicro.com/2026-02-25-TrendAI-Flex-Delivers-Flexibility,-Scalability-and-Control-to-Streamline-Licensing), H |
| 23 Mar 2026 | TrendAI rebrand; AI App Security starts charging credits | [TM-061](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-req-for-apps-services), H |
| Dec 2026 | AU shop serves Vision One page with no prices; AWS credit $1.00 | [TM-042](https://shop.trendmicro.com.au/smb/Default.asp), [TM-015](https://aws.amazon.com/marketplace/pp/prodview-u2in6sa3igl7c), H |

The server rung stepped up: old Advanced SWP 235 → Pro 300 credits (+27.7%), or +17.6% against old SWP + EDR (255) [calc, L on old rates]; desktop Core held at 45. Q3 2026 results: company ARR $1.76B (+6%), **SaaS ARR $564M (+46%)**, NRR 119%, MSP platform ARR +155% ([TM-053](https://www.prnewswire.com/news-releases/trend-micro-reports-q3-2026-results-with-9-net-sales-growth-and-an-18-operating-margin-302938200.html), fact, H). Slides put Vision One ARR at ~$796M (+37%); the $796M vs $564M gap is a scope difference the sources do not reconcile. In Q2 2026 operating-income guidance was cut because "cloud-related costs, including AI token costs, have risen well above projections", with gross retention at 87%.

### Why ladder

**Why one universal credit currency?** (1) "One unified SKU and activation process simplifies procurement and quoting" ([TM-012](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-what-is-trendai-flex-faq)). (2) Faster procurement shortens time-to-deploy: Vodafone cites "quick product acquisition within one or two days" ([TM-045](https://newsroom.trendmicro.com/2026-02-25-TrendAI-Flex-Delivers-Flexibility,-Scalability-and-Control-to-Streamline-Licensing)). (3) Each module switched on is ARR without a sales cycle; NRR is 119% ([TM-053](https://www.prnewswire.com/news-releases/trend-micro-reports-q3-2026-results-with-9-net-sales-growth-and-an-18-operating-margin-302938200.html)) (causality is our inference). (4) With total ARR growing 6% and legacy gross retention at 87%, growth must come from cross-sell (our inference). (5) Driver: move the valuation from a legacy-AV multiple to a platform/ARR multiple while PE bidders circle ([TM-054](https://www.thestar.com.my/tech/tech-news/2025/02/13/exclusive-buyout-firms-vie-for-cybersecurity-firm-trend-micro-sources-say)) (our inference).

**Why switch from "allocated" to "drawn down monthly, expiring"?** (1) Trend: "designed for predictability and scaling, assisting with forecasting, budgeting, and margin planning" ([TM-011](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-drawdown-calculation)). (2) Allocated credits could sit unused; monthly drawdown measures real use (our inference from TM-043 vs TM-044). (3) New modules carry variable cost: AI token costs "risen well above projections". (4) One currency lets Trend reprice modules by editing a rate card, not re-papering contracts (our inference). (5) Driver: convert entitlements into consumption so gross margin tracks cost-to-serve, while keeping prepaid cash (our inference).

**Why let credits move between modules?** (1) "Shift resources across solutions instantly … without rigid licenses or sunk costs" ([TM-012](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-what-is-trendai-flex-faq)). (2) Customers move coverage across VMs, cloud and acquired estates ([TM-045](https://newsroom.trendmicro.com/2026-02-25-TrendAI-Flex-Delivers-Flexibility,-Scalability-and-Control-to-Streamline-Licensing)). (3) A module tried on existing credits is more likely adopted. (4) Adopted modules raise renewal switching costs (our inference). (5) Driver: land-and-expand, with expiry ensuring flexibility never becomes a carried-forward discount (our inference).

**Why keep Worry-Free per user?** (1) SMBs and MSPs price per user, and MSPs bill monthly by seat ([TM-065](https://www.westconcomstor.com/content/dam/wcgcom/Global/CorpSite/pdfs/Trend-Micro-MSP-Programme-Datasheet.pdf)). (2) SMBs cannot easily model credits; reviewers already complain. (3) The Worry-Free base is a large renewal pool. (4) The console is pushed to Vision One to upsell CREM and XDR ([TM-042](https://shop.trendmicro.com.au/smb/Default.asp)). (5) Driver: monetise the SMB tail through MSPs (MSP ARR +155%) without teaching SMBs credits (our inference).

**Why bundle managed XDR into SMB at only ~$20/user more?** (1) To differentiate from Defender in the SMB base (our inference). (2) Email-plus-endpoint correlation uses Trend's email strength. (3) A managed SKU converts a feature into an outcome for SOC-less firms ([TM-034](https://www.cdw.com/product/trend-micro-worry-free-xdr-subscription-license-1-year-1-user/5830730) vs [TM-035](https://www.cdw.com/product/trend-wf-mgd-xdr-251-users/6603284)). (4) MSP co-managed delivery spreads analyst cost (our inference). (5) Driver: lift ARPU per SMB seat from ~$25–60 to ~$74–94.

**Why is Companion AI not priced (yet)?** (1) It is absent from the rate card ([TM-001](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-req-for-apps-services)). (2) AI assistants are RFP table stakes (our inference). (3) Pre-release features "will not necessarily remain free after official release" ([TM-069](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-for-msp-pre-release-disclaimer), M), and token costs bite. (4) Usage-based credits map to token cost, as with AI App Security ([TM-061](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-req-for-apps-services)). (5) Driver: free Companion wins platform deals; volume-driven AI is monetised (our inference).

### Buyer trade-offs

Buyers gain one SKU, fast module trials, spike-tolerant billing, free inactive endpoints and in-term reallocation. A pharma reviewer runs 350+ desktops on Essentials and servers on Pro "to keep resource and credit overhead light" (AWS listing review, [TM-015](https://aws.amazon.com/marketplace/pp/prodview-u2in6sa3igl7c)). They lose carry-forward (credits expire), refundability, and simple budgeting: long-lived offline endpoints bill until deleted, and enabling recommendation scans silently moves a server to the 300-credit rate ([TM-009](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-allocation-swp), [TM-010](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-for-msp-credit-calculation-v1es)). The commonest complaint: "it's hard to know exactly which apps will use how many credits, nor if the price of credits remain the same" ([TM-016](https://www.techradar.com/pro/trend-vision-one-review), M); "the Endpoint Security Essentials tier appears with conflicting rates across Trend's own documents" ([TM-050](https://cipherssecurity.com/trend-micro-vision-one-pricing-2026/), M). Worked example: 500 employees on Essentials plus Email Pro need 500 × 65 + 500 × 105 = **85,000 credits ≈ $85k list**, ~$70k at 18% off [calc, estimate]. Buyers who know the AWS $1.00 dimension can anchor negotiation on it.

### India and SMB

Trend has **no INR list price**; India is "100% of our business" through partners. Street INR prices: WFS ₹1,000–1,500 and WFSA ₹1,500–2,000, ~5 device minimum ([TM-056](https://cloudfysystems.com/blog/trend-micro-pricing-india-2026), reseller, L); WFS 1-yr ₹950 ([TM-057](https://m.indiamart.com/syslivenetwork/photos.html), street, L); WFSA "from ₹1,800", Apex One ₹1,200–2,000, 10% off from 25 endpoints, 15–20% for multi-year, 18% GST extra ([TM-055](https://itforsme.in/pricing/trend-micro-india), reseller, L). At an assumed ₹88/USD, Essentials list (65 credits) ≈ ₹5,720 and US CDW WFSA ($45.99) ≈ ₹4,047, so Indian WFSA street sits ~55–65% below US street [calc]. GeM/PSU tenders confirm Apex One installed bases (ECGC 750 + 50 renewals, Jan 2024; ECIL Apex One + DLP+, Oct 2025) but publish no unit prices ([TM-058](https://main.ecgc.in/wp-content/themes/pcwebecgc/images/pcECGPagePDF/Tenders/Endpoint%20Solution-%20Tender%20antivirus.pdf), government, M). Vision One is hosted in Mumbai (AWS since 18 June 2026) and India Vision One ARR grew 66%, so Trend can bid India-resident platform deals; its real SMB price anchor in India is ₹1,000–2,000 Worry-Free street, not US list.

---

## Palo Alto Networks Cortex: $40/$70 endpoints, monetised through meters and multipliers

### Inventory and naming

Palo Alto has no public price page. The best evidence is two UK G-Cloud catalogue files that reproduce PANW's **USD list** (G-Cloud 14, 30 Apr 2024, PA-001 to PA-022; G-Cloud 15, 22 Jan 2026, PA-023 to PA-033). We read the "USD List Price" column as **annual per unit**, because the monthly Forensics SKU shows "120.00 ($10 per month)" ([PA-010](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf), government, H); some secondary sites read $70 as monthly, which we reject. The lineage runs Traps (to 2019) → **Cortex XDR Prevent / Pro** (2019; "the Traps agent is now the Cortex XDR agent in 7.0", [PA-059](https://live.paloaltonetworks.com/t5/blogs/cortex-xdr-features-introduced-in-december-2019/ba-p/302231), H) → Pro per TB, later **Pro per GB/day** → **XSIAM** (2022, re-tiered by 2026) → **Cortex Cloud** (13 Feb 2025, Prisma Cloud plus CDR, [PA-055](https://www.paloaltonetworks.com/company/press/2025/palo-alto-networks-introduces-cortex-cloud--the-future-of-real-time-cloud-security), H) → **Cortex AgentiX** (Oct 2025, [PA-058](https://www.paloaltonetworks.com/company/press/2025/palo-alto-networks-unveils-cortex-agentix-to-build--deploy-and-govern-the-agentic-workforce-of-the-future), M) → **Cortex XDR ONE** = "everything in Cortex XDR Pro plus Agentic Endpoint Security (AES)" and standalone AES SKU `PAN-CORTEX-AES` that "can be purchased with Flex Credits" ([PA-043](https://cortex-docs.paloaltonetworks.com/r/Cortex-XDR/Cortex-XDR-5.x-Documentation/Cortex-XDR-license-plan), fact, H), launched with XDR 6.0 on 19 Oct 2026 alongside a "Targeted Sensor" that runs selected modules beside third-party EDR ([PA-056](https://www.paloaltonetworks.com/blog/security-operations/cortex-xdr-6-0/), H). SKU grammar: "ADV" = Pro, "-CLOUD" = cloud workload, "U42" = managed service. G-Cloud 14 SKUs include PAN-XDR-PRVT, -ADV-EP, -ADV-EP-CLOUD, -PRO-GB, add-ons (HOST-INST, ITDR, FRNS, XTH, COMP-UNT, retention, FRWRD), XSIAM BASE-ENT/ENT-PLUS/BASE-GB, MSSP and PAN-UNIT42-XMDR. G-Cloud 15 adds PAN-XSIAM-BASE-SIEM, BASE-ENT-PREMIUM (replacing ENT-PLUS), Cortex Cloud posture/AppSec, email, Exposure Management, multi-tenant, and Unit 42 MDR SKUs. A US Government Pro variant lists at $79 vs $70 ([PA-036](https://itprice.com/paloalto/pan-xdr-adv-ep-usg.html), list, M). None of the 2025–26 acquisitions (CyberArk, Chronosphere, Koi, Console, Applied Compute) appears yet as a Cortex endpoint SKU.

### Contents matrix

| Capability | Prevent | Pro EP / EP Cloud | Pro per GB | XSIAM NG SIEM | XSIAM Enterprise | XSIAM Premium | XDR ONE |
|---|---|---|---|---|---|---|---|
| NGAV, exploit, device ctl, host FW, disk encryption | ✓ | ✓ | n/a | add-on | ✓ (1 EP/employee) | ✓ | ✓ |
| EDR, analytics, 3rd-party alerts | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 3rd-party logs, NTA | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ? |
| Host Insights / XTH | ✗ | +$10 / +$20 | n/a | add-on | incl. | incl. | ? |
| Forensics / ITDR | ✗ | +$50 / +$40 | add-on | add-on | add-on | add-on | ? |
| Cloud posture/runtime | ✗ | EP Cloud 2026 = full CNAPP | ✗ | add-on | add-on | incl. | ? |
| TIM, ASM | ✗ | ✗ | ✗ | add-on | add-on | incl. | ✗ |
| Agentic Endpoint Security | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ |
| Retention | alerts 30d (2024) → 180d (2026) | 30d data, 180d alerts | 30d / 180d | per-dataset add-on | same | +30d hot | ? |
| MDR | no (needs Pro) | Unit 42 MDR (quote) | MDR | MXSIAM | MDR $160/EP | same | incl. Managed AES |

Sources: [PA-039](https://cortex-docs.paloaltonetworks.com/r/Cortex-XDR/Cortex-XDR-3.x-Documentation/Understand-Cortex-XDR-license-plans), [PA-043](https://cortex-docs.paloaltonetworks.com/r/Cortex-XDR/Cortex-XDR-5.x-Documentation/Cortex-XDR-license-plan), [PA-045](https://cortex-docs.paloaltonetworks.com/r/Cortex-XSIAM/Cortex-XSIAM-3.x-Documentation/Cortex-XSIAM-product-licenses) (fact, H); G-Cloud SKUs [PA-001](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf)–[PA-029](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf) (government, H); [PA-057](https://www.paloaltonetworks.com/blog/2026/10/reinventing-endpoint-security-with-cortex-xdr-one.md/) (fact, H). Prevent holds back the whole investigation layer; the Pro step is +$30 (+75%). The XMDR SKU includes XTH ([PA-015](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf)).

### Licensing mechanics

Three meters share one platform: per endpoint or workload per year (XDR, Cloud), per GB/day of ingestion per year (XDR Pro per GB, XSIAM base) and per employee (XSIAM tiers). Pro EP covers physical machines and on-prem VMs; EP Cloud covers cloud VMs and "any containerised workload, even on-premises" ([PA-043](https://cortex-docs.paloaltonetworks.com/r/Cortex-XDR/Cortex-XDR-5.x-Documentation/Cortex-XDR-license-plan), H). Non-persistent VDI licences return "Immediately after log-off", others after 90 minutes; standard devices after 30 days. **Overage is enforced, not billed**: a "small grace period", enforcement "after 14 days", and "Once Pro per Endpoint and Cloud per Host licenses are used up, Cortex XDR falls back to a Cortex XDR Prevent policy" ([PA-044](https://cortex-docs.paloaltonetworks.com/cortex-xdr/learn-about-cortex-xdr/cortex-xdr-license-plan/license-allocation), fact, H). Minimums: retention language "on a minimum of 200 endpoints" ([PA-063](https://cortex-docs.paloaltonetworks.com/r/Cortex-XDR/Cortex-XDR-3.x-Documentation/Understand-Cortex-XDR-license-plans), M); compute units minimum 50 ([PA-064](https://cortex-docs.paloaltonetworks.com/r/Cortex-XDR/Cortex-XDR-3.x-Documentation/Understand-Cortex-XDR-license-plans), H); XSIAM ingestion minimum 100 GB/day; Cloud Runtime with Premium minimum 200 workloads ([PA-045](https://cortex-docs.paloaltonetworks.com/r/Cortex-XSIAM/Cortex-XSIAM-3.x-Documentation/Cortex-XSIAM-product-licenses), H). Retention add-ons are priced per extra 30-day block (endpoint cold $2, hot $7.50; with XTH $4/$15; non-endpoint $8/$30 per daily GB) ([PA-012](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf), H); we read "Price per Endpoint & per month" as per block on an annual subscription, because the literal monthly reading (90 days hot = $180/yr) exceeds the licence 2.5× (our inference, M). Forwarding endpoint data to an external SIEM costs $10/endpoint/yr ($20 with XTH) or $40 per GB/day ([PA-014](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf), H). Flex Credits appear only for AES; Cloud NGFW credits list at $94.61 per credit. MSSP fees were published in 2026: XDR MSSP parent $25,000, XSIAM MSSP parent $125,000 (includes one child), child tenants $25,000 ([PA-033](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf), H). Term options, multi-year SKUs and true-up are not public; the KHIPU reseller holds prices for the framework "subject to … manufacturer price list updates" ([PA-034](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/706651/774452686620693-pricing-document-2026-01-27-1338.pdf), H).

```mermaid
flowchart TB
  subgraph PLATFORM["Cortex platform (one agent, one data lake, compute units)"]
    direction TB
    subgraph XDR["Cortex XDR (endpoint-led)"]
      PRV["XDR Prevent PAN-XDR-PRVT $40/EP/yr<br/>NGAV, exploit, device ctl, host FW, disk enc<br/>alerts 30d (2024) -> 180d (2026)"]
      PRO["XDR Pro per Endpoint PAN-XDR-ADV-EP $70/EP/yr<br/>+EDR, analytics, 30d data, 180d alerts"]
      CLD["XDR Pro EP Cloud<br/>$195/host (2024) -> $400/workload incl. CNAPP (2026)"]
      GB["XDR Pro per GB $400 per GB/day/yr<br/>(was per TB $11,000)"]
      ONE["XDR ONE (Oct 2026) = Pro + Agentic Endpoint Security<br/>price not public; AES buyable with Flex Credits"]
      PRV --> PRO --> ONE
      PRO -.same tenant.- GB
    end
    subgraph ADD["Per-endpoint add-ons"]
      A1["XTH $20 · Host Insights $10 · Forensics $50 · ITDR $40"]
      A2["Retention per +30d: cold $2 / hot $7.50 per EP"]
      A3["Forwarding $10-20/EP; $40/GB-day"]
      A4["Compute units $150 (min 50)"]
    end
    subgraph XSIAM["Cortex XSIAM (per employee + GB/day)"]
      S1["NG SIEM $60/employee, no endpoints (2026)"]
      S2["Enterprise $100/employee: 3 EP (2024) -> 1 EP (2026)"]
      S3["Premium $140: 1 EP + TIM + ASM + 30d hot"]
      S4["Ingestion $400 per GB/day/yr; min 100 GB/day"]
    end
    subgraph CC["Cortex Cloud (Feb 2025)"]
      C1["Posture $200/workload · Runtime $400/workload · AppSec $500/developer"]
    end
    AGX["AgentiX: compute units; free quota; no list price"]
  end
  subgraph SVC["Unit 42 managed services"]
    M1["MDR on XDR Pro: quote"]
    M2["MDR on XSIAM EP: $160/EP/yr = $70 x 228%"]
    M3["Managed XSIAM: MDR + MTH + SOC engineering, quote"]
  end
  PRO --> M1
  S2 --> M2
  XSIAM --> M3
  MSSP["MSSP: XDR parent $25k; XSIAM parent $125k; child $25k"]
  PLATFORM --- MSSP
```

### Price evidence ladder

| Item | List (G-Cloud price file) | Marketplace | Government | Reseller | Street |
|---|---|---|---|---|---|
| XDR Prevent | **$40** 2024 and 2026 ([PA-001](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf), [PA-023](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf), government-list, H) | AWS: no public table ([PA-070](https://aws.amazon.com/marketplace/pp/prodview-jkpmmr5q4zpyw), L) | GSA $37.68 (−5.8%) ([GS-016](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8cortex%20xdr&db=0&searchType=0), government, H) | CDW.ca $186.99, currency/term unknown ([PA-037](https://www.cdw.ca/product/cortex-xdr-prevent-license-1-endpoint/5866100), L) | $48–72 ([PA-040](https://cipherssecurity.com/cortex-xdr-pricing-2026-palo-alto-cost-per/), L) |
| XDR Pro EP | **$70** both years ([PA-002](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf), [PA-024](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf), H); itprice $70 ([PA-035](https://itprice.com/paloalto/pan-xdr-adv-ep.html), list, M); USG $79 | – | GSA $65.94 (−5.8%) ([GS-016](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8cortex%20xdr&db=0&searchType=0), H); Texas DIR minimum 28% (Insight products) / 12% SaaS (Presidio) ([GI-008](https://www.insight.com/content/dam/insight/en_US/pdfs/ips/Texas-Docs/DIR-CPO-4877AppendixCPricingIndex.pdf), [GI-011](https://www.presidio.com/wp-content/uploads/2023/07/DIR-CPO-4859_Appendix_C_Pricing_Index_per_Amendment_1.pdf), government, H) | KHIPU G-Cloud quote **£49.31** (≈ −5 to −10% at an assumed 1.26–1.34 USD/GBP) ([PA-034](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/706651/774452686620693-pricing-document-2026-01-27-1338.pdf), reseller, H); CDW US "Request Pricing" ([GS-008](https://www.cdw.com/search/?key=cortex%20xdr), H); CDW.ca $537.99 (?) ([PA-038](https://www.cdw.ca/product/cortex-xdr-pro-license-1-endpoint/5911920), L) | $81–120 ([PA-040](https://cipherssecurity.com/cortex-xdr-pricing-2026-palo-alto-cost-per/), L); CostBench $6.75/mo = $81/yr ([PA-061](https://www.costbench.com/software/endpoint-security/cortex-xdr/), L); Vendr estimate $40–100 ([GS-003a](https://www.vendr.com/marketplace/palo-alto-networks), L); PeerSpot "$55–90 per endpoint per month" ([PA-062](https://www.peerspot.com/questions/what-is-your-experience-regarding-pricing-and-costs-for-cortex-xdr-by-palo-alto-networks), L, implausible) |
| Pro EP Cloud | $195/host (2024) → **$400/workload incl. CNAPP** (2026) ([PA-003](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf), [PA-025](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf), H) | – | – | – | – |
| Pro per GB/day | $400 ([PA-006](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf), H); legacy per TB $11,000 / $9,000 without Data Lake ([PA-004](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf), [PA-005](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf), H) | – | – | KHIPU £290.99 ([PA-034](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/706651/774452686620693-pricing-document-2026-01-27-1338.pdf), H) | – |
| Add-ons | XTH $20, Host Insights $10, Forensics $50, ITDR $40, CU $150 ([PA-008](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf)–[PA-013](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf), H) | – | GSA Host Insights $9.42 (−5.8%) ([GS-016](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8cortex%20xdr&db=0&searchType=0), H) | KHIPU XTH £12.90–14.09 | – |
| XSIAM | Enterprise $100/employee, Premium $140, NG SIEM $60, ingestion $400 per GB/day ([PA-026](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf)–[PA-028](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf), [PA-018](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf), H) | – | – | – | XSIAM avg ARR ~$1M/customer ([XV-023](https://www.nasdaq.com/articles/cortex-xsiam-emerging-core-growth-engine-panw), M) |
| Unit 42 MDR | **$160/EP on XSIAM** ("EP × vol disc × $70 × 228%") ([PA-029](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf), H); on XDR: "PER PANW QUOTE" ([PA-030](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf), H) | – | – | – | – |
| Cortex Cloud / Xpanse / XSOAR | Posture $200, Runtime $400 per workload, AppSec $500/dev; Xpanse Expander $60k + $7/asset; XSOAR $250k full / $125k starter ([PA-031](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf), [PA-021](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf), [PA-022](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf), H) | | | | |

**Vendr medians for all PANW products conflict across rounds:** $41,045 with 14.39% average savings ([PA-060](https://vendr.com/marketplace/palo-alto-networks), street, M) versus **$47,025 from 143 purchases, 14.39% savings** ([GS-003](https://www.vendr.com/marketplace/palo-alto-networks), marketplace, M); the identical savings figure suggests a refreshed median on a grown sample. CostBench's Cortex XDR median is $46k on n=7 ([PA-061](https://www.costbench.com/software/endpoint-security/cortex-xdr/), L). Palo Alto holds price: GSA takes a uniform 5.8% off list, and the one real UK quote sits 5–10% under. Street "benchmarks" above $70 probably bundle support, retention or XTH and are rated L.

### History, 2020–2026

| Date | Event | Source |
|---|---|---|
| Mar–Dec 2019 | Cortex XDR GA; Traps agent becomes Cortex XDR agent | [PA-059](https://live.paloaltonetworks.com/t5/blogs/cortex-xdr-features-introduced-in-december-2019/ba-p/302231), H |
| 2021 | Cortex XMDR partner specialisation | [PA-071](https://www.paloaltonetworks.com/company/press/2021/palo-alto-networks-launches-cortex-extended-managed-detection-and-response--xmdr--partner-specialization.md), M |
| 20 Feb 2024 | FY24 billings guide cut from $10.7–10.8B to $10.1–10.2B to fund "accelerated platformization"; stock −28% | [PA-048](https://www.paloaltonetworks.com/company/press/2024/palo-alto-networks-reports-fiscal-second-quarter-2024-financial-results), M; [XV-022](https://www.cybersecuritydive.com/news/palo-alto-networks-share-drops-free-incentives/708080/), H |
| 21 Feb 2024 | Cortex platform offer: "no-cost period of Cortex XDR … until existing legacy contracts expire" plus no-cost migration services | [PA-046](https://www.paloaltonetworks.com/company/press/2024/palo-alto-networks-enables-customers-to-break-free-from-legacy-solutions-with-cortex-platform-offer-for-endpoint-security), H |
| 30 Apr 2024 | G-Cloud 14: Prevent $40 (30d alerts), Pro $70, XSIAM Enterprise $100 with 3 EPs | [PA-001](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf)–[PA-022](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf), H |
| Feb 2025 | Cortex Cloud announced | [PA-055](https://www.paloaltonetworks.com/company/press/2025/palo-alto-networks-introduces-cortex-cloud--the-future-of-real-time-cloud-security), H |
| Oct 2025 | AgentiX launched | [PA-058](https://www.paloaltonetworks.com/company/press/2025/palo-alto-networks-unveils-cortex-agentix-to-build--deploy-and-govern-the-agentic-workforce-of-the-future), M |
| 22 Jan 2026 | G-Cloud 15: Prevent alerts 180d at $40; XSIAM re-tiered (NG SIEM $60, Enterprise 1 EP, Premium $140); EP Cloud $400 with CNAPP; MSSP fees | [PA-023](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf)–[PA-033](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf), H |
| 1 Sep 2026 | Q4 FY26: NGS ARR $9.10B (+63%); XSIAM ARR >$700M, >1,000 customers | [PA-052](https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-reports-fiscal-fourth-quarter-and-fiscal-year-2026-financial-results), H/M |
| 19 Oct 2026 | XDR 6.0 / XDR ONE; Unit 42 MDR adds Managed AES | [PA-056](https://www.paloaltonetworks.com/blog/security-operations/cortex-xdr-6-0/), [PA-057](https://www.paloaltonetworks.com/blog/2026/10/reinventing-endpoint-security-with-cortex-xdr-one.md/), H |
| 18 Nov 2026 | Q1 FY27: XSIAM ARR ~$800M; ~170 net new platformizations; "Platformized customers now represent 2/3 of our next-generation security ARR" | [PA-053](https://www.fool.com/earnings/call-transcripts/2026/11/19/palo-alto-panw-q1-2027-earnings-call-transcript/), H |

Pre-2024 list prices are not retrievable (G-Cloud 13 file returned an XML error). The flat $40/$70 hides two moves: Prevent got 6× the alert retention for free, while XSIAM Enterprise cut bundled endpoints from 3 to 1 per employee at the same $100, a hidden increase of up to 2 × $70 = $140 per employee for endpoint-dense firms [calc].

### Why ladder

**Why per GB/day pricing alongside per endpoint?** (1) Firewall, cloud and identity logs have no endpoint; Pro per GB "ingests numerous data sources" ([PA-039](https://cortex-docs.paloaltonetworks.com/r/Cortex-XDR/Cortex-XDR-3.x-Documentation/Understand-Cortex-XDR-license-plans)). (2) Ingestion is the SIEM incumbent's metric, so PANW can price against SIEM budgets (our inference). (3) Identical $400/GB-day in XDR and XSIAM lets customers migrate without re-metering ([PA-006](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf), [PA-018](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf)). (4) XSIAM is the fastest-growing product at ~$800M ARR ([PA-053](https://www.fool.com/earnings/call-transcripts/2026/11/19/palo-alto-panw-q1-2027-earnings-call-transcript/)). (5) Driver: platformized customers are two-thirds of NGS ARR; data gravity raises switching cost (our inference).

**Why split Prevent $40 and Pro $70?** (1) To enter AV-replacement deals cheaply. (2) EDR telemetry carries storage and compute cost (Pro includes 30-day data). (3) Raising Prevent's alert retention to 180 days at the same price makes it a credible on-ramp (our inference). (4) Over-licence installs fall back to Prevent policy ([PA-044](https://cortex-docs.paloaltonetworks.com/cortex-xdr/learn-about-cortex-xdr/cortex-xdr-license-plan/license-allocation)), so every Prevent seat is a ready Pro target. (5) Driver: a +75% upsell with no redeployment (our inference).

**Why bundle endpoints into per-employee XSIAM, then cut 3 EP to 1?** (1) Per-employee gives the CISO one predictable number ([PA-016](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf)). (2) It makes the Cortex agent the default inside every SIEM replacement (our inference). (3) Three endpoints per employee over-gave value; re-pricing extras at $70 lifts revenue (our inference). (4) A no-endpoint $60 NG SIEM tier wins SIEM deals where another EDR stays, paired with the Targeted Sensor "alongside third-party EDRs" ([PA-056](https://www.paloaltonetworks.com/blog/security-operations/cortex-xdr-6-0/)). (5) Driver: land in the SOC data layer first, convert the agent later.

**Why free-switch incentives in 2024 rather than discounts?** (1) To beat incumbent contract lock-in ([PA-046](https://www.paloaltonetworks.com/company/press/2024/palo-alto-networks-enables-customers-to-break-free-from-legacy-solutions-with-cortex-platform-offer-for-endpoint-security)). (2) Customers showed "spending fatigue" ([PA-047](https://www.sdxcentral.com/articles/news/palo-alto-networks-offer-no-cost-platform-trial-to-move-customers-from-legacy-products/2024/02/), M). (3) Consolidated customers are worth more: NRR above 120%, two-thirds of ARR. (4) A free period keeps the $70 list as the renewal anchor, where a discount would reset it (our inference). (5) The anchor matters because MDR is computed as a percentage of the $70 list ([PA-029](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf)) (our inference).

**Why price MDR at 228% of the endpoint licence?** (1) SOC-less buyers need 24/7 monitoring and response. (2) A multiplier scales automatically with fleet size and licence discount. (3) Including XTH removes a $20 objection ([PA-015](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf)). (4) Managed AES attaches services to the new AI-agent risk (our inference). (5) Driver: services make the agent sticky and lift revenue per endpoint ~3.3× [calc: (70 + 160) / 70].

### Buyer trade-offs

Buyers gain consolidation, the free overlap period, enforcement-by-fallback rather than surprise overage bills, and flat core list prices. Their cost hides in meters: the XSIAM ingestion floor (100 GB/day = $40k list), retention blocks, compute units for queries and AI, and a forwarding fee that works as an exit tax on keeping a third-party SIEM (1,000 endpoints × $10 = $10k/yr [calc]). Secondary sources claim first-year TCO runs "40–60% above the base license fee" ([PA-040](https://cipherssecurity.com/cortex-xdr-pricing-2026-palo-alto-cost-per/), L) and renewals rise 15–20% ([PA-061](https://www.costbench.com/software/endpoint-security/cortex-xdr/), L).

### India and SMB

No INR price, GeM catalogue entry or Indian tender award naming Cortex was found; GeM EDR tenders (StockHolding, CSIR-NAL, NECTAR) are vendor-neutral with Make-in-India local-content preferences ([PA-066](https://corporate.stockholding.com/assets/pdf/tender/RFP_for_Endpoint_Detection_and_Response_(EDR)_solution_for_StockHolding_-_F.pdf), fact, M). Indian partners offer "formal INR quotations" on request ([PA-067](https://cloudfysystems.com/blog/palo-alto-reseller-partner-india), L). The 200-endpoint retention language, 50-CU minimum, 100 GB/day XSIAM floor, $25k MSSP parent and KHIPU's sizing that starts at "Small / 1000 Users" make Cortex structurally an enterprise product; the SMB route is an MSSP amortising a parent tenant.

---

## Microsoft Defender: per-user security priced to look free inside suites

### Inventory and naming

Microsoft sells endpoint security four ways: per-user endpoint SKUs (**Defender for Business**, **MDE Plan 1**, **MDE Plan 2**); suites that contain them (**Microsoft 365 Business Premium**, **M365 E3/E5/E7**, and the **Defender Suite**, the 2025 rename of "M365 E5 Security"); Azure meters (**Defender for Servers**, **Sentinel**, **Security Copilot**); and a managed service, the **Defender Experts Suite** (1 Jan 2026). The renames widen scope each time: Defender ATP → **Defender for Endpoint** (Sep 2020, [MS-057](https://www.microsoft.com/en-us/security/blog/2020/09/22/microsoft-unified-siem-xdr-modernize-security-operations/), H); MDE P1 created and put into E3 (Aug 2021, [MS-056](https://techcommunity.microsoft.com/blog/microsoftdefenderatpblog/introducing-microsoft-defender-for-endpoint-plan-1/2636641), H); Defender for Business on sale at $3 by May 2022 ([MS-034](http://web.archive.org/web/20220502195529/https://www.microsoft.com/en-us/security/business/endpoint-security/microsoft-defender-business), list, H); Microsoft 365 Defender → **Defender XDR** (Nov 2023, [MS-053](https://techcommunity.microsoft.com/t5/microsoft-defender-xdr-blog/ignite-news-xdr-in-an-era-of-end-user-to-cloud-cyberattacks-and/ba-p/3982002), H); E5 Security → Defender Suite plus **Defender Suite for Business Premium** at $10 (2025, [MS-048](https://techcommunity.microsoft.com/t5/microsoft-security-community/introducing-new-security-and-compliance-add-ons-for-microsoft/ba-p/4449297), list, H); E7 "Frontier Suite" at $99, GA 1 May 2026 ([MS-051](https://www.theregister.com/2026/03/09/microsoft_adds_a_premium_tier/), list, M). "Microsoft Defender XDR is not a standalone offering" ([MS-012d](https://www.microsoft.com/en-us/security/microsoft-defender-pricing), fact, H). MDE P1/P2 and the MDE Server SKU have no microsoft.com price card (six Wayback snapshots 2022–2026 show none); they appear only in partner/CSP lists, for example P2 SKU CFQ7TTC0LGV0-1-P1Y at $5.20 ([MS-050](https://secureframe.com/marketplace/microsoft/microsoft-defender-for-endpoint-p2/commercial), reseller, M), frontline MDE F1 $2 / F2 $3.50 ([MS-049](https://o365hq.com/blog/defender-for-business-vs-defender-for-endpoint-plan-1-vs-plan-2-which-one-for-your-size), reseller, M), and GCC/GCC High government SKUs.

### Contents matrix

| Capability | DfB ($3) | MDE P1 ($3) | MDE P2 ($5.20) |
|---|---|---|---|
| Next-gen protection, ASR, APIs, central mgmt, multitenant/Lighthouse | ✓ | ✓ | ✓ |
| EDR | ✓ "optimized" | ✗ | ✓ |
| Automated investigation, attack disruption, core vulnerability mgmt, threat analytics | ✓ | ✗ | ✓ |
| 30-day advanced hunting, 6-month retention, Threat Experts | ✗ | ✗ | ✓ |
| Simplified firewall/AV config | ✓ | ✗ | ✗ |
| Servers | extra licence | extra licence | extra licence |

Source: [MS-043](https://learn.microsoft.com/en-us/defender-business/mdb-overview) (fact, H, updated 5 Dec 2026). Defender for Business cannot create custom ASR rules (needs Intune), allows one web-filtering policy per tenant, and cannot be mixed with P2 ([MS-042](https://learn.microsoft.com/en-us/defender-business/mdb-faq), H). Premium Defender Vulnerability Management is a $2 add-on ([MS-012b](https://www.microsoft.com/en-us/security/microsoft-defender-pricing), list, H). Attack disruption scales with workloads owned: "The more solutions an organization has deployed, the more disruption scenarios are unlocked" ([MS-012f](https://www.microsoft.com/en-us/security/microsoft-defender-pricing), H). Cheapest EDR: Defender for Business at $3 (≤300 users); above 300, MDE P2 or the $12 Defender Suite on E3. Cheapest Microsoft-run MDR: the Defender Experts Suite, which needs **1,500 seats** "maintained through the term" plus E5/E7 or the Defender Suite ([MS-039](https://www.microsoft.com/licensing/terms/en-US/productoffering/MicrosoftDefenderExperts/EES), [MS-039a](https://www.microsoft.com/licensing/terms/en-US/productoffering/MicrosoftDefenderExperts/EES), fact, H). Below that, Microsoft MDR is partner-delivered.

### Licensing mechanics

MDE licenses "up to 5 devices per user license. This does not include servers" ([MS-012c](https://www.microsoft.com/en-us/security/microsoft-defender-pricing), H); E3/E5 Intune covers up to 15 enrolled devices ([MS-020a](https://www.microsoft.com/en-us/security/pricing/enterprise/featured-security-products), H). Defender for Business and Business Premium are capped at **300 users** with no device minimum ([MS-002b](https://www.microsoft.com/en-us/security/business/endpoint-security/microsoft-defender-business), H). The no-mixing rule means a tenant with DfB and P2 "defaults to the Defender for Business experience", so getting P2 means licensing every user ([MS-042a](https://learn.microsoft.com/en-us/defender-business/mdb-faq), H). Annual subscriptions auto-renew; monthly billing of an annual term is **+5%** since April 2025 ([MS-052](https://www.theregister.com/2024/11/14/microsoft_365_copilot_monthly/), M) and monthly terms are reported at ~+20% ([MS-058](https://medhacloud.com/tools/m365-license-comparison/plans/defender-endpoint-p2-addon), L). From **1 November 2025**, EA/MPSA online-services pricing "will align with the pricing published on Microsoft.com", removing volume levels B–D (worth ~6–12%) at renewal; US Government and Education lists are excluded ([MS-041](https://www.microsoft.com/licensing/news/online-services-pricing-consistency-update), H; [MS-055](https://www.theregister.com/2025/08/15/microsoft_swats_volume_discounts_for/), M). Servers bill per server-hour on Azure (Defender for Servers P1 $0.00672/h). Security Copilot charges per provisioned SCU-hour (minimum 1) plus capped overage ([MS-023](https://www.microsoft.com/en-us/security/pricing/microsoft-security-copilot), H). Sentinel commitment tiers carry a 31-day minimum.

```
                MICROSOFT ENDPOINT-SECURITY LADDER (USD list, per user/month, annual)
 SMB (<=300 users)                                  ENTERPRISE (any size)
 ---------------------------------------------      ----------------------------------------------------
 Defender for Business standalone  $3               Defender for Endpoint P1  $3 (partner/CSP list)
   = MDE P1 + EDR + AIR + core TVM + disruption       = NGAV + ASR + device control; in M365 E3 ($39)
   + DfB servers add-on $3/server (<=60)            Defender for Endpoint P2  $5.20 (partner/CSP list)
 Microsoft 365 Business Premium   $22                 = P1 + EDR + AIR + hunting + 180-day retention
   = DfB + Intune P1 + Entra P1 + MDO P1 + Purview    In M365 E5 ($60) / Defender Suite ($12 on E3)
 + Defender Suite for BP          +$10              Defender Suite (ex-"M365 E5 Security") $12
   = MDE P2, MDO P2, MDI, MDCA, Entra P2              = MDE P2 + MDO P2 + MDI + MDCA + Entra ID P2
 + Purview Suite for BP +$10 | both +$15            Microsoft 365 E5 $60 (no-Teams $51.45)
                                                      + Security Copilot 400 SCU per 1,000 users/month
                                                    Microsoft 365 E7 $99 = E5 + M365 Copilot + Agent 365
 ------------------------- ADD-ONS / CONSUMPTION (any customer) ---------------------------------------
 Defender Vulnerability Mgmt add-on $2 (needs MDE P2/E5/DfB)
 Defender for Servers (Azure): P1 $0.00672/h = $4.91/mo; P2 $0.02/h = $14.60/mo; MDE Server $5.20
 Sentinel: $4.30/GB PAYG; 100 GB/day tier $296/day; Defender XDR data meter = $0
 Security Copilot: $4/provisioned SCU-hour (min 1) + $6 overage / PAYG SCU
 Defender Experts Suite P1/P2 (MDR + IR + designated engineering): per user, NOT public, min 1,500 seats
 Defender XDR: NOT sold standalone; unlocked by owning several Defender workloads
```

### Price evidence ladder

| SKU | List | Marketplace / Azure | Government | Reseller | Street |
|---|---|---|---|---|---|
| Defender for Business | **$3.00/user/mo** = $36/yr, unchanged since 2022 ([MS-002](https://www.microsoft.com/en-us/security/business/endpoint-security/microsoft-defender-business), list, H; [MS-034](http://web.archive.org/web/20220502195529/https://www.microsoft.com/en-us/security/business/endpoint-security/microsoft-defender-business), [MS-035](http://web.archive.org/web/20251229122426/https://www.microsoft.com/en-us/security/business/endpoint-security/microsoft-defender-business)) | – | G-Cloud 15 Quadris **£27.60/yr** or £2.76/mo ([GI-013](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/719953/200118919256409-pricing-document-2026-01-21-1449.pdf), government, H); CSP "not to exceed" £36.30/£3.45 ([GI-014](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92245/994159933326165-pricing-document-2026-01-29-1438.pdf), government, M) | – | India ₹250/user/mo + GST ([MS-036](https://www.microsoft.com/en-in/security/pricing/small-medium-business), list, H) |
| MDE P1 | $3.00 (partner list) ([MS-049](https://o365hq.com/blog/defender-for-business-vs-defender-for-endpoint-plan-1-vs-plan-2-which-one-for-your-size), M) | – | GSA CSP annual $35.18/yr (−2.3%) ([GS-018](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8defender%20for%20endpoint&db=0&searchType=0), government, H); G-Cloud CSP £36.30 ([GI-014](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92245/994159933326165-pricing-document-2026-01-29-1438.pdf), M) | – | – |
| MDE P2 | $5.20 = $62.40/yr ([MS-049](https://o365hq.com/blog/defender-for-business-vs-defender-for-endpoint-plan-1-vs-plan-2-which-one-for-your-size), [MS-050](https://secureframe.com/marketplace/microsoft/microsoft-defender-for-endpoint-p2/commercial), reseller, M) | – | GSA $60.99/yr (−2.3%), Server $61.61 ([GS-018](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8defender%20for%20endpoint&db=0&searchType=0), H); GCC/GCCH/DoD EA $4.64–6.15/mo (H); GCC MSRP $6.30 ([MS-054](https://secureframe.com/marketplace/microsoft/defender-endpoint-p2-gcc-sub-per-user), L) vs $6.24 (o365hq, L), **conflict**; G-Cloud CSP £63.00/£6.00 ([GI-014](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92245/994159933326165-pricing-document-2026-01-29-1438.pdf), M) | Secureframe $5.04 (−3%, search summary) | – |
| Business Premium | $22 (no-Teams $18.79), flat in Jul 2026 ([MS-002a](https://www.microsoft.com/en-us/security/business/endpoint-security/microsoft-defender-business), [MS-024a](https://www.microsoft.com/en-us/licensing/news/2026-m365-packaging-pricing-updates), H); Heise reported $24.50 ([XV-016](https://heise.de/-11103991), L), **conflict, Microsoft wins** | – | – | Indian resellers ₹1,830 + GST, 25-licence minimum; another ₹2,196 (L) | India ₹1,830 ([MS-036](https://www.microsoft.com/en-in/security/pricing/small-medium-business), H) |
| Defender Suite for BP | $10 (Purview $10; both $15) ([MS-022](https://www.microsoft.com/en-us/security/pricing/small-medium-business/security-add-on-plans), H) | Pax8 reportedly $10.50 (unverified) | – | – | India ₹830 ([MS-028](https://www.microsoft.com/en-in/security/pricing/small-medium-business/security-add-on-plans), H) |
| Defender Suite (ent.) | $12, flat in 2026 ([MS-012a](https://www.microsoft.com/en-us/security/microsoft-defender-pricing), H) | – | Quadris FLW Defender Suite £74.40/yr ([GI-013](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/719953/200118919256409-pricing-document-2026-01-21-1449.pdf), H) | – | Forrester TEI assumes E5 Security at **$54.75/yr** vs ~$144 list ([XV-032](https://tei.forrester.com/go/microsoft/defender/docs/TEI_of_MSFT_Defender_and_Sentinel_SIEM_PDF_vA.pdf), estimate, H), **conflict**: modelled/discounted |
| M365 E3 / E5 / E7 | E3 $36 → $39; E5 $57 → **$60** (no-Teams $51.45) from 1 Jul 2026; E7 $99 ([MS-024](https://www.microsoft.com/en-us/licensing/news/2026-m365-packaging-pricing-updates), [MS-012](https://www.microsoft.com/en-us/security/microsoft-defender-pricing), H; [MS-051](https://www.theregister.com/2026/03/09/microsoft_adds_a_premium_tier/), M) | – | NCOE: same changes "plus the additional 10% adjustment" ([MS-025a](https://www.microsoft.com/en-us/licensing/news/2026-m365-packaging-pricing-updates-faq), M) | – | India E5 ₹4,990 ([MS-029](https://www.microsoft.com/en-in/security/pricing/enterprise/security-suites), H) |
| Servers / SIEM / AI | – | Defender for Servers P1 $4.91, P2 $14.60 per server-month [calc] ([MS-015](https://prices.azure.com/api/retail/prices?$filter=serviceName eq 'Microsoft Defender for Cloud'), H); Sentinel $4.30/GB; 100 GB/day $296 ([MS-016](https://prices.azure.com/api/retail/prices?$filter=serviceName eq 'Sentinel'), H); Copilot $4 provisioned, $6 overage/PAYG ([MS-017](https://prices.azure.com/api/retail/prices?$filter=contains(productName,'Security Copilot')), [MS-017a](https://prices.azure.com/api/retail/prices), H) | – | – | – |
| Defender Experts (MDR) | "Per user per month … Pricing varies by plan" ([MS-012e](https://www.microsoft.com/en-us/security/microsoft-defender-pricing), H); 2026 promo "save up to 66%" ([MS-047](https://www.microsoft.com/en-us/security/blog/2026/01/06/introducing-the-microsoft-defender-experts-suite-elevate-your-security-with-expert-led-services/), H) | – | Partner MDR on Defender: £4.40 → £2.39 per endpoint/mo by volume, £1,350 setup ([GI-015](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92809/231310329406131-pricing-document-2026-01-19-1648.pdf), H); Insight assurance £3.50–5.50 ([GI-032](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92295/390293269916336-pricing-document-2026-01-27-1358.pdf), M) | – | Older Forrester TEI reportedly $14/employee/mo for Defender Experts for XDR ([GM-018](https://www.microsoft.com/content/dam/microsoft/final/en-us/microsoft-brand/documents/Forrester-New-Tech-TEI-XDR.pdf), L) |

Vendr shows Microsoft at a contract median of **$69,158/yr from 269 purchases, 9.77% average saving**, the lowest discount in the set ([GS-005](https://www.vendr.com/marketplace/microsoft), marketplace, M). Microsoft holds price (2–3% off at GSA) and removed EA volume discounts; Directions on Microsoft notes estates on Level D pricing face an effective increase near 20% ([MS-045](https://www.directionsonmicrosoft.com/microsofts-e5-step-up-does-it-make-sense-for-your-org/), estimate, M).

### History, 2020–2026

| Date | Event | Source |
|---|---|---|
| Sep 2020 | ATP → Defender for Endpoint | [MS-057](https://www.microsoft.com/en-us/security/blog/2020/09/22/microsoft-unified-siem-xdr-modernize-security-operations/), H |
| Aug 2021 | MDE P1 created, included in E3/A3 | [MS-056](https://techcommunity.microsoft.com/blog/microsoftdefenderatpblog/introducing-microsoft-defender-for-endpoint-plan-1/2636641), H |
| 1 Mar 2022 | BP $20→$22; M365 E3 $32→$36; E5 stays $57 | [MS-040](https://www.microsoft.com/en-us/microsoft-365/blog/2021/08/19/new-pricing-for-microsoft-365/), H |
| 2022 | Defender for Business at $3 | [MS-034](http://web.archive.org/web/20220502195529/https://www.microsoft.com/en-us/security/business/endpoint-security/microsoft-defender-business), H |
| Jan 2023 | Microsoft security revenue >$20B TTM, double two years earlier | [MS-046](https://www.cybersecuritydive.com/news/microsoft-20b-security-revenue/641498/), H |
| Nov 2023 | Defender XDR rename | [MS-053](https://techcommunity.microsoft.com/t5/microsoft-defender-xdr-blog/ignite-news-xdr-in-an-era-of-end-user-to-cloud-cyberattacks-and/ba-p/3982002), H |
| 1 Apr 2024 | Security Copilot GA at $4/SCU-hour | [XV-019](https://techcommunity.microsoft.com/blog/securitycopilotblog/microsoft-copilot-for-security-is-now-generally-available/4101223), H |
| Apr 2025 | +5% for monthly billing of annual terms | [MS-052](https://www.theregister.com/2024/11/14/microsoft_365_copilot_monthly/), M |
| 2025 | Defender Suite rename; Suites for Business Premium | [MS-048](https://techcommunity.microsoft.com/t5/microsoft-security-community/introducing-new-security-and-compliance-add-ons-for-microsoft/ba-p/4449297), H |
| 1 Nov 2025 | EA volume levels flattened to web list | [MS-041](https://www.microsoft.com/licensing/news/online-services-pricing-consistency-update), H |
| 18 Nov 2025 | Copilot in E5/E7: 400 SCU per 1,000 users, cap 10,000 | [MS-023a](https://www.microsoft.com/en-us/security/pricing/microsoft-security-copilot), H |
| 1 Jan 2026 | Defender Experts Suite | [MS-047](https://www.microsoft.com/en-us/security/blog/2026/01/06/introducing-the-microsoft-defender-experts-suite-elevate-your-security-with-expert-led-services/), H |
| 1 May 2026 | M365 E7 at $99 | [MS-051](https://www.theregister.com/2026/03/09/microsoft_adds_a_premium_tier/), M |
| 1 Jul 2026 | E3/E5/EMS/Entra/Frontline +5–43% justified by added MDO P1, Intune Suite components; BP and Defender Suite flat | [MS-024](https://www.microsoft.com/en-us/licensing/news/2026-m365-packaging-pricing-updates), [MS-025](https://www.microsoft.com/en-us/licensing/news/2026-m365-packaging-pricing-updates-faq), H |
| 1 Aug 2026 | $6 PAYG Security Compute Unit meter | [MS-017a](https://prices.azure.com/api/retail/prices), H |

The pattern repeats: add security to the suite, raise the suite, keep standalone security flat.

### Why ladder

**Why put security inside E5 and Business Premium?** (1) To sell a bundle priced "below the sum of its parts" ([MS-045](https://www.directionsonmicrosoft.com/microsofts-e5-step-up-does-it-make-sense-for-your-org/)). (2) Customers are "consolidating on our security stack, in order to reduce risk, complexity and cost" ([MS-046a](https://www.cybersecuritydive.com/news/microsoft-20b-security-revenue/641498/)). (3) Identity, email and endpoint telemetry already sit in the tenant, and attack disruption improves with more workloads ([MS-012f](https://www.microsoft.com/en-us/security/microsoft-defender-pricing)). (4) Each workload raises switching cost because XDR is not sold standalone ([MS-012d](https://www.microsoft.com/en-us/security/microsoft-defender-pricing)) (our inference). (5) Driver: suite rises ($57→$60) monetise security across every seat ([MS-024](https://www.microsoft.com/en-us/licensing/news/2026-m365-packaging-pricing-updates)) (our inference).

**Why per user with 5 devices?** (1) Microsoft licenses the person, like M365 ([MS-012c](https://www.microsoft.com/en-us/security/microsoft-defender-pricing)). (2) Security rides the same seat count as productivity. (3) Seat bundling hides EDR's marginal price (our inference). (4) Servers have no user, so they move to Azure meters ([MS-015](https://prices.azure.com/api/retail/prices?$filter=serviceName eq 'Microsoft Defender for Cloud')). (5) Driver: pull server security into Azure consumption (our inference).

**Why the P1/P2 split, and $3 EDR for SMB?** (1) P1 makes E3 "secure enough" to take competitors' NGAV slot ([MS-056](https://techcommunity.microsoft.com/blog/microsoftdefenderatpblog/introducing-microsoft-defender-for-endpoint-plan-1/2636641)) (our inference). (2) Holding back EDR, hunting and retention creates the E3→E5 ($21) or Defender Suite ($12) step. (3) SMBs will not buy E5, and partners need an SMB EDR, so DfB gets EDR at $3 (our inference). (4) The 300-user cap and no-mixing rule stop enterprise arbitrage ([MS-042a](https://learn.microsoft.com/en-us/defender-business/mdb-faq)). (5) Driver: protect E5 while defending the SMB base.

**Why include Security Copilot in E5, capped?** (1) "Agentic capabilities will be built directly" into products ([MS-025](https://www.microsoft.com/en-us/licensing/news/2026-m365-packaging-pricing-updates-faq)). (2) Usage builds habit; overage at $6 follows (our inference). (3) It raises E5's value against E3 plus third-party EDR and justifies the 2026 rise (our inference). (4) The 10,000-SCU cap bounds the giveaway ([MS-023a](https://www.microsoft.com/en-us/security/pricing/microsoft-security-copilot)). (5) The PAYG meter captures non-E5 and burst demand (our inference).

**Why price Defender Experts per user with a 1,500-seat minimum and no public price?** (1) Per user mirrors E5 seat counts. (2) Microsoft-run MDR targets enterprises and leaves SMB MDR to partners (our inference). (3) Deal-based "save up to 66%" signals negotiation room ([MS-047](https://www.microsoft.com/en-us/security/blog/2026/01/06/introducing-the-microsoft-defender-experts-suite-elevate-your-security-with-expert-led-services/)). (4) The E5/Defender Suite prerequisite forces the suite first ([MS-039a](https://www.microsoft.com/licensing/terms/en-US/productoffering/MicrosoftDefenderExperts/EES)). (5) Driver: protect the partner channel while selling suites.

### Buyer trade-offs

"Free" Defender is paid for through suite increases, all-users upgrade rules and Microsoft prerequisites. The real security price is E5 ($60) or E3 + Defender Suite ($51) per user per month, plus Sentinel ingestion, Copilot overage and SOC staff or partner MDR. Gains: one bill, a step-up of $252/user/yr versus ~$354 for four best-of-breed vendors ([MS-045](https://www.directionsonmicrosoft.com/microsofts-e5-step-up-does-it-make-sense-for-your-org/), M), free Sentinel ingestion of Defender data ([MS-016b](https://prices.azure.com/api/retail/prices), H), included SCUs worth roughly $1.60–2.40 per user per month [calc]. Losses: no mixed licensing, opaque MDR ("strict prerequisites, high seat minimums, and opaque pricing", [MS-044](https://samexpert.com/microsoft-defender-experts-suite-licensing-pricing/), M), and lost EA discounts. For 1,000 users the stack runs E5 $60,000/month + Sentinel 100 GB/day ≈ $9,000/month + one always-on SCU $2,920/month, with no Microsoft MDR available at that size [calc, estimate].

### India and SMB

Microsoft is the only global vendor here with a full INR list (GST extra) at an implied ~₹83.2/USD: DfB ₹250, Business Premium ₹1,830 (no-Teams ₹1,565), Defender Suite for BP ₹830, Defender Suite ₹1,000, E5 ₹4,990, DVM ₹165 ([MS-036](https://www.microsoft.com/en-in/security/pricing/small-medium-business), [MS-038](https://www.microsoft.com/en-in/security/microsoft-defender-pricing), [MS-028](https://www.microsoft.com/en-in/security/pricing/small-medium-business/security-add-on-plans), list, H). Azure INR meters price higher: Servers P1 ₹0.6243/h (≈₹92.9/USD implied), Sentinel ₹559.31/GB (≈₹130/USD implied) ([MS-018](https://prices.azure.com/api/retail/prices?currencyCode=INR), [MS-019](https://prices.azure.com/api/retail/prices?currencyCode=INR), H). A Ministry of Coal GeM award lists M365 with Defender endpoint licences and a managed service, price not retrieved ([GI-028](https://tenderkart.in/tender/19468443-a80c-4cd6-8cab-8bd77a3b76a6), L). DfB at ₹3,000 per user per year costs more per seat than every Indian EPP street price; it wins only where Business Premium (₹21,960/user/yr [calc]) is already bought.

---

## SentinelOne: a defended seat price plus AI and data meters

### Inventory and naming

Live sentinelone.com returned a bot checkpoint on 7 Dec 2026 ([S1-057](https://www.sentinelone.com/platform-packages/), H), so current list comes from the 5 Oct 2026 Wayback capture, spot-checked against Sep and Dec 2025. Three naming eras: (1) 2020–22, **Core / Control / Complete** per agent per month ([S1-007](https://www.sentinelone.com/platform-packages/), H); (2) from early 2024, **Commercial** ("Foundational security") and **Enterprise** ("Comprehensive security") added above Complete with annual prices ([S1-016](https://www.sentinelone.com/platform-packages/), H); (3) 2025–26 AI rebrand: Complete became the "Complete AI bundle" with Purple AI ("we took our Complete bundle and made it a Complete AI bundle", [S1-039](https://www.fool.com/earnings/call-transcripts/2026/03/12/sentinelone-s-q4-2026-earnings-call-transcript/), H); Vigilance (MDR) and WatchTower (hunting) became **Wayfinder** on 5 Nov 2025 ([S1-029](https://sentinelone.com/press/sentinelone-introduction-of-wayfinder-threat-detection-and-response-in-partnership-with-google-cloud/), H); Skylight became Data Lake, then **AI SIEM**; **SentinelOne Flex** (mid-2025, >$200M TCV in three quarters, [S1-040](https://www.fool.com/earnings/call-transcripts/2026/05/28/sentinelone-s-q1-2027-earnings-call-transcript/), H) and **Singularity Credits** (June 2026, [S1-025](https://www.sentinelone.com/notice/purple-ai/), H) added consumption layers. In October 2026 Core and Control moved into a dropdown, leaving Complete/Commercial/Enterprise as the headline cards ([S1-001](https://www.sentinelone.com/platform-packages/), H). The 10-K defines Core as "entry level … replace antivirus" and Complete as the "flagship" ([S1-030](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf), H). Catalogue-only names include Carahsoft AWS dimensions ("CWPP Core/Control/Complete", "Vigilance Respond (MDR)", "1 Mon Ext Data Retention", [S1-023](https://aws.amazon.com/marketplace/pp/prodview-lghzrcmm543og), M), SHI's legacy "Complete Protection Platform" ([S1-047](https://www.shi.com/product/46234092/SentinelOne-Complete-Protection-Platform), L) and the MSP-only Pax8 **Managed AI Defense** single SKU ([S1-028](https://www.sentinelone.com/press/sentinelone-to-bring-enterprise-grade-ai-defense-to-small-and-mid-sized-businesses-through-the-pax8-marketplace/), H).

### Contents matrix

| Capability | Core | Control | Complete | Commercial | Enterprise |
|---|---|---|---|---|---|
| EPP (static + behavioural AI), 1-click rollback, multi-tenant console | ✓ | ✓ | ✓ | ✓ | ✓ |
| Device control, firewall control, remote shell | – | ✓ | ✓ | ✓ | ✓ |
| EDR/XDR (Storyline, hunting), CWPP | – | – | ✓ | ✓ | ✓ |
| Purple AI assistant | – | – | ✓ | ✓ | ✓ |
| Agentic AI SOC Analyst | – | – | add-on | add-on | ✓ |
| Data retention | – | – | 14 days | 90 days | 90 days |
| ITDR (Singularity Identity), managed threat hunting | – | – | – | ✓ | ✓ |
| MDR (Wayfinder) | – | – | – | add-on | add-on |
| Network discovery, forensic collection, onboarding | – | – | – | – | ✓ |
| 3rd-party data ingest | – | – | 10 GB/day | 10 GB/day | 10 GB/day |

Sources: [S1-020](https://www.sentinelone.com/platform-packages/), [S1-003](https://www.sentinelone.com/platform-packages/)–[S1-005](https://www.sentinelone.com/platform-packages/) (H); [S1-052](https://www.sentinelone.com/platform/data-lake/) (M). EDR has always started at Complete. Retention is the upper-rung lever: Commercial/Enterprise moved from 30 to 90 days between Feb and Sep 2024 ([S1-016](https://www.sentinelone.com/platform-packages/), [S1-017](https://www.sentinelone.com/platform-packages/), H), while Complete has stayed at 14 days since 2021 ([S1-013](https://www.sentinelone.com/platform-packages/), H). The largest price step is Control → Complete (+$100), which Purple AI bundling now justifies. Cheapest EDR: Complete $179.99, or AWS PAYG $156/yr including Purple AI. MDR is an add-on on every tier.

### Licensing mechanics

The licence is "priced on a per agent basis, which generally corresponds with an endpoint, server, virtual machine, or host" ([S1-030](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf), H), on terms that "range from one to three years" with "consumption and usage-based contracts with non-cancelable commitments" ([S1-033](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf), H). List prices are "displayed for 5-100 workstations" (2021–22 minimum was 100–500), and "Where pricing … provided by the authorized partner conflict, the authorized partner pricing shall control" ([S1-006](https://www.sentinelone.com/platform-packages/), H; [S1-010](https://www.sentinelone.com/platform-packages/), H); "Substantially all of our sales are fulfilled through our channel partners" ([S1-034](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf), H). Credits: "Each Agentic Investigation consumes 80 Singularity Credits. Credits expire at the end of your contract term or 12 months from purchase"; prepaid or PAYG monthly in arrears; admin-enabled overage "in increments of 10 Credits, at $3.60 per 10 Credits"; forfeited if the subscription lapses ([S1-025](https://www.sentinelone.com/notice/purple-ai/), list, H). Flex: "upfront, annualized SentinelOne Flex commitments that provide cost visibility and preferred economics" ([S1-040](https://www.fool.com/earnings/call-transcripts/2026/05/28/sentinelone-s-q1-2027-earnings-call-transcript/), H). AI SIEM on AWS: "Daily ingestion starting from $721", 12-month entry $125,000; these do not reconcile ($721 × 365 = $263k) and are treated as illustrative ([S1-024](https://aws.amazon.com/marketplace/pp/prodview-ochmswxqijkl4), marketplace, M). AWS PAYG meters actual agents monthly; its own text calls it both "may be canceled any time" and "non-cancellable", a conflict ([S1-021](https://aws.amazon.com/marketplace/pp/prodview-5voek5zej3c4e), H). Seat true-up, credit pack sizes, AI SIEM per-GB rates and Pax8 wholesale prices are not public.

```
                SINGULARITY PLATFORM (per agent = endpoint / server / VM / host; S1-030)
                List price shown only for 5-100 workstations; partner pricing controls (S1-006, S1-034)
 ┌──────────────────────────── PER-AGENT ANNUAL TIERS (list, USD/endpoint/yr) ─────────────────────────┐
 │ Core $69.99 ─► Control $79.99 ─► Complete $179.99 ─► Commercial $229.99 ─► Enterprise "Contact sales"│
 │ NGAV/EPP,      + device ctrl,    + EDR/XDR, CWPP,     + Identity (ITDR),    + Agentic AI SOC Analyst, │
 │ rollback       firewall ctrl,    14-day retention,    90-day retention,     network discovery,        │
 │                remote shell      Purple AI included   managed hunting       forensics, onboarding     │
 │ (Oct 2026: Core and Control hidden in a dropdown; Complete is the visible entry point)                │
 └───────────────────────────────────────────────────────────────────────────────────────────────────────┘
      │ add-ons (quote-only)               │ consumption meters                   │ commercial wrappers
      ▼                                    ▼                                      ▼
 Extended retention (30d→3 yrs)    Singularity Credits (Jun 2026):        SentinelOne Flex: upfront annualised
 Singularity Identity, Ranger      80 credits per agentic investigation;  commitment across modules
 RemoteOps Forensics, CNAPP        overage $3.60/10 = $28.80 each          (>$200M TCV in 3 quarters)
 Prompt Security (AI security)     AI SIEM / Data Lake per daily ingest;  AWS PAYG Complete $13/workstation/mo
 Wayfinder MDR Essentials/Elite    10 GB/day 3rd-party incl. from         incl. Purple AI + standard support
 Wayfinder Threat Hunting          Complete; AWS entry $125k/yr           Pax8 Managed AI Defense (MSP SKU)
```

### Price evidence ladder

| Rung | List | Marketplace | Government | Reseller | Street |
|---|---|---|---|---|---|
| Core | **$69.99** ([S1-001](https://www.sentinelone.com/platform-packages/), list, H) | – | – | – | – |
| Control | **$79.99** ([S1-002](https://www.sentinelone.com/platform-packages/), H) | – | – | – | – |
| Complete | **$179.99** ([S1-003](https://www.sentinelone.com/platform-packages/), H) | AWS PAYG $13/workstation/mo = **$156/yr incl. Purple AI** (−13%); $16.50/server/mo ([S1-021](https://aws.amazon.com/marketplace/pp/prodview-5voek5zej3c4e), marketplace, H) | Texas DIR minimum 10% (Presidio) ([GI-011](https://www.presidio.com/wp-content/uploads/2023/07/DIR-CPO-4859_Appendix_C_Pricing_Index_per_Amendment_1.pdf), [GS-020](https://www.presidio.com/wp-content/uploads/2024/12/DIR-CPO-5532_Appendix_C_Pricing_Index.pdf), government, H); G-Cloud 14 £27.22/device ([S1-044](https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/services/331501557611151), L) and £15/user ([GI-017](https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/services/987929716758244), L) | CDW.ca May 2023 $136.99, US federal 2,001–5,000 band, probably CAD ([S1-045](https://www.cdw.ca/product/sentinelone-singularity-complete-subscription-license-1-year-1-licens/6951791), M); now $199.99 ([S1-046](https://www.cdw.ca/product/sentinelone-singularity-complete-subscription-license-1-year-1-licens/6951791), L); SHI legacy $118 federal tier ([S1-047](https://www.shi.com/product/46234092/SentinelOne-Complete-Protection-Platform), L) | Vendr ranges $60–75 mid-market, $45–60 at 10k+ ("list" per Vendr, conflicts with vendor page) ([GS-002a](https://www.vendr.com/marketplace/sentinelone), L); Pax8 MSPs "$2.50–3.60/endpoint" (likely monthly) ([S1-043](https://costbench.com/software/cybersecurity/sentinelone/), L) |
| Commercial | **$229.99** ([S1-004](https://www.sentinelone.com/platform-packages/), H) | – | GSA workstation T2 $190.60 (−17%) / T8 $70.52 (−69%); server T4 $188.50 (−18%) ([GS-013](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8sentinelone%20singularity&db=0&searchType=0), government, H) | Insight server S1-COMB-CW-T4-C $210.99 (−8%) ([GS-011](https://www.insight.com/en_US/search.html?qtype=all&q=sentinelone%20singularity&tabType=products), reseller, M) | – |
| Enterprise | Contact sales ([S1-005](https://www.sentinelone.com/platform-packages/), H) | AWS platform placeholder $10,000/mo ([S1-022](https://aws.amazon.com/marketplace/pp/prodview-snyh35hk3226e), H) | – | Insight T3 $255.99 / T2 $311.99 ([GS-011](https://www.insight.com/en_US/search.html?qtype=all&q=sentinelone%20singularity&tabType=products), M) | – |
| MDR (Wayfinder) | private offer ([S1-029](https://sentinelone.com/press/sentinelone-introduction-of-wayfinder-threat-detection-and-response-in-partnership-with-google-cloud/), H) | – | Texas DIR Vigilance MDR 5% minimum ([GI-011](https://www.presidio.com/wp-content/uploads/2023/07/DIR-CPO-4859_Appendix_C_Pricing_Index_per_Amendment_1.pdf), H) | – | Essentials ~$17–35, Elite ~$35–50/endpoint/yr ([S1-056](https://mdrcost.com/sentinelone-vigilance), estimate, L) |
| Purple AI agentic | $28.80 per investigation (80 credits at $3.60/10) ([S1-025](https://www.sentinelone.com/notice/purple-ai/), list, H) | – | – | – | – |

**Vendr medians conflict across rounds:** "Based on data from 88 purchases … saving 16% on average. Median: $25,382" ([S1-041](https://vendr.com/buyer-guides/sentinelone), street, M; the marketplace page then showed $25,635 and 15.65%) versus **$28,474/yr from 134 purchases, 15.71% savings** ([GS-002](https://www.vendr.com/marketplace/sentinelone), marketplace, M). The savings rate is stable and the median rose with the larger sample. VendorBenchmark's "25–45% off list" and "median … 50% off list" ([S1-042](https://vendorbenchmark.com/vendors/sentinelone-pricing), L) conflict with Vendr's 16% and with the GSA curve, which only reaches −69% at tier 8. Government vehicles exist (GSA MAS 47QSWA18D008F, NASA SEWP, NASPO, Texas DIR-CPO-5687, OMNIA) without retrievable price files beyond GSA ([S1-048](https://www.carahsoft.com/sentinelone/contracts), H); SentinelOne is absent from North Carolina 208M ([GI-007](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open), H).

### History, 2020–2026

| Capture | Core | Control | Complete | Commercial | Notes | Source |
|---|---|---|---|---|---|---|
| Dec 2020 → Aug 2022 | $6/mo ($72) | $8/mo ($96) | $12/mo ($144) | – | min 100–500, billed annually | [S1-007](https://www.sentinelone.com/platform-packages/), [S1-010](https://www.sentinelone.com/platform-packages/), H |
| Sep 2022 → Oct 2023 | hidden | hidden | hidden | – | prices removed | [S1-014](http://web.archive.org/cdx/search/cdx?url=sentinelone.com/platform-packages/), H |
| Feb 2024 | $69.99 | $79.99 | $159.99 | $209.99 | retention 14/30/30 | [S1-016](https://www.sentinelone.com/platform-packages/), H |
| Sep 2024 → Feb 2025 | same | same | same | same | retention 14/90/90 | [S1-017](https://www.sentinelone.com/platform-packages/), H |
| Mar 2025 | $69.99 | $79.99 | **$179.99** (+12.5%) | **$229.99** (+9.5%) | | [S1-018](https://www.sentinelone.com/platform-packages/), H |
| Jun 2025 | same | same | "Includes Purple AI" | "Includes Purple AI" | Agentic SOC add-on | [S1-019](https://www.sentinelone.com/platform-packages/), H |
| Oct 2026 | dropdown | dropdown | $179.99 | $229.99 | three headline cards | [S1-001](https://www.sentinelone.com/platform-packages/), H |

Cumulative [calc]: Core −2.8%, Control −16.7%, Complete **+25.0%**; the Core-to-Complete multiple widened from 2.0× to 2.57×. ARR rose from $724.4M (FY24) to $1,119.1M (FY26) and $1,276.1M (+21%) at October 2026 ([S1-035](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf), H; [S1-038](https://stockanalysis.com/news/sentinelone-q3-fy2027-earnings-outlook-raised/), M). Q4 FY26: NRR 109%, gross margin 78%, Purple AI "record attach rate of over 50% on licenses sold" (up from ~40% in Dec 2024) ([S1-039](https://www.fool.com/earnings/call-transcripts/2026/03/12/sentinelone-s-q4-2026-earnings-call-transcript/), H; [S1-054](https://www.crnasia.com/news-network/2025/sentinelone-ceo-siem), M). After the CrowdStrike outage, the CEO cited "significant pipeline pickup" but 9–12-month cycles; no public switch offer was found ([S1-053](https://msspalert.com/news/sentinelone-ceo-talks-crowdstrike-outage-as-customers-look-at-alternatives), M), though Wells Fargo said SentinelOne "began offering these discounts after the global outage" ([XV-028](https://wccftech.com/crowdstrikes-market-share-bleed-makes-wells-fargo-upgrade-rivals-pt-by-53/), M). Pulling prices in 2022 coincides with the 10-K's "deal downsizing" language; restoring them in 2024 with a 5–100 band signals a renewed SMB/channel push (our inference).

### Why ladder

**Why five rungs with EDR gated at Complete?** (1) It separates AV-replacement buyers from EDR buyers ([S1-030](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf)). (2) To land low and expand: "land-and-expand strategy remains a driver". (3) Growth comes from "growth in the ARR of existing customers from additional purchases" ([S1-036](https://s28.q4cdn.com/399982429/files/content_files/SentinelOne-Inc-Q2-27-10Q_filed.pdf)). (4) Commercial and Enterprise sell identity, retention and services as SKUs, not modules (our inference). (5) Hiding Core/Control moves the entry anchor to Complete at $179.99 with Purple AI (our inference from [S1-001](https://www.sentinelone.com/platform-packages/) and [S1-039](https://www.fool.com/earnings/call-transcripts/2026/03/12/sentinelone-s-q4-2026-earnings-call-transcript/)).

**Why Purple AI add-on → bundled → metered?** (1) Bundling drove attach from ~40% to over 50%. (2) Adoption feeds consumption: "Usage based metering creates a natural growth engine" ([S1-040](https://www.fool.com/earnings/call-transcripts/2026/05/28/sentinelone-s-q1-2027-earnings-call-transcript/)). (3) Agentic investigations call third-party models (Claude, GPT, in-house), so variable cost suggests variable price ([S1-027](https://siliconangle.com/2026/06/17/sentinelone-turns-purple-ai-loose-investigate-threats/), M; our inference). (4) The 10-K warns AI "may negatively impact our gross margins". (5) "Credits" can be reused across features and repriced: "pricing … subject to change" ([S1-025](https://www.sentinelone.com/notice/purple-ai/)).

**Why price data on ingest with 10 GB/day included?** (1) To seed AI SIEM inside the endpoint base ([S1-052](https://www.sentinelone.com/platform/data-lake/)). (2) CEO: "rising demand for our AI SIEM". (3) Data grows faster than endpoints: Purple AI ARR "can outgrow a customer's core endpoint footprint" ([S1-040](https://www.fool.com/earnings/call-transcripts/2026/05/28/sentinelone-s-q1-2027-earnings-call-transcript/)). (4) Monthly-average billing counters SIEM bill shock. (5) The $125k AWS entry aims at enterprise budgets and marketplace commitments (our inference).

**Why a single Pax8 MSP SKU?** (1) "intended to streamline licensing for partners, simplify billing for end customers" ([S1-028](https://www.sentinelone.com/press/sentinelone-to-bring-enterprise-grade-ai-defense-to-small-and-mid-sized-businesses-through-the-pax8-marketplace/)). (2) Substantially all sales go through partners. (3) "over 60% ACV growth with our top 20 MSSP partners" ([S1-039](https://www.fool.com/earnings/call-transcripts/2026/03/12/sentinelone-s-q4-2026-earnings-call-transcript/)). (4) SMBs lack SOC staff, so managed hunting is bundled in (our inference). (5) Per-endpoint monthly matches MSP billing (our inference).

**Why displacement through bundles, not public discounts?** (1) The outage created demand for vendor diversity. (2) 9–12-month cycles mean deal-by-deal pricing. (3) Partner price "shall control" while list stays intact ([S1-006](https://www.sentinelone.com/platform-packages/)). (4) The 10-K cites "increased pricing pressures" and lower-priced bundling by larger rivals ([S1-031](https://s28.q4cdn.com/399982429/files/doc_financials/2026/q4/SentinelOne-Inc-Q4-26-10K_Filed.pdf)). (5) Bundling Purple and Wayfinder raises value per dollar without cutting the seat price, as in the Cloudflare deal (our inference).

### Buyer trade-offs

Buyers gained a comparable public list from 5 seats, Purple AI at no extra line item, AWS PAYG and an MSP SKU. They lost transparency above 100 seats, keep 14-day retention on Complete, and face a new variable meter whose credits are non-refundable and forfeited on lapse. The meter can exceed the seat: a 250-endpoint Commercial estate at 16% off ($48,298 [calc]) running 10 agentic investigations a day at overage pays 10 × 365 × $28.80 = **$105,120/yr**, 2.2× the licence [calc, estimate]; prepaid packs are presumably cheaper but unpublished.

### India and SMB

No INR price or GeM listing naming SentinelOne was found; GeM EDR catalogues are vendor-neutral with "Minimum 50% and 20% Local Content" rules for Class 1/2 suppliers ([S1-051](https://bidplus.gem.gov.in/bidding/bid/showCatalogue/B6laQ1O3f97Rd0KVQfetEWFs8YqVGB3kK1dECQdp2q4), M). Redington signed to distribute in 2026 for managed and recurring practices ([S1-050](https://www.crnasia.com/india/news/2026/redington-adds-sentinelone-to-help-partners-build-managed-security-and-recurring-services-practices), M); a Mumbai data centre has existed since July 2023. One Indian PeerSpot user in 2022 cited "$3 to $4 per endpoint", period unstated ([GI-029](https://peerspot.com/questions/what-is-your-experience-regarding-pricing-and-costs-for-sentinelone), L). Complete at $179.99 is ≈₹15,000 at an assumed ₹84/USD [calc], so SentinelOne reaches Indian SMBs only through MSSPs and distributors.

---

## Seqrite (Quick Heal): published rupee prices in 2025, "Enquire" in 2026

### Inventory and naming

Seqrite sells about 20 named SKUs in three groups ([SQ-001](https://www.seqrite.com/endpoint-protection/), [SQ-003](https://www.seqrite.com/endpoint-protection-cloud/), fact, H):

| Family | Current name (Dec 2026) | Earlier names and dates |
|---|---|---|
| On-prem EPP | **SME, Business, Total, Enterprise Suite, EDR** (EDR tier first in the 2025 matrix); platform versions 8.3–9.0 renamed "Endpoint **Protection**" | 2020: four editions without EDR ([SQ-052](https://www.seqrite.com/seqrite-endpoint-security), H); 2017 "EPS Business Plus" ([SQ-018](https://www.iisertvm.ac.in/tenders/read/tenders-renewal-of-existing-400-licenses-of-seqrite-endpoint-security-business-plus-quickheal-enterprise-antivirus), H); EPS 7.0 end of sale 12 Sep 2023, 7.2 on 18 Jan 2024 ([SQ-030](https://www.seqrite.com/documents/en/misc/seqrite-eps-7-0-end-of-life-announcement.pdf), [SQ-031](https://www.seqrite.com/documents/en/misc/seqrite-eps-7-2-end-of-life-announcement.pdf), H) |
| Cloud EPP | **EPP Cloud Standard / Advanced / Premium** ("EPS Cloud" on GeM, "EPP CLD" on AWS) | unchanged since at least Oct 2020 |
| Small business | **SOHO Total Edition**: ≤100 endpoints, Windows only, cloud or on-prem fixed at activation ([SQ-021](https://www.seqrite.com/soho-total-edition/), [SQ-022](https://docs.seqrite.com/docs/seqrite-endpoint-protection-8-5/introducing-seqrite-endpoint-protection/), H) | new in 2026 nav |
| EDR / XDR / MDR | **Seqrite EDR** (cloud), "EDR Prime"/"EDR Platform" (on-prem); **Seqrite XDR** (3.0); **Seqrite MDR** | HawkkHunt (FY22 beta); HawkkHunt XDR → renamed in XDR 2.1.5 notes, 6 Apr 2024 ([SQ-027](https://docs.seqrite.com/wp-content/uploads/2024/04/Seqrite_XDR_ReleaseNotes_2.1.5_External.pdf), H); HawkkWatch MDR launched 22 May 2023 "as an add-on to HawkkHunt XDR" ([SQ-025](https://cxotoday.com/press-release/seqrite-launches-managed-detection-and-response-service-hawkkwatch-mdr-a-round-the-clock-service-for-advanced-enterprise-cybersecurity-and-fast-response/), H) |
| Console / agent | **Centralized Security Management** (ex-HawkkEye); **Universal Agent**: "single deployment workflow for EPP + EDR/XDR + ZTNA + DP" ([SQ-053](https://www.seqrite.com/endpoint-protection-cloud/), H) | Hawkk names dropped 8 Apr 2024 "to align with industry standards" ([SQ-026](https://www.seqrite.com/newsroom/simplifying-cybersecurity-seqrite-unveils-refreshed-brand-identity/), [SQ-027](https://docs.seqrite.com/wp-content/uploads/2024/04/Seqrite_XDR_ReleaseNotes_2.1.5_External.pdf), H) |
| Adjacent | ZTNA (Trial / Standard / Enterprise, +TCP/UDP pack) ([SQ-029](https://www.seqrite.com/documents/en/datasheets/seqrite-ztna-datasheet.pdf), H); MDM/BYOD; Data Privacy and **NOVA** Lite/Essentials/Professional ([SQ-020](https://www.seqrite.com/seqrite-nova-data-privacy/), H); Threat Intel, DRPS, RRaaS, DPDP services; **MSSP Portal** for "any combination" ([SQ-028](https://www.seqrite.com/documents/en/datasheets/seqrite-mssp-portal-datasheet.pdf), H) | HawkkProtect/ZTUA; mSuite → EMM → MDM |
| Channel-only | GeM **"Seqrite EPS Cloud Premium + XDR Bundle"** ([SQ-016](https://nectar.dst.gov.in/sites/default/files/Tenders/NECTAR%E2%80%99s%20response%20against%20Prebid%20meeting%20queries%20against%20Bid%20No.%20GEM2026B7888388%20%26%20GEM2026B7931697.pdf), H); FastSpring paths "Regular" (1-yr) and "Standard" (3-yr) ([SQ-004j](https://www.seqrite.com/endpoint-security/), H) | – |

"Regular" and "Standard" in the 2025 price chart denote term, not tier, which collides with the cloud tier also called "Standard" (our inference: a source of buyer confusion).

### Contents matrix

| Feature | SME | Business | Total | Ent. Suite | EDR |
|---|---|---|---|---|---|
| Core AV, IDS/IPS, email, phishing, browsing, vulnerability scan, firewall, anti-ransomware, central quarantine | Y | Y | Y | Y | Y |
| Asset management, web filtering, advanced device control, SIEM integration, 3rd-party AV remover | — | Y | Y | Y | Y |
| Application control, file activity monitoring, patch management | — | — | Y | Y | Y |
| YouTube/Google/Microsoft access control, disk encryption, Secure API | — | — | — | Y | Y |
| Rapid query, automated and real-time IoC, Enterprise File Search, Remote Shell | — | — | — | — | Y |
| DLP | — | add-on | add-on | Y | Y |
| File Sandboxing | — | add-on | add-on | add-on | add-on |

Source: [SQ-001](https://www.seqrite.com/endpoint-protection/) (fact, H). Cloud: Standard (core) → Advanced (+spam, web filtering, device and app control) → Premium (+encryption, asset management, patch, SaaS access control), with DLP and Sandbox packs on Advanced/Premium ([SQ-003](https://www.seqrite.com/endpoint-protection-cloud/), H). The matrix moved toward sell-down: in 2020 DLP lived only in Enterprise Suite; by Feb 2025 it was an add-on from Business, the EDR tier existed and Sandboxing was added; in 2026 Secure API and Remote Shell arrived. Encryption, DLP and patching sit at the top, so compliance needs (DPDP) are the upsell trigger. Cheapest EDR: the top on-prem edition (never in the public chart) or a separate cloud EDR/XDR SKU. **MDR requires XDR**: it "acts promptly on suspicious activities reported in Seqrite XDR" ([SQ-024](https://www.seqrite.com/managed-detection-and-response-mdr/), H), with SLAs of 6 hours (medium/high) and 24 hours (low), emergency response, monthly reports and no warranty ([GM-020](https://www.seqrite.com/documents/en/datasheets/seqrite-mdr-datasheet.pdf), fact, H). EDR/XDR telemetry retention is not published.

### Licensing mechanics

Per endpoint, on 1-year ("Regular") or 3-year ("Standard") terms; AWS sells 12-month contracts only; GeM XDR is a "3 Year Subscription" ([SQ-004](https://www.seqrite.com/endpoint-security/), [SQ-008](https://aws.amazon.com/marketplace/pp/prodview-7nesywndkqr7o), [SQ-015](https://nectar.dst.gov.in/sites/default/files/Tenders/Bid%20Doc-XDR.pdf)). Published slabs were 1–50 and 51–100 (the latter 4–8% cheaper); above 100, quote only; packs of 5 up to 100 in the 2025 checkout ([SQ-004j](https://www.seqrite.com/endpoint-security/), H); GeM minimum 25 per consignee ([SQ-012](https://mkp.gem.gov.in/endpoint-protection-platform-epp/seqrite-epp-cloud-premium-1-year/p-5116877-97367184472-cat.html), H). The 3-year MRP is 2.44–2.53× the 1-year, ~16–19% off per year [calc]. Resellers sell one "NEW & RENEWAL PACK" price ([SQ-038](https://live-tech.in/shop-2/product/seqrite-endpoint-security-business-edition-10-users-1-year-license-email-delivery/), M). DLP and Sandbox packs are capped at the EPP endpoint count; ZTNA network-app access is an extra pack. AWS purchases are "non-refundable under any circumstances" ([SQ-011](https://aws.amazon.com/marketplace/pp/prodview-7nesywndkqr7o), H). Checkout was removed from the cloud page between 13 Sep and 11 Dec 2025 and from the on-prem page between 5 Dec 2025 and 18 Apr 2026; every product now says "Enquire" or "Contact Sales" ([SQ-005](https://www.seqrite.com/endpoint-security/)–[SQ-007](https://www.seqrite.com/endpoint-protection-cloud/), [SQ-002](https://www.seqrite.com/endpoint-protection/), H). Server pricing, MSSP commercials and minimums for EDR/XDR/ZTNA are not public.

```
                        SEQRITE LICENSING (Dec 2026)
                        unit = per endpoint · term = 1 yr ("Regular") / 3 yr ("Standard")

 ON-PREM EPP (v8.x/9.0 server)                  CLOUD EPP (SaaS, CSM console)
 ┌──────────────────────────────┐               ┌────────────────────────────┐
 │ EDR edition (IoC, query, EFS,│               │ Premium (encryption, patch,│──► AWS $24.99/yr
 │  remote shell) ─ quote only  │               │  asset, SaaS ctrl)         │    GeM ₹1,003/yr (min 25)
 ├──────────────────────────────┤               ├────────────────────────────┤    Techjockey ₹2,050
 │ Enterprise Suite (+encrypt,  │ MRP '25 ₹2,550│ Advanced (web/device/app)  │    Techjockey ₹1,800
 │  SaaS ctrl, Secure API, DLP) │               ├────────────────────────────┤
 ├──────────────────────────────┤               │ Standard (core)            │    Techjockey ₹1,600
 │ Total (+app ctrl, patch, FAM)│ MRP '25 ₹1,700└────────────┬───────────────┘
 ├──────────────────────────────┤                    add-on packs: DLP ($9.99 AWS) · Sandbox ($0.25 AWS)
 │ Business (+asset, web, device│ MRP '25 ₹1,250
 │  control, SIEM)              │   add-ons: DLP, Sandbox
 ├──────────────────────────────┤
 │ SME (core)                   │ MRP '25 ₹950
 └──────────────────────────────┘
 SOHO Total Edition: ≤100 endpoints, Windows only, cloud OR on-prem chosen at activation
             │ XDR Connector                           │ Universal Agent (EPP+EDR/XDR+ZTNA+DP)
             ▼                                          ▼
     ┌──────────────── SEPARATE SKUs, quote only ─────────────────┐
     │ EDR Cloud │ XDR (3.0) ──► MDR (add-on, needs XDR)            │
     │ ZTNA: Trial 30d / Standard / Enterprise (+TCP/UDP pack)      │
     │ MDM / BYOD │ Data Privacy │ NOVA Lite (₹15,000 store) / Ess. / Pro │
     │ Threat Intel │ DRPS │ RRaaS │ MAP │ DPDP compliance services   │
     └──────────────────────────────────────────────────────────────┘
     Government bundle on GeM: "EPS Cloud Premium + XDR Bundle"
     Routes: partners (Elite/Gold/Business) · VAD M.Tech · GeM resellers · AWS · e-commerce packs
```

### Price evidence ladder

**First-party list (seqrite.com chart, live Feb–Dec 2025, removed by Apr 2026), ₹ per endpoint; "web" = "Website price @30% discount"** ([SQ-004a](https://www.seqrite.com/endpoint-security/)–[SQ-004h](https://www.seqrite.com/endpoint-security/), list, H; GST basis not stated):

| Edition | 1 yr MRP (1–50) | 1 yr web | 1 yr MRP (51–100) | 1 yr web | 3 yr MRP (1–50) | 3 yr web | 3 yr MRP (51–100) | 3 yr web |
|---|---|---|---|---|---|---|---|---|
| SME | 950 | 665 | 900 | 684* | 2,400 | 1,680 | 2,300 | 1,610 |
| Business | 1,250 | 875 | 1,150 | 805 | 3,050 | 2,135 | 2,900 | 2,030 |
| Total | 1,700 | 1,190 | 1,600 | 1,120 | 4,250 | 2,975 | 4,050 | 2,835 |
| Enterprise Suite | 2,550 | 1,785 | 2,400 | 1,680 | 6,300 | 4,410 | 6,000 | 4,200 |

\*Source error: 30% off ₹900 is ₹630 ([SQ-004i](https://www.seqrite.com/endpoint-security/), H). Only SME and Business had "Buy Now".

| Product | List | Marketplace | Government | Reseller | Street |
|---|---|---|---|---|---|
| EPS Total (on-prem) | ₹1,700 MRP; web ₹1,190 (−30%) | – | GeM GEM/2024/B/5423227 renewal: **₹686/licence** from contract lines 380 × ₹260,680 and 1,250 × ₹857,500 = ₹1,118,180 for 1,630 (−60% vs MRP) ([SQ-013](https://sigmatenders.com/tender/vLKLB72e4uhbpjdy1izqSt), government, M) **versus** L1 ₹947,610.17 on the same bid ÷ 380 = **₹2,494** ([XV-013](https://sigmatenders.com/tender/vLKLB72e4uhbpjdy1izqSt), M; [SQ-014](https://sigmatenders.com/tender/vLKLB72e4uhbpjdy1izqSt), L): see conflict note | LT Online 25u × 1y ₹19,100 incl. GST = **₹764** (−55%); 25u × 3y ₹41,500 = ₹553/yr ([SQ-035b](https://ltonlinestore.com/25-User-1-Year-Seqrite-Endpoint-Total-Edition-p109857261), [SQ-035a](https://ltonlinestore.com/25-User-3-Year-Seqrite-Endpoint-Business-Edition-p109857255), reseller, M); Techjockey Total Standard 10u × 3y ₹19,700 excl. tax = ₹657/yr ([SQ-040](https://www.techjockey.com/detail/seqrite-eps-for-business), M); reseller MRP ₹1,180 ([XV-014](https://heminfotech.linker.store/products/seqrite-endpoint-security-total-1-year), L); IndiaMART 5u × 3y ₹7,900 ([SQ-045](https://www.indiamart.com/3fmagnustech/antivirus-software.html), L) | Cloudfy "Total from ₹850" ([SQ-044](https://cloudfysystems.com/blog/seqrite-endpoint-pricing-india-2026), L) |
| EPS Business | ₹1,250 MRP; web ₹875 | Amazon.in 5u × 1y ₹4,300; 10u × 1y ₹8,300 ([SQ-042](https://www.amazon.in/Seqrite-Endpoint-Security-Business-Users/dp/B07BVLP1J1), L) | – | LT 10u × 1y ₹6,650 = ₹665 incl. GST (−47%); live-tech 10u × 1y ₹7,849 ([SQ-038](https://live-tech.in/shop-2/product/seqrite-endpoint-security-business-edition-10-users-1-year-license-email-delivery/), M) | Cynet $39/endpoint/yr ([SQ-043](https://www.cynet.com/endpoint-security/seqrite-endpoint-security-solution-overview-editions-and-pricing), L) |
| EPS SME | ₹950 MRP; web ₹665 | – | – | Visionforsoft SME ₹1,249–4,999 packs ([SQ-039](https://visionforsoft.com/product/seqrite-endpoint-security-sme/), L) | Cynet $30 ([SQ-043](https://www.cynet.com/endpoint-security/seqrite-endpoint-security-solution-overview-editions-and-pricing), L); "Antivirus from ₹550" ([SQ-044](https://cloudfysystems.com/blog/seqrite-endpoint-pricing-india-2026), L) |
| Enterprise Suite | ₹2,550 MRP; web ₹1,785 | – | GeM GEM/2025/B/6839015 Panchkula: L1 ₹10,77,600 for 600 × 3 yrs = **₹599/yr** (−77%; L2 ₹10,79,400, L3 ₹11,85,600, all Seqrite) ([XV-012](https://tenderdekho.com/tender-detail/td-51Kunczgbg), government, M) | – | – |
| Cloud Standard / Advanced / Premium | Techjockey ₹1,600 / 1,800 / 2,050 (1 yr), ₹4,000 / 4,500 / 5,050 (3 yr), excl. tax; matches first-party on-prem MRP exactly, so near-first-party ([SQ-041](https://www.techjockey.com/detail/seqrite-endpoint-security-cloud), reseller, M) | AWS Premium **$24.99**/endpoint/12 mo; DLP pack $9.99; Sandbox $0.25 ([SQ-008](https://aws.amazon.com/marketplace/pp/prodview-7nesywndkqr7o)–[SQ-010](https://aws.amazon.com/marketplace/pp/prodview-7nesywndkqr7o), marketplace, H) | GeM Premium 1 yr **₹1,003**, min 25, MII 100%, MeitY-empanelled (−51% vs ₹2,050) ([SQ-012](https://mkp.gem.gov.in/endpoint-protection-platform-epp/seqrite-epp-cloud-premium-1-year/p-5116877-97367184472-cat.html), government, H); GeM Advanced 5 yrs ₹4,000 = ₹800/yr (−56% vs ₹1,800) ([XV-011](https://mkp.gem.gov.in/endpoint-protection-platform-epp/seqrite-epp-cloud-advanced-5-years/p-5116877-32011571558-cat.html), government, H) | – | – |
| XDR | Contact sales | – | NECTAR GeM XDR bid (21 Aug 2026): 120 endpoints, 3 yrs, estimate ₹335,881.20 = ₹2,799/3 yrs ≈ **₹933/yr** [calc]; bidders called it "significantly lower than the prevailing market rate" ([SQ-015](https://nectar.dst.gov.in/sites/default/files/Tenders/Bid%20Doc-XDR.pdf), government, M; [SQ-016](https://nectar.dst.gov.in/sites/default/files/Tenders/NECTAR%E2%80%99s%20response%20against%20Prebid%20meeting%20queries%20against%20Bid%20No.%20GEM2026B7888388%20%26%20GEM2026B7931697.pdf), H) | – | – |
| MDR, EDR, ZTNA, MDM, SOHO | not public; ZTNA shown as "$" / "$$$" ([SQ-029](https://www.seqrite.com/documents/en/datasheets/seqrite-ztna-datasheet.pdf), H) | – | no MDR line in the NECTAR bundle ([GM-021](https://nectar.dst.gov.in/sites/default/files/Tenders/NECTAR%E2%80%99s%20response%20against%20Prebid%20meeting%20queries%20against%20Bid%20No.%20GEM2026B7888388%20%26%20GEM2026B7931697.pdf), H) | – | – |
| NOVA Data Privacy Lite | ₹15,000 schema.org offer, 1–2 users, 1 or 3 yrs ([SQ-019](https://www.quickheal.co.in/seqrite-nova), list, M) vs "priced on request" on seqrite.com ([SQ-020](https://www.seqrite.com/seqrite-nova-data-privacy/), H), **conflict** | – | – | – | – |

**The GeM GEM/2024/B/5423227 arithmetic conflict, side by side.** The contract lines on the bid page reconcile exactly to **₹686 per licence for 1 year** (1,630 × ₹686 = ₹1,118,180) ([SQ-013](https://sigmatenders.com/tender/vLKLB72e4uhbpjdy1izqSt), M). The financial-evaluation block on the same page shows an L1 of ₹947,610.17, which divided by the 380-unit line gives **₹2,494** ([XV-013](https://sigmatenders.com/tender/vLKLB72e4uhbpjdy1izqSt), M; flagged non-reconciling in [SQ-014](https://sigmatenders.com/tender/vLKLB72e4uhbpjdy1izqSt), L). Neither number divides cleanly into the other; the ₹2,494 likely mixes line items, GST or a different edition. We treat ₹686 as the per-licence price and ₹2,494 as an upper bound, but both remain on record. A similar earlier slip on the Panchkula award (dividing by 501 instead of the stated quantity 600, giving ~₹2,150) was corrected to ₹599.

Seqrite has no US channel footprint: Vendr has only a stub listing ([GS-006](https://www.vendr.com/marketplace/seqrite), H), G2's "$6,000/yr" is probably mis-attributed ([GS-023c](https://www.g2.com/products/seqrite/pricing), L), and no GSA, CDW or Insight SKU surfaced. A PeerSpot reviewer cites ~$55 per licence per year ([SQ-056](https://www.peerspot.com/products/seqrite-endpoint-security-reviews), L). AWS $24.99 ≈ ₹2,050–2,200 at an assumed ₹82–88/USD, matching the ₹2,050 Premium MRP, which suggests one global list (our inference).

### History, 2020–2026

| Date | Change | Source |
|---|---|---|
| Aug–Oct 2020 | Four on-prem editions (DLP only in Enterprise Suite); cloud Standard/Advanced/Premium | [SQ-052](https://www.seqrite.com/seqrite-endpoint-security), H |
| FY22 | HawkkEye and HawkkHunt betas; CFO: "our products are already priced at premium … shift the market from cost conscious to premium products" | [SQ-046](https://www.quickheal.co.in/documents/investors/conference-call-transcript%E2%80%93q4fy22.pdf), H |
| 22 May 2023 | HawkkWatch MDR launched as XDR add-on | [SQ-025](https://cxotoday.com/press-release/seqrite-launches-managed-detection-and-response-service-hawkkwatch-mdr-a-round-the-clock-service-for-advanced-enterprise-cybersecurity-and-fast-response/), H |
| Sep 2023 / Jan 2024 | EPS 7.0 and 7.2 end of sale | [SQ-030](https://www.seqrite.com/documents/en/misc/seqrite-eps-7-0-end-of-life-announcement.pdf), [SQ-031](https://www.seqrite.com/documents/en/misc/seqrite-eps-7-2-end-of-life-announcement.pdf), H |
| Apr 2024 | M.Tech appointed India VAD; Hawkk names retired | [SQ-034](https://www.seqrite.com/newsroom/seqrite-partners-with-m-tech-solutions-to-empower-indian-enterprises-and-government-entities-with-advanced-cybersecurity/), [SQ-026](https://www.seqrite.com/newsroom/simplifying-cybersecurity-seqrite-unveils-refreshed-brand-identity/), H |
| Sep 2024 | GeM EPS Total renewal at ₹686 | [SQ-013](https://sigmatenders.com/tender/vLKLB72e4uhbpjdy1izqSt), M |
| Feb–Dec 2025 | MRP chart, 30%-off web prices and FastSpring checkout live, unchanged all year; EDR tier and DLP/sandbox add-ons appear | [SQ-004](https://www.seqrite.com/endpoint-security/), [SQ-005](https://www.seqrite.com/endpoint-security/), H |
| Nov 2025 | Panchkula GeM award at ₹599/endpoint/yr | [XV-012](https://tenderdekho.com/tender-detail/td-51Kunczgbg), M |
| Sep 2025 → Apr 2026 | Cloud then on-prem checkout and chart removed | [SQ-006](https://www.seqrite.com/endpoint-security/), [SQ-007](https://www.seqrite.com/endpoint-protection-cloud/), H |
| FY26 | Cloud share of EPP/EDR deployments ~20% → 40%; "tightened our control on the credit cycles with the partners, thereby impacting our top line" | [SQ-047](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q4-fy26.pdf), H |
| Aug 2026 | Government buys "EPS Cloud Premium + XDR Bundle" | [SQ-016](https://nectar.dst.gov.in/sites/default/files/Tenders/NECTAR%E2%80%99s%20response%20against%20Prebid%20meeting%20queries%20against%20Bid%20No.%20GEM2026B7888388%20%26%20GEM2026B7931697.pdf), H |
| Oct 2026 | New CEO: endpoint focus is "protecting the install base, improving renewals, and increasing profit" | [SQ-048](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q2-fy27.pdf), H |

No 2020–2024 price chart survives, and no 2025 list increase occurred. The edition skeleton has been stable since 2020; what moved is the route to market.

### Why ladder

**Why good-better-best on-prem editions instead of price moves?** (1) "we do not want to leave any customer and that is the reason we have a range of products … even in endpoint security" ([SQ-046](https://www.quickheal.co.in/documents/investors/conference-call-transcript%E2%80%93q4fy22.pdf)). (2) "in place of increasing price of any of the products our larger focus is to shift the market from cost conscious to premium products" ([SQ-046](https://www.quickheal.co.in/documents/investors/conference-call-transcript%E2%80%93q4fy22.pdf)). (3) ARPU "keeps on varying because the number of license sold … vary", so mix is the realisation lever. (4) Endpoint is mature; the goal is "protecting the install base, improving renewals, and increasing profit" ([SQ-048](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q2-fy27.pdf)). (5) Encryption, DLP and patching at the top turn the May 2027 DPDP deadline into an upgrade trigger (our inference).

**Why remove self-serve in 2025–26?** (1) Checkout and MRP disappeared between Sep 2025 and Apr 2026 ([SQ-006](https://www.seqrite.com/endpoint-security/), [SQ-007](https://www.seqrite.com/endpoint-protection-cloud/)). (2) The "30% off" web price (₹1,190 for Total) sat far above partner street (₹553–764), so the direct channel neither sold nor helped partners (our inference from SQ-004 vs SQ-035). (3) Partners are the route to market, and partner credit was being tightened at the same time ([SQ-047](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q4-fy26.pdf)); a published anchor that undercut nobody created friction (our inference). (4) Enterprise heritage: "for Enterprise product there is no MOP" ([SQ-049](https://www.quickheal.co.in/documents/investors/QHTL_Earnings_Call_Transcript_Q3FY19.pdf), L). (5) A sales-led CEO prioritises "channel discipline"; deal-by-deal pricing keeps discount control with sales (our inference).

**Why accept ₹600–1,000 on GeM?** (1) Government buys through GeM, and the listing advertises "MII 100%" and MeitY empanelment ([SQ-012](https://mkp.gem.gov.in/endpoint-protection-platform-epp/seqrite-epp-cloud-premium-1-year/p-5116877-97367184472-cat.html)). (2) L1 evaluation makes the "price drops" ([SQ-049](https://www.quickheal.co.in/documents/investors/QHTL_Earnings_Call_Transcript_Q3FY19.pdf)). (3) Government is ~20% of enterprise revenue. (4) Renewal bids name the brand and allow "no alternate products" ([SQ-016](https://nectar.dst.gov.in/sites/default/files/Tenders/NECTAR%E2%80%99s%20response%20against%20Prebid%20meeting%20queries%20against%20Bid%20No.%20GEM2026B7888388%20%26%20GEM2026B7931697.pdf)); all bidders were Seqrite resellers, so competition is intra-brand. (5) The government moat is installed-base lock-in, not price (our inference).

**Why only Cloud Premium on AWS at $24.99?** (1) To reach buyers who spend cloud commitments, supporting international growth (our inference). (2) One top-tier SKU keeps ARPU highest. (3) $24.99 ≈ the ₹2,050 Indian MRP, one global list (our inference). (4) Cloud share doubled to 40% and the Universal Agent enables cross-sell ([SQ-047](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q4-fy26.pdf), [SQ-053](https://www.seqrite.com/endpoint-protection-cloud/)). (5) Cloud avoids on-prem servers and on-ground support costs (our inference).

**Why separate EDR, XDR and MDR SKUs, with MDR requiring XDR?** (1) They are distinct layers; MDR began "as an add-on" ([SQ-025](https://cxotoday.com/press-release/seqrite-launches-managed-detection-and-response-service-hawkkwatch-mdr-a-round-the-clock-service-for-advanced-enterprise-cybersecurity-and-fast-response/)). (2) Management scales investment "as customer validation strengthens" ([SQ-048](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q2-fy27.pdf)), so separate SKUs make traction measurable. (3) Large buyers want one line item, hence the GeM EPS + XDR bundle. (4) On-prem buyers cannot attach cloud XDR, hence an on-prem EDR tier (our inference). (5) MDR analysts work XDR alerts, which guarantees the platform sale under every service sale (our inference).

### Buyer trade-offs

Buyers gain the lowest enterprise EPP price in this set (street ₹550–870, government ₹599–1,003), INR/GST invoicing, Make-in-India preference, on-prem or cloud choice, packs of 5 and one price for new and renewal. They lose transparency (every page says "Enquire"), clarity (conflicting edition tables; "Standard" means two things; reseller listings price Business above Total), migration freedom (7.x end of life) and refundability on AWS. Reviews are thin: G2 3.9 on 6 reviews, Gartner ~4.2 on 11–14 ([SQ-055](https://www.g2.com/products/seqrite/reviews), M). Worked TCO [calc, estimate]: 250 endpoints of EPS Total for 3 years cost **₹4,15,000** at street (10 × LT 25u × 3y), ₹5,14,500 at the ₹686 government rate, ₹7,08,750 at the 2025 website ceiling; 1,000 endpoints of Cloud Premium + XDR for a year cost ≈ **₹19.4 lakh** (GeM ₹10.03 lakh + NECTAR XDR ₹9.33 lakh), excluding unpriced MDR.

### India and SMB

Seqrite sells through Elite/Gold/Business partners (no margin percentages published, [SQ-033](https://www.seqrite.com/partner-program/), H), one India VAD (M.Tech, [SQ-034](https://www.seqrite.com/newsroom/seqrite-partners-with-m-tech-solutions-to-empower-indian-enterprises-and-government-entities-with-advanced-cybersecurity/), H), GeM resellers and e-commerce pack sellers. The gap between MRP and street implies a channel spread of roughly **55–62% off MRP** (Total ₹647 ex-GST vs ₹1,700; Business ₹564 vs ₹1,250) [calc]. After checkout's removal, the self-serve-like SMB routes are reseller packs and SOHO Total (≤100 endpoints).

---

## Five pricing archetypes now coexist, and every vendor runs at least two

Endpoint pricing moved through five archetypes, and none fully replaced the one before it. The table maps who uses which in December 2026.

| Archetype | How it works | CrowdStrike | Trend | Palo Alto | Microsoft | SentinelOne | Seqrite |
|---|---|---|---|---|---|---|---|
| Tiered per-endpoint bundles | Good/better/best per device per year | Go/Pro/Enterprise public | Core/Essentials/Pro (expressed in credits); Worry-Free per user | Prevent/Pro | DfB, MDE P1/P2 (per user) | Core → Enterprise public | SME → EDR on-prem; Cloud Std/Adv/Prem |
| Module à la carte | Base agent plus separately priced modules | Identity, SIEM, Exposure, Data Protection ([XV-008](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/718960/188222190397101-pricing-document-2024-04-29-1232.pdf), [XV-009](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/862741286724780-pricing-document-2026-01-08-1448.pdf)) | sandbox, data security, SAP | XTH, Host Insights, Forensics, ITDR, retention, forwarding | DVM $2; Defender for Servers | retention, Ranger, Identity, CNAPP | DLP, sandbox, ZTNA packs |
| Committed-spend credit pool | Prepaid pool drawn across modules | **Falcon Flex** (swap, new modules) | **TrendAI Flex** (only licence; expires; 85th-pct drawdown) | AES via Flex Credits only | – (EA/MCA commitments) | **SentinelOne Flex** | – |
| Suite-embedded | Security inside a productivity licence | – | – | XSIAM per employee includes endpoints | **E3/E5/E7, Business Premium** | – | – |
| Data / AI consumption | Per GB, per credit, per compute unit | NG-SIEM GB/day; Charlotte credits | Agentic SIEM 3 cr/GB; AI App Sec | $400/GB-day; compute units | Sentinel $/GB; Copilot SCU | Singularity Credits; AI SIEM ingest | – |
| Outcome / MDR per endpoint | Managed service per seat | Falcon Complete + warranty | Service One; WF Managed XDR | Unit 42 MDR = 228% of $70 | Defender Experts (1,500 min) | Wayfinder add-on | MDR add-on on XDR |

The dated sequence matters more than the taxonomy. North Carolina's 2019 statewide contract already priced CrowdStrike as AV-only / additional modules / all modules / managed service per endpoint ([XV-007a](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open), government, H). Palo Alto's February 2024 billings cut funded free "platformization" offers ([XV-022](https://www.cybersecuritydive.com/news/palo-alto-networks-share-drops-free-incentives/708080/), H). Security Copilot's April 2024 GA at $4/SCU-hour made AI a meter ([XV-019](https://techcommunity.microsoft.com/blog/securitycopilotblog/microsoft-copilot-for-security-is-now-generally-available/4101223), H). The July 2024 CrowdStrike outage turned discounts and free modules into retention tools, and its cost reappeared as "customer contraction" in Q3 FY27 ([XV-024](https://www.panabee.com/news/crowdstrike-earnings-q3-2027), M). Microsoft then folded Copilot into E5 (Nov 2025) and raised the suite (Jul 2026); Trend made credits mandatory (Jan 2026); SentinelOne metered agentic AI (Jun 2026). The direction is one-way: each vendor is turning the *module* decision into a usage decision and the *vendor* decision into one committed contract. Microsoft does it with suites, CrowdStrike and Trend with pools, Palo Alto with free product tied to platform commitment, SentinelOne with seat-plus-meters.

```mermaid
flowchart LR
  A["Per-device tiers<br/>(all vendors, 2015→)"] --> B["Suite inclusion<br/>MDE P1 in E3 (2021)<br/>Copilot in E5 (2025)"]
  A --> C["Committed credit pools<br/>Falcon Flex (Dec 2023)<br/>S1 Flex (mid-2025)<br/>TrendAI Flex only licence (Jan 2026)"]
  A --> D["Free-product platformization<br/>PANW (Feb 2024)<br/>CrowdStrike CCP (Jul 2024)"]
  C --> E["Data & AI meters<br/>Copilot SCU (Apr 2024)<br/>Purple credits (Jun 2026)<br/>Charlotte credits"]
  B --> E
  A --> F["Outcome / MDR per endpoint<br/>Complete + warranty; Unit 42 = 228%"]
  G["Seqrite 2026:<br/>tiers + add-ons only;<br/>no pool, no AI meter, MDR unpriced"]:::s
  A -.-> G
  classDef s fill:#fde2e2,stroke:#c00;
```

---

## A normalised ladder shows a 3–10× global spread and a 10–25× India gap

To compare like with like, we define four rungs and price each vendor's cheapest public route at **annual list, USD, per endpoint (Microsoft per user, assuming one device per user)**. All totals are **estimates [calc]**: price × devices, before discount. Rung definitions: **EPP** = prevention-only; **EDR** = cheapest SKU with EDR; **XDR** = EDR plus identity and/or email coverage; **MDR** = EDR plus the vendor's (or a priced partner's) 24/7 managed service. Assumptions are listed beneath the table.

| Vendor | Rung basis (per endpoint/yr) | 50 devices | 250 devices | 1,000 devices |
|---|---|---|---|---|
| **EPP** | | | | |
| CrowdStrike | Go $59.99 at 50 (cap 100); Pro $99.99 above ([CS-001](https://www.crowdstrike.com/en-us/pricing/), list, H) | $3,000 | $24,998 | $99,990 |
| Trend | Core 45 credits × $1 ([TM-002](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-req-for-apps-services), [TM-015](https://aws.amazon.com/marketplace/pp/prodview-u2in6sa3igl7c), estimate, H) | $2,250 | $11,250 | $45,000 |
| Palo Alto | Prevent $40 ([PA-023](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf), government-list, H); 50 may be below the 200-endpoint retention minimum | $2,000 | $10,000 | $40,000 |
| Microsoft | MDE P1 $3 × 12 = $36 ([MS-049](https://o365hq.com/blog/defender-for-business-vs-defender-for-endpoint-plan-1-vs-plan-2-which-one-for-your-size), reseller, M) | $1,800 | $9,000 | $36,000 |
| SentinelOne | Core $69.99 ([S1-001](https://www.sentinelone.com/platform-packages/), list, H); list applies to 5–100 | $3,500 | $17,498 | $69,990 |
| Seqrite | EPS Total MRP ₹1,700 ≈ $19.32 ([SQ-004c](https://www.seqrite.com/endpoint-security/), list, H, withdrawn 2026) | ₹85,000 ≈ $966 | ₹4,25,000 ≈ $4,830 (no slab; 51–100 web ₹1,120 gives ₹2,80,000) | ₹17,00,000 ≈ $19,318 (quote only) |
| **EDR** | | | | |
| CrowdStrike | Enterprise $184.99 | $9,250 | $46,248 | $184,990 |
| Trend | Essentials 65 credits | $3,250 | $16,250 | $65,000 |
| Palo Alto | Pro EP $70 ([PA-024](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf), H) | $3,500 | $17,500 | $70,000 |
| Microsoft | Defender for Business $36 (≤300 users); MDE P2 $62.40 at 1,000 ([MS-002](https://www.microsoft.com/en-us/security/business/endpoint-security/microsoft-defender-business), H; [MS-050](https://secureframe.com/marketplace/microsoft/microsoft-defender-for-endpoint-p2/commercial), M) | $1,800 | $9,000 | $62,400 |
| SentinelOne | Complete $179.99 ([S1-003](https://www.sentinelone.com/platform-packages/), H) | $9,000 | $44,998 | $179,990 |
| Seqrite | EDR edition and EDR Cloud: **not public** | – | – | – |
| **XDR** | | | | |
| CrowdStrike | Enterprise $184.99 + Identity Threat Protection £46 ≈ $59.80 = $244.79 ([XV-009](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/862741286724780-pricing-document-2026-01-08-1448.pdf), government-list, H) | $12,240 | $61,198 | $244,790 |
| Trend | Essentials 65 + Email & Collaboration Essentials 50 = 115 credits ([TM-067](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-req-for-apps-services), H) | $5,750 | $28,750 | $115,000 |
| Palo Alto | Pro $70 + ITDR $40 = $110 ([PA-009](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf), H; ITDR unit not stated) | $5,500 | $27,500 | $110,000 |
| Microsoft | Defender Suite $12 × 12 = $144 on top of E3 (MDE P2 + MDO P2 + MDI + MDCA + Entra P2) ([MS-012a](https://www.microsoft.com/en-us/security/microsoft-defender-pricing), H) | $7,200 | $36,000 | $144,000 |
| SentinelOne | Commercial $229.99 (adds ITDR, 90-day retention, managed hunting) ([S1-004](https://www.sentinelone.com/platform-packages/), H) | $11,500 | $57,498 | $229,990 |
| Seqrite | Cloud Premium GeM ₹1,003 + XDR NECTAR estimate ₹933 = ₹1,936 ≈ $22.00 ([SQ-012](https://mkp.gem.gov.in/endpoint-protection-platform-epp/seqrite-epp-cloud-premium-1-year/p-5116877-97367184472-cat.html), H; [SQ-015](https://nectar.dst.gov.in/sites/default/files/Tenders/Bid%20Doc-XDR.pdf), M) **(government, not list)** | ₹96,800 ≈ $1,100 | ₹4,84,000 ≈ $5,500 | ₹19,36,000 ≈ $22,000 |
| **MDR** | | | | |
| CrowdStrike | Complete: G-Cloud £240 ≈ $312 (50-ep basis) ([CS-030](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92299/878511377697716-pricing-document-2026-01-09-1217.pdf), H); AWS $325.36, min 299 ([CS-083](https://aws.amazon.com/smart-business/solutions/crowdstrike-falcon-complete-for-smbs), M) | $15,600 (+ support ≥£12k) | $78,000 (G-Cloud) or $97,283 (AWS, 299 min) | $325,360 |
| Trend | Essentials $65 + legacy Managed XDR for Users $37.99 = $102.99 ([TM-037](https://cdw.com/product/trend-micro-managed-xdr-detection-and-response-for-users-advanced-subscri/6020230), reseller, M; L as an MDR proxy) | $5,150 | $25,748 | $102,990 |
| Palo Alto | Pro $70 + Unit 42 MDR $160 borrowed from the XSIAM SKU ([PA-029](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf), H; XDR MDR is quote-only) | $11,500 | $57,500 | $230,000 |
| Microsoft | Own MDR unavailable <1,500 seats. Partner route: DfB/P2 + G-Cloud partner MDR £4.40/mo ≈ $68.64/yr ([GI-015](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92809/231310329406131-pricing-document-2026-01-19-1648.pdf), H) | $5,232 | $26,160 | $131,040 (P2; partner rate would fall toward £2.39) |
| SentinelOne | Complete $179.99 + Wayfinder estimate $17–50 ([S1-056](https://mdrcost.com/sentinelone-vigilance), L) | $9,850–11,500 | $49,250–57,500 | $197,000–230,000 |
| Seqrite | MDR **not public** | – | – | – |

Assumptions: USD/GBP 1.30 and ₹88/USD (both assumed, not sourced); one device per Microsoft user; list prices before any volume discount, so 1,000-device figures overstate what anyone pays; CrowdStrike Go cannot be bought above 100 devices; Microsoft DfB and Business Premium stop at 300 users; Palo Alto's figures are government-file list prices because PANW publishes none.

**What the ladder says.** At EDR, the global spread is roughly 5× (Microsoft DfB $36 to CrowdStrike $184.99), and at MDR roughly 3× ($103 to $325). CrowdStrike and SentinelOne cluster at the top of every rung; Trend and Palo Alto sit 60–65% lower at list; Microsoft is cheapest wherever its caps allow. The list ladder overstates real spread at volume because discounting is asymmetric. Microsoft and Palo Alto hold within 2–6% of list on GSA ([GS-018](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8defender%20for%20endpoint&db=0&searchType=0), [GS-016](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8cortex%20xdr&db=0&searchType=0), H), while CrowdStrike, SentinelOne and Trend drop 40–80% at their largest tiers ([GS-012](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8crowdstrike%20falcon%20enterprise&db=0&searchType=0), [GS-013](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8sentinelone%20singularity&db=0&searchType=0), [GS-017](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8trend%20micro%20vision%20one&db=0&searchType=0), H). At 1,000+ endpoints in US public sector, CrowdStrike EDR-class bundles land near **$20–40** ([GI-010](https://www.insight.com/content/dam/insight/en_US/pdfs/ips/Texas-Docs/dir-cpo-4877/CrowdStrike-20260600.pdf), [XV-007a](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open)), which is inside Microsoft's range. Contract-level Vendr savings cluster at **10–16% for every vendor** (Microsoft 9.77%, CrowdStrike 14.21%, PANW 14.39%, SentinelOne 15.71%; [GS-001](https://www.vendr.com/marketplace/crowdstrike)–[GS-005](https://www.vendr.com/marketplace/microsoft), M), which is discount off first quote, not off list.

Seqrite's position is categorically different: its government XDR bundle (≈$22) costs less than any global vendor's EPP at list, and its EPS street price (₹647 ≈ $7.35) is a fifth of Microsoft's $36 P1. The comparison that matters for Seqrite is therefore not price level but **ladder completeness**: two of its four rungs (EDR, MDR) have no price anywhere.

---

## MDR clusters at $100–340 and AI has converged on "allowance plus meter"

**MDR.** None of the six vendors publishes a US list price for its own MDR. The hard numbers come from frameworks, marketplaces and resellers, with independent MDR specialists as benchmarks ([GM-001](https://www.huntress.com/pricing)–[GM-009](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/703146/683138739291051-pricing-document-2025-07-31-1125.pdf)):

| Offering | Published price | ≈ per endpoint/yr | Type, confidence | Minimum / inclusions |
|---|---|---|---|---|
| CrowdStrike Falcon Complete | £240/endpoint/yr | ~$312 | government, H ([GM-025](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92299/878511377697716-pricing-document-2026-01-09-1217.pdf)) | 2-yr, 50 ep; warranty $1M/$2M |
| CrowdStrike Falcon Complete | $325.36 | $325 | marketplace, M ([CS-083](https://aws.amazon.com/smart-business/solutions/crowdstrike-falcon-complete-for-smbs)) | 299 endpoints |
| CrowdStrike managed service (NC) | ≤$131.25 | $131 | government, M ([CS-031](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open)) | 300; ~3.7× the $35.75 software ceiling |
| Palo Alto Unit 42 MDR (XSIAM EP) | $160 | $160 + licence | government, H ([PA-029](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf)) | 228% of $70 Pro list |
| Trend WF Managed XDR (SMB) | $93.99/user | $94 incl. XDR | reseller, M ([TM-035](https://www.cdw.com/product/trend-wf-mgd-xdr-251-users/6603284)) | ~$20 over WF XDR |
| Trend legacy Managed XDR for Users Adv. | $37.99/user | $38 + licence | reseller, M ([TM-037](https://cdw.com/product/trend-micro-managed-xdr-detection-and-response-for-users-advanced-subscri/6020230)) | 251–500 band |
| Microsoft Defender Experts Suite | not public | – | fact, H ([MS-012e](https://www.microsoft.com/en-us/security/microsoft-defender-pricing)) | 1,500 seats + E5; up to 66% off in 2026 |
| Partner MDR on Defender (UK) | £4.40 → £2.39/endpoint/mo | ~$37–69 + licence | government, H ([GI-015](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92809/231310329406131-pricing-document-2026-01-19-1648.pdf)) | £1,350 setup |
| SentinelOne Wayfinder | private offer; est. $17–50 | $17–50 + licence | estimate, L ([S1-056](https://mdrcost.com/sentinelone-vigilance)) | add-on to Commercial/Enterprise |
| Seqrite MDR | not public | – | fact, H ([SQ-024](https://www.seqrite.com/managed-detection-and-response-mdr/)) | requires XDR; 6 h / 24 h SLAs |
| Sophos MDR | $239.64/user/yr | $240 | marketplace, H ([GM-003](https://aws.amazon.com/marketplace/pp/prodview-bdwmjj56pnzp2)) | Sophos XDR is $136.60 |
| Red Canary | $120/endpoint/yr | $120 | marketplace, H ([GM-005](https://aws.amazon.com/marketplace/pp/prodview-tch7tslmgofry)) | 36-mo terms up to 67% off |
| Huntress Managed EDR | $8.99/endpoint/mo | $108 | list, H ([GM-001](https://www.huntress.com/pricing)) | 50 seats, 12 mo, 24/7 SOC |
| eSentire Atlas | $17 / $24 / $28 per user/mo | $204–336 | list, H ([GM-008](https://shop.esentire.com/)) | 10 users + $2,500/yr launch fee |
| Arctic Wolf MDR Basic | $44,000/yr up to 100 users | ~$440 at 100 | marketplace, H ([GM-004](https://aws.amazon.com/marketplace/pp/prodview-7zolgtzc72onc)) | package |
| Sophos MTR Advanced on NC 208M | $55.94 + EDR $18.01 | $74 all-in | government, H ([GI-005](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open), [GI-003](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open)) | requires Intercept X with EDR |

MDR scales by volume and term, not tiers, and **seat minimums are the real gate**: CrowdStrike 50–300, Microsoft 1,500, Huntress 50, eSentire 10. CrowdStrike sits at the top of a $108–336 market and is the only one with a published breach warranty. Palo Alto's percentage pricing means every licence discount flows into MDR. Microsoft deliberately leaves sub-1,500-seat MDR to partners, who sell it in the UK at £2–4 per endpoint per month. Seqrite's lack of a public MDR price is not a gap against CrowdStrike US, Microsoft or SentinelOne, which are equally quote-only, but it trails CrowdStrike's framework transparency and Trend's reseller-priced SMB MDR.

**AI.** Every vendor with an AI assistant has moved to *free allowance plus metered overage* ([GM-013](https://go.crowdstrike.com/charlotte-ai-50-free-credits.html), [GM-019](https://cortex-docs.paloaltonetworks.com/cortex-agentix/configure-cortex-agentix/data-management/manage-compute-units), [GM-026](https://www.microsoft.com/en-us/security/pricing/microsoft-security-copilot/), H):

| Vendor / AI | Model | Published rate | Allowance |
|---|---|---|---|
| CrowdStrike Charlotte AI / Agentic SOAR | AI credits | none; CDW "$87.99 per licence" conflicts ([CS-051](https://www.cdw.com/product/crowdstrike-charlotte-ai-subscription-license-1-license/7868569), L) | 50 free credits/month for Insight XDR, NG-SIEM etc.; NG-SIEM allotment by ingest ([GM-013](https://go.crowdstrike.com/charlotte-ai-50-free-credits.html), [CS-070](https://www.crowdstrike.com/en-us/platform/charlotte-ai/agentic-soar/pricing/), H) |
| SentinelOne Purple AI | assistant bundled from Complete; agentic investigations metered | 80 credits; overage $3.60/10 = **$28.80 per investigation** ([S1-025](https://www.sentinelone.com/notice/purple-ai/), H) | trial to 15 Aug 2026; prepaid credits expire after 12 months |
| Microsoft Security Copilot | SCU-hours | **$4 provisioned, $6 overage/PAYG** ([MS-017](https://prices.azure.com/api/retail/prices?$filter=contains(productName,'Security Copilot')), [MS-017a](https://prices.azure.com/api/retail/prices), H) | E5/E7: 400 SCU/month per 1,000 users, cap 10,000 ([MS-023a](https://www.microsoft.com/en-us/security/pricing/microsoft-security-copilot), H) |
| Palo Alto AgentiX / XDR ONE | compute units | XDR CU $150, min 50 ([PA-013](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf), H); no AgentiX $ rate | free yearly CU quota by licence size; CUs consumed only by XQL today ([GM-019](https://cortex-docs.paloaltonetworks.com/cortex-agentix/configure-cortex-agentix/data-management/manage-compute-units), H) |
| Trend Companion | inside credits; no separate price | Agentic SIEM 3 cr/GB; AI App Security 600–800 credits ([TM-061](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-req-for-apps-services), H) | not found |
| Seqrite | no AI-assistant SKU or price found | – | – |

Where a rate is visible, one agentic investigation costs tens of dollars, which is why meters, not seats, are the AI monetisation vehicle: inference cost is variable, and both SentinelOne's 10-K and Trend's Q2 2026 guidance cut name AI cost as a margin risk. Seqrite and Trend share the "no separate AI price" position, so this is not a pricing gap for Seqrite against Trend; against CrowdStrike, the gap is capability, not price.

---

## Government and India evidence: the only hard prices sit far below list

Public procurement is the only place non-list prices surface reliably, and it is where the largest discounts appear.

| Jurisdiction / vehicle | Vendor / SKU | Price | vs vendor list | Source |
|---|---|---|---|---|
| US NC 208M (DLT) | CrowdStrike AV only / additional modules / all modules / managed | $5.25 / $18.25 / $35.75 / $131.25 per endpoint/yr | all-modules −81% vs Enterprise | [XV-007a](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open), government, H |
| US NC 208M (SHI) | Sophos Good / Better / Best (EDR) | $4.90 / $8.88 / $18.01; MTR Std/Adv add-on $23.57 / $55.94 | Best ≈34% of reported $53 list | [GI-001](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open)–[GI-005](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open), H |
| US NC 208M (SHI) | Trellix MVISION Std / EDR 7-day / EDR Premium 90-day | $17.44 / $23.78 / $63.99 | – | [GI-006](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open), H |
| US NC 208M (Carahsoft) | Symantec SES Complete / SEP 1–99 | $78.13 / $19.60 | – | [XV-007c](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open), H |
| US Texas DIR minimum discounts | CrowdStrike 11–15%; SentinelOne 10% (MDR 5%); Palo Alto 28% products / 12% SaaS; Trend 5% | floors, not street | – | [GI-008](https://www.insight.com/content/dam/insight/en_US/pdfs/ips/Texas-Docs/DIR-CPO-4877AppendixCPricingIndex.pdf), [GI-011](https://www.presidio.com/wp-content/uploads/2023/07/DIR-CPO-4859_Appendix_C_Pricing_Index_per_Amendment_1.pdf), [GS-020](https://www.presidio.com/wp-content/uploads/2024/12/DIR-CPO-5532_Appendix_C_Pricing_Index.pdf), H |
| US GSA Advantage | CrowdStrike, SentinelOne, Cortex, Trend, MDE tiered SKUs | see vendor chapters | MS/PANW −2 to −6%; CS/S1/TM up to −60 to −87% | [GS-012](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8crowdstrike%20falcon%20enterprise&db=0&searchType=0)–[GS-019](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8falcon%20complete&db=0&searchType=0), H |
| US DoD ESI BPAs | CrowdStrike 2.4% off GSA; Trend 5.4% off GSA; "negotiated per Opportunity" | – | – | [CS-032](https://static.carahsoft.com/concrete/files/6217/7257/1482/Carahsoft_ESI_Reference_External_Guide_-_Crowdstrike.pdf), [TM-046](https://static.carahsoft.com/concrete/files/3517/8351/5704/Carahsoft_ESI_Reference_External_Guide_-_Trend_Micro.pdf), H |
| UK G-Cloud 15 | CrowdStrike Complete £240; PANW full price file; Defender for Business £27.60; MDE P1 £36.30 / P2 £63 (CSP cap) | – | – | [CS-030](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92299/878511377697716-pricing-document-2026-01-09-1217.pdf), [PA-023](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf), [GI-013](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/719953/200118919256409-pricing-document-2026-01-21-1449.pdf), [GI-014](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92245/994159933326165-pricing-document-2026-01-29-1438.pdf), H/M |
| India GeM catalogue | Seqrite Cloud Premium 1 yr ₹1,003; Cloud Advanced 5 yr ₹4,000 (₹800/yr) | −51% / −56% vs MRP | – | [SQ-012](https://mkp.gem.gov.in/endpoint-protection-platform-epp/seqrite-epp-cloud-premium-1-year/p-5116877-97367184472-cat.html), [XV-011](https://mkp.gem.gov.in/endpoint-protection-platform-epp/seqrite-epp-cloud-advanced-5-years/p-5116877-32011571558-cat.html), H |
| India GeM catalogue | Kaspersky Endpoint Security for Business Select ₹500 vs MRP ₹1,599 (min 10) | −69% | – | [GI-025](https://org.gem.gov.in/cart/cart_global/directBuy/746072), marketplace, L |
| India GeM awards | Seqrite Enterprise Suite 3 yr ₹599/yr (Panchkula 2025); Seqrite EPS Total ₹686 (or ₹2,494 per conflicting L1, 2024); unbranded "Total Security" RA ₹497/user (2025); K7 Total Security ₹670/user (2019) | – | – | [XV-012](https://tenderdekho.com/tender-detail/td-51Kunczgbg), [SQ-013](https://sigmatenders.com/tender/vLKLB72e4uhbpjdy1izqSt)/[XV-013](https://sigmatenders.com/tender/vLKLB72e4uhbpjdy1izqSt), [GI-026](https://bidplus.gem.gov.in/bidding/bid/getBidResultView/7402178/participated), [GI-027](https://tenderkart.in/tender/931db27a-5ede-4a0b-bf1a-7c1a45d531df), M/L |
| India GeM bids, no price | Trend Apex One (ECGC, ECIL); M365 + Defender (Ministry of Coal); vendor-neutral EDR tenders with local-content rules | – | – | [TM-058](https://main.ecgc.in/wp-content/themes/pcwebecgc/images/pcECGPagePDF/Tenders/Endpoint%20Solution-%20Tender%20antivirus.pdf), [GI-028](https://tenderkart.in/tender/19468443-a80c-4cd6-8cab-8bd77a3b76a6), [S1-051](https://bidplus.gem.gov.in/bidding/bid/showCatalogue/B6laQ1O3f97Rd0KVQfetEWFs8YqVGB3kK1dECQdp2q4), M/L |

**India's price stack.** Only Microsoft and (until 2026) Seqrite published INR prices. The rest is partner-indicative:

| Vendor / product | INR per endpoint/user per year | Type, confidence |
|---|---|---|
| GeM awards for EPP / total security | ₹497–686 | government, M/L |
| Seqrite street (EPS Business/Total) | ₹553–870 incl. GST | reseller, M ([SQ-035a](https://ltonlinestore.com/25-User-3-Year-Seqrite-Endpoint-Business-Edition-p109857255), [SQ-035b](https://ltonlinestore.com/25-User-1-Year-Seqrite-Endpoint-Total-Edition-p109857261)) |
| K7 Endpoint / Enterprise / Total Security for Business | ₹500–1,200 / ₹800–1,800 / ₹1,100–2,400 by band | reseller, L ([GI-022](https://cloudfysystems.com/blog/k7-endpoint-security-pricing-india-2026)) |
| Kaspersky Select | ₹450–1,800 | marketplace, L ([GI-025](https://org.gem.gov.in/cart/cart_global/directBuy/746072)) |
| eScan | ₹600–2,869 per piece | reseller, L ([GI-024](https://www.pcquest.com/review/escan-corporate-360-antivirus-review)) |
| Seqrite MRP (2025) | ₹950–2,550 (1 yr) | list, H ([SQ-004a](https://www.seqrite.com/endpoint-security/)) |
| Trend Worry-Free / WFS Advanced | ₹950–1,500 / ₹1,500–2,000 | reseller, L ([TM-056](https://cloudfysystems.com/blog/trend-micro-pricing-india-2026)) |
| Sophos Intercept X Advanced (10–25 devices) | ₹2,500–4,500 | reseller, L ([GI-019](https://cloudfysystems.com/blog/sophos-intercept-x-pricing-india-2026)) |
| Microsoft Defender for Business | ₹3,000 + GST | list, H ([MS-036](https://www.microsoft.com/en-in/security/pricing/small-medium-business)) |
| CrowdStrike Go / Pro / Enterprise | ~₹5,600 / ~₹9,300 / ~₹17,200 | estimate, L ([CS-091](https://ogma.in/blog/crowdstrike-falcon-pricing-in-india-2026-falcon-go-vs-pro-vs-enterprise-vs-elite-compared)) |
| SentinelOne Complete | ≈₹15,000 at assumed ₹84/USD (no INR price found) | estimate |
| Palo Alto Cortex | no INR price; "formal INR quotations" on request | fact, L ([PA-067](https://cloudfysystems.com/blog/palo-alto-reseller-partner-india)) |

Indian government price discovery for EPP sits at **₹500–700**, well under every vendor MRP, and several resellers bidding the same Seqrite SKU (L1/L2 within 0.2%) shows GeM compresses channel margin, not just vendor price. GeM's local-content rules (Class 1 ≥50%, Class 2 ≥20%) and MII preference structurally disadvantage CrowdStrike, SentinelOne and Palo Alto in Indian public tenders; no GeM award naming any of them was found. Trend appears in PSU installed bases; Microsoft in M365 bundles. Global list prices are 6–25× Indian government levels, so global vendors reach Indian SMB and government mainly through deep discounts, distributors (Redington for CrowdStrike and SentinelOne) and MSSPs.

---

## What this means for Seqrite: price the ladder, not the seat

The evidence points to five specific moves, each tied to a competitor fact rather than to a general "be transparent" argument. Every claim below was tested against CrowdStrike and Trend specifically.

**1. Publish a four-rung INR ladder that ends in MDR, and keep it public.** CrowdStrike's public $60–185 ladder plus "contact sales" Complete is the template buyers already know, and Microsoft publishes full INR prices ([MS-036](https://www.microsoft.com/en-in/security/pricing/small-medium-business)). Trend withdrew its last public SMB list between Dec 2024 and Dec 2026 ([TM-042](https://shop.trendmicro.com.au/smb/Default.asp)) and has no INR price. Seqrite pulled its own chart for a defensible reason: its "30% off" web price sat 55–60% above partner street ([SQ-004](https://www.seqrite.com/endpoint-security/) vs [SQ-035b](https://ltonlinestore.com/25-User-1-Year-Seqrite-Endpoint-Total-Edition-p109857261)). The fix is to publish **street-realistic** prices (≈₹650–900 for an EPP rung) rather than MRP, so the public price helps partners close instead of undercutting nobody. A price ladder is a gap against CrowdStrike, not against Trend; against Trend it is an *advantage* Seqrite can own.

**2. Price MDR as a visible rung, with a seat minimum and a multiplier.** CrowdStrike's MDR runs ~1.8× its EDR list; Palo Alto's is a fixed 228% of the licence; Trend's SMB managed tier is ~$20/user over XDR. In India, a rung at roughly 1.5–2.5× Seqrite's XDR bundle (₹1,936 government) would still sit far below any global MDR while lifting ARPU per endpoint 2–3× (our inference). The NECTAR bundle contains no MDR line ([GM-021](https://nectar.dst.gov.in/sites/default/files/Tenders/NECTAR%E2%80%99s%20response%20against%20Prebid%20meeting%20queries%20against%20Bid%20No.%20GEM2026B7888388%20%26%20GEM2026B7931697.pdf)), so government is the first place to attach it. CrowdStrike's warranty and Microsoft's 1,500-seat floor leave the 50–1,000-seat Indian buyer without a priced, India-run MDR.

**3. Offer "predictable credits", not credits.** Falcon Flex and TrendAI Flex show that a pooled commitment raises expansion: CrowdStrike's reflex lifts ARR 26% and standard-to-Flex conversion adds 40%+ ([CS-024](https://www.fool.com/earnings/call-transcripts/2026/03/03/crowdstrike-crwd-q4-2026-earnings-transcript/), [CS-025](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000029/crwd-20260826xex991.htm)); Trend's NRR is 119%. The documented buyer pain is opacity, expiry and drift ("hard to know exactly which apps will use how many credits", [TM-016](https://www.techradar.com/pro/trend-vision-one-review)). A Seqrite pool for multi-product accounts (EPP + XDR + ZTNA + Data Privacy via the Universal Agent) with a published INR credit rate, no monthly drawdown surprises and carry-over of a share of unused value would differentiate directly against Trend, its most likely collision in Indian BFSI and government (our inference).

**4. Keep the government moat, but stop treating GeM prices as the ceiling.** GeM awards at ₹599–686 are set by intra-brand reseller competition on brand-named renewals ([XV-012](https://tenderdekho.com/tender-detail/td-51Kunczgbg), [SQ-016](https://nectar.dst.gov.in/sites/default/files/Tenders/NECTAR%E2%80%99s%20response%20against%20Prebid%20meeting%20queries%20against%20Bid%20No.%20GEM2026B7888388%20%26%20GEM2026B7931697.pdf)); bidders already complain estimates sit below market. Adding priced XDR and MDR catalogue lines on GeM converts the installed-base lock-in into ARPU, which matters because GeM's L1 history tool will keep pushing EPP prices toward historical lows ([XV-011](https://mkp.gem.gov.in/endpoint-protection-platform-epp/seqrite-epp-cloud-advanced-5-years/p-5116877-32011571558-cat.html)).

**5. Use the Microsoft caps and the SMB gaps.** Defender for Business at ₹3,000/user/yr costs more per seat than Seqrite street and stops at 300 users; MDE P1 has no EDR; Microsoft MDR starts at 1,500 seats. CrowdStrike Go stops at 100 devices and costs ~₹5,600. The 50–1,000-seat Indian firm on Business Basic/Standard or E3 has no affordable EDR-plus-monitoring offer from either global anchor, and Trend serves it only through Worry-Free resellers at ₹1,000–2,000 without a priced managed tier in India. That is the segment a public Seqrite ladder targets first.

Seqrite should **not** copy three things: monthly-drawdown expiring credits (Trend's main complaint), percentage-of-list MDR that lets list inflation drive service price (Palo Alto's model depends on an enterprise discount culture Seqrite's channel does not have), or hidden retention upsells (Trend's 180-day Workbench is generous; SentinelOne's 14-day Complete is a known irritant). And it should keep on-prem EDR as a deliberate differentiator, since Trend's Flex explicitly excludes on-prem ([TM-012](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-what-is-trendai-flex-faq)) and CrowdStrike is cloud-only.

---

## Conclusion

The research changes the frame from "global vendors are expensive and opaque" to something sharper: global vendors publish *anchors* and earn on *commitments*. CrowdStrike's public prices have not risen since 2023, Palo Alto's $70 has not moved since at least 2024, Microsoft's security SKUs stayed flat through a suite increase, and SentinelOne raised only the rung where it bundled AI. Revenue growth came from pools, meters, multipliers and suites. That model works because the marginal cost of switching on another module on an installed agent is near zero while the customer's switching cost rises with each module. Seqrite already has the installed agent (the Universal Agent) and the modules; what it lacks is the commercial wrapper and the visible top rung.

The second insight is that India inverts the transparency game. In the US and UK the hard prices are in government files; in India the government file *is* the price, and it is Seqrite's. Seqrite's 2026 retreat to "Enquire" moved it toward Trend's opacity at the very moment Trend's credits are its competitors' most-cited weakness. A street-realistic public INR ladder, a priced MDR rung, and a predictable credit pool for multi-module accounts would let Seqrite compete on the dimension where global vendors are structurally weak in India, rather than on unit price, where it already wins and gains nothing more by winning harder.

---

## Appendix: evidence and method

### Confidence and labelling rules

**H** = vendor primary source (pricing page, docs, SEC/exchange filing, earnings transcript, vendor-filed government price file) or two independent secondaries that agree. **M** = one credible secondary (reseller listing, Vendr, trade press) or a primary seen only through a search summary or archive snippet. **L** = forum post, aggregator, anecdote, search snippet, or a page that could not be loaded. Price types follow the register's `price_type` field: list, marketplace, government, reseller, street, estimate (Vendr pages are registered as *street* in round 1 and *marketplace* in round 2; the report shows both as recorded). **[calc]** marks our arithmetic; **our inference** marks reasoning no source states. FX rates (1.30 USD/GBP; ₹84–88/USD) are assumptions. Conflicts are kept side by side rather than resolved by averaging: Vendr medians across rounds (CrowdStrike $55,106 / $55,300 / $55,892; SentinelOne $25,382 / $25,635 / $28,474; PANW $41,045 / $47,025; Trend $30,132 / $43,277); Seqrite GeM GEM/2024/B/5423227 (₹686 vs ₹2,494); Microsoft Business Premium ($22 vs Heise $24.50); MDE P2 GCC ($6.30 vs $6.24); Forrester TEI E5 Security ($54.75/yr vs ~$144 list); Trend Vision One ARR ($796M vs SaaS $564M); SentinelOne AWS PAYG ("cancel any time" vs "non-cancellable"); Seqrite NOVA (₹15,000 vs "on request"). Trend's **"One License. Infinite Access."** slogan was observed live on trendaisecurity.com/en/platform/flex-licensing in the user's Chrome during the earlier case-study session; the automated pass did not retrieve that page, which is a retrieval miss, not evidence of absence.

Registers: `research/pricing/sources_crowdstrike.csv` (CS-), `sources_trend.csv` (TM-), `sources_paloalto.csv` (PA-), `sources_microsoft.csv` (MS-), `sources_sentinelone.csv` (S1-), `sources_seqrite.csv` (SQ-), `sources_crossvendor.csv` (XV-), `sources_gapfill_mdr_ai.csv` (GM-), `sources_gapfill_india_gov.csv` (GI-), `sources_gapfill_street.csv` (GS-); local copies under `research/pricing/evidence/`.

### Source channels searched, hits and misses

| Channel | CrowdStrike | Trend | Palo Alto | Microsoft | SentinelOne | Seqrite |
|---|---|---|---|---|---|---|
| Vendor pricing page / docs | Hit (pricing, FAQ, terms, Flex, identity, SOAR) | Hit (credit rate card, drawdown, FAQ, PAYG); no $ on site | Miss (no price page); docs hit for mechanics | Hit (en-us/en-in pricing, Learn, Product Terms) | Hit via Wayback (live site bot-blocked) | Hit (matrix); price chart only via Wayback 2025 |
| Wayback history | Hit 2019–2026 | Hit AU shop 2021–24 | Miss (no page exists) | Hit DfB 2022–2026; MDE pages no price | Hit 2020–2026 | Hit 2020, 2025; 2024 unreadable |
| Earnings / filings | Hit (8-K, transcripts, proxy) | Hit (Q2/Q3 2026 releases) | Hit (press releases, Q1 FY27 transcript); IR PDFs 403 | Partial (2023 revenue only) | Hit (10-K, 10-Q, transcripts) | Hit (Q4 FY22, Q4 FY26, Q2 FY27 transcripts) |
| AWS Marketplace | Hit (private offers, PAYG, Smart Business) | Hit ($1.00/credit; PAYG) | Miss (no public table) | n/a (Azure meters used) | Hit (PAYG $13/mo; AI SIEM) | Hit ($24.99) |
| Azure / GCP Marketplace | Azure no price; GCP not checked | Azure JS-only; GCP none | Not found | Azure Retail Prices API hit | Not checked in depth | None found |
| UK G-Cloud | Hit (G-Cloud 14/15) | Partial (G-Cloud 14 snippets; 15 no price) | Hit (full price files 14/15; KHIPU quote); 13 XML error | Hit (G-Cloud 15 partner sheets) | Miss (14 snippet only; 15 none) | n/a |
| US GSA Advantage | Hit (round 2) | Hit (round 2) | Hit (round 2) | Hit (round 2) | Hit (round 2) | No SKU |
| US state contracts (NC 208M, Texas DIR) | Hit (NC, Texas MSRP file) | Texas 5% only | Texas % only | Not found | Texas % only; absent from NC | n/a |
| NASPO / OMNIA | Not opened | Not opened | Not found | Not opened | Listed (Carahsoft), no price | n/a |
| Resellers (CDW, Insight, SHI) | Hit (CDW bundles, Insight catalogue); SHI 404 | Hit (CDW extensive, CDW-G, Newegg) | CDW "Request Pricing"; CDW.ca contradictory | CDW no MDE SKU | Hit (Insight, CDW.ca, SHI legacy) | No US presence |
| Vendr / benchmarks | Hit (641 deals) | Thin (n≈6; no count) | Hit (143) | Hit (269) | Hit (88 → 134) | Stub only |
| Reddit / forums | Second-hand via CostBench | No relevant threads | None | None | Blocked to tooling | None |
| India channels (partners, IndiaMART, Techjockey, Amazon.in) | Ogma estimates; Redington release | ITforSME, Cloudfy, IndiaMART | Partner page, no numbers | en-in list; reseller snippets | Distributor news only | Hit (LT, Techjockey, live-tech, Visionforsoft); Amazon.in captcha |
| GeM / CPPP | Miss | Bids found, no prices | Miss | Bid found, no price | Catalogue rules only | Hit (catalogue + 3 awards + NECTAR) |

### Not public, by vendor (with channels searched)

**CrowdStrike:** Flex unused-balance treatment, Flex trial, Flex $ per module (searched Flex pages, 2024/2026 datasheets, US Gov datasheet, earnings Q2 FY25–Q2 FY27); default EDR retention per tier and API entitlements (pricing page, FAQ, Insight page, G-Cloud); VDI counting (FAQ, terms); MSSP PAYG rates (partner pages, Pax8); per-credit Charlotte price (SOAR pricing, free-credits page, CDW); GSA part numbers beyond tier prices; INR list (crowdstrike.com, Ogma, Redington, web); GeM entries; 2020–21 prices (no Wayback captures).

**Trend:** per-credit price on trendmicro.com; volume and multi-year credit discounts (AWS public dimension only, Azure, docs, Vendr 403); Service One / MDR price and credit draw (rate card, CDW, AWS, G-Cloud); Companion price; Worry-Free Co-Managed XDR price; Remote Manager/LMP seat price (MSP pages, Westcon datasheet); on-prem Apex One EOL; US/UK/IN Worry-Free list (comparison URLs 404); INR credit price; GeM award prices.

**Palo Alto:** any vendor-site price; XDR ONE and AES prices (TechDocs 5.x/6.x, launch blog, G-Cloud 15 predates launch); Unit 42 MDR on XDR, MTH, MXSIAM (quote); Premium Success; term options and true-up (docs, G-Cloud, CDW/SHI snippets); AgentiX $ per CU; ITDR unit; pre-2024 list (G-Cloud 13 error); INR prices and GeM entries.

**Microsoft:** MDE P1/P2 on any microsoft.com page (six Wayback snapshots, Learn, pricing pages; partner list needs Partner Center); Defender Experts dollar price (services pages, Product Terms, SAMexpert); NCE monthly-term premium (needs partner login); EA true-up specifics for security; security revenue after FY23; GeM catalogue entries.

**SentinelOne:** credit pack sizes and prepaid discounts, AI SIEM per-GB rate, Flex burn-down, Pax8 wholesale (notice and pricing pages, AWS, Pax8 release, MSSP Alert 403, CostBench); Wayfinder MDR price (private offer only); Purple AI's 2024 GA SKU/price; Enterprise tier price; GSA tier band definitions; Texas DIR-CPO-5687 Appendix C; INR price, Redington/iValue price books, GeM entries.

**Seqrite:** EDR, XDR, MDR, ZTNA, MDM/BYOD, Data Privacy, Threat Intel and SOHO prices (seqrite.com and Wayback, quickheal.co.in store, AWS, GeM via aggregators, NECTAR documents, Techjockey, IndiaMART, Amazon.in, LT, live-tech, Visionforsoft, Cynet, PeerSpot, Cloudfy); first-party cloud price (script-loaded at checkout, not captured); 2020–2024 list; EDR/XDR telemetry retention and MDR tiers; server licence price; MSSP commercial model; partner margins and distributor price lists; GeM award prices for XDR; whether GeM prices include GST. The FastSpring storefront API was not probed (declined by the permission system).

**Cross-vendor gaps:** fewer than 10 brand-named GeM awards were retrievable (BidPlus advanced search needs a session; aggregators returned 403); no GeM award names CrowdStrike, SentinelOne, Palo Alto, Sophos or eScan; no dated primary evidence for the 2015–2020 perpetual-to-subscription shift; no Gartner/IDC quantification of endpoint price compression; no Reddit buyer quotes verified.
