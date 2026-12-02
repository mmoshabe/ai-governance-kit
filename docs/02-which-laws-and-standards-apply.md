# 02 · Which laws and standards apply, and what they require

**For:** managers, compliance, the Information Officer, builders who design systems. **Time:** 40 minutes; use it as a reference afterwards. **After this module you can:** say which frameworks apply to an AI use case and what each one requires of it.

> Summaries are plain-English paraphrases, not the legal text. Standards (ISO, PCI DSS, SOC 2) are copyrighted: only requirement numbers and titles are given. Every reference is in Annexure B with its source and how it was verified. Have the Information Officer or counsel confirm anything you rely on for a compliance decision.

## 1. Which frameworks apply to Thusa, and why

| Framework | Kind | Applies because | Applies to |
|---|---|---|---|
| **POPIA** | South African law | We process personal information in South Africa | Everything |
| **GDPR** | EU law | We process personal data of patients of our EU clinic clients | EU clinic billing |
| **HIPAA** | US law | We're a business associate of a US telehealth partner, handling its protected health information | Partner claims processing |
| **PCI DSS v4.0.1** | Card-industry standard, enforced through our bank's merchant agreement | We accept card payments | Payment systems, and anywhere card data could end up |
| **ISO/IEC 27001:2022** | Certifiable standard | Hospital groups require the certificate | The whole information security management system |
| **SOC 2** | Attestation report by a CPA firm (not a certificate) [R-SOC2-NATURE] | Hospital groups and the US partner ask for a Type 2 report | Systems in the report's scope |
| **EU AI Act** | EU law | Possibly: if AI output we produce is used in the EU (Art 2) | AI features offered to EU clinics |
| **ISO/IEC 42001, NIST AI RMF** | Voluntary | We use them to structure AI risk management | All AI systems |

## 2. POPIA: what it requires of AI use

| Requirement | Plain English | AI example | Ref |
|---|---|---|---|
| Lawful ground | Every processing needs one of six grounds (consent, contract, legal obligation, the person's interest, public duty, legitimate interest) | Using claims data to train an internal model needs its own ground: the billing contract may not cover it | [R-POPIA-11] |
| Minimality | Only what's adequate, relevant and not excessive | Send the note text, not the whole patient record | [R-POPIA-10] |
| Retention | Keep no longer than needed; then delete or de-identify | Don't keep AI prompts and outputs "in case" | [R-POPIA-14] |
| Openness | Tell people what's collected, why, and about transfers abroad | Patient notices mention AI processing and where it happens | [R-POPIA-18] |
| Security | Appropriate, reasonable technical and organisational measures, based on identified risks, regularly verified | The gateway, access control, audit log, training | [R-POPIA-19] |
| Operators | A written contract requiring the operator to keep it secure and report compromises immediately | An agreement with every AI provider and no-code platform that touches personal information | [R-POPIA-21] |
| Security compromises | Notify the Regulator and the people affected as soon as reasonably possible; through the eServices portal | Module 07 | [R-POPIA-22] [R-IR-PORTAL] |
| Special personal information | Health and the other s 26 categories are prohibited unless an authorisation applies | Clinical-coding assistant relies on the s 32 health authorisation (module 06) | [R-POPIA-26] [R-POPIA-32] |
| Children | A separate category: needs the prior consent of a competent person (parent or guardian) or another s 35 ground | Paediatric practices' patient data | [R-POPIA-34] |
| Prior authorisation | Some processing needs the Regulator's authorisation before it starts, incl. sending special or children's information to a country without adequate protection | Check before any new transfer of health data abroad | [R-POPIA-57] |
| Automated decisions | No decision with legal or substantial effect based solely on automated profiling, unless an exception applies; the person can make representations and is told the underlying logic | Scenario 12 (payment plans) | [R-POPIA-71] |
| Transfers abroad | Only to a recipient bound by law, binding corporate rules or an agreement giving substantially similar protection, or with consent, or for a contract | Most AI providers process outside South Africa | [R-POPIA-72] |
| Information Officer | Registered with the Regulator before taking up duties; deputies designated | | [R-POPIA-55] |
| IO's additional duties (Regulations) | A compliance framework, continually improved, and personal information impact assessments | Modules 05 and 06 | [R-POPIA-REG-4] |
| PAIA manual | Every private body has a PAIA manual, including POPIA processing details | | [R-PAIA-51] |
| Direct marketing | Electronic marketing needs consent, or an existing customer with an opt-out each time | AI-generated marketing campaigns | [R-POPIA-69] |

## 3. GDPR (EU clinics' data)

| Requirement | Plain English | Ref |
|---|---|---|
| Principles | Lawful, fair, transparent; purpose-limited; minimised; accurate; storage-limited; secure; accountable | [R-GDPR-5] |
| Lawful basis | Six bases; health data also needs an Art 9 condition | [R-GDPR-6] [R-GDPR-9] |
| By design and by default | Build protection in; minimum data by default | [R-GDPR-25] |
| Processors | Binding contract with set terms with every processor, incl. AI providers | [R-GDPR-28] |
| Records | Records of processing activities | [R-GDPR-30] |
| Security | Risk-appropriate measures: pseudonymisation, encryption, resilience, testing | [R-GDPR-32] |
| Breaches | Supervisory authority without undue delay and, where feasible, within 72 hours; people affected when high risk | [R-GDPR-33] [R-GDPR-34] |
| DPIA | For likely high-risk processing, such as large-scale health data | [R-GDPR-35] |
| Automated decisions | Right not to be subject to solely automated decisions with significant effects, with exceptions and safeguards | [R-GDPR-22] |
| Transfers | Adequacy, standard contractual clauses, or another Chapter V ground | [R-GDPR-44] |
| Fines | Up to EUR 10m/2% or EUR 20m/4% of worldwide annual turnover | [R-GDPR-83] |

## 4. HIPAA (US partner's protected health information)

| Requirement | Plain English | Ref |
|---|---|---|
| Business associate contract | We may handle the partner's PHI only under a contract with the required terms, flowed down to our subcontractors (incl. AI providers) | [R-HIPAA-504] |
| Security Rule | Risk analysis, training, incident procedures (administrative); access control, audit controls, integrity, authentication, transmission security (technical) | [R-HIPAA-308] [R-HIPAA-312] |
| De-identification (Safe Harbor) | All 18 identifiers removed, of the person and of relatives, employers and household members, **and** no actual knowledge that the rest could identify them. Removing a name and date of birth is not enough | [R-HIPAA-514] |
| Breach notification | We tell the partner without unreasonable delay, within 60 days at most; they notify individuals, HHS and (more than 500 residents of a State) the media | [R-HIPAA-410] [R-HIPAA-404] [R-HIPAA-406] [R-HIPAA-408] |

*Status: the January 2025 proposed update to the Security Rule had not been finalised as of December 2026; the current rule applies.*

## 5. PCI DSS v4.0.1

| Requirement (number and title) | Why it matters for AI | Ref |
|---|---|---|
| 3.2.1 Keep account data storage to a minimum; 3.3.1 no sensitive authentication data after authorisation | A card number in a prompt is stored by the AI provider and in logs | [R-PCI-3] |
| 3.4.1 Mask PAN when displayed; 3.5.1 PAN unreadable where stored | AI outputs and logs must never show full card numbers | [R-PCI-3] |
| 4.2.1-4.2.2 Protect PAN in transmission, incl. end-user messaging | Chat and email are end-user messaging | [R-PCI-4.2] |
| Req 10 Logging and monitoring | Audit trail of access; keep 12 months, 3 immediately available | [R-PCI-10] |
| 12.10.1 Incident response plan; **12.10.7 response when PAN is found where it isn't expected** | A card number pasted into an AI tool or found in a log triggers 12.10.7 | [R-PCI-12.10.1] [R-PCI-12.10.7] |

The PCI Security Standards Council published guidance on AI systems in 2026; it's useful but **not mandatory**, and the standard prevails [R-PCI-AI]. The simplest strategy is to keep card data out of AI entirely, which is what the gateway enforces.

## 6. ISO/IEC 27001:2022 and SOC 2: controls most relevant to AI

| Theme | ISO/IEC 27001 Annex A | SOC 2 |
|---|---|---|
| Suppliers and cloud (AI providers) | A.5.19-5.23 [R-ISO-5.19] | CC9.2 [R-SOC2-CC9.2] |
| Incident management | A.5.24-5.28 [R-ISO-5.24] | CC7.3-CC7.5 [R-SOC2-CC7.3] |
| Privacy and PII | A.5.34 [R-ISO-5.34] | C1.1-C1.2 [R-SOC2-C1] |
| Training | A.6.3 [R-ISO-6.3] | |
| Data masking; data leakage prevention | A.8.11, A.8.12 [R-ISO-8.11] [R-ISO-8.12] | CC6.7 [R-SOC2-CC6.7] |
| Logging and monitoring | A.8.15 [R-ISO-8.15] | CC7.2 [R-SOC2-CC7.2] |
| Authentication; access | A.8.5 [R-ISO-8.5] | CC6.1 [R-SOC2-CC6.1] |
| Secure coding; change management | A.8.28, A.8.32 [R-ISO-8.28] [R-ISO-8.32] | CC8.1 [R-SOC2-CC8.1] |

## 7. AI-specific frameworks

| Framework | What it gives us | Ref |
|---|---|---|
| **NIST AI RMF 1.0** | Four functions to organise AI risk work: **Govern** (policies, roles), **Map** (context and risks), **Measure** (test and track), **Manage** (act on risks). The Generative AI Profile adds risks specific to generative AI | [R-NIST-RMF] [R-NIST-600-1] |
| **ISO/IEC 42001:2023** | A certifiable AI management system; Annex A covers AI policy, impact assessment, data, the AI life cycle, and use of AI systems | [R-ISO-42001] |
| **EU AI Act** | Risk-based law. Prohibitions and AI literacy from 2 Feb 2025; general-purpose AI from 2 Aug 2025; high-risk obligations delayed to 2 Dec 2027 (stand-alone) and 2 Aug 2028 (embedded in products) | [R-EU-AI-ACT] |
| **OWASP Top 10 for LLMs (2025)** | The main security risks of LLM applications, incl. prompt injection (LLM01), sensitive information disclosure (LLM02) and excessive agency (LLM06) | [R-OWASP-LLM] |

## 8. Common misconceptions (corrected)

| Often said | Correct position |
|---|---|
| "POPIA gives us 72 hours to report a breach" | That's GDPR. POPIA says "as soon as reasonably possible", with no fixed hours and no risk threshold [R-POPIA-22] |
| "Children's data is special personal information" | It's a separate POPIA category, with its own rules [R-POPIA-34] |
| "POPIA requires explicit consent for health data" | POPIA s 27 says consent, and offers other authorisations (s 32 for health); "explicit consent" is GDPR wording [R-POPIA-27] [R-GDPR-9] |
| "Removing names makes health data HIPAA de-identified" | Safe Harbor needs all 18 identifiers removed and no actual knowledge of re-identifiability [R-HIPAA-514] |
| "SOC 2 certification" | SOC 2 is an attestation report, not a certificate [R-SOC2-NATURE] |
| "ISO 27001 and SOC 2 require annual penetration tests" | Of these frameworks, only PCI DSS requires them explicitly |
| "AES-256, TLS 1.3 and 90-day key rotation are compliance requirements" | Sensible choices, but none of these frameworks mandates those specific settings |
| "Every company needs a GDPR Data Protection Officer" | Only in specific cases; under POPIA, the Information Officer (registered) is required |

<!-- references:start (generated by scripts/build_docs.py) -->

## References

| Key | Source | Confidence |
|---|---|---|
| R-SOC2-NATURE | [SOC 2 is an attestation report by a licensed CPA firm (Type 1 design; Type 2 operating effectiveness over a period), not a certification](https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022) | medium |
| R-POPIA-11 | [POPIA s 11: consent, justification and objection (six lawful grounds)](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-10 | [POPIA s 10: minimality](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-14 | [POPIA s 14: retention and restriction of records](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-18 | [POPIA s 18: notification to data subject when collecting](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-19 | [POPIA s 19: security measures on integrity and confidentiality](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-21 | [POPIA s 21: written contract with operators; operator notifies immediately](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-22 | [POPIA s 22: notification of security compromises](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-IR-PORTAL | [Information Regulator: security compromises must be reported through the eServices portal since 1 April 2025 (media statement 7 April 2025; fact sheet 19 August 2025)](https://inforegulator.org.za/2025/08/19/fact-sheet-handling-of-security-compromises/) | high |
| R-POPIA-26 | [POPIA s 26: special personal information (religion/philosophy, race, trade union, politics, health, sex life, biometrics, criminal behaviour)](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-32 | [POPIA s 32: authorisation concerning health or sex life](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-34 | [POPIA ss 34-35: personal information of children (prior consent of a competent person)](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-57 | [POPIA s 57: processing subject to prior authorisation by the Regulator](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-71 | [POPIA s 71: automated decision making](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-72 | [POPIA s 72: transfers of personal information outside South Africa](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-55 | [POPIA ss 55-56: Information Officer duties (registration before taking up duties) and deputies](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-REG-4 | [POPIA Regulations, reg 4 (as amended, in force 17 April 2025): Information Officer's additional duties, incl. compliance framework (4(1)(a)) and personal information impact assessment (4(1)(b))](https://www.gov.za/sites/default/files/gcis_document/202504/52523gon6126.pdf) | high |
| R-PAIA-51 | [PAIA (Act 2 of 2000) s 51: manual of a private body (all private bodies since the exemption ended 31 Dec 2021)](https://www.gov.za/sites/default/files/gcis_document/201409/a2-000.pdf) | medium |
| R-POPIA-69 | [POPIA s 69: direct marketing by electronic communications](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-GDPR-5 | [GDPR Art 5: principles (incl. data minimisation, storage limitation, accountability)](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-6 | [GDPR Art 6: lawfulness of processing (six bases)](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-9 | [GDPR Art 9: special categories of personal data, incl. health](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-25 | [GDPR Art 25: data protection by design and by default](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-28 | [GDPR Art 28: processors (binding contract)](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-30 | [GDPR Art 30: records of processing activities](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-32 | [GDPR Art 32: security of processing](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-33 | [GDPR Art 33: breach notification to the supervisory authority, without undue delay and where feasible within 72 hours](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-34 | [GDPR Art 34: communication of a breach to data subjects when high risk](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-35 | [GDPR Art 35: data protection impact assessment](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-22 | [GDPR Art 22: automated individual decision-making](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-44 | [GDPR Arts 44-49: transfers outside the EEA (adequacy, standard contractual clauses, derogations)](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-83 | [GDPR Art 83: fines up to EUR 10m/2% or EUR 20m/4% of worldwide turnover](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-HIPAA-504 | [45 CFR 164.502(e), 164.504(e): business associate contracts](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-HIPAA-308 | [45 CFR 164.308: administrative safeguards (risk analysis, training, incident procedures, business associate contracts)](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-HIPAA-312 | [45 CFR 164.312: technical safeguards (access control, audit controls, integrity, authentication, transmission security)](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-HIPAA-514 | [45 CFR 164.514(b)(2): Safe Harbor de-identification (18 identifiers, plus no actual knowledge of re-identifiability)](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-HIPAA-410 | [45 CFR 164.410: business associate notifies the covered entity](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-HIPAA-404 | [45 CFR 164.404: notice to individuals, without unreasonable delay and within 60 calendar days of discovery](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-HIPAA-406 | [45 CFR 164.406: notice to the media for more than 500 residents of a State](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-HIPAA-408 | [45 CFR 164.408: notice to HHS (with individuals for 500+; annual log for fewer than 500)](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-PCI-3 | [PCI DSS v4.0.1 Req 3: protect stored account data (3.2.1 minimise; 3.3.1 no sensitive authentication data after authorisation; 3.4.1 mask PAN when displayed; 3.5.1 PAN unreadable when stored)](https://www.pcisecuritystandards.org/document_library/) | high |
| R-PCI-4.2 | [PCI DSS v4.0.1 4.2.1-4.2.2: protect PAN in transmission, incl. end-user messaging (chat, email)](https://www.pcisecuritystandards.org/document_library/) | high |
| R-PCI-10 | [PCI DSS v4.0.1 Req 10: log and monitor all access (10.5.1: keep 12 months, 3 immediately available)](https://www.pcisecuritystandards.org/document_library/) | high |
| R-PCI-12.10.1 | [PCI DSS v4.0.1 12.10.1: incident response plan](https://www.pcisecuritystandards.org/document_library/) | high |
| R-PCI-12.10.7 | [PCI DSS v4.0.1 12.10.7: response procedures when PAN is found where it isn't expected (required since 31 March 2025)](https://www.pcisecuritystandards.org/document_library/) | high |
| R-PCI-AI | [PCI SSC 'Security Considerations for AI Systems' (Sept 2026) and AI guidance (Oct 2026): non-mandatory guidance](https://blog.pcisecuritystandards.org/just-published-security-considerations-for-ai-systems) | high |
| R-ISO-5.19 | [ISO/IEC 27001:2022 A.5.19-5.23: supplier relationships and use of cloud services](https://www.iso.org/standard/27001) | medium |
| R-SOC2-CC9.2 | [SOC 2 CC9.2: vendor and business partner risk](https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022) | medium |
| R-ISO-5.24 | [ISO/IEC 27001:2022 A.5.24-5.28: incident management (planning, assessment, response, learning, evidence)](https://www.iso.org/standard/27001) | medium |
| R-SOC2-CC7.3 | [SOC 2 CC7.3-CC7.5: evaluating, responding to and recovering from security incidents](https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022) | medium |
| R-ISO-5.34 | [ISO/IEC 27001:2022 A.5.34: privacy and protection of PII](https://www.iso.org/standard/27001) | medium |
| R-SOC2-C1 | [SOC 2 C1.1-C1.2: identifying and disposing of confidential information](https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022) | medium |
| R-ISO-6.3 | [ISO/IEC 27001:2022 A.6.3: information security awareness, education and training](https://www.iso.org/standard/27001) | medium |
| R-ISO-8.11 | [ISO/IEC 27001:2022 A.8.11: data masking](https://www.iso.org/standard/27001) | medium |
| R-ISO-8.12 | [ISO/IEC 27001:2022 A.8.12: data leakage prevention](https://www.iso.org/standard/27001) | medium |
| R-SOC2-CC6.7 | [SOC 2 CC6.7: restricting transmission, movement and removal of information](https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022) | medium |
| R-ISO-8.15 | [ISO/IEC 27001:2022 A.8.15: logging](https://www.iso.org/standard/27001) | medium |
| R-SOC2-CC7.2 | [SOC 2 CC7.2: monitoring for anomalies](https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022) | medium |
| R-ISO-8.5 | [ISO/IEC 27001:2022 A.8.5: secure authentication](https://www.iso.org/standard/27001) | medium |
| R-SOC2-CC6.1 | [SOC 2 CC6.1: logical access security](https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022) | medium |
| R-ISO-8.28 | [ISO/IEC 27001:2022 A.8.28: secure coding](https://www.iso.org/standard/27001) | medium |
| R-ISO-8.32 | [ISO/IEC 27001:2022 A.8.32: change management](https://www.iso.org/standard/27001) | medium |
| R-SOC2-CC8.1 | [SOC 2 CC8.1: change management](https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022) | medium |
| R-NIST-RMF | [NIST AI 100-1, AI Risk Management Framework 1.0 (Jan 2023): Govern, Map, Measure, Manage](https://www.nist.gov/itl/ai-risk-management-framework) | high |
| R-NIST-600-1 | [NIST AI 600-1, Generative AI Profile (26 July 2024)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) | medium |
| R-ISO-42001 | [ISO/IEC 42001:2023: AI management system (certifiable; Annex A: 38 controls in 9 areas, incl. A.5 impact assessment, A.7 data, A.9 use of AI systems)](https://www.iso.org/standard/81230.html) | medium |
| R-EU-AI-ACT | [EU AI Act, Regulation (EU) 2024/1689: prohibitions and AI literacy from 2 Feb 2025; GPAI from 2 Aug 2025; general application 2 Aug 2026; high-risk delayed by the AI Omnibus to 2 Dec 2027 (stand-alone) and 2 Aug 2028 (embedded); applies to non-EU providers and deployers whose output is used in the EU (Art 2)](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) | high |
| R-OWASP-LLM | [OWASP Top 10 for LLM Applications 2025 (LLM01 Prompt Injection; LLM02 Sensitive Information Disclosure; LLM06 Excessive Agency)](https://genai.owasp.org/llm-top-10/) | high |
| R-POPIA-27 | [POPIA s 27: general authorisation for special personal information](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |

Full list, with how each source was checked: Annexure B.

<!-- references:end -->
