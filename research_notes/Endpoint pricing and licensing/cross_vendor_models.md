# Cross-vendor endpoint security pricing models and third-party price evidence (as of 7 Dec 2026)

Scope: CrowdStrike, Trend Micro (TrendAI Vision One), Palo Alto Networks (Cortex), Microsoft Defender, SentinelOne, Quick Heal Seqrite. This note covers the cross-vendor view. Each vendor's own pricing page is covered by separate researchers.
Source register: `research/pricing/sources_crossvendor.csv` (IDs XV-001 to XV-042). Local copies are in `research/pricing/evidence/crossvendor/`.
Copies failed for XV-006 (HTTP 410), 020, 023, 028, 029, 033, 037, 040 and 041 (403/429). For those, the Wayback URL is recorded where one exists.
Rule: blog and aggregator prices are SECONDARY. Government contract sheets and vendor pages are PRIMARY.

## 1. How pricing models evolved, 2015–2026 (model archetypes and timeline)

### Takeaway
Endpoint pricing has moved through five stages:
1. Per-device tiers.
2. Platform bundles and suite inclusion (Microsoft E5).
3. Committed-spend credit pools: CrowdStrike Falcon Flex from about 2024, and TrendAI Flex as the *only* Trend licence from January 2026.
4. Consumption meters for data and AI: Security Copilot SCUs from April 2024, SentinelOne Purple AI credits per investigation, and per-TB data lakes.
5. Outcome/MDR pricing per endpoint.

Two forces drove the shift. The first was competition to consolidate platforms: Palo Alto's free-product "platformization" from February 2024, and Microsoft folding more security into E5. The second was the July 2024 CrowdStrike outage, which turned discounts and free modules into a retention tool.

### Archetype definitions (with who uses them)
| Archetype | Definition | Vendors (evidence) |
|---|---|---|
| Tiered per-endpoint bundles | Fixed good/better/best SKUs priced per device per year | CrowdStrike Go/Pro/Enterprise ($59.99/$99.99/$184.99 per device/yr) [XV-005](https://costbench.com/software/endpoint-security/crowdstrike-falcon/); SentinelOne Core/Complete/Commercial [XV-001](https://securitybudget.com/blog/edr-pricing-comparison-crowdstrike-sentinelone-defender), [XV-035](https://redresscompliance.com/crowdstrike-vs-sentinelone-vs-defender-2026); Defender for Endpoint P1/P2 [XV-001]; Seqrite EPS/EPP tiers on GeM [XV-011](https://mkp.gem.gov.in/endpoint-protection-platform-epp/seqrite-epp-cloud-advanced-5-years/p-5116877-32011571558-cat.html) |
| Module à la carte | Base agent plus add-on modules priced separately (identity, data protection, etc.) | CrowdStrike G-Cloud: Data Protection £21/endpoint/yr, Identity Threat Protection £46 per active account [XV-008](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/718960/188222190397101-pricing-document-2024-04-29-1232.pdf), [XV-009](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/862741286724780-pricing-document-2026-01-08-1448.pdf); NC contract "additional modules" line [XV-007](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open) |
| Platform credit pool / committed spend | Pre-committed spend, drawn down and swappable across modules | CrowdStrike Falcon Flex ("a pre-negotiated commitment usable over time — even for new releases") [XV-025](https://www.crowdstrike.com/en-gb/pricing/falcon-flex/); TrendAI Flex (credits), the only purchasable Vision One licence from Jan 2026 [XV-020](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-introducing-credit-based-licensing), [XV-021](https://newsroom.trendmicro.com/2026-02-25-TrendAI-Flex-Delivers-Flexibility,-Scalability-and-Control-to-Streamline-Licensing) |
| Suite-embedded | Endpoint security included in a productivity suite; marginal price near zero | Microsoft 365 E5 ($57 to $60/user/mo from 1 Jul 2026) and Business Premium ($22, unchanged) [XV-015](https://www.microsoft.com/en-us/licensing/news/2026-m365-packaging-pricing-updates); Forrester TEI: "Organizations that already have Microsoft 365 E5 licenses incur no incremental cost to deploy Defender XDR" [XV-032](https://tei.forrester.com/go/microsoft/defender/docs/TEI_of_MSFT_Defender_and_Sentinel_SIEM_PDF_vA.pdf) |
| Data-volume / consumption | Priced per GB/TB ingested or stored, or per AI compute unit | Cortex Data Lake per-TB storage tiers (third-party description) [XV-036](https://xdrcost.pages.dev/cortex-xdr-pricing); Sentinel ingest of 1 to 2 TB/day modelled in the MS TEI [XV-032]; Security Copilot $4 per SCU-hour [XV-019](https://techcommunity.microsoft.com/blog/securitycopilotblog/microsoft-copilot-for-security-is-now-generally-available/4101223); Purple AI at 80 credits per investigation [XV-029](https://www.sentinelone.com/notice/purple-ai/) |
| Outcome / MDR per endpoint | Managed service priced per endpoint, sometimes with a warranty | CrowdStrike managed service ceiling $131.25/endpoint/yr on the NC contract [XV-007]; Falcon Complete is quote-only commercially [XV-004](https://www.flamingo.run/blog/crowdstrike-pricing); Huntress per-endpoint with no tiers [XV-031](https://www.huntress.com/pricing/edr) |

### Dated timeline (only items with a source)
| Date | Event | Archetype shift | Source |
|---|---|---|---|
| 2019 (RFP form rev. 2019-02-14) | North Carolina statewide endpoint contract 208M prices CrowdStrike as AV-only / additional modules / all modules / managed service, each per endpoint per year | Tiered plus module plus MDR per endpoint, in government | [XV-007](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open) |
| Feb 2024 | Palo Alto cuts FY24 billings guide to $10.1–10.2B (from $10.7–10.8B) to fund free "platformization" incentives: trade-ins, no-cost deals, introductory offers | Platform bundle via free products | [XV-022](https://www.cybersecuritydive.com/news/palo-alto-networks-share-drops-free-incentives/708080/) |
| 1 Apr 2024 | Microsoft Copilot for Security GA at $4 per Security Compute Unit per hour | AI consumption meter | [XV-019] |
| Jul–Sep 2024 | After the 19 July outage, CrowdStrike offers Customer Commitment Packages (discounts, extra modules, flexible payment terms). Expected H2 FY25 recurring-revenue hit of ~$60M | Discount and free modules as retention | [XV-039](https://www.fool.com/investing/2024/09/07/1-growth-stock-down-16-thats-just-begging-to-be-bo), [XV-027](https://www.thestack.technology/crowdstrike-losses-earnings-outage-impact/) |
| Sep 2024 | Falcon Flex data sheet published (URL path /2024/09/) | Credit pool | [XV-038](https://crowdstrike.com/wp-content/uploads/2024/09/Falcon-Flex-Data-Sheet.pdf) |
| 2024 | SentinelOne "began offering these discounts after the global outage" (Wells Fargo) | Competitive displacement discounting | [XV-028](https://wccftech.com/crowdstrikes-market-share-bleed-makes-wells-fargo-upgrade-rivals-pt-by-53/) |
| Jun 2025 | CrowdStrike Q1 FY26: CCPs still reducing revenue by ~$11M/quarter, with $10–15M a quarter expected | Hangover from discounting | [XV-026](https://briefing.com/story-stocks/archive/2025/6/4/crowdstrike-takes-a-hit-as-lingering-effects-of-customer-commitment-packages-weigh-on-outlook-(crwd)) |
| Nov 2025 → 2026 | Security Copilot included in M365 E5/E7: 400 SCUs per month per 1,000 users, capped at 10,000 | AI moves from meter to suite-embedded | [XV-017](https://www.microsoft.com/en-us/security/pricing/microsoft-security-copilot/), [XV-018](https://learn.microsoft.com/copilot/security/security-copilot-inclusion) |
| Dec 2025 (announced) / 1 Jul 2026 (effective) | M365 E5 $57 to $60, E3 $36 to $39, Business Premium flat at $22. New Defender Suite SKU at $12/user/mo | Suite price up; security bundled deeper | [XV-015] |
| Jan 2026 | TrendAI Vision One: all licences move to credits. TrendAI Flex becomes the only purchasable licence | Credit pool becomes mandatory | [XV-020] |
| 25 Feb 2026 | TrendAI Flex press release | Credit pool | [XV-021] |
| 24 Mar 2026 | CrowdStrike Flex for Services, plus a "Zero Dollar Flex Fund" of 200 free service hours | Credit pool extended to services | [XV-037](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-launches-flex-services-bringing-flexible) |
| 2026 | SentinelOne Purple AI Agentic Investigations metered at 80 credits per investigation | AI consumption meter | [XV-029] |
| Q3 FY27 (reported 23 Nov 2026) | CrowdStrike ARR $6.26B (+27%). Management: discounts, extensions, flexible terms and added modules "increased customer contraction and reduced upsell values" | Cost of credit/discount model | [XV-024](https://www.panabee.com/news/crowdstrike-earnings-q3-2027) |

### Inferences
- The direction is clear: each vendor is trying to make the *module* decision a usage decision (credits) and the *vendor* decision a single committed contract. Microsoft does this with suite inclusion; CrowdStrike and Trend do it with credit pools; Palo Alto did it with free products tied to platform commitment.
- AI pricing is following the same path, one stage behind. It started as a separate meter (Copilot SCUs, 2024) and is being absorbed into the bundle (E5 inclusion, 2025/26). SentinelOne's credits-per-investigation suggests that non-suite vendors still meter AI.
- For a challenger like Seqrite, the relevant fact is that *global* vendors are making price opaque (credits, commitments). India's GeM, by contrast, forces transparent per-endpoint L1 prices (Section 3).

### Gaps
- No dated primary source was collected for the 2015–2020 shift from perpetual per-device licences to subscriptions, for any vendor. Treat that part of the arc as background, not evidence.
- The original Falcon Flex launch date is unconfirmed. The September 2024 data sheet is the earliest dated collateral found.
- No primary source states Cortex XSIAM's per-GB/TB pricing or SentinelOne AI SIEM's per-GB pricing. The only description is third-party [XV-036].
- No Charlotte AI, Trend Companion or Cortex AgentiX add-on price was found.

## 2. Third-party price comparisons and the cross-source agreement tables

### Takeaway
Third-party comparisons agree on CrowdStrike's *annual* list ladder ($59.99/$99.99/$184.99) and on Vendr's median contract (~$55–56k/yr, ~14% saving). They disagree badly on units: several sites relabel the *monthly* prices ($7.99/$14.99/$19.99) as if they were the whole story, or mix per-user and per-device. Real negotiated prices sit far below list. One example: North Carolina's government ceiling for "all CrowdStrike modules" was $35.75/endpoint/yr, about 19% of Falcon Enterprise list.

### Cited Findings
- SecurityBudget (27 Jun 2026, updated 29 Aug 2026) quotes:
  - CrowdStrike $7.99/$14.99/$19.99 per device/mo.
  - SentinelOne ~$69.99/~$179.99 per endpoint/yr.
  - Microsoft Defender for Endpoint P1/P2 $3.00/$5.20 per user/mo.
  - Vendr: average CrowdStrike discount ~14%, and 25–35% on multi-year deals.
  — [XV-001](https://securitybudget.com/blog/edr-pricing-comparison-crowdstrike-sentinelone-defender)
- Vendr's CrowdStrike page: "Median buyer pays $55,892 per year … 641 purchases, with buyers saving 14% on average", range $12,451–$363,584 — [XV-003](https://www.vendr.com/marketplace/crowdstrike)
- Flamingo cites Vendr's 638 purchases as of Feb 2026: median $55,892, low $12,309, high $364,009. It says Falcon Complete is quote-only and Falcon Go is capped at 100 devices — [XV-004](https://www.flamingo.run/blog/crowdstrike-pricing)
- CostBench lists $59.99/$99.99/$184.99 per device/yr, but its own "median" is $8,912/yr from 21 Reddit/HN mentions. That is community data, not Vendr contract data — [XV-005](https://costbench.com/software/endpoint-security/crowdstrike-falcon/). Search snippets also attribute $55,106 (616 purchases) to Vendr via CostBench (not captured locally).
- CASRAI cites a median of $55,300 across 623 purchases. The page is now gone (HTTP 410), so this is a snippet only — [XV-006](https://casrai.org/guides/crowdstrike-pricing)
- Redress Compliance: Falcon Enterprise $184.99/device/yr, SentinelOne Singularity Commercial $229.99/endpoint/yr, and Defender sold bundled — [XV-035](https://redresscompliance.com/crowdstrike-vs-sentinelone-vs-defender-2026)
- itsecops.cloud headline gives "EDR Pricing 2026: $3-15 per Endpoint by Vendor". The body is not extractable — [XV-002](https://itsecops.cloud/edr-pricing/)
- Cortex XDR Pro: a third-party estimate of $81–150 per endpoint/yr. No official list price; CDW Canada shows "Call" — [XV-036](https://xdrcost.pages.dev/cortex-xdr-pricing)
- Forrester TEI for Microsoft Defender + Sentinel (commissioned by Microsoft, June 2025) assumes "The price of an E5 security license is $54.75 per year" for 10,000 FTEs, and reports 242% ROI. That is far below the E5 Security list price of about $12/user/mo ($144/yr). It implies either deep discounting or a modelling simplification — [XV-032](https://tei.forrester.com/go/microsoft/defender/docs/TEI_of_MSFT_Defender_and_Sentinel_SIEM_PDF_vA.pdf)
- MDR benchmarks are weak:
  - Acronis explicitly says its $15/workload/month example "is not a market rate" — [XV-030](https://www.acronis.com/en/blog/posts/managed-edr-pricing-and-mdr-costs-what-to-expect-in-2026/)
  - Huntress prices per endpoint with no tiers but publishes no figure on the page — [XV-031](https://www.huntress.com/pricing/edr)
  - Third-party trackers in search results cite $8–35 per endpoint/mo (cipherssecurity) and $25–45/mo for Falcon Complete. These were not captured locally and are rated L.

### Cross-source agreement table: CrowdStrike
| Tier | Source A | Source B | Source C | Agreement |
|---|---|---|---|---|
| Falcon Go | $59.99/device/yr [XV-005] | $7.99/device/mo [XV-001], [XV-004] | — | **Consistent once units are fixed**: $7.99 × 12 = $95.88 is the monthly-billing price, not $59.99. Annual and monthly billing are different price points ($59.99 annual vs $95.88 monthly-billed). Sources that print only "$7.99/mo" overstate the annual cost |
| Falcon Pro | $99.99/yr [XV-005] | $14.99/mo [XV-001] | — | Same pattern ($14.99 × 12 = $179.88 monthly-billed) |
| Falcon Enterprise | $184.99/yr [XV-005], [XV-035] | $19.99/mo [XV-001] | — | Same pattern ($19.99 × 12 = $239.88) |
| Median contract | $55,892, 641 deals [XV-003] | $55,892, 638 deals, Feb 2026 [XV-004] | $55,300, 623 deals [XV-006] | **Agree (H)**: all Vendr-derived. CostBench's $8,912 from 21 community mentions [XV-005] is **not comparable** (L) |
| Average discount | 14% [XV-003] | 14%; 25–35% multi-year [XV-001] | — | Agree |
| Government ceiling, all modules | $35.75/endpoint/yr (DLT, NC) [XV-007a] | $39.98 (SHI yr 4) / $41.98 (yr 5) [XV-007b] | — | Agree within the +5%/yr uplift clause. **About 81% below Enterprise list** (1 − 35.75/184.99 = 80.7%) |
| Managed (Falcon Complete) | $131.25/endpoint/yr NC ceiling [XV-007a] | £240/endpoint/yr G-Cloud 15 list (search summary; not verified locally) [XV-010] | $25–45/mo tracker estimate (L, not captured) | Wide spread. NC is a large-volume state price |

### Cross-source agreement table: SentinelOne
| Tier | Source A | Source B | Agreement |
|---|---|---|---|
| Core | ~$69.99/endpoint/yr [XV-001] | — | Single secondary source here; vendor researcher to verify against sentinelone.com |
| Complete | ~$179.99/endpoint/yr [XV-001] | $179.99 (search snippets, multiple blogs) | Agree (M). One "vendorbenchmark" site claimed $40–55/yr list, an outlier (L) |
| Commercial | $229.99/endpoint/yr [XV-035] | — | Single source |
| vs CrowdStrike | Complete $179.99 vs Falcon Enterprise $184.99: near parity at list | | Blogs disagree on which vendor is "10–15% cheaper". It depends on which tiers are paired |

### Cross-source agreement table: Microsoft
| Item | Source A (primary) | Source B | Agreement |
|---|---|---|---|
| MDE P1 / P2 | — | $3.00 / $5.20 per user/mo [XV-001] | Secondary only here (vendor researcher to verify) |
| M365 E5 | $57 → $60/user/mo from 1 Jul 2026 [XV-015] | Office Watch same (search) | Agree (H) |
| Business Premium | $22, unchanged [XV-015] | Heise: $22 → $24.50 [XV-016](https://heise.de/-11103991) | **Conflict**. Microsoft's own table wins (H vs L) |
| Defender Suite | $12.00/user/mo new SKU [XV-015] | — | Primary |
| E5 Security in TEI | $54.75/user/yr [XV-032] | List ~$144/yr | **Conflict**. The TEI figure is a modelled/discounted assumption |
| Security Copilot | $4/SCU-hr (2024) [XV-019]; E5 includes 400 SCU per 1,000 users [XV-017] | $6 overage example on the current page (search) | Consistent (provisioned vs overage) |

### Cross-source agreement table: Palo Alto Cortex, Trend, Seqrite
| Vendor / tier | Evidence | Agreement |
|---|---|---|
| Cortex XDR Pro per endpoint | $81–150/yr (third-party) [XV-036]; CDW "Call" | No primary list price. L |
| Cortex XSIAM | Average ARR ~$1M per customer, 270+ customers (FQ3 FY25) [XV-023](https://www.nasdaq.com/articles/cortex-xsiam-emerging-core-growth-engine-panw) | Company metric (via Zacks). M |
| TrendAI Vision One | Credits only; no public per-endpoint USD price in any third-party comparison found | Gap |
| Seqrite | GeM ₹4,000 per endpoint for 5 years (Cloud Advanced) [XV-011]; L1 tenders ₹599–2,494/endpoint/yr [XV-012], [XV-013]; reseller MRP ₹1,180 [XV-014](https://heminfotech.linker.store/products/seqrite-endpoint-security-total-1-year) | See Section 3 |

### Inferences
- The "$7.99 vs $59.99" confusion is the most common error in third-party comparisons. CrowdStrike publishes both monthly-billed and annual prices, so any deck should state "annual list per device".
- List price is a poor proxy for what buyers pay. Vendr shows a median ~14% discount, while large public buyers (NC) obtained ceilings around 80% below Enterprise list. For CrowdStrike, "list" anchors positioning, not transactions.
- At list, SentinelOne and CrowdStrike are close to parity. Microsoft wins on marginal price wherever E5/Business Premium is already owned. This is why Gartner wrote a note on quantifying Defender Suite consolidation cost [XV-033](https://www.gartner.com/en/documents/8037933).

### Gaps
- Not reached or not extractable: G2/Capterra pricing tabs, Spendflo, Tropic, Cledara, SelectHub, PCMag, Forbes Advisor, TechRepublic, eSecurity Planet and Expert Insights pricing articles. The per-vendor researchers may hold some of these.
- No Reddit thread with a verifiable actual quote was found (searches returned only blogs).
- No MSP pricing survey (Kaseya/ConnectWise/Datto) with per-vendor prices was found.
- Forrester TEIs for CrowdStrike, SentinelOne, Trend and Palo Alto were not opened for price assumptions. The Cortex XSIAM TEI exists at tei.forrester.com/go/paloaltonetworks/cortexxsiam/ (vendor-commissioned, 244–257% ROI claims) but was not parsed.

## 3. Government / public procurement price evidence

### Takeaway
Public contracts give the only hard, non-list price points:
- **North Carolina**: CrowdStrike all-modules ceiling of $35.75–41.98/endpoint/yr, managed service $131–139.
- **UK G-Cloud**: CrowdStrike module and identity list prices of £19–46.
- **India GeM**: Seqrite at ₹599–2,494/endpoint/yr (about $7–30).

No GSA Advantage, Texas DIR, NASPO, OMNIA, Australian or Canadian per-endpoint prices were retrievable in this pass.

### Government price table
| Jurisdiction / vehicle | Vendor / SKU | Price | Unit / term | Type | Date | Source | Conf. |
|---|---|---|---|---|---|---|---|
| US, North Carolina statewide 208M (DLT) | CrowdStrike AV only | $5.25 | endpoint/yr, ceiling incl. support | government | 2019 RFP; doc 2024 | [XV-007a](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open) | H |
| same | CrowdStrike additional modules | $18.25 | endpoint/yr | government | same | XV-007a | H |
| same | CrowdStrike all modules | $35.75 | endpoint/yr | government | same | XV-007a | H |
| same | CrowdStrike 100% managed service (min 300) | $131.25 | endpoint/yr | government | same | XV-007a | H |
| US, NC 208M (SHI), years 4/5 | CrowdStrike all modules | $39.98 / $41.98 | endpoint/yr | government | 2024 | XV-007b | H |
| same | CrowdStrike managed service | $132.43 / $139.05 | endpoint/yr | government | 2024 | XV-007b | H |
| US, NC 208M (Carahsoft) | Symantec SES Complete / SEP 1-99 | $78.13 / $19.60 | device/yr | government | 2024 | XV-007c | H |
| UK G-Cloud 14 | CrowdStrike Falcon Data Protection | £21 | endpoint/yr | government (list) | 29 Apr 2024 | [XV-008](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/718960/188222190397101-pricing-document-2024-04-29-1232.pdf) | H |
| UK G-Cloud 15 | CrowdStrike Identity Threat Protection / Detection | £46 / £19 | active account/yr | government (list) | 8 Jan 2026 | [XV-009](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/862741286724780-pricing-document-2026-01-08-1448.pdf) | H |
| UK G-Cloud 15 | CrowdStrike Falcon Complete Next-Gen MDR | £240 | endpoint/yr | government (list) | Jan 2026 | XV-010 (search summary only) | L |
| UK G-Cloud 14 resellers | Managed SOC on CrowdStrike (Acumen) | from £4 | endpoint/mo | reseller | 2024 | XV-040 (search summary) | L |
| India GeM catalogue | Seqrite EPP Cloud Advanced, 5 yrs | ₹4,000 (= ₹800/yr) | endpoint / 5 yrs | government | live 2026 | [XV-011](https://mkp.gem.gov.in/endpoint-protection-platform-epp/seqrite-epp-cloud-advanced-5-years/p-5116877-32011571558-cat.html) | H |
| India GeM bid GEM/2025/B/6839015 (Panchkula, Haryana) | Seqrite EPP Enterprise Suite, 3 yrs, 501+ | L1 ₹10,77,600 for 600 = ₹1,796/3 yrs = **₹599/endpoint/yr** (L2 ₹10,79,400; L3 ₹11,85,600) | endpoint | government L1 | Nov 2025 | [XV-012](https://tenderdekho.com/tender-detail/td-51Kunczgbg) | M |
| India GeM bid GEM/2024/B/5423227 | Seqrite EPS 7.6 Total, 1-yr renewal, qty 380 | L1 ₹947,610.17 = **₹2,494/endpoint/yr** | endpoint | government L1 | 2024 | [XV-013](https://sigmatenders.com/tender/vLKLB72e4uhbpjdy1izqSt) | M |

Note: an earlier search summary divided the Panchkula L1 by 501, giving ~₹2,150. The tender page says **Quantity: 600**, so ₹599/yr is the correct arithmetic. All three Panchkula bidders offered Seqrite, so the price was set by intra-brand reseller competition.

### Inferences
- The NC ceilings ($35.75 all-modules) against list Enterprise ($184.99) show the depth of CrowdStrike's volume and public discounts. That depth explains why CrowdStrike can meet Microsoft on price in large deals despite a high list price.
- On GeM, Seqrite sells at roughly ₹600–2,500/endpoint/yr, about $7–30 at ~₹84–88/USD (arithmetic). The low end is far below any global vendor's list. Several resellers bidding the same Seqrite SKU (L1/L2 within 0.2%) shows that GeM compresses channel margin, not just vendor price.
- GeM's new "L1 Price Reasonableness Score" with downloadable historical prices [XV-011] will push prices toward historical lows over time.

### Gaps
- GSA Advantage/eLibrary prices for CrowdStrike, SentinelOne, Cortex, Trend and Microsoft were not retrievable (GSA Advantage requires interactive search).
- The NC price list also contains SHI SentinelOne, Sophos and Trellix pages, but the SentinelOne page was not located in the text layer. The CrowdStrike pages are images and were read visually.
- Texas DIR (DIR-CPO-4859 Appendix C, DIR-CPO-6151 Carahsoft) price indexes were identified but not opened.
- No GeM L1 awards were found for Trend Micro, Microsoft, CrowdStrike, eScan, K7 or Kaspersky. Bid documents (UIDAI, Indian Bank, BPCL, BIS) do not show award prices.

## 4. Analyst and industry commentary: why vendors price this way and where it is going

### Takeaway
Analysts frame pricing as a weapon of platform consolidation: free products (Palo Alto), credit pools (CrowdStrike, Trend) and suite inclusion (Microsoft). The 2024 CrowdStrike outage added a discount war whose cost was still visible in CrowdStrike's Q3 FY27 commentary on contraction. AI is being priced first as a meter and then folded into bundles.

### Cited Findings
- Palo Alto CEO: the FY24 guide cut was "not a consequence of a change in the demand outlook" but a shift "toward accelerating platformization and consolidation". Management said free offers would weigh on billings for 12–18 months — [XV-022](https://www.cybersecuritydive.com/news/palo-alto-networks-share-drops-free-incentives/708080/)
- TechTarget analyst: platformization "requires the right combination of features, execution, pricing, and messaging" — [XV-042](https://www.techtarget.com/searchnetworking/opinion/Palo-Alto-Networks-pushes-platformization-AI-for-security)
- XSIAM average ARR ~$1M per customer across 270+ customers, and XSIAM ARR +200% YoY (FQ3 FY25) — [XV-023](https://www.nasdaq.com/articles/cortex-xsiam-emerging-core-growth-engine-panw)
- CrowdStrike Customer Commitment Packages:
  - ~$60M H2 FY25 recurring-revenue hit expected — [XV-039]
  - ~$30M Q4 FY25 hit; net new ARR −30% YoY in Q3 FY25 — [XV-027]
  - ~$11M in Q1 FY26 and $10–15M/quarter through FY26 — [XV-026]
- CrowdStrike Q3 FY27:
  - ARR $6.26B (+27%), net new ARR $419M (+58%) — [XV-024](https://www.panabee.com/news/crowdstrike-earnings-q3-2027)
  - Discounts, extensions and flexible terms "increased customer contraction and reduced upsell values" — [XV-024]
  - Falcon Flex ARR "exceeded $2.79 billion, up 100%" with 4,000+ Flex customers. These figures come from secondary recaps only and were not verified against the press release.
  - Q4 FY26 Flex ARR was $1.69B (+120%) — [XV-025](https://www.crowdstrike.com/en-gb/pricing/falcon-flex/); baseline 01_market.md
- SentinelOne: Wells Fargo said it was gaining share and "began offering these discounts after the global outage" — [XV-028](https://wccftech.com/crowdstrikes-market-share-bleed-makes-wells-fargo-upgrade-rivals-pt-by-53/). Counterpoint: DA Davidson kept "some caution on the degree of CrowdStrike displacement opportunity" (search result, Benzinga Aug 2024; not captured).
- Microsoft:
  - Gartner published "Quantify the Cost of Microsoft Defender Suite When Consolidating Workspace Security Providers" (23 Jun 2026, paywalled) — [XV-033](https://www.gartner.com/en/documents/8037933)
  - Microsoft's own TEI claims up to 60% cost reduction from vendor consolidation (risk-adjusted, composite) — [XV-032](https://tei.forrester.com/go/microsoft/defender/docs/TEI_of_MSFT_Defender_and_Sentinel_SIEM_PDF_vA.pdf)
- Gartner 2026 MQ for Endpoint Protection was published in late May 2026. Its abstract stresses rapid AI adoption and "supplier sovereignty" requirements — [XV-034](https://microsoft.com/en-us/security/blog/2026/05/29/microsoft-is-named-a-leader-in-the-2026-gartner-magic-quadrant-for-endpoint-protection); Gartner abstract (search result)
- AI pricing:
  - Security Copilot launched at $4/SCU-hr in April 2024 [XV-019], then was included in E5 (400 SCU per 1,000 users) [XV-017].
  - Purple AI is metered at 80 credits per investigation [XV-029].
  - CrowdStrike Falcon Guardian (AI-agent security) reportedly passed $100M ARR within its first year — [XV-024]

### Inferences
- Bundling and committed spend raise switching costs. Microsoft makes the marginal endpoint price zero; CrowdStrike and Trend make the marginal *module* price zero inside a commitment. Point vendors and regional vendors must compete on total cost and outcomes, not per-module list.
- "Supplier sovereignty" in Gartner's 2026 framing is a pricing-power opening for regional vendors like Seqrite in India (DPDP, CERT-In), which they can use to hold price against global discounting.
- The discount war was a 2024–2026 event, and its costs are now showing up as contraction (CrowdStrike Q3 FY27). Expect less headline discounting, and more value delivered through Flex credits and AI inclusions instead of price cuts.

### Gaps
- No public Gartner, Forrester or IDC excerpt quantifying endpoint price compression (% per year) was found.
- No IDC India pricing commentary was found.
- A reliable cross-vendor MDR per-endpoint-per-month range was not established from primary sources. Trackers cite $8–35 (L).

## 5. India market pricing context and vendor financial metrics tied to pricing

### Takeaway
Indian public-sector endpoint pricing for the local leader (Seqrite) clears at about ₹600–2,500 per endpoint per year (about $7–30), with retail SKUs near ₹1,180. Global list prices are 6–25× higher: CrowdStrike Enterprise $184.99 ≈ ₹15,500 at ₹84/USD. Microsoft's suite inclusion is the main anchor for Indian enterprises already on M365. No Indian per-endpoint prices were found for eScan, K7 or Kaspersky India.

### Cited Findings
- Seqrite GeM catalogue: ₹4,000 per endpoint for 5 years (Cloud Advanced) — [XV-011](https://mkp.gem.gov.in/endpoint-protection-platform-epp/seqrite-epp-cloud-advanced-5-years/p-5116877-32011571558-cat.html)
- Seqrite EPP Enterprise 3-yr L1 ₹599/endpoint/yr (Haryana, Nov 2025) — [XV-012](https://tenderdekho.com/tender-detail/td-51Kunczgbg)
- Seqrite EPS Total renewal L1 ₹2,494/endpoint/yr (2024) — [XV-013](https://sigmatenders.com/tender/vLKLB72e4uhbpjdy1izqSt)
- Reseller MRP ₹1,180 for Seqrite EPS Total, 1 year — [XV-014](https://heminfotech.linker.store/products/seqrite-endpoint-security-total-1-year)
- Indian SME budgets: 46% spend under 5% of IT budget on security; 84% plan increases in 2026 (TTBS × CyberMedia), per the baseline — `research/01_market.md`
- Public financial metrics tied to pricing:
  - CrowdStrike: ARR $6.26B; Flex ARR >$2.79B (secondary) / $1.69B at Q4 FY26 (primary); Vendr median contract ~$55.9k — [XV-024], [XV-025], [XV-003]
  - Palo Alto: XSIAM ~$1M average ARR per customer — [XV-023]
  - Microsoft: E5 price $60 from Jul 2026 — [XV-015]

### Inferences
- Rough willingness-to-pay ladder in India (arithmetic, ₹84/USD):
  - GeM Seqrite ₹600–2,500
  - Defender for Endpoint P1 $3/user/mo ≈ ₹3,000/yr
  - SentinelOne Complete $179.99 ≈ ₹15,100
  - CrowdStrike Enterprise $184.99 ≈ ₹15,500
  
  Global vendors therefore reach Indian government and SMB buyers mainly through deep discounts or MSPs, not list prices.
- At ₹599/endpoint/yr, GeM L1 pricing leaves little room for value-added services. Monetising MDR/outcomes separately (as CrowdStrike does at $131/endpoint/yr in NC) is the logical upsell path.

### Gaps
- No INR per-endpoint prices were found for eScan, K7, Kaspersky India, Trend Micro India or CrowdStrike India.
- No Quick Heal ASP or realisation-per-licence disclosure was found (an annual report check is needed; the vendor researcher may have it).
- No Dataquest, ET CIO or Medianama article quantifying Indian endpoint price levels was found.
- SentinelOne NRR/ASP, Trend Micro credit ARR, and Microsoft E5 penetration were not captured in this cross-vendor pass.
