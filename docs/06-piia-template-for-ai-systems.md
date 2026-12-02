# 06 · Personal Information Impact Assessment (PIIA) for AI systems

**For:** whoever proposes a new AI use of personal information, the Information Officer, and the system owner. **Time:** 1-3 days for a typical assessment. **After this module you can:** complete a PIIA for an AI system and know when one is required.

## When a PIIA is required

Before any of the following go live, and again when they change materially:

- an AI tool or model processes **personal information** of patients, clients or staff (including through an automation);
- an AI system's output **contributes to a decision about a person** (a claim, a payment plan, a hiring shortlist);
- personal information is sent to an AI provider **outside South Africa**;
- a **new class** of information is added to an existing AI use (for example, adding diagnosis codes to a billing assistant).

The POPIA Regulations make conducting personal information impact assessments one of the Information Officer's duties [R-POPIA-REG-4]. For EU personal data, GDPR requires a data protection impact assessment for processing likely to result in high risk, which includes large-scale processing of health data [R-GDPR-35]. One combined PIIA can serve both, as long as it covers the GDPR elements listed in section 9 of the template.

## The template

Copy the blank version from `templates/PIIA-template.md`. Every section must be answered; "not applicable" needs a reason.

| § | Section | What to write |
|---|---|---|
| 1 | Summary | System name, owner, PIIA reference, date, decision (approve / approve with conditions / reject), expiry |
| 2 | Purpose and benefit | The problem solved, who benefits, why AI and not a simpler method |
| 3 | Information involved | Each data element, its class (module 03), whose it is, where it comes from, whether it's special personal information or a child's |
| 4 | Lawful basis | The POPIA s 11 ground for each purpose [R-POPIA-11]; for special personal information, the s 27-33 authorisation [R-POPIA-27]; for EU data, the GDPR Art 6 basis and Art 9 condition [R-GDPR-6] [R-GDPR-9] |
| 5 | Data flow | A diagram or numbered list: source → systems → AI provider → output → storage → deletion. Mark every point where data leaves Thusa |
| 6 | AI model and provider | Provider, model, region, data retention, whether inputs train the model, contract and operator agreement in place [R-POPIA-21], transfer basis if abroad [R-POPIA-72] |
| 7 | Automated decision-making | Does the output decide or substantially affect something about a person? If yes: the human review step, and how the person can make representations [R-POPIA-71] |
| 8 | Risks | Table: risk, likelihood, impact, existing controls, residual risk. Include at least: re-identification, hallucinated or wrong output, prompt injection, over-collection, leakage in logs, provider breach, bias |
| 9 | Controls | Technical (gateway policy, masking, access, logging) and organisational (training, review step, retention), each with an owner. For EU data also list: necessity and proportionality, data subjects' rights, and the measures from GDPR Art 35(7) [R-GDPR-35] |
| 10 | Data subjects' rights | How a person is told (POPIA s 18 notice [R-POPIA-18]), and how access, correction, objection and deletion requests reach this system [R-POPIA-23] |
| 11 | Retention and deletion | How long inputs, outputs and logs are kept, and how deletion is done and verified [R-POPIA-14] |
| 12 | Testing and monitoring | Accuracy tests before go-live, ongoing monitoring, who reviews it, how often |
| 13 | Sign-off | System owner, Information Officer, (for high-risk) executive sponsor. Date and expiry (12 months maximum) |

## Completed example: PIIA-2026-003 · AI clinical-coding assistant

> This is the use case `clinical-coding` in the gateway's `policy.yaml`. The gateway lets health information through **only** for requests marked with this use case, and only until the expiry date below.

**1. Summary**

| | |
|---|---|
| System | Clinical-coding assistant (billing team) |
| Owner | Head of Billing Operations |
| Reference | PIIA-2026-003 |
| Assessment date | 2026-11-30 |
| Decision | **Approved with conditions** (section 9) |
| Expiry | 2027-06-30 (review at least 30 days before) |

**2. Purpose and benefit.** Billers read practitioners' de-identified clinical notes and assign ICD-10 codes for claims. Wrong codes cause rejected claims: about 7% of claims are rejected for coding errors, costing billers roughly 25 hours a week in rework. The assistant suggests codes with the passage that supports each one; the biller decides. A rules-based lookup was tried first but can't read free-text notes.

**3. Information involved**

| Element | Class | Special PI? | Source |
|---|---|---|---|
| Clinical note text (patient name and identifiers removed at source) | Restricted | Yes: health | Practice management system export |
| Practice number | Confidential | No | Same |
| Suggested ICD-10 codes and the supporting passage | Restricted | Yes: health | AI output |
| Not sent: patient name, ID number, medical aid number, date of birth, contact details | | | Removed at source; the gateway masks any that slip through |

**4. Lawful basis.** Billing is necessary to perform the contract between the patient and the practice, for which Thusa is the practice's operator [R-POPIA-11]. Processing of health information is authorised for administration by medical professionals and medical schemes in the context of treatment, under the duty of confidentiality [R-POPIA-32]. EU data: not in scope (EU clinics use a separate billing flow).

**5. Data flow.**
1. Biller selects a claim in the billing app.
2. The app strips name, ID, medical aid number and date of birth, and sends the note text to the gateway with `x-use-case: clinical-coding`.
3. The gateway masks any remaining identifiers, allows health information (approved use case), logs the decision (counts only), and forwards it to the AI provider.
4. The AI returns suggested codes and supporting passages; the gateway restores any masked values.
5. The biller accepts, edits or rejects each code. Only the accepted codes are stored, with the claim.
6. Prompts and AI responses are not stored by Thusa; the gateway log holds counts and classes only.

**6. AI model and provider.** Business API agreement with no training on inputs and zero data retention for this workload; operator agreement under s 21 [R-POPIA-21]. Processing happens outside South Africa: the transfer is permitted because the provider is bound by a contract giving protection substantially similar to POPIA's conditions [R-POPIA-72].

**7. Automated decision-making.** No decision is made by the AI. Every code is accepted or changed by a biller, and claims carry the biller's name. The patient's claim outcome is decided by the medical scheme.

**8. Risks**

| Risk | Likelihood | Impact | Controls | Residual |
|---|---|---|---|---|
| Re-identification from note details (rare condition, small town) | Low | High | Notes stripped at source; gateway masking; no storage of prompts | Low |
| Wrong code suggested and accepted | Medium | Medium | Biller decides; supporting passage shown; monthly sample audit of 50 claims | Low |
| Prompt injection inside a clinical note | Low | Low | Output is a suggestion only; no tools or actions available to the model | Low |
| Identifiers slip through stripping | Low | High | Gateway masks ID numbers, contacts; blocks card numbers; alert on any masked identifier in this use case | Low |
| Provider breach | Low | High | Zero retention; contract; transfer safeguards | Low |
| Use case widened informally ("let's also use it for patient letters") | Medium | High | Policy allows health only for `clinical-coding`; any new purpose needs a new PIIA; quarterly review of the audit log by use case | Low |

**9. Conditions of approval**
1. Identifier stripping at source is tested before go-live with 200 sample notes (owner: Head of Engineering).
2. Monthly 50-claim accuracy audit for the first 6 months; stop and review if accuracy of accepted codes falls below 97% (owner: Head of Billing).
3. Gateway alert to the Information Officer whenever an identifier is masked within this use case (it means stripping failed).
4. Billers complete modules 03 and 09 before access.

**10. Data subjects' rights.** Practices' patient notices already cover billing by Thusa as operator; no new notice is needed because the purpose is unchanged. Access and correction requests go through the practice, as responsible party, to Thusa's privacy inbox.

**11. Retention.** Inputs and outputs: not retained by Thusa; zero retention at the provider. Accepted codes: with the claim, per the claims retention schedule. Gateway log: 3 years (counts only).

**12. Testing and monitoring.** Before go-live: 500 historical claims with known correct codes; the assistant's top suggestion was right 92% of the time and a correct code was in its top three 98% of the time (billers then choose). Ongoing: the monthly audit in condition 2.

**13. Sign-off**

| Role | Name | Date |
|---|---|---|
| System owner | Head of Billing Operations | 2026-11-30 |
| Information Officer | (Information Officer) | 2026-12-01 |
| Expiry | | 2027-06-30 |

## Check yourself

1. The billing team wants to reuse the clinical-coding assistant to draft letters to patients about rejected claims. Is PIIA-2026-003 enough?
2. Section 8 lists "use case widened informally" as a risk. Which technical control makes it hard to do by accident?

Answers are in module 09, section 4.

<!-- references:start (generated by scripts/build_docs.py) -->

## References

| Key | Source | Confidence |
|---|---|---|
| R-POPIA-REG-4 | [POPIA Regulations, reg 4 (as amended, in force 17 April 2025): Information Officer's additional duties, incl. compliance framework (4(1)(a)) and personal information impact assessment (4(1)(b))](https://www.gov.za/sites/default/files/gcis_document/202504/52523gon6126.pdf) | high |
| R-GDPR-35 | [GDPR Art 35: data protection impact assessment](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-POPIA-11 | [POPIA s 11: consent, justification and objection (six lawful grounds)](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-27 | [POPIA s 27: general authorisation for special personal information](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-GDPR-6 | [GDPR Art 6: lawfulness of processing (six bases)](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-9 | [GDPR Art 9: special categories of personal data, incl. health](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-POPIA-21 | [POPIA s 21: written contract with operators; operator notifies immediately](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-72 | [POPIA s 72: transfers of personal information outside South Africa](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-71 | [POPIA s 71: automated decision making](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-18 | [POPIA s 18: notification to data subject when collecting](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-23 | [POPIA s 23: access to personal information](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-14 | [POPIA s 14: retention and restriction of records](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-32 | [POPIA s 32: authorisation concerning health or sex life](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |

Full list, with how each source was checked: Annexure B.

<!-- references:end -->
