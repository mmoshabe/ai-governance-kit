# 00 · Start here

**AI governance and data protection training pack**
For everyone at Thusa Health Billing who uses AI tools, builds automations, writes code, or handles patient, payment or client data.

> **Thusa Health Billing (Pty) Ltd is fictional.** It's a training case built so every major framework genuinely applies: a South African company that bills medical aid schemes and patients for private practices (health data: POPIA special personal information), takes card payments (PCI DSS), has a few EU clinic clients (GDPR), processes claims for a US telehealth partner (HIPAA), and sells to hospital groups that ask for ISO/IEC 27001 and SOC 2. Swap in your own company's facts as you go.

## Why this pack exists

AI tools make it easy to paste a patient's file into a chatbot, send a card number through a no-code automation, or let a coding agent read a production database. Each of those can be a reportable security compromise under POPIA within minutes. This pack teaches you what to do instead, with practical scenarios rather than theory, and gives the team one shared set of rules, templates and tools.

It is not legal advice. Where it states what a law requires, the source is listed in **Annexure B**, and the Information Officer has the final word on how it applies to us.

## How to use it

| If you are... | Read first | Then |
|---|---|---|
| **Everyone** (required, about 60 minutes) | 03 Data classification and safe AI use | 09 Scenarios 1-5, then the quiz |
| **Builders** (developers, no-code builders, anyone connecting AI to systems) | 03, then 04 Rules for AI coding agents and no-code builders | Run the gateway locally (Annexure D); 09 Scenarios 6-10 |
| **Managers and team leads** | 01 Foundations, 02 Which laws and standards apply | 05 Readiness checklist; sponsor one PIIA (06) |
| **Anyone bidding for or serving clients abroad** (companies, NGOs, governments) | 10 Certification and compliance programmes, 11 Global compliance atlas | Run the five questions in 11 section 1 before every new client |
| **Information Officer, deputies, compliance, security** | All modules | Own the PIIA (06), the incident playbook (07) and the post-incident report (08); run the tabletop exercise in 09 every 6 months |

## The modules

| # | Module | What you get |
|---|---|---|
| 01 | AI governance foundations | What governance is, the five pillars, how the frameworks fit together, South Africa's position |
| 02 | Which laws and standards apply | Obligation by obligation: POPIA, GDPR, HIPAA, PCI DSS, ISO/IEC 27001, SOC 2, ISO/IEC 42001, NIST AI RMF, EU AI Act, and why each applies to Thusa |
| 03 | Data classification and safe AI use | Four data classes, what may go into which AI tool, a decision tree, do and don't lists |
| 04 | Rules for AI coding agents and no-code builders | A ready-to-use `AGENTS.md` for coding agents; a standard operating procedure for n8n, Make and Zapier |
| 05 | POPIA and AI readiness checklist | Information Officer duties, operators, transfers abroad, automated decisions, security, records |
| 06 | Personal Information Impact Assessment (PIIA) for AI | A template, and a completed example for an AI clinical-coding assistant |
| 07 | Incident response playbook: AI and no-code data leaks | First 60 minutes, containment, assessment, notification clocks per law, recovery |
| 08 | Post-incident report template | A template, and a completed example |
| 09 | Scenarios, exercises and answer keys | 12 realistic scenarios, a quiz, and a tabletop exercise script |
| 10 | Certification and compliance programmes | SOC 2, ISO/IEC 27001, PCI DSS, HIPAA and GDPR: what each is, who decides, the route, and the systems you need |
| 11 | Global compliance atlas | EU, UK, US, Australia, Canada, NZ, Singapore, India, Brazil, Japan, Nigeria, Kenya: privacy laws, breach deadlines, government supplier schemes, NGO work, AI rules |

**Annexures:** A Glossary · B References (verified sources) · C Control matrix (every safeguard mapped to POPIA, GDPR, HIPAA, PCI DSS, ISO/IEC 27001, SOC 2) · D Gateway quick reference · E One-page rules card

## The five rules to remember if you remember nothing else

1. **No card numbers, ID numbers, patient details or passwords in any AI tool** unless it goes through the company gateway (it blocks and masks automatically) or an approved use case.
2. **Personal AI accounts are never for work data.** Use the company's approved tools only (Annexure E lists them).
3. **AI proposes, a person decides** whenever the output reaches a patient, a client, money or a medical record.
4. **New AI use of personal information needs a PIIA first.** Ask the Information Officer; it takes days, not months.
5. **Report a leak immediately, even a suspected one.** Use the incident channel in 07. Reporting fast is never the mistake; hiding it is.

## Version and ownership

| | |
|---|---|
| Owner | Information Officer |
| Review | Every 6 months, after any incident, and when a law or standard in Annexure B changes |
| Version | 1.0 · December 2026 |
