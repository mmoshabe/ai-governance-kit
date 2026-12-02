# 03 · Data classification and safe AI use

**For:** everyone. **Time:** 25 minutes. **After this module you can:** classify any piece of information in seconds, say which AI tools may see it, and recognise the mistakes that cause most AI data leaks.

## 1. The four classes

Every piece of information at Thusa falls into one of four classes. When in doubt, use the higher class.

| Class | What it is | Examples at Thusa | Laws and standards that bite |
|---|---|---|---|
| **Restricted** | Information whose leak causes serious harm to a person or triggers mandatory reporting | Card numbers and security codes; patient health information (diagnoses, ICD-10 codes, medication, test results); SA ID and passport numbers; bank account details; passwords, API keys, private keys; children's information | POPIA special personal information [R-POPIA-26], children's information (a separate category) [R-POPIA-34] and unique identifiers [R-POPIA-1]; PCI DSS [R-PCI-3]; GDPR Art 9 [R-GDPR-9]; HIPAA PHI [R-HIPAA-514] |
| **Confidential** | Personal information and business information not meant for outsiders | Patient and client names with contact details; staff records; contracts; pricing; unreleased product plans; system architecture | POPIA conditions for lawful processing [R-POPIA-4]; GDPR [R-GDPR-5]; contracts and NDAs |
| **Internal** | Day-to-day company information with no personal data | Process documents, meeting notes without personal data, internal FAQs, anonymised statistics | Company policy |
| **Public** | Already published, or approved for publication | Website text, published price list, marketing material | None (but check it really is public) |

**De-identified is not the same as anonymous.** A record with the name removed but the date of birth, practice, postcode and diagnosis left in can often be traced back to the person. Under POPIA, information that can be re-identified is still personal information [R-POPIA-1]. Treat "de-identified" patient data as Restricted unless the Information Officer has signed off that it can't be re-identified.

## 2. What may go into which AI tool

| AI tool | Public | Internal | Confidential | Restricted |
|---|---|---|---|---|
| Personal AI accounts (your own ChatGPT, Gemini, Claude, free tools) | ✅ | ❌ | ❌ | ❌ |
| Company-approved AI tools, used directly (business accounts with no training on our data and a signed data processing agreement) | ✅ | ✅ | ⚠️ only what the task needs | ❌ |
| Through the Thusa data-protection gateway | ✅ | ✅ | ✅ masked automatically | ❌ blocked, unless an approved use case allows that class |
| An approved use case with a completed PIIA (doc 06) | ✅ | ✅ | ✅ | ✅ only the class it was approved for |

Why personal accounts are out: we have no contract with the provider (POPIA requires a written contract with any operator processing personal information for us [R-POPIA-21]), data may be kept or used for training, and the information leaves South Africa without the safeguards a transfer abroad needs [R-POPIA-72].

## 3. The 10-second decision tree

```
Is there anything in it about a person (patient, client, staff member)?
├─ No → Is it public or internal? → Approved AI tool is fine.
└─ Yes → Is any of it Restricted (health, card, ID number, bank, children, credentials)?
         ├─ Yes → STOP. Gateway or an approved use case only. Not sure? Ask the Information Officer.
         └─ No (Confidential) → Gateway, or remove the personal details first.
                                Does the AI's output decide something about the person?
                                └─ Yes → a person must review it before it's used (doc 05, automated decisions).
```

## 4. Do and don't

| ✅ Do | ❌ Don't |
|---|---|
| Describe the problem without the data: "a claim was rejected with code 05, what does that usually mean?" | Paste the claim with the patient's name, member number and diagnosis |
| Use made-up examples when asking for help with a formula or a template | Use a real patient or client "just to test" |
| Send AI requests from automations through the gateway (doc 04) | Put an API key in an n8n node, a Zapier step or a code file |
| Check the AI's output before it reaches a patient, client or medical record | Let an automation email an AI-written reply straight to a patient |
| Report it at once if you pasted something you shouldn't have (doc 07) | Delete the chat and hope nobody notices: the provider may still hold it, and the clock for notification has started |
| Ask the Information Officer before starting a new AI use of personal information | Start a "small pilot" with real patient data and ask later |

## 5. Where most AI leaks actually come from

1. **Pasting to "just check something quickly"** into a personal chatbot account.
2. **Screenshots**: a screenshot of a billing screen contains everything on that screen. The gateway can't read images, so it blocks them unless the use case is approved.
3. **Automations that forward whole records**: a Zapier step that sends the entire CRM record to an AI when it only needed the message text.
4. **Coding agents with too much access**: an agent given production database credentials "to debug faster".
5. **AI note-takers in meetings** recording a patient case discussion.
6. **Logs**: an app that logs full prompts, so the patient data ends up in the log system too.

Each of these appears as a scenario in module 09.

## 6. Check yourself

1. A colleague asks you to summarise 200 patient complaints with ChatGPT on their personal account to "save time". The complaints include names and treatments. What do you do?
2. Is "Female, 34, Sandton practice, diagnosed with type 2 diabetes in March 2026" anonymous?
3. Which class is a list of practice names and the total each was billed last month?
4. You need help writing an Excel formula that calculates late-payment interest. What may you paste into an AI tool?

Answers are in module 09, section 4.

<!-- references:start (generated by scripts/build_docs.py) -->

## References

| Key | Source | Confidence |
|---|---|---|
| R-POPIA-26 | [POPIA s 26: special personal information (religion/philosophy, race, trade union, politics, health, sex life, biometrics, criminal behaviour)](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-34 | [POPIA ss 34-35: personal information of children (prior consent of a competent person)](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-1 | [POPIA s 1: definitions (personal information includes juristic persons; unique identifier; operator; responsible party; child = under 18)](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-PCI-3 | [PCI DSS v4.0.1 Req 3: protect stored account data (3.2.1 minimise; 3.3.1 no sensitive authentication data after authorisation; 3.4.1 mask PAN when displayed; 3.5.1 PAN unreadable when stored)](https://www.pcisecuritystandards.org/document_library/) | high |
| R-GDPR-9 | [GDPR Art 9: special categories of personal data, incl. health](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-HIPAA-514 | [45 CFR 164.514(b)(2): Safe Harbor de-identification (18 identifiers, plus no actual knowledge of re-identifiability)](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-POPIA-4 | [POPIA s 4: the eight conditions for lawful processing](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-GDPR-5 | [GDPR Art 5: principles (incl. data minimisation, storage limitation, accountability)](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-POPIA-21 | [POPIA s 21: written contract with operators; operator notifies immediately](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-72 | [POPIA s 72: transfers of personal information outside South Africa](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |

Full list, with how each source was checked: Annexure B.

<!-- references:end -->
