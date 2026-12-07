# Deck challenge review: Seqrite endpoint case study (13 slides + script)

*Gap-challenger review, 27 Nov 2026. Reviewed: `presentation/seqrite-deck/index.html` (on-screen text and every `data-note`) and `presentation/03_What_to_Say.md`. Evidence: the report, research notes, `research/05` and `research/06`, plus 4 web checks (listed at the end). Comparison set: CrowdStrike and Trend Micro only. The deck was not edited.*

**Key:** ✅ holds · 🟡 weak / needs a qualifier · 🔴 wrong · ❔ unknown

---

## 1. Verdict in 3 lines
1. **The story holds, but one symmetry claim is wrong.** Trend already hosts Vision One in Mumbai (Trend KB KA-0015959; `trend_micro.md:220`). So "India-hosted data: neither competitor offers it" (slide 6) and "Open ground" for hosting (slide 7) both fail the deck's own test.
2. **Two cells are scored unfairly against us.** Seqrite MDR exists and is sales-led, and so is Falcon Complete. The CEO quote on slide 2 joins two separate sentences. Three stats on slide 2 need dates or qualifiers ($2.29B is a Q2 figure; 52% leaves out Falcon Go customers; +15.1% is a forecast).
3. **Everything else checks out**, including the Zscaler deal (SEC Form 425, 23 Nov 2026), 956 staff, 8 trial forms, the server spec and the list prices. The script is about 1,560 words, which is roughly 11 minutes with clicks. That is about 1 minute over the target.

---

## 2. Visual summary

**2a · Slide 7 and slide 6 items, reclassified (Indian buyer; CrowdStrike and Trend only)**
```mermaid
flowchart LR
  subgraph CG["COMPETITIVE GAP<br/>(a rival has it in India)"]
    s1["See: named ladder<br/>CS ✅ · TM 🟡"]:::gap
    s2["Try: stated trial promise<br/>CS 🟡 · TM 🟡"]:::gap
    s3["Managed: packaged tier<br/>CS ✅ warranty · TM ✅ Co-Managed<br/>Seqrite MDR exists, unpackaged"]:::gap
    s4["India hosting<br/>TM ✅ Mumbai (Vision One)<br/>CS 🔴 · Seqrite ❔"]:::red
  end
  subgraph WS["WHITE SPACE<br/>(nobody shows it)"]
    w1["Public INR endpoint price<br/>CS USD · TM quote"]:::part
    w2["Auditor-ready output<br/>CERT-In 6 h, DPDP map, 1-yr logs"]:::part
  end
  subgraph TD["TRUE DIFFERENTIATOR<br/>(claimable today)"]
    d1["India threat lab depth<br/>(real, under-used)"]:::ok
  end
  classDef gap fill:#FDE8E8,stroke:#DA343A
  classDef ok fill:#EAF6EA,stroke:#3A8A3A
  classDef part fill:#FFF4E0,stroke:#C58A00
  classDef red fill:#DA343A,color:#fff
```
Red = the deck currently shows this as "Open ground". It isn't.

**2b · Problem → evidence → recommendation (red = weak link)**
```mermaid
flowchart LR
  PS["Slide 8: rivals win first look;<br/>neither gives INR price or<br/>auditor proof"]:::part
  E1["See / try / managed behind both<br/>(first-party, strong)"]:::ok
  E2["No INR price from either<br/>(strong)"]:::ok
  E3["'Proof' includes hosting<br/>Trend hosts in Mumbai"]:::red
  E4["Ladder friction causes −4%<br/>no attach data"]:::red
  E5["Buyer values audit evidence<br/>(regulation yes, interviews no)"]:::part
  R1["Name + ladder + trial<br/>(packaging)"]:::ok
  R2["INR from-prices<br/>(partner conflict)"]:::part
  R3["Evidence Pack<br/>'the one real build'"]:::part
  R4["Seqrite Managed via<br/>35,000 partners"]:::red
  PS --> E1 & E2 & E3 & E4 & E5
  E1 --> R1
  E2 --> R2
  E3 --> R3
  E5 --> R3
  E4 --> R4
  classDef gap fill:#FDE8E8,stroke:#DA343A
  classDef ok fill:#EAF6EA,stroke:#3A8A3A
  classDef part fill:#FFF4E0,stroke:#C58A00
  classDef red fill:#DA343A,color:#fff
```

---

## 3. Symmetry matrix (slide 7 rows + slide 6 "missing" claims)

| Item | CrowdStrike | Trend Micro | Seqrite | Deck verdict | Corrected | Evidence |
|---|---|---|---|---|---|---|
| See | ✅ | 🟡 (India URLs serve UK pages; I re-checked `/en_in/business` and `/en_in/small-business` today) | 🔴 | Behind both | ✅ holds | WebFetch 27 Nov; `trend_micro.md:224` |
| Try | 🟡 15 d, no card, no India site | 🟡 30-day trial (UK page) | 🔴 on seqrite.com (AWS listing has a trial) | Behind both | ✅ holds | `crowdstrike.md:90`; `trend_micro.md:118`; `06:96` |
| Managed | ✅ Complete + warranty (but **contact sales**) | ✅ Managed / Co-Managed XDR (MSP) | **🟡 MDR exists**: no tier, SLA, price or warranty. Deck shows ✗ | Behind both | Verdict holds; **Seqrite cell should be ~, not ✗** | report:237; `seqrite_products_positioning.md:66-69`; audit:272 |
| Price (public INR) | 🟡 USD only | 🔴 quote + credits | 🔴 ($24.99 USD on AWS) | Open ground | ✅ white space | `crowdstrike.md:83`; `trend_micro.md:94`; `06:97` |
| Prove: hosting | 🔴 India cloud not confirmed live | **✅ Vision One in Mumbai** (Azure/AWS; AWS since 18 Jun 2026). Worry-Free ❔ | ❔ not stated | **Open ground** | 🔴 **Competitive gap vs Trend** (or "unknown" until we publish ours) | `trend_micro.md:220, 228` ("neutralizes a 'data stays in India' argument"); Trend KB KA-0015959 |
| Prove: evidence output | 🔴 | 🔴 | 🔴 (controls, no report) | Open ground | ✅ white space | `06:115` |
| Slide 6: "Neither CS nor Trend offers these" (hosting, evidence, INR price) | — | hosting ✅ | — | — | 🔴 true for 2 of 3 items only | as above |
| Slide 6/9: "our real advantages" | — | — | none of the three ships today | — | 🟡 **openings, not advantages** | Evidence Pack is a concept (slide 9 src); hosting ❔; no INR price |

---

## 4. Findings by lens

| Lens | Question | What I found | Evidence | Verdict | Impact |
|---|---|---|---|---|---|
| L1 | 52% on 6+ modules | Correct as of 31 Oct 2026 (Q3 FY27 8-K). But it counts **subscription customers only, with Falcon Go excluded**, so it says nothing about SMB | `competitive_landscape_benchmarks.md:173-174`; report:220 | 🟡 add qualifier | Med |
| L1 | $2.29B Falcon Flex ARR | This is a **Q2 FY27 (Jul 2026)** figure ("above $2.29B"). The Q3 release gives no Flex ARR, yet the slide's source line leads with the Q3 8-K | report:220, 225 | 🟡 date it | Med |
| L1 | +66% Trend India | Trend Vision One India ARR, Q3 2026, the "fastest *named* country". The source is Investing.com's summary of Trend's slides (secondary). Base size unknown | `trend_micro.md:34` | ✅ add "named" | Low |
| L1 | +15.1% India MSS | This is a Gartner **forecast** of 2026 spending growth, not actual growth | `market_india_regulation.md:130` | 🟡 label "forecast" | Low |
| L1 | Zscaler | Verified. All-stock deal announced 23 Nov 2026, about $43.9B EV, closing expected in 2H FY28 pending approvals. **It is not in any research note**, so it is unsourced in the evidence base | [SEC Form 425](https://www.sec.gov/Archives/edgar/data/0001713683/000110465926130801/tm2630454d2_ex99-1.htm); [Zscaler 8-K](https://www.sec.gov/Archives/edgar/data/0001713683/000119312526471211/d115803dex991.htm) | ✅ say "agreed to buy"; add source | Med |
| L1 | CEO quote (slide 2) | **Two separate sentences have been spliced together and reworded.** The original reads: "In established categories, particularly endpoint security, the focus is on protecting the install base, improving renewals, and increasing profit." Then, separately: "In enterprise, we need to monetize the breadth of the portfolio." | `quickheal_corporate_gtm.md:73` | 🔴 misquote risk | **High** (the director may have been on that call) |
| L1 | Katkar quote (slide 5) | The meaning is right, but the wording isn't verbatim. The original ends "…play a major role in selection. That is something that we are trying to avoid." Note too that the Aug 2026 sales head's remit covers "large enterprise" | `quickheal_corporate_gtm.md:72` | 🟡 | Low |
| L1 | 956 staff | Correct (AR FY26: 956 total, 884 permanent). But FY25 total was **1,059**, so "1,000+" was true a year ago. The Q2 FY26 deck itself says "~1000" | `quickheal_corporate_gtm.md:40` | ✅ (prepare the rebuttal) | Med |
| L1 | 8 trial forms | Correct: 8 "Try Now" forms plus 1 demo form. Only 3 of them (EPP Cloud, EDR, XDR) are endpoint products | `seqrite_products_positioning.md:161, 190` | ✅ | Low |
| L1 | On-prem EDR server spec | Matches the datasheet (2 servers; worker 64-core / 128 GB / 16 TB; master 4/8/500). **The datasheet doesn't say what endpoint count this is sized for** | `seqrite_products_positioning.md:54` | ❔ sizing | Med |
| L1 | CS list prices | $59.99 / $99.99 / $184.99 list, correct. A 50%-off promo runs 23 Nov–4 Dec. "₹5k–15k" works out to ₹5.3k–16.3k at ₹88/$ | `crowdstrike.md:86-93` | ✅ (₹ range slightly low) | Low |
| L1 | "TrendAI Flex: One License. Infinite Access."; "spent as credits" | The tagline appears only in the superseded `01_market.md:11`. Current notes say Trend credits are "**allocated, not consumed**", so "spent" is wrong for Trend | `trend_micro.md:109` | 🟡 | Low |
| L1 | CS 97% GRR (slide 10) | This is the Q4 FY26 figure; the Q3 release doesn't disclose retention | `competitive_landscape_benchmarks.md:195-196` | 🟡 date it | Low |
| L3 | "Every step a licence switch" | True on cloud (Universal Agent). Not true on-prem; the deck handles this honestly with the XDR Connector hybrid rung | audit:100; notes:157 | ✅ | Low |
| L3 | "The Evidence Pack is the one real build" | Not if hosting or retention fall short: the console purges alerts after 7–15 days, and the AWS listing says "Deployed on AWS: No". Seqrite Managed also needs analyst capacity while employee cost is down ₹17 Cr | `06:98, 142` | 🟡 overstated | Med |
| L5 | "Our 35,000 partners deliver Seqrite Managed" | The network is "mostly consumer-oriented". There is no count of MSSP-capable partners | `quickheal_corporate_gtm.md:95`; audit:448 | 🟡 overstated | Med |
| L6 | "A customer facing a project just renews" (slide 4) → −4% | This is an assertion. No attach data has been disclosed. Other explanations fit just as well: a lumpy govt base (the ₹64 Cr order), channel credit tightening, hardware inflation. The order book (₹57 Cr) and deferred revenue are up | `quickheal_corporate_gtm.md:33, 50, 75-76`; `06:138` | 🟡 weak (keep it framed as a hypothesis; slide 11 does validate it) | Med |
| L8 | "150+ Gartner reviews" KPI vs Katkar's "avoid Gartner" | These are Peer Insights reviews, not the MQ, but the label invites the contradiction. Today's count: 13 (Gartner compare page), "~12" on the slide, "~14" in the report | `competitive_landscape_benchmarks.md:251`; report:401 | 🟡 rename | Med |
| L8 | INR from-prices vs partner quotes of ₹500–7,200 | Channel conflict. There is a precedent ($24.99 USD on AWS). Use partner-attributed checkout | audit:325; `06:140` | 🟡 | Med |

---

## 5. Contradictions (L4)

| # | Deck says | Evidence says | Location |
|---|---|---|---|
| 1 | "India-hosted data… Neither CrowdStrike nor Trend offers these" | Trend Vision One: India site, Mumbai DC | slide 6 note vs `trend_micro.md:220, 228` |
| 2 | Hosting row = "Open ground", while the Trend cell shows "Mumbai (AWS)" | The slide contradicts itself under its own rule | slide 7 |
| 3 | Seqrite Managed = ✗ "Contact our expert" | Seqrite MDR is a real service (AR FY26, InfoBeans). Falcon Complete is also "Contact sales" | slide 7 vs report:237, audit:272 |
| 4 | "Lead · open ground: Publish India hosting + retention" | Trend already has hosting, so this is catch-up | slide 9 |
| 5 | Self-serve "up to ~50 seats" | Report: "up to 100 devices" | slides 9–10 vs `06:155` |
| 6 | Gartner reviews "about 12" | 13 (notes), ~14 (report) | slide 11 vs notes:251, report:401 |
| 7 | KPI "150+ Gartner reviews" | Katkar quote on slide 5: avoid Gartner-driven segment | slide 11 vs slide 5 |
| 8 | Source line cites the Q3 FY27 8-K for $2.29B and 97% | Neither figure is in that release | slide 2, slide 10 |

---

## 6. Problem statement scorecard (slide 8)

| Test | Slide 8 as is | Recommended |
|---|---|---|
| Specific | ✅ | ✅ |
| Evidenced | 🟡 "proof its auditor accepts" is undefined, and Trend has hosting | ✅ |
| Symmetric | 🟡 fails if "proof" includes hosting | ✅ |
| Product-solvable | ✅ | ✅ |
| Measurable | ✅ (trial→paid, % on 2+ rungs) | ✅ |
| Not a solution in disguise | 🟡 "see, try, price, prove" leans on the fix | 🟡 acceptable |
| Steelman | 🟡 "Indian SMBs buy through a partner quote; a web price and trial barely matter" | 🟡 survives as a hypothesis tested in days 0–30 |

**Recommended slide 8 text:**
> CrowdStrike and Trend Micro **win the first look**: a visible ladder, a stated trial, a packaged managed tier, and Trend hosts in India. But neither gives an Indian 50–1,000-seat firm **a public rupee price** or **an auditor-ready report** (CERT-In 6-hour incident report, DPDP safeguards evidence). We're behind on the first. We haven't claimed the second, and we're best placed to own it.

---

## 7. Hardest interview questions (L9)

| # | Director's question | Short answer |
|---|---|---|
| 1 | "Trend hosts Vision One in Mumbai. Why is India hosting 'open ground'?" | It isn't; I've corrected it. Hosting is catch-up against Trend. Our lead is the evidence *output* (CERT-In report, DPDP map, 1-year logs), which nobody ships |
| 2 | "Where is our cloud data hosted, and for how long?" | Not public. The AWS listing says "Deployed on AWS: No", and the console purges alerts after 7–15 days. That's why it is validation item 1 in days 0–30. **Needs internal answer** |
| 3 | "Falcon Complete is 'contact sales' too. Why is ours an ✗?" | Fair. All three are sales-led. They have a named tier (and CrowdStrike a warranty of up to $2M). Ours has no tier, SLA or warranty. The cell should read "~ exists, unpackaged" |
| 4 | "Prove the ladder caused −4%." | I can't. Causality is weak. A lumpy govt base, credit tightening and hardware inflation also fit, and the order book (₹57 Cr) and deferred revenue are up. Attach and renewal data are the first thing to validate |
| 5 | "You misquoted Harish." | Use the verbatim lines: "protecting the install base, improving renewals, and increasing profit" (endpoint) and "monetize the breadth of the portfolio" (enterprise). They were two separate statements |
| 6 | "1,000+ experts was true last year (1,059 staff). Why call it overstated?" | Today's AR says 956 total for the whole company, consumer included, and not all of them are cybersecurity experts. Our own AR uses "900+". Align the site to that |
| 7 | "Public INR prices will undercut 35,000 partners, and most of them are consumer retailers. Who delivers MDR?" | Publish "from" prices with partner-attributed checkout; $24.99 on AWS is the precedent. MDR goes through the MSSP-ready subset via the MSSP portal, not all 35,000. The count is unknown |
| 8 | "We avoid Gartner, yet your KPI is 150 Gartner reviews. And who builds the Evidence Pack while headcount falls?" | That KPI is Peer Insights buyer reviews (cheap SMB proof), not the MQ. Rename it "peer reviews". Evidence Pack v1: report templates over XDR data, roughly a PM and 2–4 engineers for a quarter (my estimate, not sourced). Longer if hosting or retention must change |

---

## 8. Questions only a human can answer
1. **Where are EPP Cloud / EDR / XDR tenants hosted, and what is the default retention?** If India and ≥180 days, hosting becomes "parity with Trend, ahead of CrowdStrike" and can be said on stage. If not, drop hosting from the pitch and the Evidence Pack becomes a bigger build.
2. **Is the 64-core / 16 TB on-prem EDR worker spec a minimum, or the sizing for a large estate?** If it is large-estate sizing, soften the slide 4 line, or a product person in the room will correct it.
3. **May you say "public INR price" as a recommendation (is the AWS $24.99 an approved list)?** If not, reframe the lead as "a published from-price band through partners".

---

## 9. Corrections to make (not applied)

### Must fix before presenting
| # | Slide | Current | Replace with |
|---|---|---|---|
| 1 | 6 (note, after [click]) | "India-hosted data, evidence an auditor accepts, and a public rupee price. Neither CrowdStrike nor Trend offers these to an Indian buyer. They are our real advantages, and they are not on the list." | "Evidence an auditor accepts, and a public rupee price: neither CrowdStrike nor Trend offers these to an Indian buyer. On India hosting, Trend is already in Mumbai, and we don't say where our data lives. These are our best openings, and they are not on the list." |
| 2 | 6 (miss card 1) | "CrowdStrike's India cloud: announced Jan 2026, go-live unconfirmed. Ours: not stated publicly." | "Trend: Vision One hosted in Mumbai (AWS). CrowdStrike: India cloud announced Jan 2026, not confirmed live. Ours: not stated publicly." |
| 3 | 6 (take) | "Our real advantages aren't on the list." | "Our best openings aren't on the list." |
| 4 | 7 (hosting row) | Trend "~ Mumbai (AWS)"; verdict "Open ground" (red) | Trend "✓ Vision One in Mumbai"; verdict **"Behind Trend"** (ink style) |
| 5 | 7 (note) | "India hosting: CrowdStrike's India cloud isn't confirmed live." | "India hosting: Trend is in Mumbai, CrowdStrike isn't confirmed live, and we don't say." |
| 6 | 7 (managed row, Seqrite) | "✗ 'Contact our expert'" (c-gap) | "~ MDR exists: no tier, SLA or warranty" (c-part) |
| 7 | 2 (CEO quote) | "In endpoint security, the focus is on protecting the install base, improving renewals… we need to monetize the breadth of the portfolio." | "In established categories, particularly endpoint security, the focus is on **protecting the install base, improving renewals**, and increasing profit." … "In enterprise, we need to **monetize the breadth of the portfolio**." |
| 8 | 2 (stats) | "$2.29B ARR in CrowdStrike Falcon Flex (credit) accounts" / "52% of CrowdStrike customers use 6+ modules" / "+15.1% India managed security services growth, 2026" | "$2.29B+ ARR in Falcon Flex accounts (Q2 FY27)" / "52% of CrowdStrike subscription customers use 6+ modules (Falcon Go excluded)" / "+15.1% India managed security services spend, 2026 (Gartner forecast)" |
| 9 | 8 (line 2) | "…a public rupee price, or proof its auditor accepts." | "…a public rupee price, or an auditor-ready report (CERT-In 6-hour, DPDP safeguards)." (Apply the same wording in the note.) |
| 10 | 9 (Lead list) | "Publish India hosting + retention" under "Lead · open ground" | Move it to "Catch up". Change the note's "The Evidence Pack is the one real build" to "The Evidence Pack is the main new build, plus India hosting if we're not there yet." |

### Should fix
| # | Slide | Change |
|---|---|---|
| 11 | 5 note | "its homepage leads with buying Zscaler" → "its homepage leads with its agreed deal to buy Zscaler, announced Monday". Add "SEC Form 425, 23 Nov 2026" to the source line |
| 12 | 5 quote | Make it verbatim: "…play a major role in selection. That is something that we are trying to avoid." |
| 13 | 2 card | "one licence, spent as credits" → "one licence, credits moved across modules" |
| 14 | 10 note + card | "our thirty-five thousand partners deliver" → "MSSP-ready partners from our 35,000 network deliver" |
| 15 | 11 KPI | "150+ Gartner reviews / From about 12" → "150+ peer reviews (Gartner Peer Insights, G2) / from 13 today" |
| 16 | 4 rung + note | "2 servers: 64-core…" → "Datasheet: 2 servers, worker 64-core · 128 GB · 16 TB". Say "the datasheet lists…" |
| 17 | 7 price cell | "(₹5k–15k)" → "(≈₹5k–16k)" |
| 18 | 10 card | "CrowdStrike 97% GRR" → "97% GRR (FY26)" |

---

## 10. Timing (L-script)
- **Words:** about 1,560 (slide by slide: 66 / 153 / 119 / 165 / 138 / 149 / 150 / 94 / 177 / 153 / 136 / 58).
- At 145 wpm that is **10.7 min of speech**. Add 6 click builds, 2 reveal transitions and pauses on 3 dark slides, and it comes to **about 11:00–11:15**. The deck's own slot plan is 10:35.
- Slides running over their slot: 2 (63 s vs 55 s), 5 (57 s vs 50 s), 4 (68 s vs 65 s), 8 (39 s vs 35 s).
- **Verdict: about 1 minute over a 10-minute target.** Cut about 180 words, to about 1,380; the must-fixes add about 25. Where to cut:
  - Slide 2 (−45): drop "Look at the arrow…" and the "Ten years ago…" history.
  - Slide 5 (−35): drop the axis explanation.
  - Slide 4 (−30): drop "Watch each column build from the bottom" and shorten the Trend line.
  - Slide 9 (−30): drop the "dot moving along this bar" clause.
  - Slide 10 (−25): drop the sector list, since it's on screen.
  - Slide 6 (−15).

---

### Web checks run (27 Nov 2026)
1. CrowdStrike–Zscaler: [SEC Form 425](https://www.sec.gov/Archives/edgar/data/0001713683/000110465926130801/tm2630454d2_ex99-1.htm), [Zscaler 8-K Ex 99.1](https://www.sec.gov/Archives/edgar/data/0001713683/000119312526471211/d115803dex991.htm)
2. https://www.trendmicro.com/en_in/small-business.html: title "…| Trend Micro (UK)", London footer
3. https://www.trendmicro.com/en_in/business.html: "Trend Micro (UK)", London footer
4. Trend India hosting: [Trend KB KA-0015959](https://success.trendmicro.com/en-US/solution/KA-0015959) (IN site, Mumbai, Azure/AWS); [Trend data centres](https://www.trendmicro.com/en_sg/business/technologies/regional-data-centers.html) (Worry-Free India hosting not confirmed)
