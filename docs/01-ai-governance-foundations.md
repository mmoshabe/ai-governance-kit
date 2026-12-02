# 01 · AI governance foundations

**For:** managers, team leads, builders, the Information Officer. **Time:** 20 minutes. **After this module you can:** explain what AI governance is, name its five pillars, and say how the main laws and standards fit together for a South African company.

## 1. What AI governance is

AI governance is the set of rules, roles, processes and technical controls that make sure an organisation's use of AI is **lawful, safe, fair and accountable**. It answers four questions for every AI system:

1. **Should we do this?** Purpose, benefit, risk, and whether AI is the right tool.
2. **Who is responsible?** A named owner, and the Information Officer for personal information.
3. **What could go wrong, and what stops it?** Risks and controls, decided before go-live.
4. **How do we know it's working?** Testing, monitoring, audit logs and evidence.

Governance is not a brake on AI. Teams with clear rules move faster, because they don't have to argue each case from scratch and can show clients and auditors why they're trustworthy.

## 2. The five pillars

| Pillar | What it means in practice | At Thusa |
|---|---|---|
| **Accountability and human oversight** | A named person owns each AI system; people review AI output before it affects someone | System owner per AI use; "AI proposes, a person decides" (module 00, rule 3) |
| **Transparency and explainability** | Document what each system does, with what data; tell people when AI is involved; be able to explain a decision | AI register; PIIA (module 06); patient notices; POPIA s 71 requires explaining the underlying logic of automated decisions [R-POPIA-71] |
| **Fairness** | Test for unfair outcomes across groups; don't use proxies for protected characteristics | PEPUDA covers indirect discrimination by a policy or practice [R-PEPUDA]; bias is a required risk in every PIIA |
| **Privacy and security** | Collect the minimum, protect it, control who and what can reach it | The data-protection gateway; module 03 rules; POPIA conditions [R-POPIA-4] |
| **Monitoring and continuous improvement** | Measure accuracy and incidents after go-live; learn and adjust | Audit log; monthly reviews; post-incident reports (module 08) |

## 3. How the frameworks fit together

There are three kinds of framework, and a company usually needs all three:

| Kind | What it does | Examples | Can you be fined? |
|---|---|---|---|
| **Law** | Sets obligations you must meet | POPIA, GDPR, HIPAA, EU AI Act, PEPUDA | Yes |
| **Contractual or industry standard** | Required by customers, card brands or partners | PCI DSS (card brands, through your bank), SOC 2 reports and ISO/IEC 27001 certificates (asked for by enterprise customers) | No fine from a regulator, but you can lose the contract, or pay penalties through it |
| **Voluntary framework** | Good practice for managing risk | NIST AI RMF [R-NIST-RMF], ISO/IEC 42001 [R-ISO-42001] (certifiable if you choose), OWASP Top 10 for LLMs [R-OWASP-LLM] | No |

A good approach is to build **one set of controls** (module 02 and Annexure C) and map it to every framework, rather than running separate compliance programmes. One gateway rule, "card numbers never go to AI", is evidence for PCI DSS, POPIA's security condition, ISO/IEC 27001's data-leakage control and SOC 2's restrictions on information movement at the same time.

## 4. South Africa's position (December 2026)

- **There is no AI-specific law.** A Draft National AI Policy approved by Cabinet in March 2026 was **withdrawn on 26 April 2026** after its reference list was found to contain fictitious, apparently AI-generated citations [R-SA-AI-POLICY]. (A useful reminder of why this pack verifies every source.)
- **AI is governed through existing law**, above all **POPIA** for personal information, **PEPUDA** for unfair discrimination (with the **Employment Equity Act** for hiring and employment), consumer protection law, and sector rules (for example, health professions and medical schemes).
- **POPIA's penalties are real**: administrative fines of up to R10 million, and up to 10 years' imprisonment for the most serious offences [R-POPIA-107].
- **Foreign laws reach South African companies** when we handle their residents' data or serve their markets: GDPR for EU personal data, HIPAA as a US partner's business associate, and the **EU AI Act** where our AI output is used in the EU [R-EU-AI-ACT].

## 5. Key terms (full glossary in Annexure A)

| POPIA term | Meaning | GDPR equivalent |
|---|---|---|
| Responsible party | Decides why and how personal information is processed | Controller |
| Operator | Processes it for a responsible party under contract | Processor |
| Data subject | The person (or, in POPIA, also a company) the information is about | Data subject (natural persons only) |
| Special personal information | Health, biometrics, religion and beliefs, race, trade union membership, political persuasion, sex life, criminal behaviour | Special categories |
| Information Officer | The person responsible for POPIA compliance: by default the head of the organisation, registered with the Regulator | Data Protection Officer (only required in specific cases) |

Thusa is mostly an **operator**: the practices are the responsible parties for their patients' information, and we process it for them under contract. That changes some duties: for example, in a breach we must tell the practice immediately, and the practice notifies the Regulator and patients (module 07).

## Check yourself

1. Name one control that counts as evidence for four different frameworks at once.
2. Is ISO/IEC 42001 a law?
3. Why is Thusa usually an operator rather than a responsible party?

*Answers: (1) blocking card numbers at the gateway: PCI DSS, POPIA s 19, ISO/IEC 27001 A.8.12, SOC 2 CC6.7; (2) no, a voluntary, certifiable management-system standard; (3) the practices decide why patient information is processed; we process it on their instructions under contract.*

<!-- references:start (generated by scripts/build_docs.py) -->

## References

| Key | Source | Confidence |
|---|---|---|
| R-POPIA-71 | [POPIA s 71: automated decision making](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-PEPUDA | [PEPUDA (Act 4 of 2000) ss 1, 6, 13: unfair discrimination, including indirect discrimination by a policy or practice (employment is under the Employment Equity Act, s 5(3))](https://www.gov.za/sites/default/files/gcis_document/201409/a4-001.pdf) | high |
| R-POPIA-4 | [POPIA s 4: the eight conditions for lawful processing](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-NIST-RMF | [NIST AI 100-1, AI Risk Management Framework 1.0 (Jan 2023): Govern, Map, Measure, Manage](https://www.nist.gov/itl/ai-risk-management-framework) | high |
| R-ISO-42001 | [ISO/IEC 42001:2023: AI management system (certifiable; Annex A: 38 controls in 9 areas, incl. A.5 impact assessment, A.7 data, A.9 use of AI systems)](https://www.iso.org/standard/81230.html) | medium |
| R-OWASP-LLM | [OWASP Top 10 for LLM Applications 2025 (LLM01 Prompt Injection; LLM02 Sensitive Information Disclosure; LLM06 Excessive Agency)](https://genai.owasp.org/llm-top-10/) | high |
| R-SA-AI-POLICY | [South Africa has no AI-specific law; the Draft National AI Policy (March 2026) was withdrawn on 26 April 2026](https://www.sanews.gov.za/south-africa/minister-announces-withdrawal-draft-ai-policy) | high |
| R-POPIA-107 | [POPIA ss 107 and 109: penalties (up to 10 years for some offences) and administrative fines (up to R10 million)](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-EU-AI-ACT | [EU AI Act, Regulation (EU) 2024/1689: prohibitions and AI literacy from 2 Feb 2025; GPAI from 2 Aug 2025; general application 2 Aug 2026; high-risk delayed by the AI Omnibus to 2 Dec 2027 (stand-alone) and 2 Aug 2028 (embedded); applies to non-EU providers and deployers whose output is used in the EU (Art 2)](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) | high |

Full list, with how each source was checked: Annexure B.

<!-- references:end -->
