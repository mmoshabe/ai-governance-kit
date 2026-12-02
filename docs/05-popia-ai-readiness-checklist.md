# 05 · POPIA and AI readiness checklist

**For:** the Information Officer and managers. **Time:** half a day to complete honestly; repeat every 6 months. **How to use:** mark each item ✅ done (with the evidence), ⚠️ partly, or ❌ not done, and give every ⚠️ and ❌ an owner and a date. The evidence column is what an auditor or the Information Regulator would ask to see.

## A. Roles and accountability

| # | Item | Evidence | Ref |
|---|---|---|---|
| A1 | Information Officer registered with the Regulator before acting; deputies designated in writing | Registration confirmation; designation letters | [R-POPIA-55] |
| A2 | A compliance framework exists and is continually improved | Framework document; review minutes | [R-POPIA-REG-4] |
| A3 | Every AI system and AI-enabled automation has a named owner and a backup | AI register | [R-ISO-5.9] |
| A4 | Staff who use AI have completed modules 03 and 09 (builders also 04) | Training records | [R-ISO-6.3] |

## B. Knowing what we process

| # | Item | Evidence | Ref |
|---|---|---|---|
| B1 | AI register: every AI tool, model, automation, its purpose, data classes, provider and location | Register (reviewed quarterly) | [R-POPIA-17] |
| B2 | PAIA manual up to date, incl. purposes, categories, recipients, transfers abroad and security measures | Published manual | [R-PAIA-51] |
| B3 | A completed PIIA for every AI use of personal information, before go-live | PIIA register (module 06) | [R-POPIA-REG-4] |
| B4 | For EU data: a DPIA where processing is likely high-risk; records of processing | DPIAs; Art 30 records | [R-GDPR-35] [R-GDPR-30] |

## C. Lawful processing

| # | Item | Evidence | Ref |
|---|---|---|---|
| C1 | A documented lawful ground for each AI processing purpose | PIIA section 4 | [R-POPIA-11] |
| C2 | Special personal information (health) processed only under an s 27-33 authorisation | PIIA; gateway policy limits health to approved use cases | [R-POPIA-26] [R-POPIA-27] |
| C3 | Children's information only with a competent person's consent or another s 35 ground | PIIA | [R-POPIA-34] |
| C4 | Minimality: automations send only the fields needed | Automation reviews (SOP-NC-01, module 04) | [R-POPIA-10] |
| C5 | Patients and clients told about AI processing and transfers abroad | Notices | [R-POPIA-18] |
| C6 | No new purpose for existing data without checking it's compatible, or a new ground | PIIA for each new purpose | [R-POPIA-4] |

## D. AI-specific risks

| # | Item | Evidence | Ref |
|---|---|---|---|
| D1 | No decision with legal or substantial effect based solely on automated processing, unless an s 71 exception applies, with representation and explanation | List of AI-assisted decisions and their human review step | [R-POPIA-71] |
| D2 | Bias tested for AI that affects people (incl. proxies such as suburb or language) | Test results in the PIIA | [R-PEPUDA] |
| D3 | Prompt injection and excessive agency considered: AI tools can't act beyond their task, and outputs to people are reviewed | Design review; tool permissions | [R-OWASP-LLM] |
| D4 | AI output accuracy tested before go-live and monitored | Test reports; monitoring results | [R-NIST-RMF] |

## E. Providers and transfers

| # | Item | Evidence | Ref |
|---|---|---|---|
| E1 | Written operator agreement with every AI provider and no-code platform that processes personal information (security, immediate breach notification, confidentiality) | Signed agreements | [R-POPIA-21] |
| E2 | Business accounts only: no training on our data; retention known and minimised | Provider terms; settings screenshots | [R-POPIA-21] |
| E3 | Transfer basis documented for each provider outside South Africa | Agreement clauses; PIIA section 6 | [R-POPIA-72] |
| E4 | Prior authorisation checked for special or children's information going to a country without adequate protection | Decision record | [R-POPIA-57] |
| E5 | GDPR: Art 28 terms and a transfer mechanism; HIPAA: business associate agreements flowed down | Agreements | [R-GDPR-28] [R-HIPAA-504] |

## F. Security controls

| # | Item | Evidence | Ref |
|---|---|---|---|
| F1 | All AI traffic through the data-protection gateway; personal AI accounts blocked on work devices | Gateway configuration; device policy | [R-POPIA-19] [R-ISO-8.12] |
| F2 | Card numbers, credentials and health information blocked by default; masking of identifiers | `policy.yaml`; `govkit controls` report | [R-PCI-3] [R-ISO-8.11] |
| F3 | API keys held only by the gateway; staff and automations use gateway tokens | Gateway configuration | [R-ISO-8.5] |
| F4 | Tamper-evident audit log of AI requests, without the sensitive values; verified monthly | `govkit verify-audit` output | [R-ISO-8.15] [R-PCI-10] |
| F5 | Coding agents follow `AGENTS.md`, can't read secrets, and have no production access | Repository files; agent settings | [R-ISO-8.28] |

## G. Incidents and rights

| # | Item | Evidence | Ref |
|---|---|---|---|
| G1 | Incident playbook (module 07) known to the incident team; tabletop exercise every 6 months | Exercise records | [R-ISO-5.24] |
| G2 | Access to the Regulator's eServices portal set up in advance | Portal account | [R-IR-PORTAL] |
| G3 | Requests for access, correction and deletion reach AI systems too (prompts, outputs, vector stores) | Procedure; test request | [R-POPIA-23] |
| G4 | Retention periods set for prompts, outputs and logs, and deletion verified | Retention schedule | [R-POPIA-14] |

## Scoring

Count the ✅. Any ❌ in sections C, E or F for a system handling health or card data is a **stop**: fix it before that system processes real data. Report the result and the open actions to management after each review.

<!-- references:start (generated by scripts/build_docs.py) -->

## References

| Key | Source | Confidence |
|---|---|---|
| R-POPIA-55 | [POPIA ss 55-56: Information Officer duties (registration before taking up duties) and deputies](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-REG-4 | [POPIA Regulations, reg 4 (as amended, in force 17 April 2025): Information Officer's additional duties, incl. compliance framework (4(1)(a)) and personal information impact assessment (4(1)(b))](https://www.gov.za/sites/default/files/gcis_document/202504/52523gon6126.pdf) | high |
| R-ISO-5.9 | [ISO/IEC 27001:2022 A.5.9: inventory of information and other associated assets](https://www.iso.org/standard/27001) | medium |
| R-ISO-6.3 | [ISO/IEC 27001:2022 A.6.3: information security awareness, education and training](https://www.iso.org/standard/27001) | medium |
| R-POPIA-17 | [POPIA s 17: documentation of processing operations (with PAIA ss 14/51)](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-PAIA-51 | [PAIA (Act 2 of 2000) s 51: manual of a private body (all private bodies since the exemption ended 31 Dec 2021)](https://www.gov.za/sites/default/files/gcis_document/201409/a2-000.pdf) | medium |
| R-GDPR-35 | [GDPR Art 35: data protection impact assessment](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-30 | [GDPR Art 30: records of processing activities](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-POPIA-11 | [POPIA s 11: consent, justification and objection (six lawful grounds)](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-26 | [POPIA s 26: special personal information (religion/philosophy, race, trade union, politics, health, sex life, biometrics, criminal behaviour)](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-27 | [POPIA s 27: general authorisation for special personal information](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-34 | [POPIA ss 34-35: personal information of children (prior consent of a competent person)](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-10 | [POPIA s 10: minimality](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-18 | [POPIA s 18: notification to data subject when collecting](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-4 | [POPIA s 4: the eight conditions for lawful processing](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-71 | [POPIA s 71: automated decision making](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-PEPUDA | [PEPUDA (Act 4 of 2000) ss 1, 6, 13: unfair discrimination, including indirect discrimination by a policy or practice (employment is under the Employment Equity Act, s 5(3))](https://www.gov.za/sites/default/files/gcis_document/201409/a4-001.pdf) | high |
| R-OWASP-LLM | [OWASP Top 10 for LLM Applications 2025 (LLM01 Prompt Injection; LLM02 Sensitive Information Disclosure; LLM06 Excessive Agency)](https://genai.owasp.org/llm-top-10/) | high |
| R-NIST-RMF | [NIST AI 100-1, AI Risk Management Framework 1.0 (Jan 2023): Govern, Map, Measure, Manage](https://www.nist.gov/itl/ai-risk-management-framework) | high |
| R-POPIA-21 | [POPIA s 21: written contract with operators; operator notifies immediately](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-72 | [POPIA s 72: transfers of personal information outside South Africa](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-57 | [POPIA s 57: processing subject to prior authorisation by the Regulator](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-GDPR-28 | [GDPR Art 28: processors (binding contract)](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-HIPAA-504 | [45 CFR 164.502(e), 164.504(e): business associate contracts](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-POPIA-19 | [POPIA s 19: security measures on integrity and confidentiality](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-ISO-8.12 | [ISO/IEC 27001:2022 A.8.12: data leakage prevention](https://www.iso.org/standard/27001) | medium |
| R-PCI-3 | [PCI DSS v4.0.1 Req 3: protect stored account data (3.2.1 minimise; 3.3.1 no sensitive authentication data after authorisation; 3.4.1 mask PAN when displayed; 3.5.1 PAN unreadable when stored)](https://www.pcisecuritystandards.org/document_library/) | high |
| R-ISO-8.11 | [ISO/IEC 27001:2022 A.8.11: data masking](https://www.iso.org/standard/27001) | medium |
| R-ISO-8.5 | [ISO/IEC 27001:2022 A.8.5: secure authentication](https://www.iso.org/standard/27001) | medium |
| R-ISO-8.15 | [ISO/IEC 27001:2022 A.8.15: logging](https://www.iso.org/standard/27001) | medium |
| R-PCI-10 | [PCI DSS v4.0.1 Req 10: log and monitor all access (10.5.1: keep 12 months, 3 immediately available)](https://www.pcisecuritystandards.org/document_library/) | high |
| R-ISO-8.28 | [ISO/IEC 27001:2022 A.8.28: secure coding](https://www.iso.org/standard/27001) | medium |
| R-ISO-5.24 | [ISO/IEC 27001:2022 A.5.24-5.28: incident management (planning, assessment, response, learning, evidence)](https://www.iso.org/standard/27001) | medium |
| R-IR-PORTAL | [Information Regulator: security compromises must be reported through the eServices portal since 1 April 2025 (media statement 7 April 2025; fact sheet 19 August 2025)](https://inforegulator.org.za/2025/08/19/fact-sheet-handling-of-security-compromises/) | high |
| R-POPIA-23 | [POPIA s 23: access to personal information](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-14 | [POPIA s 14: retention and restriction of records](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |

Full list, with how each source was checked: Annexure B.

<!-- references:end -->
