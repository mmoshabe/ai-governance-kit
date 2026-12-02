# 04 · Rules for AI coding agents and no-code builders

**For:** developers, anyone using an AI coding agent, and anyone building automations in n8n, Make or Zapier. **Time:** 30 minutes plus setup. **After this module you can:** give a coding agent safe rules, connect any automation to AI through the gateway, and pass the builder checklist.

## Part A · AI coding agents

Coding agents (Claude Code, Cursor, Copilot, Codex and similar) read files, run commands and change code. Two things make them a data-protection risk: what they can **read** (a `.env` file, a database dump, production logs) and what they can **do** (run a script against production, push code, call an API).

### A1. The rules file: copy this into every repository as `AGENTS.md`

Most coding agents read a rules file in the repository root (`AGENTS.md`; Claude Code also reads `CLAUDE.md`, so link one to the other). The copy below is the Thusa standard. A version without the explanations is in `templates/AGENTS.md`.

```markdown
# Rules for AI coding agents in Thusa repositories

These rules are mandatory. If a task would break one, stop and ask the person you're working with.

## Data
1. Never read, print, copy or summarise: `.env*` files, `*.pem`/`*.key` files, `secrets/`, database dumps, or production logs.
   Use `.env.example` to learn which settings exist.
2. Never put real personal information in code, tests, fixtures, commit messages or comments. Use the generators in
   `tests/fixtures/` or obviously fake values (example.com emails, Luhn-valid test card 4111 1111 1111 1111 only in tests,
   generated SA ID numbers that belong to nobody).
3. Treat patient data, card numbers, SA ID numbers, bank details and credentials as Restricted: they must never reach an
   AI model, a log line, an error message or an analytics event.
4. If you see Restricted data in the repository (a real card number in a test, a key in a config file), stop, don't
   repeat it in your output, and tell the person so it can be removed and the key rotated.

## Systems
5. Work only against local or staging environments. Never run commands against production, and never ask for production
   credentials.
6. Never disable, weaken or skip security controls: authentication, input validation, the data-protection gateway,
   audit logging, rate limits, or the policy tests in `tests/test_policy_file.py`.
7. Any code that calls an AI model must call it through the gateway (`ANTHROPIC_BASE_URL` points to it). Never hard-code
   an API key or a provider URL.
8. New logging must not log request or response bodies that may contain personal information. Log IDs and counts.

## Changes
9. Database migrations, deletion of data, permission changes and anything touching payments need a human to review the
   pull request. Explain the change; don't merge it yourself.
10. Add or update tests for any change to detection, masking, policy or audit code.

## When in doubt
Ask. A question costs a minute; a leaked patient record is a reportable security compromise.
```

### A2. Settings that back the rules up

A rules file is guidance the agent reads; a setting is enforced. Use both:

| Control | How |
|---|---|
| Block secret files from the agent | In Claude Code, `permissions.deny` in `.claude/settings.json` for `Read(./.env*)`, `Read(./secrets/**)`; in other tools, their ignore or exclude file |
| Route AI calls through the gateway | `ANTHROPIC_BASE_URL=http://gateway:8787` in the environment; staff get a gateway token, never the provider API key |
| Keep agents off production | No production credentials on developer machines; production access only through the deploy pipeline |
| Require review | Branch protection: no direct pushes to `main`; at least one human approval |
| Catch secrets that slip through | A secret scanner in CI (for example `gitleaks`), and rotate any key that was ever committed |

### A3. Builder checklist (before you merge AI-related code)

- [ ] AI calls go through the gateway; no API key or provider URL in the code
- [ ] No real personal information in code, tests, fixtures or examples
- [ ] Prompts and responses aren't logged in full; logs carry IDs and counts
- [ ] AI output that reaches a patient, client, money or a medical record has a human review step
- [ ] New AI use of personal information has a PIIA reference (module 06)
- [ ] Tests cover the change; `govkit controls` passes

## Part B · No-code automations (n8n, Make, Zapier)

No-code tools move data between systems in the background, which is exactly why leaks go unnoticed. The standard is the same as for code: **the AI never receives Restricted data, and every AI call goes through the gateway.**

### B1. Standard operating procedure

**SOP-NC-01: Connecting a no-code automation to an AI model**

| Step | What to do | Why |
|---|---|---|
| 1. Register | Log the automation in the AI register: owner, purpose, data used, AI model, where it runs | POPIA requires us to know what processing we do [R-POPIA-17]; ISO/IEC 27001 asset inventory [R-ISO-5.9] |
| 2. Minimise | Map only the fields the AI needs. Send the message text, not the whole contact record | POPIA minimality [R-POPIA-10]; GDPR data minimisation [R-GDPR-5] |
| 3. Scan | Before the AI step, call the gateway's `/v1/scan` with the text. Continue only if `allowed` is true, and send the returned masked `text` | Blocks card numbers, credentials and health data; masks ID numbers and contact details |
| 4. Call AI through the gateway | Point the AI step at the gateway URL with your gateway token, not at the provider with an API key | One place enforces the policy and keeps the audit log; the real key never sits in the automation |
| 5. Review | If the output goes to a patient, client or medical record, add a human approval step (a draft in a queue, an email to the owner, a Slack approval) | Automated decisions [R-POPIA-71]; accuracy of AI output |
| 6. Handle errors | Route errors to the owner. Never write the full payload into an error notification | Error emails are a common leak |
| 7. Test with fake data | Build and test with generated data only; switch to real data after the Information Officer signs off | No real data in testing |

### B2. How to call the gateway from each tool

**n8n:** add an *HTTP Request* node before the AI step:
- Method `POST`, URL `http://<gateway>/v1/scan`, header `x-app-id: <automation name>`
- Body (JSON): `{ "text": "{{ $json.message }}", "use_case": "" }`
- Add an *IF* node: continue when `{{ $json.allowed }}` is true; otherwise send `{{ $json.message }}` to the owner.
- In the AI *HTTP Request* node, use `http://<gateway>/v1/messages` with header `x-api-key: <gateway token>`, and send the masked `{{ $('Scan').item.json.text }}`.

**Make:** add an *HTTP › Make a request* module with the same URL and body before the AI module; add a *filter* on the route (`allowed` equal to `true`), and a second route that notifies the owner. Point the AI call at the gateway URL.

**Zapier:** add a *Webhooks by Zapier › POST* step to `/v1/scan`, then a *Filter by Zapier* step (`Allowed` is true). Use *Webhooks by Zapier* or *Code by Zapier* to call the gateway's `/v1/messages`.

The gateway's audit log then shows every call from every automation by `x-app-id`, so the Information Officer can answer "which automations sent personal information to AI last month?" in seconds.

### B3. Common no-code mistakes and the fix

| Mistake | Fix |
|---|---|
| Mapping the whole record ("Contact") into the prompt | Map only the fields the task needs |
| API key typed into the AI module | Gateway token instead; the key lives only in the gateway |
| Error notifications that include the full input | Send the automation name, the run ID and the error type only |
| Test runs with a real customer's record | Generated test data; never "just one real one" |
| Automation still running after the person who built it left | Every automation has a named owner and a backup owner in the register |
| Free or personal plan of a no-code tool used for company data | Company account with a data processing agreement only |

## Check yourself

1. Your Zapier automation summarises support emails with AI. A customer writes their card number in an email. What happens with the SOP in place, and without it?
2. A coding agent suggests `print(os.environ)` to debug a failing deploy. What's the problem, and what should it do instead?
3. Why does the gateway hold the API key instead of each automation?

Answers are in module 09, section 4.

<!-- references:start (generated by scripts/build_docs.py) -->

## References

| Key | Source | Confidence |
|---|---|---|
| R-POPIA-17 | [POPIA s 17: documentation of processing operations (with PAIA ss 14/51)](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-ISO-5.9 | [ISO/IEC 27001:2022 A.5.9: inventory of information and other associated assets](https://www.iso.org/standard/27001) | medium |
| R-POPIA-10 | [POPIA s 10: minimality](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-GDPR-5 | [GDPR Art 5: principles (incl. data minimisation, storage limitation, accountability)](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-POPIA-71 | [POPIA s 71: automated decision making](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |

Full list, with how each source was checked: Annexure B.

<!-- references:end -->
