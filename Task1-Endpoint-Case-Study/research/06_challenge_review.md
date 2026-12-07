# Challenge review: gap audit G1–G7, the report's white space, and both problem statements

*Gap-challenger review, 27 Nov 2026. Reviewed: `research/05_endpoint_gap_audit.md` (all of it), `reports/Endpoint security competitive deep dive.md` (visual summary lines 9–153, synthesis and white space lines 370–490), and the two candidate problem statements. Evidence: the research notes plus 9 targeted web checks (listed at the end). Nothing outside this file was edited.*

**Key:** ✅ has it / holds · 🟡 partly / weak · 🔴 doesn't have it / wrong · ❔ unknown (says what would settle it)

---

## 1. Verdict in 3 lines

1. **The revised statement fails the symmetry test you set yourself.** Microsoft Defender already gives Indian buyers an INR price (₹250/user/month), a 30-day trial, **India-hosted data (Central and South India, since Aug 2024) and 180-day retention by default**. That covers the CERT-In 180-day-in-India log rule. So "none makes it affordable in rupees or provable to an Indian auditor" is wrong.
2. **The original statement's see/try/price diagnosis holds** (Seqrite is 🔴 on all three while Microsoft is ✅ and CrowdStrike mostly ✅). But "we already own … the compliance story" is unproven: we can't show where Seqrite's cloud data lives or how long it's kept.
3. **What's still unclaimed is narrower:** an *auditor-ready output* (CERT-In 6-hour incident report, DPDP safeguard evidence, 1-year retention) plus a *priced managed rung* for firms with no SOC. No vendor shows it. Seqrite doesn't have it either, so it's an opportunity to build, not an asset we already hold. The recommended statement (§6) puts Microsoft at the centre as the price and proof anchor.

---

## 2. Visual summary

**2a · How each item reclassifies after the symmetry test** (Indian buyer view, all four vendors)

```mermaid
flowchart LR
  subgraph CG["COMPETITIVE GAP<br/>(at least one rival has it in India)"]
    g3["G3 · Price + self-serve<br/>MS INR ✅ · CS USD 🟡"]:::gap
    g7["G7 · Outside-in story<br/>MS en-in ✅ · CS ✅"]:::gap
    gtry["Try: no-card or self-serve trial<br/>CS ✅ · MS ✅ (card)"]:::gap
    ghost["Hosting + retention DISCLOSED<br/>MS India + 180 days ✅"]:::gap
    g5["G5 · Third-party proof<br/>all three ✅"]:::gap
    g6["G6 · MSP / monthly billing<br/>Trend ✅ · MS CSP ✅"]:::gap
    g1["G1 · Ladder = licence switch<br/>CS ✅ · MS ✅ · Seqrite cloud ✅, on-prem 🔴"]:::gap
  end
  subgraph WS["WHITE SPACE<br/>(nobody shows it)"]
    w1["CERT-In 6-hour report<br/>as a product output"]:::part
    w2["DPDP safeguard evidence map<br/>+ 1-year retention by default"]:::part
    w3["MDR priced in INR<br/>for 50–1,000 seats, no SOC"]:::part
  end
  subgraph TS["TABLE STAKES<br/>(everyone, or MS gives it away)"]
    t1["INR per-seat price<br/>(MS has it)"]:::ok
    t2["EDR in the entry bundle<br/>(MS Defender for Business)"]:::ok
    t3["AI / GenAI analyst"]:::ok
  end
  subgraph TD["TRUE DIFFERENTIATOR<br/>(Seqrite has, others don't)"]
    d1["Make in India / MeitY<br/>Indian-IP preference"]:::ok
    d2["On-prem / air-gapped<br/>(vs CS and MS, not Trend)"]:::ok
    d3["India threat telemetry depth<br/>(claimed, not turned into a feature)"]:::part
  end
  classDef gap fill:#FDE8E8,stroke:#DA343A
  classDef ok fill:#EAF6EA,stroke:#3A8A3A
  classDef part fill:#FFF4E0,stroke:#C58A00
  classDef red fill:#DA343A,color:#fff
```

**2b · Problem statement → evidence → recommendation** (red = weak link)

```mermaid
flowchart LR
  PS["Problem: Indian 50–1,000-seat firm,<br/>no SOC, renews EPP on discount,<br/>no EDR/XDR/MDR attach"]:::part
  E1["Seqrite can't be seen,<br/>tried or priced<br/>(first-party, strong)"]:::ok
  E2["MS shows INR price, trial,<br/>India hosting, 180 days<br/>(MS Learn, strong)"]:::ok
  E3["'We already own the<br/>compliance story'<br/>hosting + retention ❔"]:::red
  E4["Low attach causes −4% YoY<br/>no attach data; lumpy govt orders,<br/>credit tightening also fit"]:::red
  E5["Buyer values audit evidence<br/>(regulation exists; no buyer<br/>interviews)"]:::part
  R1["Publish INR price + one trial<br/>(90 days)"]:::ok
  R2["Publish hosting + retention page<br/>(only if true)"]:::part
  R3["Compliance Evidence Pack<br/>CERT-In report, DPDP map"]:::part
  R4["Priced MDR rung"]:::part
  R5["Self-serve store ≤50 seats<br/>channel conflict with 35,000 partners"]:::red
  PS --> E1 & E2 & E3 & E4 & E5
  E1 --> R1
  E2 --> R1
  E3 --> R2 --> R3
  E5 --> R3
  E4 --> R4
  E1 --> R5
  classDef gap fill:#FDE8E8,stroke:#DA343A
  classDef ok fill:#EAF6EA,stroke:#3A8A3A
  classDef part fill:#FFF4E0,stroke:#C58A00
  classDef red fill:#DA343A,color:#fff
```

---

## 3. Symmetry matrix (L2)

### 3a · The see / try / price / prove check, corrected

| Cell | Author's verdict | Corrected | Evidence |
|---|---|---|---|
| **Microsoft · prove** | ❔ not checked | **🟡+ (hosting ✅, 180-day retention ✅, CERT-In report ❔, DPDP 1-year 🔴 by default)** | MS Learn, "Defender for Endpoint data storage and privacy" (updated May 2026): data centres include **India**; "Data … is retained for 180 days"; the page explicitly covers **Defender for Business**. Advanced hunting only reaches back 30 days. India regions are Central and South India, live since Aug 2024 ([MS Learn](https://learn.microsoft.com/en-us/defender-endpoint/data-storage-privacy); [Tech Community, Aug 2024](https://techcommunity.microsoft.com/t5/microsoft-defender-xdr-blog/host-microsoft-defender-data-locally-in-india/ba-p/4215053)). A Purview "DPDP assessment template" is claimed by third parties only: ❔ |
| Microsoft · see / try / price | ✅ / ✅ card / ✅ | ✅ / ✅ / ✅ **but only up to 300 users** | Defender for Business "covers up to 300 users" (`research_notes/.../competitive_landscape_benchmarks.md:29`). For 300–1,000 seats the anchor is MDE P1/P2 or E3/E5, a different price. The audit and report apply ₹250 across the whole 50–1,000 band |
| **CrowdStrike · try** | ✅ globally, India ❔ | **✅ globally, India 🟡 (not blocked, not localised)** | The trial FAQ names no country limits, only "Falcon Go … maximum of 100 devices". The store terms exclude only embargoed countries ([FAQ](https://www.crowdstrike.com/en-us/free-trial-guide/faq/); [Store terms](https://www.crowdstrike.com/en-us/legal/store-terms-of-use/)). The trial page says it is "not intended for consultants, partners, MSSP", but **India buys through partners**, so the trial misses the main Indian buying route. Only actually signing up from India would settle it |
| CrowdStrike · price | 🟡 USD | 🟡 USD; India checkout ❔ | No INR, no India locale, no published country list for the store (search, 27 Nov) |
| CrowdStrike · prove | 🔴 | 🔴 holds | Jan 2026 release calls the India cloud "planned"; no GA found ([CRWD PR](https://www.crowdstrike.com/en-us/press-releases/crowdstrike-announces-new-regional-clouds-to-expand-secure-data-sovereignty/)). Resellers say Indian data is processed outside India (`crowdstrike.md:177`) |
| Trend · price | 🔴 quote + credits | 🔴 first-party; reseller street price about ₹950–2,000/device/yr | Cloudfy partner page (₹1,500–2,000 Advanced, "Trend doesn't sell directly to Indian businesses"); IndiaMART about ₹950 ([Cloudfy](https://cloudfysystems.com/blog/trend-micro-pricing-india-2026)). Secondary sources |
| Trend · prove | 🟡 | 🟡 holds; retention not checked | Mumbai on AWS since 18 Jun 2026 (`trend_micro.md:220`) |
| **Seqrite · try** | 🔴 | **🔴 on seqrite.com, 🟡 elsewhere** | An AWS Marketplace listing for **Seqrite EPP Cloud** (seller Quick Heal Technologies America) offers a free trial, length not stated ([AWS](https://aws.amazon.com/marketplace/pp/prodview-7nesywndkqr7o)) |
| **Seqrite · price** | 🔴 | **🔴 in India, but a public USD price exists** | The same AWS listing shows **EPP Cloud Premium $24.99 per 12 months** (about ₹2,100; unit not stated, add-ons "≤ EPP endpoints", so most likely per endpoint), DLP $9.99, Sandbox $0.25. Add NOVA Lite ₹15,000 on quickheal.co.in. "No public price anywhere" is wrong; "no public INR endpoint price for Indian buyers" holds |
| **Seqrite · prove** | ❔ | ❔ / leaning 🔴 | No hosting or retention statement on seqrite.com, llms.txt or datasheets (search, 27 Nov). The AWS listing says "Deployed on AWS: No". The console purges alerts after 7–15 days ([docs](https://docs.seqrite.com/?p=26857)) |

**Bottom line:** see/try/price are **competitive gaps** (Microsoft and CrowdStrike do them). Disclosed India hosting plus 180-day retention is a **competitive gap against Microsoft**. Only the *auditor-ready output* and *priced MDR* are white space.

### 3b · Gaps G1–G7 and the report's white space

| Item | Seqrite | CrowdStrike | Trend | Microsoft | Reclassified as | Evidence |
|---|---|---|---|---|---|---|
| G1 Ladder as licence switch | Cloud ✅ / on-prem 🔴 | ✅ one sensor | 🟡 WF → Vision One console move | ✅ DfB → MDE P2 / Defender XDR (licence) | **Competitive gap, on-prem only.** Cloud already matches | audit §2; `crowdstrike.md:83`; `trend_micro.md` ladder |
| G2 Compliance as output | ❔ hosting, 🔴 output | 🔴 | 🟡 hosting / 🔴 output | 🟡+ hosting + 180 d / 🔴 CERT-In report found | **Split:** disclosure = competitive gap (vs MS); evidence output = white space | §3a |
| G3 Price + self-serve | 🔴 (🟡 AWS USD) | 🟡 USD store | 🔴 | ✅ INR, checkout | **Competitive gap** | `competitive_landscape_benchmarks.md:29` |
| G4 Managed for no-SOC | 🟡 MDR exists, no SLA/price | ✅ Complete (sales-led) | ✅ Managed XDR via channel | ❔ Defender Experts for Business not checked | **Packaging = competitive gap; INR-priced SMB MDR = white space (❔ MS)** | audit §3 |
| G5 Proof | 🔴 | ✅ | ✅ | ✅ | **Competitive gap, but low buyer weight in govt** (the DoT circular removed Gartner conditions) | report lines 400–405; `market_india_regulation.md:161` |
| G6 MSP / monthly billing | 🔴 | ✅ | ✅ 420+ MSPs | ✅ CSP monthly (general knowledge, not checked this session) | **Competitive gap** | `trend_micro.md:32` |
| G7 Inside-out story | 🔴 | ✅ | 🟡 UK content | ✅ en-in page | **Competitive gap** | audit §8 |
| WS-1 Published INR ladder EPP→MDR | 🔴 | 🔴 USD | 🔴 | 🟡 INR up to EDR; MDR ❔ | **Half white space:** INR is table stakes through EDR; only the managed rung is open | — |
| WS-2 India-hosted telemetry, 180 d / 1 yr | ❔ | 🔴 | 🟡 | ✅ 180 d / 🔴 1 yr | **180 d = table stakes (MS); 1-year default = white space** | §3a |
| WS-3 Compliance evidence output | 🔴/❔ | 🔴 | 🔴 | 🔴/❔ (Purview DPDP template unverified) | **White space** | search, 27 Nov |
| WS-4 MDR priced for no-SOC | 🔴 | 🟡 USD, sales-led | 🟡 quote | ❔ | **White space (pending MS check)** | — |
| "INR pricing" as differentiator (audit §1 quadrant) | 🔴 | 🔴 | 🔴 | ✅ | **Not a differentiator:** MS has it | — |
| On-prem / air-gapped | ✅ | 🔴 | ✅ | 🔴 | **Differentiator vs CS and MS only** | `trend_micro.md:92` |
| Make in India / MeitY | ✅ (not on product pages) | 🔴 | 🔴 | 🔴 | **True differentiator** (shared with K7, eScan); under-claimed | audit §6 |
| India threat telemetry | 🟡 reports, no feature | ❔ | ❔ | ❔ | **Unproven differentiator** | audit §1 |
| On-ground support | ❔ | ❔ | ❔ | ❔ | **Unproven claim, don't lead with it** | audit §1 |

---

## 4. Findings by lens

| Lens | Question | What I found | Evidence | Verdict | Impact |
|---|---|---|---|---|---|
| L1 | Was Microsoft checked as hard as CS/Trend? | No. The "prove" cell was left ❔, and the white space says MS is "not compliance-mapped for India", without checking. MS documents India hosting and 180 days | MS Learn (above); report line 427 | 🔴 | **High** |
| L1 | Single-source numbers? | "12% monitor continuously / 40% understaffed" (audit G4) has no URL; the report itself drops it. Trend India prices come from one partner page | report line 339; audit line 66 | 🔴 | Med |
| L1 | Was every Seqrite sales surface checked? | AWS Marketplace was missed: a public USD price and a free trial exist | AWS listing | 🟡 | Med |
| L3 | "Flexible cloud + on-prem" | Holds as two stacks; on-prem doesn't reach XDR without the Connector | audit §1 | 🟡 | Med |
| L3 | "We already have the pieces for price and prove" | Price: yes (USD price on AWS, store engine, NOVA). Prove: controls yes; hosting, retention and CERT-In output not shown. Console purge 7–15 days | §3a | 🟡 / ❔ | **High** |
| L3 | "1,000+ experts" | Contradicted by our own AR (956 staff) | audit §1 | 🔴 holds as a finding | Med |
| L5 | Who is the buyer, and how do they buy? | Mostly through partners and tenders. The CS trial "is not intended for partners", so CS self-serve barely reaches the Indian partner route; Microsoft reaches it through CSP and M365. **The real see/try/price contest is against Microsoft and the partner quote, not CrowdStrike** | CS trial page; `competitive_landscape_benchmarks.md:74` | 🟡 | **High** |
| L5 | Does the buyer value audit evidence? | Regulation creates the need (CERT-In 2022, DPDP May 2027). EY says insurers require EDR. No buyer interview or lost-deal data | `market_india_regulation.md:110, 206` | 🟡 assumption | High |
| L5 | Does ₹250 apply to the whole ICP? | Only ≤300 users. 300–1,000 seats is MDE/E5 territory (bundled "free" in E5) | notes line 29 | 🟡 | Med |
| L6 | Does low attach explain enterprise −4% YoY? | Not shown. Alternatives with evidence: lumpy govt orders (₹64 Cr order in FY26 base), channel credit tightening, hardware inflation pulling partners away, order book up (₹57 Cr) and deferred revenue up. No attach rate is disclosed | `quickheal_corporate_gtm.md:33, 50, 75, 76` | **Weak** | **High** |
| L6 | Does discounting at renewal happen? | Plausible (reseller prices range ₹500–7,200) but no renewal-price data | audit §4 | 🟡 | Med |
| L8 | Public INR prices + store ≤50 seats | Sets a price floor that partners quoting ₹500–7,200 will resist; needs partner attribution and deal registration. The cheapest step (one "from" price on the Quick Heal store) has a precedent: the AWS USD list | audit G3; AWS | 🟡 | High |
| L8 | Compliance Evidence Pack | Report templates over existing XDR data: months, PM + 2–4 engineers (estimate). **If cloud isn't India-hosted, it becomes a capex hosting project**, a different order of magnitude | — | ❔ depends on Q1 | High |
| L8 | Priced MDR-lite | Needs analyst capacity while employee cost fell ₹17 Cr YoY; SIA must cut cost per tenant first | `quickheal_corporate_gtm.md:33` | 🟡 | Med |
| L8 | MITRE, review drive | MITRE conflicts with the "not Gartner-driven" SMB strategy; a review drive is cheap and fits | report line 479 | 🟡 / ✅ | Low |
| Scope | Drift? | ZTNA/DP/MDM kept to a plug-in check ✅. NOVA/DPDP-privacy bundling (report white space) drifts into data privacy; keep to "evidence from endpoint controls" | report line 446 | 🟡 | Low |

---

## 5. Contradictions (L4)

| # | Claim A | Claim B | Fix |
|---|---|---|---|
| 1 | Report white space: "None of the global platforms sells a priced, India-hosted … package in rupees"; "Microsoft is … not compliance-mapped for India" (report lines 5, 427) | MS Learn: Defender (incl. Defender for Business) hosted in India, 180-day retention; ₹250 INR | Reword to "no one sells audit-ready evidence plus managed response in INR" |
| 2 | Audit G4: "Only 12% of Indian SMEs monitor continuously, and 40% … understaffed" (audit line 66) | Report: these stats "have no URL … and are omitted" (report line 339) | Replace with TTBS/CMR "more than six in ten … limited or no continuous oversight" |
| 3 | Audit: "9 separate gated 'Try Now' forms" (lines 21, 65, 308, 326) | Notes: "only eight … have a 'Try Now'"; report table "8 products" (`seqrite_products_positioning.md:11`; report line 391) | Say "8 trial forms + 1 demo form", or just "8" |
| 4 | Audit G3 fix: self-serve "up to about 50 seats" (line 496) | Report: self-serve "up to 100 devices" (report line 459) | Pick one (100 matches Falcon Go's cap) |
| 5 | Audit/report: "Every tier says 'Enquire'", "no public price" | AWS Marketplace: EPP Cloud Premium $24.99/12 months, public, with a trial | "No public INR endpoint price for Indian buyers; a USD list exists on AWS" |
| 6 | Audit §1 quadrant puts "INR pricing" at high differentiation (line 100) | Microsoft publishes INR | Move it to table stakes; per-*device* INR for mixed or shared devices is the possible angle |
| 7 | Audit §6 diagram: "CrowdStrike and Trend don't offer this in India" (line 350) | Leaves out Microsoft, the stated India anchor | Add MS: hosting ✅, 180 d ✅, CERT-In output not found |
| 8 | Gartner Peer Insights ratings: "about 12" (audit) | "~14" (report line 402, 476) | Use one figure with a date |
| 9 | ₹250 Defender anchor across "50–1,000 seats" | Defender for Business caps at 300 users (notes line 29) | Split the anchor: ≤300 DfB; 300–1,000 MDE P1/P2 or E5 |
| 10 | Enterprise FY26 growth +22.4% (notes line 152) | +22.5% (report line 159) | Minor; align |

---

## 6. Problem statement scorecard (L7)

| Test | Original | Revised | **A (recommended)** | B | C |
|---|---|---|---|---|---|
| 1 Specific | ✅ | 🟡 no buyer, no moment | ✅ | ✅ | 🟡 |
| 2 Evidenced | 🟡 "own the compliance story" ❔ | 🔴 "none … rupees / provable" false | ✅ (hosting kept conditional) | 🟡 M365 share unknown | ✅ |
| 3 Symmetric | 🟡 passes for see/try/price vs MS/CS; "prove" untested | 🔴 fails on Microsoft | ✅ | ✅ | ✅ |
| 4 Product-solvable | ✅ | ✅ | ✅ | ✅ | 🟡 |
| 5 Measurable | ✅ attach, renewal price | 🟡 | ✅ | ✅ | ✅ |
| 6 Not a solution in disguise | ✅ | ✅ | ✅ | ✅ | ✅ |
| 7 Survives steelman | 🟡 | 🔴 | 🟡+ | 🟡 | 🟡 |

**Steelman against A:** "Microsoft is cheaper, already paid for, India-hosted and keeps 180 days, so for a M365 firm Seqrite can't win and the evidence pack won't change that." **Judgement:** partly true for M365 Business Premium firms of ≤300 users. A survives by not claiming Seqrite wins on price or hosting. It claims (i) Seqrite currently loses by default because it shows nothing, and (ii) the audit-ready output and priced managed rung are still unclaimed by anyone, Microsoft included. Whether the M365 base can be won at all is human question 3.

**A · recommended**
> *When an Indian firm of 50–1,000 seats with no SOC renews endpoint protection, Microsoft Defender can show it a rupee price, a 30-day trial, India-hosted data and 180-day retention. Seqrite can show none of these, so the renewal is settled on discount and EDR, XDR and MDR are not attached. No vendor yet gives this buyer what an auditor actually asks for (a CERT-In 6-hour incident report, DPDP safeguard evidence, one-year logs) or a priced managed rung. That is the space Seqrite can claim, once it can prove where its data lives and how long it keeps it.*

Metrics: % of renewals adding Detect or higher (EDR/XDR/MDR attach); renewal price realisation vs list; trial → paid %; win rate vs Defender in tracked deals.

**B · if the M365 split matters (pending human Q3)**
> *Indian firms with 50–1,000 seats that do not run M365 Business Premium (shared PCs, on-prem servers, government and co-operative BFSI) have no rupee-priced, India-hosted path from antivirus to managed detection. Seqrite has the stack but sells it only through a quote, so these buyers renew basic EPP on price.*

**C · minimal and safest for today's deck**
> *Seqrite loses the see-try-price contest to Microsoft Defender in Indian renewals, and has not yet turned its compliance controls into evidence an auditor can use. So it competes on discount and fails to attach EDR/XDR/MDR.*

---

## 7. Hardest interview questions (L9)

| # | Director's question | Answer from evidence |
|---|---|---|
| 1 | "Microsoft hosts in India and keeps 180 days. What exactly is our 'prove' advantage?" | Not hosting (MS has it). The advantage is CERT-In and DPDP *output*, 1-year retention, on-prem for air-gapped sites, and Make in India eligibility. Hosting is only ours if we publish it (needs the author) |
| 2 | "Where is our cloud hosted?" | Not public; AWS listing says "not deployed on AWS". **Needs the author / internal** |
| 3 | "How do you know low attach caused −4%?" | I don't; causality is weak. Govt order lumpiness and credit tightening fit too. Ask for attach and renewal data |
| 4 | "Public prices will upset 35,000 partners." | Start with "from" prices and partner-attributed checkout. We already publish $24.99 on AWS, so the precedent exists |
| 5 | "CrowdStrike isn't our competitor in SMB. Why benchmark it?" | Agreed. It sets the standard of a visible ladder. The deal-level rivals are Microsoft, Trend and K7 (`quickheal_corporate_gtm.md:82`) |
| 6 | "Who builds the Evidence Pack and how long?" | Reports over existing XDR data: a quarter for v1 if hosting and retention are already compliant; much longer if not. Estimate, not sourced |
| 7 | "Why would a 100-seat firm pay for MDR?" | CERT-In 6-hour reporting, insurers requiring EDR (EY India), 6 in 10 SMEs without continuous oversight (TTBS/CMR). No willingness-to-pay data: needs interviews |
| 8 | "Does this fit 'commercial execution', or is it a new build?" | Mostly packaging (price, trial, story, report templates) on the existing stack. The MDR-lite and hosting items are the real builds |

---

## 8. Questions only a human can answer

1. **Where are EPP Cloud / EDR / XDR tenants hosted, and what's the default telemetry retention?** It decides whether "prove" is a strength to publish (statement A, short build) or a gap behind Microsoft (hosting capex; drop "prove" from the pitch).
2. **What are the EPP → EDR/XDR/MDR attach rate and the renewal discount trend?** Without them the causal link to −4% stays weak. If attach is fine, the problem moves to new-logo acquisition.
3. **What share of our enterprise base runs M365 Business Premium or E3/E5, and how many lost renewals went to Defender?** High share → statement A with a "Defender + Seqrite" story. Low share → statement B (the non-M365 segment).
4. **Is the AWS Marketplace $24.99 EPP Cloud Premium an approved list price (per endpoint?), and would leadership allow a public INR "from" price?** If yes, G3 is a 30-day fix. If no, self-serve recommendations should be cut back to the partner quote.
5. **Does XDR or MDR already export anything in CERT-In format?** If yes, the white space is a marketing task. If no, it's a product build.

---

## 9. Corrections to make (not applied)

| Doc / location | Current | Change to |
|---|---|---|
| Problem statement (audit line 72, deck slide 7) | Original or revised | Statement A (§6) |
| Report line 5 (opening) | "None of the global platforms sells a priced, India-hosted, compliance-mapped … package in rupees" | "None sells audit-ready compliance evidence and managed response, priced in rupees. Microsoft already offers INR pricing, India hosting and 180-day retention for EPP+EDR" |
| Report line 427 (white space) | "Microsoft is cheap but per-user, cloud-only and not compliance-mapped for India" | "Microsoft is cheap (₹250/user, ≤300 users), India-hosted with 180-day retention, but cloud-only, with no CERT-In report output found and 30-day hunting lookback" |
| Report white-space list items 1–2 (lines 425–426) | INR ladder and India-hosted 180-day telemetry as unclaimed | Mark INR through EDR and 180-day India hosting as **table stakes (Microsoft)**; keep the managed rung, 1-year retention and evidence output as white space |
| Report pricing table (line 391) | Seqrite public price "None for enterprise" | "None in INR; EPP Cloud Premium $24.99/yr on AWS Marketplace (Quick Heal America)" |
| Report synthesis/visual 5 | Microsoft at [0.55, 0.75] | Fine; add a note "India-hosted since Aug 2024" in the India presence table (new Microsoft column) |
| Audit G2 (line 64) | "the one differentiator CrowdStrike … and Trend … can't easily copy" | "…CrowdStrike and Trend can't easily copy; Microsoft already matches hosting and 180 days, so our edge must be the evidence output, 1-year retention and on-prem" |
| Audit G3 (line 65) | "Every tier says 'Enquire'" | Add "except a USD list on AWS Marketplace"; split the Defender anchor at 300 users |
| Audit G4 (line 66) | "Only 12% … 40% …" | TTBS/CMR "more than six in ten SMEs … limited or no continuous oversight" (Entrepreneur India) |
| Audit lines 21, 65, 308, 326 | "9 gated forms" | "8 trial forms" |
| Audit line 496 vs report line 459 | ≤50 seats vs ≤100 devices | Align on one cap |
| Audit §1 quadrant (line 100) | "INR pricing not claimed" high on differentiation | Move to table stakes (vs MS) |
| Audit §6 diagram (line 350) | "CrowdStrike and Trend don't offer this in India" | "No vendor, Microsoft included, offers a CERT-In / DPDP evidence output" |
| Audit §6 competitor contrast (line 372) | CS + TM only | Add a Microsoft line with the MS Learn citation |
| Audit / report review counts | 12 vs ~14 | One figure, dated |
| The author's see/try/price/prove grid | MS prove ❔; CS try ✅; Seqrite try/price 🔴 | MS prove 🟡+; CS try 🟡 in India (not blocked, not localised, not meant for partners); Seqrite try/price 🔴 in India, 🟡 via AWS USD |

---

## Web checks run (27 Nov 2026)
1. MS Learn, Defender for Endpoint data storage and privacy: https://learn.microsoft.com/en-us/defender-endpoint/data-storage-privacy
2. Microsoft Tech Community, "Host Microsoft Defender data locally in India" (Aug 2024): https://techcommunity.microsoft.com/t5/microsoft-defender-xdr-blog/host-microsoft-defender-data-locally-in-india/ba-p/4215053
3. Purview DPDP template search: only third-party claims (e.g., https://ogma.in/solutions/microsoft-purview-dpdp-compliance-india) → ❔
4. CrowdStrike trial FAQ: https://www.crowdstrike.com/en-us/free-trial-guide/faq/
5. CrowdStrike store terms: https://www.crowdstrike.com/en-us/legal/store-terms-of-use/
6. CrowdStrike regional clouds release (India "planned"): https://www.crowdstrike.com/en-us/press-releases/crowdstrike-announces-new-regional-clouds-to-expand-secure-data-sovereignty/
7. Seqrite hosting search plus https://www.seqrite.com/llms.txt: no hosting statement
8. AWS Marketplace, Seqrite EPP Cloud: https://aws.amazon.com/marketplace/pp/prodview-7nesywndkqr7o
9. Trend India pricing (partner page): https://cloudfysystems.com/blog/trend-micro-pricing-india-2026
