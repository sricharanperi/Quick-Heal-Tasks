# CrowdStrike: endpoint-protection competitive deep dive (as of 26 Nov 2026)

Scope note: CrowdStrike's fiscal year ends 31 January. FY25 = year to 31 Jan 2025, FY26 = year to 31 Jan 2026, and FY27 Q2 = quarter to 31 Jul 2026. Q3 FY27 results (quarter to 31 Oct 2026) had not been found in searches as of 26 Nov 2026. They are normally reported in early December, so treat Q2 FY27 as the latest reported quarter. A 4-for-1 stock split took effect after the close on 1 Jul 2026, so per-share figures before and after that date are not comparable.

## 1. Financials, metrics and management strategy

### Takeaway
CrowdStrike reached $5.84B ARR at 31 Jul 2026, up 25% YoY. Net new ARR is growing again (record $333M in Q2 FY27, up 51%), helped by Falcon Flex ($2.29B ARR, up 101%) and AI security demand. That puts the July 2024 outage firmly behind it financially. Gross retention held at about 97%. The growth story has shifted from "endpoint" to "platform consolidation + agentic SOC + securing AI".

### Cited Findings
**FY25 (year to 31 Jan 2025)**
- Total revenue was $3.95B, up 29%. Subscription revenue was $3.76B, up 31%. Ending ARR was $4.24B, up 23%. Q4 net new ARR was $224.3M — [CRWD Q4 FY25 release](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-reports-fourth-quarter-and-fiscal-year-2025)
- Gross dollar retention was 97% (Q4 FY25 call) — [Fool Q4 FY25 transcript](https://www.fool.com/earnings/call-transcripts/2025/03/04/crowdstrike-crwd-q4-2025-earnings-call-transcript/); [Nasdaq transcript](https://www.nasdaq.com/articles/crowdstrike-crwd-q4-2025-earnings-call-transcript)

**FY26 (year to 31 Jan 2026), from the 8-K Ex-99.1 dated 3 Mar 2026**
- Total revenue was $4.81B, up 22%. Subscription revenue was $4.56B, up 21% — [SEC 8-K Ex 99.1, 3 Mar 2026](https://www.sec.gov/Archives/edgar/data/1535527/000153552726000007/crwd-20260303xex991.htm)
- Ending ARR was $5.25B, up 24%. Net new ARR was a record $1.01B for the year (the first year above $1B). Q4 NNARR was $330.7M, up 47% — same source
- GAAP R&D was $1,384.8M (about 29% of revenue); non-GAAP R&D was $914.2M. GAAP operating loss was $293.3M; non-GAAP operating income was $1,046.5M. FCF was a record $1,235.3M — same source
- Falcon Flex ending ARR was $1.69B, up more than 120% YoY — same source
- Module adoption at 31 Jan 2026: 50% of subscription customers had 6+ modules, 34% had 7+, and 24% had 8+ — same source
- Gross retention was 97% and dollar-based net retention was 115% in Q4 FY26, up from 112% in Q1 FY26 (per the earnings call; the press release does not state them) — [Investing.com Q4 FY26 transcript](https://www.investing.com/news/transcripts/earnings-call-transcript-crowdstrike-holdings-surpasses-q4-2026-expectations-93CH-4539505); [Fool Q4 FY26 transcript](https://www.fool.com/earnings/call-transcripts/2026/03/03/crowdstrike-crwd-q4-2026-earnings-transcript/)
- Initial FY27 guidance: ARR $6.47–6.52B, revenue $5.87–5.93B — [SEC 8-K, 3 Mar 2026](https://www.sec.gov/Archives/edgar/data/1535527/000153552726000007/crwd-20260303xex991.htm)
- Kurtz: "FY26 will go down in our history books as CrowdStrike's best year yet." — same source

**Q1 FY27 (to 30 Apr 2026; reported 3 Jun 2026)**
- Revenue was $1.39B, up 26%. Ending ARR was $5.51B, up 24%. NNARR was $255.8M, up 32% (a Q1 record). FY27 NNARR guidance was raised to $1.279–1.303B. A 4:1 split was announced — [CRWD Q1 FY27 release](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-reports-first-quarter-fiscal-year-2027-financial); [Nasdaq/Zacks call summary](https://www.nasdaq.com/articles/crwd-q1-earnings-call-flags-ai-security-demand-surge)

**Q2 FY27 (to 31 Jul 2026; reported 26 Aug 2026), the latest reported quarter**
- Revenue was $1.47B, up 26%. Subscription revenue was $1.40B, up 27%. Ending ARR was $5.84B, up 25%. NNARR was a record $332.8M, up 51% — [SEC 8-K Ex 99.1, 26 Aug 2026](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000029/crwd-20260826xex991.htm)
- GAAP R&D was $444.2M (30% of revenue). Non-GAAP gross margin was 79% (subscription 81%). Non-GAAP operating margin was 25%. FCF was $377.4M (26%). Cash was $5.01B. GAAP net income was $5.3M — same source
- Falcon Flex account ARR was above $2.29B, up 101%. More than 935 Flex accounts were added in the quarter. Flex new-logo ARR made up 34% of NNARR. Accounts converting from standard to Flex show 40%+ average ending ARR uplift. Customers who have "re-flexed" twice are 53% above their starting Flex ARR — [SEC 8-K](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000029/crwd-20260826xex991.htm); [Fool Q2 FY27 transcript](https://www.fool.com/earnings/call-transcripts/2026/08/31/crowdstrike-crwd-q2-2027-earnings-call-transcript/)
- Module adoption at 31 Jul 2026: 51% had 6+ modules, 35% had 7+, and 26% had 8+ — [SEC 8-K](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000029/crwd-20260826xex991.htm)
- Ending ARR by segment (per the call): Next-Gen SIEM above $695M (up about 60%); Cloud about $905M (up 29%, CFO figure; the transcript has Kurtz saying "$105M", which looks like a transcription error); Identity above $585M (up 34%). Falcon Shield (SaaS security, from Adaptive Shield) ARR grew more than 185%. AIDR ARR nearly tripled QoQ — [Fool Q2 FY27 transcript](https://www.fool.com/earnings/call-transcripts/2026/08/31/crowdstrike-crwd-q2-2027-earnings-call-transcript/)
- Retention: the CFO said gross and net dollar-based retention both improved sequentially but gave no percentages — same source
- International was about 35% of Q2 revenue, and international growth accelerated for the fifth straight quarter. No APJ split was found — same source
- Guidance: FY27 NNARR $1.35–1.36B (about 34% growth, up 630 bps); ARR $6.603–6.612B; revenue $5.99–6.01B; FCF margin at least 30% — [SEC 8-K](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000029/crwd-20260826xex991.htm); [Fool transcript](https://www.fool.com/earnings/call-transcripts/2026/08/31/crowdstrike-crwd-q2-2027-earnings-call-transcript/)

**Management strategy statements (George Kurtz / CFO Burt Podbere)**
- "Every enterprise will run on AI, and securing it is the largest market opportunity in our history." (Kurtz, Q2 FY27) — [SEC 8-K, 26 Aug 2026](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000029/crwd-20260826xex991.htm)
- "Flex is the commercial harness to enable customer success in the agentic era." "It is the platform, the platform sale." (Podbere). Customers are "standardizing on Falcon as the operating system of the SOC." Kurtz said AIDR "can be bigger than the EDR business". AIDR is a separately priced module on the same agent, with token-based pricing and overage packs — [Fool Q2 FY27 transcript](https://www.fool.com/earnings/call-transcripts/2026/08/31/crowdstrike-crwd-q2-2027-earnings-call-transcript/)
- On endpoint, Kurtz said "about half the market is still using legacy AV" (he frames this as the displacement target), and endpoint growth accelerated for the fourth straight quarter. On exposure management: "you simply cannot patch vulnerabilities fast enough," and CrowdStrike is "displacing a lot of the legacy vendors" — same source
- "Mythos moment": management described a 2026 inflection in AI-agent threat awareness (the call used "Mythos", apparently a reference to a frontier AI model event) as accelerating demand. Kurtz: "The agent of today is both a friend and foe." — same source; [BigGo summary](https://finance.biggo.com/news/US_CRWD_2026-08-26)
- Channel and partners (Q2 FY27): GSI business up nearly 50% YoY. Project QuiltWorks has 25+ partners and about $400M TCV pipeline, and has been extended with AWS to SMB. Cloud marketplace deal value was $600M, up 30%+ (AWS, Google, Microsoft). Kroll (an MSSP) migrated 450K endpoints on a multiyear Flex deal. Accenture standardized on CrowdStrike for its SMB-focused "Accenture Edge" — [Fool Q2 FY27 transcript](https://www.fool.com/earnings/call-transcripts/2026/08/31/crowdstrike-crwd-q2-2027-earnings-call-transcript/)
- Charlotte AI was not mentioned in the Q2 FY27 call. The AI narrative has moved to "AgentWorks", the agentic SOC, AIDR and Falcon Guardian — same source

### Inferences
- CrowdStrike no longer discloses total customer count or the 5+ module tier. It now leads with 6+/7+/8+ module adoption and Flex ARR. For a Seqrite comparison, CrowdStrike's unit of competition is the platform deal, not the endpoint seat.
- Endpoint is now one of several roughly $0.6–0.9B adjacent businesses (SIEM, Cloud, Identity) sitting on the same agent. Its market narrative ("half the market still on legacy AV") targets exactly the installed-base vendors such as Quick Heal/Seqrite, Symantec and Trend.
- R&D runs at about 29–30% of revenue on a GAAP basis, roughly $1.4B a year (FY26). That is more than Quick Heal's total revenue by orders of magnitude.

### Gaps
- Q3 FY27 results (expected early Dec 2026) were not available.
- No current total subscription customer count was found (the last widely cited figures were in FY24; not re-verified here).
- No APJ or India revenue split; the 10-K gives only US vs international.
- Exact Q2 FY27 gross and net retention percentages were not disclosed.

## 2. July 2024 outage: impact, remediation, litigation, messaging

### Takeaway
The outage on 19 Jul 2024 (a faulty Channel File 291 content update that crashed Windows hosts) produced a temporary financial drag through Customer Commitment Packages (CCPs). These were discounts, extra modules and extended terms, often delivered through Falcon Flex. It did not break retention (still 97% GRR). Shareholder and passenger suits have been dismissed. Delta's suit is still in discovery in Georgia.

### Cited Findings
- About 8.5M Windows devices were affected (Microsoft's estimate) — [Microsoft blog, 20 Jul 2024](https://blogs.microsoft.com/blog/2024/07/20/helping-our-customers-through-the-crowdstrike-outage/) (well-known primary source; not re-fetched in this session)
- Q2 FY25 (quarter to 31 Jul 2024): ARR $3.86B, up 32%; revenue $964M. The incident hit the last two weeks of the quarter. Management warned that CCPs would temporarily affect upsell value and term lengths — [Investing.com Q2 FY25 call summary](https://ph.investing.com/news/transcripts/earnings-call-crowdstrike-reports-resilient-q2-amid-cybersecurity-incident-93CH-1553184)
- CCP incentives cut Q1 FY26 revenue by about $11M, with a further $10–15M per quarter expected through FY26. This created a temporary gap between ARR and subscription revenue — [Briefing.com, 4 Jun 2025](https://briefing.com/story-stocks/archive/2025/6/4/crowdstrike-takes-a-hit-as-lingering-effects-of-customer-commitment-packages-weigh-on-outlook-(crwd)); [Fool Q1 FY26 transcript](https://www.fool.com/earnings/call-transcripts/2025/06/03/crowdstrike-crwd-q1-2026-earnings-transcript/)
- Retention stayed at 97% GRR through FY25 and FY26, and NRR recovered to 115% by Q4 FY26 — [Fool Q4 FY25](https://www.fool.com/earnings/call-transcripts/2025/03/04/crowdstrike-crwd-q4-2025-earnings-call-transcript/); [Investing.com Q4 FY26](https://www.investing.com/news/transcripts/earnings-call-transcript-crowdstrike-holdings-surpasses-q4-2026-expectations-93CH-4539505)
- Delta: a Georgia court ruling on 16 May 2025 let some claims (including gross negligence/computer trespass-type claims) proceed and dismissed others. The case was still in discovery as of Aug 2026. Delta has cited an impact of about $550M — [Lawsuit Watch](https://thelawsuitwatch.org/data-privacy-tech/crowdstrike-outage-lawsuit); [HowPremium](https://howpremium.com/delta-sued-crowdstrike-over-the-2024-outage-heres-what-the-airline-is-claiming/). These are secondary sources; the claim-by-claim detail is unverified.
- Shareholder securities suit dismissed by Judge Robert Pitman (W.D. Tex.), Jan 2026 — [CNBC, 14 Jan 2026](https://www.cnbc.com/2026/01/14/crowdstrike-defeats-shareholder-lawsuit-over-huge-software-outage.html)
- Passenger class action: dismissal affirmed by the 5th Circuit on 20 May 2026. A cert petition was filed (del Rio v. CrowdStrike, No. 26-355). Supreme Court action is unconfirmed — [View from the Wing](https://viewfromthewing.com/delta-can-sue-crowdstrike-but-stranded-passengers-cant-now-theyre-asking-the-supreme-court-for-help/)
- Competitive use: SentinelOne pricing guidance says that "new-logo deals displacing CrowdStrike get the deepest discounts" — [VendorBenchmark](https://vendorbenchmark.com/vendors/sentinelone-pricing) (secondary source)

### Inferences
- CCPs pushed customers into Flex contracts with more modules and longer terms. The outage remediation therefore effectively sped up Flex adoption, which management now cites as its main growth driver.
- The outage shows up in procurement as questions on content-update staging and resilience. Searches did not surface explicit post-2025 CrowdStrike marketing of "resilience by design", but 2026 messaging leans on AI and platform claims, not on safety.

### Gaps
- No primary CrowdStrike document detailing CCP contents was fetched. The content-update changes (staged rollouts, customer control over update timing) were announced in CrowdStrike's 2024 RCA but were not re-verified in this session.
- No source quantifies customer churn attributable to the outage.

## 3. Product ladder, pricing, programmes and partnerships

### Takeaway
Everything runs on one lightweight Falcon sensor and one cloud console. Self-serve tiers are published in USD: Falcon Go $59.99, Pro $99.99 and Enterprise $184.99 per device per year (list). Falcon Complete (MDR, with warranty) and Falcon Flex (a consumption pool across all modules) are sales-led. The enterprise motion is Flex. The SMB motion is web-store e-commerce plus MSPs and marketplaces.

### Cited Findings
**Pricing page (captured 26 Nov 2026; promo running 23 Nov–4 Dec 2026)**

| Tier | Monthly per device | Annual list per device | Promo (year 1) | Notes |
|---|---|---|---|---|
| Free trial | $0 | $0 | – | 15 days, no credit card, access within 24 hours, install sensor, see 3 test detections |
| Falcon Go | $7.99 | $59.99 | $29.99 | Max 100 devices; NGAV, device control, mobile, Express Support |
| Falcon Pro | $14.99 | $99.99 | $49.99 | Adds firewall management |
| Falcon Enterprise | $19.99 | $184.99 | $92.49 | Adds EDR (Insight) and threat hunting/intel |
| Falcon Elite | not listed | not listed | – | Mentioned only in the FAQ (Express Support add-on) |
| Falcon Complete | Contact sales | Contact sales | – | 24/7 MDR with Breach Prevention Warranty |
| Falcon Flex | not listed | not listed | – | "Access the entire CrowdStrike product portfolio. Swap modules annually." |

Source for the table and the rows below: [CrowdStrike pricing page](https://www.crowdstrike.com/en-us/pricing/)
- The page lists these module names on the tier cards: Next-Gen Antivirus, Device Control, Mobile Device Protection, Firewall Management, EDR, Threat Intelligence & Hunting, Identity Protection, IT Hygiene, Next-Gen SIEM and Express Support. Inclusion differs by tier; the page rendering was ambiguous. Other terms: 30-day full refund; CrowdStrike Financial Services financing; an Intel testimonial ("Within three weeks, we completely took the old solutions out…"). Falcon Complete add-ons are Next-Gen Identity Security and Next-Gen SIEM.
- There is a conflict on the trial scope: the FAQ says the trial includes Prevent, Device Control and Express Support, while the tier card shows a longer list — same source.

**Module catalogue**
- Core endpoint: Falcon Prevent (NGAV), Insight (EDR/XDR), Device Control, Firewall Management, IT Hygiene/Discover, OverWatch (threat hunting), Falcon Complete (MDR), Intelligence. Extended: Identity (Next-Gen Identity Security, plus SGNL Continuous Identity and FalconID), Cloud Security (CNAPP), Next-Gen SIEM (plus Onum pipelines), Exposure Management, Falcon Shield (SaaS security, from Adaptive Shield), Data Protection (from Flow Security), AIDR / Falcon Guardian (AI security, from Pangea), Seraphic (browser security), and Charlotte AI / AgentWorks (agentic SOC). Sources: [SEC 8-K FY26](https://www.sec.gov/Archives/edgar/data/1535527/000153552726000007/crwd-20260303xex991.htm); [SEC 8-K Q2 FY27](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000029/crwd-20260826xex991.htm); [Fool Q2 FY27](https://www.fool.com/earnings/call-transcripts/2026/08/31/crowdstrike-crwd-q2-2027-earnings-call-transcript/); [CRWD Seraphic release](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-acquire-seraphic-turning-any-browser-secure); [Globes on Adaptive Shield / Flow](https://en.globes.co.il/en/article-1001493338)
- Fal.Con Las Vegas (Sep 2026) launches: Falcon Guardian (secures AI agents on the endpoint at runtime); next-gen agentic SOC with coordinated multi-agent investigations now GA; Agentic Identity Provider; NVIDIA-built frontier cyber models and "SafeMind"; an expanded OpenAI partnership (Codex agents, GPT-5.6 Cyber in Falcon); Falcon on Google Cloud; Snowflake integration; Agentic MDR. Fal.Con Europe (Nov 2026) added "agent insider threat" detection. Searches also indicated a Fiddler (agent observability) acquisition, which is unverified — [Falcon Guardian release](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-unveils-falcon-guardian-secure-ai-agents-where-they); [Agentic SOC release](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-unveils-next-evolution-agentic-soc); [Agent insider threat release](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-extends-agentic-soc-detect-and-stop-agent-insider); [WWT takeaways](https://www.wwt.com/blog/key-takeaways-from-crowdstrike-falcon-2026-the-agent-is-now-the-attack-surface)
- Q2 FY27 product news: Continuous Identity for AI Agents; AIDR extended to AI gateways (Databricks, Google Cloud, Azure, Kong); Cerebras collaboration; Schwarz Digits partnership for sovereign European delivery; an agreement to acquire XM Cyber technology assets — [SEC 8-K, 26 Aug 2026](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000029/crwd-20260826xex991.htm)

**Breach Prevention Warranty**
- Launched in 2018 at up to $1M with Falcon Complete — [CRWD 2018 press release](https://www.crowdstrike.com/en-us/press-releases/crowdstrike-offers-1-million-breach-prevention-warranty-for-crowdstrike-falcon-endpoint-protection-complete/)
- The current page says Falcon Complete has up to $2M of coverage focused on ransomware: up to $1M with EDR, and up to $2M with EDR plus Identity Threat Protection. It requires an active Falcon Complete subscription and cannot be bought separately — [CRWD Falcon Complete warranty](https://www.crowdstrike.com/en-us/legal/crowdstrike-falcon-complete-warranty/)

**MSP/MSSP and channel**
- CrowdStrike Powered Service Provider (CPSP) programme launched Sep 2022. It covers MSSPs, MDR providers, MSPs, GSIs and telcos, and has an invite-only Elite tier — [BusinessWire, 19 Sep 2022](https://businesswire.com/news/home/20220919005256/en/CrowdStrike-Accelerates-Partner-Business-Growth-with-New-CrowdStrike-Powered-Service-Provider-Program); [ITPro](https://www.itpro.com/channel/369112/crowdstrike-adds-invite-only-tier-to-new-partner-program)
- Falcon Complete for Service Providers (co-branded or white-label MDR) was launched Sep 2023 — [BusinessWire, 12 Sep 2023](https://www.businesswire.com/news/home/20230912076957/en/CrowdStrike-Announces-Falcon-Complete-for-Service-Providers-Extending-Elite-Managed-Detection-and-Response-Services-to-Global-Partner-Network)
- Flex for Services (consumption model for services) — [CRWD release](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-launches-flex-services-bringing-flexible)
- Marketplaces: $600M of deal value across AWS, Google and Microsoft in Q2 FY27 — [Fool Q2 FY27](https://www.fool.com/earnings/call-transcripts/2026/08/31/crowdstrike-crwd-q2-2027-earnings-call-transcript/)

### Inferences
- The published Go/Pro/Enterprise prices ($60–185 per device per year list) sit several times above typical Indian SMB endpoint pricing. The 50%-off promo and 100-device cap on Go show CrowdStrike chasing SMBs through e-commerce. In India, its SMB reach depends on MSPs and GSIs rather than a dense reseller channel.
- The "single agent, add modules by licence" design is the core lock-in mechanism. Flex makes cross-sell almost frictionless.

### Gaps
- The small-business landing page returned 404 at /en-us/small-business/, so SMB hero copy could not be captured.
- The Dell (and BT) partnership status in 2026 was not verified.
- No public Flex or Complete price points.
- Falcon for MSSP licensing terms were not found.

## 4. Positioning and storytelling

### Takeaway
The brand promise is unchanged ("We stop breaches"). It has been re-dressed in 2026 as "AI-native" and "agentic": "One unified platform to secure the agentic enterprise". Proof comes from analyst badges, MITRE results, customer quotes, adversary intelligence ("Know them. Find them. Stop them.") and Fal.Con as the flagship launch venue.

### Cited Findings
- Homepage (captured 26 Nov 2026): headline "One unified platform to secure the agentic enterprise"; subhead "The Falcon platform combines the world's richest security data, AI intelligence, automation, and elite expertise to stop breaches." Supporting line: "Collect once and use everywhere…Operate agentically". Page title: "We Stop Breaches with AI-native Cybersecurity". CTAs: Explore now, Start free trial, Contact sales, View pricing, Schedule a demo. Navigation: Platform (Cross-Domain Detection & Response, Agentic SOC, Continuous Threat and Exposure Management), Services, Solutions (Secure AI, Defend with AI, By Industry), "Cyber SI Lab", Pricing (with a "Sale" label). Adversary section: "Know them. Find them. Stop them." Badges: Gartner MQ Endpoint Protection 2026, MQ for Cyberthreat Intelligence Technologies, MQ for ISOC/SIEM 2026, IDC SIEM 2026, IDC Augmented Identity 2026, Forrester External Threat Intel Q3 2026. Testimonials from Travel + Leisure, TaylorMade and ALDO — [crowdstrike.com](https://www.crowdstrike.com/en-us/)
- Pricing page hero: "50% off annual pricing — Act fast and get our best deal this year." — [pricing page](https://www.crowdstrike.com/en-us/pricing/)
- Content marketing: annual Global Threat Report, 2026 Threat Hunting Report, 2026 Technology Threat Landscape Report — [SEC 8-K Q2 FY27](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000029/crwd-20260826xex991.htm)
- Fal.Con 2026 "sells out faster than ever amid the race to secure AI" (site banner). President Michael Sentonas's theme was "AI Security and Safety: The Agent State Has Arrived" — [Fal.Con news](https://www.crowdstrike.com/en-us/events/fal-con/las-vegas/news/)
- Adversary branding: named actors such as MUSTANG PANDA, SCATTERED SPIDER and FAMOUS CHOLLIMA are used in reports and in MITRE scenarios — [SecurityBrief UK](https://securitybrief.co.uk/story/crowdstrike-hits-100-in-latest-mitre-att-ck-tests); [crowdstrike.com banner on FAMOUS CHOLLIMA](https://www.crowdstrike.com/en-us/events/fal-con/las-vegas/news/)

### Inferences
- The storytelling formula is: an enemy (named adversaries), a hero (the Falcon platform plus elite humans), proof (analyst badges and MITRE), and risk reversal (warranty, free trial, refund). Seqrite's comparable assets would be India-specific threat intel (Seqrite Labs) and local compliance.

### Gaps
- Endpoint-specific page hero copy was not captured.

## 5. Analyst and test results, peer reviews

### Takeaway
CrowdStrike is a Gartner EPP Leader for the 7th consecutive time (May 2026, vendor-stated: highest on Execute, furthest on Vision). It claims 100% detection and protection in MITRE Enterprise 2025, a round from which major rivals withdrew. Peer reviews are strong (G2 about 4.6–4.7) and the recurring complaints are price, add-on complexity and occasional support delays.

### Cited Findings
- Gartner MQ EPP 2025 (report dated 14 Jul 2025): Leader for the 6th consecutive time, highest Ability to Execute and furthest Completeness of Vision (vendor claim). 2025 Peer Insights Customers' Choice with 450 five-star ratings — [CRWD release, Jul 2025](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-named-leader-2025-gartnerr-magic-quadranttm-endpoint)
- Gartner MQ Endpoint Protection 2026 (report dated 26 May 2026): Leader for the 7th consecutive time, with the same axis claims and a 2026 Peer Insights Customers' Choice — [CRWD release, 29 May 2026](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-named-leader-2026-gartnerr-magic-quadranttm-endpoint)
- Forrester Wave XDR Platforms Q2 2026: Leader. IDC MarketScape: Worldwide SIEM 2026 and Worldwide MDR/MXDR 2026, Leader in both — [SEC 8-K Q2 FY27](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000029/crwd-20260826xex991.htm)
- MITRE ATT&CK Enterprise 2025 (published Dec 2025): CrowdStrike claims 100% detection, 100% protection and zero false positives. It was the first cross-domain round, including cloud emulation, using MUSTANG PANDA and SCATTERED SPIDER scenarios. The footnote cites a "configuration change run" — [CRWD press release](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-achieves-100-detection-and-100-protection-most/); [CRWD blog](https://www.crowdstrike.com/en-us/blog/crowdstrike-achieves-100-percent-2025-mitre-attack-enterprise-evaluation/)
- MITRE 2024: CrowdStrike did not participate (Microsoft and SentinelOne did). For 2025, the comparison site reports that CrowdStrike participated while those rivals did not — [tech-insider/decryption-digest roundup](https://www.decryptiondigest.com/blog/best-edr-platforms-2026). This is a secondary source; verify against MITRE's participant list.
- G2: about 4.7/5 (343 reviews) in one snapshot and 4.6 (438) in another. Pros: cloud-native fast deployment, lightweight agent, strong detection. Cons: high price, paid add-on modules, budgeting complexity, learning curve across modules, slower support at peaks — [G2 listing](https://www.g2.com/products/crowdstrike-falcon-endpoint-protection-platform/reviews_and_filters); [AWS Marketplace reviews](https://aws.amazon.com/marketplace/reviews/reviews-list/prodview-te5h2groku6aw?rating=3)

### Inferences
- With rivals absent from MITRE 2025, CrowdStrike's "100%" is uncontested marketing rather than a head-to-head win. Seqrite can legitimately point out that it is not comparative.

### Gaps
- No 2025/2026 AV-Comparatives or SE Labs results for CrowdStrike were found in this session.
- PeerSpot rating not found.
- No primary Gartner documents (vendor claims only).

## 6. India

### Takeaway
CrowdStrike runs an R&D hub in Pune (since 2018; a 52,000 sq ft office since Feb 2024) and a VP India & SAARC (Kartik Shahani). It is pushing through Indian GSIs (Infosys, Wipro, TCS, HCL, Cognizant) and has announced an in-country India cloud for data residency. As of Oct 2026, third-party sources say that cloud is not yet live, with pilots in government and finance.

### Cited Findings
- Innovation and Development Center in Pune launched in 2018 — [CRWD press release](https://www.crowdstrike.com/en-us/press-releases/crowdstrike-accelerates-growth-in-india-launches-first-innovation-and-development-center-in-pune/)
- New 52,000 sq ft Pune office (Feb 2024), roughly doubling capacity. Michael Sentonas cited talent and a central location to engage customers — [CRWD IR, Feb 2024](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-significantly-invests-india-operations-continue); [GovConExec](https://www.govconexec.com/2024/02/crowdstrike-opens-new-office-in-india/)
- Kartik Shahani appointed VP India & SAARC (ex-Tenable) — [CRWD IR](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-appoints-kartik-shahani-vice-president-india-and/)
- Regional cloud announcement on 20 Jan 2026 covering Saudi Arabia, India and UAE: in-country deployments for data sovereignty, rolling out progressively in 2026 starting with government and finance pilots — [CRWD press release](https://www.crowdstrike.com/en-us/press-releases/crowdstrike-announces-new-regional-clouds-to-expand-secure-data-sovereignty/); [WebProNews](https://www.webpronews.com/crowdstrikes-sovereign-cloud-push-unlocks-middle-east-and-india-growth/)
- Kurtz calls India, the UAE and KSA "massive drivers of growth" — [WebProNews](https://www.webpronews.com/crowdstrikes-sovereign-cloud-push-unlocks-middle-east-and-india-growth/)
- Third-party reseller pages (Oct 2026) say no India region is live yet and that Indian tenant data is processed outside India until launch. They advise treating telemetry under the DPDP Act and note the CERT-In 180-day log retention requirement — [TheTechBag](https://www.thetechbag.com/crowdstrike/crowdstrike-falcon-prevent); [CyberNX BFSI guide](https://www.cybernx.com/crowdstrike-consulting-for-bfsi/). These are secondary sources; treat them as unverified.
- Partnerships with Infosys, Wipro, TCS, HCL and Cognizant for Falcon deployments — [Whalesbook](https://www.whalesbook.com/news/English/tech/CrowdStrikes-Big-India-Play-Partnering-IT-Giants-for-AI-Security-Surge/6930714465a9badb9b72409a) (low-reliability aggregator)
- CrowdStrike advertised a "Distribution Manager, India & SAARC" role, which suggests it is building a distribution channel — [BuiltIn job posting](https://builtin.com/job/distribution-manager-india-saarc/3672479)
- India was not mentioned in the Q2 FY27 earnings call — [Fool Q2 FY27](https://www.fool.com/earnings/call-transcripts/2026/08/31/crowdstrike-crwd-q2-2027-earnings-call-transcript/)

### Inferences
- CrowdStrike's India play targets large enterprise, BFSI and government (through GSIs and the sovereign cloud). That is Seqrite's upper segment. Until the India cloud is live, data residency under DPDP, CERT-In and RBI is a Seqrite talking point.
- USD list pricing with no published INR pricing makes CrowdStrike expensive for Indian SMBs. Seqrite's mid-market and government stronghold is less exposed in the near term.

### Gaps
- No primary confirmation of named Indian distributors (Redington or Ingram); searches found none.
- No named Indian customers, India revenue or INR pricing found.
- No Bengaluru office confirmed (only Pune).
- No ETCISO/Economic Times coverage retrieved.
- India cloud go-live status as of Nov 2026 is unconfirmed.

## 7. Competition and M&A

### Takeaway
CrowdStrike positions itself as the AI-native platform consolidator, displacing "legacy AV", "legacy SIEM" and "competing next-gen endpoint" vendors. On calls it avoids naming rivals. Microsoft Defender (bundled in E5) is its toughest price competitor. M&A since 2024 has been rapid and adjacency-focused (data, SaaS, SIEM pipeline, AI, identity, browser).

### Cited Findings
- Q2 FY27 wins described without naming vendors: replaced "NGEDR" at a large financial services firm (8-figure Flex deal) and at a European automaker (also legacy SIEM and VM); replaced a "firewall first" SIEM at a US power provider; a global bank adopted AIDR (8-figure Flex); a frontier AI lab signed 8-figure ARR — [Fool Q2 FY27](https://www.fool.com/earnings/call-transcripts/2026/08/31/crowdstrike-crwd-q2-2027-earnings-call-transcript/). The descriptions imply SentinelOne (NGEDR) and Palo Alto (firewall-first) as targets; that is inference.
- Defender P2 is bundled in M365 E5 "at zero incremental cost", which makes displacement hard. One 2026 roundup says CrowdStrike "is no longer the unquestioned default", while Defender trails on Linux detection — [VendorBenchmark](https://vendorbenchmark.com/vendors/sentinelone-pricing); [Gupta Deepak roundup](https://guptadeepak.com/tools/top-10-edr-xdr-platforms-2026/) (secondary/opinion sources)
- Review-data analysis suggests displacement of Symantec and SentinelOne — [Industry-Lens](https://industry-lens.com/reports/signal-spotlight-crowdstrike) (single dataset)
- M&A timeline:
  - Flow Security (data security), about $200M, 2024 — [Globes](https://en.globes.co.il/en/article-1001493338)
  - Adaptive Shield (SaaS security posture management), closed 20 Nov 2024. The 10-K shows $213.7M cash consideration; the press-reported figure was about $300M — [SEC 10-K FY25](https://www.sec.gov/Archives/edgar/data/1535527/000153552725000009/crwd-20250131.htm); [SecurityWeek](https://www.securityweek.com/crowdstrike-to-acquire-adaptive-shield-in-reported-300-million-deal/)
  - Onum (telemetry pipeline, for SIEM), closed 12 Sep 2025, about $290M reported — [SEC 10-Q](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000025/crwd-20260430.htm); [ChannelE2E](https://www.channele2e.com/news/crowdstrike-acquisition-strategy-with-seraphic-security-sgnl-signals-broader-platform-push)
  - Pangea (AI detection and response), closed 26 Sep 2025, about $260M reported — same sources
  - SGNL (continuous identity), announced Jan 2026, about $740M reported — [ChannelE2E](https://www.channele2e.com/news/crowdstrike-acquisition-strategy-with-seraphic-security-sgnl-signals-broader-platform-push)
  - Seraphic (browser runtime security), about $420M reported, completed 3 Feb 2026; Falcon Fund previously held 9.4% — [CRWD release](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-acquire-seraphic-turning-any-browser-secure); [Security Boulevard](https://securityboulevard.com/2026/01/crowdstrike-acquires-browser-security-startup-seraphic-in-latest-buying-spree/)
  - XM Cyber technology assets: an agreement to acquire, announced with Q2 FY27 alongside the Schwarz Digits deal — [SEC 8-K Q2 FY27](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000029/crwd-20260826xex991.htm)
  - Fiddler (agent observability), mentioned around Fal.Con Europe in Nov 2026 — unverified; seen only in a search-result snippet — [Fal.Con Europe news](https://www.crowdstrike.com/en-us/events/fal-con/europe/news/)

### Inferences
- Against Sophos and Trend Micro, the mid-market incumbents most like Quick Heal, CrowdStrike's lever is the "legacy AV" displacement story plus Falcon Go and MSP routes. Against Microsoft, the lever is detection efficacy and cross-platform coverage, not price.
- The M&A pattern (adding modules to the same sensor and console, then monetising through Flex) is the strategic template a Seqrite platform strategy would be compared against.

### Gaps
- No CrowdStrike-authored comparison pages (vs Microsoft or SentinelOne) were fetched.
- No quantitative win/loss rates are available publicly.
- Positioning versus Sophos, Trend Micro and Palo Alto Cortex specifically was not found in primary sources.
