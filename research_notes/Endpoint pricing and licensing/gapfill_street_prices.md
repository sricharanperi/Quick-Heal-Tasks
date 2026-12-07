# Endpoint street, reseller and government prices: round 2 gap-fill (December 2026)

Method: Claude in Chrome (user's real browser, not signed in, read-only), 2026-12-07. Register: `research/pricing/sources_gapfill_street.csv` (GS-001 to GS-024, 43 rows). Text captures: `research/pricing/evidence/gapfill_street/`. List prices are taken from the round-1 registers (CS-, S1-, PA-, TM-, MS-, SQ-).

## Per-vendor price ladder (USD per endpoint or user per year unless stated)

### Takeaway
GSA Advantage turned out to be the richest source. It publishes tiered per-endpoint prices for CrowdStrike, SentinelOne, Cortex XDR, Trend Vision One and Defender for Endpoint. Two patterns stand out. First, Microsoft and Palo Alto hold close to list (2-6% off). Second, CrowdStrike, SentinelOne and Trend give steep volume discounts (40-80% off list at the largest tiers). Contract-level street discounts on Vendr sit at roughly 10-16% for every vendor.

### Cited Findings

**CrowdStrike** (web list: Pro $99.99, Enterprise $184.99 per device per year; CS-002, CS-001d)

| Channel | SKU | Price | vs list |
|---|---|---|---|
| Reseller (CDW, new customers only) | Falcon Enterprise 1-yr bundle | $76.99 (unit quantity not stated) | -58% if per device |
| Reseller (CDW) | Falcon Enterprise 3-yr bundle | $165.99 (struck $366.93) = $55.33/yr | -70% if per device |
| Government (GSA) | Enterprise Bundle CS.EPPENTBDL T1 / T17 | $206.58 / $38.28 | +12% / -79% |
| Government (GSA) | Enterprise Flexible CS.EPPENT T1 / T13 | $119.54 / $33.76 | -35% / -82% |
| Government (GSA) | Pro Bundle T1 / T17 | $119.22 / $22.09 | +19% / -78% |
| Government (GSA) | Pro Flexible T3 / T17 | $55.85 / $12.77 | -44% / -87% |
| Government (GSA) | Falcon Complete w/ Threat Graph Std | $286.66 | no list price (Complete is quote-only) |
| Government (Texas DIR) | Minimum discount off MSRP | 15% (Presidio 5532); 11% SaaS (Insight 4877) | floor |
| Street (Vendr) | Contract median | $55,892/yr, 641 purchases, average saving 14.21% | -14% |
| Street (Insight deal lines) | Falcon/Flex whole-deal quotes | $2.9k to $4.7M; median of 9 = $200.7k | n/a |

Sources: [CDW 1-yr](https://www.cdw.com/product/crowdstrike-falcon-enterprise-1-year-cybersecurity-software-bundle/8232982), [CDW 3-yr](https://www.cdw.com/product/crowdstrike-falcon-enterprise-3-year-cybersecurity-software-bundle/8232985), [GSA Enterprise](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8crowdstrike%20falcon%20enterprise&db=0&searchType=0), [GSA Pro](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8crowdstrike%20falcon%20pro&db=0&searchType=0), [GSA Complete](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8falcon%20complete&db=0&searchType=0), [Presidio DIR-CPO-5532](https://www.presidio.com/wp-content/uploads/2024/12/DIR-CPO-5532_Appendix_C_Pricing_Index.pdf), [Insight DIR-CPO-4877](https://public.destinyhosted.com/hidaldocs/2025/CC/20250204_5155/98154_DIR-CPO-4877_Compliance.pdf), [Vendr](https://www.vendr.com/marketplace/crowdstrike), [Insight catalogue](https://www.insight.com/en_US/search.html?qtype=all&q=crowdstrike%20falcon&tabType=products)

More GSA detail: OverWatch Elite add-on is $14.43 (T1) to $8.51 (T6). There is no Falcon Elite bundle SKU on GSA. Insight lists Falcon for IT at $44.99 and Exposure Management at $15.99.

**SentinelOne** (web list: Core $69.99, Control $79.99, Complete $179.99, Commercial $229.99; S1-001 to S1-004)

| Channel | SKU | Price | vs list |
|---|---|---|---|
| Reseller (Insight) | Commercial server S1-COMB-CW-T4-C | $210.99 | -8% vs Commercial |
| Reseller (Insight) | Singularity Enterprise T3 / T2 | $255.99 / $311.99 | no list (Enterprise is "call") |
| Government (GSA) | Commercial workstation, 30-day, T2 / T8 | $190.60 / $70.52 | -17% / -69% |
| Government (GSA) | Same server SKU (T4) | $188.50 | -18%; 10.7% below Insight |
| Government (Texas DIR 5532) | Complete platform / MDR | 10% / 5% minimum | floor |
| Street (Vendr) | Contract median | $28,474/yr, 134 purchases, average saving 15.71% | -16% |
| Street (Vendr ranges) | Complete | $60-75 mid-market; $45-60 at 10k+ endpoints | Vendr calls these "list", which conflicts with the vendor page |

Sources: [Insight](https://www.insight.com/en_US/search.html?qtype=all&q=sentinelone%20singularity&tabType=products), [GSA](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8sentinelone%20singularity&db=0&searchType=0), [Presidio DIR-CPO-5532](https://www.presidio.com/wp-content/uploads/2024/12/DIR-CPO-5532_Appendix_C_Pricing_Index.pdf), [Vendr](https://www.vendr.com/marketplace/sentinelone)

**Palo Alto Cortex** (list from UK G-Cloud 14: XDR Pro per endpoint $70, PAN-XDR-PRVT $40, Host Insights $10; PA-001, PA-002, PA-008)

| Channel | SKU | Price | vs list |
|---|---|---|---|
| Reseller (CDW US) | All PAN-XDR SKUs | "Request Pricing" | n/a |
| Government (GSA) | PAN-XDR-ADV-EP / PRVT / HOST-INST | $65.94 / $37.68 / $9.42 | -5.8% on all three |
| Government (Texas DIR) | Minimum discount off MSRP | 28% products (Insight 4877); 12% SaaS (Presidio 5532) | floor |
| Street (Vendr, all PANW products) | Contract median | $47,025/yr, 143 purchases, average saving 14.39% | -14% |
| Street (Vendr estimate) | Cortex XDR | $40-100 per endpoint per year; 30-45% off initial quote when levers are combined | n/a |

Sources: [CDW](https://www.cdw.com/search/?key=cortex%20xdr), [GSA](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8cortex%20xdr&db=0&searchType=0), [Vendr](https://www.vendr.com/marketplace/palo-alto-networks)

**Trend Micro / TrendAI** (list: Endpoint Security Core = 45 credits per year at $1 per credit = $45; CDW list Essentials $54.01 at 501-1,000; Pro $299.25 at 51-250; TM-002, TM-015, TM-022, TM-025)

| Channel | SKU | Price | vs list |
|---|---|---|---|
| Reseller (CDW) | Worry-Free Services Advanced, by band | $59.99 down to $41.99 per user | -4.6% vs CDW list |
| Reseller (CDW) | Worry-Free XDR | $73.99 (list $78.47) | -5.7% |
| Government (GSA) | Vision One Core, 251-500 / 10,001-25,000 / 25,001+ | $37.90 / $21.03 / $17.85 | -16% / -53% / -60% |
| Government (GSA) | Essentials, 1,001-2,000 | $45.62 | -16% vs $54.01 |
| Government (GSA) | Pro, 5,001-10,000 | $188.00 | -37% vs $299.25 |
| Government (GSA) | Government EDR add-on, 251-500 / 25,001+ | $56.09 / $32.24 | n/a |
| Government (Texas DIR 5532) | SaaS and software | 5% minimum | floor |
| Street (Vendr) | Contract median | $43,277/yr (no deal count or savings % shown) | n/a |
| Street (Vendr estimate) | Apex One Advanced | $25-45 per endpoint; $18-30 at 2,500+ | n/a |

Sources: [CDW](https://www.cdw.com/search/?key=trend%20micro%20vision%20one), [GSA](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8trend%20micro%20vision%20one&db=0&searchType=0), [Vendr](https://www.vendr.com/marketplace/trend-micro)

**Microsoft Defender for Endpoint** (list: P1 $3.00 and P2 $5.20 per user per month, i.e. $36.00 and $62.40 per year)

| Channel | SKU | Price | vs list |
|---|---|---|---|
| Reseller (CDW) | No MDE SKU priced | n/a | n/a |
| Government (GSA CSP) | P1 / P2 / Server, annual | $35.18 / $60.99 / $61.61 | -2.3% |
| Government (GSA) | GCC / GCCH / DoD, EA | $4.64-6.15 per user per month | n/a |
| Street (Vendr, all Microsoft) | Contract median | $69,158/yr, 269 purchases, average saving 9.77% | -10% |

Sources: [GSA](https://www.gsaadvantage.gov/advantage/ws/search/advantage_search?q=0:8defender%20for%20endpoint&db=0&searchType=0), [Vendr](https://www.vendr.com/marketplace/microsoft)

**Seqrite**
- Vendr has only a stub listing, with no transaction data. CrowdStrike, by comparison, has 641 purchases on Vendr. — [Vendr](https://www.vendr.com/marketplace/seqrite)
- G2 shows "$6,000/yr" with student-count tiers. This is probably mis-attributed and should be read as low confidence. — [G2](https://www.g2.com/products/seqrite/pricing)
- There is no Seqrite SKU on GSA, CDW or Insight in this round. Absence was inferred from the searches run; no dedicated Seqrite search was done.

### Inferences
- CrowdStrike's GSA "Bundle" T1 prices are above its web list ($206.58 vs $184.99 for Enterprise; $119.22 vs $99.99 for Pro). This suggests a separate enterprise price book. The web SMB list is not the ceiling, and "Flexible" (Flex-eligible) SKUs run about 40% below "Bundle" SKUs.
- Microsoft and Palo Alto hold their price (2-6% off at GSA). CrowdStrike, SentinelOne and Trend compete through volume tiers, about 10% per tier step.
- Vendr's average savings cluster at 10-16% for all vendors. That is the negotiated discount off the first quote, not off list.
- Seqrite has no visible footprint in US marketplaces or government channels. Treat this as a channel gap, not a price gap.

### Gaps
- Tier band definitions (T1 to T17) for CrowdStrike and SentinelOne GSA SKUs are not published on GSA.
- The CDW CrowdStrike bundles do not state the device quantity per unit.
- Reddit buyer quotes are missing: reddit.com is blocked by the Chrome extension's safety list, and the WebSearch fallback hit its quota.
- Not reached: SHI (search URL returned 404), Connection, Capterra and Gartner pricing tabs, the DIR-CPO-5322 Appendix C percentages, and the 2023 Appendix C for DIR-CPO-4859 (404).
- Charlotte AI and Purple AI street prices were not found in this round. CS-051 on CDW ($87.99) remains the only figure.
