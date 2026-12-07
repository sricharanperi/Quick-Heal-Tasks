# Seqrite website redesign: copy notes (not part of the site)

The site in `index.html` is written as if Seqrite had adopted our recommendation. Nothing on the page is labelled. This file records what is real, what is proposed, and why. Use it to answer questions; don't show it.

## Voice rules used
- Seqrite talking to an Indian IT head. Short sentences, concrete nouns, rupees, regulations by name.
- Say what happens, not how good it is. No "AI-driven", "next-gen", "seamless", "robust", "empower", "unlock", "leverage", "best-in-class", "threat landscape", "Whether you're…".
- No invented stats, quotes or customer details. "1,000+ experts" is not used (our filing says 956 staff).
- The banned-word scan of the built page is clean.

## Proposed (our recommendation, shown as if live)
| Item | On the site | Basis |
|---|---|---|
| Platform name | Seqrite Endpoint Platform; steps Protect / Detect / Respond / Managed | Deck recommendation (one named platform, four rungs) |
| Protect | ₹1,999 / device / year, min 5 | EPP Cloud Premium is $24.99/yr on AWS Marketplace (≈₹2,100). NOVA Lite is ₹15,000 (pack) |
| Detect | ₹3,499 / device / year, min 5 | Well under CrowdStrike Falcon Enterprise ($184.99 ≈ ₹16k), which adds EDR |
| Respond | ₹5,499 / device / year, min 25 | Above Detect; still under CrowdStrike's EDR tier |
| Managed | ₹6,999 / yr or ₹649 / month, min 25 | About ₹1,500 over Respond for 24×7 cover; monthly is ~11% higher than yearly |
| Monthly prices | ₹179 / ₹319 / ₹499 / ₹649 | ×12 is 7–11% above yearly |
| Buy online | Up to 100 devices (Protect, Detect, Respond) | Matches the CrowdStrike Falcon Go self-serve cap |
| Trial | 30 days, Detect, up to 25 devices, no card, console within 24 h | Deck: one 30-day no-card trial, value in 24 h |
| Managed SLA | 30 min pick-up, 2 h call, CERT-In draft in 4 h | Our proposal. Seqrite's own HawkkWatch datasheet says a 6-hour response target, so be ready for capacity questions |
| Data location | Logs stored and backed up in India | Recommended "publish where data lives". Actual hosting is unknown publicly |
| Log retention | 90 days on Protect, 365 days from Detect up | CERT-In 180 days in India; DPDP 1 year |
| Evidence Pack | CERT-In template from Detect up; analyst-drafted report on Managed | Deck concept |
| Readiness check, countdown | Interactive | DPDP duties from 13 May 2027 |

## Real facts used (with source)
- AV-TEST 18/18, Feb 2026 (Seqrite Endpoint Security); AV-TEST Top Product badge: AR FY25, notes `seqrite_products_positioning.md`
- 30+ years, Pune; Quick Heal channel partners 35,000+: AR FY25/FY26
- India Cyber Threat Report 2026: 265.52M detections across 8M+ endpoints, Oct 2024–Sep 2025 (CXOToday, report PDF)
- Quick Heal ISO 27001:2022, ISO 27701, SOC 2 Type 2, ISO 9001:2015: AR FY26, seqrite.com/about
- CERT-In Directions 28 Apr 2022: 6-hour reporting, 180 days of logs in India
- DPDP Rules 2025: duties from 13 May 2027; MeitY consulted on shortening the timeline (Jan 2026); penalty up to ₹250 crore for failing to take reasonable security safeguards
- Customers: InfoBeans (EPS Cloud Premium with DLP, XDR and MDR, testimonial), POSCO IPPC Pune (EPS case study, 2018), Fabtech (EPS case study and testimonial)
- Product facts: Universal Agent, Centralized Security Management (formerly HawkkEye), XDR Connector, MSSP portal, SIA, GoDeep.AI, MITRE ATT&CK mapping. Old names HawkkHunt → XDR, HawkkWatch → MDR

## Open questions only Quick Heal can answer
1. Does SOC 2 / ISO 27001 scope cover the Seqrite cloud?
2. Does the XDR Connector add EDR as well as XDR, and from which EPS version?
3. Is there a 24×7 incident line for non-customers?
4. Where is Seqrite cloud data hosted today, and for how long?

Full fact check: `research/09_site_copy_review.md`.
