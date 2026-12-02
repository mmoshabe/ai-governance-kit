# Control test evidence

Generated 2026-12-02T13:11:27+00:00 from commit `a82b6bd` by `govkit controls`. Automated controls are re-tested on every run; procedural controls point to the document that evidences them.

| Control | Title | Result | Detail | Evidence |
|---|---|---|---|---|
| DP-01 | Card numbers never reach an AI service | ✅ pass | 4 passed, 1 warning in 0.58s | Control test report; gateway audit log (blocked requests by class) |
| DP-02 | Identifiers are masked before AI processing | ✅ pass | 6 passed, 1 warning in 0.42s | Control test report; detector evaluation (eval/results/detectors.md) |
| DP-03 | Health information only for approved, unexpired use cases | ✅ pass | 4 passed, 1 warning in 0.41s | Control test report; PIIA register |
| DP-04 | Credentials never go into prompts | ✅ pass | 2 passed in 0.04s | Control test report |
| DP-05 | Content that can't be scanned is refused unless approved | ✅ pass | 2 passed, 1 warning in 0.41s | Control test report |
| AC-01 | Provider API keys held only by the gateway | ✅ pass | 1 passed, 1 warning in 0.40s | Control test report; gateway configuration |
| LG-01 | Tamper-evident audit log without sensitive values | ✅ pass | 1 passed, 1 warning in 0.40s | Monthly `govkit verify-audit` output; log retained 12 months (3 immediately available) |
| GV-01 | Protection can't be loosened without approval | ✅ pass | 3 passed in 0.04s | CI history; control test report |
| GV-02 | Impact assessment before new AI use of personal information | 📄 manual | procedural control: evidence is the document listed | PIIA register; signed PIIAs |
| GV-03 | AI register and accountable owners | 📄 manual | procedural control: evidence is the document listed | AI register (reviewed quarterly) |
| GV-04 | Human review of AI output that affects people | 📄 manual | procedural control: evidence is the document listed | List of AI-assisted decisions with their review step |
| SP-01 | AI providers under contract, transfers safeguarded | 📄 manual | procedural control: evidence is the document listed | Signed agreements; PIIA section 6 |
| IR-01 | Incident response for AI and no-code data leaks | 📄 manual | procedural control: evidence is the document listed | Exercise records; incident and post-incident reports |
| TR-01 | Safe-AI training and rules for builders | 📄 manual | procedural control: evidence is the document listed | Training records; repository AGENTS.md files |
