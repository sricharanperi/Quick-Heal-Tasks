# MDR and AI-assistant pricing across endpoint vendors (gap-fill, as of 7 Dec 2026)

Register: `research/pricing/sources_gapfill_mdr_ai.csv` (GM-001 to GM-026). Local copies are in `research/pricing/evidence/gapfill_mdr_ai/`. Earlier rows are cited by their IDs (CS-, S1-, MS-, PA-, TM-, SQ-, XV-). Scope: CrowdStrike and Trend are the main competitors. Microsoft, Palo Alto and SentinelOne are context.

## MDR price per endpoint/user, minimums, inclusions, scaling

### Takeaway
None of the six named vendors publishes a US list price for its own MDR service. The only hard numbers come from government frameworks, marketplaces and resellers: Falcon Complete is GBP 240 per endpoint per year on UK G-Cloud 15, USD 325.36 on AWS Smart Business (299-endpoint minimum), and capped at USD 131.25 per endpoint per year on the North Carolina state contract. Palo Alto's Unit 42 MDR for XSIAM is USD 160 per endpoint per year on G-Cloud. For Trend, the only figures are CDW reseller prices (USD 37.99 per user for the legacy Managed XDR add-on). Seqrite has no public MDR price anywhere. Third-party MDR list prices run from about USD 8.99 to USD 28 per seat per month, roughly USD 108 to USD 336 a year.

### MDR price comparison table (USD unless stated; per seat)

| Vendor / offering | Published price | Per month equiv. | Price type | Minimum / term | What's included | Source |
|---|---|---|---|---|---|---|
| CrowdStrike Falcon Complete (Next-Gen MDR) | GBP 240 /endpoint/yr | ~GBP 20 | UK G-Cloud 15 (vendor's own filing) | 2-yr term, priced on a 50-endpoint order; Express support costs at least GBP 12k a year | 24x7 MDR with full remediation; Breach Prevention Warranty up to $1M (EDR) or $2M (EDR + Identity) | GM-025, CS-030, CS-099 |
| CrowdStrike Falcon Complete (SMB) | 325.36 (unit most likely endpoint/yr) | ~27 | AWS Smart Business | 299 endpoints | as above | CS-083 |
| CrowdStrike "100% managed service" | <=131.25 /endpoint/yr (ceiling) | ~10.9 | US state contract (NC 208M) | 300 endpoints | Falcon Complete | CS-031, XV-007a/b |
| CrowdStrike Falcon Complete (planning/street) | 200-400 /endpoint/yr; ~$18-19/user/mo anecdote | 17-33 | estimate | n/a | n/a | CS-101, CS-102 |
| CrowdStrike Falcon Adversary OverWatch (hunting only, no response) | quote; CDW.ca ~33 /endpoint/yr (currency likely CAD, snippet only) | ~2.75 | reseller (L) | n/a | 24/7 threat hunting; licensed per endpoint/server, per identity, or per cloud workload | GM-015, GM-016 |
| Palo Alto Unit 42 MDR (XSIAM EP & Cloud) | 160 /endpoint/yr | 13.3 | UK G-Cloud 15 | n/a | eXtended MDR on XSIAM; MDR now includes "Managed Agentic Endpoint Security" (Oct 2026) | PA-029, PA-057 |
| Palo Alto Unit 42 MDR on Cortex XDR | "PER PANW QUOTE" | n/a | G-Cloud | n/a | n/a | PA-015, PA-030 |
| Palo Alto Extended Threat Hunting add-on | 20 /endpoint/yr | 1.7 | G-Cloud 14 | n/a | hunting data add-on, not MDR | PA-011 |
| Trend Managed XDR Detection & Response for Users Advanced (legacy) | 37.99 /user (term not shown) | ~3.2 if annual | CDW reseller | 251-500 band | MDR add-on | TM-037 |
| Trend Worry-Free Managed XDR (SMB) | 93.99 /user (list 99.75) | ~7.8 if annual | CDW reseller | 251-user band | XDR with MDR | TM-035 |
| Trend Service One / Vision One Services Complete | not published; no line in official credit rate card | n/a | fact | n/a | 24/7/365 high-alert monitoring, priority support, full MDR, designated service manager | GM-022, TM-001 |
| Trend Managed XDR (estimate) | +18-32 /endpoint/yr list | 1.5-2.7 | third-party estimate (L) | n/a | n/a | GM-023 |
| Microsoft Defender Experts for XDR / Defender Experts Suite | not published (per user per month, varies by plan); Forrester TEI cited $14/employee/mo (older study) | 14 (dated) | fact / estimate (L) | Suite needs 1,500 seats plus E5; up to 66% off promo during 2026 | MDR plus hunting; Hunting needs MDE P2 or E5 | MS-005, MS-039, MS-044, MS-047, GM-018 |
| SentinelOne Wayfinder MDR Essentials / Elite (formerly Vigilance) | custom / private offer; estimate Essentials $17-35, Elite $35-50 /endpoint/yr | 1.4-4.2 (est.) | estimate (L) | n/a | Elite adds dedicated Threat Advisors | S1-029, S1-056 |
| SentinelOne Managed AI Defense (Pax8) | per-endpoint single SKU, price not public | n/a | fact | n/a | EDR + Purple AI + managed hunting; MDR optional | S1-028 |
| Seqrite MDR (formerly HawkkWatch) | not published; no GeM/tender price found | n/a | fact | Add-on to Seqrite XDR | 24x7 monitoring by Seqrite Labs; SLA 6 h (med/high) and 24 h (low); emergency response; monthly reports. No warranty stated | SQ-024, SQ-025, GM-020, GM-021 |
| **Benchmarks** | | | | | | |
| Huntress Managed EDR | 8.99 /endpoint/mo MSRP, cheaper with volume | 8.99 | list | 50 seats (direct), 12 mo | 24/7 SOC, remediation, managed Defender AV; ITDR $4.80/identity; SIEM $4/source | GM-001, GM-002 |
| Red Canary MDR | 120 /endpoint/yr | 10.00 | AWS Marketplace | 12 mo (24 mo up to 50% off, 36 mo up to 67% off) | Account $100/yr, cloud resource $250/yr | GM-005 |
| eSentire Atlas Professional / Enhanced / Elite | 17 / 24 / 28 per user/mo (<=100); 16.15 / 22.80 / 26.60 (101-250) | 17-28 | list (shop) | 10 users, plus $2,500/yr launch fee | Elite adds DFIR and 365-day logs | GM-008 |
| Sophos MDR | 239.64 /user/yr | 19.97 | AWS Marketplace | 12 mo | 24/7 hunting, detection, IR (Sophos XDR is 136.60) | GM-003 |
| Arctic Wolf MDR Basic | 44,000 /yr for up to 100 users | ~36.7 at 100 users | AWS Marketplace | package | MDR; custom via private offer | GM-004 |
| Rapid7 Managed Threat Complete Essential | 73,000 /yr from 300 assets | ~20.3 | AWS Marketplace | 300 assets | n/a | GM-007 |
| Expel | 88,800 /yr per 500 cloud resources | n/a (no endpoint unit) | AWS Marketplace | n/a | n/a | GM-006 |
| Ekco (UK MSSP) MDR | GBP 7.84 / 8.71 / 9.68 per device/mo, plus GBP 5,000-7,500 onboarding | GBP 7.8-9.7 | G-Cloud 14 | n/a | Essentials / Standard / Premium | GM-009 |
| Blackpoint | quote-only | n/a | n/a | n/a | n/a | GM-011 |

### Cited Findings
- Falcon Complete Next-Gen MDR is GBP 240 per endpoint per year on G-Cloud 15. The price assumes a 2-year term and a 50-endpoint order. A local copy of CrowdStrike's own G-Cloud 15 filing has now been saved, which closes the XV-010 gap and agrees with CS-030 — [CrowdStrike G-Cloud 15 pricing](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92299/878511377697716-pricing-document-2026-01-09-1217.pdf)
- The CrowdStrike US pricing page lists Falcon Complete as "Contact sales", together with the Breach Prevention Warranty. The warranty pays up to $1M with EDR and up to $2M with EDR plus Identity Threat Protection — [CrowdStrike pricing](https://www.crowdstrike.com/en-us/pricing/) (CS-001f); [Warranty terms](https://www.crowdstrike.com/en-us/legal/crowdstrike-falcon-complete-warranty/) (CS-099)
- On the AWS Smart Business listing, Falcon Complete MDR for SMBs is $325.36 with a 299-endpoint minimum — [AWS](https://aws.amazon.com/smart-business/solutions/crowdstrike-falcon-complete-for-smbs) (CS-083)
- The North Carolina statewide contract caps "100% CrowdStrike Managed Service" at $131.25 per endpoint per year, with a 300-endpoint minimum. The all-modules software price under the same contract is $35.75, so the managed service costs about 3.7 times the software — [NC DIT 208M](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open) (CS-031)
- OverWatch is quote-only. It is licensed per endpoint/server, per active identity, or per server/VM/container — [CrowdStrike Counter Adversary Ops pricing](https://www.crowdstrike.com/en-us/platform/threat-intelligence/pricing/)
- Palo Alto's Unit 42 eXtended MDR for XSIAM EP and Cloud is $160 per endpoint per year on G-Cloud 15. The XDR-based Unit 42 MDR is "PER PANW QUOTE" — [PAN G-Cloud 15](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92331/914641640111043-pricing-document-2026-01-22-1053.pdf) (PA-029/PA-030)
- Trend's Service One "Complete" tier offers 24/7/365 high-alert monitoring, priority support, full advanced MDR and a designated service manager. The page shows no price — [Trend Service One](https://www.trendmicro.com/en_us/business/services/service-one.html)
- Trend's official Vision One credit rate card has no line for Managed XDR, MDR or Service One — [Trend credit requirements](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-req-for-apps-services)
- At CDW, Trend's legacy Managed XDR for Users Advanced (251-500 band) is $37.99 per user, and Worry-Free Managed XDR is $93.99 per user — [CDW](https://cdw.com/product/trend-micro-managed-xdr-detection-and-response-for-users-advanced-subscri/6020230) (TM-037, TM-035)
- Seqrite MDR acts on Seqrite XDR alerts. Its SLAs are 6 hours for medium/high-severity incidents and 24 hours for low-priority ones, and it includes emergency response and monthly reports. No price is given — [Seqrite MDR datasheet](https://www.seqrite.com/documents/en/datasheets/seqrite-mdr-datasheet.pdf)
- A 2026 GeM procurement (NECTAR, DST) buys a "Seqrite EPS Cloud Premium + XDR Bundle" renewal with no MDR line — [NECTAR pre-bid response](https://nectar.dst.gov.in/sites/default/files/Tenders/NECTAR%E2%80%99s%20response%20against%20Prebid%20meeting%20queries%20against%20Bid%20No.%20GEM2026B7888388%20%26%20GEM2026B7931697.pdf)
- Huntress Managed EDR is $8.99 per endpoint per month MSRP and cheaper at volume. Direct buyers face a 50-seat minimum per product and a 12-month term. The price includes a 24/7 SOC — [Huntress pricing](https://www.huntress.com/pricing)
- On AWS Marketplace, Sophos MDR is $239.64 per user per year and Sophos XDR is $136.60 — [AWS Sophos](https://aws.amazon.com/marketplace/pp/prodview-bdwmjj56pnzp2)
- On AWS Marketplace, Arctic Wolf MDR Basic is $44,000 a year for up to 100 users — [AWS Arctic Wolf](https://aws.amazon.com/marketplace/pp/prodview-7zolgtzc72onc)
- On AWS Marketplace, Red Canary is $120 per endpoint per year with $10 per unit overage. 36-month terms save up to 67% — [AWS Red Canary](https://aws.amazon.com/marketplace/pp/prodview-tch7tslmgofry)
- eSentire Atlas costs $17, $24 or $28 per user per month for up to 100 users (10-user minimum), and $16.15, $22.80 or $26.60 for 101-250 users. A $2,500 launch fee applies each year — [eSentire shop](https://shop.esentire.com/)
- On AWS Marketplace, Rapid7 Managed Threat Complete Essential is $73,000 a year from 300 assets, and Expel is $88,800 per 500 cloud resources — [AWS Rapid7](https://aws.amazon.com/marketplace/pp/prodview-c3zw6regnsbms); [AWS Expel](https://aws.amazon.com/marketplace/pp/prodview-65wyj23v3b3ea)
- Ekco, a UK MSSP, lists MDR on G-Cloud 14 at GBP 7.84, 8.71 or 9.68 per device per month, plus one-off onboarding of GBP 5,000 to 7,500 — [Ekco G-Cloud 14](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/703146/683138739291051-pricing-document-2025-07-31-1125.pdf)
- An aggregator puts the MDR market at about $3 to $45 per endpoint per month. It says Arctic Wolf, Red Canary, Sophos, Blackpoint and Microsoft are quote-only on their own sites — [SecurityBudget](https://securitybudget.com/blog/mdr-provider-pricing-compared)
- Microsoft's Defender Experts Suite requires 1,500 seats and E5, with up to 66% off during 2026 — [Microsoft blog](https://www.microsoft.com/en-us/security/blog/2026/01/06/introducing-the-microsoft-defender-experts-suite-elevate-your-security-with-expert-led-services/) (MS-047). An older Forrester projected TEI is reported to cite a $14 per employee per month list price for Defender Experts for XDR. I could not open the PDF to confirm this (L) — [Forrester TEI](https://www.microsoft.com/content/dam/microsoft/final/en-us/microsoft-brand/documents/Forrester-New-Tech-TEI-XDR.pdf)

### Inferences
- **How MDR prices scale.** Prices fall with volume and longer terms rather than with tiers. Red Canary gives up to 67% off for 36 months. eSentire cuts about 5% at 101 users. Huntress has unpublished volume breaks. CrowdStrike sets minimums of 50, 299 and 300 seats on different routes. Seat minimums are the main gate: CrowdStrike 50 to 300, Microsoft 1,500, Huntress 50, eSentire 10.
- **CrowdStrike vs the market.** Falcon Complete costs about GBP 20 (roughly USD 25 to 27) per endpoint per month at public list, against a market of USD 9 to 28. That puts it at the top of the band, though not out of the market. It is the only offering here with a published breach warranty.
- **Trend vs the market.** The CDW Managed XDR add-on, at about $3 per user per month if the price is annual, sits on top of Vision One credits. Trend's MDR therefore looks priced as a low add-on rather than a full service, but this rests on reseller data only.
- **Seqrite.** It has no public MDR price, no warranty, and SLA response times in hours. It is in the same quote-only position as CrowdStrike US, Microsoft and SentinelOne, so the lack of a price is not a gap against CrowdStrike or Trend. Seqrite has no equivalent of a warranty or a G-Cloud-style published price, so on transparency it trails CrowdStrike on frameworks and Trend on resellers.

### Gaps
- No US list price for Falcon Complete, Wayfinder, Defender Experts, Unit 42 MDR on XDR, Trend Service One or Seqrite MDR. Only frameworks, marketplaces, resellers and estimates exist.
- The OverWatch CDW.ca price comes from a search snippet only (bot wall), and its currency is unconfirmed.
- Trend Service One Essentials vs Complete pricing, and any credit-denominated MDR SKU, were not found.
- No Seqrite MDR price on GeM. The bid documents found cover EPS plus XDR only.
- No Blackpoint price was found, and no GSA Advantage MDR line prices were checked in this round.

## AI-assistant pricing models per vendor

### Takeaway
Every major vendor has moved AI to metered consumption with a free or bundled allowance:
- CrowdStrike: Charlotte AI credits, 50 free a month, with more quote-only.
- SentinelOne: Purple AI Singularity Credits, 80 per agentic investigation at $3.60 per 10 credits.
- Microsoft: Security Copilot SCUs at $4 provisioned and $6 overage per SCU-hour, with 400 SCUs a month per 1,000 E5 users included.
- Palo Alto: AgentiX compute units, with a free quota and a 50-CU minimum. The only $ rate is a $150 XDR compute unit on G-Cloud.
- Trend: no separate AI price found. Companion/agentic AI sits inside Vision One credits, and only Agentic SIEM and AI Application Security have published credit rates.
- Seqrite: no AI-assistant SKU or price found.

### AI pricing-model table

| Vendor / AI product | Model | Published rate | Free / bundled allowance | Pack sizes | Source |
|---|---|---|---|---|---|
| CrowdStrike Charlotte AI / Agentic SOAR | AI credits, consumption | none published; CDW "Charlotte AI 1 license" $87.99 (snippet, term and unit unclear, L) | 50 free credits/month ("hundreds of prompts or agent interactions") for Insight XDR, AI Premium, CAO Elite or paid NG-SIEM customers; NG-SIEM credit allotment tied to ingestion | contact sales | GM-013, GM-014, CS-070, CS-051 |
| CrowdStrike Falcon Flex / Flex for Services | pre-committed dollar pool drawn down across modules and (since Mar 2026) services | n/a | "Zero Dollar Flex Fund" (200 hrs services) | n/a | XV-025, XV-037, CS-084 |
| SentinelOne Purple AI | bundled in Complete / Commercial / Enterprise ("Includes Purple AI"); agentic investigations metered in Singularity Credits | 80 credits per investigation; overage $3.60 per 10 credits (= $28.80 per investigation) | free trial for Complete/Commercial to 15 Aug 2026 | prepaid packs expire after 12 months; pack sizes "subject to change" | S1-019, S1-025, S1-026, S1-027, XV-029 |
| Microsoft Security Copilot | SCU per hour | $4 per provisioned SCU-hour (min 1); $6 per overage SCU | E5/E7: 400 SCUs/month per 1,000 users, cap 10,000 | hourly provisioning | MS-017, MS-017a, MS-023, MS-023a, GM-026 |
| Palo Alto Cortex AgentiX / XDR ONE | compute units (CU) | G-Cloud 14 XDR CU add-on $150 (2024); no AgentiX $ rate published | free yearly CU quota by licence size; CU currently consumed only by XQL queries | minimum purchase 50 CU | PA-013, PA-058, PA-064, GM-019; XDR ONE = XDR Pro + Agentic Endpoint Security (PA-043) |
| Trend (TrendAI) Companion / agentic | inside TrendAI Flex (credits); no separate AI SKU found | Agentic SIEM: 3 credits/GB analytic ingestion; AI Application Security 600-800 credits/instance/month; 1 credit ≈ $1 on AWS | not found | credits bought upfront for a term, drawn down monthly | TM-012, TM-015, TM-061, TM-062 |
| Seqrite | no AI-assistant SKU or price found | n/a | n/a | n/a | gap |

### Cited Findings
- CrowdStrike gives eligible customers "50 free Charlotte AI credits monthly, unlocking up to hundreds of prompts or agent interactions … Need more credits? Contact us to explore licensing options." Eligibility requires Falcon Insight XDR, Adversary Intelligence Premium, Counter Adversary Operations Elite, or paid NG-SIEM ingestion — [CrowdStrike free credits](https://go.crowdstrike.com/charlotte-ai-50-free-credits.html)
- Charlotte Agentic SOAR uses "Flexible, credit-based pricing". "Credit allotment for Falcon Next-Gen SIEM customers is based on data ingestion" — [Agentic SOAR pricing](https://www.crowdstrike.com/en-us/platform/charlotte-ai/agentic-soar/pricing/). This agrees with CS-070.
- Charlotte AI is not included in the Go, Pro or Enterprise list bundles and runs on AI credits. One practitioner thread says Detection Triage in workflows consumes no credits but still needs the paid Charlotte SKU — [Flamingo](https://www.flamingo.run/blog/crowdstrike-charlotte-ai)
- CrowdStrike's Q4 FY26 call reported Charlotte usage up more than sixfold year on year, with Charlotte ARR more than tripled. This comes from a search summary of the transcript, not the transcript text (M) — [Motley Fool transcript](https://www.fool.com/earnings/call-transcripts/2026/03/03/crowdstrike-crwd-q4-2026-earnings-transcript/)
- I could not confirm the CDW $87.99 Charlotte AI figure. The pages are bot-walled and the 1-year SKU shows "Request Pricing". It conflicts with the credit model and may be a legacy per-seat SKU — [CDW](https://www.cdw.com/product/crowdstrike-charlotte-ai-subscription-license-1-license/7868569) (CS-051, L)
- SentinelOne: "Each Agentic Investigation consumes 80 Singularity Credits … at $3.60 per 10 Credits" — [SentinelOne Purple AI notice](https://www.sentinelone.com/notice/purple-ai/) (S1-025). Management reported Purple AI attach above 50% and renamed Complete to the "Complete AI bundle" (S1-039).
- Microsoft charges $4 per provisioned SCU-hour with a minimum of 1 provisioned SCU, and $6 per overage SCU. E5 includes 400 SCUs a month per 1,000 user licences, up to 10,000 — [Security Copilot pricing](https://www.microsoft.com/en-us/security/pricing/microsoft-security-copilot/) (MS-017/023/023a)
- "Cortex AgentiX provides a free yearly quota of compute units (CU) allocated according to your license size. The minimum purchase amount is 50 compute units. Compute units consumption currently applies only to XQL queries." — [Cortex docs](https://cortex-docs.paloaltonetworks.com/cortex-agentix/configure-cortex-agentix/data-management/manage-compute-units)
- The only $ figure for Palo Alto compute units is $150 per CU for Cortex XDR Pro/Cloud on G-Cloud 14 (2024). The "$150 AgentiX CU" in the brief comes from this XDR line, not from an AgentiX price list — [PAN G-Cloud 14](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/documents/92220/590439938950691-pricing-document-2024-04-30-1510.pdf) (PA-013)
- Trend's official credit rate card covers Agentic SIEM & XDR, AI Application Security and others. It has no line for Companion or an AI assistant — [Trend credit requirements](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-credit-req-for-apps-services)

### Inferences
- **Pattern: "free allowance plus metered overage".** CrowdStrike gives 50 credits, Microsoft 400 SCUs per 1,000 E5 users, Palo Alto a CU quota, and SentinelOne bundles Purple chat and meters only agentic investigations. Where a rate is visible, a single agentic investigation costs in the tens of dollars (S1 $28.80).
- **Seqrite and Trend.** Neither has a separately priced AI assistant. For Seqrite this is not a pricing gap against Trend, which also has no separate AI price. Against CrowdStrike, the gap is in capability rather than price.

### Gaps
- No CrowdStrike $ per Charlotte credit and no credit-to-action conversion. No public Charlotte or Flex rationale quote was found in transcripts this round.
- No Trend Companion pricing statement and no Trend token-cost commentary was found.
- No AgentiX $ per CU. XDR ONE pricing is unpublished.
- No Purple AI credit pack sizes are published ("subject to change").
- No Seqrite AI-assistant offering or price was found.
