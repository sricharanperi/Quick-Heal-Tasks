# 09 · Site copy review: concept/src/index.html

Reviewed 6 Dec 2026 against `research_notes/Endpoint security competitive deep dive/*.md`, plus 3 targeted web checks. I did not flag proposed items (prices, trial, SLAs, India hosting, Evidence Pack, platform and step names) just because they aren't live yet. Line numbers refer to `index.html`.

**Verdict:** Most facts hold. Three items would embarrass the author in front of a Quick Heal director:
1. The page calls **35,000+** "Seqrite partners". That number is Quick Heal's mostly-consumer dealer network.
2. The **"Most chosen by regulated companies"** badge describes customer behaviour for a SKU that doesn't exist yet.
3. The **MeitY "bring it forward"** line is stale. The proposed date, 13 Nov 2026, has already passed with no notification found.

There are also two internal contradictions: who drafts the CERT-In report, and whether the trial covers "any step".

---

## 1. Fact check

| # | Claim on page (line) | Verdict | Evidence | Fix needed? |
|---|---|---|---|---|
| 1 | AV-TEST 18/18 for "Seqrite Endpoint Protection" (344) | ✅ | Feb 2026, Win 11 business test, "Seqrite Endpoint Security" 18/18 Top Product. `seqrite_products_positioning.md:294` | Optional: add the date |
| 2 | 30+ years, Pune (345) | ✅ | "30+ Years of Security Expertise" `seqrite_products_positioning.md:20`. Quick Heal is a Pune company (founded 1993) | No |
| 3 | **35,000+ "Partners across India who sell and support Seqrite"** (346) | 🔴 | Annual report: "over 35,000 partners and resellers" in a consumer context. The notes call the channel "mostly consumer-oriented". No count of enterprise partners is disclosed. `quickheal_corporate_gtm.md:95,99,110` | Yes |
| 4 | 265 million detections on Indian devices in one year (347). 265.52M across 8M+ endpoints, Oct 2024–Sep 2025 (438) | ✅ | ICTR 2026, released 5 Dec 2025. `quickheal_corporate_gtm.md:143` | No. The telemetry is mostly the Quick Heal consumer base (`:98`), so don't call it "Seqrite customers" anywhere |
| 5 | ISO 27001:2022, SOC 2 Type 2, ISO 9001:2015 (840). "Seqrite is certified…" (679) | 🟡 | Listed as **Quick Heal** certifications in AR FY26 (`quickheal_corporate_gtm.md:125`). The audit scope isn't known, e.g. whether SOC 2 covers the Seqrite cloud. The Seqrite About page also shows **ISO/IEC 27701:2019** (`seqrite_products_positioning.md:237`), which is the privacy standard and the most relevant one for DPDP. The page doesn't use it | Reword line 679 and add 27701 |
| 6 | CERT-In: 6 hours to report, 180 days of logs in India, 28 Apr 2022, s.70B(6) (357, 637–642) | ✅ | `market_india_regulation.md:186` | Minor: the 6 hours applies to "specified" incidents |
| 7 | DPDP Rules: 1 year of access logs (639) | ✅ | Safeguards include "logging and monitoring with logs retained 1 year". `market_india_regulation.md:180` | No |
| 8 | ₹250 crore "maximum penalty for failing to protect personal data" (640) | 🟡 | The ₹250 Cr cap is for failing to take **reasonable security safeguards**. `market_india_regulation.md:178` | Tighten the wording |
| 9 | 13 May 2027 for most duties, including safeguards, breach reporting and retention (418, 707) | ✅ | Rules 3, 5–16, 22, 23 from 13 May 2027. `market_india_regulation.md:179` | No |
| 10 | **"MeitY has proposed bringing the date forward, so it's worth starting early"** (708) | 🔴 stale | MeitY proposed on 23 Jan 2026 to move the date to **13 Nov 2026**. That date has passed, and no notification was found (`market_india_regulation.md:183,216`). A web check also found no notified amendment ([Chambers](https://chambers.com/articles/meity-plans-to-cut-short-dpdp-compliance-timeline-and-notify-cross-border-restrictions-for-sdfs), [India Briefing on Removal of Difficulties Order 2026](https://www.india-briefing.com/news/dpdp-removal-of-difficulties-order-2026-consent-data-audit-47274.html/)). As written, a director could ask "so is it Nov 2026 or May 2027?" | Yes |
| 11 | POSCO IPPC, "steel processing centre in India", Seqrite Endpoint Protection (427) | ✅ but old | The case study is real: EPS on **175 endpoints**, MIDC Pune, published **2018** ([PDF](https://www.seqrite.com/documents/en/case-studies/posco-case-study.pdf), [ITVAR 2018](https://itvarnews.techplusmedia.com/2018/06/06/posco-ippc-acquires-a-new-approach-towards-cybersecurity-with-seqrite-eps/)) | Optional: say "Pune" |
| 12 | InfoBeans: cloud EPP with DLP, XDR and managed service (428) | ✅ | The testimonial cites "Seqrite EPS Cloud Premium with DLP" and "Seqrite's XDR and MDR services". `seqrite_products_positioning.md:21` | It's a testimonial, not a case study. "Read the story" overstates it |
| 13 | Azizi Bank, Seqrite Endpoint Protection (429) | ✅ / 🟡 | BFSI page: Azizi Bank (EPS). `seqrite_products_positioning.md:120`. But Azizi Bank is **Afghan**. On a page built around CERT-In and DPDP, it reads as an Indian bank | See §2 |
| 14 | Remote shell in Detect (539) | 🟡 | Remote Shell appears only in the **on-prem** EPS "EDR" tier, and only on v8.6 (`seqrite_products_positioning.md:27,33`). The cloud EDR page lists isolation, process kill and offline response, not a shell (`:53`). XDR 3.0 has "Remote Script Execution" (`:60`) | Move to Respond or rename |
| 15 | Detection mapped to MITRE ATT&CK (479) | ✅ | "based on MITRE TTPs", MITRE TTP dashboard. `:53,210`. Don't let it imply MITRE *Evaluations*; there are none (`:299`) | No |
| 16 | Connectors for firewalls, email and cloud (489, 540) | ✅ category level | XDR datasheet: "third party SIEM's, firewalls, cloud protection systems, and email gateways" (`:62`). No named vendors are published (`:171`) | No, as long as no vendor logos are added |
| 17 | GoDeep.AI groups alerts into incidents (489) | ✅ | "GoDeep.AI Cross-Layer Correlation"; the FAQ calls it the engine for XDR correlation (`:59,211`) | No |
| 18 | SIA "explains each incident in plain English and suggests the next step" (371, 488) | 🟡 | SIA does exist in XDR: "Virtual Security Analyst", prebuilt prompts, deep links to incidents and playbooks (`:114`). "Suggests the next step" isn't stated. No outcome metric exists (`:219`) | Soften |
| 19 | Playbooks contain attacks automatically (489) | ✅ | "Playbook Automation using built-in functions and connectors" (`:59`) | No |
| 20 | XDR Connector "adds Detect and Respond from the cloud without new hardware… without moving your policies" (374, 512–513) | 🟡 | The connector exists: "Extended protection with cloud-powered XDR" on on-prem EPP (`:27,157`). Unverified: that it adds *EDR* (Detect) as well as XDR, that policies stay put, and which EPP versions it supports. The Universal Agent route applies only to EPP 6.5+ (`:153`) | Soften (question for a human, §2) |
| 21 | "Every Seqrite cloud product runs on the same Universal Agent and the same console" (452) | 🟡 | The docs say the Universal Agent covers "**most** of the security products": EPP, EDR/XDR, ZTNA, DP. MDM is separate (`:41,152`). Centralized Security Management is the umbrella for licences and deployment; detection work still happens in the XDR console (`:147,154`) | Say "endpoint products" |
| 22 | Old names: HawkkHunt = XDR, HawkkWatch = MDR, HawkkEye = CSM (558–563) | ✅ | HawkkEye → CSM (`:155`). HawkkWatch MDR is an add-on to HawkkHunt XDR ([datasheet](https://www.seqrite.com/documents/en/datasheets/seqrite-hawkkwatch-mdr-datasheet.pdf), [CXOToday](https://cxotoday.com/press-release/seqrite-launches-managed-detection-and-response-service-hawkkwatch-mdr-a-round-the-clock-service-for-advanced-enterprise-cybersecurity-and-fast-response/)) | No |
| 23 | Managed is run by Seqrite Labs analysts, 24×7 (780) | ✅ | MDR is delivered "by expert professionals from Seqrite Labs" (`:69`). HawkkWatch is described as 24×7 (DQIndia via search) | No |
| 24 | Partners see the console through the Seqrite MSSP portal (826) | ✅ | Multi-tenant MSSP portal (`:156`; `quickheal_corporate_gtm.md:102`) | No |
| 25 | "**certified** Seqrite partners" (825) | ❔ | No partner certification programme was verified (`quickheal_corporate_gtm.md:132`). The partner tiers are Elite, Gold and Business (`seqrite_products_positioning.md:127`) | Drop "certified" |
| 26 | Protect: anti-ransomware "with rollback" (469) | 🟡 | The POSCO case describes anti-ransomware with **automatic file backup** (link above). "Rollback" isn't Seqrite's term | "with backup and restore" |
| 27 | Installer removes other antivirus (768) | ✅ | "3rd-party AV Remover" is in the base tiers (`:30,44`) | No |
| 28 | Push the agent from AD **or Intune** (756) | ❔ | Not in the notes | Drop Intune unless confirmed |
| 29 | Incident team answers 24×7 "whether or not you're a Seqrite customer" (815) | ❔ | An emergency ransomware-recovery page exists (`:110`). 24×7 availability for non-customers isn't stated | Question for a human |
| 30 | Mobile licensed separately under Seqrite MDM (615) | ✅ | `:95` | No |
| 31 | "Seqrite is the enterprise security brand of Quick Heal Technologies Limited, Pune" (839) | ✅ | Corporate notes | No |

## 2. Overclaims a director would catch

| Risk | Where | Why it hurts | Fix (old → new) |
|---|---|---|---|
| 🔴 35,000+ "Seqrite" partners | 346 | Quick Heal staff know most of these are consumer retail dealers. It undermines every other number on the page | `Partners across India who sell and support Seqrite` → `Quick Heal channel partners across India` |
| 🔴 Invented customer behaviour | 588 badge | It describes customer behaviour for a product that doesn't exist yet. It's the one clearly made-up fact on the page | `Most chosen by regulated companies` → `Recommended for CERT-In and DPDP` |
| 🔴 Stale MeitY line | 708 | The proposed date (13 Nov 2026) has already passed. It suggests the author didn't check | `MeitY has proposed bringing the date forward, so it's worth starting early.` → `MeitY has also consulted on shortening this timeline, so check for updates and start early.` |
| 🟡 Invented customer motive | 425 | InfoBeans is a listed IT-services firm, and nothing says these customers chose Seqrite to avoid building a security team. "Banks" is plural, but there is only one bank, and it's Afghan | `Manufacturers, banks and IT firms that wanted solid protection without building a security department.` → `A few of the businesses that run Seqrite today.` |
| 🟡 None of the three customers shows Detect | 427–429 | The page pushes Detect, but the proof is EPS (two customers) and XDR/MDR (one). POSCO is a 2018 case with 175 endpoints | Lead with InfoBeans. Change the POSCO card text: `POSCO's steel processing centre in India protects its endpoints with Seqrite Endpoint Protection.` → `POSCO's steel processing centre in Pune runs Seqrite Endpoint Protection on its endpoints.` |
| 🟡 "Read the story" on testimonials | 428, 429 | InfoBeans and Azizi are testimonials, not case studies | `Read the story →` → `What they said →` (InfoBeans and Azizi only) |
| 🟡 Protect can't meet CERT-In, but the hero implies every plan does | 332 vs 544/586 | Protect keeps logs for **90 days**, but the site says CERT-In needs 180 | `keeps the records your auditor will ask for under CERT-In and DPDP` → `from the Detect plan up, keeps the endpoint records CERT-In and DPDP reviews ask for` |
| 🟡 Evidence Pack scope | 384, 660 | CERT-In's 180 days covers *all* ICT system logs (firewalls, servers, apps), not just Seqrite's endpoint logs. DPDP also covers consent and notice, which Seqrite endpoint products don't produce | `Proof that logs are kept in India for 180 days, or a year for DPDP` → `Proof that your Seqrite security logs are kept in India for 180 days, or a year for DPDP` ; `Everything your auditor asks for, in one export` → `The endpoint records your auditor asks for, in one export` |
| 🟡 Six-hour clock leaves no filing time | 800, 812 | CERT-In's 6 hours run from when *you notice* the incident. A draft delivered "within 6 h" can arrive too late to file. The home mock-up already shows a buffer (4 h 12 m left) | `If it must be reported, the CERT-In report is drafted in time for you to file.` → `If it must be reported, you get a draft CERT-In report within 4 hours, leaving time to file.` ; flow step 4 `Within 6 hours` → `Within 4 hours`, and `CERT-In report drafted, files restored where possible, and the gap that let it in closed.` → `CERT-In report drafted. Clean-up and restore follow, with a written summary.` |
| 🟡 SLA step-change | 798 | Seqrite's own HawkkWatch datasheet sets a **6-hour** response target for medium and high incidents. A 30-minute pick-up is a 12× improvement, and a director will ask about analyst capacity at ₹1,500/device/yr over Respond (see §4) | Keep (it's the recommendation), but prepare the answer |
| 🟡 Data never leaves India | 678, 683 | "Processing and backups, all within India" and "don't leave the country for analysis" go beyond storage. Cloud sandbox, threat intel lookups and the SIA GenAI model may process data elsewhere, and SIA data residency isn't documented (`seqrite_products_positioning.md:223`) | `They don't leave the country for analysis.` → delete ; `Storage, processing and backups, all within India` → `Stored and backed up in India` |
| 🟡 Undercuts our own Protect | 359 | Seqrite markets GoDeep.AI behaviour blocking (`:26`). Saying antivirus only "stops what it recognises" sells it short | `Antivirus stops what it recognises.` → `Antivirus blocks most attacks, but not all of them.` |
| 🟡 Unsourced stat | 355 | No source supports "Most companies under 1,000 people don't [have anyone watching]" | `Most companies under 1,000 people don't.` → `Many mid-sized companies don't.` |
| 🟡 Unsourced stat | 756 | "Most teams cover their first devices in under an hour" | → `You can cover your first devices in under an hour.` |

## 3. Copy that sounds AI-written or like a brochure (12)

| # | Line | Old | New |
|---|---|---|---|
| 1 | 352 | `Start where you are` / `What brought you here today?` | `Why people come to Seqrite` / `Which of these sounds like you?` |
| 2 | 451 | `One agent. One console. Four steps you switch on when you need them.` | `Add detection, XDR or a managed service without changing the agent.` |
| 3 | 631 | `Both rules ask the same thing in different words: protect the data, notice when something goes wrong, and be able to prove it.` | `CERT-In and DPDP overlap. Both want you to protect data, spot incidents and keep records that prove it.` |
| 4 | 382 | `When the auditor asks, you send one file` | `One export for your auditor` |
| 5 | 383 | `It's built from what Seqrite already records, so there's nothing to fill in by hand.` | `Most of it fills in from what Seqrite already records.` |
| 6 | 414 | `Built in India, for Indian rules` | `An Indian company, with data kept in India` |
| 7 | 575 | `Prices in rupees, <span>on the page</span>` | `Pricing, <span>per device, in rupees</span>` |
| 8 | 832 | `A 30-minute call with one of our analysts. We'll look at your set-up, not read you a script.` | `A 30-minute call with an analyst about your set-up.` |
| 9 | 899 (score text) | `There is work to do, and that is normal.` | `You have a few gaps to close.` |
| 10 | 713 | `A sensible order of work` | `Suggested order` |
| 11 | 755 | `Your Detect console, already set up with sensible default policies.` | `Your Detect console, with default policies already on.` |
| 12 | 779 | `Our analysts watch your network, so your IT team doesn't have to at 2 a.m.` | `Our analysts watch your alerts around the clock, so your IT team doesn't have to.` |

## 4. Internal consistency

| Item | Where | Status | Fix (old → new) |
|---|---|---|---|
| Prices: Protect ₹1,999, Detect ₹3,499, Respond ₹5,499, Managed ₹6,999/yr or ₹649/mo | 369–372, 467–497, 585–599 | ✅ match. Monthly × 12 is 7–11% above yearly on every plan | On the home strip, Managed alone is quoted per month (372, 497). For a like-for-like comparison: `From ₹649 / device / month` → `From ₹6,999 / device / year` (or keep both: `₹6,999 / year or ₹649 / month`) |
| 🔴 Who drafts the CERT-In report | Table 546 (Managed only) vs 384, 663, 898 (Detect and up, via Evidence Pack) | Contradiction | Table row `CERT-In report drafted for you` → `CERT-In report checked and drafted by Seqrite analysts`. Then add a row `CERT-In report template (auto-filled)` with ✓ for Detect, Respond and Managed |
| 🔴 Trial scope | 623 `Try any step free for 30 days` vs 444, 743, 767 (Detect, with Respond optional) | Contradiction. Managed can't be trialled | `Try any step free for 30 days` → `Try Detect free for 30 days` |
| 🟡 Retention options | 544/586 (90 / 365) vs 679 (90 / 180 / 1 year) | No plan offers 180 days | `Retention you choose: 90 days, 180 days or 1 year` → `90 days on Protect, 1 year from Detect up` |
| 🟡 Isolation and approval | 405, 810 (analyst isolates first) vs 499 (`on your approval`) | Contradiction | `Device isolation and clean-up on your approval` → `Laptops isolated straight away; server actions and clean-up on your approval` |
| 🟡 Console ready time | 444, 747 (`within 24 hours`) vs 606 (`ready the same day`) | Minor | `Your console is ready the same day.` → `Your console is ready within 24 hours.` |
| 🟡 "No sales call" vs required mobile number | 729 vs 741 | Fine (743 says "we won't call"), but making the field optional strengthens the promise | Make Mobile optional, or label it `Mobile number (for login alerts)` |
| 🟡 "Buy online up to 100 devices" for every plan | 576, 606 vs 602 (Managed = `Talk to us`) | Minor | `Buy online for up to 100 devices` → `Buy Protect, Detect or Respond online for up to 100 devices` |
| Minimums: 5 (Protect, Detect), 25 (Respond, Managed); trial 25 devices | 585–599, 730 | ✅ consistent | No |
| SLA 30 min / 2 h / 6 h | 406, 499, 601, 798–800, 810–812 | ✅ consistent (see §2 on 6 h → 4 h) | If changed, change it at all three places: 800, 812, and the 6-hour ticks |
| Notice period: 30 days, billed monthly | 406, 826 | ✅ | No |
| Trial end: 7-day grace, data deleted 30 days later | 619, 770 | ✅ consistent | No |
| Six questions / "2-minute check" | 568, 690 | ✅ | No |
| 🟡 Broken CTA | 832 `Book a call` → `href="#/trial"` | The link goes to the trial form, not a call booking | Point it at a contact form, or relabel it `Start free trial` |
| 🟡 Name inconsistency | 344 "Seqrite Endpoint Protection" vs the AV-TEST entry "Seqrite Endpoint Security" | Minor | `AV-TEST score for Seqrite Endpoint Protection` → `AV-TEST score, February 2026 (Seqrite Endpoint Security)` |
| Certification line | 679 | See §1 #5 | `Seqrite is certified for ISO 27001:2022 and SOC 2 Type 2` → `Quick Heal holds ISO 27001:2022, ISO 27701 and SOC 2 Type 2 certifications` |

## 5. Questions only a human can answer

1. **Do Quick Heal's SOC 2 Type 2 and ISO 27001 cover the Seqrite cloud?** If not, line 679 must name the company, not the product.
2. **Does the XDR Connector add EDR (Detect) as well as XDR, and from which EPS version?** If it's XDR only or 8.6+ only, lines 374 and 512 need the version and "Respond" only.
3. **Is there a 24×7 incident line open to non-customers?** If not, rewrite line 815 as `Our incident team can help, whether or not you're a Seqrite customer.`
4. **Keep Azizi Bank?** It's true, but it's Afghan on an India-compliance page. You could swap it for an Indian BFSI or government name if one is publishable.

Sources (web checks): [Chambers – MeitY DPDP timeline proposal](https://chambers.com/articles/meity-plans-to-cut-short-dpdp-compliance-timeline-and-notify-cross-border-restrictions-for-sdfs) · [India Briefing – DPDP Removal of Difficulties Order 2026](https://www.india-briefing.com/news/dpdp-removal-of-difficulties-order-2026-consent-data-audit-47274.html/) · [Seqrite HawkkWatch MDR datasheet](https://www.seqrite.com/documents/en/datasheets/seqrite-hawkkwatch-mdr-datasheet.pdf) · [CXOToday – HawkkWatch launch](https://cxotoday.com/press-release/seqrite-launches-managed-detection-and-response-service-hawkkwatch-mdr-a-round-the-clock-service-for-advanced-enterprise-cybersecurity-and-fast-response/) · [Seqrite POSCO IPPC case study](https://www.seqrite.com/documents/en/case-studies/posco-case-study.pdf) · [ITVAR News 2018 – POSCO IPPC](https://itvarnews.techplusmedia.com/2018/06/06/posco-ippc-acquires-a-new-approach-towards-cybersecurity-with-seqrite-eps/)
