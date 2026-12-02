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
