# Global compliance atlas: verified facts (outside South Africa)

Checked on 2026-12-02. This file adds to `verified-facts.md`, which already covers POPIA, the GDPR articles, HIPAA, PCI DSS, ISO 27001 Annex A, SOC 2, NIST AI RMF and the EU AI Act. How certification and audits work (SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR) is covered in `verified-facts-certification.md` and is not repeated here.

**How to read this file**
- **Confidence:** *High* means I read the primary source: the legislation itself, the official gazette or legislature record, or the regulator's own page. *Medium* means a secondary source (law firm, news, a search-result summary of an official page) or an official page I could not open directly. *Low* means unverified.
- **Blocked sites:** EUR-Lex (bot challenge) was read through the EU Publications Office copy of the same Official Journal text (`publications.europa.eu/resource/celex/...`). The ICO, OAIC, bills.parliament.uk, DoD CIO and defense.gov pages refused automated access. Rows that rely on them say so and drop to Medium unless another primary copy was read.
- Quotes are under 15 words. **This is not legal advice.** Rules change often, so re-check anything you will rely on for a bid or a compliance decision.

---

## Summary table

| Jurisdiction | Main law | Breach deadline (to the regulator) | Max penalty (headline) | Government or sector security schemes | AI rules (Dec 2026) |
|---|---|---|---|---|---|
| EU (beyond GDPR) | NIS2, DORA, CRA, Data Act | NIS2: 24h early warning, 72h notification, final report 1 month later | NIS2 essential entities: at least €10m or 2% of worldwide turnover | NIS2 national schemes; DORA ICT third-party rules for suppliers to financial firms | EU AI Act (see `verified-facts.md`) |
| UK | UK GDPR, DPA 2018, Data (Use and Access) Act 2025 | 72h (ICO guidance; ICO site blocked) | £17.5m or 4% of worldwide turnover | Cyber Essentials / Plus (PPN 014) for in-scope central government and NHS contracts | No AI statute; Cyber Security and Resilience Bill not yet law |
| US | No federal comprehensive law; sector and state laws | Varies: SEC 4 business days after materiality; FTC GLBA 30 days; NYDFS 72h | Varies by law | FedRAMP (Rev5, moving to 20x), FISMA/SP 800-53, SP 800-171, CMMC (Phase 2 suspended), GovRAMP | Colorado ADMT Act from 1 Jan 2027; Texas TRAIGA from 1 Jan 2026; CPPA ADMT rules from 1 Jan 2027 |
| Australia | Privacy Act 1988 (13 APPs) | Assess within 30 days; notify "as soon as practicable" | Body corporate: greater of A$50m, 3x benefit, or 30% of adjusted turnover | Essential Eight (ML2 for Commonwealth entities), ISM, IRAP, PSPF | ADM transparency in privacy policies from 10 Dec 2026; government AI policy v2.0 |
| Canada | PIPEDA; Quebec Law 25 | "Real risk of significant harm", reported to the OPC | Quebec: up to C$10m or 2% of worldwide turnover (administrative penalties) | ITSG-33 / Protected B, Medium, Medium cloud profile | No federal AI law; Bill C-36 (privacy) at second reading |
| New Zealand | Privacy Act 2020 | "As soon as practicable" (no 72h rule) | NZ$10,000 offence fine for failing to notify | — | Biometric Processing Privacy Code 2025 |
| Singapore | PDPA 2012 | 3 calendar days after assessing the breach is notifiable | 10% of Singapore turnover (if over S$10m), else S$1m | — | No AI statute (Medium) |
| India | DPDP Act 2023 and DPDP Rules 2025 | Rule 7: detailed report to the Board within 72h (from 13 May 2027) | ₹250 crore | — | No AI statute (Medium) |
| Brazil | LGPD | 3 business days (ANPD Res. 15/2024) | 2% of Brazil revenue, capped at R$50m per infraction | — | AI bill PL 2338/2023 passed by the Senate, still in the Chamber |
| Japan | APPI | Prompt preliminary report, then a final report (Medium) | ¥100m corporate fine for breaching PPC orders | — | AI Promotion Act 2025, with no penalties |
| Nigeria | NDPA 2023 | 72h | Higher of ₦10m or 2% of gross revenue (major-importance entities) | — | — |
| Kenya | Data Protection Act 2019 | 72h | KES 5m or 1% of turnover, **whichever is lower** | — | — |

---

## 1. European Union, beyond GDPR

| Item | Plain-English summary | Source URL actually read | Confidence |
|---|---|---|---|
| NIS2: who is in scope (Art 2(1)) | Applies to public or private entities in the Annex I and II sectors that are medium-sized or larger (the "size-cap rule"). Some smaller entities are also in scope. Annex I includes cloud computing providers, data centres, **managed service providers and managed security service providers**. | http://publications.europa.eu/resource/celex/32022L2555 (Official Journal text) | High |
| NIS2: incident reporting (Art 23(4)) | For a significant incident, the entity sends the CSIRT or competent authority an early warning within 24 hours of becoming aware, an incident notification within 72 hours, and a final report "not later than one month after" the notification. Trust service providers must notify within 24 hours. | same | High |
| NIS2: management liability (Art 20(1)) | Management bodies must approve the cyber risk measures and oversee them, and "can be held liable for infringements". They must also take training (Art 20(2)). | same | High |
| NIS2: fines (Art 34(4)–(5)) | Member States must set maximum fines of at least €10m or 2% of worldwide turnover for essential entities, and at least €7m or 1.4% for important entities, whichever is higher. These are floors for the national maximum, not caps. | same | High |
| NIS2: transposition deadline (Art 41) | States had to adopt national laws by 17 Oct 2024 and apply them from 18 Oct 2024. | same | High |
| NIS2: transposition status, late 2026 | On 7 May 2025 the Commission sent reasoned opinions to 19 Member States. On 8 July 2026 it referred **Ireland, Spain, France and the Netherlands** to the Court of Justice and asked for financial penalties. The Commission's state-of-play page was updated on 23 Nov 2026 but does not label each country's status. | https://digital-strategy.ec.europa.eu/en/policies/nis-transposition ; https://digital-strategy.ec.europa.eu/en/news/commission-refers-ireland-spain-france-and-netherlands-court-justice-failing-transpose-rules | High (for the referral); exact per-country status is not verified |
| NIS2: what it means for a service provider | An MSP, MSSP or cloud provider of medium size or larger is directly in scope in each EU state where it operates. Smaller suppliers will still receive NIS2 flow-down clauses from in-scope clients, because Art 21 covers supply-chain security. | Art 21 and Annex I, same OJ text | High (scope); flow-down is my inference |
| DORA: application date (Art 64) | "It shall apply from 17 January 2025." | http://publications.europa.eu/resource/celex/32022R2554 | High |
| DORA: who is in scope (Art 2(1)) | Banks, payment and e-money firms, investment firms, crypto-asset service providers, insurers, pension funds and others, listed as points (a)–(t). Point (u) adds **ICT third-party service providers**, but the main obligations sit with the financial entities, which must put the Art 30 contract terms in place with ICT suppliers. | same | High |
| DORA: critical ICT third-party providers (Art 31, 35(8)) | Providers that the European Supervisory Authorities designate as critical are directly overseen by a Lead Overseer. Periodic penalty payments can reach 1% of average daily worldwide turnover. | same | High |
| DORA: major incident reporting timings | Art 19 requires major ICT incidents to be reported to the competent authority. The actual hour limits are set in delegated or implementing technical standards, which I did not read. | same (Art 19 only) | Medium for any hour figure |
| DORA: what it means for a service provider | If you supply ICT services to an EU financial entity, expect DORA contract clauses (Art 30): audit and access rights, incident assistance, exit strategies and subcontracting limits. | same | High |
| Cyber Resilience Act (Reg. (EU) 2024/2847): dates (Art 71) | Applies in full from **11 Dec 2027**. Reporting obligations (Art 14) apply from **11 Sep 2026**, and notified-body provisions (Chapter IV) from 11 June 2026. | http://publications.europa.eu/resource/celex/32024R2847 | High |
| CRA: reporting (Art 14) | Manufacturers send an early warning about an actively exploited vulnerability or a severe incident within 24h, a notification within 72h, and a final report (for incidents, within one month). | same | High |
| CRA: fines (Art 64(2)) | Up to €15m or 2.5% of worldwide turnover, whichever is higher, for breaching the essential requirements or Art 13–14. | same | High |
| CRA: what it means for a service provider | It applies to "products with digital elements" placed on the EU market, including software. Pure SaaS is mostly outside it unless it is the remote data processing for a product. If you ship installable software or devices to the EU, vulnerability reporting has applied since 11 Sep 2026. | same | Medium (the SaaS boundary is my reading) |
| EU Data Act (Reg. (EU) 2023/2854): dates (Art 50) | Applies from **12 Sep 2025**. The connected-product design obligation (Art 3(1)) applies to products placed on the market after 12 Sep 2026. Chapter IV (unfair contract terms) covers older long-term contracts from 12 Sep 2027. | http://publications.europa.eu/resource/celex/32023R2854 | High |
| Data Act: cloud switching (Arts 23–25, 29) | Providers of data-processing services must allow customers to switch or exit: a notice period of at most two months, a transition period of up to 30 calendar days, and at least 30 days to retrieve data. From **12 Jan 2027** they may charge no switching charges at all. | same | High |
| Data Act: what it means for a service provider | If you host or run SaaS, IaaS or PaaS for EU customers, your contracts need switching and exit terms, and egress or switching fees must end by 12 Jan 2027. | same | High |

---

## 2. United Kingdom

| Item | Plain-English summary | Source URL actually read | Confidence |
|---|---|---|---|
| Main law and regulator | UK GDPR and the Data Protection Act 2018. Under the DUAA, the Information Commissioner's Office was abolished and its functions moved to a new **Information Commission** from **30 Sep 2026**. | https://www.gov.uk/guidance/data-use-and-access-act-2025-plans-for-commencement (updated 12 Oct 2026) | High |
| Data (Use and Access) Act 2025: commencement | Royal Assent was 19 June 2025. Most of the Part 5 data protection changes commenced on **5 Feb 2026** (Commencement No. 6 Regs). Digital verification services commenced 1 Dec 2025. A new erasure ground, Art 17(1)(g), applies from 31 Mar 2026. **Section 103 (data subject complaints to controllers) was excluded from Stage 3.** The page does not confirm that it has since commenced. | same | High |
| DUAA: what changed | The government describes the Part 5 changes as ones that "simplify aspects of the UK GDPR" and modernise enforcement. Detailed items commonly cited include recognised legitimate interests, relaxed automated decision-making rules, cookie consent exemptions, PECR fines raised to UK GDPR levels, and a "data protection test" for transfers. I could not open the factsheet page (404) to confirm each item. | same; factsheet not read | High (that it commenced) / Medium (itemised list) |
| Breach reporting | Report to the regulator within 72 hours of becoming aware, unless the breach is unlikely to result in a risk to people. Tell individuals without undue delay if the risk is high (UK GDPR Arts 33–34). The ICO page itself was blocked. | ICO page blocked | Medium |
| Fines (DPA 2018 s157) | Higher maximum: £17.5m or 4% of total annual worldwide turnover, whichever is higher. Standard maximum: £8.7m or 2%. | https://www.legislation.gov.uk/ukpga/2018/12/section/157 | High |
| EU adequacy for the UK | On 19 Dec 2025 the Commission renewed both UK adequacy decisions (GDPR and Law Enforcement Directive) until **27 Dec 2031**, with a review after four years. | Search summaries of Commission press release IP/25/3059 (PDF not readable) and law-firm reports | Medium |
| Cyber Essentials (PPN 014) | Applies to central government departments, their agencies and NDPBs, and **NHS bodies** for procurements started on or after 24 Feb 2025. It replaces PPN 09/14 and 09/23. Certification is required for contracts that handle citizens' or staff personal data, supply ICT that holds OFFICIAL data, or involve government business information. The note warns against a "blanket approach". Basic or Plus both satisfy it, renewed annually. Plus adds hands-on vulnerability testing and is for higher risk. | https://www.gov.uk/government/publications/ppn-014-cyber-essentials-scheme/ppn-014-cyber-essentials-scheme-html | High |
| Cyber Security and Resilience (NIS) Bill | **Not yet an Act.** The Parliament bills API, last updated 1 Dec 2026, shows the current stage as Lords consideration of Commons amendments ("ping-pong"), with a sitting listed for 7 Dec 2026. It will extend the NIS Regulations 2018, including to managed service providers. | https://bills-api.parliament.uk/api/v1/Bills/4035 | High (status) / Medium (content) |
| AI rules | No AI-specific statute. Regulators apply existing law. | not verified against a primary source | Medium |

---

## 3. United States

### Privacy and sector laws

| Item | Plain-English summary | Source URL actually read | Confidence |
|---|---|---|---|
| Federal comprehensive privacy law | **None enacted.** The SECURE Data Act (H.R. 8413, introduced 21 Apr 2026) would preempt state privacy laws. Its latest recorded action is referral to the Energy and Commerce and Judiciary committees. | https://api.congress.gov/v3/bill/119/hr/8413 | High |
| GLBA Safeguards Rule (FTC) | Non-bank financial institutions must notify the FTC "as soon as possible, and no later than 30 days" after discovering unencrypted customer information of **at least 500 consumers** was acquired without authorisation. Effective **13 May 2024**. | https://www.ftc.gov/news-events/news/press-releases/2023/10/ftc-amends-safeguards-rule-require-non-banking-financial-institutions-report-data-security-breaches ; Federal Register API, doc 2023-24412 | High |
| COPPA amended rule | Published 22 Apr 2025 and effective 23 June 2025. The general compliance date is one year after publication, which is **22 Apr 2026**. Changes include separate parental consent before sharing with third parties, written retention limits, and biometric data added to "personal information". | FTC press release 2025/01 ; Federal Register API, doc 2025-05904 | High |
| FERPA | Federal law protecting student education records at institutions that receive US Department of Education funds. | not read | Medium |
| FTC Act s5 | Bans unfair or deceptive practices. It is the FTC's main tool against weak security and misleading privacy or AI claims. | not read | Medium |
| HIPAA | Covered in `verified-facts.md`. | — | — |
| California CCPA/CPRA (CPPA) | The ADMT, risk assessment and cybersecurity audit regulations were approved by the Office of Administrative Law on 22 Sep 2025 and took **effect 1 Jan 2026**. **ADMT requirements** apply from **1 Jan 2027**, with existing ADMT used for significant decisions to comply by that date. **Risk assessments**: those for existing processing are due by 31 Dec 2027, and submissions to the CPPA by 1 Apr 2028. **Cybersecurity audit certifications** are due 1 Apr 2028 (2026 revenue over $100m), 1 Apr 2029 ($50m–$100m) and 1 Apr 2030 (under $50m). | https://cppa.ca.gov/regulations/ccpa_updates.html ; https://cppa.ca.gov/faq.html ; final text https://cppa.ca.gov/regulations/pdf/ccpa_updates_cyber_risk_admt_appr_text.pdf (§7121, §7157, §7200 read) | High |
| Number of state comprehensive privacy laws | About **24 states by late 2026, counting Florida's narrow law**. The commonly listed 19 are CA, VA, CO, CT, UT, IA, IN, TN, MT, TX, OR, DE, NH, NJ, KY, NE, MD, MN and RI. Florida is the narrow one. Enacted in 2026: Alabama (HB 351), Louisiana (SB 386), Oklahoma (SB 546) and Vermont (SB 71). Several are not yet in effect. | https://www.multistate.us/insider/2026/10/28/twenty-four-states-now-have-comprehensive-consumer-privacy-laws (names the 2026 four only); the pre-2026 list is from memory | Medium |
| State breach notification laws | All 50 states, DC, Guam, Puerto Rico and the US Virgin Islands have breach notification laws. | NCSL summary (search result for ncsl.org/technology-and-communication/security-breach-notification-laws) | Medium |
| NY DFS 23 NYCRR Part 500 | Applies to DFS-licensed banking, insurance and financial-services entities. Notify DFS within **72 hours** of determining that a cybersecurity incident occurred, including at a third-party service provider. Notify within **24 hours** of an extortion payment, with a written justification within 30 days. Annual compliance filing is due **15 April**. | https://www.dfs.ny.gov/cybersecurity/submissions ; https://www.dfs.ny.gov/industry_guidance/cybersecurity | High |
| SEC cyber disclosure | Form 8-K Item 1.05 is due "four business days after" the registrant determines an incident is **material** (not four days after the incident). A delay is possible if the Attorney General cites national security or public safety. Form 10-K Item 106 requires annual disclosure of risk management and governance. | https://www.sec.gov/newsroom/press-releases/2023-139 | High |

### Federal and state government suppliers

| Item | Plain-English summary | Source URL actually read | Confidence |
|---|---|---|---|
| FedRAMP 20x | 20x "Certifications" are available for cloud-native services in Classes A, B and C. Class A takes under 2 months and under $10k, and assumes an existing SOC 2 Type 2 report. Class D is due by Aug 2027. Phase 4 runs Oct 2026 to mid-2027 and includes "Rev5 program closeout". The estimated Phase 5 (around July 2027) is a window to stop accepting new Rev5 certifications. **Rev5 remains a live path in Dec 2026.** | https://www.fedramp.gov/20x/ (text confirmed by direct download) | High |
| FISMA and NIST SP 800-53 Rev 5 | Federal agencies' systems use the SP 800-53 Rev 5 controls under FISMA, and FedRAMP Rev5 baselines are built on them. | not read in this pass | Medium |
| NIST SP 800-171 Rev 3 | Final version 14 May 2024, organised in 17 families, for CUI held in non-federal systems. **The DoD still enforces Rev 2** through DFARS 252.204-7012 and CMMC (a DoD deviation). | https://csrc.nist.gov/pubs/sp/800/171/r3/final ; Rev 2 point from law-firm alerts | High (Rev 3) / Medium (DoD Rev 2) |
| CMMC 2.0 | The DFARS (48 CFR) rule took **effect 10 Nov 2025**, which started Phase 1 (Level 1 and Level 2 self-assessments). **On 13 July 2026 the Department of War suspended Phase 2**, which was due 10 Nov 2026 and would have required C3PAO third-party certification, along with all later milestones. It started a 60-day reform review. Self-assessments, SPRS posting and DFARS 7012 / SP 800-171 Rev 2 remain in force. I found no published review outcome. | Crowell & Moring alert (13–14 July 2026); FR doc 2025-17359; dodcio.defense.gov and defense.gov pages blocked (403) | Medium |
| GovRAMP (formerly StateRAMP) | StateRAMP announced on 14 Feb 2025 that it would operate as GovRAMP; its legal name stayed StateRAMP. It is a non-profit verification programme for state, local and education cloud buyers. Levels run from Snapshot to Core, Ready and Authorized/Provisional (300+ NIST controls). | https://govramp.org/ (levels); rename date from GovRAMP blog search result | High (levels) / Medium (date) |

### AI rules

| Item | Plain-English summary | Source URL actually read | Confidence |
|---|---|---|---|
| Colorado | **SB 24-205 (the "Colorado AI Act") was repealed and replaced and never took effect.** SB 26-189 (Automated Decision-Making Technology) was signed **14 May 2026**. Its duties start **1 Jan 2027** and apply to ADMT used in consequential decisions on education, employment, housing, finance, insurance, health care and government services. Developers must give documentation to deployers. Deployers must give notice, explain adverse decisions within 30 days, and offer correction and human review. The Attorney General enforces it under the Consumer Protection Act, with a 60-day cure period before 2030. There is no private right of action. | https://leg.colorado.gov/bills/sb26-189 ; GT Law alert May 2026 | High |
| Texas TRAIGA (HB 149) | Signed 22 June 2025, **effective 1 Jan 2026**, with civil penalties. | https://capitol.texas.gov/BillLookup/History.aspx?LegSess=89R&Bill=HB149 | High (dates); substance not read |
| Federal preemption | EO 14365 (11 Dec 2025) directs a DOJ AI Litigation Task Force, a Commerce review of "onerous" state laws, BEAD funding conditions, FCC and FTC action, and a legislative proposal. **It does not itself preempt state law.** DOJ joined xAI's suit against Colorado's SB 24-205 in April 2026. No federal AI preemption statute has been enacted. | https://www.whitehouse.gov/presidential-actions/2025/12/eliminating-state-law-obstruction-of-national-artificial-intelligence-policy/ ; Axios and law-firm reports on the DOJ suit | High (EO) / Medium (litigation) |

---

## 4. Australia

| Item | Plain-English summary | Source URL actually read | Confidence |
|---|---|---|---|
| Main law and regulator | Privacy Act 1988 with 13 Australian Privacy Principles, regulated by the OAIC. Most businesses with turnover above A$3m, plus some smaller ones, are covered. | OAIC blocked; general knowledge | Medium |
| Notifiable Data Breaches scheme | Assess a suspected eligible breach within 30 days. If it is likely to cause serious harm, notify the OAIC and affected people "as soon as practicable". | OAIC page blocked (403) | Medium |
| POLA Act 2024: commencement | Royal Assent 10 Dec 2024. Most of Schedule 1 commenced 11 Dec 2024. **The statutory tort (Schedule 2)** commenced by proclamation or, at the latest, 6 months after assent, which is **10 June 2025**. **The automated decision rules (Schedule 1 Part 15) commence 10 Dec 2026.** | https://www.legislation.gov.au/C2024A00128/asmade/2024-12-10/text/original/pdf (commencement table) | High |
| ADM transparency (new APP 1.7–1.8) | From 10 Dec 2026, your privacy policy must disclose when a computer program uses personal information to make, or substantially help make, decisions that could "significantly affect the rights or interests" of a person. It must state the kinds of personal information and the kinds of decisions involved. | same | High |
| Children's Online Privacy Code | The OAIC must develop and register it within 24 months of assent, which is **by 10 Dec 2026**. Whether it has been registered is not verified. | same, s26GC(10) | High (deadline) / Low (registration status) |
| Penalties | **Serious** interference (s13G), body corporate: greater of A$50m, 3x the benefit, or 30% of adjusted turnover. Individuals: A$2.5m. **Non-serious** interference (new s13H): 2,000 penalty units, and bodies corporate can usually face 5x that under the Regulatory Powers Act. The POLA Act also added an infringement-notice tier (s13K). | 2022 Act https://www.legislation.gov.au/C2022A00083/asmade/2022-12-12/text/original/pdf ; POLA PDF above | High (amounts and units); dollar value of a penalty unit not stated (it is indexed) |
| Cross-border (APP 8, s16C) | Before disclosing overseas, take reasonable steps to make sure the recipient complies with the APPs. You generally remain accountable for what the recipient does. | not read | Medium |
| Cyber Security Act 2024: ransomware reporting | A reporting business entity must report a ransomware payment to the designated Commonwealth body within **72 hours** of making it or learning of it (s27). The civil penalty is 60 penalty units. Part 3 commenced by proclamation, or at the latest 6 months after the 29 Nov 2024 assent, which is **30 May 2025**. The A$3m turnover threshold is in the rules, which I did not read. | https://www.legislation.gov.au/C2024A00098/asmade/2024-11-29/text/original/pdf | High (72h, penalty, commencement) / Medium (threshold) |
| SOCI Act 2018 | Covers critical infrastructure assets in 11 sectors, including data storage or processing. It sets registration, cyber incident reporting and risk-management programme duties. | not read | Medium |
| Essential Eight, ISM, PSPF | The PSPF requires non-corporate Commonwealth entities to implement **Essential Eight Maturity Level Two**. Maturity runs from Level Zero to Level Three. ASD reported 22% of entities reached overall ML2 in 2025. The ISM is ASD's control catalogue. | cyber.gov.au and protectivesecurity.gov.au search results (pages timed out or were blocked) | Medium |
| IRAP | ASD-endorsed IRAP assessors assess cloud services against the ISM controls for government use. ASD recommends reassessment at least every 24 months. | cyber.gov.au IRAP and cloud guidance (search results) | Medium |
| Government AI policy | DTA "Policy for the responsible use of AI in government" **v2.0 took effect 15 Dec 2025**, replacing v1.1 (1 Sep 2024). It applies to non-corporate Commonwealth entities and requires accountable officials, use-case impact assessment and transparency. | digital.gov.au and dta.gov.au (search results; page timed out) | Medium |
| National AI rules | The Dec 2025 National AI Plan dropped the proposed mandatory guardrails for high-risk AI in favour of existing law and an AI Safety Institute. | industry.gov.au National AI Plan (search) and law-firm reports | Medium |

---

## 5. Canada

| Item | Plain-English summary | Source URL actually read | Confidence |
|---|---|---|---|
| Main law and regulator | PIPEDA (private sector, federal), overseen by the Office of the Privacy Commissioner (OPC). The OPC cannot fine; it refers offences to the Attorney General. | https://www.priv.gc.ca/en/privacy-topics/business-privacy/breaches-and-safeguards/privacy-breaches-at-your-business/gd_pb_201810/ | High |
| Breach reporting | Report to the OPC and notify individuals when a breach creates a "real risk of significant harm". Keep records of **all** breaches for 2 years. Knowingly failing to do so is an offence. | same | High (fine amount not on page) |
| Bill C-27 successor | **Bill C-36** (45th Parliament, 1st session) would enact the Protecting Privacy and Consumer Data Act and amend PIPEDA. LEGISinfo shows it **at second reading in the House of Commons**, so it is not law. Commentary says it drops the AI part (no AIDA successor) and that it was tabled 15 June 2026. | https://www.parl.ca/legisinfo/en/bill/45-1/c-36 (JSON) ; Gowling and DLA Piper commentary | High (status) / Medium (content) |
| Quebec Law 25 | Phases: Sep 2022, Sep 2023 (most duties, including a privacy impact assessment before transferring data outside Quebec) and **22 Sep 2024** (portability). Administrative penalties up to C$10m or 2% of worldwide turnover. Penal fines are commonly cited as up to C$25m or 4%, which I did not verify. | https://www.cai.gouv.qc.ca/protection-renseignements-personnels/sujets-et-domaines-dinteret/principaux-changements-loi-25 | High (phases, administrative penalty) / Medium (penal) |
| Government supplier security | Federal cloud uses the TBS "Protected B, Medium integrity, Medium availability" profile, built on ITSG-33 and modelled on FedRAMP Moderate. CCCS assesses cloud providers under ITSM.50.100. | canada.ca and cyber.gc.ca (search results) | Medium |

---

## 6. Brief entries

| Jurisdiction | Item | Plain-English summary | Source URL actually read | Confidence |
|---|---|---|---|---|
| New Zealand | Law and regulator | Privacy Act 2020, Office of the Privacy Commissioner. IPP3A (notice when collecting information indirectly) applies from 1 May 2026. | privacy.org.nz (search results) | Medium |
| New Zealand | Breach rule | Notify the Commissioner and affected people "as soon as practicable" when a breach has caused or is likely to cause serious harm. **There is no 72-hour rule.** Failing to notify is an offence (s118) with a fine of up to NZ$10,000. | privacy.org.nz prosecution policy and guidance (search results) | Medium |
| New Zealand | Biometric Processing Privacy Code 2025 | Issued 21 July 2025. In force **3 Nov 2025** for new biometric processing and **3 Aug 2026** for existing processing. Amendment No 1 (for IPP3A) is in force from 1 May 2026. | privacy.org.nz code page and summary PDF (search results; direct fetch 404) | Medium |
| New Zealand | Transfers | IPP12: send data overseas only if the recipient is subject to comparable safeguards, or another listed ground applies. | not read | Medium |
| Singapore | Law and regulator | PDPA 2012, Personal Data Protection Commission (PDPC). | https://sso.agc.gov.sg/Act/PDPA2012 (PDF, consolidated version in force from 16 Oct 2026) | High |
| Singapore | Breach rule | Notify the PDPC "no later than 3 calendar days" after assessing that a breach is notifiable (s26D). A breach is notifiable for significant harm or significant scale (500 or more people). The 3 days start the day after the assessment. | same; PDPC breach guide and SL S 64/2021 (search) | High |
| Singapore | Penalty | Up to 10% of annual Singapore turnover for organisations with Singapore turnover over S$10m, otherwise S$1m (from 1 Oct 2022). | same | High |
| Singapore | Transfers | Transfer Limitation Obligation: the overseas recipient must provide a comparable standard of protection. | not read | Medium |
| India | Law and regulator | DPDP Act 2023 (enacted 11 Aug 2023) and DPDP Rules 2025, **notified 14 Nov 2025** (some sources say 13 Nov). Regulator: Data Protection Board of India, a 4-member digital-first board, with appeals to TDSAT. | https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf (PIB backgrounder) | High |
| India | Phasing | An 18-month phased rollout. Consent Manager provisions apply from about 13 Nov 2026, and most obligations, including breach notification, from about **13 May 2027**. | PIB (18 months); dates from law-firm summaries | High (18 months) / Medium (dates) |
| India | Breach rule | Rule 7: tell affected people without delay. Send the Board an intimation without delay, then a detailed report within 72 hours (the Board can extend this). | law-firm summaries; Gazette not read | Medium |
| India | Penalty | Up to ₹250 crore for failing to keep reasonable security safeguards. Up to ₹200 crore for failing to notify a breach or for children's-data violations. | PIB backgrounder | High |
| India | Transfers | Transfers are allowed except to countries the government restricts (a "negative list", s16). Significant Data Fiduciaries may face localisation directions. | PIB (localisation); s16 not read | Medium |
| Brazil | Law and regulator | LGPD (Law 13,709/2018), ANPD. | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm | High |
| Brazil | Breach rule | Notify the ANPD **and** data subjects within **3 business days** (Res. CD/ANPD 15/2024, Arts 6 and 9) for incidents that may cause relevant risk or harm. Missing information can be supplemented within 20 business days. | https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis | High |
| Brazil | Penalty | Fine of up to 2% of the group's revenue in Brazil, capped at R$50m per infraction (Art 52). | planalto.gov.br | High |
| Brazil | AI | PL 2338/2023 passed the Senate on 10 Dec 2024 and is in a Chamber special committee. **Not enacted.** | Senate bill page (search); casrai.org (secondary) | Medium |
| Japan | Law and regulator | APPI, Personal Information Protection Commission (PPC). | https://www.ppc.go.jp/files/pdf/APPI_english.pdf (2020 tentative translation) | High |
| Japan | Breach rule | Report leaks likely to harm individuals to the PPC and notify the people affected. PPC rules set a prompt preliminary report and a later final report (commonly cited as 30 days, or 60 days for malicious leaks). Not verified against the rules. | PPC review document (search) | Medium |
| Japan | Penalty | Fine of up to ¥100m for a corporation whose staff violate a PPC order or misuse a database (criminal, 2020 translation numbering). There is **no** GDPR-style turnover fine. | APPI English PDF | High |
| Japan | AI | AI Promotion Act, promulgated 4 June 2025 and fully in force 1 Sep 2025. It is a promotion framework with **no penalties**. | law-firm and FPF summaries | Medium |
| Nigeria | Law and regulator | Nigeria Data Protection Act 2023, Nigeria Data Protection Commission (NDPC). | FPF explainer (official PDF did not download) | Medium |
| Nigeria | Breach rule | Notify the NDPC within 72 hours of becoming aware of a breach likely to risk individuals' rights (s40). Tell data subjects without undue delay if the risk is high. | FPF explainer | Medium |
| Nigeria | Penalty | Major-importance entities: the higher of ₦10m or 2% of annual gross revenue. Others: ₦2m or 2%. | FPF explainer | Medium |
| Nigeria | Transfers | Transfers are allowed where the recipient has adequate protection (law, BCRs, contract clauses, codes or certification; s42), plus listed derogations (s43). | FPF explainer | Medium |
| Kenya | Law and regulator | Data Protection Act 2019, Office of the Data Protection Commissioner (ODPC). | https://www.odpc.go.ke/wp-content/uploads/2024/02/TheDataProtectionAct__No24of2019.pdf | High |
| Kenya | Breach rule | Where there is a real risk of harm, notify the Data Commissioner within 72 hours (s43). Give reasons if notice is late. Tell data subjects within a reasonably practical period. | same | High |
| Kenya | Penalty | Penalty notice of up to KES 5m or, for an undertaking, 1% of the previous year's turnover, "**whichever is lower**" (s63). | same | High |

---

## 7. International and NGO-relevant

| Item | Plain-English summary | Source URL actually read | Confidence |
|---|---|---|---|
| ISO/IEC 27701 | The 2025 edition (published 14 Oct 2025) is a **standalone** privacy information management system standard that no longer requires ISO 27001. Transition rules for certificates issued under the 2019 edition were still being set by IAF. | DNV and BSI pages (search); iso.org blocked | Medium |
| CSA STAR | Level 1 is a self-assessment (CAIQ). Level 2 is third-party assurance: ISO 27001 certification, SOC 2 attestation or C-STAR, plus the CAIQ. **STAR for AI** follows the same two levels with the AI-CAIQ and ISO 42001 options. The page lists no Level 3. | https://cloudsecurityalliance.org/star | High |
| ICRC Handbook on Data Protection in Humanitarian Action | Third edition, late 2024 (ICRC page dated 19 Nov 2024; published in English by Cambridge University Press). It adds chapters on data protection by design and government access to humanitarian data in public clouds. | icrc.org handbook page (search result) | Medium |
| International organisations and GDPR | EDPB guidance on territorial scope says applying the GDPR is without prejudice to international law, including the **privileges and immunities** of international organisations. Many IOs (UN agencies, ICRC) therefore apply their own data protection rules. EU-based controllers sending data **to** an IO still need a Chapter V transfer basis. Do not say flatly that IOs are or are not "subject to GDPR". | ICRC submission to EDPB and EDPB letters (search results) | Medium |
| Donor data requirements | No primary source checked. Omitted. | — | Low |

---

## Not verifiable, or avoid stating as fact

- **"The Colorado AI Act takes effect June 2026."** Wrong. It was repealed and replaced by SB 26-189, whose duties start 1 Jan 2027.
- **"CMMC Level 2 third-party certification is required from 10 Nov 2026."** Phase 2 was suspended on 13 July 2026. Self-assessments still apply. Watch for the outcome of the reform review.
- **"FedRAMP Rev5 is gone."** Not yet. 20x Classes A–C exist, but Rev5 closeout is only a Phase 4 track, and stopping new Rev5 certifications is an estimate for around mid-2027.
- **"Kenya fines up to KES 5m or 1% of turnover, whichever is higher."** The Act says whichever is **lower**.
- **"New Zealand requires breach notification within 72 hours."** It says "as soon as practicable".
- **"NIS2 fines are capped at €10m or 2%."** Those are minimum maxima that Member States must provide.
- **"NIS2 has been transposed everywhere."** Four states were referred to the Court of Justice in July 2026. Check each national law.
- **"India's DPDP breach rules are in force."** Most obligations, including Rule 7, apply from about 13 May 2027.
- **"The UK Cyber Security and Resilience Act."** It was still a Bill on 1 Dec 2026.
- **"The SEC 8-K is due four days after a breach."** It is due four business days after the company determines the incident is material.
- **"The ICO."** From 30 Sep 2026 it is the Information Commission. Update templates.
- **DUAA s103 complaints duty:** whether it has commenced is not confirmed.
- **Australian Children's Online Privacy Code:** registration status by 10 Dec 2026 is not confirmed.
- **Penalty units in dollars** (Australia): indexed, so quote units, not a dollar figure, unless you check the current value.
- **Japan breach-report day counts** (3–5 days, 30 or 60 days) and Japan's planned APPI administrative fines are not verified.
- **DORA incident-report hour limits** are in technical standards I did not read.
- **Quebec penal fines** (C$25m or 4%) are not verified against the statute.
- **The exact list of 24 US states** comes from secondary sources and counts vary (20 to 24) depending on whether Florida and not-yet-effective laws are included.
- **The EU "Digital Omnibus"** changes to GDPR, the AI Act or the Data Act were not checked. Do not cite any amended dates without checking.
