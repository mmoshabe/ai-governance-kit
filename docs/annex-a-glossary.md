# Annexure A · Glossary

| Term | Meaning |
|---|---|
| **Anonymised** | Information that can no longer be linked to a person by any reasonably likely means. Rare in practice; most "anonymised" data is only de-identified |
| **Attestation (SOC 2)** | An independent CPA firm's report on controls: Type 1 (design at a point in time) or Type 2 (operating effectiveness over a period). Not a certification |
| **Audit log (hash-chained)** | A log where each record includes a fingerprint (hash) of the previous one, so any edit, deletion or reordering is detectable |
| **Business associate (HIPAA)** | A company that handles protected health information for a US covered entity, under a business associate agreement |
| **Card number (PAN)** | Primary account number: the long number on a payment card (12-19 digits, ending in a Luhn check digit) |
| **Coding agent** | An AI tool that reads and writes code and can run commands (for example Claude Code, Cursor, Copilot, Codex) |
| **Controller / processor (GDPR)** | GDPR's equivalents of POPIA's responsible party and operator |
| **Data-protection gateway** | Thusa's service between staff tools and AI providers: blocks, masks and logs sensitive data (Annexure D) |
| **De-identified** | Directly identifying details removed. Under POPIA, information that can be re-identified is still personal information |
| **DPIA** | Data protection impact assessment (GDPR Art 35) |
| **eServices portal** | The Information Regulator's online portal; mandatory for reporting security compromises since 1 April 2025 |
| **Excessive agency** | An AI system able to take more actions than its task needs (OWASP LLM06) |
| **Gateway token** | The credential staff and automations use to call the gateway; the real AI provider key is held only by the gateway |
| **Information Officer** | The person responsible for POPIA compliance: by default the head of the organisation; must be registered with the Regulator before acting |
| **Luhn check** | A checksum used in card and SA ID numbers. It catches typos, but about 1 in 10 random numbers also pass it |
| **Masking (tokenisation)** | Replacing a value with a placeholder such as `[EMAIL_1]` before it's sent, and restoring it in the reply |
| **No-code automation** | A workflow built in tools such as n8n, Make or Zapier that moves data between apps without traditional code |
| **Operator (POPIA)** | Someone who processes personal information for a responsible party under a contract, without coming under its direct authority |
| **PAIA manual** | The manual every private body must publish under the Promotion of Access to Information Act, incl. POPIA processing details |
| **PHI** | Protected health information (HIPAA) |
| **PIIA** | Personal information impact assessment: required of the Information Officer by the POPIA Regulations (module 06) |
| **Prompt injection** | Text in an input (an email, a document, a client note) that tries to make an AI ignore its instructions (OWASP LLM01) |
| **Responsible party (POPIA)** | The person or body that decides the purpose and means of processing personal information |
| **Security compromise (POPIA)** | Reasonable grounds to believe personal information was accessed or acquired by an unauthorised person; triggers s 22 |
| **Special personal information (POPIA)** | Religious or philosophical beliefs, race or ethnic origin, trade union membership, political persuasion, health, sex life, biometric information, criminal behaviour |
| **Use case (approved)** | An AI use with a completed PIIA, an owner and an expiry, recorded in the gateway policy so it can lift specific blocks |
