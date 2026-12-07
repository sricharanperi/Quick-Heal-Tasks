are 

# Seqrite (Quick Heal enterprise): endpoint portfolio, connection ladder, packaging and storytelling

Method note: All seqrite.com pages below were fetched directly (raw HTML, 26 Nov 2026) from the URLs listed in the site's own sitemap (https://www.seqrite.com/product-sitemap.xml, https://www.seqrite.com/page-sitemap.xml) and llms.txt (https://www.seqrite.com/llms.txt). Tier tables were read from the HTML `class="available"` / `class="not-available"` cell markers, so tier contents are exact. Third-party review and test data came from web search and is flagged where it couldn't be checked against the live page.

## 1. Portfolio map: every endpoint-related product, page by page (hero, CTAs, features, tiers, deployment)

### Takeaway

Seqrite sells about 16 named products/services on one site. On-prem EPP has 5 tiers and EPP Cloud has 3. EDR comes in on-prem and cloud versions, and XDR (v3.0, Apr 2026) carries the SIA GenAI assistant. MDR is XDR plus Seqrite Labs analysts. ZTNA, Data Privacy (enterprise) and NOVA (SMB packs) are separate products. MDM, BYOD, Malware Analysis Platform, Threat Intel, DRPS and RRaaS round out the list. No product page shows a price. Every product has "Request a Demo", and only eight (EPP Cloud, EDR, XDR, ZTNA, Data Privacy, MDM, BYOD, MAP) also have a "Try Now" trial form.

### Cited Findings

**Homepage** — https://www.seqrite.com/

- Title: "Seqrite: AI-Driven Enterprise Cybersecurity Solutions". H1: "AI-Driven Cybersecurity on a Single, Unified Platform". The first H2 is SIA: "SIA - Your Virtual AI Security Analyst" / "Harness the Power of Gen AI to Simplify Security and Accelerate Response." — https://www.seqrite.com/
- H2 "We Protect Your Organization Anywhere, Anytime" — "AI-driven protection across endpoints, networks, cloud, and hybrid environments… without fragmented tools or alert fatigue." It is followed by 13 product cards in this order: Endpoint Protection, EDR, XDR, ZTNA, Data Privacy, MDM, BYOD, MDR, Malware Analysis Platform, Threat Intel, SOHO Total Edition, DRPS, RRaaS. Each card has "Know More" plus "Request A Demo" (MDR: "Contact Sales"; SOHO: no demo CTA). — https://www.seqrite.com/
- GoDeep.AI band: "Revolutionizing Cybersecurity with AI… deep learning, behavioral analysis, and predictive analytics… all within a single, adaptive platform." — https://www.seqrite.com/
- "What Sets us Apart?": "Flexible Cloud and On-Prem Solutions", "Patented AI/ML-Driven Technology", "Intel From One of the Largest Malware Lab", "Robust On-Ground Customer Support", "Single, Unified Security Platform", "30+ Years of Security Expertise", "1,000+ Cybersecurity Experts". — https://www.seqrite.com/
- Content blocks: blog (e.g., Qilin ransomware reverse-engineering, 6 Nov 2026), India Cyber Threat Report 2026/2025, whitepapers, case studies (Stellarix/HawkkProtect ZTUA, NSAIL DLP, POSCO IPPC EPS, Fabtech EPS) and 4 named testimonials (Fabtech, Azizi Bank, Suyati Technologies, InfoBeans). The InfoBeans testimonial cites "Seqrite's XDR and MDR services" and "Seqrite EPS Cloud Premium with DLP". — https://www.seqrite.com/

**Endpoint Protection (on-prem; also called EPS)** — https://www.seqrite.com/endpoint-protection/

- H1 "Seqrite Endpoint Protection", sub "Best-in-Class Protection Against Ransomware, Malware, and Advanced Threats." CTA: "Request A Demo" only, with no trial. Proof badge: "Top Score in AV-TEST's Advanced Threat Protection Test for Unrivalled Defence Against Data Stealers and Ransomware Techniques". — https://www.seqrite.com/endpoint-protection/
- Pillars: ML-Driven Threat Detection; Unified Endpoint Management; Control Device Access; Isolate and Recover; Gain Insights. "GoDeep.AI-Powered: …real-time malware detection, behavior blocking, DNA Scan, and ransomware defense." — same URL
- Features marked "New": Remote Shell*, DLP Shadow Copy*, Secure API, XDR Connector ("Extended protection with cloud-powered XDR for enhanced threat detection and centralized visibility"). Other features: Multi-Site Management (HA, multi-server, SSO), Application Control safelist/blocklist, Google/YouTube Access Controller, Enterprise File Search, File Sandboxing (integrates with "Seqrite Cloud Sandbox"), DLP & Patch Management, File Activity Monitor, IDS/IPS, Virtual Patching, Centralized Quarantine, "inbuilt EDR", cross-platform "Windows, Mac, and Linux". "*Only available for v8.6". — same URL
- **Tiers: SME, Business, Total, Enterprise Suite, EDR** (all CTAs say "Enquire"). From the HTML table:
  - SME: All Core Protection (Antivirus, IDS/IPS, Email, Phishing, Browsing, SMS Notification, Vulnerability Scan, Roaming Platform, Firewall), Anti Ransomware, Multi-Site Management, Centralized Quarantine Management.
  - Business adds: Asset Management, Web Filtering, Advanced Device Control, SIEM Integration, 3rd-Party AV Remover. DLP and File Sandboxing are add-ons.
  - Total adds: Application Control (blocklist and safelist), File Activity Monitoring, Patch Management. DLP and Sandboxing are add-ons.
  - Enterprise Suite adds: YouTube/Google/Microsoft Access Control, Disk Encryption Mgmt, Secure API, and DLP included. Sandboxing is an add-on.
  - EDR adds: Rapid Query to Endpoints, Automated IoC Search, Realtime IoC Search, Enterprise File Search, Remote Shell. Sandboxing is an add-on.
    — https://www.seqrite.com/endpoint-protection/
- A near-duplicate legacy URL, "Seqrite Endpoint Security" (/endpoint-security/), carries the same SME→EDR table plus a "Migration from EPS v7.6" feature. — https://www.seqrite.com/endpoint-security/
- An EPP 8.4 on-prem Admin Guide is published on docs. — https://docs.seqrite.com/wp-content/uploads/2025/10/EPP-8.4_Admin-Guide.pdf

**Endpoint Protection Cloud** — https://www.seqrite.com/endpoint-protection-cloud/

- H1 "Seqrite Endpoint Protection Cloud", sub "Comprehensive Cloud Based Endpoint Protection to Stop Advanced Cyber Threats with Ease." CTAs: "Request A Demo" and "Try Now". The same AV-TEST badge appears. — same URL
- Key line: "**Seqrite Universal Agent Integration** — Single deployment workflow for EPP + EDR/XDR + ZTNA + DP, which reduces complexity and speeds time-to-protection." Other features: Browser Security Controls, Microsoft Access Controller, Remote wipe, CQM with sandbox, CVE-specific Virtual Patch, BitLocker Encryption Mgmt, DLP with "multi-channel watermarking", IDS/IPS, Advanced Device Control. — same URL
- Copy error: the "Patch Management" card on the cloud page reuses the App Control text ("Enforce Zero Trust application access, customize permissions by OS…"). — same URL
- **Tiers: Standard / Advanced / Premium** (CTAs "Enquire"):
  - Standard: Antivirus, Anti-Ransomware, Email Protection, IDS/IPS, Firewall, Browsing, Phishing, 3rd-party AV Remover, Vulnerability Scan, SIEM Integration, Virtual Patch, CQM.
  - Advanced adds: Spam Protection, Web Filtering, Advanced Device Control, App Control blocklist/safelist. DLP and File Sandboxing are "Add On Pack".
  - Premium adds: Disk Encryption, Asset Management, Tune-up, YouTube/Google/Microsoft Access Controllers, Patch Management. DLP and Sandboxing are still add-on packs.
    — https://www.seqrite.com/endpoint-protection-cloud/
- The trial page is pitched at the SMB: "Simplified, Cloud-Based Security for Your Growing Business". The gated form asks for Name, Work Email, Phone, Company and Country/State/City, with reCAPTCHA. — https://www.seqrite.com/epp-cloud-trial/ ; form fields observed in https://www.seqrite.com/xdr-trial/

**EDR** — https://www.seqrite.com/endpoint-detection-response-edr/

- H1 "Seqrite EDR", sub "Prevent Threats, Ransomware, and Data theft with Precision." CTAs: "Request a Demo" and "Try Now". — same URL
- "Seqrite EDR (available in both on-premise and cloud-native versions)". Detection works "based on MITRE TTPs and custom rules" and "Correlates alerts together into event chains". Response includes isolation and process kill, "Offline response", "Investigation workbench", "Personalized Rule Builder", and a dashboard with "MITRE TTP alignment". IOC lookup uses Seqrite Threat Intel. "Seamlessly integrate with all SIEM solutions." — same URL
- EDR Cloud datasheet OS support: Windows 7, 8, 8.1, 10, 11; macOS 10.15 Catalina and later; Linux Debian family (Debian, Ubuntu, Mint). On-prem server requirement: "Requires 2 Servers – Ubuntu 22.04 LTS… Worker machine: 64 Core, 128 GB, 16 TB… Master machine: 4 Core, 8 GB, 500 GB". — https://www.seqrite.com/documents/en/datasheets/seqrite-edr-cloud-datasheet.pdf (same PDF; the heavy on-prem spec also implies a high entry cost for on-prem EDR)

**XDR (current release 3.0)** — https://www.seqrite.com/extended-detection-and-response-xdr/

- H1 "Seqrite XDR", sub "Identify, Investigate, and Respond to Advanced Cyber Threats at Scale." CTAs: "Request a Demo" and "Try Now". H2 "Transform Security into Business Success". — same URL
- Claims: "40-70% fewer false positives than traditional SIEM threat analytics"; "50% fewer SOC resources"; "GoDeep.AI Cross-Layer Correlation"; MITRE ATT&CK classification; Playbook Automation "using built-in functions and connectors"; dashboard shows "analyst workload and ROI"; "single-vendor solution". — same URL
- The page itself never says "XDR 3.0". Version 3.0 appears only in release notes dated 17 Apr 2026. New in 3.0: "Enhanced Threat Detection Capabilities" (correlation "across endpoints and integrated security sources", "Integration with our Seqrite Threat Intel"), "Revamped Dashboard Experience", "Remote Script Execution" from incidents, and "Reduction of excessive low-impact alerts from certain integrations". Not supported: macOS Mojave, CentOS. — https://docs.seqrite.com/wp-content/uploads/2026/04/Seqrite_XDR_3.0_Release-Notes_External.pdf
- An earlier 3.0 notes file (Dec 2025) reportedly lists "New Detection Architecture Support (Greenfield Customers)". This comes from a search snippet only and wasn't opened. — https://docs.seqrite.com/wp-content/uploads/2025/12/Seqrite_XDR_3.0_Release-Notes_External.pdf
- The XDR datasheet shows inputs from Seqrite ZTNA, Data Privacy, Centralized Security Management, Endpoint Protection and EMM, plus "Events from third party SIEM's, firewalls, cloud protection systems, and email gateways" into a "Queryable data lake". It claims auto-triage cuts "human resource needs by at least 30%", "alert volume is reduced by over 50%", and that "the human first responder is made completely redundant". It also describes how "the MSSP [performs] Managed Detection and Response with 50% resource reduction". — https://www.seqrite.com/documents/en/datasheets/extended-detection-and-response-xdr-datasheet.pdf
- XDR FAQ: "XDR doesn't replace EDR but extends it". XDR is "the technology platform" and MDR is "the managed service". — https://www.seqrite.com/seqrite-xdr-faqs/
- Docs: "Seqrite XDR complements Seqrite Endpoint Protection Cloud, by adding the detection layer". Taken from search-result snippets of docs.seqrite.com, e.g. https://docs.seqrite.com/?p=21485

**MDR** — https://www.seqrite.com/managed-detection-and-response-mdr/

- H1 "Seqrite MDR", sub "Augment AI-powered threat detection, investigation, and response coupled with deep human expertise." CTA: "Contact Our Expert" only. — same URL
- Runs on Seqrite XDR ("Acts promptly on suspicious activities reported in Seqrite XDR… strict SLAs"), delivered "remotely by expert professionals from Seqrite Labs". Includes RCA reports, daily threat hunting, "Detailed Monthly Reports", "Qualify for Cyber Insurance", and "seamless integration… with your existing cybersecurity tools via our Connector technology". Automated tools are claimed to boast "a 99.9% success rate", with no source given. — same URL

**ZTNA (formerly HawkkProtect / ZTUA)** — https://www.seqrite.com/zero-trust-network-access-ztna/

- H1 "Seqrite ZTNA", sub "Secure Access to Enterprise Applications across Borderless Workspaces." CTAs: Demo, "Try Now", "Watch Video". "SaaS-delivered platform", with a VPN vs ZTNA comparison table. — same URL
- Features: "Seamless Agent-Based and Agentless Connectivity", device posture checks and user-device binding, tag-based policy, "Built-In Security Enhancements: WAF, Firewall, & DDoS Mitigation", Local User Management, audit. — same URL
- The datasheet adds an App Connector, connector groups, Layer-7 firewall, and IdP integration (e.g., Google Workspace). — https://www.seqrite.com/documents/en/datasheets/seqrite-ztna-datasheet.pdf
- The legacy name is still visible: a homepage case study says "SEQRITE HawkkProtect ZTUA". — https://www.seqrite.com/

**Data Privacy (enterprise) and DPDP Compliance** — https://www.seqrite.com/data-privacy/ ; https://www.seqrite.com/dpdp-act-and-compliance-solutions/

- Data Privacy: H1 "Seqrite Data Privacy". Urgency banner: "DPDPA Implementation Countdown Has Begun". Capabilities: discovery and classification, tokenization and encryption, consent and preference management, cookie consent, privacy risk assessment, data principal rights, breach notifications, "Native Platform Integrations". Covers "DPDPA, GDPR, and CCPA". CTAs: Demo and Try Now. — https://www.seqrite.com/data-privacy/
- DPDP page: H1 "Seqrite DPDP Act Compliance Solution", sub "Simplify DPDP compliance, reduce risks & safeguard personal data." CTA "Talk To A Compliance Expert". It says businesses "should target to achieve full compliance before May 2027 Deadline." — https://www.seqrite.com/dpdp-act-and-compliance-solutions/

**NOVA Data Privacy (SMB)** — https://www.seqrite.com/seqrite-nova-data-privacy/

- H1 "Seqrite NOVA Data Privacy", sub "Fastrack Your DPDP compliance with Enterprise-grade privacy for SOHO, SMBs, and mid-sized businesses." CTA "Get started with NOVA". Claims AI translation of consent text into "23 Indian languages". — same URL
- **Packs** (each with "Explore" and datasheet; enquiry forms only on seqrite.com):
  - Lite: "Build your compliance foundation." Endpoint protection, endpoint data discovery, classification, DLP policy controls.
  - Essentials: "Put core privacy controls to work." Adds connected sources, data movement control, customer consent, cookie consent.
  - Professional: "Manage privacy as your business grows." Adds higher consent volumes, multiple websites, Data Principal Access Requests.
    — same URL; datasheets at https://seqrite.com/documents/en/datasheets/seqrite-nova-data-privacy-lite-datasheet.pdf (also essentials and professional)
- **NOVA Lite is the one Seqrite-branded business product sold self-serve.** quickheal.co.in has a product page with a "Buy" button, filed under "Home Users". Its schema.org offer shows `"price": "15000.00"`, INR, InStock, with options for 1 or 2 users and 1 or 3 years. The page title is "Seqrite NOVA Data Privacy Lite for DPDPA Compliance". The base configuration the ₹15,000 refers to couldn't be confirmed. — https://www.quickheal.co.in/seqrite-nova

**MDM and BYOD** — https://www.seqrite.com/mobile-device-management-mdm/ ; https://www.seqrite.com/mobile-byod/

- MDM: "Seqrite MDM is now an Android Enterprise Silver Partner" and "Android Enterprise Recommended". Covers company-owned Android and iOS devices: zero-touch enrolment, kiosk mode, enterprise app store, virtual fencing, built-in AV, remote wipe. CTAs: Demo and Try Now. — MDM URL
- BYOD: "Privacy-First BYOD Management". Container-style app with secure browser, SSO, DLP, "Intelligent Camera", remote wipe, conditional email access. CTAs: Demo and Try Now. — BYOD URL
- The docs and partner page still use the umbrella name "Enterprise Mobility Management (EMM)". — https://www.seqrite.com/partner-program/

**SOHO Total Edition** — https://www.seqrite.com/soho-total-edition/

- H1 "SOHO Total Edition", H2 "Enterprise Grade Security for Small Business". The homepage card says "Secure Your Small Office Like a Fortune 500 – Without the Cost or Complexity." Copy is problem-led, pairing plain-language threats with "How SOHO Total Edition helps". Features: App Control, Disk Encryption, Device Control, Asset Mgmt, YouTube Controller, Vulnerability Scan, Web Filtering. Why-buy points: "Plug & Play… Deploy in minutes, no IT expertise needed", "Flexible Licensing", "24/7 Support". Tagline "Simple | Smart | Secure". There is no demo or trial CTA, only a datasheet. — same URL
- Offered as both "SOHO Total Edition - On Premise" and "SOHO Total Edition - Cloud", using the "EPP Cloud Client". — https://www.seqrite.com/documents/en/datasheets/soho-total-edition-datasheet.pdf
- quickheal.co.in's consumer homepage links to the SOHO page, a cross-sell bridge from consumer to SMB. — https://www.quickheal.co.in/

**Malware Analysis Platform, Threat Intel, DRPS, RRaaS**

- MAP: "Unleash Proactive Defense with Deep Malware Insights." Sandbox with multi-stage analysis, powered by Seqrite Labs. CTAs: Demo and Trial. — https://www.seqrite.com/malware-analysis-platform/
- Threat Intel: "Driving enterprise security with unrivaled threat intelligence." Stats: "3000+ Malware Families Analysed", "1500+ Threat Actor Groups Tracked" ("as of March 2026"), "99.5% monthly uptime". CTA: Demo. — https://www.seqrite.com/threat-intel/
- DRPS: "Defense for the Reputation You've Built". Claims "listed as a preferred vendor by Gartner for Disinformation Security… on Emerging Tech Impact Radar India report". "We propose a tailored Seqrite DRPS plan." — https://www.seqrite.com/seqrite-digital-risk-protection-services-drps/
- RRaaS: "Recover fast. Restore trust. Resume business." Claims "Zero Ransom Payments" and recovery downtime cut "from days/weeks to hours (scale dependent)". CTA "Talk To Expert". There is also a separate emergency page. — https://www.seqrite.com/seqrite-ransomware-recovery-as-a-services-rraas/ ; https://www.seqrite.com/emergency-ransomware-recovery/

**AI layer: SIA and GoDeep.AI**

- SIA: H1 "SIA – Seqrite Intelligent Assistant". "Your Virtual Security Analyst"; "Prebuilt and conversational prompts"; "Deep-link to incidents, rules and playbooks across platforms"; "No special training required"; "Bookmark sessions". CTA: Demo. — https://www.seqrite.com/sia/
- SIA launched for XDR users and is to be "rolled out across Seqrite's comprehensive suite" (per the press release; wording from a search snippet). — https://www.seqrite.com/newsroom/seqrite-introduces-sia-an-ai-powered-virtual-security-analyst-to-boost-cybersecurity-efficiency/
- GoDeep.AI: "The AI Engine Powering Seqrite". It is the "shared intelligence foundation" across EPP, EDR, XDR, Data Privacy (OCR-based PII detection, "synthetic data"), MAP and TI. Tagline: "With GoDeep.AI, your cybersecurity now plays offense." — https://www.seqrite.com/godeep-ai/

**Vertical pages** (all CTAs "Talk to an Expert" or "Connect with Us"; no product-specific bundles)

- BFSI: "Infuse Digital Trust and Security in Every Transaction". Proof: Dhanush Infotech (mSuite), Azizi Bank (EPS), "A Leading Bank" (red team). — https://www.seqrite.com/solution/bfsi-industry-cybersecurity/
- Government: "Fortify Critical Infrastructure…"; "Safeguard Digital Sovereignty with Seqrite"; PWD Dehradun case. — https://www.seqrite.com/solution/government-industry-cybersecurity/
- Manufacturing: "Boost Cyber Resilience and Maintain Operational Continuity". Cases: POSCO IPPC, NSAIL, INGA Labs (UTM, a discontinued line), Gadre Marine, Fabtech, Emami Cement. — https://www.seqrite.com/solution/manufacturing-industry-cybersecurity/
- Education: "Comprehensively Protect Your Student Data and Learning Ecosystem". Healthcare: "Proactively Secure Patient Data and Healthcare Operations". ITeS: "Keep Your Digital Operations secure with Future-Proof Cybersecurity Solutions". — https://www.seqrite.com/solution/education-industry-cybersecurity/ ; https://www.seqrite.com/solution/healthcare-industry-cybersecurity/ ; https://www.seqrite.com/solution/ites-industry-cybersecurity/

**Partners**

- Three tiers: "Seqrite Elite Partner", "Seqrite Gold Partner", "Seqrite Business Partner" (Business tier gets "demo licenses, rebate programs"). Partner pitch points include "AV-Test Certified Solutions" and "Predictable Revenue Model". — https://www.seqrite.com/partner-program/
- Separate pages: LATAM partner page (https://www.seqrite.com/partner-with-us-latam/) and a partner locator (https://www.seqrite.com/locate-partner/).

### Inferences

- The tier ladders are feature-gated "good/better/best" bundles aimed at SMB and mid-market IT admins. Content controls (YouTube/Google access) sit in premium tiers, which signals Indian SMB productivity buyers more than SOC teams.
- On-prem tops out at "EDR" as an EPP tier, while cloud EDR is a separate product. That makes the EPP→EDR step blurry: EDR is both a tier and a product.
- SOHO Total Edition and NOVA show a newer, clearer SMB storytelling style (problem/solution, plain language, packs). The enterprise pages still read as feature catalogues.

### Gaps

- No product page lists prices, seat minimums or term lengths.
- The EPP on-prem OS list (exact Windows/macOS/Linux versions) wasn't extracted from the EPP datasheet text. The EDR Cloud datasheet lists versions.
- MDM, BYOD, MAP and TI tiers: none are published.
- XDR 3.0 marketing launch date and press release: not found. Only release notes exist.

## 2. Connection ladder (EPP → EDR → XDR → MDR → ZTNA/Data Privacy): agent, console, MSSP

### Takeaway

The ladder works on three layers. A single **Seqrite Universal Agent** (cloud products) deploys EPP, EDR/XDR, ZTNA and Data Privacy. **Seqrite Centralized Security Management** (formerly HawkkEye) is the cloud umbrella console for licences, users and deployment. The multi-tenant **Seqrite MSSP portal** sits above that for partners. On-prem EPP joins via the "XDR Connector". MDR is a service layered on XDR. The site states this unification only in scattered single lines. No page draws the path for a buyer.

### Cited Findings

- EPP Cloud: "Seqrite Universal Agent Integration — Single deployment workflow for EPP + EDR/XDR + ZTNA + DP". — https://www.seqrite.com/endpoint-protection-cloud/
- Docs: "Seqrite Universal Agent is a unified Agent for most of the security products from Seqrite… helps to manage the lifecycle of the features and product that you have subscribed for." From a search snippet. — https://docs.seqrite.com/?p=21485
- The Centralized Security Management Deployment page installs Universal Agents for "Seqrite ZTNA, Seqrite Data Privacy, Seqrite XDR, Seqrite EDR or Seqrite EPP". EPP via this route applies only to customers on EPP 6.5 or later (search snippet). — https://docs.seqrite.com/docs/seqrite-centralized-security-management/deployment/
- Centralized Security Management "enables to integrate any of the Seqrite products including Seqrite Endpoint Protection Cloud, Seqrite Enterprise Mobility Management, Seqrite ZTNA, Seqrite Data Privacy, and Seqrite XDR". After integration, user and licence management move out of the EPS console into it. — https://docs.seqrite.com/?p=18579 ; datasheet https://www.seqrite.com/documents/en/datasheets/seqrite-centralized-security-management-datasheet.pdf (search snippets)
- The legacy name HawkkEye still resolves: "Security made simple with enterprise-grade Centralized Security Management". — https://www.seqrite.com/hawkk/seqrite-hawkkeye
- MSSP: "Seqrite MSSP empowers managing multi-tenant Seqrite Centralized Security Management deployments with any combination of Seqrite products". If a partner registers on the customer's behalf, deployment goes through the MSSP portal. — https://docs.seqrite.com/?p=18579 ; https://www.seqrite.com/documents/en/datasheets/seqrite-mssp-portal-datasheet.pdf ; release notes 3.1.0 https://docs.seqrite.com/wp-content/uploads/2024/02/Seqrite-MSSP_Release-Notes_External_3.1.0_GA.pdf
- On-prem EPP to cloud XDR: "XDR Connector — New — Extended protection with cloud-powered XDR". — https://www.seqrite.com/endpoint-protection/
- XDR takes in Seqrite and third-party sources, and the MDR team works inside the same "investigative workbench". — https://www.seqrite.com/documents/en/datasheets/extended-detection-and-response-xdr-datasheet.pdf
- MDR "via our Connector technology" also covers non-Seqrite tools. — https://www.seqrite.com/managed-detection-and-response-mdr/
- XDR FAQ: "Organizations already using EDR can typically integrate it" into XDR, and "An organization can use XDR with its own internal security" team without MDR. — https://www.seqrite.com/seqrite-xdr-faqs/
- Trial/demo are separate per product, each with its own gated form (epp-demo, epp-cloud-trial, edr-trial, xdr-trial, ztna-trial, data-privacy-trial, mdm-trial, byod-trial, malware-analysis-platform-trial). There's no "platform trial". — URLs from https://www.seqrite.com/page-sitemap.xml

### Inferences

- The upgrade story is "add a licence on the same agent and the same console" (cloud) or "add the XDR Connector" (on-prem). It is a real platform argument, but buried in a single feature card and in docs. CrowdStrike's single-agent "module" story and Trend Vision One's platform framing tell this much more explicitly.
- Product names are fragmented: EPS/EPP, HawkkEye→Centralized Security Management, HawkkProtect/ZTUA→ZTNA, EMM→MDM+BYOD, mSuite. That makes the ladder harder to read.

### Gaps

- No public matrix shows which EPP Cloud tier or EDR licence is required to switch on XDR, or whether XDR includes EDR.
- No public list of named third-party XDR integrations (specific firewall/SIEM vendors) was found on the site. The datasheet speaks only in categories.

## 3. Pricing, packaging and trials

### Takeaway

Seqrite enterprise pricing is fully opaque: every tier button says "Enquire" and is fulfilled through partners. The only Seqrite business price on a first-party store is NOVA Lite at ₹15,000 on quickheal.co.in. Reseller listings for EPS vary widely, and no GeM or Amazon India listing was verified.

### Cited Findings

- EPP on-prem and Cloud tier tables end in "Enquire". DRPS: "We propose a tailored Seqrite DRPS plan". MDR and RRaaS: "Contact"/"Talk To Expert" only. — https://www.seqrite.com/endpoint-protection/ ; https://www.seqrite.com/endpoint-protection-cloud/ ; https://www.seqrite.com/seqrite-digital-risk-protection-services-drps/
- The llms.txt contact page description: "inquire about product pricing". — https://www.seqrite.com/llms.txt
- NOVA Lite: Quick Heal store, `"price": "15000.00"` INR, 1 or 2 user and 1 or 3 year options. — https://www.quickheal.co.in/seqrite-nova
- For contrast, quickheal.co.in consumer prices are public, e.g., Total Security ₹1,591 (1 user). — https://www.quickheal.co.in/
- quickheal.co.in/business returns "Page not found", so Quick Heal has no business landing page. Business traffic is routed to seqrite.com. — https://www.quickheal.co.in/business
- An authorised partner (Cloudfy) says EPS is "priced per endpoint per year. Minimum purchase is typically 10 endpoints", with multi-year discounts. Its tier names ("EPS Core/Advanced/Total") and its claim that the console is cloud-hosted SESS don't match seqrite.com's tiers, so treat it as unreliable. — https://cloudfysystems.com/blog/seqrite-endpoint-pricing-india-2026
- Marketplace and reseller data points (search snippets, not verified live): Techjockey "starting price… Rs. 3051" for EPS for Business (page also shows ₹19,700); LT Online Store 5-user 1-year Total ₹4,020 and 10-user 3-year Total ₹17,450; IndiaMART listings ₹500–₹7,200 per piece; Flipkart "SEQRITE Ultimate Security 10 User 3 Years" ₹24,979 (MRP ₹42,500). — https://www.techjockey.com/detail/seqrite-eps-for-business ; https://ltonlinestore.in/new-5-user-3-year-seqrite-total-edition ; https://www.flipkart.com/seqrite-ultimate-security-10-user-3-years/p/itmc080dbf468186 ; https://m.indiamart.com/proddetail/quick-heal-seqrite-total-end-point-security-5-user-3-year-23304968512.html
- USD reference (third party): SME $150/yr and Business $195/yr for 5 endpoints. — https://www.cynet.com/endpoint-security/seqrite-endpoint-security-solution-overview-editions-and-pricing
- AWS Marketplace has a Seqrite-related listing, not opened. — https://aws.amazon.com/marketplace/pp/prodview-7nesywndkqr7o
- Trials: "Try Now" on EPP Cloud, EDR, XDR, ZTNA, Data Privacy, MDM, BYOD, MAP. All are gated sales-qualification forms (Name, Work Email, Phone, Company, location) with no instant self-serve tenant or stated trial length. — https://www.seqrite.com/xdr-trial/ ; https://www.seqrite.com/epp-cloud-trial/

### Inferences

- Implied entry price from reseller data: roughly ₹700–₹1,000 per endpoint per year for SME/Total-class EPS. Derived from the ₹4,020 for 5 users for 1 year listing, so treat it as indicative only.
- Compared with CrowdStrike's public Falcon Go/Pro/Enterprise per-device pricing and online trial, Seqrite has a clear transparency and self-serve gap in enterprise. Its consumer arm (Quick Heal) already runs a full e-commerce store, which it could reuse for SOHO and NOVA.

### Gaps

- GeM portal list prices for Seqrite could not be verified (catalogue not reachable via search). Amazon India business SKUs were not verified either.
- Trial length and whether trials are self-provisioned: not stated on the site.

## 4. Docs, architecture, integrations, AI claims, MITRE

### Takeaway

Docs confirm a cloud-first architecture: Universal Agent, Centralized Security Management, MSSP. On-prem EPP 8.x/8.6 and heavy on-prem EDR servers also exist. AI claims centre on GoDeep.AI (detection/correlation engine) and SIA (GenAI assistant in XDR). MITRE ATT&CK is used for rule mapping and classification only. There is no MITRE Engenuity evaluation participation.

### Cited Findings

- EDR/XDR detections are "based on MITRE TTPs"; the dashboard shows "MITRE ATT&CK metrics". — https://www.seqrite.com/endpoint-detection-response-edr/ ; https://www.seqrite.com/extended-detection-and-response-xdr/
- XDR FAQ: GoDeep.AI is "Seqrite's proprietary AI engine that powers XDR's cross-layer signal correlation". — https://www.seqrite.com/seqrite-xdr-faqs/
- XDR 3.0 release notes: Threat Intel integration, Remote Script Execution, new dashboard. — https://docs.seqrite.com/wp-content/uploads/2026/04/Seqrite_XDR_3.0_Release-Notes_External.pdf
- On-prem EPP gains a "Secure API… reducing reliance on the management console". — https://www.seqrite.com/endpoint-protection/
- The About page positions Seqrite as "aligned with Cybersecurity Mesh Architecture (CSMA) recommendations" and as having "patented AI/ML-powered technology". It also states: "first and only Indian company to collaborate with the US Government on critical cybersecurity projects." — https://www.seqrite.com/about/
- A new Quick Heal patent for Network Access Control is listed in the newsroom. — https://www.seqrite.com/llms.txt

### Inferences

- The AI story has two named brands (GoDeep.AI and SIA), echoing CrowdStrike's Falcon platform plus Charlotte AI. But the SIA claims are about convenience (prompts, summaries, bookmarks), with no measured outcome.

### Gaps

- No public documentation of SIA's underlying model or data residency was found.
- No documented MITRE coverage percentage was found.

## 5. Storytelling audit (seqrite.com vs quickheal.co.in)

### Takeaway

The narrative is "AI-driven, single unified platform, Indian heritage, big malware lab", told mostly as feature lists with a few unsourced percentage claims. Proof leans on AV-TEST badges and Indian mid-market case studies. It lacks outcome metrics, recognisable large logos, transparent pricing, self-serve, and a visual explanation of the platform ladder. NOVA and SOHO pages are the most buyer-centric.

### Cited Findings

- Recurring narrative words: "AI-driven", "Single, Unified Platform", "GoDeep.AI", "Gen AI", "multi-layered", "fool-proof", "ironclad", "near real-time", "next-gen". — https://www.seqrite.com/ ; https://www.seqrite.com/endpoint-protection-cloud/ ; https://www.seqrite.com/zero-trust-network-access-ztna/ ; https://www.seqrite.com/endpoint-detection-response-edr/
- Quantified claims, all unsourced or self-sourced: "40-70% fewer false positives" and "50% fewer SOC resources" (XDR); "99.9% success rate" (MDR); "99.5% monthly uptime" (TI); "265M+ cyber detections" (India Cyber Threat Report 2026 description). — https://www.seqrite.com/extended-detection-and-response-xdr/ ; https://www.seqrite.com/managed-detection-and-response-mdr/ ; https://www.seqrite.com/threat-intel/ ; https://www.seqrite.com/llms.txt
- Heritage proof: "30+ Years", "1,000+ Cybersecurity Experts", "India's first listed cybersecurity company", Seqrite Labs "one of the largest malware analysis lab". — https://www.seqrite.com/ ; https://www.seqrite.com/about/
- Awards shown on About (image alt text): "Seqrite Scores Perfect 18/18 in AV-TEST Certification!", "Seqrite XDR is Now AV-TEST Certified", DSCI Excellence Award, ISO/IEC 27701:2019, Cybersecurity Excellence Award, "Cybersecurity Service Provider of the Year" (Times Secure India Summit 2025). — https://www.seqrite.com/about/
- Customers named are mostly Indian and South Asian mid-market firms (Fabtech, POSCO IPPC, NSAIL, Gadre Marine, Emami Cement, Azizi Bank, Suyati, InfoBeans, Stellarix, PWD Dehradun, KIMS, Sardar Patel University). There is no logo wall of global brands. — https://www.seqrite.com/ ; https://www.seqrite.com/solution/manufacturing-industry-cybersecurity/
- Personas implied: IT Manager / IT admin (EPP, SOHO), SOC analyst (EDR/XDR/SIA: "Personalized Rule Builder", "analyst workload"), CISO (XDR "Transform Security into Business Success"), DPO/compliance (DPDP, NOVA), small-business owner (SOHO: "no IT expertise needed"), partners/MSSPs. — product URLs above
- India-regulation hooks: DPDP countdown banner, "May 2027 Deadline", SEBI CSCRF, RBI/IRDAI whitepapers, and "23 Indian languages". — https://www.seqrite.com/data-privacy/ ; https://www.seqrite.com/dpdp-act-and-compliance-solutions/ ; https://www.seqrite.com/llms.txt ; https://www.seqrite.com/seqrite-nova-data-privacy/
- Consistency issues observed:
  - Two near-duplicate EPP pages (/endpoint-protection/ "Endpoint Protection" and /endpoint-security/ "Endpoint Security").
  - The XDR page doesn't mention version 3.0.
  - Copy-paste errors: the Patch Management card on the Cloud page; "DeleteScan endpoint inboxes" on the EPP page.
  - Legacy brand names still live (HawkkEye, HawkkProtect ZTUA, mSuite, UTM case study).
  - The "Endpoint Protection" homepage card has no trial, though the cloud page does.
  - The homepage title promises "endpoint protection, data privacy, zero-trust access, and threat intelligence in a single platform", but each product has a separate demo/trial funnel.
  - The MDR "Industries We Serve" and RRaaS FAQ hedge with "scale dependent".
    — URLs above
- Quick Heal side: consumer homepage H1 "India's #1", with proof "India's Largest Malware Analysis Lab", "9 Patents Received", "Multi-Lingual Customer Support… 8 languages". Prices are public and the page cross-links to Seqrite NOVA and SOHO. The NOVA listing sits under "Home Users" breadcrumbs. — https://www.quickheal.co.in/ ; https://www.quickheal.co.in/seqrite-nova
- The proof claims don't match across brands: Quick Heal says "India's Largest Malware Analysis Lab" while Seqrite says "one of the largest malware analysis lab". — https://www.quickheal.co.in/ ; https://www.seqrite.com/about/

### Inferences

- The site is SEO-first: titles like "XDR Platform & Solutions | XDR Vendor | Seqrite", FAQ pages and llms.txt. It is not a guided buyer journey. Compared with CrowdStrike ("We stop breaches") or Trend ("Proactive security starts here"), Seqrite has no single brand promise. "AI-Driven Cybersecurity on a Single, Unified Platform" is the closest it gets.
- Its strongest differentiators are Indian sovereignty and compliance, DPDP, local support, and price. These are underplayed on enterprise pages but explicit on NOVA, SOHO and in reseller copy ("Made in India", CERT-In).

### Gaps

- No brand guidelines or press kit were found publicly.
- No ROI or customer outcome metrics (MTTR, % reduction) attributed to named customers were found.

## 6. Customer reviews

### Takeaway

Review volume is small. Gartner Peer Insights gives Seqrite EPP about 4.1/5 (around 12 ratings) and the vendor about 4.4/5 overall (105 reviews). G2 is 3.9/5 (6 reviews) and PeerSpot 3.8/5. Reviewers praise ease of deployment and management and device/web control. They criticise support responsiveness, stability, slow UI, console status lag, and ransomware detection.

### Cited Findings

- Gartner Peer Insights figures: Seqrite EPP 4.1 (12 ratings); vendor-wide 4.4 (105 reviews, "3 markets with 6 products"); Seqrite EDR 5.0 (1 rating); "Quick Heal (Legacy)" 4.6 (94 ratings). These come from search snippets; the pages are cached and figures vary. — https://www.gartner.com/reviews/product/seqrite-endpoint-protection-platform ; https://www.gartner.com/reviews/product/seqrite-edr ; https://www.gartner.com/reviews/market/security-solutions-others/vendor/seqrite/product/quick-heal-legacy
- G2: 3.9/5 from 6 reviews (search snippet; direct fetch blocked with 403). Seqrite EPP Cloud has 1 review on G2. — https://www.g2.com/products/seqrite/reviews ; https://www.g2.com/products/seqrite-endpoint-protection-cloud/reviews_and_filters
- PeerSpot 3.8/5. Pros: easy to configure and manage, simple deployment, web protection, external device control. Cons: "does not detect or report ransomware attacks", stability, "support needs improvement", slow interface, cloud console endpoint-status lag, limited installation help for small deals. Reviews span about 2021–2024. — https://www.peerspot.com/products/seqrite-endpoint-security-pros-and-cons ; https://peerspot.com/product_reviews/seqrite-endpoint-security-review-3684214-by-sarath-c
- Third-party aggregator puts Gartner at 4.2 from 11 reviews, a conflicting figure. — https://www.rfp.wiki/it-security/endpoint-protection-platforms/seqrite
- Capterra has a "Seqrite HawkkEye" listing (not opened). — https://www.capterra.com/p/232567/Seqrite-HawkkEye

### Inferences

- The sample is too small to show XDR/EDR sentiment. Usability and support are the recurring UX themes to compare against CrowdStrike and Trend.

### Gaps

- No ratings could be confirmed for TrustRadius or Capterra (EPS).
- No XDR or MDR-specific reviews were found.

## 7. Independent tests

### Takeaway

Seqrite takes part consistently in AV-TEST: 18/18 in Feb 2026, Best Performance 2025 Award, ATP top score claimed, and XDR "Approved Advanced EDR" (2024, commissioned). There's only historic AV-Comparatives presence. No SE Labs or MITRE ATT&CK Evaluations participation was found.

### Cited Findings

- AV-TEST Feb 2026 Windows 11 business test: Seqrite Endpoint Security 18/18 ("Top product", 6/6/6). — https://av-test.org/en/antivirus/business-windows-client/windows-11/february-2026/ ; https://www.seqrite.com/newsroom/seqrite-repeats-perfect-18-18-score-in-latest-av-test-enterprise-security-tests/
- AV-TEST Award 2025 (Best Performance, Corporate Users) for Seqrite Endpoint Protection; earlier 2024 and 2021 awards. — https://av-test.org/en/news/av-test-award-2025-for-seqrite/ ; https://av-test.org/en/news/av-test-award-2024-for-seqrite/ ; https://av-test.org/en/news/av-test-award-2021-for-seqrite/
- AV-TEST Advanced EDR test 2024: Seqrite XDR. The test was commissioned by Seqrite and ran Dec 2023–Mar 2024; certification was announced Aug 2024. — https://av-test.org/en/news/advanced-edr-test-2024-seqrite-xdr/ ; https://www.seqrite.com/newsroom/seqrite-xdr-achieves-av-test-approved-advanced-endpoint-detection-and-response-certification/
- The product pages claim a "Top Score in AV-TEST's Advanced Threat Protection Test". Seqrite's individual score in the 2026 ATP report wasn't confirmed. — https://www.seqrite.com/endpoint-protection/ ; https://av-test.org/en/news/17-endpoint-security-packages-for-windows-11-put-to-the-test/
- AV-Comparatives: only a 2017 vendor release (PC Mark 99.5) was found. Seqrite's presence in the 2025 Enterprise ATP report wasn't confirmed. — https://www.seqrite.com/?p=5809 ; https://www.av-comparatives.org/wp-content/uploads/2025/11/avc_atp_2025_ent.pdf
- SE Labs and MITRE ATT&CK Evaluations: no Seqrite results found. — search, no source

### Gaps

- Whether the ATP "Top Score" refers to a specific 2025 or 2026 round is unknown.
- Absence from MITRE Evaluations and SE Labs is inferred from no results, not from a confirmed list.

## 8. Brand and design system

### Takeaway

The site's CSS confirms Poppins as the sole brand font and a red-led palette: #DA343A (94 uses), #D71920 (62), a darker red #D22329 (29), ink #231F20 (32), grey #6D6E70 (27) and #5A5A5A, on white and black. It is built on WordPress with Bootstrap 5 defaults (#0D6EFD, #212529) and Font Awesome icons. Sub-brand logos exist (e.g., GoDeep.AI white logo). No public brand guidelines were found.

### Cited Findings

- Hex frequency in seqrite.com theme CSS: #FFF/#FFFFFF, #000, **#DA343A ×94, #D71920 ×62**, #212529 ×40, #6C757D ×33, #5A5A5A ×33, #0D6EFD ×33, **#231F20 ×32**, **#D22329 ×29**, **#6D6E70 ×27**. Fonts: "Poppins" (all font-family declarations), plus Font Awesome 6. — theme CSS loaded from https://www.seqrite.com/wp-content/themes/ (linked from https://www.seqrite.com/)
- Logo assets referenced: logo.svg, logo-black.svg, logo-1.png, logo-godeep-white.png (sub-brand mark for GoDeep.AI). — https://www.seqrite.com/
- WordPress with Contact Form 7, Yoast SEO llms.txt ("Generated by Yoast SEO v27.7"). — https://www.seqrite.com/llms.txt ; https://www.seqrite.com/
- Quick Heal parent brand in JSON-LD: "brand": "Quick Heal" on Seqrite NOVA. — https://www.quickheal.co.in/seqrite-nova

### Inferences

- Red plus ink plus Poppins is close to Quick Heal's own red identity, which reinforces parent-brand trust. It differs from CrowdStrike (red/black, bold display type) mainly in maturity of the design system. Seqrite shows Bootstrap defaults (#0D6EFD blue) leaking into the UI.

### Gaps

- The logo SVG's exact hex couldn't be extracted (the /images/logo.svg request returned an HTML page).
- No brand guidelines, press kit, imagery or iconography rules were found publicly.
