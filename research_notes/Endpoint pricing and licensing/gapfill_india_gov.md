# Gap-fill: India INR pricing, GeM awards, and US/UK public-sector price sheets (as of 7 Dec 2026)

Evidence register: `research/pricing/sources_gapfill_india_gov.csv` (GI-001 to GI-032). Local copies: `research/pricing/evidence/gapfill_india_gov/`. Earlier-round IDs (CS-, S1-, TM-, MS-, PA-, SQ-, XV-) are cited where this round agrees or conflicts with them. Currencies are kept native: INR for India, USD for the US, GBP for the UK. No FX conversion was applied.

**Coverage at a glance**
- **North Carolina 208M (Sophos, Trellix):** extracted in full. There are no SentinelOne rows to extract.
- **Texas DIR:** discount percentages found for CrowdStrike, Palo Alto and SentinelOne. A June 2026 CrowdStrike MSRP file was also found. Nothing was found for Trend or Microsoft.
- **UK G-Cloud 15:** Microsoft Defender prices found. SentinelOne, Trend and Sophos have no G-Cloud 15 unit price.
- **India INR prices:** mostly reseller ranges and snippets, so confidence is Low (L).
- **GeM awards:** the target was 10 or more. Only 2 new awards were usable, plus the 2 Seqrite awards from round 1. This is the main shortfall.

---

## 1. INR price per endpoint per year via Indian channels

### Takeaway
Only Microsoft and Seqrite publish official INR endpoint prices. Every other vendor is quote-only in India. The figures available are partner "indicative ranges" and marketplace snippets.

On those figures, K7, eScan and Kaspersky sit at roughly ₹450–1,800 per device per year, the same band as Seqrite. Sophos Intercept X Advanced is quoted at ₹2,500–4,500 for small deployments. CrowdStrike, SentinelOne and Palo Alto have no public INR price.

### India price table (per endpoint or user per year unless stated)

| Vendor / product | INR price | GST | Type | Source (ID) | Conf. |
|---|---|---|---|---|---|
| **Seqrite** EPP SME Regular → Enterprise Suite Std (benchmark) | MRP ₹950–6,300; web ₹665–4,410 (1–50 endpoints) | + GST | list (vendor) | SQ-004a–h (round 1) | H |
| Seqrite on GeM: EPP Cloud Premium 1 yr | ₹1,003 | GeM prices normally all-inclusive | marketplace | SQ-012 (round 1) | M |
| **Microsoft** Defender for Business | ₹250/user/month (= ₹3,000/yr) | + GST | list | MS-036 (round 1) | H |
| Microsoft 365 Business Premium (corroboration) | ₹1,830/user/month (MS en-in) vs "roughly ₹1,850" (Cloudfy) | + GST | list / reseller | MS-036; [GI-030](https://cloudfysystems.com/blog/sophos-intercept-x-pricing-india-2026) | M (agree within ~1%) |
| **Sophos** Intercept X Advanced, 10–25 devices | ₹2,500–4,500 | not stated | reseller (indicative) | [GI-019](https://cloudfysystems.com/blog/sophos-intercept-x-pricing-india-2026) | L |
| Sophos Central Endpoint Standard / Advance | Rs 59 / Rs 79 per user per month (= ₹708 / ₹948 per yr) | excl. GST | marketplace (likely stale) | [GI-020](https://www.techjockey.com/detail/sophos-endpoint-protection) | L |
| Sophos Central Intercept X Advanced 1 yr | ₹999 per piece | unknown | reseller snippet | [GI-021](https://m.indiamart.com/pakharetechnologies/new-items.html) | L |
| **K7** Endpoint Security | ₹800–1,200 (10–25 users); ₹650–1,000 (26–100); ₹500–800 (101–500) | not stated | reseller (indicative) | [GI-022](https://cloudfysystems.com/blog/k7-endpoint-security-pricing-india-2026) | L |
| K7 Enterprise Security | ₹1,200–1,800 / ₹1,000–1,500 / ₹800–1,200 | not stated | reseller (indicative) | GI-022 | L |
| K7 Total Security for Business | ₹1,600–2,400 / ₹1,400–2,000 / ₹1,100–1,600 | not stated | reseller (indicative) | GI-022 | L |
| K7 Endpoint Security Advance 1 yr | ₹600 per unit | unknown | reseller snippet | [GI-023](https://dir.indiamart.com/delhi/k7-antivirus-software.html) | L |
| **eScan** Corporate 360 | ₹3,196 (unit basis not stated) | unknown | review | [GI-024](https://www.pcquest.com/review/escan-corporate-360-antivirus-review) | L |
| eScan endpoint (IndiaMART) | ₹600–2,869 per piece | unknown | reseller snippet | GI-024 | L |
| **Kaspersky** Endpoint Security for Business Select 1 yr | GeM offer ₹500 vs MRP ₹1,599 (min qty 10); IndiaMART ₹450–1,800 | GeM normally all-inclusive | marketplace snippet | [GI-025](https://org.gem.gov.in/cart/cart_global/directBuy/746072) | L |
| **Trend Micro** Worry-Free Services / Apex One | WFS ₹950–1,500; WFS Advanced "from ₹1,800"; Apex One ₹1,200–2,xxx | varies | reseller | TM-055–057 (round 1) | L–M |
| **CrowdStrike** Falcon Go / Pro | Go ~₹5,600; Pro ~₹9,000+ (partner estimate) | not stated | reseller | CS-091 (round 1) | L |
| **SentinelOne** | no INR price found | — | — | [GI-029](https://peerspot.com/questions/what-is-your-experience-regarding-pricing-and-costs-for-sentinelone); S1-050 | — |
| **Palo Alto Cortex** | no INR price found | — | — | PA-067 (round 1) | — |

### Cited Findings
- Cloudfy Systems, an Indian multi-vendor partner, prices Sophos Intercept X Advanced at "₹2,500–₹4,500 per device per year" for 10–25 devices, depending on term length. — [GI-019](https://cloudfysystems.com/blog/sophos-intercept-x-pricing-india-2026)
- Techjockey lists Sophos Central Endpoint Standard at "Rs 59/- per user per month" and Advance at "Rs 79/- per user per month". Techjockey shows its prices "Exclusive of all taxes". — [GI-020](https://www.techjockey.com/detail/sophos-endpoint-protection)
- The Cloudfy K7 guide says K7 pricing is not published on the K7 website and is quoted by resellers. It gives the per-device ranges in the table above. — [GI-022](https://cloudfysystems.com/blog/k7-endpoint-security-pricing-india-2026)
- That guide's 3-year examples imply about a 20% multi-year saving. Example: 50 users on Enterprise cost "₹62,500/yr" on 1-year terms versus "₹1,50,000" for 3 years. Its 200-user example looks internally inconsistent, so it is not used. — [GI-022](https://cloudfysystems.com/blog/k7-endpoint-security-pricing-india-2026)
- eScan's corporate online store shows no prices in its static HTML, only a product list. — [GI-031](https://escanav.com/en/online-store/antivirus-for-corporate.asp)
- A GeM direct-buy listing for Kaspersky Endpoint Security for Business Select (1 year) showed ₹500 against an MRP of ₹1,599, with a minimum of 10 units per consignee. This comes from a search snippet; org.gem.gov.in could not be resolved from this environment. — [GI-025](https://org.gem.gov.in/cart/cart_global/directBuy/746072)
- No Indian reseller, distributor or marketplace page gave an INR price for SentinelOne. An Indian user on PeerSpot in 2022 cited "$3 to $4 per endpoint" with the period unstated. That comment is anecdotal. — [GI-029](https://peerspot.com/questions/what-is-your-experience-regarding-pricing-and-costs-for-sentinelone)

### Inferences
- If the indicative ranges are taken at face value, the local mid-market band is K7 Enterprise ₹800–1,800, Kaspersky ₹450–1,800 and eScan ₹600–2,900. Seqrite's web prices of ₹665–4,410 overlap that band. Seqrite's EDR-class Standard editions (₹1,680–4,410 web) sit nearer Sophos Intercept X Advanced (₹2,500–4,500) than K7.
- Microsoft Defender for Business at ₹3,000 per user per year (+GST) costs more per seat than every Indian EPP figure here. It is cheaper only where Business Premium (₹21,960 per user per year) is already being bought for other reasons. This is arithmetic only: ₹1,830 × 12 = ₹21,960.

### Gaps
- **No primary INR price list** was found for K7, eScan, Kaspersky, Sophos, CrowdStrike, SentinelOne, Palo Alto or Trend.
  - Searched: Techjockey (the K7 Enterprise URL redirects to a consumer product; the eScan URL returns 404), IndiaMART, eScan's store, Cloudfy, and GeM catalogue pages.
  - Not reached: Redington, Ingram Micro India, iValue, Savex and Rashi. They do not publish price lists publicly.
  - Not opened: Amazon.in and Flipkart enterprise SKUs. They mostly carry consumer packs.
- **GeM catalogue prices** (mkp.gem.gov.in, org.gem.gov.in) could not be fetched. One page showed "Category down for maintenance"; the other domain would not resolve. The GeM figures above come from search snippets only.
- **GST:** only Techjockey (excl. GST) and Microsoft en-in (+GST) state their tax basis. The Cloudfy and IndiaMART figures do not say.

---

## 2. GeM / CPPP award (L1) prices for endpoint security

### Takeaway
The target of 10 or more brand-named awards was **not met**. Usable awards with arithmetic:
- 2 Seqrite awards from round 1;
- 1 unbranded "Total Security" reverse auction (new);
- 1 dated K7 award from 2019 (new).

None name CrowdStrike, SentinelOne, Palo Alto or Sophos. Trend Apex One and Microsoft Defender appear in GeM/CPPP bids, but no L1 price was retrievable.

### GeM award table (₹ per endpoint per year)

| Bid | Buyer | Product | Qty | L1 (₹) | Arithmetic → ₹/endpoint/yr | Source | Conf. |
|---|---|---|---|---|---|---|---|
| GEM/2025/B/6839015 | Panchkula, Haryana | Seqrite EPP Enterprise Suite, 3 yr (501+ users) | 600 | 10,77,600 | 10,77,600 ÷ 600 = 1,796 per 3 yr ÷ 3 = **599** | XV-012 (round 1) | M |
| GEM/2024/B/5423227 | (see SQ-014) | Seqrite EPS 7.6 Total, 1-yr renewal | 380 | 9,47,610.17 | 9,47,610.17 ÷ 380 = **2,494** (may include other lines/GST; SQ-013 shows a ₹686/licence line) | XV-013 / SQ-014 (round 1) | M |
| GEM/2025/R/437821 | Ferro Scrap Nigam Ltd (Ministry of Steel), Durgapur | "Total Security 10 users 1 year antivirus" (brand not shown) | 2 packs | 9,940 (L2 9,950 price-match; L3 11,998) | 9,940 ÷ 2 = 4,970 per pack ÷ 10 = **497** | [GI-026](https://bidplus.gem.gov.in/bidding/bid/getBidResultView/7402178/participated) | M |
| GEM/2019/B/286964 | Ministry of Communications, Ahmedabad | K7 Total Security 10-user | 2 packs | 13,400 | 13,400 ÷ 2 = 6,700 ÷ 10 = **670** (2019) | [GI-027](https://tenderkart.in/tender/931db27a-5ede-4a0b-bf1a-7c1a45d531df) | L |
| GEM/2025/B/6911041 | Ministry of Coal | M365 licences + Defender endpoint + managed service | — | not retrieved | — | [GI-028](https://tenderkart.in/tender/19468443-a80c-4cd6-8cab-8bd77a3b76a6) | L |
| ECGC RFP Jan 2024; ECIL GeM bid Oct 2025 | ECGC; ECIL | Trend Apex One renewal (750 + 50); Apex One with DLP+ | 800 | not public | — | TM-058 (round 1) | — |

GST: GeM bid prices are normally quoted all-inclusive. This was not verified for each bid above.

### Cited Findings
- The GeM BidPlus result page for RA GEM/2025/R/437821 shows:
  - L1: Agile Innotech, ₹9,940.00, for 2 × "TOTAL SECURITY 10 USERS 1YEAR ANTIVIRUS";
  - L2: Brent Enterprises, ₹9,950.00, marked "Price Match Accepted";
  - L3: ₹11,998.00;
  - no brand named. — [GI-026](https://bidplus.gem.gov.in/bidding/bid/getBidResultView/7402178/participated)
- An aggregator records GEM/2019/B/286964 as won by Technogix at L1 ₹13,400 for two K7 Total Security 10-user licences (₹6,700 each). Only the search summary was seen, because the page returned 403. — [GI-027](https://tenderkart.in/tender/931db27a-5ede-4a0b-bf1a-7c1a45d531df)
- A Ministry of Coal GeM award (GEM/2025/B/6911041) lists Microsoft M365 licences with Defender endpoint licences. The price could not be retrieved. — [GI-028](https://tenderkart.in/tender/19468443-a80c-4cd6-8cab-8bd77a3b76a6)

### Inferences
- GeM awards for small-pack "total security" antivirus clear at about ₹500–670 per user per year. The Seqrite Enterprise Suite 3-year award clears at about ₹599 per endpoint per year. Indian government price discovery for EPP therefore sits near ₹500–600, well below the vendor MRPs.
- The ₹2,494 Seqrite renewal figure is an outlier. It likely bundles other line items or a higher edition. Treat it as an upper bound.

### Gaps
- **Fewer than 10 brand-named awards.** GeM result pages are public, but bids can only be found by bid number. The BidPlus advanced search needs a session, and automated querying of it was blocked in this environment as unauthorised access. Aggregators (Tenderkart, BidAssist, Tender247) returned 403 or gave snippets only.
- **No GeM award was found naming CrowdStrike, SentinelOne, Palo Alto Cortex, Sophos or eScan.** S1-051 and CS-106 report the same miss. Indian EDR bids are usually written vendor-neutral with Make-in-India / local-content clauses.
- To finish this table, someone needs to log into GeM BidPlus by hand, search bid results for "Endpoint Protection Software / Appliances (V3)" and "EDR", and open the "View Bid Results" page for each bid.

---

## 3. North Carolina statewide contract 208M: SentinelOne, Sophos and Trellix rows

### Takeaway
The 208M reseller price list (same PDF as CS-031/XV-007) has **no SentinelOne rows**. Sophos (via SHI) and Trellix (via SHI) are fully priced, as per-endpoint annual ceilings for years 4 and 5. Sophos Intercept X Advanced with EDR has a government ceiling of $18.01 per endpoint per year, against CrowdStrike "all modules" at $35.75.

### Government price table: NC 208M (USD per endpoint per year, years 4 and 5 ceilings, identical)

| Vendor (reseller) | SKU / product | Price | ID |
|---|---|---|---|
| Sophos (SHI) | CEAM1GSCU Central Endpoint Protection (Good) | $4.90 | [GI-001](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open) |
| Sophos (SHI) | CIXM1GSCU Central Intercept X with Endpoint Advanced (Better) | $8.88 | GI-002 |
| Sophos (SHI) | CAEM1GSCU Central Intercept X Advanced with EDR (Best) | $18.01 | GI-003 |
| Sophos (SHI) | Server: Central Server Protection $20.94; IX Adv for Server $33.52; IX Adv for Server with EDR $52.90 | — | GI-004 |
| Sophos (SHI) | MTR Standard add-on endpoints $23.57; MTR Advanced add-on endpoints $55.94 (servers $22.07 / $52.40) | — | GI-005 |
| Trellix (SHI) | MVISION Standard $17.44; MVISION Plus $35.59; MVISION EDR 7-day $23.78; EDR Premium 90-day $63.99; MOVE AV VDI $10.87 | — | GI-006 |
| CrowdStrike (DLT), for comparison | AV only $5.25; all modules $35.75; managed $131.25 | — | CS-031 / XV-007a (round 1) |
| SentinelOne | not on 208M | — | GI-007 (agrees with S1-049) |

### Cited Findings
- The SHI Sophos price list shows these rows:
  - "SKU CEAM1GSCU … YR 4 $4.90 YR 5 $4.90 … Central Endpoint Protection Good";
  - "CIXM1GSCU $8.88 … Central Intercept X with Endpoint Advanced … Better";
  - "CAEM1GSCU $18.01 … Central Intercept X Advanced with EDR … Best".
  — [GI-001–003](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open)
- Sophos MTR add-ons are priced at $23.57 (Standard) and $55.94 (Advanced) per endpoint. Each row says "Must have Intercept X with EDR to add". — [GI-005](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open)
- The SHI Trellix list gives Year 4 / Year 5 prices: "MVISION Standard 1:1BZ $17.44", "MVISION EDR 1:1 BZ 7 Day Storage $23.78", "MVISION EDR Premium 1:1BZ 90DayStorage $63.99". — [GI-006](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open)
- The document's sections are Broadcom/Symantec, SHI Sophos, SHI and Carahsoft Trellix, DLT and SHI CrowdStrike, and Presidio Cisco. There is no SentinelOne section. — [GI-007](https://it.nc.gov/documents/files/208m-endpoint-reseller-price-list/open)

### Inferences
- **Fully loaded endpoint at these NC ceilings (product plus managed service):**
  - Sophos EDR + MTR Advanced: $18.01 + $55.94 = $73.95;
  - CrowdStrike Falcon Complete: $131.25.
- **Discounts versus public list prices** (S1-/CS- list figures and Sophos's $30/$53 reported list):
  - Sophos's government EDR price is about 34% of its reported XDR list price ($18.01 ÷ $53).
  - CrowdStrike's all-modules price is about 19% of Falcon Enterprise list (cross_vendor_models.md).
- **Caveat on row labels:** in the scanned tables, the product name sits on the line below each SKU price row. This mapping was read from the image layout and is consistent across all rows.

### Gaps
- The Carahsoft Trellix pages (PDF pp. 13–15) were not transcribed. Only the SHI Trellix rows are captured.
- The 208M volume bands and the contract's start year (2019 RFP) mean these are older ceilings. The document is dated 2024 and shows no 2026 refresh.

---

## 4. Texas DIR: discount off MSRP (Appendix C)

### Takeaway
Texas DIR cybersecurity contracts set **small minimum discounts off MSRP**:
- CrowdStrike: 11% (Insight, DIR-CPO-4877) and 15% (Presidio, DIR-CPO-4859);
- SentinelOne: 10% (Presidio);
- Palo Alto: 28% (Insight) and 12% for subscriptions (Presidio).

Insight's June 2026 CrowdStrike MSRP file also prices Falcon in 17 volume tiers. Falcon Enterprise runs from $122.31 at Tier 1 to $22.67 at Tier 17.

### Government price table: Texas DIR

| Contract (reseller) | Vendor | Discount off MSRP | ID |
|---|---|---|---|
| DIR-CPO-4877 (Insight) | CrowdStrike SaaS | 11% (training 5%, maintenance/support 2%) | [GI-008](https://www.insight.com/content/dam/insight/en_US/pdfs/ips/Texas-Docs/DIR-CPO-4877AppendixCPricingIndex.pdf) |
| DIR-CPO-4877 (Insight) | Palo Alto Networks products | 28% (services 5%) | GI-008 |
| DIR-CPO-4859 (Presidio), Amendment 1, 2023 | CrowdStrike endpoint SaaS | 15% | [GI-011](https://www.presidio.com/wp-content/uploads/2023/07/DIR-CPO-4859_Appendix_C_Pricing_Index_per_Amendment_1.pdf) |
| DIR-CPO-4859 | SentinelOne SaaS (Protect / Control / Complete / Ranger) | 10% (support 7%; Vigilance MDR & TAM 5%) | GI-011 |
| DIR-CPO-4859 | Palo Alto subscription licences | 12% (hardware & platform 10%) | GI-011 |
| DIR-CPO-4859 | Carbon Black 8% / 6% / 2% (renewals); Cybereason 10.6%; Fortinet software 27.5%; Tanium 4–6% | — | GI-011 |
| DIR-CPO-5687 (Carahsoft, SentinelOne per S1-048) | SentinelOne | Appendix C not obtained; contract text confirms the mechanism | [GI-012](https://static.carahsoft.com/concrete/files/7417/4776/6938/DIR-CPO-5687_Contract.docx.pdf) |
| Trend Micro, Microsoft | — | not found | — |

**CrowdStrike MSRP on DIR-CPO-4877, June 2026 ([GI-009](https://www.insight.com/content/dam/insight/en_US/pdfs/ips/Texas-Docs/dir-cpo-4877/CrowdStrike-20260600.pdf)), with arithmetic at the 11% discount ([GI-010](https://www.insight.com/content/dam/insight/en_US/pdfs/ips/Texas-Docs/dir-cpo-4877/CrowdStrike-20260600.pdf)):**

| SKU | Tier 1 MSRP | Tier 17 MSRP | T1 × 0.89 |
|---|---|---|---|
| Falcon Endpoint Protection Pro | $70.56 | $13.07 | $62.80 |
| Falcon Endpoint Protection Enterprise | $122.31 | $22.67 | $108.86 (T17: $20.18) |
| Falcon Endpoint Protection Premium | $140.65 | — (T5 $92.29) | $125.18 |
| Falcon Prevent / Falcon Insight (each) | $94.08 | — | $83.73 |
| Falcon Complete w/ Threat Graph Standard (+300) | $324.41 | — | $288.72 |

### Cited Findings
- Insight Appendix C reads: "Crowdstrike – SaaS 11% … Palo Alto Networks 28% … Crowdstrike – Maintenance/Support 2%". — [GI-008](https://www.insight.com/content/dam/insight/en_US/pdfs/ips/Texas-Docs/DIR-CPO-4877AppendixCPricingIndex.pdf)
- The CrowdStrike file reads: "CS.EPPENT.SOLN.T1 Falcon Endpoint Protection Enterprise (Formerly Flexible Bundle) Tier 1 $122.31". The price runs down to Tier 17 at $22.67. — [GI-009](https://www.insight.com/content/dam/insight/en_US/pdfs/ips/Texas-Docs/dir-cpo-4877/CrowdStrike-20260600.pdf)
- Presidio Appendix C reads: "Crowdstrike SaaS Endpoint Security Software 15.00%" and "SentinelOne SaaS … Endpoint Protect, Control, Complete, Ranger 10.00%". — [GI-011](https://www.presidio.com/wp-content/uploads/2023/07/DIR-CPO-4859_Appendix_C_Pricing_Index_per_Amendment_1.pdf)
- The DIR contract template says: "The minimum Customer discount for all products and services will be the percentage off List Price or MSRP … as specified in Appendix C". Customers may negotiate deeper discounts. — [GI-012](https://static.carahsoft.com/concrete/files/7417/4776/6938/DIR-CPO-5687_Contract.docx.pdf)

### Inferences
- **The DIR CrowdStrike MSRP is not the web list price.** DIR Falcon Enterprise Tier 1 is $122.31, while the public web ladder lists Falcon Enterprise at $184.99 (CS- register). The DIR file uses an older "Flexible Bundle" SKU family with volume tiers, so the two are not directly comparable. The tier boundaries are not defined in the file.
- **Texas, CrowdStrike Enterprise at the deepest tier:** after the 11% discount, about $20 per endpoint per year. That matches North Carolina's "additional modules" ceiling of $18.25–21.44 (XV-007). Large US public buyers therefore land at about $20–40 per endpoint for CrowdStrike EDR.
- **The DIR minimums are floors, not street prices.** Vendr reports CrowdStrike discounts averaging about 14%, rising to 25–35% on multi-year deals (XV-001). The 11–15% DIR floors sit at the shallow end of that range.

### Gaps
- Appendix C was not found for Trend Micro or Microsoft on any DIR contract. Microsoft is usually bought through DIR's separate software-reseller (SHI/Dell/CDW) contracts, which were not opened.
- Carahsoft DIR-CPO-5687 Appendix C (SentinelOne) was not obtained. The index links that were downloaded turned out to be CyberArk and ExtraHop SLAs and were deleted.
- **Not attempted this round (out of tool budget): NASPO ValuePoint and OMNIA price files.**

---

## 5. UK G-Cloud 15: SentinelOne, Trend, Microsoft Defender and Sophos

### Takeaway
On G-Cloud 15, **Microsoft Defender is clearly priced**:
- Defender for Business: £27.60 per licence per year (or £2.76 per month);
- CSP "price not to exceed": MDE P1 at £36.30 / £3.45 and MDE P2 at £63.00 / £6.00;
- managed EDR on Defender: £2.39–4.40 per endpoint per month.

**SentinelOne, Trend and Sophos have no G-Cloud 15 per-unit price.** Their listings exist but show POA or no figure. The only SentinelOne figure is £15 per user from G-Cloud 14.

### Government price table: G-Cloud 15 (GBP, ex VAT unless stated)

| Supplier / service | Product | Price | ID |
|---|---|---|---|
| Quadris, M365 Modern Workplace | Defender for Business | £27.60 per licence per year; £2.76 per month | [GI-013](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/719953/200118919256409-pricing-document-2026-01-21-1449.pdf) |
| Quadris | Defender Suite add-on (frontline workers); Defender + Purview FLW | £74.40/yr; £120.00/yr | GI-013 |
| CSP "price not to exceed", Government pricing | DfB 36.30 / 3.45; MDE P1 36.30 / 3.45; MDE P2 63.00 / 6.00; MDE F1 2.31 | per user (see note) | [GI-014](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92245/994159933326165-pricing-document-2026-01-29-1438.pdf) |
| Managed EDR for Microsoft Defender | MDR service only | £4.40 per endpoint per month (1–499) falling to £2.39 (4,000–4,999); £1,350 setup; ex VAT | [GI-015](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92809/231310329406131-pricing-document-2026-01-19-1648.pdf) |
| Insight, Comprehensive Endpoint Security Assurance | Service | £3.50 / 4.50 / 5.50 per endpoint per month | [GI-032](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92295/390293269916336-pricing-document-2026-01-27-1358.pdf) |
| Somerford / mnemonic Argus EDR | Monitoring only (licences extra) | 250 devices £6,956; 500 £9,021; 1,000 £12,934 | [GI-016](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/584424/596830129347992-pricing-document-2026-01-22-1216.pdf) |
| CrowdStrike, for comparison | Falcon Complete Next-Gen MDR | £240 per endpoint per year | CS-030 (round 1) |
| SentinelOne | — | no G-Cloud 15 price; G-Cloud 14 £15 per user (snippet) | [GI-017](https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-14/services/987929716758244) |
| Trend Micro (Softcat, Phoenix: Vision One) | — | no price shown on G-Cloud 15 | [GI-018](https://www.applytosupply.digitalmarketplace.service.gov.uk/g-cloud/services/303500277886690); TM-059 (G-Cloud 14: £10.50 per licence) |
| Sophos | — | not found | — |

### Cited Findings
- Quadris G-Cloud 15 reads: "Microsoft Defender for Business P1Y Annual Licence Per Year 27.60 … P1M Monthly Month 2.76". — [GI-013](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/719953/200118919256409-pricing-document-2026-01-21-1449.pdf)
- A CSP G-Cloud 15 sheet publishes a "Price not to Exceed" and charges the lower of that and the current price. Under "Government Pricing" it lists MDE P1 at "36.30" and "3.45", and MDE P2 at "63.00" and "6.00". Both figures in each pair carry the "Monthly" billing-plan label. — [GI-014](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92245/994159933326165-pricing-document-2026-01-29-1438.pdf)
- The Managed EDR for Microsoft Defender sheet reads: "1 – 499 £4.40 … 250 endpoints = £1,100 … £13,200 … Prices exclude VAT". It adds a multi-year discount of at least 5% for 24 months and at least 10% for 36 months. — [GI-015](https://assets.applytosupply.digitalmarketplace.service.gov.uk/g-cloud-15/documents/92809/231310329406131-pricing-document-2026-01-19-1648.pdf)

### Inferences
- **How to read the GI-014 pairs:** most likely the higher figure is an annual-commitment price per year and the lower is a monthly price. On that reading:
  - MDE P1 ≈ £36.30 per user per year;
  - MDE P2 ≈ £63 per user per year;
  - Defender for Business ≈ £27.60–36.30 per user per year, which corroborates GI-013.
  - The labelling is ambiguous, so confidence is Medium (M).
- **UK public-sector total cost:** MDE P2 (about £63 per year) plus a partner MDR (£2.39–4.40 per month, i.e. £29–53 per year) comes to about £92–116 per endpoint per year. CrowdStrike Falcon Complete is £240 per year (CS-030).

### Gaps
- **SentinelOne, Trend and Sophos:** no G-Cloud 15 pricing document with a per-endpoint figure was found. Two G-Cloud 15 PDFs in the result set came back as XML error pages. The SentinelOne G-Cloud listing 926527003410252 returns 404.
- **The supplier behind GI-014 and GI-015 is not named** in the extracted text. The document IDs are recorded.
