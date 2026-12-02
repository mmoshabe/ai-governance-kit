# Verified facts for the AI governance and data protection training pack

Checked on 2026-12-02. The Gemini chat export (`gemini-chat-2026-12-02.txt`) was used only as a list of claims to test, never as a source.

**How to read this file**
- **Confidence:** *High* means checked against primary text. *Medium* means a secondary source or a paraphrase from memory backed by a secondary source. *Low* means unverified or contested.
- **POPIA wording** comes from the local extract of the official Gazette text: `popia-assistant/cache/chunks.json`, chunk ids `popia:sNN`. The local `regs:` chunks hold the **2018** Regulations only and do not include the April 2025 amendments.
- **Copyrighted standards** (ISO, PCI DSS, AICPA): only numbers and titles are recorded, with no quotations.
- **This is not legal advice.** Have the Information Officer or counsel confirm anything you rely on for a compliance decision.

---

## 1. South Africa: POPIA (Act 4 of 2013) and related law

Source for every POPIA section row below: the local Gazette extract `popia-assistant/cache/chunks.json`.

| Provision | Title | Plain-English summary | Source URL | Confidence |
|---|---|---|---|---|
| s1 "personal information" | Definitions | Information about an identifiable, living natural person **and, where applicable, an identifiable existing juristic person** (a company). Listed examples (a)–(h) include ID numbers, contact details, location, online identifiers, biometrics, opinions, and private correspondence. | local extract `popia:s1#2` | High |
| s1 "special personal information" | Definitions | Defined by cross-reference to s26. | `popia:s1#3` | High |
| s1 "operator" | Definitions | Someone who processes personal information for a responsible party under a contract or mandate, without coming under that party's direct authority. This is POPIA's equivalent of a GDPR "processor". | `popia:s1#2` | High |
| s1 "responsible party" | Definitions | The public or private body or person that, alone or with others, decides the purpose and means of processing. This is the equivalent of a "controller". | `popia:s1#3` | High |
| s10 | Minimality | Personal information may be processed only if it is adequate, relevant and not excessive for the purpose. | `popia:s10` | High |
| s11 | Consent, justification and objection | Gives six lawful grounds: consent, contract, legal obligation, the data subject's legitimate interest, a public-law duty, or the legitimate interest of the responsible party or a third party. The responsible party must prove consent. Consent can be withdrawn. A data subject can object to processing under grounds (d)–(f) and to direct marketing. | `popia:s11` | High |
| s14 | Retention and restriction of records | Keep records no longer than the purpose requires unless an exception applies (law, lawful functions, contract, or consent). Once there is no authority to keep a record, destroy, delete or de-identify it so it cannot be reconstructed (s14(4)–(5)). s14(6) sets out when processing must be restricted. | `popia:s14#1` | High |
| s18 | Notification to data subject when collecting | Take reasonably practicable steps so the data subject knows what is collected, by whom, for what purpose, whether supply is voluntary, any planned cross-border transfer, the recipients, their rights, and the right to complain to the Regulator. Exceptions are in s18(4). | `popia:s18#1-2` | High |
| s19 | Security measures on integrity and confidentiality | Take appropriate, reasonable technical and organisational measures. Identify foreseeable risks, set up safeguards, check regularly that they work, and update them. Have due regard to generally accepted security practice. | `popia:s19` | High |
| s20 | Information processed by operator or person acting under authority | An operator may process only with the responsible party's knowledge or authorisation and must keep the information confidential. | `popia:s20` | High |
| s21 | Security measures regarding information processed by operator | A **written contract** must require the operator to maintain s19 security. The operator must notify the responsible party **immediately** if there are reasonable grounds to believe there was unauthorised access or acquisition. | `popia:s21` | High |
| s22 | Notification of security compromises | **Who is notified:** the Regulator and the data subjects (unless their identity cannot be established), where there are reasonable grounds to believe personal information was accessed or acquired by an unauthorised person.<br>**When:** "as soon as reasonably possible" after discovery. Law enforcement needs and the steps needed to determine scope and restore systems may be taken into account. Notice to data subjects may be delayed only if SAPS-type bodies or the Regulator decide it would impede a criminal investigation.<br>**How, to data subjects:** in writing, by post, email, a prominent website notice, news media, or as the Regulator directs.<br>**Content:** the possible consequences, the measures taken or planned, recommended mitigation steps for the data subject, and the identity of the unauthorised person if known. The Regulator may also direct publicity (s22(6)).<br>There is **no fixed hour count and no risk threshold.** | `popia:s22` | High |
| s26 | Prohibition on processing special personal information | Covers religious or philosophical beliefs, race or ethnic origin, trade union membership, political persuasion, health, sex life, biometric information, and criminal behaviour (alleged offences or proceedings). Processing is prohibited unless s27 applies. | `popia:s26` | High |
| s27 | General authorisation concerning special personal information | Exceptions: consent; establishing, exercising or defending a right or obligation in law; international public law; research in the public interest or where consent is impracticable, with safeguards; information the data subject deliberately made public; or compliance with ss28–33. The Regulator may also authorise processing in the public interest. | `popia:s27` | High |
| ss28–33 | Specific authorisations | s28 religious/philosophical beliefs; s29 race/ethnic origin; s30 trade union membership; s31 political persuasion; s32 health or sex life; s33 criminal behaviour or biometric information. | `popia:s28`–`s33` | High |
| s32 | Authorisation concerning health or sex life | Health data may be processed by medical professionals and facilities (treatment and care), insurers and medical schemes (risk assessment if the data subject has not objected, or contract performance), schools, child-care bodies, prisons, and employers or pension funds (for laws, collective agreements, or reintegration). Those processing it must be bound by confidentiality. Inherited characteristics have their own limits (s32(5)). | `popia:s32#1-2` | High |
| s34 | Prohibition on processing personal information of children | Processing a child's personal information is prohibited unless s35 applies. A "child" is under 18. | `popia:s34`, `popia:s1#1` | High |
| s35 | General authorisation concerning personal information of children | Exceptions: **prior consent of a competent person** (a parent or guardian, not the child); legal rights or obligations; international public law; research with safeguards; information the child deliberately made public with a competent person's consent. The Regulator may also authorise processing. | `popia:s35` | High |
| s55 | Duties and responsibilities of Information Officer | The IO encourages compliance, handles requests, works with the Regulator on investigations, and otherwise ensures compliance. The IO may take up duties **only after being registered with the Regulator** (s55(2)). | `popia:s55` | High |
| s56 | Designation and delegation of deputy information officers | Every public and private body must provide for designating deputy IOs and delegating powers, following PAIA s17. | `popia:s56` | High |
| s57 | Processing subject to prior authorisation | Regulator authorisation is needed **before** processing in four cases: (a) linking unique identifiers for a new purpose with other parties' data; (b) processing criminal or objectionable-conduct information on behalf of third parties; (c) credit reporting; (d) transferring special personal information or children's information to a foreign country without adequate protection. It is needed once only. s57 does not apply where a code of conduct is in force (s57(3)). | `popia:s57` | High |
| s69 | Direct marketing by means of unsolicited electronic communications | Electronic direct marketing (calls, SMS, email, automatic calling machines) needs consent, or the recipient must be an existing customer marketed similar products with an opt-out offered each time. Non-customers may be asked for consent once only. Each message must identify the sender and give an opt-out address. Amended **Reg 6 (2025)**: opt-out does not count as consent, and consent may be obtained by email, phone, SMS, WhatsApp and similar channels, with telephonic requests recorded. | `popia:s69`; https://inforegulator.org.za/wp-content/uploads/2025/04/POPIA-2021-Regulations-FINAL-21-Jan-2025.pdf | High |
| s71 | Automated decision making | No decision with legal consequences or substantial effect may be based **solely** on automated profiling (work performance, creditworthiness, reliability, location, health, preferences, conduct). Exceptions: contract (if the request was met or safeguards apply) or a law or code with safeguards. Safeguards must let the person make representations and must explain the **underlying logic**. | `popia:s71` | High |
| s72 | Transfers of personal information outside Republic | Transfer to a foreign third party only if one of these applies: (a) the recipient is bound by law, binding corporate rules or a binding agreement giving adequate, substantially similar protection, including onward-transfer rules; (b) consent; (c)–(d) contract necessity; or (e) the transfer benefits the data subject and consent is impracticable. | `popia:s72` | High |
| s107 | Penalties | On criminal conviction, the maximum is a fine and/or **10 years** imprisonment (ss100, 103(1), 104(2), 105(1), 106(1), (3), (4)) or **12 months** (ss59, 101, 102, 103(2), 104(1)). | `popia:s107` | High |
| s109 | Administrative fines | Where a responsible party is alleged to have committed an **offence**, the Regulator may issue an infringement notice with a fine of up to **R10 million** (the Minister may CPI-adjust it under s109(10); no adjustment was found). Factors are listed in s109(3), including any failure to do a risk assessment. Amended Reg 8 (2025) allows payment in instalments. Fines to date: R5m (DOJ&CD, 2023) and R5m (DBE, Dec 2024), both for failing to comply with an enforcement notice. | `popia:s109#1-2`; Regulator media statements | High (law); Medium (fine history) |
| Reporting mechanism | Security Compromise reporting on eServices portal | Since **1 April 2025**, all organisations **must** report s22 security compromises through the Regulator's eServices portal, not by email. The Regulator's fact sheet says reporting is mandatory with no risk threshold, that full investigation is not a prerequisite, and that notifications should be updated as facts emerge. | https://inforegulator.org.za/wp-content/uploads/2025/04/MEDIA-STATEMENT-INVITATION-TO-REPORT-SECURITY-COMPROMISES-THROUGH-THE-eSERVICES-PORTAL-.pdf (7 Apr 2025); https://inforegulator.org.za/2025/08/19/fact-sheet-handling-of-security-compromises/; portal: https://eservices.inforegulator.org.za/compromises/default.aspx | High |
| POPIA Regulations 2018, as amended | Amendment of the Regulations | The amended Regulations are dated "FINAL 21 Jan 2025" and were **published for immediate effect on 17 April 2025** (GN 6126, GG 52523).<br>**Reg 4 is renamed** "Additional duties and responsibilities of Information Officer". 4(1)(a) (compliance framework) now ends "continually improved". **4(1)(b) (personal information impact assessment) is unchanged.** 4(1)(c) (the PAIA manual duty) and 4(2) are deleted; the PAIA s51 duty itself remains. | https://www.gov.za/sites/default/files/gcis_document/202504/52523gon6126.pdf; amended text URL above | High |
| PAIA s51 (Act 2 of 2000) | Manual (private bodies) | The head of a private body must compile, regularly update and make available a manual: contact details, the s10 guide, automatically available records, records held by subject, and how to request access. POPIA's Schedule added POPIA items: purposes of processing, categories of data subjects and information, recipients, planned cross-border flows, and security measures. The last ministerial exemption for small bodies ended **31 Dec 2021**, so all private bodies now need one. Public bodies are covered by s14. | https://www.gov.za/sites/default/files/gcis_document/201409/a2-000.pdf (original 2000 text read); POPIA additions and the end of the exemption are from secondary sources (Michalsons, Webber Wentzel) | High (s51 core); Medium (POPIA additions, exemption) |
| PEPUDA (Act 4 of 2000) s1, s6, s13, s14 | Prevention of unfair discrimination | "Discrimination" covers any act, omission, **policy, rule, practice, condition or situation** that **directly or indirectly** burdens someone or withholds benefits on a prohibited ground, which is relevant to biased model outputs. s6: neither the State nor any person may unfairly discriminate. s13 shifts the burden of proof to the respondent once a prima facie case is made. **s5(3): PEPUDA does not apply where the Employment Equity Act 55 of 1998 applies**, so AI bias in hiring and employment falls under the EEA. | https://www.gov.za/sites/default/files/gcis_document/201409/a4-001.pdf | High |
| AI-specific law (status Dec 2026) | None | South Africa has **no AI-specific statute.** The DCDT National AI Policy Framework (2024) was a discussion framework. Cabinet approved a **Draft National AI Policy** (25 Mar 2026), which was gazetted for comment on 10 Apr 2026 (comments due 10 Jun 2026). The Minister **withdrew it on 26 April 2026** because its reference list contained fictitious, apparently AI-generated, citations. No replacement draft was found as of 2 Dec 2026. | https://www.sanews.gov.za/south-africa/minister-announces-withdrawal-draft-ai-policy | High (withdrawal); Medium (no replacement since) |

## 2. GDPR (Regulation (EU) 2016/679)

Source for this section: the official OJ L 119, 4.5.2016 English PDF via the EU Publications Office, https://publications.europa.eu/resource/cellar/3e485e15-11bd-11e6-ba9a-01aa75ed71a1.0006.01/DOC_1. EUR-Lex itself blocked automated access.

| Provision | Title | Plain-English summary | Source | Confidence |
|---|---|---|---|---|
| Art 4(1) | Definitions: personal data | Any information about an identified or identifiable **natural** person. It does not cover legal persons, unlike POPIA. | OJ PDF | High |
| Art 4(15) | Definitions: data concerning health | Personal data about physical or mental health, including health care services, that reveals health status. | OJ PDF | High |
| Art 5 | Principles relating to processing of personal data | Lawfulness, fairness and transparency; purpose limitation; data minimisation; accuracy; storage limitation; integrity and confidentiality; and accountability (5(2)). | OJ PDF | High |
| Art 6 | Lawfulness of processing | Six bases: consent, contract, legal obligation, vital interests, public task, legitimate interests. | OJ PDF | High |
| Art 9 | Processing of special categories of personal data | Prohibited unless an Art 9(2) exception applies, for example explicit consent. | OJ PDF | High |
| Art 17 | Right to erasure ("right to be forgotten") | The data subject can have data erased on listed grounds, subject to exceptions. | OJ PDF | High |
| Art 22 | Automated individual decision-making, including profiling | Right not to be subject to solely automated decisions with legal or similarly significant effects, except for contract, law, or explicit consent, with safeguards. | OJ PDF | High |
| Art 25 | Data protection by design and by default | Build data protection measures in from the start and default to the minimum data needed. | OJ PDF | High |
| Art 28 | Processor | Use only processors giving sufficient guarantees, under a binding contract with mandatory terms. | OJ PDF | High |
| Art 30 | Records of processing activities | Controllers and processors must keep processing records (with a limited exemption for organisations under 250 staff). | OJ PDF | High |
| Art 32 | Security of processing | Measures appropriate to the risk, for example pseudonymisation, encryption, resilience, restoration, and regular testing. | OJ PDF | High |
| Art 33 | Notification of a personal data breach to the supervisory authority | Notify without undue delay and, **where feasible, within 72 hours** of becoming aware, unless the breach is unlikely to result in risk. Late notices must give reasons. Processors notify the controller without undue delay. | OJ PDF | High |
| Art 34 | Communication of a personal data breach to the data subject | Required when the breach is likely to result in a **high** risk. | OJ PDF | High |
| Art 35 | Data protection impact assessment | Required for processing likely to result in high risk. | OJ PDF | High |
| Arts 44–49 | Transfers: general principle (44); adequacy decision (45); appropriate safeguards incl. SCCs (46); binding corporate rules (47); transfers not authorised by Union law (48); derogations (49) | Transfers outside the EEA need adequacy, appropriate safeguards (for example the Commission's SCCs), or a derogation. | OJ PDF | High |
| Art 83 | General conditions for imposing administrative fines | Two tiers: up to **€10m or 2%** of worldwide annual turnover (for example Arts 8, 11, 25–39) and up to **€20m or 4%** (for example Arts 5, 6, 7, 9, data subject rights, transfers), whichever is higher. | OJ PDF | High |
| Status note | "Digital Omnibus" (data) proposal | The Commission proposed GDPR amendments in Nov 2025. As of late 2026 they are still in negotiation; the Council's position drops the proposed change to the personal-data definition. **The GDPR text above is unchanged.** | Secondary (IAPP, Addleshaw Goddard) | Medium |

## 3. HIPAA (45 CFR Part 164)

Source for this section: eCFR, up to date as of 2026-11-30, at https://www.ecfr.gov/current/title-45/part-164 (sections fetched via the eCFR versioner API).

| Provision | Title | Plain-English summary | Source | Confidence |
|---|---|---|---|---|
| §164.514(b)(2) | Safe Harbor de-identification | Remove all **18** identifiers of the individual **and of relatives, employers or household members**, **and** have no actual knowledge that the remainder could identify the person. The 18 are:<br>(A) names<br>(B) geographic subdivisions smaller than a state; the first 3 ZIP digits may be kept only if that area has more than 20,000 people, otherwise use 000<br>(C) all date elements except year (birth, admission, discharge, death), and ages over 89, which must be aggregated as 90+<br>(D) telephone numbers<br>(E) fax numbers<br>(F) email addresses<br>(G) SSNs<br>(H) medical record numbers<br>(I) health plan beneficiary numbers<br>(J) account numbers<br>(K) certificate/license numbers<br>(L) vehicle identifiers and serial numbers, including licence plates<br>(M) device identifiers and serial numbers<br>(N) URLs<br>(O) IP addresses<br>(P) biometric identifiers, including finger and voice prints<br>(Q) full-face photos and comparable images<br>(R) any other unique identifying number, characteristic or code | eCFR §164.514 | High |
| §164.502(e) | Disclosures to business associates | A covered entity may let a business associate handle PHI only with satisfactory assurances, documented in a contract. The same applies to subcontractors. | eCFR §164.502 | High |
| §164.504(e) | Business associate contracts | Sets the required contract terms: permitted uses, safeguards, breach reporting, subcontractor flow-down, and return or destruction of PHI. | eCFR §164.504 | High |
| §164.404 | Notification to individuals | **Without unreasonable delay and no later than 60 calendar days** after discovery. Discovery is the first day the breach is known, or would have been known with reasonable diligence. Content is set out in (c). | eCFR | High |
| §164.406 | Notification to the media | Required for breaches involving **more than 500 residents of a State or jurisdiction**, on the same timing. | eCFR | High |
| §164.408 | Notification to the Secretary | For **500 or more** individuals, notify HHS at the same time as individuals. For fewer than 500, keep a log and report **within 60 days after the end of the calendar year**. | eCFR | High |
| §164.410 | Notification by a business associate | The business associate notifies the covered entity without unreasonable delay, and no later than 60 days. | eCFR | High |
| §164.308 | Administrative safeguards | Security management process, including **risk analysis** (a)(1)(ii)(A); assigned security responsibility; workforce security; information access management; awareness and training; security incident procedures (a)(6); contingency plan; evaluation (a)(8); business associate contracts (b)(1). | eCFR | High |
| §164.310 | Physical safeguards | Facility access controls; workstation use; workstation security; device and media controls, including disposal and re-use (d)(2)(i)–(ii). | eCFR | High |
| §164.312 | Technical safeguards | Access control, including encryption/decryption (a)(2)(iv), which is addressable; audit controls (b); integrity (c)(1); person or entity authentication (d); transmission security (e)(1). | eCFR | High |
| Security Rule NPRM (RIN 0945-AA22) | "HIPAA Security Rule To Strengthen the Cybersecurity of ePHI" | Published as a proposed rule on **6 Jan 2025**. As of 2 Dec 2026 the Federal Register shows **only the proposed rule and no final rule**. Secondary sources report the Unified Agenda moved it to long-term actions. **The current Security Rule is what applies.** | https://www.federalregister.gov/documents/2025/01/06/2024-30983/hipaa-security-rule-to-strengthen-the-cybersecurity-of-electronic-protected-health-information (FR API checked) | High (no final rule); Medium (agenda detail) |

## 4. PCI DSS

Requirement numbers and titles below were checked against the v4.0.1 PDF dated June 2024. The copy used was one hosted by a third party; the official source is the PCI SSC Document Library, https://www.pcisecuritystandards.org/document_library/. Titles are paraphrased because the standard is copyrighted.

| Provision | Title | Plain-English summary | Source URL | Confidence |
|---|---|---|---|---|
| Version | PCI DSS v4.0.1 (June 2024) | v4.0.1 is still the current version; v4.0 retired on 31 Dec 2024. No successor version had been published by 2 Dec 2026. A secondary source reports an RFC on the standard ran from 3 Jun to 20 Jul 2026. | https://blog.pcisecuritystandards.org/just-published-pci-dss-v4-0-1; RFC: secondary (brightdefense.com) | High (v4.0.1 current); Medium (RFC) |
| 3.2.1 | Account data storage kept to a minimum | Retention and disposal policies must cover all stored account data. | v4.0.1 | High |
| 3.3.1 (and 3.3.1.1–3.3.1.3) | SAD not stored after authorization | Sensitive authentication data (full track, card verification code, PIN/PIN block) must not be kept after authorization, even if encrypted. 3.3.2 requires encryption of SAD stored electronically before authorization completes. | v4.0.1 | High |
| 3.4.1 | PAN masked when displayed | At most the BIN and last four digits may be shown, unless there is a business need. | v4.0.1 | High |
| 3.5.1 | PAN rendered unreadable wherever stored | Use one-way hashes, truncation, index tokens, or strong cryptography. | v4.0.1 | High |
| 4.2.1 / 4.2.2 | PAN protected in transmission | 4.2.1: strong cryptography over open, public networks. 4.2.2: PAN secured whenever sent via end-user messaging technologies such as chat and email. | v4.0.1 | High |
| Req 10 | Log and monitor all access to system components and cardholder data | 10.2 audit logs, 10.3 log protection, 10.4 review, 10.5.1 retention (**12 months, with 3 months immediately available**), 10.6 time synchronisation, 10.7 detection of failures in critical controls. | v4.0.1 | High |
| 12.10.1 | Incident response plan exists and is ready to activate | Covers roles, communications, containment, business recovery, and brand notification. | v4.0.1 | High |
| 12.10.7 | Response procedures for PAN found where not expected | Required since 31 Mar 2025. Retrieve or securely delete the PAN, check for SAD, and find the source and control gaps. **This is the requirement that applies when someone pastes a card number into an AI tool or log.** | v4.0.1 | High |
| AI publications | PCI SSC guidance on AI | "Integrating Artificial Intelligence in PCI Assessments" (guidelines for assessors, 2025). AI Principles blog post (Sept 2025). Information supplement **"Security Considerations for AI Systems"** (announced 15 Sep 2026). Further guidance on securing AI in payment environments (press release 7 Oct 2026). **All are explicitly non-mandatory; the standard prevails where they differ.** | https://blog.pcisecuritystandards.org/just-published-security-considerations-for-ai-systems; https://www.pcisecuritystandards.org/about_us/press_releases/pci-ssc-publishes-additional-guidance-on-securing-ai-in-payment-environments/ | High |

## 5. ISO/IEC 27001:2022 Annex A and ISO/IEC 42001:2023

ISO.org returned 403, so the titles below are confirmed against a secondary list (https://isms.online/iso-27001/annex-a). They match the standard's numbering.

| Provision | Title | Summary | Source | Confidence |
|---|---|---|---|---|
| A.5.19 | Information security in supplier relationships | Supplier and cloud controls (A.5.19–A.5.23). | isms.online | Medium-High |
| A.5.20 | Addressing information security within supplier agreements | | isms.online | Medium-High |
| A.5.21 | Managing information security in the ICT supply chain | | isms.online | Medium-High |
| A.5.22 | Monitoring, review and change management of supplier services | | isms.online | Medium-High |
| A.5.23 | Information security for use of cloud services | New in 2022. | isms.online | Medium-High |
| A.5.24 | Information security incident management planning and preparation | Incident management (A.5.24–A.5.28). | isms.online | Medium-High |
| A.5.25 | Assessment and decision on information security events | | isms.online | Medium-High |
| A.5.26 | Response to information security incidents | | isms.online | Medium-High |
| A.5.27 | Learning from information security incidents | | isms.online | Medium-High |
| A.5.28 | Collection of evidence | | isms.online | Medium-High |
| A.5.34 | Privacy and protection of PII | | isms.online | Medium-High |
| A.8.10 | Information deletion | New in 2022. | isms.online | Medium-High |
| A.8.11 | Data masking | New in 2022. | isms.online | Medium-High |
| A.8.12 | Data leakage prevention | New in 2022. | isms.online | Medium-High |
| A.8.15 | Logging | | isms.online | Medium-High |
| A.8.16 | Monitoring activities | New in 2022. | isms.online | Medium-High |
| A.8.28 | Secure coding | New in 2022. | isms.online | Medium-High |
| Other controls cited by Gemini | Titles confirmed | A.5.15 Access control; A.5.18 Access rights; A.5.36 Compliance with policies, rules and standards for information security; A.6.8 Information security event reporting; A.8.2 Privileged access rights; A.8.5 Secure authentication; A.8.8 Management of technical vulnerabilities; A.8.17 Clock synchronization; A.8.20 Networks security; A.8.22 Segregation of networks; A.8.24 Use of cryptography; A.8.25 Secure development life cycle; A.8.31 Separation of development, test and production environments; A.8.32 Change management. | isms.online | Medium-High |
| ISO/IEC 42001:2023 | AI management system (AIMS) | A management-system standard (requirements) for organisations that develop, provide or use AI. It is **certifiable** by third parties; bodies auditing it are accredited under ISO/IEC 17021-1 together with ISO/IEC 42006. **Annex A** has 38 controls in 9 areas: A.2 AI policies; A.3 internal organisation; A.4 resources for AI systems; A.5 assessing impacts of AI systems; A.6 AI system life cycle; A.7 data for AI systems; A.8 information for interested parties; A.9 use of AI systems; A.10 third-party and customer relationships. Annex B is implementation guidance; Annexes C and D are informative. | Secondary: https://docs.modulos.ai/frameworks/iso-42001/annexes-a-d.html (iso.org blocked) | Medium |

## 6. SOC 2 (AICPA 2017 Trust Services Criteria, revised points of focus 2022)

The AICPA PDF is registration-gated and was not read. All rows below are secondary: they come from compliance-vendor criterion listings, and the paraphrases match the long-standing criterion wording. The 2022 revision changed **points of focus only, not the criteria**, per EY and Drata.

| Criterion | Covers | Confidence |
|---|---|---|
| CC6.1 | Logical access security software, infrastructure and architectures over protected information assets. | Medium |
| CC6.6 | Logical access security measures against threats from sources **outside** system boundaries. | Medium |
| CC6.7 | Restricting the **transmission, movement and removal** of information to authorised users and processes, and protecting it in transit. This is the DLP and encryption-in-transit criterion. | Medium |
| CC7.2 | Monitoring system components for anomalies indicating malicious acts, natural disasters or errors. | Medium |
| CC7.3 | Evaluating security events to decide whether they are incidents. | Medium |
| CC7.4 | Responding to identified security incidents with a defined incident-response programme. | Medium |
| CC7.5 | Identifying, developing and implementing activities to **recover** from incidents. | Medium |
| CC9.2 | Assessing and managing risks from **vendors and business partners**. | Medium |
| C1.1 | Identifying and maintaining confidential information to meet confidentiality objectives. | Medium |
| C1.2 | **Disposing** of confidential information. | Medium |
| Nature of SOC 2 | SOC 2 is an **attestation report** issued by a licensed CPA firm under AICPA attestation standards (Type 1 covers design at a point in time; Type 2 covers operating effectiveness over a period). It is **not a certification**. The AICPA sets no fixed Type 2 period; 3–12 months is market practice. | Medium-High |

## 7. NIST AI RMF and Generative AI Profile

| Provision | Title | Summary | Source URL | Confidence |
|---|---|---|---|---|
| NIST AI 100-1 | AI Risk Management Framework (AI RMF 1.0) | Released **26 Jan 2023** for voluntary use. Its four core functions are **Govern, Map, Measure, Manage**. NIST says it is being revised under the White House AI Action Plan (no date given). | https://www.nist.gov/itl/ai-risk-management-framework | High |
| NIST AI 600-1 | AI RMF: Generative Artificial Intelligence Profile | A cross-sector **profile** of AI RMF 1.0 for generative AI, released **26 Jul 2024**. It lists generative-AI-specific risks and suggested actions mapped to the four functions; the exact risk and action counts were not verified against the PDF. It is voluntary. | https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf (date confirmed via NIST pages; PDF not parsed) | Medium-High |

## 8. EU AI Act (Regulation (EU) 2024/1689)

| Provision | Title | Summary | Source URL | Confidence |
|---|---|---|---|---|
| Art 113 | Entry into force and application | In force **1 Aug 2024**; general application **2 Aug 2026**. | https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai (updated 27 Nov 2026) | High |
| Art 5 / Art 4 | Prohibited practices; AI literacy | Applied from **2 Feb 2025**. The omnibus adds a 9th prohibition (non-consensual intimate content and CSAM generation, "nudification"), applying from **2 Dec 2026**. **Art 4 was amended with effect from 27 Jul 2026**: instead of having to *ensure* sufficient AI literacy, providers and deployers must take measures to support it, and the Commission and Member States take a promotional role. | Commission pages above; Art 4 wording from secondary (nicfab.eu) | High (dates); Medium (Art 4 wording) |
| Chapter V | General-purpose AI model obligations | Applied from **2 Aug 2025**; unchanged by the omnibus. | Commission page | High |
| High-risk (Chapter III) | Postponement by the "AI Omnibus" | The Commission proposed it on 19 Nov 2025. Political agreement came on 7 May 2026 and Council final approval on 29 Jun 2026. It was published as **Regulation (EU) 2026/1744** (OJ 24 Jul 2026) and has been **in force since 27 Jul 2026**. New dates: **Annex III (stand-alone) high-risk systems from 2 Dec 2027**; **Annex I (embedded in regulated products) from 2 Aug 2028**. | https://digital-strategy.ec.europa.eu/en/news/ai-omnibus-enters-force; regulation number and OJ date from secondary (nicfab.eu, regulation-ai.eu) | High (dates); Medium (number/OJ date) |
| Art 50 | Transparency | Applies from 2 Aug 2026. Generative AI systems already on the market before then have until **2 Dec 2026** for machine-readable marking (per secondary sources). | Secondary (nicfab.eu) | Medium |
| Art 2 | Scope (extraterritorial) | The Act applies to non-EU providers placing AI systems or GPAI models on the EU market, and to non-EU providers and deployers whose **AI output is used in the EU**. A South African company can therefore be in scope. | https://artificialintelligenceact.eu/article/2/ (secondary mirror of OJ text) | High |

## 9. OWASP Top 10 for LLM Applications (2025)

Source for this section: https://genai.owasp.org/llm-top-10/. Confidence: **High** for every entry.

| ID | Title |
|---|---|
| LLM01:2025 | **Prompt Injection**: crafted inputs, direct or indirect (for example via retrieved documents), alter model behaviour. |
| LLM02:2025 | **Sensitive Information Disclosure**: PII, credentials, or confidential data leak through outputs, training data or context. |
| LLM03:2025 | Supply Chain |
| LLM04:2025 | Data and Model Poisoning |
| LLM05:2025 | Improper Output Handling |
| LLM06:2025 | Excessive Agency |
| LLM07:2025 | System Prompt Leakage |
| LLM08:2025 | Vector and Embedding Weaknesses |
| LLM09:2025 | Misinformation |
| LLM10:2025 | Unbounded Consumption |

## 10. Number validation (payment card PAN and SA ID number)

| Item | Summary | Source URL | Confidence |
|---|---|---|---|
| PAN check digit | The last digit of a PAN is a Luhn (mod 10) check digit, defined in ISO/IEC 7812-1 Annex B. | https://en.wikipedia.org/wiki/Payment_card_number (secondary; ISO/IEC 7812 is paywalled) | Medium-High |
| PAN length | ISO/IEC 7812 allows up to **19** digits. Brand ranges include Maestro 12–19, Amex 15, Visa 13/16/19, and Mastercard 16. **12–19 is a sensible detection range.** | Same (secondary) | Medium |
| Luhn false positives | Luhn catches typos but **about 1 in 10 random digit strings passes** (10.2% in our 100,000-sample test). It reduces false positives but does not eliminate them. | Own computation | High |
| SA ID structure: **YYMMDD SSSS C A Z** (13 digits) | **YYMMDD:** date of birth.<br>**SSSS:** sequence number; 0000–4999 is female and 5000–9999 is male (the DHA calls the 7th digit a "gender marker"; a gender-neutral option has been proposed in policy).<br>**C:** 0 = SA citizen, 1 = permanent resident (OECD/SARS also lists 2 = refugee).<br>**A:** usually 8, sometimes 9. Its historical meaning (a pre-1994 race indicator) is not officially documented.<br>**Z:** Luhn check digit. | OECD TIN sheet (SARS-supplied): https://www.oecd.org/content/dam/oecd/en/topics/policy-issue-focus/aeoi/south-africa-tin.pdf; DHA APP 2023/24: https://www.dha.gov.za/images/AnnualReports/DHA-APP-2023-V5_update2.pdf | High (Y, S, C, Z); Low (A digit) |
| SA ID vs PAN detector | A valid 13-digit SA ID number passes Luhn (test: 8001015009087 passes). **A 13–19-digit Luhn PAN detector will therefore flag SA ID numbers as card numbers.** | Own computation | High |

---

## Corrections to the Gemini chat

Each item gives what Gemini claimed, then the correct position.

1. **POPIA Regulations "as amended in January 2025".**
   - *Gemini:* The PIIA duty in Reg 4 is to "conduct and continually improve" impact assessments.
   - *Correct:* The amendments were finalised 21 Jan 2025 but **published and in force from 17 Apr 2025** (GN 6126, GG 52523). The PIIA duty is Reg 4(1)(b). The words "continually improved" were added to **4(1)(a)**, the compliance framework, not to the PIIA duty. Reg 4(1)(c), the PAIA manual duty in the POPIA Regulations, was deleted; the manual duty still exists under PAIA s51.
2. **"Section 26 … children's data".**
   - *Gemini:* Children's data is treated as special personal information.
   - *Correct:* Children's information is a **separate** category with its own prohibition and exceptions (ss34–35). The consent needed is that of a **competent person**, such as a parent or guardian.
3. **"Explicit consent" for special personal information.**
   - *Correct:* POPIA s27(1)(a) says "consent", not "explicit consent"; "explicit consent" is GDPR Art 9 language.
4. **Gemini listed special personal information as "health/biometric/criminal/religious/trade-union".**
   - *Correct:* The list is incomplete. s26 also covers race or ethnic origin, political persuasion, sex life, and philosophical beliefs. The later PIIA template does list them.
5. **"An operator's discovery can start your s21(2)/s22 clock".**
   - *Correct:* This is an interpretation, not statute. s22(2) runs from "discovery of the compromise", and s21(2) only obliges the operator to notify the responsible party immediately. Treat it as prudent practice, not law.
6. **"Forensic completion is not a prerequisite".**
   - *Correct:* This matches the Regulator's fact sheet. However, s22(2) does expressly allow time for measures reasonably necessary to determine scope and restore integrity. Record the reason for any delay.
7. **eServices portal.**
   - *Correct:* Gemini is right that it must be used. Add the fact that it has been **mandatory since 1 April 2025**, and email reports are no longer accepted.
8. **Luhn PAN detector (13–19 digits).**
   - *Correct:* It misses 12-digit Maestro PANs. Also, valid **13-digit SA ID numbers pass Luhn**, so they would be blocked as "PCI violations". For a South African company this misclassifies routine personal information. Detect PANs by brand IIN ranges plus length plus Luhn, and handle SA IDs separately as POPIA personal information.
9. **"Luhn … eliminating false positives on random 16-digit IDs".**
   - *Correct:* About 10% of random numbers pass Luhn, so it reduces false positives but does not eliminate them.
10. **"Redacts HIPAA Safe Harbor identifiers (SSN, MRN, DOB, phone)".**
    - *Correct:* That covers 4 of the 18 identifiers. Safe Harbor also needs all date elements except year (not only DOB), ZIP and geography rules, ages over 89, identifiers of relatives, employers and household members, **and** no actual knowledge of re-identifiability. The code does not achieve Safe Harbor de-identification.
11. **"60 days under HIPAA" as a simple SLA.**
    - *Correct:* The standard is **without unreasonable delay**; 60 calendar days is the outer limit. Media notice is required for **more than 500 residents of a State or jurisdiction**. HHS is notified at the same time for 500 or more; breaches under 500 are logged and reported within 60 days after year-end.
12. **"Annual HIPAA Security Risk Analysis".**
    - *Correct:* The current rule (§164.308(a)(1)(ii)(A)) requires an accurate and thorough risk analysis but **does not set an annual frequency**. Annual review was in the Jan 2025 NPRM, which is **still not final** as of Dec 2026.
13. **"Annual penetration testing (required for PCI DSS, ISO 27001, and SOC 2)".**
    - *Correct:* Only PCI DSS explicitly requires it (11.4, at least every 12 months and after significant changes). ISO 27001 (A.8.8) and SOC 2 (CC7.1/CC4.1) do not mandate pen tests.
14. **Specific crypto settings presented as requirements.**
    - *Gemini:* "FIPS 140-3 AES-256 … 90-day rotation … TLS 1.3".
    - *Correct:* None of the five frameworks mandates these specific settings. PCI requires "strong cryptography", and HIPAA encryption is addressable. They are acceptable design choices, but should not be described as compliance requirements.
15. **PCI DSS mapping for DLP: "Req 3.2, 3.3, 6.4".**
    - *Correct:* 6.4 concerns public-facing web applications, not DLP. For PAN appearing in prompts or logs, the relevant requirements are **3.2.1** (minimise storage), **3.3.1** (no SAD after authorization), **3.4.1/3.5.1** (masking and unreadable storage) and especially **12.10.7** (response to PAN found where not expected).
16. **PCI DSS incident row "Req 12.10".**
    - *Correct:* The row should cite **12.10.1** (plan) and **12.10.7** (unexpected PAN) specifically.
17. **SOC 2 "P4.2, P5.2" for deletion.**
    - *Correct:* P4.3 covers secure disposal. P4.2 is retention and P5.2 is correction. C1.2 (disposal of confidential information) is correctly cited.
18. **"A.5.36 (maps to ISO 42001 A.9)" for human oversight.**
    - *Correct:* A.5.36 is *Compliance with policies, rules and standards for information security*, which is not human oversight. A.9 (Use of AI systems) is a reasonable 42001 reference.
19. **"Appoint … Data Protection Officer (GDPR)".**
    - *Correct:* A DPO is mandatory only in the Art 37 cases (public authorities, or large-scale monitoring or special-category processing). Under POPIA, the head of the body is the **Information Officer** by default and must be **registered** with the Regulator before acting (s55(2)).
20. **GDPR "within 72 hours".**
    - *Correct:* The text says "where feasible" within 72 hours, and a late notice must include reasons. Data-subject notice applies only for **high** risk (Art 34).
21. **South Africa AI law.**
    - *Correct:* Gemini is right that there is no AI statute, but it omits the 2026 history. A Draft National AI Policy was approved for comment in March 2026 and **withdrawn on 26 Apr 2026** over fictitious citations. As of Dec 2026 no AI policy or law is in force. PEPUDA applies to AI bias outside employment; the **Employment Equity Act** governs hiring and employment bias (PEPUDA s5(3)).
22. **Unverifiable claims, not to be presented as facts:**
    - "60–75% of controls overlap across all five standards"
    - "SOC 2 Type II 3–12 months" (market practice, not an AICPA rule)
    - "full 300+ control ROC"
    - "Stripe Elements reduces scope to SAQ A / A-EP". This depends on integration and the current SAQ eligibility criteria; confirm with the acquirer or QSA.
    - "freeze control changes" during the SOC 2 window (not a requirement)
23. **Things Gemini got right** (verified, no change needed):
    - POPIA covers juristic persons.
    - s22 has no risk threshold and runs "as soon as reasonably possible".
    - s71 summary, s72 conditions, and ss57–59 prior authorisation triggers.
    - GDPR Arts 17, 22, 28, 33 and 34 references.
    - NIST AI RMF's four functions.
    - ISO/IEC 42001 is certifiable.
    - PCI DSS v4.0.1 is current.
    - HIPAA §164.404 timing.
    - All ISO 27001 Annex A titles it cited exist with those numbers.
