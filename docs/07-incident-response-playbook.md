# 07 · Incident response playbook: AI and no-code data leaks

**For:** everyone (section 1), and the incident team: Information Officer, Head of Engineering, Head of Security, a communications lead, legal counsel as needed. **After this module you can:** act correctly in the first hour of a suspected AI data leak, and run the full response.

## 1. If you think personal or card data went somewhere it shouldn't (everyone)

**Report it now.** Use `#incident` in Slack or phone the Information Officer. Say what you know; don't investigate first.

Then, without deleting anything:

1. **Stop the flow**: close the chat, pause the automation (turn the scenario/Zap/workflow off), revoke the shared link.
2. **Keep the evidence**: don't delete the chat or the automation run. Take a note of the time, the tool, and roughly what was sent.
3. **Don't repeat the data**: in your report, describe it ("a patient's name and diagnosis") rather than pasting it again.

Reporting a near miss or your own mistake fast is what we want. Nobody is disciplined for reporting promptly; hiding an incident is a serious matter.

## 2. What counts as an AI data incident

| Type | Examples |
|---|---|
| **Data sent to an unapproved AI tool** | Patient file pasted into a personal chatbot account; card number in a free AI tool |
| **Over-sharing by an automation** | A Zap sends whole CRM records to an AI service; a workflow error email contains patient details |
| **Agent or tool misuse** | A coding agent read a `.env` file and printed a key; an agent ran a script against production |
| **AI output leak** | A chatbot shows one client's information to another; an AI-drafted email goes to the wrong patient |
| **Provider-side breach** | The AI provider or no-code platform reports a breach affecting our data |
| **Credential exposure** | An API key or gateway token committed to Git, posted in a chat, or pasted into a prompt |

## 3. The response, phase by phase

### Phase 1 · Contain (first hour) · lead: Head of Engineering

- [ ] Stop the source (disable the automation, revoke the user's or integration's access, take the chatbot offline)
- [ ] Rotate any exposed credential **now**, even if "probably nobody saw it"
- [ ] Ask the AI or no-code provider to delete the data, through the business account, and keep their written answer
- [ ] Preserve evidence: gateway audit log extract (`govkit verify-audit` first, to confirm it's intact), automation run history, chat export, timestamps
- [ ] Open the incident record (module 08 template) and start the timeline

### Phase 2 · Assess (hours 1-24) · lead: Information Officer

Answer these, in writing, in the incident record:

1. **What information**, whose, how many people? Was any of it special personal information (health), a child's, card data, account numbers or ID numbers?
2. **Where did it go**, and is it still there? Under whose control is it now?
3. **Was it accessed or acquired by an unauthorised person**, or is there a reasonable ground to believe so? This is the POPIA trigger [R-POPIA-22].
4. **Which laws and contracts apply** (table in section 4)?
5. **What harm** could follow for the people affected (discrimination, fraud, embarrassment, loss of medical-aid cover), and how likely?

### Phase 3 · Notify · lead: Information Officer, with legal counsel

Use section 4. Decide, record the decision and the reasons, and notify within the deadline. **If unsure whether a threshold is met, prepare the notification anyway**: deadlines don't wait for certainty.

### Phase 4 · Recover and learn · lead: system owner

- [ ] Fix the root cause (not just the symptom): a gateway rule, a missing approval step, an access setting
- [ ] Add a scenario based on the incident to module 09
- [ ] Complete the post-incident report (module 08) within 10 working days
- [ ] Track every action to closure; the Information Officer reviews open actions monthly

## 4. Who must be told, and how fast

The table covers the laws that apply to Thusa. For clients and data in other countries (UK, US states, Australia, Canada, Singapore, Brazil, India, Nigeria, Kenya and others), use the deadlines in **module 11, section 2**, and start every applicable clock at once: some are 3 days, not 72 hours.

| Law or agreement | When it applies | Who to tell | Deadline | Ref |
|---|---|---|---|---|
| **POPIA** | Reasonable grounds to believe personal information was accessed or acquired by an unauthorised person. There is no risk threshold | The Information Regulator, **and** the affected people (unless their identity can't be established) | As soon as reasonably possible after discovery, taking into account law-enforcement needs and the steps reasonably needed to establish the scope and restore the system. Record the reason for any delay | [R-POPIA-22] [R-IR-PORTAL] |
| **POPIA, as operator** | We process the information for a practice (they are the responsible party) | The practice, immediately | Immediately | [R-POPIA-21] |
| **GDPR** (EU clinics' data) | A personal data breach, unless it's unlikely to result in a risk to people | The lead supervisory authority; the clinic as controller | Without undue delay and where feasible within 72 hours of becoming aware | [R-GDPR-33] |
| **GDPR, to individuals** | High risk to the people affected | The people affected | Without undue delay | [R-GDPR-34] |
| **HIPAA** (US telehealth partner's data) | A breach of unsecured protected health information | The partner (covered entity), as their business associate. They notify individuals; HHS (at the same time for 500 or more people, otherwise in an annual log); and the media where more than 500 residents of a State are affected | We tell the partner without unreasonable delay and within 60 calendar days of discovery at the latest; our business associate agreement may set a shorter time | [R-HIPAA-410] [R-HIPAA-404] [R-HIPAA-406] [R-HIPAA-408] |
| **PCI DSS** | Card data possibly compromised, or a card number found where it shouldn't be (a prompt, a chat, a log) | Our acquiring bank and the card brands, as our incident response plan sets out; for a card number in the wrong place, follow the response procedure: retrieve or securely delete it, and find how it got there | As our merchant agreement requires | [R-PCI-12.10.1] [R-PCI-12.10.7] |
| **Contracts** | Hospital-group contracts, SOC 2 commitments | Named customer contacts | As the contract states (often 24-72 hours) | Contract register |

**How to notify the Information Regulator:** through the Regulator's **eServices portal**, which has been mandatory for security compromise reports since 1 April 2025; email reports are no longer accepted [R-IR-PORTAL]. A full investigation isn't a prerequisite: report what you know and update the notification as facts emerge. The notice to the people affected must be in writing (post, email, a prominent notice on our website, the news media, or as the Regulator directs) and must give enough information for them to protect themselves: the possible consequences, the measures taken or intended, what they should do, and, if known, who may have the information [R-POPIA-22].

## 5. Decision examples

| Situation | Reportable under POPIA? | Why |
|---|---|---|
| Biller pasted one patient's name and diagnosis into a personal chatbot account | **Likely yes** | Special personal information acquired by an unauthorised party (the provider, without a contract); assess and notify |
| The gateway blocked a card number before it left | **No incident**; log as a near miss | Nothing left Thusa: the control worked. Retrain the person; check why the card number was in that workflow |
| A coding agent printed an API key into its own terminal session, on the developer's laptop | **No personal information involved**; security incident | Rotate the key immediately; no POPIA notification unless the key gave access to personal information and was used |
| An AI-drafted email went to the wrong patient, with another patient's appointment details | **Yes** | Personal information disclosed to an unauthorised person |

## 6. Roles and contacts (fill in)

| Role | Name | Phone | Backup |
|---|---|---|---|
| Information Officer | | | Deputy Information Officer |
| Head of Engineering | | | |
| Head of Security | | | |
| Communications lead | | | |
| Legal counsel | | | |
| AI provider business support | | | |
| Acquiring bank incident line | | | |

## Check yourself

1. At 16:40 on a Friday a biller realises she pasted three patients' claim details, with diagnoses, into a personal AI account an hour ago. List the first five things that happen.
2. Does "the gateway blocked it" ever need to be reported to the Information Regulator?

Answers are in module 09, section 4.

<!-- references:start (generated by scripts/build_docs.py) -->

## References

| Key | Source | Confidence |
|---|---|---|
| R-POPIA-22 | [POPIA s 22: notification of security compromises](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-IR-PORTAL | [Information Regulator: security compromises must be reported through the eServices portal since 1 April 2025 (media statement 7 April 2025; fact sheet 19 August 2025)](https://inforegulator.org.za/2025/08/19/fact-sheet-handling-of-security-compromises/) | high |
| R-POPIA-21 | [POPIA s 21: written contract with operators; operator notifies immediately](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-GDPR-33 | [GDPR Art 33: breach notification to the supervisory authority, without undue delay and where feasible within 72 hours](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-34 | [GDPR Art 34: communication of a breach to data subjects when high risk](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-HIPAA-410 | [45 CFR 164.410: business associate notifies the covered entity](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-HIPAA-404 | [45 CFR 164.404: notice to individuals, without unreasonable delay and within 60 calendar days of discovery](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-HIPAA-406 | [45 CFR 164.406: notice to the media for more than 500 residents of a State](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-HIPAA-408 | [45 CFR 164.408: notice to HHS (with individuals for 500+; annual log for fewer than 500)](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-PCI-12.10.1 | [PCI DSS v4.0.1 12.10.1: incident response plan](https://www.pcisecuritystandards.org/document_library/) | high |
| R-PCI-12.10.7 | [PCI DSS v4.0.1 12.10.7: response procedures when PAN is found where it isn't expected (required since 31 March 2025)](https://www.pcisecuritystandards.org/document_library/) | high |

Full list, with how each source was checked: Annexure B.

<!-- references:end -->
