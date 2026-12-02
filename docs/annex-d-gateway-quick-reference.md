# Annexure D · Data-protection gateway quick reference

## What it does with each kind of data

| Data | Action | Why |
|---|---|---|
| Card number (Luhn-valid, major network) | **Block** | PCI DSS: card data never goes to AI |
| API key, token, private key | **Block** | Credentials never belong in a prompt |
| Health information (medical terms, ICD-10 codes in medical context) | **Block**, unless an approved use case allows it | POPIA special personal information |
| Images, PDFs (can't be scanned) | **Block**, unless an approved use case allows it | Nothing passes unchecked by default |
| Streaming requests | **Refused** | Replies couldn't be checked |
| SA ID number, IBAN, email, phone | **Mask** with a token such as `[EMAIL_1]`, restored in the reply | The AI doesn't need the real value to do the task |
| Other national IDs: US SSN, UK National Insurance number, Australian TFN, Canadian SIN, Indian Aadhaar | **Mask** (TFN, SIN and Aadhaar only when named nearby, because their checksums are weak) | Unique identifiers under every privacy law |
| Card numbers or keys the AI writes itself | **Redacted** in the reply | Output is checked too |

**Not detected:** personal names, street addresses, SA bank account numbers. Don't rely on the gateway for these: minimise what you send (module 03).

## How to connect

| Tool | Setting |
|---|---|
| Any Anthropic SDK or Claude Code | `ANTHROPIC_BASE_URL=http://<gateway>:8787`, `ANTHROPIC_API_KEY=<your gateway token>` |
| n8n, Make, Zapier | `POST http://<gateway>:8787/v1/scan` with `{"text": "...", "use_case": ""}`, continue only if `allowed` is true; then call `/v1/messages` on the gateway (module 04, B2) |
| An approved use case | Add header `x-use-case: <name>` (for example `clinical-coding`) |
| Identify your app in the audit log | Add header `x-app-id: <automation or app name>` |

## Commands

```bash
govkit serve --port 8787                        # run the gateway (localhost)
govkit scan "text to check"                     # what would the gateway do?
govkit verify-audit                             # is the audit log intact?
govkit controls                                 # run all control tests, write evidence/controls-report.md
```

## When you're blocked

The error message says what was found ("a payment card number (PCI DSS)"). Remove it and try again. If the task genuinely needs that information, ask the Information Officer about an approved use case (module 06). Don't work around the gateway: using a personal AI account instead is an incident (module 07).
