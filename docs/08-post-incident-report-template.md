# 08 · Post-incident report

**For:** the incident lead and the Information Officer. **When:** within 10 working days of containment, for every incident and every significant near miss. **Purpose:** a factual record that shows what happened, what we decided and why, and what changes so it doesn't happen again. Blameless: it describes systems and decisions, not people's character.

The blank template is in `templates/post-incident-report.md`.

## Template sections

| § | Section | Content |
|---|---|---|
| 1 | Summary | Reference, dates (occurred, discovered, contained, closed), severity, one-paragraph description |
| 2 | Timeline | Timestamped facts from first event to closure, each with its source (log, message, interview) |
| 3 | Information affected | Types, classes (module 03), number of people, special personal information or children's, card data |
| 4 | Root cause | The chain of causes; why existing controls didn't stop it (use "5 whys") |
| 5 | Notification decisions | Each law and contract in module 07 section 4: applies? notified? when? reasons for any decision not to notify |
| 6 | Impact | On the people affected, on clients, on operations; costs |
| 7 | What worked | Controls and actions that limited the damage |
| 8 | Actions | Each action: owner, due date, status; technical, process and training |
| 9 | Evidence | List of attached evidence: audit log extract and its verification result, provider deletion confirmation, notifications sent |
| 10 | Sign-off | Incident lead, Information Officer, date |

## Completed example: INC-2026-014 · Patient claim details pasted into a personal AI account

**1. Summary**

| | |
|---|---|
| Reference | INC-2026-014 |
| Occurred | 2026-10-16 15:38 |
| Discovered | 2026-10-16 16:40 (self-reported) |
| Contained | 2026-10-16 17:55 |
| Severity | High: special personal information of 3 patients |
| Status | Closed 2026-10-30 |

A biller pasted three rejected claims, including patients' names, medical aid numbers and diagnosis codes, into her personal AI chatbot account to ask why they were rejected. She realised the mistake an hour later and reported it in `#incident`.

**2. Timeline**

| Time | Event | Source |
|---|---|---|
| 2026-10-16 15:38 | Three claims pasted into a personal AI account on a work laptop | Biller's account; chat export |
| 16:40 | Biller reports in `#incident` | Slack |
| 16:52 | Information Officer opens INC-2026-014; asks the biller not to delete the chat | Incident record |
| 17:20 | Chat history exported as evidence; conversation deleted in the account; the provider's consumer data-deletion request submitted | Export; provider confirmation email |
| 17:55 | Personal AI domains blocked on work devices for the billing team (contained) | Endpoint management change log |
| 2026-10-17 10:00 | Assessment: special personal information (health) of 3 patients acquired by a provider with which neither Thusa nor the practice has a contract → reasonable grounds under POPIA s 22 | Assessment note |
| 10:30 | Practice (responsible party) informed by phone and email | Email |
| 2026-10-17 15:00 | Information Regulator notified through the security compromise process; the practice notified the 3 patients with Thusa's support | Regulator acknowledgement; letters |
| 2026-10-30 | Actions 1-4 complete; report signed off | This report |

**3. Information affected.** 3 patients: name, medical aid number, ICD-10 diagnosis codes, claim amounts. Special personal information: yes (health). Card data: no. Children: no.

**4. Root cause**

1. Why was patient data pasted into a personal AI account? The biller needed help understanding rejection codes quickly.
2. Why a personal account? The approved AI tool wasn't available to the billing team yet.
3. Why wasn't it blocked? Personal AI sites weren't blocked on billing laptops, and the gateway only protects traffic that goes through it.
4. Why did the biller think it was acceptable? Safe-AI training (module 03) hadn't been rolled out to the billing team.

**Root cause:** a real need (understanding rejections) with no approved tool, no technical barrier, and no training.

**5. Notification decisions**

| Law or contract | Applies? | Decision | When |
|---|---|---|---|
| POPIA, Information Regulator | Yes | Notified | 2026-10-17, within a day of assessment |
| POPIA, data subjects | Yes | Notified by the practice (responsible party), supported by Thusa | 2026-10-17 |
| POPIA, practice as responsible party | Yes (we're the operator) | Informed | 2026-10-17 10:30 |
| GDPR | No (no EU data) | Not applicable | |
| HIPAA | No (no US partner data) | Not applicable | |
| PCI DSS | No (no card data) | Not applicable | |
| Hospital-group contracts | No (none of their patients) | Not applicable | |

**6. Impact.** Low likelihood of misuse (consumer provider, chat deleted, deletion requested), but special personal information, so treated as high severity. About 14 staff hours.

**7. What worked.** The biller reported quickly and kept the evidence; the deletion request was made within 2 hours; the practice and patients heard from us the next day.

**8. Actions**

| # | Action | Owner | Due | Status |
|---|---|---|---|---|
| 1 | Give the billing team the approved assistant, through the gateway, for rejection-code questions (no patient details needed) | Head of Engineering | 2026-10-23 | Done |
| 2 | Block personal AI sites on all work devices; allow only approved tools | Head of Security | 2026-10-20 | Done |
| 3 | Modules 03 and 09 for all billing staff | Information Officer | 2026-10-30 | Done (41/41) |
| 4 | Add this incident as Scenario 1 in module 09 | Information Officer | 2026-10-30 | Done |

**9. Evidence.** Chat export (stored in the restricted incident folder); provider deletion confirmation; Regulator acknowledgement; practice notification email; training completion report.

**10. Sign-off.** Incident lead: Head of Engineering, 2026-10-30. Information Officer, 2026-10-30.
