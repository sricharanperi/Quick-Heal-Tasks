# Seqrite Endpoint Gap Audit: what we promise vs what we deliver

*Internal working doc, written from the Quick Heal PM point of view ("we" = Seqrite). Date: 27 Nov 2026.*
*Scope: endpoint protection only. That means EPP (5 on-prem + 3 cloud tiers) → EDR → XDR → MDR, plus the parts that connect them: Universal Agent, Centralized Security Management (CSM), XDR Connector, MSSP portal, GoDeep.AI/SIA inside these products. ZTNA, Data Privacy and MDM get a plug-in check only.*
*Evidence base: `reports/Endpoint security competitive deep dive.md` and `research_notes/Endpoint security competitive deep dive/*.md` (all links there), plus targeted checks done on 27 Nov 2026 (cited inline).*

**Status key:** ✅ Delivered · 🟡 Partly delivered · 🔴 Gap · ❔ Unknown (nothing public, needs an internal check) · ⚠️ Contradicted (public evidence goes against the claim)

---

## 0. Summary for the deck

**In one line:** the stack is built; the packaging and the proof are not.

**The problem chain** (why EDR/XDR/MDR don't get attached):

```mermaid
flowchart LR
  A["Indian firm<br/>50–1,000 seats<br/>no SOC"]:::grey --> B{"Can they SEE<br/>what to buy?"}
  B -- "No: 17 acronyms,<br/>13 product cards" --> C{"Can they TRY it?"}
  C -- "No: 8 gated forms,<br/>no trial length" --> D{"Can they PRICE it?"}
  D -- "No: Enquire<br/>on every tier" --> E{"Can they PROVE it<br/>to an auditor?"}
  E -- "No: no CERT-In report,<br/>no stated log retention" --> F["Renews basic EPP<br/>on discount"]:::gap
  F --> G["EDR · XDR · MDR<br/>not attached"]:::gap
  G --> H["Enterprise −4% YoY<br/>Q2 FY27"]:::red
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

**Symmetry check: can an Indian buyer see, try, price, prove and get managed service from each vendor?** (Comparison set: CrowdStrike and Trend Micro only.)

| Test (Indian buyer) | CrowdStrike | Trend Micro | Seqrite | What it is for us |
|---|---|---|---|---|
| **See:** a clear platform and ladder | ✅ One sensor, Go → Pro → Enterprise → Complete | 🟡 Worry-Free → XDR → Managed, but India page serves UK content; TrendAI rebrand | 🔴 17 acronyms, no platform name | **Competitive gap** (both ahead) |
| **Try:** trial without sales | 🟡 15 days, no card; not blocked in India, but no India site and "not for partners/MSSP" | 🟡 30-day form trial + free attack-surface scan | 🔴 8 gated forms, no trial length (AWS listing has a free trial) | **Competitive gap** (both ahead) |
| **Price:** a public price | 🟡 Public, but **USD** ($59.99–184.99/device, about ₹5k–15k) | 🔴 Quote + credits | 🔴 No public INR price ($24.99 on AWS only) | **White space**: neither gives an affordable public INR price |
| **Prove (hosting):** data hosted in India | 🔴 India cloud announced Jan 2026, go-live unconfirmed | ✅ Vision One hosted in Mumbai (AWS) | ❔ not stated publicly | **Competitive gap vs Trend** (catch up: confirm and publish) |
| **Prove (auditor output):** CERT-In 6-h report, DPDP evidence, 1-yr logs | 🔴 none | 🔴 none | 🔴 none (controls exist) | **White space**, but we still have to build it |
| **Managed:** packaged service for firms without a SOC | ✅ Falcon Complete + warranty | ✅ Worry-Free Managed XDR / Co-Managed via MSP | 🔴 MDR "Contact our expert", no tier or SLA | **Competitive gap** (both ahead) |

```mermaid
flowchart LR
  subgraph CG["COMPETITIVE GAPS: both are ahead of us"]
    g1["See: platform + ladder"]:::gap
    g2["Try: self-start trial"]:::gap
    g3["Managed tier for no-SOC firms"]:::gap
    g4["India hosting (Trend has Mumbai)"]:::gap
  end
  subgraph WS["WHITE SPACE: neither CS nor Trend does it"]
    w1["Public INR price"]:::red
    w3["CERT-In / DPDP evidence output"]:::red
  end
  CG -->|"CATCH UP<br/>table stakes"| F1["Named platform · 4-rung ladder ·<br/>one trial · Seqrite Managed"]:::part
  WS -->|"LEAD<br/>differentiate"| F2["INR from-prices ·<br/>Compliance Evidence Pack"]:::ok
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

**Revised problem statement (passes the symmetry test against CrowdStrike and Trend):**
> *CrowdStrike and Trend Micro make their platforms easy to **see and try**, and both sell a **packaged managed tier**, so they win the buyer's first look. But neither gives an Indian 50–1,000-seat firm an **affordable public rupee price** or **an auditor-ready report** (a CERT-In 6-hour report, DPDP safeguard evidence, 1-year logs). Trend already hosts in Mumbai, so India hosting is catch-up for us, not white space. Seqrite is behind on the first three and hasn't claimed the last two, even though, as the Indian vendor with on-prem and India telemetry, we're best placed to own them. That holds once we confirm and publish where our data lives and build the evidence output.*

*Caveats to say out loud:* CrowdStrike's India trial and store availability isn't confirmed (it isn't blocked, but there's no India site). Seqrite's hosting and retention may already qualify; they're just not stated publicly.

**The 7 gaps by priority:**

```mermaid
flowchart LR
  subgraph P1["P1: fix first"]
    G1["G1 · Ladder is not a ladder"]:::red
    G2["G2 · Compliance is a story,<br/>not an output"]:::red
    G3["G3 · No price, no self-serve"]:::red
    G7["G7 · Inside-out story"]:::red
  end
  subgraph P2["P2: next"]
    G4["G4 · No managed package<br/>for firms without a SOC"]:::grey
    G5["G5 · Claims can't be proven"]:::grey
    G6["G6 · Channel built for<br/>annual boxes"]:::grey
  end
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

<details><summary><b>Details (tables and evidence)</b></summary>

**The one-line finding:** *Most of what the endpoint stack needs is already built. What's missing is the packaging and the evidence. We sell modules through a quote form, while the market buys outcomes it can try, price and prove.*

**The five gaps that matter (ranked):**

| # | Gap | Why it matters now | Priority |
|---|---|---|---|
| G1 | **The ladder isn't a ladder.** There are two architectures (an on-prem EPP 8.x server, and the cloud Universal Agent). EDR is sold as an EPP tier *and* as a separate product. No public matrix shows what unlocks XDR. On-prem EDR needs a 64-core / 128 GB / 16 TB worker server. | Moving up a rung can mean redesigning the setup, not just switching a licence. That blocks the "monetise the breadth of the portfolio" agenda (CEO, Q2 FY27) while enterprise is −4% YoY | **P1** |
| G2 | **Compliance is a story, not an output.** We have DPDP banners and a "May 2027" countdown. But nothing public states where our cloud is hosted, how long EDR/XDR logs are kept (CERT-In needs 180 days in India; DPDP needs 1 year), or offers a CERT-In 6-hour report. | This is the one differentiator CrowdStrike (India cloud not confirmed live) and Trend (India web page serves UK content) can't easily copy, and we leave it unproven | **P1** |
| G3 | **No price and no self-serve path.** Every tier says "Enquire". There are 8 separate gated "Try Now" forms with no trial length stated. Our only priced business SKU (NOVA Lite, ₹15,000) is filed under "Home Users". | CrowdStrike publishes $59.99–$184.99 per device and a 15-day no-card trial. Trend offers a 30-day trial and a free attack-surface scan. SMB buyers drop out at "Enquire". (Our EPP Cloud Premium does show $24.99/12 months on AWS Marketplace, but there's no public INR price for Indian buyers.) | **P1** |
| G4 | **There's no packaged managed outcome for buyers without a SOC.** MDR is "Contact Our Expert", with no published SLA, no warranty and no SMB tier. The "99.9% success rate" claim has no source. | Only 12% of Indian SMEs monitor continuously, and 40% of Indian security teams are understaffed. Trend (Worry-Free Managed XDR), CrowdStrike (Complete + up to $2M warranty) and Sophos all sell this | **P2** |
| G5 | **Our differentiators can't be proven, and one is contradicted.** The website claims "1,000+ cybersecurity experts", but the whole company has 956 staff (884 permanent), consumer included, and our own FY26 annual report says "900+". We say "one of the largest" malware labs while Quick Heal says "India's largest". Gartner Peer Insights shows about 12 EPP ratings, and we have no MITRE result. Our real advantages (India hosting, DPDP/CERT-In, INR pricing, Make in India) aren't on the "What sets us apart" list. | Proof drives trust in a category where the buyer can't test detection themselves | **P2** |

Supporting gaps: G6 a channel built for annual boxed licences, not MSP monthly billing (§7); G7 an inside-out story of 17 acronyms and no platform name (§8).

**The problem worth solving (for slide 7):** see the revised statement at the top of this section (it replaces the earlier "can't see, try, price or prove" version, which failed the symmetry test).

</details>

---

## 1. What sets us apart (endpoint only)

**The 7 homepage claims plotted:** can we prove it today, and is it really different from CrowdStrike / Trend? Items marked *not claimed* are our real advantages that are missing from the list.

```mermaid
quadrantChart
  title What sets us apart - provable vs different
  x-axis Hard to prove --> Provable today
  y-axis Same as CS and Trend --> Different from CS and Trend
  quadrant-1 Lead with it
  quadrant-2 Build the proof
  quadrant-3 Drop or reword
  quadrant-4 Table stakes
  Cloud and on-prem: [0.62, 0.55]
  Unified platform: [0.45, 0.28]
  Patented AI ML: [0.2, 0.15]
  India malware lab: [0.68, 0.82]
  On-ground support: [0.15, 0.72]
  Experts claim 1000 plus: [0.05, 0.08]
  Heritage 30 plus years: [0.9, 0.22]
  India hosting not claimed: [0.3, 0.93]
  DPDP CERT-In evidence not claimed: [0.22, 0.86]
  INR pricing not claimed: [0.55, 0.68]
```

```mermaid
flowchart LR
  subgraph NOW["What the homepage claims"]
    a1["Cloud + on-prem 🟡"]:::part
    a2["Unified platform 🟡"]:::part
    a3["Patented AI/ML 🟡"]:::part
    a4["Malware lab 🟡"]:::part
    a5["On-ground support ❔"]:::gap
    a6["1,000+ experts ⚠️<br/>vs 956 staff"]:::gap
    a7["30+ years ✅"]:::ok
  end
  subgraph REAL["What actually beats CS / Trend in India"]
    b1["India-hosted data"]:::red
    b2["DPDP + CERT-In evidence"]:::red
    b3["INR per-endpoint pricing"]:::red
    b4["Make in India / MeitY preference"]:::red
    b5["On-prem + hybrid for regulated sites"]:::red
    b6["India threat telemetry"]:::red
  end
  NOW ==>|"rewrite the<br/>'sets us apart' block"| REAL
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

<details><summary><b>Details (tables and evidence)</b></summary>

The homepage "What Sets us Apart?" block lists seven claims. For each one we ask: do the endpoint products deliver it, can we prove it, and is it actually different from CrowdStrike (CS) and Trend Micro (TM)?

| Claim (seqrite.com) | What we actually deliver (evidence) | Proof available? | Different from CS / TM? | Status |
|---|---|---|---|---|
| **"Flexible Cloud and On-Prem Solutions"** | Both exist, but as **different products**. On-prem EPP has 5 tiers on an EPP 8.x server. EPP Cloud has 3 tiers on the Universal Agent. EDR comes in both forms, but on-prem EDR needs 2 Ubuntu servers (worker: 64-core / 128 GB / 16 TB). XDR and ZTNA are cloud only, and on-prem reaches XDR only through the "XDR Connector". The Universal Agent route covers EPP only from version 6.5 onward. | Datasheets yes. Migration path not documented publicly | **vs CS: yes** (CS is cloud only). **vs TM: no**: TM offers SaaS + sovereign + on-prem and is ranked #1 for on-prem management in Gartner Critical Capabilities 2026 | 🟡 Partly. "Flexible" really means "two parallel stacks" |
| **"Single, Unified Security Platform"** | In the cloud, it's real: one Universal Agent for EPP, EDR/XDR, ZTNA and DP, plus the CSM console and a multi-tenant MSSP portal. But the platform **has no name**, every product has its own demo/trial funnel (9 trial forms, no platform trial), on-prem has its own console, and old names are still live (HawkkEye, HawkkProtect/ZTUA, HawkkHunt = XDR, HawkkWatch = MDR, EMM, mSuite) ([seqrite.com/hawkk/seqrite-hawkkhunt](https://seqrite.com/hawkk/seqrite-hawkkhunt), [hawkkwatch-mdr](https://seqrite.com/hawkk/seqrite-hawkkwatch-mdr)) | The claim sits in one feature card on the EPP Cloud page and in the docs | CS "one agent, one console" and TM "Vision One" are named and drawn as diagrams. **Not different, just less well explained** | 🟡 Partly |
| **"Patented AI/ML-Driven Technology"** | GoDeep.AI is described as the shared engine across EPP, EDR, XDR and DP. SIA (GenAI analyst) is **in XDR only**, with rollout to the rest promised. Quick Heal holds 9 Indian patents, but none are mapped to an endpoint outcome. | No measured outcome. The "40–70% fewer false positives" and "50% fewer SOC resources" figures have no stated source | CS Charlotte AI agentic SOC, TM with Claude/NVIDIA agentic. **Table stakes, not a differentiator** | 🟡 Partly (built, but unproven) |
| **"Intel From One of the Largest Malware Lab"** | Seqrite Labs is real and is our strongest India asset: India Cyber Threat Report (265M+ detections), 650+ incidents tracked in Operation Sindoor, Threat Intel feeding XDR 3.0. | The reports exist, but no product page turns the lab into a customer benefit (e.g., "India-specific detections we see first") | **Yes on India telemetry.** CS and TM have bigger labs globally, but not this India depth | 🟡 Delivered but underused. The wording is inconsistent ("one of the largest" vs Quick Heal's "India's largest") |
| **"Robust On-Ground Customer Support"** | Nothing public: no support SLA, response times, coverage map or languages for enterprise (the consumer site lists 8 languages). PeerSpot reviews: "support needs improvement", "limited installation help for small deals". | None | Potentially **our most defensible edge** vs US/Japan vendors that sell through distributors, but unproven | ❔ / 🔴 |
| **"1,000+ Cybersecurity Experts"** | The FY26 annual report shows **956 total staff (884 permanent, down from 973) for the whole company**, consumer included. The same report's marketing line says "900+", and the Q2 FY26 deck says "~1000". | Overstated against our own filing, unless partners are counted (and the site doesn't say so) | — | ⚠️ Overstated. **Fix the copy before any external use** |
| **"30+ Years of Security Expertise"** | True of Quick Heal (founded 1993). | Yes | It's heritage, not a reason to buy in enterprise. CS/TM don't contest it, and buyers don't choose on it | ✅ (low value) |

**What's missing from the list:** the advantages that actually separate us from CS and TM in India are absent: **India-hosted data and sovereignty, DPDP/CERT-In outputs, INR per-endpoint pricing, Make in India / MeitY preference eligibility, local-language support, and on-prem for air-gapped or regulated sites.** The 2021 DoT circular dropped Gartner-quadrant conditions from tenders, and Sanjay Katkar says we avoid "Gartner-driven" deals. That means our proof should be **local and compliance-based**, not analyst-based.

</details>

---

## 2. Connection ladder (EPP → EDR → XDR → MDR)

**Today: two parallel stacks.** Green = works as a licence switch. Red = breaks the climb.

```mermaid
flowchart TB
  subgraph ONP["ON-PREM path"]
    O1["EPP 8.x server<br/>SME → Business → Total → Ent Suite"]:::part --> O2["'EDR' tier<br/>same name as the product"]:::gap
    O2 -. "needs 2 new servers<br/>64-core · 128 GB · 16 TB" .-> O3["On-prem EDR product"]:::gap
  end
  subgraph CLD["CLOUD path"]
    UA["Universal Agent<br/>one agent"]:::ok --> C1["EPP Cloud<br/>Standard → Advanced → Premium"]:::ok
    C1 -->|"licence switch"| C2["EDR Cloud"]:::ok
    C2 -->|"unlock rules<br/>not published"| X["XDR 3.0 + SIA"]:::part
  end
  O1 -. "XDR Connector<br/>'New', no package" .-> X
  O1 -. "below v6.5:<br/>no Universal Agent route" .-> UA
  X -->|"'Contact our expert'"| M["MDR service<br/>no SLA · no tier"]:::gap
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

**Proposed: one named platform, 4 rungs, every step a licence switch.**

```mermaid
flowchart LR
  H["On-prem customer<br/>keeps EPP server"]:::grey -->|"XDR Connector =<br/>official hybrid rung"| D
  P["① PROTECT<br/>EPP"]:::grey -->|"licence switch"| D["② DETECT<br/>EDR + Compliance<br/>Evidence Pack"]:::part
  D -->|"licence switch"| R["③ RESPOND<br/>XDR + SIA"]:::part
  R -->|"add service"| M["④ MANAGED<br/>MDR · SLA · recovery"]:::red
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

<details><summary><b>Details (tables and evidence)</b></summary>

| Question | Finding | Status |
|---|---|---|
| Is there **one visible ladder** a buyer can follow? | No. 13 product cards in a catalogue. The ladder logic exists only in docs ("XDR complements EPP Cloud by adding the detection layer"; "XDR doesn't replace EDR but extends it"; "MDR is the managed service") | 🔴 |
| Does each step need **a new agent or server**? | **Cloud:** no, it's a licence switch on the Universal Agent ✅. **On-prem:** EDR needs dedicated heavy servers, and XDR needs the XDR Connector to the cloud. On-prem customers below EPP 6.5 can't take the Universal Agent route | 🟡 |
| Is **EDR a tier or a product**? | Both: "EDR" is the top on-prem EPP tier (IoC search, Remote Shell), and Seqrite EDR is also a standalone product (cloud + on-prem). Nothing public explains the difference | 🔴 confusion |
| What **unlocks XDR**? Does XDR include EDR? | No public matrix (noted as a gap in our research). The FAQ says existing EDR users "can typically integrate it" | ❔ |
| Is there **a hybrid path** (on-prem EPP + cloud XDR/MDR)? | Yes, technically (XDR Connector, marked "New"), but there's no hybrid package, price or architecture page | 🟡 |
| Does **MDR work on our own stack and third-party stacks**? | Yes: it runs on Seqrite XDR and uses "Connector technology" for non-Seqrite tools. No list of named integrations is published | 🟡 |
| Can a **partner run the whole ladder** multi-tenant? | Yes: the MSSP portal manages "any combination of Seqrite products" under CSM | ✅ (exists, under-marketed) |
| **Adjacent plug-in check:** ZTNA / Data Privacy / MDM | ZTNA and DP: same Universal Agent, feed into XDR ✅. MDM/EMM: integrates with CSM and feeds into XDR ✅. All are cloud only | ✅ cloud / 🔴 on-prem |
| How do **CS / TM** do it? | CS: one sensor, each upgrade is a licence switch, and Flex credits remove the procurement step (Flex ARR $2.29B). TM: Worry-Free → Worry-Free XDR → Managed XDR → Co-Managed (MSP), then "upgrade your console to Vision One". Both are drawn as visible ladders | — |

**What this does to the customer:** an on-prem SME on EPP Total who wants EDR is quoted for new servers or a cloud move, so they stay on EPP and renew on price. That fits the CEO's "protect the install base, improve renewals" priority, but also explains why new products need "stronger customer references" before they scale.

</details>

---

## 3. Product delivery: the four core products

**Each core product, with its status.** The products are solid; the presentation is weak.

```mermaid
flowchart LR
  E1["EPP on-prem 🟡<br/>AV-TEST 18/18<br/>but a 2017-era sales story,<br/>2 duplicate pages"]:::part --> E2["EPP Cloud 🟡<br/>copy errors,<br/>console status lag"]:::part
  E2 --> E3["EDR 🟡<br/>1 Gartner rating,<br/>heavy on-prem build"]:::part
  E3 --> E4["XDR 3.0 🟡<br/>'3.0' not on the page,<br/>unsourced ROI,<br/>retention not stated"]:::part
  E4 --> E5["MDR 🔴<br/>no SLA · price · tier,<br/>'99.9%' unsourced"]:::gap
  AI["SIA GenAI 🟡<br/>XDR only so far"]:::part -.-> E4
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

<details><summary><b>Details (tables and evidence)</b></summary>

| Product | What we say | What the evidence shows | Status |
|---|---|---|---|
| **EPP on-prem (SME → Business → Total → Enterprise Suite → EDR)** | "Best-in-Class Protection" | AV-TEST 18/18 (Feb 2026) and Best Performance 2025 are real ✅. Deep IT-admin controls (patch, app control, device control, DLP add-on, YouTube/Google access control). **Issues:** two near-duplicate pages (/endpoint-protection/ and /endpoint-security/); DLP and Sandbox are add-ons in most tiers; the "Top Score in ATP test" round isn't identified; the 2017 datasheet in this folder is still the sales tool | 🟡 strong product, dated presentation |
| **EPP Cloud (Standard / Advanced / Premium)** | Universal Agent, "speeds time-to-protection" | Feature set is close to on-prem Total. **Copy error** on the Patch Management card (repeats the App Control text). No stated deployment time. Reviewers report console endpoint-status lag | 🟡 |
| **EDR** | MITRE-TTP detection, workbench, offline response | Credible feature set. 1 Gartner rating. On-prem setup is heavy for mid-market. MITRE is used for mapping only; we've never been in a MITRE Evaluation | 🟡 |
| **XDR 3.0** | "40–70% fewer false positives", "50% fewer SOC resources", "human first responder made completely redundant" | 3.0 shipped on 17 Apr 2026 (release notes), but **the marketing page doesn't mention 3.0** and there was no launch release. The ROI claims have no source. The "redundant" line overclaims, given Gartner's AI-SOC caution (70% of SOCs will pilot AI agents but only 15% will see results). A console setting shows alerts and history being purged after 7–15 days ([docs.seqrite.com General Settings](https://docs.seqrite.com/?p=26857)). Retention of telemetry for investigations isn't documented | 🟡 / ❔ |
| **MDR** | "Strict SLAs", "99.9% success rate", "Qualify for Cyber Insurance" | Real service (MDR is listed under Enterprise Services in the FY26 annual report; an InfoBeans testimonial cites "XDR and MDR"). **No published SLA, price, tier or warranty**, and the 99.9% figure has no source | 🔴 as a product (exists only as a service you have to ask for) |
| **SIA / GoDeep.AI inside endpoint** | "Virtual security analyst" | SIA is in XDR only. Its benefits are about convenience (prompts, bookmarks), not measured outcomes. No public information on model or data residency, which DPDP-conscious buyers will ask about | 🟡 / ❔ |

</details>

---

## 4. Packaging and pricing

**The path to a price:** how many steps before a buyer sees a number?

```mermaid
flowchart LR
  subgraph S["Seqrite today: 5 steps, price varies"]
    s1["Product page"] --> s2["'Enquire'"]:::gap --> s3["Form"] --> s4["Partner calls"] --> s5["Quote ₹500–7,200<br/>varies by reseller"]:::gap
  end
  subgraph C["CrowdStrike: 2 steps"]
    c1["Product page"] --> c2["Public price<br/>$59.99–184.99/device/yr"]:::ok --> c3["Cart"]:::ok
  end
  subgraph TM["Trend Micro: 4 steps, no public price"]
    m1["Product page"] --> m2["Trial / scan form"]:::part --> m3["Partner or sales"] --> m4["Quote in credits"]:::gap
  end
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

**Tiers: from 8 feature tiers to 4 outcome rungs.**

```mermaid
flowchart LR
  subgraph NOW["Today: 8 tiers, 2 naming systems, 'Enquire'"]
    a1["SME"] --- a2["Business"] --- a3["Total"] --- a4["Ent Suite"] --- a5["EDR tier"]:::gap
    b1["Standard"] --- b2["Advanced"] --- b3["Premium"]
  end
  NOW ==> NEXT
  subgraph NEXT["Proposed: 4 rungs, INR 'from' prices"]
    n1["Protect"]:::grey --> n2["Detect"]:::part --> n3["Respond"]:::part --> n4["Managed"]:::red
  end
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

<details><summary><b>Details (tables and evidence)</b></summary>

| Question | Finding | Status |
|---|---|---|
| Is **any endpoint price public**? | No. Every tier says "Enquire". The only Seqrite price on a first-party store is NOVA Lite at ₹15,000 (quickheal.co.in, under "Home Users") | 🔴 |
| What do buyers **actually pay**? | Reseller listings suggest about ₹700–1,000 per endpoint per year for Total-class EPS (LT Online: 5 users × 1 year = ₹4,020). IndiaMART listings range from ₹500 to ₹7,200. An authorised partner's tier names don't match ours | 🔴 inconsistent prices in the channel |
| **8 EPP tiers**: is the logic clear? | The tiers are gated by feature (content controls and patching), not by outcome. On-prem and cloud tiers have different names and contents. "EDR" is both a tier and a product | 🔴 |
| Are **outcome bundles** offered (e.g., "DPDP-ready", "Ransomware-ready", "Managed")? | Not for endpoint. NOVA packs (Lite/Essentials/Professional) are the only outcome-style packaging, and they sell privacy | 🔴 (NOVA shows we can do it) |
| **MDR / warranty** packaging? | No tier, price or warranty. We have an RRaaS service but don't bundle it as a recovery guarantee | 🔴 |
| **MSP billing** (monthly, per endpoint)? | Not published. Channel licences are annual or multi-year | ❔ |
| **Credits / flex expansion**? | None. That's fine for SMB (TM's credits are a known friction point for SMB buyers), but we have nothing for mid-market expansion either | 🟡 |

</details>

---

## 5. Trial, onboarding and time-to-value

**Trial journey: today vs proposed.**

```mermaid
flowchart LR
  subgraph ASIS["Today"]
    t1["'Try Now'<br/>1 of 8 forms"]:::gap --> t2["Sales qualifies<br/>the lead"] --> t3["Tenant set up<br/>time unknown ❔"]:::gap --> t4["No defined<br/>first value"]:::gap
  end
  subgraph TOBE["Proposed"]
    u1["One platform trial<br/>30 days · no card"]:::ok --> u2["Agent installed<br/>in minutes"]:::ok --> u3["Value in 24 h:<br/>first India-specific detection<br/>+ compliance score"]:::red --> u4["Buy self-serve ≤50 seats<br/>or hand off to a partner"]:::ok
  end
  ASIS ~~~ TOBE
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

<details><summary><b>Details (tables and evidence)</b></summary>

| Question | Finding | Status |
|---|---|---|
| What happens after **"Try Now"**? | A gated form (name, work email, phone, company, location, reCAPTCHA) goes to sales follow-up. No instant tenant and **no trial length stated**. The on-prem EPP page has no trial at all | 🔴 |
| Is there **one platform trial**? | No. There are 8 separate trial forms | 🔴 |
| **Self-serve purchase**? | No for endpoint (yes only for NOVA Lite, and on the consumer site). Yet Quick Heal already runs a full e-commerce store | 🔴 (capability exists in-house) |
| **Deployment effort / time** stated? | EPP Cloud says "speeds time-to-protection" with no number. SOHO says "Deploy in minutes". On-prem EDR needs a 2-server build | ❔ |
| **Migration from an incumbent**? | A "3rd-party AV Remover" is in Business+ and cloud Standard+ ✅. An "EPS v7.6 migration" exists for on-prem. No guided migration from CrowdStrike or Trend is marketed | 🟡 |
| **First "aha" moment** defined? | No. CS defines it ("see three test detections" in the trial) | 🔴 |
| Guided setup / policy templates by industry or regulation? | Not public | ❔ |
| Benchmarks | CS: 15 days, no card, access within 24 h. TM: 30-day trial plus free attack-surface scan. CS also has a self-serve cart (Falcon Go, up to 100 devices) | — |

</details>

---

## 6. Compliance the endpoint stack must deliver

**Regulation → what the buyer needs → what we show publicly → the fix.**

```mermaid
flowchart LR
  R1["CERT-In<br/>6-hour report"]:::grey --> N1["Report in<br/>CERT-In format"] --> S1["❔ not found"]:::gap
  R2["CERT-In<br/>180-day logs in India"]:::grey --> N2["India-hosted<br/>telemetry ≥180 days"] --> S2["❔ hosting + retention<br/>not stated"]:::gap
  R3["DPDP safeguards<br/>up to ₹250 Cr penalty"]:::grey --> N3["Control → evidence map<br/>1-year logs"] --> S3["🟡 controls exist,<br/>no evidence report"]:::part
  R4["SEBI CSCRF"]:::grey --> N4["EDR + SOC or<br/>market-SOC link"] --> S4["🔴 no package"]:::gap
  R5["RBI / IRDAI"]:::grey --> N5["MDR for small NBFCs<br/>and co-op banks"] --> S5["🟡 whitepaper only"]:::part
  S1 & S2 & S3 & S4 & S5 --> F["FIX: Compliance Evidence Pack<br/>in every Detect+ tier"]:::red
  F --> W["CrowdStrike and Trend<br/>don't offer this in India"]:::ok
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

<details><summary><b>Details (tables and evidence)</b></summary>

Regulation is our home advantage. The test is whether each requirement shows up as **a feature or report the buyer can hand to an auditor**, or only as marketing.

| Requirement | What the buyer needs from endpoint security | What we deliver publicly | Status |
|---|---|---|---|
| **CERT-In 2022:** report within 6 hours | An incident timeline plus a report in CERT-In's format, quickly | XDR "audit logs", MDR RCA reports. **No CERT-In report template or workflow found** (search, 27 Nov 2026) | ❔ / 🔴 |
| **CERT-In:** 180-day logs kept **in India** | Telemetry and log retention of at least 180 days, India-hosted | **Hosting region and retention period are not stated** on any public page or datasheet we found. Console cleanup settings purge alerts and history after 7–15 days | ❔. Highest-value item to verify internally |
| **DPDP Rules:** "reasonable security safeguards" (encryption, access control, logging/monitoring with 1-year retention). Penalty up to ₹250 Cr. Obligations apply from 13 May 2027 | A mapping of safeguard → control → evidence | We have the controls: disk encryption, DLP, device control, app control, patching (EPP), and logging (XDR). The DPDP pages sell **Data Privacy**, not the endpoint safeguards. There's no "DPDP safeguards report" from EPP/XDR | 🟡 we have the controls but no evidence output |
| **DPDP:** breach notice (72-hour detail to the Board) | Forensics and scope of the breach | EDR/XDR investigation workbench, MDR RCA | 🟡 |
| **SEBI CSCRF:** SOC (own or NSE/BSE market SOC); EDR/EPP reported as expected | EDR plus a managed SOC, or integration with the market SOC | MDR exists. No CSCRF package and no market-SOC integration mentioned | 🔴 |
| **RBI 2026 / IRDAI:** C-SOC, 6-hour reporting | MDR for smaller NBFCs and co-operative banks | We attended the Urban Co-operative Banks Summit 2025, a whitepaper exists, but there's no package | 🟡 |
| **Government:** Make in India / MeitY Indian-IP preference | Proof of eligibility in the tender | Used in the investor deck and annual report ("data sovereignty, reduced dependence on foreign technologies"), but **not on seqrite.com product pages** | 🟡 |

**Competitor contrast:** CS announced an India regional cloud (Jan 2026, "progressive" rollout), but its go-live is unconfirmed. TM has a Mumbai data centre (AWS), yet its India business page serves UK content and it has no India compliance story. **Neither sells a "CERT-In / DPDP evidence" output.** That empty space is ours to take if we can prove hosting and retention.

</details>

---

## 7. Go-to-market: sales, channel, MSSP and retention

**Channel today:** a strong retail pipe, but the MSP pipe is built and left unused.

```mermaid
flowchart LR
  QH["Seqrite"]:::red --> DIST["Distributors"] --> RES["35,000+ partners<br/>consumer-retail heritage"] --> CUST["SMB customer<br/>annual licence"]:::part
  QH --> MSSP["MSSP portal<br/>built, multi-tenant ✅"]:::ok
  MSSP -. "no MSP programme<br/>no monthly billing 🔴" .-> MSP["MSPs"]:::gap
  MSP -.-> CUST2["Managed customers"]:::gap
  BM["Benchmarks: Trend 420+ MSPs, MSP ARR +155% ·<br/>CrowdStrike Complete for Service Providers ·<br/>Huntress monthly billing, +65%"]:::grey
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

**The retention loop we should run** (today no trigger is designed and attach isn't measured):

```mermaid
flowchart LR
  L["LAND<br/>Protect"]:::grey --> T["TRIGGER<br/>first detection · audit due ·<br/>incident · renewal"]:::part --> X["EXPAND<br/>Detect → Respond"]:::part --> M["MANAGED<br/>MDR"]:::red --> RN["RENEW on outcomes<br/>track % on 2+ rungs, GRR, NRR"]:::ok --> L
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

<details><summary><b>Details (tables and evidence)</b></summary>

| Question | Finding | Status |
|---|---|---|
| **Who is the ICP?** | Leadership: "small, medium, and micro businesses… Very large enterprises are not our customers" (Sanjay Katkar, Q2 FY27). But the Q2 FY26 deck and the Aug 2026 sales-head mandate both name large enterprise. **We send mixed signals** | 🟡 |
| Is the **channel built for enterprise endpoint**? | 35,000+ partners in a two-tier structure with consumer-retail heritage. Credit cycles were tightened in FY26. A three-tier partner programme exists (Elite / Gold / Business). No count of enterprise-specialist partners | 🟡 |
| **MSSP / MSP motion**? | The MSSP portal is real (multi-tenant, any product combination). But there's no public MSP programme, no MSP count, no monthly billing and no co-branded MDR. Benchmarks: TM 420+ MSPs with MSP ARR +155%; CS Falcon Complete for Service Providers; Huntress at $250M ARR, +65%, billed monthly in arrears | 🔴 |
| **Where does demand come from?** | Thought leadership (India Cyber Threat Report, Sindoor analysis), SMB Partner Connect roadshows, summits. There's no endpoint-specific campaign comparable to the DRPS "Digital Risk Calculator" | 🟡 |
| **Retention** measured and disclosed? | No GRR/NRR or module-attach metric disclosed. The CEO's priority is "protecting the install base, improving renewals". Deferred revenue ₹48 Cr and order book above ₹57 Cr (Q2 FY27) are healthy, but enterprise revenue fell 4% YoY. Benchmarks: CS GRR 97% / NRR 115% with 52% of customers on 6+ modules; TM NRR 119% / GRR 87% | ❔ (we can't manage what we don't publish internally either; to verify) |
| **Expansion trigger** from EPP to EDR/XDR? | None designed (see §2). The new-product focus is on references "before scaling" | 🔴 |
| **Consumer → SMB bridge** | quickheal.co.in links to SOHO and NOVA ✅, but quickheal.co.in/business returns 404 | 🟡 |

</details>

---

## 8. Proof, story and brand

**Review gap** (Gartner Peer Insights, number of ratings):

```mermaid
xychart-beta
  title "Gartner Peer Insights ratings, EPP"
  x-axis ["Seqrite EPP", "Sophos"]
  y-axis "Ratings" 0 --> 2600
  bar [12, 2540]
```

**Name clean-up:** too many legacy names hide the platform.

```mermaid
flowchart LR
  h1["HawkkEye"]:::gap --> n1["Centralized Security Mgmt"]
  h2["HawkkHunt"]:::gap --> n2["XDR"]
  h3["HawkkWatch"]:::gap --> n3["MDR"]
  h4["HawkkProtect / ZTUA"]:::gap --> n4["ZTNA"]
  h5["EMM"]:::gap --> n5["MDM + BYOD"]
  h6["EPS"]:::gap --> n6["EPP"]
  n1 & n2 & n3 & n4 & n5 & n6 --> P["ONE named platform"]:::red
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

<details><summary><b>Details (tables and evidence)</b></summary>

| Question | Finding | Status |
|---|---|---|
| **Homepage promise** | "AI-Driven Cybersecurity on a Single, Unified Platform" followed by a strip of 17 acronyms and 13 product cards. No hero CTA. Compare CS "We stop breaches" and TM "Proactive security starts here" | 🔴 inside-out |
| **Peer reviews** | Gartner Peer Insights: EPP about 4.1 from about 12 ratings, EDR from 1. G2 3.9 from 6. PeerSpot 3.8. (Sophos has about 2,540 Gartner reviews; CS about 4.7 from 340+ on G2.) Recurring themes: easy to deploy (+), support and stability (−) | 🔴 volume |
| **Independent tests** | AV-TEST yes (18/18 Feb 2026; XDR Advanced EDR 2024, commissioned by us). No MITRE Evaluations, no SE Labs, AV-Comparatives only historically | 🟡 |
| **Quantified claims** | XDR 40–70% / 50%, MDR 99.9%, TI 99.5%: all without sources. "1,000+ experts" is overstated against our own filing (956 total staff; the AR says "900+") | ⚠️ |
| **Customer proof** | Indian mid-market case studies (Fabtech, POSCO IPPC, NSAIL, InfoBeans, Azizi Bank). **Strong fit with our ICP**, but there are no outcome metrics (MTTR, incidents stopped, audit passed) | 🟡 |
| **Name hygiene** | EPS/EPP, HawkkEye → CSM, HawkkHunt → XDR, HawkkWatch → MDR, HawkkProtect/ZTUA → ZTNA, EMM, mSuite, plus a UTM case study for a discontinued line | 🔴 |
| **Brand consistency** | Poppins with the red/ink palette is consistent, but Bootstrap blue (#0D6EFD) leaks into the UI. The best buyer-centric pages are SOHO and NOVA (problem → solution → plain-language packs). **The pattern to copy is in-house** | 🟡 |

</details>

---

## 9. Gap register: evidence → customer impact → product fix → priority

**Gap → fix → metric that proves it worked.**

```mermaid
flowchart LR
  G1["G1 Ladder"]:::red --> F1["Named platform,<br/>4 rungs, hybrid rung"] --> K1["% customers on 2+ rungs"]:::ok
  G2["G2 Compliance"]:::red --> F2["Compliance Evidence Pack"] --> K2["Detect+ attach in BFSI / govt"]:::ok
  G3["G3 Price + trial"]:::red --> F3["INR prices, one no-card<br/>trial, store ≤50 seats"] --> K3["Trial → paid %, time-to-value"]:::ok
  G7["G7 Story"]:::red --> F7["Outcome-led pages"] --> K7["Demo / trial conversion"]:::ok
  G4["G4 Managed"]:::grey --> F4["Seqrite Managed<br/>MDR-lite"] --> K4["MDR customers, SLA met"]:::ok
  G5["G5 Proof"]:::grey --> F5["Rewrite claims,<br/>review drive"] --> K5["150+ Gartner reviews"]:::ok
  G6["G6 Channel"]:::grey --> F6["MSP programme,<br/>monthly billing"] --> K6["Active MSPs"]:::ok
  classDef gap fill:#FDE8E8,stroke:#DA343A,color:#231F20
  classDef part fill:#FFF4E0,stroke:#C58A00,color:#231F20
  classDef ok fill:#EAF6EA,stroke:#3A8A3A,color:#231F20
  classDef red fill:#DA343A,stroke:#941A1D,color:#FFFFFF
  classDef grey fill:#F4F4F4,stroke:#6D6E70,color:#231F20
```

<details><summary><b>Details (tables and evidence)</b></summary>

| ID | Evidence | Customer impact | Product / GTM fix | Priority | Owner (suggested) |
|---|---|---|---|---|---|
| **G1 Ladder** | Two architectures. EDR is a tier and a product. No XDR unlock matrix. On-prem EDR needs a 64C/128 GB/16 TB worker. Universal Agent covers EPP only from 6.5 | Upgrading feels like a new project, so customers stay on EPP and attach is low | **Name the platform.** One 4-rung ladder: **Protect (EPP) → Detect (EDR) → Respond (XDR) → Managed (MDR)**, each a licence switch on the Universal Agent. Retire "EDR" as an EPP tier. Make the **XDR Connector the official hybrid rung** (keep on-prem prevention, add cloud detection) so on-prem customers can climb without new servers | P1 | PM Platform |
| **G2 Compliance evidence** | No stated hosting region, retention period or CERT-In report. DPDP pages sell Data Privacy, not endpoint safeguards | Auditors and CISOs can't tick the box, so we lose our home advantage to "safer" global brands | **Compliance Evidence Pack** in every Detect+ tier: India-hosted telemetry, 180-day (CERT-In) and 1-year (DPDP) retention options, one-click **CERT-In 6-hour incident report**, a **DPDP safeguards map** (control → evidence), and a CSCRF/RBI view for BFSI | P1 | PM EDR/XDR + Compliance |
| **G3 Price and trial** | "Enquire" everywhere. 8 gated forms. No trial length. NOVA under "Home Users" | SMBs drop out, and the channel quotes ₹500–7,200 for similar packs | Publish **INR "from" prices** for Protect and Detect. **One 30-day no-card platform trial** with a defined aha moment ("first India-specific detection plus your compliance score in 24 h"). Self-serve checkout up to about 50 seats on the Quick Heal store, with partner attribution so the channel isn't bypassed | P1 | Growth PM + Channel |
| **G4 Managed outcome** | MDR available only on request. No SLA, warranty or SMB tier. The 99.9% claim has no source | Buyers without a SOC (most of our ICP) can't buy "someone watching" | **Seqrite Managed**: MDR-lite for 50–1,000 seats, per endpoint per month, with published triage and response SLAs and an RRaaS recovery commitment. Deliverable directly or by a partner through the MSSP portal | P2 | PM MDR + Services |
| **G5 Proof** | About 12 Gartner ratings. No MITRE. Unsourced stats. "1,000+ experts" vs 956 total staff. Real advantages missing from the "sets us apart" list | No trust, so we compete on price | Rewrite "What sets us apart" around **India hosting, DPDP/CERT-In evidence, INR pricing, local support, on-prem/hybrid, India threat lab**. Source or remove every stat. Run a review drive with the installed base (target 150+ Gartner reviews in 12 months). Publish an outcome case study per vertical. Consider MITRE Evaluations only when we go for large deals | P2 | PMM |
| **G6 Channel** | Consumer-heritage partners on annual licences. No MSP programme or monthly billing | Partners sell boxes, not services. MSPs choose TM or Sophos | **Seqrite MSP programme**: monthly billing in arrears, no minimums, co-branded "Seqrite Managed", deal registration, and attach incentives (the PSP renewal credit extended to module attach) | P2 | Channel |
| **G7 Story** | 17 acronyms. A catalogue. No platform name. Legacy names. Copy errors | Buyers can't work out what to buy first | Outcome-led homepage and endpoint page (the concept page): one promise, one ladder, one CTA. Remove legacy names and duplicate pages | P1 (cheap) | PMM + Web |

**Retention metric we should adopt:** *% of endpoint customers on 2+ rungs* (module attach, as CS tracks 6+ modules), plus GRR/NRR by segment.

</details>

---

## 10. Unknowns to verify internally (questions for the interview / Prachi Nayyar)

1. Where are the EPP Cloud, EDR Cloud and XDR tenants hosted (India region?), and what is the default telemetry retention period?
2. Does XDR or MDR already produce a CERT-In-format incident report?
3. What is the trial length and process today (who provisions the tenant, how fast)?
4. What share of the installed base is on-prem below EPP 6.5, and what is the migration plan to the Universal Agent?
5. Does XDR require EDR licences, and what is the current EPP → EDR/XDR attach rate?
6. What are the MDR SLAs, and how many MDR customers do we have? How many partners actively use the MSSP portal?
7. What does "1,000+ cybersecurity experts" count (partners? certified engineers?)
8. What are endpoint GRR/NRR and the renewal rate by segment, and why did enterprise fall 4% YoY in Q2 FY27 (lumpy government orders vs a weak run-rate)?

---

## Sources added in this audit (others are in the deep-dive report)
- Seqrite General Settings (console data clean-up, 7/15 days): https://docs.seqrite.com/?p=26857
- Legacy XDR URL (HawkkHunt): https://seqrite.com/hawkk/seqrite-hawkkhunt
- Legacy MDR URL (HawkkWatch): https://seqrite.com/hawkk/seqrite-hawkkwatch-mdr
- Seqrite corporate brochure (Dec 2025): https://www.seqrite.com/documents/aiss_br/SQ_BR_Corporate_1225.pdf
- Headcount 973 → 884 permanent (956 total), AR marketing line "900+": Quick Heal Annual Report FY2025-26, https://www.quickheal.co.in/documents/investors/quick-heal-annual-report-fy-2025-26.pdf
- Searches on 27 Nov 2026 for Seqrite data residency, XDR log retention and CERT-In reporting returned no public statement (so these are marked ❔).
