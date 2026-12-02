# 10 · Certification and compliance programmes: SOC 2, ISO/IEC 27001, PCI DSS, HIPAA, GDPR

**For:** anyone who sells to, works for, or advises organisations that ask "are you SOC 2 / ISO 27001 / PCI / HIPAA / GDPR compliant?", in any country. **Time:** 60 minutes; then use it as a reference. **After this module you can:** explain what each programme is and who decides you meet it, plan the route to it, and list the systems a company needs in place.

> Plain-English summaries, checked against primary sources on 2 December 2026 (Annexure B). Standards are copyrighted: requirement numbers and titles only. Costs and durations vary by auditor and scope; where a duration is given it's market practice, not a rule. Not legal advice.

## 1. The one thing most people get wrong: "certified"

| Programme | What you actually get | Who decides | Correct way to say it |
|---|---|---|---|
| **ISO/IEC 27001** | A **certificate** from an accredited certification body, for a defined scope, valid 3 years | The certification body (accredited by a national body such as SANAS, UKAS or ANAB) | "ISO/IEC 27001:2022 certified, scope: …" |
| **SOC 2** | An **attestation report** from a licensed CPA firm. Not a certificate | The CPA firm's opinion; your customers decide whether it satisfies them | "We have a SOC 2 Type 2 report covering …" |
| **PCI DSS** | **Validated compliance**: a Report on Compliance or a Self-Assessment Questionnaire, plus an Attestation of Compliance | Your acquiring bank and the card brands (not the PCI Security Standards Council) | "PCI DSS v4.0.1 compliant, validated by SAQ A / ROC" |
| **HIPAA** | **No official certification exists.** HHS doesn't certify or recognise private "HIPAA certifications" | HHS Office for Civil Rights, when it investigates | "We meet our HIPAA obligations as a business associate" |
| **GDPR** | **No mandatory certification.** Voluntary, scheme-specific certification of processing operations exists (European Data Protection Seals) | Supervisory authorities (regulators) | "We comply with GDPR"; "this processing is certified under Europrivacy" (if true) |

Sources: [R-ISO-ACCRED] [R-SOC2-SUITE] [R-PCI-ENFORCE] [R-HIPAA-CERT] [R-GDPR-42]

## 2. SOC 2

**What it is.** An independent examination of a service organisation's controls, reported by a licensed CPA firm under the AICPA's attestation standards, against the 2017 Trust Services Criteria [R-SOC2-SUITE] [R-SOC2-TYPES]. It's the default assurance US companies ask of their software and service suppliers, and increasingly elsewhere.

**Scope choices**

| Choice | Options |
|---|---|
| Trust Services Categories | **Security** (the common criteria, in every report) plus any of **Availability, Processing Integrity, Confidentiality, Privacy**, based on what you promise customers |
| Report type | **Type 1:** controls are suitably designed at a point in time. **Type 2:** controls operated effectively over a period; the AICPA sets no minimum period, and 3-12 months is common practice [R-SOC2-PERIOD] |
| Distribution | SOC 2 reports are for customers and their auditors (shared under NDA or a trust portal); a **SOC 3** is a short general-use version you can publish |

**The route (market practice)**
1. **Scope:** which system, which categories, Type 1 or Type 2.
2. **Readiness assessment:** compare your controls with the criteria; list the gaps.
3. **Remediate:** write policies, implement controls, start collecting evidence.
4. **Type 1** (optional first step), then the **Type 2 observation period**.
5. **CPA fieldwork:** the auditor tests controls and samples evidence.
6. **Report:** opinion, management's assertion, system description, tests and results, exceptions, and the controls your customers must operate themselves.
7. **Repeat yearly**; between reports, a **bridge letter** from management covers the gap (not audited).

**Watch:** the AICPA has proposed **2027 Trust Services Criteria** (comments closed 15 January 2027; they would apply from 31 December 2027) that add AI-related points of focus. The 2017 criteria apply today [R-SOC2-2027].

## 3. ISO/IEC 27001:2022

**What it is.** The international standard for an **information security management system (ISMS)**: a management system that finds information security risks and treats them, with leadership commitment, measurement and continual improvement. It's the most widely recognised security certification worldwide, often required by European, Australian, African and government buyers.

**Structure**

| Part | Content |
|---|---|
| Clauses 4-10 (mandatory) | 4 Context · 5 Leadership · 6 Planning (incl. **6.1.2 risk assessment**, **6.1.3 risk treatment and the Statement of Applicability**, 6.3 planning for changes) · 7 Support · 8 Operation · 9 Performance evaluation (**9.2 internal audit, 9.3 management review**) · 10 Improvement |
| Annex A | **93 controls in 4 themes**: Organizational (37), People (8), Physical (14), Technological (34) [R-ISO-MD26] |
| Statement of Applicability (SoA) | Lists every Annex A control: included or excluded, why, and whether it's implemented |
| Amendment 1:2024 | Organisations must consider whether climate change is a relevant issue [R-ISO-AMD1] |

**The route**
1. **Scope** the ISMS (which organisation, locations, systems, services). The certificate covers only this scope.
2. **Leadership**: an information security policy, roles, objectives.
3. **Risk assessment and treatment**: identify, analyse and evaluate risks; choose controls; write the SoA and the risk treatment plan; risk owners approve.
4. **Implement** controls and the documented information the standard requires; train staff.
5. **Operate and measure** for a period; run an **internal audit** and a **management review**.
6. **Stage 1 audit** (readiness and documents), then **Stage 2** (is the ISMS implemented and effective?) by an **accredited certification body** [R-ISO-CYCLE].
7. **Certificate for 3 years**, with **surveillance audits** in years 1 and 2 and a **recertification** audit before expiry.

**Know these facts:** ISO doesn't certify anyone itself; certification bodies do. All 2013-edition certificates expired or were withdrawn by **31 October 2025**. The international accreditation forum (IAF) was replaced by **Global Accreditation Cooperation Inc.** on 1 January 2026 [R-ISO-MD26] [R-ISO-ACCRED]. In South Africa, check the certification body's **SANAS** accreditation [R-SANAS].

**Related certifiable standards:** **ISO/IEC 27701:2025** (privacy information management, now standalone) [R-ISO-27701] and **ISO/IEC 42001** (AI management system) [R-ISO-42001].

## 4. PCI DSS v4.0.1

**What it is.** The payment card industry's security standard for anyone who **stores, processes or transmits cardholder data**, or can affect its security. Required worldwide by the card brands, enforced through your **acquiring bank**; the PCI Security Standards Council writes the standard but doesn't enforce it [R-PCI-ENFORCE].

**The 12 requirements, under 6 goals** [R-PCI-GOALS]

| Goal | Requirements |
|---|---|
| Build and maintain a secure network and systems | 1 Network security controls · 2 Secure configurations |
| Protect account data | 3 Protect stored account data · 4 Strong cryptography over open, public networks |
| Maintain a vulnerability management programme | 5 Anti-malware · 6 Secure systems and software |
| Implement strong access control | 7 Need-to-know access · 8 Identify and authenticate users · 9 Physical access |
| Regularly monitor and test networks | 10 Log and monitor all access · 11 Test security regularly |
| Maintain an information security policy | 12 Policies and programmes |

**How you validate depends on your level** (Visa's levels shown; Mastercard's are similar, so confirm with your acquirer) [R-VISA-LEVELS] [R-MC-LEVELS]

| Merchant level (Visa transactions a year) | Validation |
|---|---|
| **1**: over 6 million | Annual **Report on Compliance (ROC)** by a QSA; quarterly ASV scans; AOC |
| **2**: 1-6 million | Annual **SAQ**; quarterly ASV scans; AOC |
| **3**: 20,000-1 million e-commerce | Annual SAQ; quarterly ASV scans; AOC |
| **4**: under 20,000 e-commerce, and others up to 1 million | **Set by your acquirer** |

Service providers handling more than 300,000 Visa transactions a year are Level 1 (ROC).

**Self-Assessment Questionnaires (v4.0.1): 10 types**, chosen by how you take payments, from **SAQ A** (all card handling fully outsourced, e.g. a hosted payment page) to **SAQ D** (everything else) [R-PCI-SAQ]. Even SAQ A now includes quarterly external scans by an Approved Scanning Vendor.

**Testing you must schedule:** internal vulnerability scans every 3 months; **external scans every 3 months by an ASV**; penetration tests every 12 months and after significant changes (the tester needn't be a QSA or ASV); segmentation tests [R-PCI-GOALS]. Requirements that were "best practice until 31 March 2025" are now mandatory.

**The best strategy is scope reduction**: keep card data out of your systems with a hosted payment page, tokenization or validated P2PE. Scope shrinks, but it never disappears: "a compliant payment provider doesn't make you compliant" [R-PCI-SCOPE]. For AI, this is why the gateway blocks card numbers: an AI tool that receives a card number is in PCI scope.

## 5. HIPAA

**What it is.** US federal law protecting **protected health information (PHI)**. It applies to **covered entities** (health plans, clearinghouses, and providers that transact electronically) and to their **business associates**: anyone who creates, receives, maintains or transmits PHI for them, **including subcontractors** [R-HIPAA-160]. A foreign company processing a US provider's patient data is usually a business associate.

| Rule | What it requires |
|---|---|
| **Privacy Rule** | When PHI may be used and disclosed; patients' rights |
| **Security Rule** | Administrative, physical and technical safeguards for electronic PHI [R-HIPAA-308] [R-HIPAA-312]. Specifications are **required** or **addressable**; addressable means assess it, then implement it or document why an equivalent is used, **not optional** [R-HIPAA-306] |
| **Breach Notification Rule** | Notify individuals, HHS and sometimes the media; business associates notify the covered entity (module 07) [R-HIPAA-404] [R-HIPAA-410] |
| **Enforcement Rule** | Investigations and civil money penalties by **HHS OCR**, in four tiers by culpability; the current top calendar-year cap is **$2,190,294** (2025 amounts, unchanged for 2026) [R-HIPAA-CMP] |

**The route** (no certificate at the end):
1. Confirm your role: covered entity or business associate.
2. Sign a **business associate agreement** with each client, and flow it down to your subcontractors, including AI providers [R-HIPAA-504].
3. Do an accurate, thorough **risk analysis**; implement safeguards; document policies and decisions.
4. **Train** the workforce; run **periodic evaluations**.
5. Have breach procedures ready; breaches of 500 or more are listed publicly on the OCR portal [R-HIPAA-PORTAL].

**Optional assurance:** **HITRUST CSF** is a private, certifiable framework that many US healthcare buyers ask for; it isn't a government HIPAA certification [R-HITRUST]. Some suppliers also use SOC 2 + HIPAA mapping.

## 6. GDPR

**What it is.** EU law on personal data (Module 02 covers the obligations). It applies to organisations in the EU, and to organisations outside it that **offer goods or services to people in the EU or monitor their behaviour** (Art 3(2)), including South African, US and Australian service providers acting as processors for EU clients.

**The route: accountability, not a certificate**

| Step | What it means | Ref |
|---|---|---|
| Map | Records of processing activities | [R-GDPR-30] |
| Lawful basis | A basis for each purpose; Art 9 condition for health | [R-GDPR-6] [R-GDPR-9] |
| Contracts | Art 28 terms with processors and sub-processors | [R-GDPR-28] |
| Representative | Non-EU organisations in scope appoint an EU representative in writing (narrow exemptions) | [R-GDPR-27] |
| DPO | Required for public authorities, large-scale monitoring, or large-scale special-category data | [R-GDPR-37] |
| DPIAs | For likely high-risk processing | [R-GDPR-35] |
| Rights | Answer access, erasure and other requests **within one month** (extendable by two) | [R-GDPR-12] |
| Security and breaches | Risk-based security; 72 hours to the regulator where feasible | [R-GDPR-32] [R-GDPR-33] |
| Transfers | Adequacy, SCCs or another Chapter V tool for data leaving the EEA | [R-GDPR-44] |

**Transfers in practice (December 2026):**
- **Adequacy decisions** cover, among others, the UK, Japan, Korea, Canada (commercial), New Zealand, Switzerland, Brazil and the US (for Data Privacy Framework-certified companies). **South Africa, Australia and India have none** [R-EU-ADEQUACY].
- For other countries, use the **2021 Standard Contractual Clauses** [R-EU-SCC].
- The **EU-US Data Privacy Framework** was upheld by the General Court in September 2025, but an appeal is pending at the Court of Justice: keep SCCs as a fallback for US transfers [R-EU-DPF].

**Voluntary certification:** EDPB-approved **European Data Protection Seals** (for example Europrivacy, EuroPriSe) certify specific processing operations for up to 3 years. They don't reduce your responsibility [R-GDPR-42].

## 7. What systems a company needs: one programme, five outcomes

Most of what these programmes ask for is the same work. Build these once and map them (Annexure C). The "Serves" column is an **indicative** map to help you find the right clauses; the requirement numbers checked against primary sources are the ones cited elsewhere in this module and listed in Annexure B.

| System | What it is | Serves |
|---|---|---|
| **Governance** | Named owner (CISO / Information Officer / DPO as applicable), policies, management review | All; ISO clause 5, SOC 2 CC1-CC2 |
| **Asset and data inventory** | Systems, data stores, data flows, records of processing, AI register | ISO A.5.9, GDPR Art 30, PCI scoping, POPIA s 17 |
| **Risk management** | Risk register, assessment method, treatment plans, yearly review | ISO 6.1, SOC 2 CC3, HIPAA risk analysis, PCI 12.3 |
| **Identity and access** | SSO, MFA, least privilege, joiner-mover-leaver process, quarterly access reviews | ISO A.5.15-5.18, A.8.5; SOC 2 CC6; PCI 7-8; HIPAA 164.312 |
| **Data protection** | Classification, encryption in transit and at rest, masking and DLP (the gateway), retention and deletion | ISO A.8.10-8.12; PCI 3-4; GDPR 25/32; POPIA s 19 |
| **Secure development and change** | Code review, CI tests, secrets management, change approvals, separate environments | ISO A.8.25-8.32; SOC 2 CC8; PCI 6 |
| **Logging and monitoring** | Central logs, alerting, retention (PCI: 12 months, 3 at hand), tamper protection | ISO A.8.15-8.16; SOC 2 CC7; PCI 10; HIPAA audit controls |
| **Vulnerability management** | Patching, scanning (quarterly for PCI), penetration tests | ISO A.8.8; PCI 11; SOC 2 CC7.1 |
| **Supplier management** | Due diligence, contracts (DPA / operator / BAA), monitoring | ISO A.5.19-5.23; SOC 2 CC9.2; GDPR 28; HIPAA BAAs |
| **Incident response** | Playbook, roles, notification deadlines per law, exercises | ISO A.5.24-5.28; SOC 2 CC7.3-7.5; PCI 12.10; breach laws (module 07) |
| **Business continuity** | Backups, tested restores, continuity plans | ISO A.5.29-5.30; SOC 2 Availability |
| **People** | Background checks where lawful, training, acceptable use, disciplinary process | ISO A.6; HIPAA training; PCI 12.6 |
| **Evidence** | A place where each control's evidence is collected automatically and dated (`govkit controls` is a small example) | Every audit |

## 8. Which one first?

| If your clients are... | Start with |
|---|---|
| US companies buying software or services | **SOC 2** (Type 1, then Type 2) |
| European, African, Australian, Asian or government buyers | **ISO/IEC 27001** |
| Anyone, and you take card payments | **PCI DSS** (reduce scope first: hosted payment page) |
| US healthcare | **HIPAA** obligations via BAAs; consider **HITRUST** if buyers ask |
| EU organisations, or you process EU residents' data | **GDPR** accountability; an EU representative if Art 27 applies; SCCs for transfers |

A company that builds the systems in section 7 once can usually produce SOC 2 and ISO/IEC 27001 evidence from the same controls. The AICPA publishes a SOC 2 to ISO 27001 mapping, but the version found dates from 2018 and probably maps the 2013 edition, so map to 2022 yourself [R-AICPA-MAP].

## Check yourself

1. A client asks for your "SOC 2 certificate". What do you send, and how do you describe it?
2. A competitor shows an ISO/IEC 27001:2013 certificate dated 2023. Is it valid in December 2026?
3. Your payment provider is PCI DSS Level 1. Does that make your website compliant?
4. A US clinic asks if you're "HIPAA certified". What's the accurate answer?
5. An EU client wants to send patient data to your servers in South Africa. What transfer tool do you need?

*Answers: (1) your SOC 2 Type 2 report, under NDA: an attestation report, not a certificate. (2) No: all 2013 certificates expired or were withdrawn by 31 October 2025. (3) No: a compliant provider reduces your scope but doesn't make you compliant; you still validate, probably with SAQ A or A-EP. (4) There's no official HIPAA certification; explain your BAA, risk analysis and safeguards, and offer SOC 2 or HITRUST evidence if you have it. (5) South Africa has no EU adequacy decision: Standard Contractual Clauses (or binding corporate rules), plus a transfer impact assessment.*

<!-- references:start (generated by scripts/build_docs.py) -->

## References

| Key | Source | Confidence |
|---|---|---|
| R-ISO-ACCRED | [Certification bodies accredited to ISO/IEC 17021-1 and ISO/IEC 27006-1:2024; IAF and ILAC replaced by Global Accreditation Cooperation Inc. from 1 Jan 2026](https://iaf.nu/en/news/iaf-publishes-md-for-transition-to-iso-iec-27006-12024/) | high |
| R-SOC2-SUITE | [AICPA SOC suite: SOC 2 covers five Trust Services Categories (Security, Availability, Processing Integrity, Confidentiality, Privacy); SOC 3 is general use](https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services) | high |
| R-PCI-ENFORCE | [PCI SSC FAQ 1015: PCI SSC does not manage compliance programmes or impose consequences; the payment brands and acquirers do](https://www.pcisecuritystandards.org/faqs/1015) | high |
| R-HIPAA-CERT | [HHS: no HIPAA certification is required, and HHS doesn't endorse private 'certifications'](https://www.hhs.gov/hipaa/for-professionals/faq/2003/are-we-required-to-certify-our-organizations-compliance-with-the-standards/index.html) | medium |
| R-GDPR-42 | [GDPR Arts 42-43: voluntary certification (max 3 years), EDPB-approved European Data Protection Seals](https://www.edpb.europa.eu/our-work-tools/accountability-tools/certification-mechanisms-seals-and-marks_en) | high |
| R-SOC2-TYPES | [SOC 2 Type 1 (design at a date) and Type 2 (operating effectiveness over a period), under AICPA AT-C 105/205; bridge letters](https://learn.microsoft.com/azure/compliance/offerings/offering-soc-2) | medium |
| R-SOC2-PERIOD | [No AICPA minimum Type 2 period; 3-12 months is market practice](https://cloudsecurityalliance.org/articles/what-should-the-scope-period-be-for-my-soc-2-type-2-report) | medium |
| R-SOC2-2027 | [AICPA proposed 2027 SOC 2 Trust Services Criteria (exposed 28 Oct 2026; comments to 15 Jan 2027; would apply from 31 Dec 2027); the 2017 criteria remain in force](https://www.aicpa-cima.com/news/article/aicpa-proposes-update-of-soc-2-r-trust-services-criteria-to-enhance-the-relevance-usability-and-value-of-cpas-reports) | high |
| R-ISO-MD26 | [IAF MD 26:2023: ISO/IEC 27001:2022 has 93 Annex A controls in 4 themes; transition ended 31 Oct 2025, when all 2013 certificates expired or were withdrawn](https://iaf.nu/iaf_system/uploads/documents/IAF_MD26_Issue_2_15012023.pdf) | high |
| R-ISO-AMD1 | [ISO/IEC 27001:2022/Amd 1:2024 climate action changes (23 Feb 2024)](https://webstore.iec.ch/publication/92579) | high |
| R-ISO-CYCLE | [ISO certification: Stage 1 and Stage 2 audits; 3-year certificate with annual surveillance audits and recertification](https://amtivo.com/uk/resources/technical/the-three-year-certification-cycle/) | medium |
| R-SANAS | [SANAS: South Africa's national accreditation body (Act 19 of 2006)](https://www.sanas.co.za/) | high |
| R-ISO-27701 | [ISO/IEC 27701:2025: standalone, certifiable privacy information management system (published 14 Oct 2025)](https://www.dnv.com/news/2025/iso-iec-27701-standard-update-release/) | medium |
| R-ISO-42001 | [ISO/IEC 42001:2023: AI management system (certifiable; Annex A: 38 controls in 9 areas, incl. A.5 impact assessment, A.7 data, A.9 use of AI systems)](https://www.iso.org/standard/81230.html) | medium |
| R-PCI-GOALS | [PCI DSS v4.0.1: 12 principal requirements under 6 goals; future-dated requirements mandatory since 31 March 2025; testing 11.3 (quarterly internal and ASV external scans) and 11.4 (penetration testing every 12 months)](https://www.pcisecuritystandards.org/document_library/) | high |
| R-VISA-LEVELS | [Visa compliance validation: merchant levels 1-4 and service provider levels 1-2; acquirers responsible for merchants' compliance](https://corporate.visa.com/en/resources/security-compliance.html) | high |
| R-MC-LEVELS | [Mastercard merchant and service provider levels (Site Data Protection programme; Mastercard's own pages couldn't be read, so confirm with your acquirer). PCI SSC FAQ 1436 lists each brand's compliance programme](https://www.pcisecuritystandards.org/faqs/1436) | medium |
| R-PCI-SAQ | [PCI SSC: SAQs for PCI DSS v4.0.1 (10 types incl. A, A-EP, B, B-IP, C, C-VT, P2PE, SPoC, D)](https://pcisecuritystandards.org/wp-content/uploads/2024/10/SAQs_for_PCI_DSS_v4.0.1_Bulletin.pdf) | high |
| R-PCI-SCOPE | [PCI SSC Tokenization Guidelines and PCI DSS v4.0.1 scoping: segmentation, P2PE, tokenization and outsourcing reduce but don't remove scope; a compliant provider doesn't make you compliant](https://listings.pcisecuritystandards.org/documents/Tokenization_Guidelines_Info_Supplement.pdf) | high |
| R-HIPAA-160 | [45 CFR 160.103: covered entity and business associate definitions (incl. subcontractors)](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-HIPAA-308 | [45 CFR 164.308: administrative safeguards (risk analysis, training, incident procedures, business associate contracts)](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-HIPAA-312 | [45 CFR 164.312: technical safeguards (access control, audit controls, integrity, authentication, transmission security)](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-HIPAA-306 | [45 CFR 164.306(d): required vs addressable implementation specifications (addressable is not optional)](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-HIPAA-404 | [45 CFR 164.404: notice to individuals, without unreasonable delay and within 60 calendar days of discovery](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-HIPAA-410 | [45 CFR 164.410: business associate notifies the covered entity](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-HIPAA-CMP | [45 CFR 160.404 and 102.3: civil money penalty tiers; 2025 amounts unchanged for 2026 (top calendar-year cap $2,190,294)](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-A/part-102) | high |
| R-HIPAA-504 | [45 CFR 164.502(e), 164.504(e): business associate contracts](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-HIPAA-PORTAL | [HHS OCR breach portal (breaches of 500+ listed publicly)](https://ocrportal.hhs.gov/ocr/breach/breach_report.jsf) | high |
| R-HITRUST | [HITRUST CSF: private, voluntary certifiable framework (e1, i1, r2); not a government HIPAA certification](https://hitrustalliance.net/hitrust-framework) | high |
| R-GDPR-30 | [GDPR Art 30: records of processing activities](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-6 | [GDPR Art 6: lawfulness of processing (six bases)](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-9 | [GDPR Art 9: special categories of personal data, incl. health](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-28 | [GDPR Art 28: processors (binding contract)](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-27 | [GDPR Art 27: EU representative for non-EU controllers and processors in scope under Art 3(2)](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-37 | [GDPR Art 37: when a Data Protection Officer is mandatory](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-35 | [GDPR Art 35: data protection impact assessment](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-12 | [GDPR Art 12(3): respond to data subject requests within one month (extendable by two)](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-32 | [GDPR Art 32: security of processing](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-33 | [GDPR Art 33: breach notification to the supervisory authority, without undue delay and where feasible within 72 hours](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-44 | [GDPR Arts 44-49: transfers outside the EEA (adequacy, standard contractual clauses, derogations)](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-EU-ADEQUACY | [European Commission adequacy decisions (list incl. UK, Japan, Brazil, Canada, Korea; not South Africa)](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en) | high |
| R-EU-SCC | [EU Standard Contractual Clauses, Commission Implementing Decision (EU) 2021/914](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/standard-contractual-clauses-scc_en) | high |
| R-EU-DPF | [EU-US Data Privacy Framework (adequacy decision 2023/1795); upheld by the General Court in Latombe (T-553/23, 3 Sep 2025); appeal C-703/25 P pending](https://curia.europa.eu/jcms/upload/docs/application/pdf/2025-09/cp250106en.pdf) | high |
| R-AICPA-MAP | [AICPA mapping of the 2017 Trust Services Criteria to ISO 27001 (2018, members only; likely the 2013 edition)](https://www.aicpa-cima.com/resources/download/mapping-2017-trust-services-criteria-to-iso-27001) | high |

Full list, with how each source was checked: Annexure B.

<!-- references:end -->
