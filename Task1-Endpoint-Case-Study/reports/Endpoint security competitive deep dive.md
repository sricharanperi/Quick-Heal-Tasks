# Seqrite must sell outcomes, not acronyms

*Research synthesis, as of 26 November 2026. Indian fiscal years run April–March (FY27 = Apr 2026–Mar 2027). CrowdStrike's fiscal year ends 31 January (Q3 FY27 = quarter to 31 Oct 2026). Trend Micro reports on a calendar year. This report supersedes the baseline notes in `research/00–04` wherever they disagree. In particular it uses Quick Heal's FY26, Q1 FY27 and Q2 FY27 numbers, the CEO change to Harish Kumar G S (18 June 2026), CrowdStrike's 2026 Gartner placement and Q3 FY27 results, and the TrendAI rebrand details.*

The endpoint market no longer sells endpoint protection on its own. EPP, EDR, XDR and MDR have merged into platform deals: one agent, one console, and a credit-based licence that turns each upsell into a switch-on rather than a new purchase. CrowdStrike runs this model best. It reported **$6.26B ending ARR (+27%) and a record $419.2M net new ARR on 23 Nov 2026**, and 52% of its customers now run six or more modules ([CrowdStrike Q3 FY27 8-K](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000035/crwd-20261123xex991.htm)). Trend Micro has rebuilt itself as TrendAI around the same model. Its Vision One platform ARR is growing 37% while total ARR grows 6%, and India is its fastest-growing Vision One country at **+66%** ([Investing.com Q3 2026 slides](https://in.investing.com/news/stock-market-news/trend-micro-q3-2026-slides-record-sales-platform-surge-margins-compress-93CH-5700712)). Quick Heal/Seqrite already owns most of the same technical pieces: a Universal Agent that deploys EPP, EDR/XDR, ZTNA and Data Privacy from one workflow, an MDR service built on XDR, and a DPDP privacy product ([Seqrite EPP Cloud](https://www.seqrite.com/endpoint-protection-cloud/)). Its website hides that platform behind 13 product cards and "Enquire" buttons. And the company is shrinking. FY26 net revenue fell to **₹261.0 Cr (−6.6%) with an EBITDA loss of ₹29.4 Cr**, and enterprise revenue fell **4% YoY in Q2 FY27** even as enterprise passed half the business ([Q4 FY26 transcript](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q4-fy26.pdf); [Q2 FY27 transcript](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q2-fy27.pdf)). The opening is real and has a deadline. DPDP's security and breach obligations take effect on **13 May 2027**, CERT-In already demands 6-hour incident reporting and 180 days of in-India logs, and Indian SMEs lack staff to watch an EDR console. None of the global platforms sells a priced, India-hosted, compliance-mapped "protection plus monitoring plus evidence" package in rupees to that buyer. Seqrite's best product move is to name its platform, publish a four-rung INR ladder that ends in managed response, and sell DPDP and CERT-In readiness as the outcome.

---

## Visual summary: the whole report in 8 diagrams

*Read these first. The full text and sources follow below.*

**1 · Where the market is heading:** each step adds a layer on top of the agent; value moves to the right.

```mermaid
flowchart LR
  A["EPP<br/>prevent"]:::grey --> B["EDR<br/>detect + respond"]:::grey --> C["XDR<br/>correlate across<br/>endpoint, email, identity"]:::part --> D["MDR<br/>outcome delivered<br/>as a service"]:::part --> E["Platform + credits<br/>Falcon Flex · TrendAI Flex"]:::red --> F["Agentic SOC<br/>AI triage + response"]:::red
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

**2 · Quick Heal: enterprise now carries the company** (gross segment revenue, ₹ Cr; bars = Enterprise/Seqrite, line = Consumer):

```mermaid
xychart-beta
  title "Quick Heal gross segment revenue, Rs Cr"
  x-axis ["FY24", "FY25", "FY26"]
  y-axis "Rs Cr" 0 --> 220
  bar [120, 121, 148.4]
  line [204, 186, 139.8]
```

Then H1 FY27 stalled: Q2 FY27 enterprise ₹35 Cr, **−4% YoY**. New CEO's agenda: "commercial execution", protect renewals, "monetise the breadth of the portfolio".

**3 · The three connection ladders side by side**

```mermaid
flowchart LR
  subgraph CSL["CrowdStrike: one sensor, public USD prices"]
    direction TB
    c0["Trial · 15 days · no card"]:::ok --> c1["Falcon Go · $59.99"] --> c2["Pro · $99.99"] --> c3["Enterprise · $184.99<br/>adds EDR"] --> c4["Complete · MDR<br/>+ breach warranty"]:::red --> c5["Flex credits<br/>SIEM · identity · cloud · AI"]:::red
  end
  subgraph TML["Trend Micro: Worry-Free → Vision One"]
    direction TB
    t1["Worry-Free Services"] --> t2["WF Advanced<br/>adds email"] --> t3["Worry-Free XDR"] --> t4["Managed XDR"]:::red --> t5["Co-Managed via MSP"]:::red --> t6["Vision One<br/>+ Flex credits"]:::red
  end
  subgraph SQL["Seqrite: two parallel stacks · 'Enquire'"]
    direction TB
    s1["EPP on-prem 5 tiers<br/>EPP Cloud 3 tiers"]:::part --> s2["EDR: a tier AND<br/>a product"]:::gap --> s3["XDR 3.0<br/>unlock rules unpublished"]:::part --> s4["MDR<br/>'Contact our expert'"]:::gap
  end
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

**4 · How each one tells its story**

```mermaid
flowchart LR
  subgraph CS["CrowdStrike"]
    direction TB
    a1["Enemy: named adversaries"] --> a2["Hero: Falcon + elite humans"] --> a3["Proof: MITRE, analysts, TEI ROI"] --> a4["Risk reversal: trial, warranty"]:::ok
  end
  subgraph TM["Trend Micro"]
    direction TB
    b1["Problem: cyber risk exposure"] --> b2["Hero: proactive AI platform"] --> b3["Proof: Gartner Leader 21x"] --> b4["Outcome: board-level risk"]:::ok
  end
  subgraph SQ["Seqrite"]
    direction TB
    d1["17 acronyms"]:::gap --> d2["13 product cards"]:::gap --> d3["Unsourced stats"]:::gap --> d4["'Enquire'"]:::gap
  end
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

**5 · Where everyone sits:** the top-right box is empty. *(Positions are our judgement from the evidence in this report, not measured scores.)*

```mermaid
quadrantChart
  title Endpoint vendors in India
  x-axis Weak India SMB fit --> Strong India SMB fit
  y-axis Thin platform and proof --> Mature platform and proof
  quadrant-1 White space
  quadrant-2 Global platforms
  quadrant-3 Niche
  quadrant-4 Local value players
  CrowdStrike: [0.15, 0.95]
  Trend Micro: [0.4, 0.85]
  Microsoft Defender: [0.55, 0.75]
  Sophos: [0.45, 0.68]
  K7 and eScan: [0.78, 0.2]
  Seqrite today: [0.72, 0.4]
  Seqrite target: [0.85, 0.8]
```

**6 · India's compliance clock:** regulation forces EDR, log retention and 24x7 monitoring

```mermaid
timeline
  title India compliance clock
  2022 : CERT-In directions - 6-hour reporting and 180-day logs in India
  2023 : IRDAI cyber guidelines
  2024 : SEBI CSCRF circular - SOC for mid-size entities
  Nov 2025 : DPDP Rules notified
  2026 : RBI cyber directions
  May 2027 : DPDP obligations apply - penalty up to Rs 250 Cr
```

**7 · The white space and what we do about it**

```mermaid
flowchart TB
  W["WHITE SPACE<br/>India's managed, compliance-ready security<br/>for the 50–1,000-seat firm"]:::red
  W --> R1["Name the platform"]
  W --> R2["4 rungs in INR<br/>Protect → Detect → Respond → Managed"]
  W --> R3["DPDP + CERT-In<br/>evidence outputs"]
  W --> R4["One no-card trial<br/>+ self-serve store"]
  W --> R5["MSP monthly billing"]
  W --> R6["Module attach as<br/>the retention metric"]
  W --> R7["Close the review gap"]
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

**8 · The recommended ladder:** one agent, one console, every step a licence switch

```mermaid
flowchart LR
  H["On-prem customer<br/>keeps EPP server"]:::grey -->|"XDR Connector =<br/>hybrid rung"| D
  P["① PROTECT<br/>EPP"]:::grey -->|"licence switch"| D["② DETECT<br/>EDR + Compliance<br/>Evidence Pack"]:::part
  D -->|"licence switch"| R["③ RESPOND<br/>XDR + SIA"]:::part
  R -->|"add service"| M["④ MANAGED<br/>MDR · SLA · recovery"]:::red
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

*Gap detail for each of these is in `research/05_endpoint_gap_audit.md`.*

---

## Quick Heal/Seqrite: a full stack inside a shrinking company

### Enterprise became half the business mostly because consumer collapsed

Quick Heal's total revenue has stalled for a decade. FY26 net revenue was **₹261.0 Cr**, against ₹279.5 Cr in FY25 and about ₹286 Cr in FY15. FY26 was a loss year (**EBITDA −₹29.4 Cr, PAT −₹10.9 Cr**) ([Multibagg FY26](https://www.multibagg.ai/market-pulse/articles/quickheal-fy26-95751); [Integrated Annual Report FY2025-26](https://www.quickheal.co.in/documents/investors/quick-heal-annual-report-fy-2025-26.pdf)). MD Kailash Katkar put it bluntly: "The revenue for us has remained stagnant over the decade… Nearly Rs. 100 crores of profit that we used to post every year has eroded" ([Q4 FY26 transcript](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q4-fy26.pdf)). Enterprise (Seqrite) gross revenue rose to **₹148.4 Cr (+22.5%)** while consumer fell to **₹139.8 Cr (−24.7%)**, so enterprise passed 50% of the business. Its share has risen from about 20% in FY21 to 40% in FY25, 51% in FY26 and 61% in Q1 FY27 ([Multibagg FY26](https://www.multibagg.ai/market-pulse/articles/quickheal-fy26-95751); [Whalesbook Q1 FY27](https://www.whalesbook.com/corporate-news/English/technology/Quick-Heal-Technologies-Reports-Q1-Loss-of-indian-rupee528-Crore-Enterprise-Business-Grows/6a6b7b5010bce1fd20357c48)). In absolute terms, enterprise grew from ₹107 Cr (FY23) to ₹148 Cr (FY26), roughly an 11–12% CAGR (derived). The mix shift owes more to consumer decline than to enterprise acceleration.

FY27 so far shows the strain. **Q1 FY27** revenue from operations was ₹44.99 Cr (−21.4%) with a net loss of ₹5.28 Cr ([Business Standard](https://www.business-standard.com/markets/capital-market-news/quick-heal-technologies-slips-after-reporting-a-q1-net-loss-of-rs-5-crore-126073100333_1.html)). In **Q2 FY27**, reported on 27–28 Oct 2026, the company returned to profit (PAT ₹5.8 Cr) on revenue of ₹65 Cr (−22% YoY). Enterprise was ₹35 Cr (**−4% YoY**), deferred revenue ₹48 Cr and the enterprise order book above ₹57 Cr. Employee cost was ₹17 Cr lower YoY ([Q2 FY27 transcript](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q2-fy27.pdf)). The order book (₹6 Cr in FY25, ₹55 Cr in FY26) is heavily shaped by a **₹64 Cr five-year "integrated cybersecurity" order** that is largely government-linked, so FY26's enterprise growth looks lumpy, not repeatable ([Multibagg FY26](https://www.multibagg.ai/market-pulse/articles/quickheal-fy26-95751); [Q4 FY26 transcript](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q4-fy26.pdf)). The balance sheet is sound: cash and investments of ₹249 Cr on 22 May 2026 and no debt ([Q4 FY26 transcript](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q4-fy26.pdf)). Permanent headcount fell from 973 to **884** in FY26 ([AR FY26](https://www.quickheal.co.in/documents/investors/quick-heal-annual-report-fy-2025-26.pdf)). R&D ran at about 46% of net revenue in H1 FY26 ([Q2 FY26 deck](https://www.quickheal.co.in/documents/investors/earnings-presentation-quick-heal-q2-fy-26.pdf)). The company built a lot of product and now has to monetise it.

*Data flags.* Q3 FY26 revenue and profit conflict between sources: ₹71.54 Cr with PAT ₹6.61 Cr per [Prysm](https://www.prysm.fi/news/quick-heal-technologies-appoints-new-senior-management-approves-q3-fy26-financials), versus ₹70.6 Cr with PAT ₹0.1 Cr per [Multibagg](https://www.multibagg.ai/market-pulse/articles/quick-heal-board-meet-july30-cms7tc2t500150zldkknhvi9p). This is not resolved against the filing. Segment figures are "gross" (before deferral), so enterprise plus consumer exceeds net revenue. The Q2 FY27 segment split comes from the call transcript; no Q2 FY27 deck was retrievable. The baseline note's FY25 enterprise growth (+1.5%) and the "CEO Vishal Salvi" leadership line are superseded.

### New leadership has swapped "innovation" for "commercial execution"

Vishal Salvi's resignation was reported in July 2025. **Harish Kumar G S**, formerly Head of Sales India & SAARC at Check Point, became CEO on **18 June 2026** ([Stockopedia](https://www.stockopedia.com/share-prices/quick-heal-technologies-NSI:QUICKHEAL/news/brief-quick-heal-technologies-appoints-harish-kumar-gs-as-ceo-019eda1f-a1d9-75f0-b9e3-8e641e7683bc/); [ITVoice](https://www.itvoice.in/quick-heal-appoints-harish-kumar-g-s-as-ceo-to-drive-next-phase-of-growth-and-innovation)). In August 2026 **Rajiv Sreekantan**, a 26-year IBM veteran, became SVP Enterprise Sales across SMB, mid-market, large enterprise and government ([CXO Digitalpulse](https://www.cxodigitalpulse.com/quick-heal-technologies-ltd-appoints-rajiv-sreekantan-to-lead-enterprise-growth/); [CRN Asia](https://www.crnasia.com/india/news/2026/quick-heal-brings-ibm-veteran-rajiv-sreekantan-to-strengthen-seqrite-s-enterprise-channel)). The exact date Salvi left is unconfirmed: [Yahoo Finance](https://finance.yahoo.com/quote/QUICKHEAL.NS/earnings/QUICKHEAL.NS-Q1-2026-earnings_call-343253.html) still quotes him on the Q1 FY26 call. The roughly 11-month gap without a CEO coincides with the weak Q4 FY26 and Q1 FY27 (inference). The CMO (Sudhanshu Tripathi) also left, on an unconfirmed date ([MarketScreener](https://www.marketscreener.com/quote/stock/QUICK-HEAL-TECHNOLOGIES-L-28377204/news/)).

Kumar's first call set the new tone: "Our immediate priority is commercial execution… In established categories, particularly endpoint security, the focus is on protecting the install base, improving renewals… For newer offerings… establish stronger customer references… create repeatable sales motions," and "in enterprise, we need to monetize the breadth of the portfolio" ([Q2 FY27 transcript](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q2-fy27.pdf)). Katkar wants enterprise to reach "close to 80%, 90% of the top line in coming next two to three years" ([Q4 FY26 transcript](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q4-fy26.pdf)). Management gives no guidance.

**Segment conflict, flagged.** Joint MD Sanjay Katkar said in Q2 FY27: "The one that we are targeting is small, medium, and micro businesses… Very large enterprises are not our customers… the market segment is driven by MNCs where Gartner and all these things play a major role in selection. That is something that we are trying to avoid" ([Q2 FY27 transcript](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q2-fy27.pdf)). That contradicts the Q2 FY26 deck's strategy of "moving up the customer segments… Niche Solutions specifically targeted to Large Enterprises (SDP, SMAP, STI)" ([Q2 FY26 deck](https://www.quickheal.co.in/documents/investors/earnings-presentation-quick-heal-q2-fy-26.pdf)). It also sits awkwardly with Sreekantan's remit, which includes large enterprise. The current position is SMB, mid-market, government and BFSI, with large enterprise opportunistic. That position shapes everything below. Seqrite meets CrowdStrike only in occasional regulated or large deals. Its everyday rivals are Microsoft Defender, Sophos, K7, eScan, ESET, Kaspersky and Trend's SMB line.

Management names EDR, XDR, Data Privacy, DRPS and RRaaS as growth engines, alongside "Make in India… government business and international penetration" ([Q4 FY26 transcript](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q4-fy26.pdf)). On DPDP, Kumar said it "should be matching our endpoint security business very soon" but declined to quantify it ([Q2 FY27 transcript](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q2-fy27.pdf)). The sovereignty pitch is explicit in the annual report: "Make in India aligned solutions; Data sovereignty… Reduced dependence on foreign technologies" ([AR FY26](https://www.quickheal.co.in/documents/investors/quick-heal-annual-report-fy-2025-26.pdf)). Sanjay Katkar frames geopolitics as an opening: "The cybersecurity industry today is dominated by vendors from the US and Israel… we foresee a significant market opportunity… as an Indian cybersecurity vendor" ([Q4 FY26 transcript](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q4-fy26.pdf)).

### Portfolio and connection ladder: the platform exists but nobody is told

Seqrite sells about 16 named products on one site ([seqrite.com](https://www.seqrite.com/)):

| Layer    | Products                                                                                                                       | Notes                                                                                                                                                                                                                                                                              |
| -------- | ------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| EPP      | On-prem tiers **SME / Business / Total / Enterprise Suite / EDR**. Cloud tiers **Standard / Advanced / Premium**   | DLP and sandboxing are add-ons on most tiers. YouTube/Google access controls sit in the top tiers ([EPP](https://www.seqrite.com/endpoint-protection/); [EPP Cloud](https://www.seqrite.com/endpoint-protection-cloud/))                                                             |
| EDR      | On-prem and cloud                                                                                                              | MITRE-TTP rules, investigation workbench. On-prem EDR needs a 64-core / 128 GB / 16 TB worker server ([EDR](https://www.seqrite.com/endpoint-detection-response-edr/); [EDR datasheet](https://www.seqrite.com/documents/en/datasheets/seqrite-edr-cloud-datasheet.pdf))             |
| XDR      | v3.0 (release notes, 17 Apr 2026)                                                                                              | GoDeep.AI correlation, SIA GenAI assistant, playbooks, third-party SIEM/firewall/email inputs ([XDR](https://www.seqrite.com/extended-detection-and-response-xdr/); [XDR 3.0 notes](https://docs.seqrite.com/wp-content/uploads/2026/04/Seqrite_XDR_3.0_Release-Notes_External.pdf)) |
| MDR      | XDR plus Seqrite Labs analysts                                                                                                 | RCA, daily hunting, monthly reports, "Qualify for Cyber Insurance" ([MDR](https://www.seqrite.com/managed-detection-and-response-mdr/))                                                                                                                                             |
| Adjacent | ZTNA, Data Privacy, NOVA (SMB DPDP packs), MDM, BYOD, Malware Analysis Platform, Threat Intel, DRPS, RRaaS, SOHO Total Edition |                                                                                                                                                                                                                                                                                    |

The **connection mechanics are real**. A single **Seqrite Universal Agent** gives a "single deployment workflow for EPP + EDR/XDR + ZTNA + DP" ([EPP Cloud](https://www.seqrite.com/endpoint-protection-cloud/)). **Centralized Security Management** (formerly HawkkEye) manages licences and users across EPP Cloud, EMM, ZTNA, Data Privacy and XDR ([Seqrite docs](https://docs.seqrite.com/?p=18579)). A multi-tenant **MSSP portal** runs "any combination of Seqrite products" ([MSSP datasheet](https://www.seqrite.com/documents/en/datasheets/seqrite-mssp-portal-datasheet.pdf)). On-prem EPP connects to cloud XDR through an "XDR Connector" ([EPP](https://www.seqrite.com/endpoint-protection/)). The XDR FAQ even spells out the logic: "XDR doesn't replace EDR but extends it"; XDR is "the technology platform" and MDR "the managed service" ([XDR FAQ](https://www.seqrite.com/seqrite-xdr-faqs/)).

The **buyer never sees this ladder**. Five gaps hide it:

- **No platform brand name.** CrowdStrike sells "Falcon" and Trend sells "Vision One". Seqrite has no equivalent.
- **No public matrix** showing which EPP tier or licence turns on XDR.
- **No platform trial.** There are nine separate gated trial forms instead ([page sitemap](https://www.seqrite.com/page-sitemap.xml)).
- **EDR appears twice**, as an on-prem EPP tier and as a separate product.
- **Legacy names are still live**: HawkkEye, HawkkProtect/ZTUA, EMM, mSuite ([HawkkEye page](<https://www.seqrite.com/ hawkk/seqrite-hawkkeye>)).

The annual report says a "Unified CSMA" platform is "under development" ([AR FY26](https://www.quickheal.co.in/documents/investors/quick-heal-annual-report-fy-2025-26.pdf)). The vehicle for a named platform is therefore already on the roadmap.

### Pricing, trials and onboarding: fully opaque, except one ₹15,000 SKU

Every enterprise tier button says **"Enquire"**. MDR, DRPS and RRaaS are "Contact"/"Talk to Expert" only ([EPP](https://www.seqrite.com/endpoint-protection/); [DRPS](https://www.seqrite.com/seqrite-digital-risk-protection-services-drps/)). The only Seqrite business SKU with a first-party price is **NOVA Data Privacy Lite, listed at ₹15,000** (schema.org offer; 1–2 users, 1 or 3 years) on quickheal.co.in, filed oddly under "Home Users" ([Quick Heal store](https://www.quickheal.co.in/seqrite-nova)). quickheal.co.in/business returns "Page not found" ([link](https://www.quickheal.co.in/business)).

Reseller data points are unverified search snippets. One lists 5 users × 1 year of Total at ₹4,020 ([LT Online Store](https://ltonlinestore.in/new-5-user-3-year-seqrite-total-edition)). Another lists "starting price… Rs. 3051" for EPS for Business ([Techjockey](https://www.techjockey.com/detail/seqrite-eps-for-business)). A third party gives US$150/yr for SME and US$195/yr for Business, per 5 endpoints ([Cynet](https://www.cynet.com/endpoint-security/seqrite-endpoint-security-solution-overview-editions-and-pricing)). Together these imply an entry price of roughly **₹700–1,000 per endpoint per year** for SME/Total-class EPS (indicative only).

Trials ("Try Now") exist for EPP Cloud, EDR, XDR, ZTNA, Data Privacy, MDM, BYOD and MAP. All are sales-qualification forms (name, work email, phone, company, location) with no stated length and no instant tenant ([XDR trial](https://www.seqrite.com/xdr-trial/); [EPP Cloud trial](https://www.seqrite.com/epp-cloud-trial/)). On-prem EPP has no trial at all.

### Storytelling: inside-out catalogue, with two exceptions

The homepage H1 reads **"AI-Driven Cybersecurity on a Single, Unified Platform"**. It leads with SIA ("Your Virtual AI Security Analyst") and then shows 13 product cards, each with "Know More / Request a Demo" ([seqrite.com](https://www.seqrite.com/)). Proof rests on heritage ("30+ Years", "1,000+ Cybersecurity Experts", "Intel From One of the Largest Malware Lab"). There are a few Indian mid-market case studies (Fabtech, POSCO IPPC, NSAIL, Azizi Bank, InfoBeans) and no logo wall. Quantified claims carry no source: "40-70% fewer false positives" and "50% fewer SOC resources" on XDR, and a "99.9% success rate" on MDR ([XDR](https://www.seqrite.com/extended-detection-and-response-xdr/); [MDR](https://www.seqrite.com/managed-detection-and-response-mdr/)). Quality slips include a copy-paste error on the cloud Patch Management card, duplicate EPP pages (/endpoint-protection/ and /endpoint-security/), and brand claims that disagree. Quick Heal says "India's Largest Malware Analysis Lab"; Seqrite says "one of the largest" ([quickheal.co.in](https://www.quickheal.co.in/); [Seqrite About](https://www.seqrite.com/about/)).

The exceptions show the better direction. **SOHO Total Edition** pages are problem-led and plain-language ("Plug & Play… Deploy in minutes, no IT expertise needed") ([SOHO](https://www.seqrite.com/soho-total-edition/)). **NOVA** sells in packs (Lite / Essentials / Professional) with the promise "Fastrack Your DPDP compliance" and consent text in 23 Indian languages ([NOVA](https://www.seqrite.com/seqrite-nova-data-privacy/)). DPDP urgency ("DPDPA Implementation Countdown Has Begun"; "May 2027 Deadline") appears only on privacy pages ([Data Privacy](https://www.seqrite.com/data-privacy/); [DPDP page](https://www.seqrite.com/dpdp-act-and-compliance-solutions/)). The endpoint pages, which drive most revenue, carry no compliance story. The baseline audit noted that CERT-In and "Make in India" do not feature on seqrite.com despite the investor deck's claims. The new notes find these themes in the annual report and in reseller copy, not on product pages.

### GTM, proof and India footprint

Quick Heal claims **8–9M active devices** (9M in the Oct 2025 deck, 8M in AR FY26, "more than 10 million endpoints" in one AR passage: a conflict), **35,000+ channel partners** (mostly consumer heritage), and **30,000+ enterprise customers** (an FY24 figure) ([Q2 FY26 deck](https://www.quickheal.co.in/documents/investors/earnings-presentation-quick-heal-q2-fy-26.pdf); [AR FY26](https://www.quickheal.co.in/documents/investors/quick-heal-annual-report-fy-2025-26.pdf); [AR 2023-24](https://www.quickheal.co.in/documents/investors/annual-report-nov24.pdf)). The partner programme has Elite, Gold and Business tiers ([partner program](https://www.seqrite.com/partner-program/)). FY26 wins cluster in defence, state police, railways, a crime bureau, education, insurers and banks (Data Privacy), and "Biggest logistics Company renewed for EPP, XDR" ([AR FY26](https://www.quickheal.co.in/documents/investors/quick-heal-annual-report-fy-2025-26.pdf)). International revenue comes from Italy, the Philippines and South America, with SEA reach through Terrabyte ([Q2 FY27 transcript](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q2-fy27.pdf); [AR FY26](https://www.quickheal.co.in/documents/investors/quick-heal-annual-report-fy-2025-26.pdf)). Thought leadership centres on the **India Cyber Threat Report 2026**, released 5 Dec 2025: 265.52M detections across 8M+ endpoints, launched alongside DRPS and RRaaS ([CXOToday](https://cxotoday.com/press-release/india-sees-265m-cyber-attacks-seqrite-unveils-2026-threat-report-new-recovery-solutions/)). Independent validation rests on **AV-TEST**: 18/18 in Feb 2026, Best Performance 2025, and XDR "Approved Advanced EDR" in 2024, a test Seqrite commissioned ([AV-TEST Feb 2026](https://av-test.org/en/antivirus/business-windows-client/windows-11/february-2026/); [AV-TEST award 2025](https://av-test.org/en/news/av-test-award-2025-for-seqrite/); [AV-TEST EDR 2024](https://av-test.org/en/news/advanced-edr-test-2024-seqrite-xdr/)). Seqrite is **not in the Gartner MQ** and has **no MITRE ATT&CK Evaluations participation** ([AR FY26](https://www.quickheal.co.in/documents/investors/quick-heal-annual-report-fy-2025-26.pdf)). Review volume is thin: Gartner Peer Insights 4.1–4.2 on 12–14 ratings, G2 3.9 on 6 reviews. Reviewers praise ease of management and price, and criticise support, stability and ransomware detection ([Gartner Seqrite vs Sophos](https://www.gartner.com/reviews/market/endpoint-protection-platforms/compare/seqrite-vs-sophos); [G2](https://www.g2.com/products/seqrite/reviews); [PeerSpot](https://www.peerspot.com/products/seqrite-endpoint-security-pros-and-cons)). Several items remain unverified: CERT-In empanelment, GeM listing details, enterprise customer count, MSSP partner count, and Q3 FY26 transcript commentary.

---

## CrowdStrike: the platform-consolidation machine

### Q3 FY27 is out, and the conflict is resolved

**Conflict resolution.** One note said Q3 FY27 had not been reported and treated Q2 FY27 as the latest quarter. Another cited Q3 FY27 results released **23 Nov 2026**. I fetched the SEC filing directly. CrowdStrike's 8-K Exhibit 99.1 dated 23 Nov 2026 confirms Q3 FY27 (quarter to 31 Oct 2026): **revenue $1.58B (+28%)**, subscription revenue $1.50B (+29%), **ending ARR $6.26B (+27%)**, **record net new ARR $419.2M** (the landscape note gives +58% YoY), and module adoption of **52% with 6+ modules, 36% with 7+, 26% with 8+**. FY27 guidance is ending ARR of $6,712–6,716M and revenue of $6,078–6,084M, with net new ARR growth guidance raised to about 45% at the midpoint ([CrowdStrike Q3 FY27 8-K](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000035/crwd-20261123xex991.htm)). The release does not state Falcon Flex ARR or retention percentages. The CrowdStrike-specific note was simply written from searches that missed the release. Q3 FY27 is the latest reported quarter.

Recent trajectory:

- **FY26 (year to Jan 2026):** revenue $4.81B (+22%), ending ARR $5.25B, the first year with more than $1B of net new ARR ($1.01B), Flex ARR $1.69B (+120%+), record FCF of $1.24B ([FY26 8-K](https://www.sec.gov/Archives/edgar/data/1535527/000153552726000007/crwd-20260303xex991.htm)). Gross retention was 97% and net retention 115% ([Fool Q4 FY26](https://www.fool.com/earnings/call-transcripts/2026/03/03/crowdstrike-crwd-q4-2026-earnings-transcript/)).
- **Q2 FY27:** Flex-account ARR above **$2.29B (+101%)**. Accounts converting to Flex show an average ARR uplift above 40% ([Q2 FY27 8-K](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000029/crwd-20260826xex991.htm); [Fool Q2 FY27](https://www.fool.com/earnings/call-transcripts/2026/08/31/crowdstrike-crwd-q2-2027-earnings-call-transcript/)). Next-Gen SIEM ARR was above $695M, Cloud about $905M and Identity above $585M (same call). Endpoint is now one of several businesses on the same sensor.

The July 2024 outage (about 8.5M Windows devices hit, per [Microsoft](https://blogs.microsoft.com/blog/2024/07/20/helping-our-customers-through-the-crowdstrike-outage/)) did not break retention, which held at 97% GRR. Customer Commitment Packages (discounts, extra modules and longer terms, often through Flex) cost roughly $10–15M of revenue a quarter through FY26 ([Briefing.com](https://briefing.com/story-stocks/archive/2025/6/4/crowdstrike-takes-a-hit-as-lingering-effects-of-customer-commitment-packages-weigh-on-outlook-(crwd))). In effect they sped up Flex adoption (inference). The shareholder suit was dismissed ([CNBC](https://www.cnbc.com/2026/01/14/crowdstrike-defeats-shareholder-lawsuit-over-huge-software-outage.html)). Delta's suit is still in discovery (secondary sources).

### The ladder: one sensor, public USD prices, Flex at the top

| Rung | Product                             | List price / device / yr | Adds                                                                                |
| ---- | ----------------------------------- | ------------------------ | ----------------------------------------------------------------------------------- |
| 0    | Free trial                          | $0, 15 days, no card     | Prevent + Device Control (the FAQ and tier card conflict on scope)                  |
| 1    | **Falcon Go** (≤100 devices) | $59.99 ($7.99/mo)        | NGAV, device control, mobile, Express Support. Self-serve cart                      |
| 2    | **Falcon Pro**                | $99.99                   | + Firewall management                                                               |
| 3    | **Falcon Enterprise**         | $184.99                  | + EDR (Insight), threat hunting and intel                                           |
| 4    | **Falcon Complete**           | Contact sales            | 24/7 MDR + Breach Prevention Warranty (up to $1M with EDR, $2M with EDR + Identity) |
| ∞   | **Falcon Flex**               | Not listed               | "Access the entire CrowdStrike product portfolio. Swap modules annually."           |

Sources: [CrowdStrike pricing](https://www.crowdstrike.com/en-us/pricing/); [Falcon Complete warranty](https://www.crowdstrike.com/en-us/legal/crowdstrike-falcon-complete-warranty/). A Cyber Monday promotion (23 Nov–4 Dec 2026) halves first-year prices, and there is a 30-day refund. Correction to the baseline: Pro adds firewall management, while threat intel and hunting come with Enterprise. Modules beyond the endpoint include Identity, Cloud (CNAPP), Next-Gen SIEM, Exposure Management, Falcon Shield, Data Protection, AIDR/Falcon Guardian, Seraphic browser security and Charlotte AI/AgentWorks. M&A since 2024 has added modules to the same sensor: Flow, Adaptive Shield, Onum, Pangea, SGNL and Seraphic, plus XM Cyber assets ([Q2 FY27 8-K](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000029/crwd-20260826xex991.htm); [ChannelE2E](https://www.channele2e.com/news/crowdstrike-acquisition-strategy-with-seraphic-security-sgnl-signals-broader-platform-push)). A Fiddler acquisition is unverified. The CFO calls Flex "the commercial harness… It is the platform, the platform sale" ([Fool Q2 FY27](https://www.fool.com/earnings/call-transcripts/2026/08/31/crowdstrike-crwd-q2-2027-earnings-call-transcript/)). The PM lesson: every upsell is a licence toggle on an agent the customer already runs, and Flex removes the procurement step. 

### Storytelling: enemy, hero, proof, risk reversal

The homepage reads **"One unified platform to secure the agentic enterprise"**, with the page title "We Stop Breaches with AI-native Cybersecurity". The adversary section says "Know them. Find them. Stop them." "Start free trial" and "View pricing" sit in the header ([crowdstrike.com](https://www.crowdstrike.com/en-us/)). Proof comes from analyst recognition: Gartner MQ Endpoint Protection Leader for the **7th consecutive time (26 May 2026)**, which supersedes the baseline's "6th" ([CRWD release](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-named-leader-2026-gartnerr-magic-quadrantm-endpoint)), plus Forrester XDR and IDC SIEM/MDR Leader placements. CrowdStrike also claims MITRE 2025 "100% detection, 100% protection" ([CRWD MITRE release](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-achieves-100-detection-and-100-protection-most/)). Microsoft and SentinelOne did not take part in that round, so the claim is not a head-to-head result ([decryptiondigest](https://www.decryptiondigest.com/blog/best-edr-platforms-2026); secondary source). Risk reversal comes from the warranty, the no-card trial and the refund. Kurtz's strategy line: "Every enterprise will run on AI, and securing it is the largest market opportunity in our history." He also says "about half the market is still using legacy AV", which targets installed-base vendors like Quick Heal ([Q2 FY27 8-K](https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000029/crwd-20260826xex991.htm); [Fool Q2 FY27](https://www.fool.com/earnings/call-transcripts/2026/08/31/crowdstrike-crwd-q2-2027-earnings-call-transcript/)).

### India: R&D hub, GSIs, a sovereign cloud not yet confirmed live

CrowdStrike has run a Pune R&D centre since 2018 and opened a 52,000 sq ft office there in Feb 2024 ([CRWD IR](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-significantly-invests-india-operations-continue)). Kartik Shahani is VP India & SAARC ([CRWD IR](https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-appoints-kartik-shahani-vice-president-india-and/)). On 20 Jan 2026 it announced in-country clouds for India, Saudi Arabia and the UAE, "rolling out progressively in 2026" with government and finance pilots ([CRWD press release](https://www.crowdstrike.com/en-us/press-releases/crowdstrike-announces-new-regional-clouds-to-expand-secure-data-sovereignty/)). Reseller pages from October 2026 say the India region was **not yet live** ([TheTechBag](https://www.thetechbag.com/crowdstrike/crowdstrike-falcon-prevent); [CyberNX](https://www.cybernx.com/crowdstrike-consulting-for-bfsi/)). These are unverified secondary sources, and go-live as of November 2026 is unconfirmed. Partnerships with Infosys, Wipro, TCS, HCL and Cognizant come from a low-reliability aggregator ([Whalesbook](https://www.whalesbook.com/news/English/tech/CrowdStrikes-Big-India-Play-Partnering-IT-Giants-for-AI-Security-Surge/6930714465a9badb9b72409a)). A "Distribution Manager, India & SAARC" job post suggests a distribution channel is being built ([BuiltIn](https://builtin.com/job/distribution-manager-india-saarc/3672479)). There is no INR pricing and no named Indian customers. Falcon Go at $59.99 comes to roughly ₹5,000+ per device per year (author's conversion at about ₹85–88/US$). That is several times Seqrite's implied reseller price, so CrowdStrike's India threat to Seqrite sits in BFSI, government and large enterprise, not in SMB.

---

## Trend Micro (TrendAI): a legacy AV giant rebuilt as a risk platform

### Record sales, squeezed margins, platform carrying the growth

FY2025 net sales were **¥275,984M (+1%)** with a record operating income of ¥57,777M (a 21% margin) ([Trend release](https://newsroom.trendmicro.com/2026-02-18-Trend-Micro-Reports-Earnings-Results-for-Q4-2025-and-FY-2025)). 2026 has brought currency-flattered sales growth and a margin squeeze. Q2 2026 operating margin fell to 8%, and full-year operating income guidance was cut from ¥56.4B to ¥44.4B because "cloud-related costs, including AI token costs, have risen well above projections" ([Q2 release](https://newsroom.trendmicro.com/2026-08-13-Trend-Micro-Reports-Earnings-Results-for-Q2-2026)). Q3 2026 (12 Nov) showed:

- Net sales ¥75,317M: +9% reported, about +3% in constant currency.
- Operating margin 18%, down from 23%.
- Total ARR US$1.76B (+6%) and enterprise ARR US$1.292B (+8%).
- NRR 119%. More than 420 strategic MSPs, with MSP ARR up 155%.

([PR Newswire Q3](https://www.prnewswire.com/news-releases/trend-micro-reports-q3-2026-results-with-9-net-sales-growth-and-an-18-operating-margin-302938200.html); [Investing.com slides](https://in.investing.com/news/stock-market-news/trend-micro-q3-2026-slides-record-sales-platform-surge-margins-compress-93CH-5700712)). Vision One ARR is about **US$796M (+37%)**, 61% of TrendAI ARR. By country, India grew **+66%**, Japan +53%, Germany +40% and the US +20% (same slides). **Conflict:** Vision One ARR is also reported as SaaS ARR of US$564M (+46%), and as "45% of enterprise ARR" in Q2. These are probably different scopes and are unreconciled. Q2 gross retention was **87%** ([Q2 release](https://newsroom.trendmicro.com/2026-08-13-Trend-Micro-Reports-Earnings-Results-for-Q2-2026)), ten points below CrowdStrike, which suggests churn in the legacy base. Small-enterprise ARR grew only +2% in 2025 ([FY2025 release](https://newsroom.trendmicro.com/2026-02-18-Trend-Micro-Reports-Earnings-Results-for-Q4-2025-and-FY-2025)). Management dropped the "Road to 2028" plan and expects headcount below 6,200 in Q4 ([Investing.com slides](https://in.investing.com/news/stock-market-news/trend-micro-q3-2026-slides-record-sales-platform-surge-margins-compress-93CH-5700712)). In Feb 2025 Reuters reported buyout interest from Bain, Advent, EQT and KKR ([The Star/Reuters](https://www.thestar.com.my/tech/tech-news/2025/02/13/exclusive-buyout-firms-vie-for-cybersecurity-firm-trend-micro-sources-say)). No outcome has been reported, and the company remains listed. This replaces the baseline's "unverified, from memory" note with a sourced fact.

### The rebrand and the ladder

The enterprise unit became **TrendAI** on 23–24 March 2026 under the tagline "AI Fearlessly". Eva Chen said: "This is not a cosmetic change." Consumer moved to TrendLife ([Trend newsroom](https://newsroom.trendmicro.com/2026-03-23-Trend-Micros-Enterprise-Business-is-now-TrendAI-TM); [Trend AU release](https://www.trendmicro.com/en/about/newsroom/local-press-releases/au/2026/2026-03-24.html)). An Anthropic engagement announced on 21 April 2026 embeds Claude models in Vision One's agentic workflows ([SMBtech](https://smbtech.au/news/trendai-partners-with-anthropic-to-embed-claude-models-across-its-cybersecurity-platform/); trade press only). The two names (Trend Micro and TrendAI) now coexist across URLs and documents.

**Enterprise ladder.** TrendAI Vision One combines:

- **CREM** (Cyber Risk Exposure Management)
- **Security Operations**: XDR, Agentic SIEM (GA Aug 2025), SOAR and the TrendAI Companion assistant
- **Protection modules**: Endpoint, Email, Cloud, Network, Identity, Data and AI Security
- **Services**: MDR, IR and others

All of it is licensed through **TrendAI Flex** credits (launched 25 Feb 2026), which are "allocated, not consumed" and can be moved between solutions within the term ([trendaisecurity.com](https://www.trendaisecurity.com/); [TrendAI Flex release](https://newsroom.trendmicro.com/2026-02-25-TrendAI-Flex-Delivers-Flexibility,-Scalability-and-Control-to-Streamline-Licensing)). Endpoint tiers Core / Essentials / Pro convert at **45 / 65 / 300 credits per seat** ([Trend docs](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-v1es-swp-credit-allo)). Deployment options cover SaaS, sovereign/private cloud and on-prem. Gartner's 2026 Critical Capabilities ranked TrendAI highest for on-prem endpoint management (vendor-reported; [Trend newsroom](https://newsroom.trendmicro.com/2026-05-27-TrendAI-TM-is-recognized-as-a-Leader-in-the-2026-Gartner-R-Magic-Quadrant-TM-for-Endpoint-Protection-Platforms)).

**SMB ladder.** Worry-Free Services (Advanced) → Worry-Free XDR → Worry-Free with Co-Managed XDR (MSP-only). The upgrade path moves Worry-Free consoles to "Vision One for SMB", and agent migration is Windows-only for now ([Trend SMB India](https://trendmicro.com/en_in/small-business/platform.html); [Trend MSP docs](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-for-msp-v1xsp-mar-2026-wn)). Trend publishes **no list price**, apart from PAYG hourly rates for server workloads ([PAYG doc](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-payg-pricing-info)). Reviewers say credits are harder to estimate than per-user pricing ([G2](https://www.g2.com/products/trend-vision-one-endpoint-security/pricing)). Trials run 30 days, alongside a free attack-surface "Scan now" and a platform tour ([trendaisecurity.com](https://www.trendaisecurity.com/)).

### Storytelling: proactive risk, aimed at boards

The homepage reads **"Thrive in the AI Age, Securely — With proactive security that eliminates risk, defeats threats, and inspires innovation"**, with "Tour the platform" as the CTA. Proof points include 28K enterprise organisations, "Gartner EPP Leader 21x" (the 21st consecutive placement came in the 27 May 2026 MQ), IDC Leader placements, MITRE 2025 participation, and logos such as Vodafone, NHS and the US Army ([trendaisecurity.com](https://www.trendaisecurity.com/); [Trend newsroom](https://newsroom.trendmicro.com/2026-05-27-TrendAI-TM-is-recognized-as-a-Leader-in-the-2026-Gartner-R-Magic-Quadrant-TM-for-Endpoint-Protection-Platforms)). Trend publishes named comparison pages against CrowdStrike, Microsoft, Palo Alto and SentinelOne. The CrowdStrike page frames CrowdStrike as "cloud-centric" against TrendAI's hybrid, on-prem and legacy reach ([TrendAI vs CrowdStrike](https://trendmicro.com/en_gb/about/compare/trend-vs-crowdstrike.html)). Peer reviews are strong but recurring complaints are resource footprint, reporting, and credit licensing that complicates scaling. Gartner Peer Insights shows 4.6 on about 1,588 ratings ([Gartner](https://www.gartner.com/reviews/product/trend-vision-one-endpoint-security)) and G2 4.3 on 114 ([G2](https://www.g2.com/products/trend-vision-one-endpoint-security/reviews)).

### India: fastest-growing country, weakest localisation

Country Manager Sharda Tickoo says "100% of our business in India" goes through channel partners (Partner Ninja, Trend Campus, MSSPs, SIs). The focus verticals are BFSI, government, critical infrastructure, manufacturing and IT ([APAC News Network](https://apacnewsnetwork.com/2026/04/trendai-is-redefining-enterprise-security-for-the-ai-era-sharda-tickoo-country-manager-india-saarc-trendai/)). Vision One is hosted in Mumbai, and India moved from Azure to AWS on 18 June 2026 ([Trend KB](https://success.trendmicro.com/en-US/solution/KA-0015959); [migration advisory](https://success.trendmicro.com/en-US/solution/KA-0023460)). That hosting removes a pure "data stays in India" argument against Trend. Cloud.in integrated Vision One into its DR services in April 2026 ([Elets CIO](https://cio.eletsonline.com/news/cloud-in-partners-with-trendai-to-enhance-data-protection-and-cybersecurity-across-hybrid-and-cloud-environments/75971/)). The **trendmicro.com/en_in/business page still serves UK content**, with a London footer and no INR pricing or India compliance story (verified 26 Nov 2026; [link](https://www.trendmicro.com/en_in/business.html)). Trend is therefore the global vendor most likely to collide with Seqrite in Indian BFSI and government: legacy-AV heritage turned platform, India-hosted, channel-led, and growing fast from a base. Its digital story for the Indian SMB is effectively absent.

---

## The market: platforms, managed outcomes and an Indian compliance clock

### Growth has moved from the agent to what sits on top of it

Market sizing depends heavily on the publisher, so read the figures for direction, not precision:

- **Endpoint security** in 2025: US$21.9B ([Research and Markets](https://www.researchandmarkets.com/reports/6227140/endpoint-security-market-size-industry)) to US$27.46B ([MarketsandMarkets](https://rss.globenewswire.com/news-release/2025/06/17/3100813/0/en/Endpoint-Security-Market-Surges-to-38-28-Billion-by-2030-Dominated-by-SentinelOne-US-Kaspersky-Russia-Microsoft-US-and-Trellix-US.html), 6.3% CAGR) to US$40.3B ([DataM](https://www.datamintelligence.com/endpoint-security-market)). The baseline's "~US$16.3B, 9.6% CAGR" figure is not supported by the new notes and should be dropped.
- **XDR:** about US$7–8B in 2025, growing about 28–31% a year ([MarketsandMarkets XDR](https://marketsandmarkets.com/PressReleases/extended-detection-response.asp)).
- **MDR:** US$2.3–7.7B, growing about 17–23% a year ([Frost &amp; Sullivan](https://store.frost.com/managed-detection-and-response-global-2025-2028.html); [Fortune BI](https://www.fortunebusinessinsights.com/managed-detection-and-response-markt-108618)).

Whatever the base, XDR and MDR grow three to four times faster than core EPP. Microsoft is the share leader in modern endpoint, with **28.6% in CY2024** per IDC ([Microsoft blog citing IDC](https://www.microsoft.com/en-us/security/blog/?p=141891)). It keeps widening the bundle. Security Copilot has been included in M365 E5 since Nov 2025, with zero-click activation from 5 Jan 2026 ([Microsoft](https://www.microsoft.com/en-us/security/blog/2025/11/18/agents-built-into-your-workflow-get-security-copilot-with-microsoft-365-e5/)).

Three structural shifts define the market:

1. **Gartner's MQ now spans EPP, EDR, XDR and MDR vendors.** The 2026 edition drops "Platforms" from its title and lists no Indian vendor ([Gartner abstract](https://www.gartner.com/doc/7913209)).
2. **Credit licensing is the norm at the top end**: CrowdStrike Flex, TrendAI Flex, and SentinelOne Singularity Credits from June 2026 ([SentinelOne PR](https://www.sentinelone.com/press/sentinelone-opens-purple-ai-agentic-investigation-to-all-customers-bringing-frontier-ai-directly-into-the-soc/)).
3. **Agentic SOC features shipped everywhere in 2025–26**, but Gartner's 2026 Hype Cycle places AI SOC agents at the Peak of Inflated Expectations. It reportedly expects 70% of large SOCs to pilot them by 2028 and only 15% to see results ([Help Net Security](https://www.helpnetsecurity.com/2026/09/09/prophet-security-evaluating-ai-soc-agents/); secondary source).

Midsize firms are the most platform-receptive buyers, putting **44% of security budget into platforms** against 25% at very large enterprises ([IANS 2025](https://www.iansresearch.com/resources/all-blogs/post/security-blog/2025/09/18/how-cisos-are-using-platforms-and-mssps-to-stretch-security-budgets)). Skills, not headcount, are now the constraint. In ISC2's 2025 study, 95% reported at least one skills gap and 59% called their gaps critical or significant ([ISC2](https://www.isc2.org/Insights/2025/12/ISC2-publishes-2025-cybersecurity-workforce-study)). In Gartner's 2025 Market Guide for MDR, "outcome-driven response" is described as the baseline, and MDR is converging with exposure management ([Rapid7 summary](https://www.rapid7.com/blog/post/dr-2025-gartner-market-guide-for-mdr-takeaways/)). MSPs report third-party MDR as the top new service they plan to add ([N-able/Canalys](https://www.n-able.com/de/press/press-releases/n-ables-second-annual-msp-horizons-report-shows-significant-growth-opportunity-for-global-msps-with-cybersecurity-leading-the-way)).

### India: a small endpoint pool, fast managed services, a regulatory forcing function

Gartner forecasts India security spend of **US$3.435B in 2026 (+11.7%)**. Managed security services are the fastest sub-segment at +15.1%, and Gartner names DPDP as a driver ([Gartner India 2026](https://www.gartner.com/en/newsroom/press-releases/2026-03-09-gartner-forecasts-information-security-spending-in-india-to-total-3-billion-us-dollars-in-2026)). India endpoint security is small: **US$708M in 2025, rising to US$791M in 2026 and US$1.59B by 2034 at 9.1% CAGR** per [IMARC](https://www.imarcgroup.com/india-endpoint-security-market), or US$1.2B per [MRFR](https://marketresearchfuture.com/reports/india-endpoint-security-market-64156) (conflict). No credible public vendor-share table for India exists. Quick Heal's own serviceable market estimate rises from ₹1,100 Cr (FY23) to ₹4,000 Cr (FY27), driven by DPDP and select international markets ([Q2 FY26 deck](https://www.quickheal.co.in/documents/investors/earnings-presentation-quick-heal-q2-fy-26.pdf)). An enterprise run-rate of about ₹140–150 Cr against that estimate implies roughly 3.5–4% share (derived).

Government procurement offers a moat. MeitY's 2019 Make-in-India order for cyber products prefers Indian-owned IP with about 60% local content ([STQC OM](https://www.stqc.gov.in/sites/default/files/Circural/OM.pdf)). A 2021 DoT circular flagged "Gartner quadrant" tender conditions as restrictive and discriminatory ([DoT circular](<https://dot.gov.in/sites/default/files/2021%2003%2016%20PMISec%20Security.pdf?download=1>)). Whether the order was amended in 2025–26 is unverified.

**Regulation turns hygiene into obligations that map onto products:**

| Regulation                                                         | Obligation                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | What it makes buyers purchase                                                                                                       |
| ------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------- |
| **DPDP Act 2023 + Rules (notified 13/14 Nov 2025)**          | "Reasonable security safeguards" (encryption, access control, logging with 1-year retention, backups); breach notice to individuals and the Board; penalties up to **₹250 Cr**; core obligations from **13 May 2027** ([PIB](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf); [Legal500](https://www.legal500.com/firms/237811-saga-legal/c-india/news-and-developments/the-privacy-timer-starts-now-analysing-the-dpdp-rules-and-its-18-month-countdown); [India Briefing](https://www.india-briefing.com/news/dpdp-rules-2025-india-data-protection-law-compliance-40769.html)) | DLP, encryption, device control, data discovery, 1-year EDR logs, breach forensics. Applies to every data fiduciary, including SMEs |
| **CERT-In Directions 2022**                                  | Report incidents within **6 hours**; keep **180 days** of logs in India ([Internet Society](https://www.internetsociety.org/resources/doc/2022/internet-impact-brief-india-cert-in-cybersecurity-directions-2022/))                                                                                                                                                                                                                                                                                                                                                                                                             | India-hosted telemetry retention, automated incident reports, 24x7 detection (MDR)                                                  |
| **CERT-In Audit Guidelines (25 Jul 2025)**                   | At least an annual comprehensive audit ([Mondaq/AZB](https://www.mondaq.com/india/new-technology/1665256/what-do-cert-ins-cyber-security-audit-policy-guidelines-2025-mean-for-your-business))                                                                                                                                                                                                                                                                                                                                                                                                                                              | Asset inventory, patch/vulnerability modules, audit-ready reports                                                                   |
| **SEBI CSCRF (Aug 2024; deadline 31 Aug 2025 for most REs)** | SOC (in-house or NSE/BSE Market SOC); EDR/EPP reported mandatory for all but small REs ([Taxmann](https://www.taxmann.com/post/blog/sebi-extends-cscrf-deadline-for-regulated-entities); [Ampcus](https://www.ampcuscyber.com/blogs/understanding-sebi-cscrf/), unverified against the annexure)                                                                                                                                                                                                                                                                                                                                             | EDR integrated with M-SOC; SKUs tiered by RE category                                                                               |
| **RBI Directions 2026**                                      | Cyber SOC and real-time threat defence, tiered for NBFCs ([RBI](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13597)); whether EDR is named explicitly is unverified                                                                                                                                                                                                                                                                                                                                                                                                                                                          | EDR/XDR, and MDR for smaller NBFCs and co-op banks                                                                                  |
| **IRDAI 2023**                                               | 6-hour reporting; IR retainer required ([JSA](https://www.jsalaw.com/?p=48668); [KPMG](https://assets.kpmg.com/content/dam/kpmgsites/in/pdf/2025/05/irdai-mandates-incident-response-retainership.pdf.coredownload.inline.pdf))                                                                                                                                                                                                                                                                                                                                                                                                              | MDR + IR-retainer bundles                                                                                                           |

**Flag:** on 23 Jan 2026 MeitY proposed compressing the DPDP window to 12 months, which would make the deadline 13 Nov 2026 ([Chambers/S.S. Rana](https://chambers.com/articles/meity-plans-to-cut-short-dpdp-compliance-timeline-and-notify-cross-border-restrictions-for-sdfs)). No notification was found as of Nov 2026, so 13 May 2027 stands. The 72-hour Board report comes from law-firm summaries of Rule 7; the PIB explainer does not state it.

**The SME reality.** Only **7% of Indian organisations are "Mature"** on Cisco's 2025 index ([Cisco](https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2025/m05/cybersecurity-readiness-index-2025.html)). Sophos's India 2026 ransomware study (organisations of 100–5,000 employees) found:

- **60% of attacks encrypted data.**
- The top operational root cause was "lack of protection" (43%).
- 79% said the ransomware incident was also their most significant identity attack.
- The median ransom demand fell to $88K, but average recovery cost rose to **$1.11M**.

([Sophos PDF](https://assets.sophos.com/X24WTUEQ/at/5zfz86r9m45f5hfxvgnw3z6r/sophos-state-of-ransomware-in-india-2026.pdf)). TTBS × CMR reports that more than six in ten SMEs run with extended periods of limited or no continuous security oversight, and that **84% plan to raise cyber investment** over 12–24 months ([Entrepreneur India](https://india.entrepreneur.com/?p=100646); secondary). CERT-In handled **29.44 lakh incidents in 2025** ([PIB](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/jan/doc2026123764501.pdf)). Several baseline SME statistics have no URL in the new notes and are omitted here: TTBS "40% had an incident, 12% monitor continuously", Vi Business 76%, and ISACA 40%. EY India says MFA, EDR and backups are "becoming non-negotiable prerequisites" for cyber insurance ([EY India](https://www.ey.com/en_in/insights/cybersecurity/cyber-insurance-in-india-from-breach-recovery-to-business-resilience)). The Indian SME needs protection, monitoring, recovery and compliance evidence together. A cheaper antivirus does not meet that need.

---

## Wider competitive landscape and PM benchmarks

### Seqrite's real competitive set has three groups

**Price and channel peers.** **K7** split into consumer (K7 Computing) and enterprise (K7 CyberSecurity) businesses on 30 Oct 2026, mirroring Quick Heal/Seqrite. It sells on an "indigenously built" message through 20,000+ partners ([DT Next](https://www.dtnext.in/news/business/chennai-based-k7-group-restructures-into-2-dedicated-businesses); [K7 PR](https://news.k7computing.com/index.php/news/press-releases/k7-computing-announces-strategic-repositioning-and-expansion-of-its-enterprise-security-business-at-its-annual-k7-odyssey-event/)). **eScan** tells an AV-TEST award story (Best Advanced Protection 2025) ([AV-TEST](https://av-test.org/en/news/av-test-award-2025-for-microworld/)). **Kaspersky** grew India B2B sales 31% in 2025, is considering an India hub and data centre, and bundles Next EDR with ACT Enterprise broadband ([CXOToday](https://cxotoday.com/media-coverage/kaspersky-india-records-strong-2025-growth-with-b2b-sales-growing-31/); [Outlook Business](https://www.outlookbusiness.com/corporate/kaspersky-to-double-down-on-india-investments-mulls-regional-hub-status); [CRN Asia](https://www.crnasia.com/india/news/2026/act-enterprise-brings-kaspersky-security-into-business-connectivity-offering)).

**The bundled default.** **Microsoft Defender for Business** costs **₹250 per user per month** standalone (5 devices per user, up to 300 users, 30-day trial with card) and is included in Business Premium at ₹1,830 ([Microsoft India](https://www.microsoft.com/en-in/security/business/endpoint-security/microsoft-defender-business-b)). Quick Heal's management calls Microsoft's free antivirus "the biggest challenge" ([Q2 FY27 transcript](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q2-fy27.pdf)).

**Mid-market MDR upsellers.** **Sophos** is "fundamentally channel-led" in India, with MDR/XDR as its biggest 2025 growth driver. It was named an IDC Leader in midmarket MDR in 2026 and has more than 2,500 Gartner reviews at 4.8 ([Digital Terminal](https://digitalterminal.in/interview/at-sophos-ai-is-not-an-add-on-it-is-embedded-across-the-security-lifecycle); [Sophos PR](https://www.sophos.com/en-us/press/press-releases/sophos-named-a-leader-in-the-idc-marketscape-for-mdr-services-for-midmarket-2026); [Gartner](https://www.gartner.com/reviews/market/endpoint-protection-platforms/compare/seqrite-vs-sophos)). **ESET** sells seven tiers from Entry to MDR Ultimate, bought online for up to 100 devices ([ESET KB](https://support.eset.com/en/kb6165)). **SentinelOne** lists Core at $69.99, Complete at $179.99 and Commercial at $229.99 ([SentinelOne pricing](https://www.sentinelone.com/de/pricing/)).

### Benchmarks a PM can copy

| Lever                 | Best-in-class benchmark                                                                                                 | Source                                                                                                                                                                                                                                                                       |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tiering               | 3 self-serve tiers at roughly $60–185 per device per year, SMB tier capped at 100 devices, MDR as a sales-led top tier | [CrowdStrike](https://www.crowdstrike.com/en-us/pricing/); [SentinelOne](https://www.sentinelone.com/de/pricing/); [ESET](https://support.eset.com/en/kb6165)                                                                                                                   |
| Risk reversal         | Warranty of about $1K per endpoint / $1M total, tied to MDR (Sophos includes up to $100K of ransom)                     | [Sophos warranty](https://assets.sophos.com/X24WTUEQ/at/q4tsfr9rg7b78356qxrrgmrn/sophos-mdr-breach-protection-warranty-ds.pdf); [SentinelOne warranty](https://www.sentinelone.com/de/legal/ransomware-warranty/)                                                              |
| Trial                 | 15 days with no card and access within 24h (CrowdStrike); 30 days (Microsoft, with card; Trend; Bitdefender)            | [CrowdStrike](https://www.crowdstrike.com/en-us/pricing/); [Microsoft India](https://www.microsoft.com/en-in/security/business/endpoint-security/microsoft-defender-business-b); [Bitdefender](https://www.bitdefender.com/business/products/gravityzone-premium-security.html) |
| Onboarding as product | Paid QuickStart deployment (Palo Alto); in-console auto-upgrade and migration (Sophos, Trend)                           | [Palo Alto QuickStart](https://www.paloaltonetworks.com/resources/datasheets/quickstart-services-for-cortex-xdr-pro-per-gb); [Sophos partner news](https://www.sophos.com/partner-news/powerful-refresh-of-the-sophos-endpoint-security-portfolio/)                            |
| MSP economics         | Huntress: monthly billing in arrears, no seat minimum, **$250M ARR at +65%**                                      | [Huntress PR](https://www.huntress.com/press-release/huntress-surpasses-250-million-in-arr); [Sacra](https://sacra.com/c/huntress/)                                                                                                                                            |
| Retention KPIs        | CrowdStrike 97% GRR / 115% NRR; SentinelOne 96% / 109% ($100K+ customers); module-attach tracked as 6+/7+/8+            | [Fool Q4 FY26](https://www.fool.com/earnings/call-transcripts/2026/03/03/crowdstrike-crwd-q4-2026-earnings-transcript/); [SentinelOne 8-K](https://www.sec.gov/Archives/edgar/data/1583708/000158370826000014/sentineloneq426exhibit991.htm)                                   |
| Per-user pricing      | Microsoft (5 devices per user), Coro (per-user, module toggles; aggregator prices unverified)                           | [Microsoft India](https://www.microsoft.com/en-in/security/business/endpoint-security/microsoft-defender-business-b); [Coro](https://coro.net/pricing)                                                                                                                         |
| Narrative             | Sophos: "Your cybersecurity. Our responsibility." Microsoft: "enterprise-grade… cost-effective, easy"                  | [AWS Sophos](https://aws.amazon.com/marketplace/pp/prodview-hdmm235d2qsge); [Microsoft India](https://www.microsoft.com/en-in/security/business/endpoint-security/microsoft-defender-business-b)                                                                               |

The research did not find any vendor selling a packaged "DPDP" or "CERT-In" compliance pack for endpoint. This is a negative search result, not a confirmed absence. Seqrite's own DPDP offering ([DPDP page](https://www.seqrite.com/dpdp-act-and-compliance-solutions/)) is a privacy platform, not an endpoint bundle.

---

## Synthesis: market × company × product direction

The three companies point in different directions. **CrowdStrike** goes up and out: AI security, SIEM and identity, monetised through Flex, with SMB as a self-serve side channel priced in dollars. **Trend** goes up into risk management and sideways into MSPs: a board-level "proactive risk" story, credits, India-hosted data, and SMB folded into Vision One. **Seqrite** says it is going down: SMB, mid-market and government, protecting the installed base. Yet its website and packaging still look like an enterprise catalogue. The market vector (platform, managed outcome, India compliance) favours Seqrite's assets. Its packaging and storytelling do not yet express them.

### Ladders side by side

| Rung               | Seqrite                                                                              | CrowdStrike                                                  | TrendAI                                                         |
| ------------------ | ------------------------------------------------------------------------------------ | ------------------------------------------------------------ | --------------------------------------------------------------- |
| Agent / console    | Universal Agent (cloud) + Centralized Security Management; XDR Connector for on-prem | One Falcon sensor, one cloud console                         | One Vision One agent and console; Worry-Free consoles migrating |
| EPP                | SME→Enterprise Suite (on-prem); Standard/Advanced/Premium (cloud)                   | Go / Pro                                                     | Core / Essentials; Worry-Free Services                          |
| EDR                | On-prem EPP "EDR" tier + separate EDR product                                        | Enterprise (Insight)                                         | Pro / Worry-Free XDR                                            |
| XDR                | Seqrite XDR 3.0 + SIA                                                                | Insight XDR + Next-Gen SIEM                                  | XDR + Agentic SIEM + Companion                                  |
| MDR                | Seqrite MDR on XDR (contact only)                                                    | Falcon Complete + warranty                                   | MDR; Co-Managed XDR via MSPs                                    |
| Beyond             | ZTNA, Data Privacy/NOVA, MDM, DRPS, RRaaS, TI                                        | Identity, Cloud, SIEM, Exposure, Data, AIDR, browser         | CREM, Email, Network, Identity, Cloud, AI Security              |
| Expansion mechanic | Add a licence (not visible publicly)                                                 | **Flex** credits, swap annually                        | **TrendAI Flex** credits, reallocate within term          |
| Deployment         | Cloud + full on-prem                                                                 | Cloud only (India region announced, live status unconfirmed) | SaaS (Mumbai) + sovereign + on-prem                             |

### Pricing, trials and onboarding

|                | Seqrite                                          | CrowdStrike                                   | TrendAI                            | Microsoft (reference)       |
| -------------- | ------------------------------------------------ | --------------------------------------------- | ---------------------------------- | --------------------------- |
| Public price   | None for enterprise; NOVA Lite ₹15,000          | $59.99 / $99.99 / $184.99 per device per year | None (credits; 45/65/300 per seat) | ₹250/user/month            |
| Implied entry  | ~₹700–1,000/endpoint/yr (reseller, unverified) | ~₹5,000+ (conversion)                        | Quote                              | ₹3,000/user/yr (5 devices) |
| Trial          | Gated form, 8 products, no stated length         | 15 days, no card, 24h access                  | 30 days + free exposure scan       | 30 days, card               |
| Self-serve buy | No (except NOVA Lite on Quick Heal store)        | Yes, ≤100 devices for Go                     | AWS Marketplace                    | Yes                         |
| Risk reversal  | "Qualify for Cyber Insurance" claim              | Warranty up to $2M; 30-day refund             | None found                         | None                        |

### Storytelling and proof

|                     | Seqrite                                                 | CrowdStrike                                          | TrendAI                                |
| ------------------- | ------------------------------------------------------- | ---------------------------------------------------- | -------------------------------------- |
| Promise             | "AI-Driven Cybersecurity on a Single, Unified Platform" | "We stop breaches" / "secure the agentic enterprise" | "Proactive security" / "AI Fearlessly" |
| Enemy               | Generic threats; Indian ransomware stats                | Named adversaries                                    | Unmanaged risk, AI-speed attackers     |
| Proof               | AV-TEST, heritage, Indian mid-market cases              | Gartner 7x, MITRE 100%, Forrester TEI                | Gartner 21x, IDC, global logos         |
| Analyst/peer volume | Not in MQ; ~14 Gartner reviews                          | ~450+ five-star Gartner ratings (2025)               | ~1,588 Gartner ratings                 |
| Primary persona     | IT admin (catalogue)                                    | CISO/SOC                                             | CISO/board                             |

### India presence

|                  | Seqrite                                                                   | CrowdStrike                                            | TrendAI                               |
| ---------------- | ------------------------------------------------------------------------- | ------------------------------------------------------ | ------------------------------------- |
| Channel          | 35,000+ partners (consumer-heavy), Elite/Gold/Business tiers, MSSP portal | GSIs, building distribution                            | 100% channel; MSSPs and SIs           |
| Data residency   | India vendor, on-prem option                                              | Regional cloud announced Jan 2026, go-live unconfirmed | Mumbai (AWS since Jun 2026)           |
| Localisation     | DPDP content, 23 languages (NOVA)                                         | USD pricing, no India page found                       | en_in business page serves UK content |
| Momentum         | Enterprise −4% YoY (Q2 FY27)                                             | India not mentioned on Q2 call                         | Vision One India ARR +66%             |
| Procurement edge | Make-in-India preference                                                  | None                                                   | None                                  |

The comparison exposes an asymmetry. Seqrite's competitive advantages (rupee pricing, on-prem, Indian IP, DPDP tooling, local support) live where its website is weakest, while its weaknesses (no analyst proof, thin reviews, no measured outcomes) sit exactly where global rivals invest most. Trend is the most dangerous rival in the near term. It is growing fastest in India, hosts data in Mumbai, and sells through the same partner tier. Microsoft is the most dangerous in the SMB base because "already paid for" beats every price. CrowdStrike matters mostly as the benchmark that buyers' expectations are set against.

---

## White space and differentiation opportunities for Seqrite

### The unclaimed position: India's managed, compliance-ready security for the 50–1,000-seat firm

No vendor in this research combines four things for the Indian SMB and mid-market:

1. a **published INR ladder** from prevention to managed response,
2. **India-hosted telemetry** sized to CERT-In's 180 days and DPDP's 1-year logging,
3. **compliance evidence as a product output** (CERT-In 6-hour incident packs, DPDP safeguard reports, CSCRF/RBI-tier mappings), and
4. a **human-plus-AI MDR priced for firms without a SOC**.

CrowdStrike prices in dollars and its India cloud is unconfirmed. Trend hides prices behind credits and serves UK pages to Indian buyers. Microsoft is cheap but per-user, cloud-only and not compliance-mapped for India. K7 and eScan lack the XDR/MDR/privacy breadth. Seqrite owns every technical component already. What follows are the PM moves, ordered by leverage.

### Product strategy and packaging

**Name the platform and make the ladder the product.** Give the Universal Agent + Centralized Security Management + XDR stack a single brand, using the "Unified CSMA" already under development ([AR FY26](https://www.quickheal.co.in/documents/investors/quick-heal-annual-report-fy-2025-26.pdf)). Collapse 8 EPP tiers and the EDR duplication into four rungs on one agent:

| Rung              | Contents                                          |
| ----------------- | ------------------------------------------------- |
| **Protect** | EPP Cloud Standard                                |
| **Detect**  | + EDR, 180-day India log retention                |
| **Respond** | + XDR, SIA, playbooks, DLP                        |
| **Managed** | + MDR, CERT-In incident reporting, RRaaS recovery |

ZTNA, Data Privacy/NOVA, MDM and DRPS become add-ons. Every upgrade should be a licence switch-on with no reinstall: the CrowdStrike mechanic, delivered in rupees. For multi-product accounts, offer a simple INR **credit pool** ("Seqrite Flex-lite") with transparent conversion. Credit complexity is a documented Trend pain point ([G2](https://www.g2.com/products/trend-vision-one-endpoint-security/pricing)), so the opening is *predictable* credits, not credits as such. Keep on-prem as a deliberate differentiator for government, defence and air-gapped BFSI, where cloud-only CrowdStrike cannot follow.

**Make compliance an output, not a brochure.** Build a "DPDP Readiness" and "CERT-In 6-hour" pack into Detect and above:

- auto-generated incident timelines in CERT-In format,
- safeguard evidence (encryption status, access-control and device-control logs, 1-year retention attestation),
- a breach-notification workflow tied to NOVA/Data Privacy.

Then offer SEBI CSCRF and RBI-tier SKUs mapped to regulated-entity categories ([Taxmann on CSCRF](https://www.taxmann.com/post/blog/sebi-extends-cscrf-deadline-for-regulated-entities)). No competitor packaging of this kind turned up in the research. It turns the 13 May 2027 deadline into a dated purchase trigger, and Seqrite's endpoint and privacy lines meet in one bundle. That bundle is the most credible route to Kumar's goal of DPDP "matching our endpoint security business".

**Put AI behind the service, with measured claims.** Gartner's "15% see results" caution ([Help Net Security](https://www.helpnetsecurity.com/2026/09/09/prophet-security-evaluating-ai-soc-agents/)) and Seqrite's unsourced "40–70% fewer false positives" claim point to the same move. Use SIA and GoDeep.AI to lower MDR delivery cost and publish audited metrics (alerts auto-closed, MTTR) from named customers. Avoid "autonomous SOC" claims. The XDR datasheet's statement that "the human first responder is made completely redundant" ([XDR datasheet](https://www.seqrite.com/documents/en/datasheets/extended-detection-and-response-xdr-datasheet.pdf)) is the wrong promise for a market that buys trust.

### Onboarding and time-to-value

Replace nine gated forms with **one platform trial**: 15–30 days, no card, a self-provisioned tenant, and a guided "first detection" moment (CrowdStrike shows "three test detections"). Add a free **"DPDP and exposure scan"** as a top-of-funnel hook, modelled on Trend's free attack-surface scan. Productise migration as a "Defender-plus" and "legacy-AV swap" tool: one-click third-party AV removal (Seqrite already has a "3rd-Party AV Remover"), plus credit for the remaining term of a competitor contract. Sell a paid QuickStart for on-prem EDR, whose 64-core server specification is itself a barrier ([EDR datasheet](https://www.seqrite.com/documents/en/datasheets/seqrite-edr-cloud-datasheet.pdf)). Reuse Quick Heal's consumer e-commerce engine to sell SOHO, NOVA Lite and the Protect rung self-serve up to 100 devices, with public INR prices. The store already sells NOVA Lite at ₹15,000.

### Sales and channel

Shift the partner model from annual reseller licences toward **MSP economics**: monthly per-endpoint billing, no minimums, a wholesale MDR that partners can white-label, and the existing multi-tenant MSSP portal as the console. Huntress's $250M ARR at +65% ([Huntress PR](https://www.huntress.com/press-release/huntress-surpasses-250-million-in-arr)) and Trend's MSP ARR +155% ([PR Newswire](https://www.prnewswire.com/news-releases/trend-micro-reports-q3-2026-results-with-9-net-sales-growth-and-an-18-operating-margin-302938200.html)) show where channel growth sits. Copy Kaspersky's telco/ISP bundling for micro-businesses ([CRN Asia](https://www.crnasia.com/india/news/2026/act-enterprise-brings-kaspersky-security-into-business-connectivity-offering)). In government and PSU deals, lead explicitly with the MeitY Make-in-India preference and the DoT ruling against Gartner-quadrant tender conditions ([STQC OM](https://www.stqc.gov.in/sites/default/files/Circural/OM.pdf); [DoT circular](<https://dot.gov.in/sites/default/files/2021%2003%2016%20PMISec%20Security.pdf?download=1>)). Resolve the segment ambiguity internally. A crisp ICP (SMB, mid-market, government, co-op and small BFSI; large enterprise only where on-prem or sovereignty decides the deal) lets Sreekantan's team stop chasing Gartner-led RFPs it says it wants to avoid.

### Long-term retention

Retention is the CEO's stated priority, and the benchmarks give targets: about 95–97% GRR and 105–115% NRR, driven by module attach ([Fool Q4 FY26](https://www.fool.com/earnings/call-transcripts/2026/03/03/crowdstrike-crwd-q4-2026-earnings-transcript/)). Seqrite should track "% of customers on 2+/3+/4+ rungs or modules" as its headline KPI. It should migrate on-prem EPP customers to the Universal Agent with auto-upgrade, as Sophos and Trend do. And it should treat reviewers' complaints (support responsiveness, stability, ransomware detection, console lag; [PeerSpot](https://www.peerspot.com/products/seqrite-endpoint-security-pros-and-cons)) as churn drivers on the backlog. A monthly "compliance posture report" sent to the business owner turns an invisible security product into a recurring proof of value. That matters in a renewal-led SMB base threatened by Microsoft's free default.

### Marketing and storytelling

Move from inside-out to outside-in. A promise in Sophos's register, applied to India, could read: *"India's security team for businesses that don't have one — protected, monitored and DPDP-ready, priced in rupees."* The homepage should show the four-rung ladder as a journey, not 17 acronyms. Proof should come from three sources:

- **India-specific threat intelligence.** The ICTR and the Operation Sindoor tracking of 650+ incidents ([Q4 FY26 transcript](https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q4-fy26.pdf)) are Seqrite's equivalent of CrowdStrike's named adversaries. Seqrite should name Indian-targeting threat groups the same way.
- **Measured customer outcomes.**
- **Volume of peer reviews.** About 14 Gartner reviews against Sophos's 2,500+ is a cheap gap to close with a structured review programme ([Gartner](https://www.gartner.com/reviews/market/endpoint-protection-platforms/compare/seqrite-vs-sophos)).

Consider entering **MITRE ATT&CK Evaluations** or AV-Comparatives enterprise rounds for credibility with mid-market CISOs. The cost is real and should be weighed against the declared SMB focus. Fix hygiene before a brand push: retire legacy names, remove duplicate pages and copy errors, and make the lab claim consistent across Quick Heal and Seqrite.

**Steelman the alternative.** One could argue Seqrite should not chase a platform story at all and should harvest EPP profitably, as management partly signals. The evidence argues against pure harvest. Core EPP grows in single digits, Microsoft's bundle erodes the low end, and every global rival is converting its installed base to platform contracts. A harvest-only EPP base becomes CrowdStrike's "legacy AV" displacement target. The cheaper path is to package and price what already exists, not to build more.

---

## Conclusion

The research changes the framing of Seqrite's problem from "missing products" to "missing packaging and proof". Seqrite has spent heavily on R&D (about 46% of revenue) to assemble a stack whose connection mechanics match the global platforms in outline. It has not converted that stack into a priced, named, visible ladder, and it has no measured outcomes to sell it with. Meanwhile the competitive clock is specific. Trend's India Vision One business is growing 66% from Mumbai-hosted infrastructure. CrowdStrike's India cloud could close the residency gap once its go-live is confirmed. K7 has just split off an enterprise company. Microsoft keeps adding security to suites SMBs already pay for. The DPDP deadline of **13 May 2027** is the one event that makes Indian SMBs buy on a date. Whichever vendor first sells "protection + monitoring + compliance evidence" as one rupee-priced, self-serve-trialable product will define that category in India.

For a PM, the single most important insight is that Seqrite's moat (Indian IP, on-prem, local language, DPDP tooling, procurement preference) only works if the buyer can see and buy it in minutes. Without that, Seqrite is simply a cheaper antivirus competing against a free one. The order of moves follows from this: name and price the ladder, build compliance outputs into it, deliver MDR through MSP economics, and measure success by module attach and renewal, not by new product launches.

---

## Sources

**Quick Heal / Seqrite: corporate and financial**

- Q4 FY26 call transcript (22 May 2026): https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q4-fy26.pdf
- Q2 FY27 call transcript (28 Oct 2026): https://www.quickheal.co.in/media/investorrelations/announcement/conference-call-transcript-q2-fy27.pdf
- Investing.com Q2 FY27 summary: https://www.investing.com/news/transcripts/earnings-call-transcript-quick-heal-posts-q2-fy2027-profit-as-enterprise-gains-93CH-4978518
- Integrated Annual Report FY2025-26: https://www.quickheal.co.in/documents/investors/quick-heal-annual-report-fy-2025-26.pdf
- Annual Report FY2024-25: https://www.quickheal.co.in/documents/investors/quick-heal-annual-report-fy-2024-25.pdf
- Annual Report 2023-24: https://www.quickheal.co.in/documents/investors/annual-report-nov24.pdf
- Q2 FY26 earnings deck: https://www.quickheal.co.in/documents/investors/earnings-presentation-quick-heal-q2-fy-26.pdf
- FY25 earnings deck: https://www.quickheal.co.in/documents/investors/earnings-presentation-quick-heal-fy-25.pdf
- Multibagg FY26: https://www.multibagg.ai/market-pulse/articles/quickheal-fy26-95751
- Multibagg Q3 FY26: https://www.multibagg.ai/market-pulse/articles/quick-heal-q3-fy26-92639
- Multibagg board meet: https://www.multibagg.ai/market-pulse/articles/quick-heal-board-meet-july30-cms7tc2t500150zldkknhvi9p
- Prysm Q3 FY26: https://www.prysm.fi/news/quick-heal-technologies-appoints-new-senior-management-approves-q3-fy26-financials
- Business Standard Q1 FY27: https://www.business-standard.com/markets/capital-market-news/quick-heal-technologies-slips-after-reporting-a-q1-net-loss-of-rs-5-crore-126073100333_1.html
- Whalesbook Q1 FY27: https://www.whalesbook.com/corporate-news/English/technology/Quick-Heal-Technologies-Reports-Q1-Loss-of-indian-rupee528-Crore-Enterprise-Business-Grows/6a6b7b5010bce1fd20357c48
- Whalesbook strategy shift: https://www.whalesbook.com/news/English/technology/Quick-Heal-Posts-Q1-Loss-As-MD-Emphasizes-Strategy-Shift/6a82842f6ffbe1e6461ebfb7
- Yahoo Finance Q1 FY26 transcript: https://finance.yahoo.com/quote/QUICKHEAL.NS/earnings/QUICKHEAL.NS-Q1-2026-earnings_call-343253.html
- Trendlyne FY26: https://trendlyne.com/posts/5652590/q4fy26-fy26-result-announced-for-quick-heal-technologies-ltd
- CXOToday Q4 FY26: https://cxotoday.com/media-coverage/quick-heal-technologies-limited-reports-q4-fy26-results/
- Indmoney results: https://www.indmoney.com/stocks/quick-heal-technologies-ltd-share-price/results
- Quartr: https://quartr.com/companies/quick-heal-technologies-limited_19676
- NSE outcome 15 Oct 2025: https://nsearchives.nseindia.com/corporate/QUICKHEAL_15102025223632_Outcome.pdf
- ScanX Q1: https://scanx.trade/stock-market-news/companies/quick-heal-q1-results-net-loss-narrows-4-2-yoy-to-5-3-cr/46985532

**Quick Heal / Seqrite: leadership and news**

- Stockopedia (CEO): https://www.stockopedia.com/share-prices/quick-heal-technologies-NSI:QUICKHEAL/news/brief-quick-heal-technologies-appoints-harish-kumar-gs-as-ceo-019eda1f-a1d9-75f0-b9e3-8e641e7683bc/
- ITVoice (CEO): https://www.itvoice.in/quick-heal-appoints-harish-kumar-g-s-as-ceo-to-drive-next-phase-of-growth-and-innovation
- Sahi (unverified headline): https://www.sahi.com/news/quick-heal-appoints-harish-kumar-gs-as-ceo-to-lead-300-cr-cybersecurity-expansion-strategy-4396-PE1_COR
- CXO Digitalpulse (Sreekantan): https://www.cxodigitalpulse.com/quick-heal-technologies-ltd-appoints-rajiv-sreekantan-to-lead-enterprise-growth/
- CRN Asia (Sreekantan): https://www.crnasia.com/india/news/2026/quick-heal-brings-ibm-veteran-rajiv-sreekantan-to-strengthen-seqrite-s-enterprise-channel
- VARINDIA (Sreekantan): https://www.varindia.com/news/quick-heal-technologies-ropes-in-rajiv-sreekantan-to-lead-enterprise-growth
- MarketScreener news: https://www.marketscreener.com/quote/stock/QUICK-HEAL-TECHNOLOGIES-L-28377204/news/
- TipRanks (Jan 2026 leadership): https://www.tipranks.com/news/company-announcements/quick-heal-board-clears-q3-fy26-results-senior-leadership-overhaul-and-promoter-reclassification
- CXOToday ICTR 2026: https://cxotoday.com/press-release/india-sees-265m-cyber-attacks-seqrite-unveils-2026-threat-report-new-recovery-solutions/
- ICTR 2026 PDF: https://www.seqrite.com/documents/en/threat-reports/india-cyber-threat-report-2026.pdf
- ICTR 2025 PDF: https://www.seqrite.com/documents/en/threat-reports/india-cyber-threat-report-2025.pdf
- Seqrite at DSCI AISS 2025: https://www.seqrite.com/aiss-2025/

**Seqrite: product and site**

- Homepage: https://www.seqrite.com/
- Endpoint Protection: https://www.seqrite.com/endpoint-protection/
- Endpoint Security (legacy): https://www.seqrite.com/endpoint-security/
- EPP Cloud: https://www.seqrite.com/endpoint-protection-cloud/
- EPP Cloud trial: https://www.seqrite.com/epp-cloud-trial/
- EDR: https://www.seqrite.com/endpoint-detection-response-edr/
- EDR Cloud datasheet: https://www.seqrite.com/documents/en/datasheets/seqrite-edr-cloud-datasheet.pdf
- XDR: https://www.seqrite.com/extended-detection-and-response-xdr/
- XDR trial: https://www.seqrite.com/xdr-trial/
- XDR FAQ: https://www.seqrite.com/seqrite-xdr-faqs/
- XDR datasheet: https://www.seqrite.com/documents/en/datasheets/extended-detection-and-response-xdr-datasheet.pdf
- XDR 3.0 release notes (Apr 2026): https://docs.seqrite.com/wp-content/uploads/2026/04/Seqrite_XDR_3.0_Release-Notes_External.pdf
- XDR 3.0 release notes (Dec 2025): https://docs.seqrite.com/wp-content/uploads/2025/12/Seqrite_XDR_3.0_Release-Notes_External.pdf
- MDR: https://www.seqrite.com/managed-detection-and-response-mdr/
- ZTNA: https://www.seqrite.com/zero-trust-network-access-ztna/
- ZTNA datasheet: https://www.seqrite.com/documents/en/datasheets/seqrite-ztna-datasheet.pdf
- Data Privacy: https://www.seqrite.com/data-privacy/
- DPDP compliance: https://www.seqrite.com/dpdp-act-and-compliance-solutions/
- NOVA: https://www.seqrite.com/seqrite-nova-data-privacy/
- NOVA Lite datasheet: https://seqrite.com/documents/en/datasheets/seqrite-nova-data-privacy-lite-datasheet.pdf
- MDM: https://www.seqrite.com/mobile-device-management-mdm/
- BYOD: https://www.seqrite.com/mobile-byod/
- SOHO Total Edition: https://www.seqrite.com/soho-total-edition/
- SOHO datasheet: https://www.seqrite.com/documents/en/datasheets/soho-total-edition-datasheet.pdf
- Malware Analysis Platform: https://www.seqrite.com/malware-analysis-platform/
- Threat Intel: https://www.seqrite.com/threat-intel/
- DRPS: https://www.seqrite.com/seqrite-digital-risk-protection-services-drps/
- RRaaS: https://www.seqrite.com/seqrite-ransomware-recovery-as-a-services-rraas/
- Emergency ransomware recovery: https://www.seqrite.com/emergency-ransomware-recovery/
- SIA: https://www.seqrite.com/sia/
- SIA newsroom: https://www.seqrite.com/newsroom/seqrite-introduces-sia-an-ai-powered-virtual-security-analyst-to-boost-cybersecurity-efficiency/
- GoDeep.AI: https://www.seqrite.com/godeep-ai/
- About: https://www.seqrite.com/about/
- Partner program: https://www.seqrite.com/partner-program/
- LATAM partners: https://www.seqrite.com/partner-with-us-latam/
- Partner locator: https://www.seqrite.com/locate-partner/
- Vertical pages: https://www.seqrite.com/solution/bfsi-industry-cybersecurity/ ; https://www.seqrite.com/solution/government-industry-cybersecurity/ ; https://www.seqrite.com/solution/manufacturing-industry-cybersecurity/ ; https://www.seqrite.com/solution/education-industry-cybersecurity/ ; https://www.seqrite.com/solution/healthcare-industry-cybersecurity/ ; https://www.seqrite.com/solution/ites-industry-cybersecurity/
- Sitemaps / llms.txt: https://www.seqrite.com/page-sitemap.xml ; https://www.seqrite.com/product-sitemap.xml ; https://www.seqrite.com/llms.txt
- HawkkEye legacy page: https://www.seqrite.com/hawkk/seqrite-hawkkeye
- Docs (Universal Agent / CSM): https://docs.seqrite.com/?p=21485 ; https://docs.seqrite.com/?p=18579 ; https://docs.seqrite.com/docs/seqrite-centralized-security-management/deployment/
- CSM datasheet: https://www.seqrite.com/documents/en/datasheets/seqrite-centralized-security-management-datasheet.pdf
- MSSP docs / datasheet / release notes: https://docs.seqrite.com/docs/seqrite-mssp/manage-partners/ ; https://www.seqrite.com/documents/en/datasheets/seqrite-mssp-portal-datasheet.pdf ; https://docs.seqrite.com/wp-content/uploads/2024/02/Seqrite-MSSP_Release-Notes_External_3.1.0_GA.pdf
- EPP 8.4 Admin Guide: https://docs.seqrite.com/wp-content/uploads/2025/10/EPP-8.4_Admin-Guide.pdf
- Quick Heal homepage: https://www.quickheal.co.in/
- Quick Heal NOVA store: https://www.quickheal.co.in/seqrite-nova
- Quick Heal /business (404): https://www.quickheal.co.in/business
- Reseller pricing (unverified): https://cloudfysystems.com/blog/seqrite-endpoint-pricing-india-2026 ; https://www.techjockey.com/detail/seqrite-eps-for-business ; https://ltonlinestore.in/new-5-user-3-year-seqrite-total-edition ; https://www.flipkart.com/seqrite-ultimate-security-10-user-3-years/p/itmc080dbf468186 ; https://m.indiamart.com/proddetail/quick-heal-seqrite-total-end-point-security-5-user-3-year-23304968512.html ; https://www.cynet.com/endpoint-security/seqrite-endpoint-security-solution-overview-editions-and-pricing
- AWS Marketplace listing: https://aws.amazon.com/marketplace/pp/prodview-7nesywndkqr7o
- AV-TEST: https://av-test.org/en/antivirus/business-windows-client/windows-11/february-2026/ ; https://av-test.org/en/news/av-test-award-2025-for-seqrite/ ; https://av-test.org/en/news/av-test-award-2024-for-seqrite/ ; https://av-test.org/en/news/av-test-award-2021-for-seqrite/ ; https://av-test.org/en/news/advanced-edr-test-2024-seqrite-xdr/ ; https://av-test.org/en/news/17-endpoint-security-packages-for-windows-11-put-to-the-test/
- Seqrite AV-TEST newsroom: https://www.seqrite.com/newsroom/seqrite-repeats-perfect-18-18-score-in-latest-av-test-enterprise-security-tests/ ; https://www.seqrite.com/newsroom/seqrite-xdr-achieves-av-test-approved-advanced-endpoint-detection-and-response-certification/
- AV-Comparatives: https://www.seqrite.com/?p=5809 ; https://www.av-comparatives.org/wp-content/uploads/2025/11/avc_atp_2025_ent.pdf
- Reviews: https://www.gartner.com/reviews/product/seqrite-endpoint-protection-platform ; https://www.gartner.com/reviews/product/seqrite-edr ; https://www.gartner.com/reviews/market/endpoint-protection/vendor/seqrite ; https://www.gartner.com/reviews/market/endpoint-protection-platforms/compare/seqrite-vs-sophos ; https://www.g2.com/products/seqrite/reviews ; https://www.g2.com/products/seqrite-endpoint-protection-cloud/reviews ; https://www.peerspot.com/products/seqrite-endpoint-security-pros-and-cons ; https://www.peerspot.com/products/seqrite-endpoint-security-cloud-reviews ; https://www.rfp.wiki/it-security/endpoint-protection-platforms/seqrite ; https://www.capterra.com/p/232567/Seqrite-HawkkEye

**CrowdStrike**

- Q3 FY27 8-K (23 Nov 2026): https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000035/crwd-20261123xex991.htm
- Q2 FY27 8-K (26 Aug 2026): https://www.sec.gov/Archives/edgar/data/0001535527/000153552726000029/crwd-20260826xex991.htm
- Q2 FY27 transcript (Fool): https://www.fool.com/earnings/call-transcripts/2026/08/31/crowdstrike-crwd-q2-2027-earnings-call-transcript/
- Q2 FY27 via Morningstar: https://www.morningstar.com/news/business-wire/20260826812507/crowdstrike-reports-second-quarter-fiscal-year-2027-financial-results
- Q1 FY27 release: https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-reports-first-quarter-fiscal-year-2027-financial
- FY26 8-K (3 Mar 2026): https://www.sec.gov/Archives/edgar/data/1535527/000153552726000007/crwd-20260303xex991.htm
- Q4 FY26 transcripts: https://www.fool.com/earnings/call-transcripts/2026/03/03/crowdstrike-crwd-q4-2026-earnings-transcript/ ; https://www.investing.com/news/transcripts/earnings-call-transcript-crowdstrike-holdings-surpasses-q4-2026-expectations-93CH-4539505
- Q3 FY26 release: https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-reports-third-quarter-fiscal-year-2026-financial/
- FY25 release: https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-reports-fourth-quarter-and-fiscal-year-2025
- Pricing: https://www.crowdstrike.com/en-us/pricing/
- Homepage: https://www.crowdstrike.com/en-us/
- Falcon Complete warranty: https://www.crowdstrike.com/en-us/legal/crowdstrike-falcon-complete-warranty/
- 2018 warranty release: https://www.crowdstrike.com/en-us/press-releases/crowdstrike-offers-1-million-breach-prevention-warranty-for-crowdstrike-falcon-endpoint-protection-complete/
- Gartner MQ 2026 release: https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-named-leader-2026-gartnerr-magic-quadrantm-endpoint
- Gartner MQ 2025 release: https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-named-leader-2025-gartnerr-magic-quadrantm-endpoint
- MITRE 2025: https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-achieves-100-detection-and-100-protection-most/ ; https://www.crowdstrike.com/en-us/blog/crowdstrike-achieves-100-percent-2025-mitre-attack-enterprise-evaluation/
- Fal.Con releases: https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-unveils-falcon-guardian-secure-ai-agents-where-they ; https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-unveils-next-evolution-agentic-soc ; https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-extends-agentic-soc-detect-and-stop-agent-insider ; https://www.crowdstrike.com/en-us/events/fal-con/las-vegas/news/ ; https://www.crowdstrike.com/en-us/events/fal-con/europe/news/
- Seraphic: https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-acquire-seraphic-turning-any-browser-secure
- M&A coverage: https://www.channele2e.com/news/crowdstrike-acquisition-strategy-with-seraphic-security-sgnl-signals-broader-platform-push ; https://en.globes.co.il/en/article-1001493338 ; https://www.securityweek.com/crowdstrike-to-acquire-adaptive-shield-in-reported-300-million-deal/
- Outage: https://blogs.microsoft.com/blog/2024/07/20/helping-our-customers-through-the-crowdstrike-outage/ ; https://briefing.com/story-stocks/archive/2025/6/4/crowdstrike-takes-a-hit-as-lingering-effects-of-customer-commitment-packages-weigh-on-outlook-(crwd) ; https://www.cnbc.com/2026/01/14/crowdstrike-defeats-shareholder-lawsuit-over-huge-software-outage.html ; https://thelawsuitwatch.org/data-privacy-tech/crowdstrike-outage-lawsuit ; https://viewfromthewing.com/delta-can-sue-crowdstrike-but-stranded-passengers-cant-now-theyre-asking-the-supreme-court-for-help/
- Partner programmes: https://businesswire.com/news/home/20220919005256/en/CrowdStrike-Accelerates-Partner-Business-Growth-with-New-CrowdStrike-Powered-Service-Provider-Program ; https://www.businesswire.com/news/home/20230912076957/en/CrowdStrike-Announces-Falcon-Complete-for-Service-Providers-Extending-Elite-Managed-Detection-and-Response-Services-to-Global-Partner-Network
- India: https://www.crowdstrike.com/en-us/press-releases/crowdstrike-accelerates-growth-in-india-launches-first-innovation-and-development-center-in-pune/ ; https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-significantly-invests-india-operations-continue ; https://ir.crowdstrike.com/news-releases/news-release-details/crowdstrike-appoints-kartik-shahani-vice-president-india-and/ ; https://www.crowdstrike.com/en-us/press-releases/crowdstrike-announces-new-regional-clouds-to-expand-secure-data-sovereignty/ ; https://www.webpronews.com/crowdstrikes-sovereign-cloud-push-unlocks-middle-east-and-india-growth/ ; https://www.thetechbag.com/crowdstrike/crowdstrike-falcon-prevent ; https://www.cybernx.com/crowdstrike-consulting-for-bfsi/ ; https://www.whalesbook.com/news/English/tech/CrowdStrikes-Big-India-Play-Partnering-IT-Giants-for-AI-Security-Surge/6930714465a9badb9b72409a ; https://builtin.com/job/distribution-manager-india-saarc/3672479
- Reviews / comparisons: https://www.g2.com/products/crowdstrike-falcon-endpoint-protection-platform/reviews_and_filters ; https://www.decryptiondigest.com/blog/best-edr-platforms-2026 ; https://vendorbenchmark.com/vendors/sentinelone-pricing

**Trend Micro / TrendAI**

- FY2025 release: https://newsroom.trendmicro.com/2026-02-18-Trend-Micro-Reports-Earnings-Results-for-Q4-2025-and-FY-2025
- Q1 2026: https://newsroom.trendmicro.com/2026-05-14-Trend-Micro-Reports-Earnings-Results-for-Q1-2026
- Q2 2026: https://newsroom.trendmicro.com/2026-08-13-Trend-Micro-Reports-Earnings-Results-for-Q2-2026
- Q3 2026 (PR Newswire): https://www.prnewswire.com/news-releases/trend-micro-reports-q3-2026-results-with-9-net-sales-growth-and-an-18-operating-margin-302938200.html
- Q3 2026 slides (Investing.com): https://in.investing.com/news/stock-market-news/trend-micro-q3-2026-slides-record-sales-platform-surge-margins-compress-93CH-5700712
- BigGo Q3: https://finance.biggo.com/quote/4704.T/earnings-call/JP_4704.T_2026-11-12
- Quartr Q2: https://quartr.com/events/trend-micro-incorporated-4704-q2-2026_FGsObMKh
- roic.ai Q4 transcript: https://www.roic.ai/quote/TMICY/transcripts/2025-year/4-quarter
- FY2025 Business Report: https://www.trendmicro.com/content/dam/trendmicro/global/en/about/investor-relations/shareholder-meetings/annual-report-fiscal-year-2025.pdf
- Buyout reports: https://www.thestar.com.my/tech/tech-news/2025/02/13/exclusive-buyout-firms-vie-for-cybersecurity-firm-trend-micro-sources-say ; https://dealstreetasia.com/stories/buyout-firms-vie-for-trend-micro-430322
- TrendAI rebrand: https://newsroom.trendmicro.com/2026-03-23-Trend-Micros-Enterprise-Business-is-now-TrendAI-TM ; https://www.trendmicro.com/en/about/newsroom/local-press-releases/au/2026/2026-03-24.html ; https://securitybrief.com.au/story/trend-micro-renames-enterprise-unit-trendai-globally
- Anthropic partnership: https://smbtech.au/news/trendai-partners-with-anthropic-to-embed-claude-models-across-its-cybersecurity-platform/
- TrendAI Flex: https://newsroom.trendmicro.com/2026-02-25-TrendAI-Flex-Delivers-Flexibility,-Scalability-and-Control-to-Streamline-Licensing ; https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-what-is-trendai-flex-faq ; https://www.trendmicro.com/en/business/products/one-platform/credits.html
- Credits / PAYG docs: https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-v1es-swp-credit-allo ; https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-for-msp-credit-calculation-v1es ; https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-payg-pricing-info
- Site: https://www.trendaisecurity.com/ ; https://www.trendaisecurity.com/en/platform/endpoint-security.html
- SMB / MSP: https://trendmicro.com/en_in/small-business/platform.html ; https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-for-msp-v1xsp-mar-2026-wn ; https://aws.amazon.com/smart-business/solutions/trend-vision-one-for-smbs
- Agentic SIEM: https://www.trendmicro.com/en/about/newsroom/local-press-releases/au/2025/2025-08-13.html
- Gartner MQ 2026: https://newsroom.trendmicro.com/2026-05-27-TrendAI-TM-is-recognized-as-a-Leader-in-the-2026-Gartner-R-Magic-Quadrant-TM-for-Endpoint-Protection-Platforms
- MITRE ER7: https://www.securityweek.com/mitre-posts-results-of-2025-attck-enterprise-evaluations/ ; https://www.trendmicro.com/en_us/research/25/l/cloud-automation-2025-mitre-attack-round-7.html
- vs CrowdStrike: https://trendmicro.com/en_gb/about/compare/trend-vs-crowdstrike.html
- Reviews: https://www.gartner.com/reviews/product/trend-vision-one-endpoint-security ; https://www.g2.com/products/trend-vision-one-endpoint-security/reviews ; https://www.g2.com/products/trend-vision-one-endpoint-security/pricing
- Partner program: https://www.trendmicro.com/en_za/partners/program.html ; https://www.trendmicro.com/en_in/partners/program.html
- India: https://apacnewsnetwork.com/2026/04/trendai-is-redefining-enterprise-security-for-the-ai-era-sharda-tickoo-country-manager-india-saarc-trendai/ ; https://success.trendmicro.com/en-US/solution/KA-0015959 ; https://success.trendmicro.com/en-US/solution/KA-0023460 ; https://cio.eletsonline.com/news/cloud-in-partners-with-trendai-to-enhance-data-protection-and-cybersecurity-across-hybrid-and-cloud-environments/75971/ ; https://www.trendmicro.com/en_in/business.html ; https://www.trendmicro.com/en/about/newsroom/local-press-releases/in/2025/2025-07-22.html ; https://timestech.in/trend-micro-elevates-sharda-tickoo-to-country-manager-for-india-saarc/

**Market, India and regulation**

- MarketsandMarkets endpoint: https://rss.globenewswire.com/news-release/2025/06/17/3100813/0/en/Endpoint-Security-Market-Surges-to-38-28-Billion-by-2030-Dominated-by-SentinelOne-US-Kaspersky-Russia-Microsoft-US-and-Trellix-US.html ; https://www.marketsandmarkets.com/PressReleases/endpoint-security.asp
- Research and Markets: https://www.researchandmarkets.com/reports/6227140/endpoint-security-market-size-industry
- DataM Intelligence: https://www.datamintelligence.com/endpoint-security-market
- XDR: https://marketsandmarkets.com/PressReleases/extended-detection-response.asp ; https://www.meticulousresearch.com/product/extended-detection-and-response-xdr-market-7225
- MDR: https://www.fortunebusinessinsights.com/managed-detection-and-response-markt-108618 ; https://www.psmarketresearch.com/market-analysis/managed-detection-response-market ; https://store.frost.com/managed-detection-and-response-global-2025-2028.html ; https://www.marketsandmarkets.com/ResearchInsight/managed-detection-and-response-market.asp
- Gartner spend: https://www.gartner.com/en/newsroom/press-releases/2025-07-29-gartner-forecasts-worldwide-end-user-spending-on-information-security-to-total-213-billion-us-dollars-in-2025 ; https://www.gartner.com/en/documents/7408930
- Gartner India: https://www.gartner.com/en/newsroom/press-releases/2026-03-09-gartner-forecasts-information-security-spending-in-india-to-total-3-billion-us-dollars-in-2026 ; https://www.gartner.com/en/newsroom/press-releases/2025-03-11-gartner-forecasts-spending-on-information-security-in-india-to-grow-16-percent-in-2025
- IDC via Microsoft: https://www.microsoft.com/en-us/security/blog/?p=141891
- IANS: https://www.iansresearch.com/resources/all-blogs/post/security-blog/2025/09/18/how-cisos-are-using-platforms-and-mssps-to-stretch-security-budgets
- Gartner MQ 2026 abstract: https://www.gartner.com/doc/7913209
- Gartner MDR guide summary: https://www.rapid7.com/blog/post/dr-2025-gartner-market-guide-for-mdr-takeaways/
- Microsoft Security Copilot in E5: https://www.microsoft.com/en-us/security/blog/2025/11/18/agents-built-into-your-workflow-get-security-copilot-with-microsoft-365-e5/
- M365 2026 pricing: https://www.microsoft.com/en-us/licensing/news/2026-m365-packaging-pricing-updates-faq
- SentinelOne credits: https://www.sentinelone.com/press/sentinelone-opens-purple-ai-agentic-investigation-to-all-customers-bringing-frontier-ai-directly-into-the-soc/
- AI SOC hype: https://www.helpnetsecurity.com/2026/09/09/prophet-security-evaluating-ai-soc-agents/
- ISC2: https://www.isc2.org/Insights/2025/12/ISC2-publishes-2025-cybersecurity-workforce-study ; https://www.isc2.org/Insights/2026/09/research-india-cybersecurity-workforce-reaches-a-turning-point-skills-ai
- N-able/Canalys: https://www.n-able.com/de/press/press-releases/n-ables-second-annual-msp-horizons-report-shows-significant-growth-opportunity-for-global-msps-with-cybersecurity-leading-the-way
- IMARC India endpoint: https://www.imarcgroup.com/india-endpoint-security-market
- MRFR India endpoint: https://marketresearchfuture.com/reports/india-endpoint-security-market-64156
- DSCI product landscape: https://www.dsci.in/files/content/press-release/2026/Press-Release_Indian-Cybersecurity-Product-Landscape-3.0-Dec-25.pdf
- MeitY / DoT procurement: https://www.stqc.gov.in/sites/default/files/Circural/OM.pdf ; https://dot.gov.in/sites/default/files/2021%2003%2016%20PMISec%20Security.pdf?download=1
- DPDP: https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf ; https://www.legal500.com/firms/237811-saga-legal/c-india/news-and-developments/the-privacy-timer-starts-now-analysing-the-dpdp-rules-and-its-18-month-countdown ; https://yourstory.com/2025/11/digital-personal-data-protection-dpdp-rules-2025-rollout-over-18-months ; https://www.india-briefing.com/news/dpdp-rules-2025-india-data-protection-law-compliance-40769.html ; https://chambers.com/articles/meity-plans-to-cut-short-dpdp-compliance-timeline-and-notify-cross-border-restrictions-for-sdfs
- CERT-In: https://www.internetsociety.org/resources/doc/2022/internet-impact-brief-india-cert-in-cybersecurity-directions-2022/ ; https://www.mondaq.com/india/new-technology/1665256/what-do-cert-ins-cyber-security-audit-policy-guidelines-2025-mean-for-your-business ; https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/jan/doc2026123764501.pdf
- SEBI CSCRF: https://www.taxmann.com/post/blog/sebi-extends-cscrf-deadline-for-regulated-entities ; https://www.ampcuscyber.com/blogs/understanding-sebi-cscrf/ ; https://www2.deloitte.com/content/dam/Deloitte/in/Documents/risk/in-ra-cscrf-for-sebi-regulated-entities-deloitte-india-20.09-noexp.pdf
- RBI: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13597 ; https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13592
- IRDAI: https://www.jsalaw.com/?p=48668 ; https://assets.kpmg.com/content/dam/kpmgsites/in/pdf/2025/05/irdai-mandates-incident-response-retainership.pdf.coredownload.inline.pdf
- Cisco readiness: https://newsroom.cisco.com/c/r/newsroom/en/us/a/y2025/m05/cybersecurity-readiness-index-2025.html
- Sophos India ransomware 2026: https://assets.sophos.com/X24WTUEQ/at/5zfz86r9m45f5hfxvgnw3z6r/sophos-state-of-ransomware-in-india-2026.pdf
- TTBS/CMR via Entrepreneur: https://india.entrepreneur.com/?p=100646
- EY India insurance: https://www.ey.com/en_in/insights/cybersecurity/cyber-insurance-in-india-from-breach-recovery-to-business-resilience

**Competitive landscape and benchmarks**

- K7: https://www.dtnext.in/news/business/chennai-based-k7-group-restructures-into-2-dedicated-businesses ; https://news.k7computing.com/index.php/news/press-releases/k7-computing-announces-strategic-repositioning-and-expansion-of-its-enterprise-security-business-at-its-annual-k7-odyssey-event/ ; https://varindia.com/news/channel-plays-an-integral-part-in--k7s-growth-trajectory
- eScan: https://av-test.org/en/news/av-test-award-2025-for-microworld/
- Microsoft Defender India: https://www.microsoft.com/en-in/security/business/endpoint-security/microsoft-defender-business-b
- Sophos: https://digitalterminal.in/interview/at-sophos-ai-is-not-an-add-on-it-is-embedded-across-the-security-lifecycle ; https://www.sophos.com/en-us/press/press-releases/sophos-named-a-leader-in-the-idc-marketscape-for-mdr-services-for-midmarket-2026 ; https://www.sophos.com/partner-news/powerful-refresh-of-the-sophos-endpoint-security-portfolio/ ; https://assets.sophos.com/X24WTUEQ/at/q4tsfr9rg7b78356qxrrgmrn/sophos-mdr-breach-protection-warranty-ds.pdf ; https://aws.amazon.com/marketplace/pp/prodview-hdmm235d2qsge ; https://www.crnasia.com/india/news/2026/ciso-led-advisory-services-will-become-partners-biggest-opportunity-in-next-12-18-months-sophos
- ESET: https://support.eset.com/en/kb6165 ; https://g2.com/products/eset-managed-detection-and-response/pricing
- Kaspersky: https://cxotoday.com/media-coverage/kaspersky-india-records-strong-2025-growth-with-b2b-sales-growing-31/ ; https://www.outlookbusiness.com/corporate/kaspersky-to-double-down-on-india-investments-mulls-regional-hub-status ; https://www.crnasia.com/india/news/2026/act-enterprise-brings-kaspersky-security-into-business-connectivity-offering
- Bitdefender: https://www.bitdefender.com/business/products/gravityzone-premium-security.html
- SentinelOne: https://www.sentinelone.com/de/pricing/ ; https://www.sentinelone.com/de/legal/ransomware-warranty/ ; https://www.sec.gov/Archives/edgar/data/1583708/000158370826000014/sentineloneq426exhibit991.htm
- Palo Alto QuickStart: https://www.paloaltonetworks.com/resources/datasheets/quickstart-services-for-cortex-xdr-pro-per-gb
- Huntress: https://www.huntress.com/press-release/huntress-surpasses-250-million-in-arr ; https://sacra.com/c/huntress/
- Coro: https://coro.net/pricing
- PeerSpot mindshare: https://www.peerspot.com/products/seqrite-endpoint-security-cloud-reviews
- CloudSEK: https://americanbazaaronline.com/2026/01/14/cloudsek-secures-10-m-investment-connecticut-473216/
