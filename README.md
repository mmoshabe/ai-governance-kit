# AI governance kit: enforce it in code, teach it to the team

AI governance usually stops at a policy document. This kit puts the rules where the data actually flows, and teaches the team the rest:

1. **A data-protection gateway** that sits between your team's tools (coding agents, n8n, Make, Zapier, any Anthropic client) and the AI provider. It **blocks** card numbers, credentials and health information, **masks** ID numbers and contact details (and restores them in the reply), **checks the AI's output**, and keeps a **tamper-evident audit log** that never stores the values themselves.
2. **Controls as code**: one control set mapped to POPIA, GDPR, HIPAA, PCI DSS, ISO/IEC 27001 and SOC 2, where every technical control is proven by tests that generate dated audit evidence.
3. **A training pack** of 10 modules and 5 annexures, built around a fictional South African health-billing company: practical scenarios, exercises with answer keys, a ready-to-use `AGENTS.md` for coding agents, a standard procedure for no-code builders, a POPIA readiness checklist, a filled-in impact assessment, an incident playbook with the notification deadline under each law, and a filled-in post-incident report. Available as Markdown and as Word files.

**South African case, global reach.** The training case is a South African company (POPIA first), but the kit is built for teams that serve companies, NGOs and governments anywhere: module 10 explains how SOC 2, ISO/IEC 27001, PCI DSS, HIPAA and GDPR compliance actually work, and module 11 is a global atlas of privacy laws, breach deadlines, government supplier schemes (FedRAMP, Cyber Essentials, Essential Eight/IRAP and more) and AI rules across the EU, UK, US, Australia, Canada, New Zealand, Singapore, India, Brazil, Japan, Nigeria and Kenya.

> Not legal advice. Every legal and standards claim is referenced (Annexure B) with its source and how it was verified; have your Information Officer or counsel confirm anything you rely on.

## Why "verified" matters here

The kit started from an AI chatbot conversation about AI governance. Before anything went into the training pack, every legal and standards claim was checked against the primary texts (the Government Gazette, the EU Official Journal, eCFR, the PCI Security Standards Council). That check found more than 20 errors or outdated statements, recorded in [`research/verified-facts.md`](research/verified-facts.md); modules 10 and 11 add [`verified-facts-certification.md`](research/verified-facts-certification.md) and [`verified-facts-global.md`](research/verified-facts-global.md), each with its own "commonly misstated" list (for example: Colorado's 2024 AI Act was repealed before taking effect, CMMC third-party certification was suspended, and all ISO 27001:2013 certificates expired in October 2025). The ones that matter most:

| The chatbot said | The verified position |
|---|---|
| Detect card numbers as any 13-19 digit Luhn-valid number | Every valid **South African ID number** is 13 digits and passes Luhn: that detector blocks ordinary ID numbers as "card data". The gateway tells them apart (and a test proves it) |
| Cite PCI DSS 6.4 for card data in AI tools | 6.4 is about public-facing web applications. The requirement is **12.10.7**: response procedures when a card number is found where it isn't expected |
| Redacting name, date of birth, phone and SSN gives HIPAA de-identification | Safe Harbor needs all **18** identifiers removed, and no actual knowledge of re-identifiability |
| Report POPIA breaches by email | Mandatory through the Information Regulator's **eServices portal** since 1 April 2025 |
| South Africa's AI policy is coming | The Draft National AI Policy was **withdrawn on 26 April 2026**, ironically over fictitious, apparently AI-generated citations |
| EU AI Act high-risk rules apply from August 2026 | Delayed to **2 December 2027** (stand-alone) and **2 August 2028** (embedded), in force since July 2026 |

## The gateway

```
staff tools ──► gateway ──► AI provider (Anthropic, or a router such as 9router)
                 │  block: card numbers · credentials · health data (unless approved use case) · images/PDFs (unless approved)
                 │  mask:  SA ID · US SSN · UK NINO · AU TFN · CA SIN · Aadhaar · IBANs · emails · phones → [EMAIL_1], restored
                 │  check the reply: redact card numbers and keys the model produced
                 └► audit log: hash-chained, counts and classes only, never the values
```

- **Drop-in:** Anthropic-compatible `/v1/messages`; point any client at it with `ANTHROPIC_BASE_URL`.
- **No-code:** `/v1/scan` lets n8n, Make and Zapier check text before sending it anywhere.
- **Keys stay central:** staff and automations get gateway tokens; the provider API key lives only in the gateway.
- **Fails closed:** unknown data classes are blocked, expired approvals grant nothing, streaming is refused rather than passed unchecked.
- **Exceptions are governed:** `policy.yaml` use cases need an owner, an impact-assessment reference and an expiry, and CI fails if anyone loosens card, credential or health blocking.

**Detector evaluation** ([eval/results/detectors.md](eval/results/detectors.md)): 415 generated messages, more than half of them hard negatives (order numbers that look like cards, 9- and 12-digit references that pass ID checksums, amounts, dates, part numbers shaped like diagnosis codes, medical words in non-medical sentences).

| Data class | Precision | Recall |
|---|---|---|
| Card number | 96% | 100% |
| SA ID, other national IDs (US, UK, AU, CA, IN), IBAN, email, phone, credentials, health | 100% | 100% |

These numbers come from the set used while building the detectors, so treat them as a development measurement, not an independent test. The one remaining false alarm is a bank reference indistinguishable from an Amex number, and it errs on the safe side (blocked). **Not detected:** personal names, street addresses and South African bank account numbers (no checksum); a named-entity model such as Microsoft Presidio could be added as another detector.

## Controls as code

[`controls.yaml`](controls.yaml) holds 14 controls: 8 automated (proven by tests) and 6 procedural (evidenced by the pack's documents). `govkit controls` re-runs the tests and writes [`evidence/controls-report.md`](evidence/controls-report.md) with the date and commit. [Annexure C](docs/annex-c-control-matrix.md) maps each control to the exact POPIA, GDPR, HIPAA, PCI DSS, ISO/IEC 27001 and SOC 2 provisions.

## Checking a real estate

`govkit estate-scan` applies the same idea to systems you already run: read-only checks of a GitHub account or organisation (branch protection, secret scanning and push protection, open secret and dependency alerts, least-privilege CI tokens, two-factor authentication), each mapped to ISO/IEC 27001 Annex A, SOC 2 and POPIA, written as dated JSON evidence and a Markdown report. It changes nothing. Its output describes real weaknesses, so it goes to a gitignored `estate/` folder: fix first, publish later.

## The training pack

| # | Module | For |
|---|---|---|
| [00](docs/00-start-here.md) | Start here: learning paths and the five rules | Everyone |
| [01](docs/01-ai-governance-foundations.md) | AI governance foundations, and South Africa's position | Managers, builders |
| [02](docs/02-which-laws-and-standards-apply.md) | Which laws and standards apply, and what they require (with common misconceptions corrected) | Managers, compliance |
| [03](docs/03-data-classification-and-safe-ai-use.md) | Data classification and safe AI use | Everyone |
| [04](docs/04-rules-for-ai-coding-agents-and-no-code-builders.md) | Rules for AI coding agents (`AGENTS.md`) and no-code builders (n8n, Make, Zapier SOP) | Builders |
| [05](docs/05-popia-ai-readiness-checklist.md) | POPIA and AI readiness checklist | Information Officer, managers |
| [06](docs/06-piia-template-for-ai-systems.md) | Personal information impact assessment for AI, with a completed example | Information Officer, system owners |
| [07](docs/07-incident-response-playbook.md) | Incident response playbook: AI and no-code data leaks | Everyone; incident team |
| [08](docs/08-post-incident-report-template.md) | Post-incident report, with a completed example | Incident team |
| [09](docs/09-scenarios-exercises-and-answers.md) | 12 scenarios, a quiz, a tabletop exercise, and all answer keys | Everyone |
| [10](docs/10-certification-and-compliance-programmes.md) | Certification and compliance programmes: SOC 2, ISO/IEC 27001, PCI DSS, HIPAA, GDPR (what each is, who decides, the route, the systems needed) | Anyone selling to or advising clients |
| [11](docs/11-global-compliance-atlas.md) | Global compliance atlas: EU, UK, US, Australia, Canada and more; government supplier schemes; NGO work; AI rules | Anyone working across borders |

Annexures: [A Glossary](docs/annex-a-glossary.md) · [B References](docs/annex-b-references.md) · [C Control matrix](docs/annex-c-control-matrix.md) · [D Gateway quick reference](docs/annex-d-gateway-quick-reference.md) · [E One-page rules card](docs/annex-e-rules-card.md). Templates: [`AGENTS.md`](templates/AGENTS.md), [PIIA](templates/PIIA-template.md), [post-incident report](templates/post-incident-report.md).

Every module ends with the exact sources it cites, generated from [`references.yaml`](references.yaml); a test fails if a module cites a source that isn't there, or if a generated annexure drifts from its YAML.

## Running it

```bash
uv sync
uv run pytest                                   # 29 tests: detectors, gateway (fake upstream), policy rules, docs consistency
uv run govkit scan "Email thandi@example.co.za about card 4111 1111 1111 1111"
uv run govkit serve --port 8787                 # then ANTHROPIC_BASE_URL=http://localhost:8787
uv run govkit controls                          # dated control evidence
uv run govkit verify-audit
uv run govkit estate-scan --github-owner <you>   # read-only checks of a real GitHub estate -> estate/ (gitignored)
uv run python eval/detectors.py                 # detector precision and recall
uv run python scripts/build_docs.py             # regenerate annexures, references, and Word files in dist/word/
```

## Limits

- The gateway sees only traffic sent through it. Blocking personal AI accounts on work devices (module 05, F1) closes the obvious bypass.
- Detection is deterministic (checksums and patterns): fast and explainable, but it doesn't understand context. Names and addresses need an NER model.
- ISO/IEC 27001 and SOC 2 references were checked against secondary listings (the standards are paywalled); confirm against licensed copies.
- Thusa Health Billing is fictional. Replace its facts with yours before using the pack.
