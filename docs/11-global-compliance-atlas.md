# 11 · Global compliance atlas: EU, UK, US, Australia, Canada and beyond

**For:** anyone who works for, sells to or advises companies, NGOs and governments outside South Africa. **Time:** 45 minutes; then use it as a reference before every new client or bid. **After this module you can:** say which privacy, security and AI rules apply to a client in another country, what their breach deadlines are, and which security schemes their government or sector expects of suppliers.

> Checked against primary sources on 2 December 2026 where the regulator's or legislature's site allowed it (Annexure B shows the confidence for each). These rules change often: re-check before relying on a date for a bid or an incident. Not legal advice.

## 1. How to use this atlas

Before you start work for a new client, answer five questions:

1. **Where are the people whose data we'll touch?** Privacy laws follow the people, not just the company (GDPR, UK GDPR, Australia, Brazil, India all reach foreign service providers in some cases).
2. **What sector is the client in?** Health, finance, critical infrastructure and government each add rules on top.
3. **Is the client a government body, or are we a subcontractor to one?** Government buyers require named security schemes (section 4).
4. **What's our role?** Usually a **processor / operator / service provider**: we act on the client's instructions under contract. Our contract duties (breach notice to the client, sub-processor approval, audits) are often stricter and faster than the law's.
5. **Will we use AI on their data?** Check the AI rules (section 6) and the module 03 classification.

## 2. At a glance

| Jurisdiction | Main privacy law | Breach notice to the regulator | Headline maximum penalty | Ref |
|---|---|---|---|---|
| **South Africa** | POPIA | As soon as reasonably possible (eServices portal) | R10 million; up to 10 years' imprisonment for some offences | [R-POPIA-22] [R-POPIA-107] |
| **EU** | GDPR | Without undue delay, where feasible within 72 hours | EUR 20m or 4% of worldwide turnover | [R-GDPR-33] [R-GDPR-83] |
| **UK** | UK GDPR + Data Protection Act 2018 (amended by the Data (Use and Access) Act 2025) | 72 hours (UK GDPR Art 33) | GBP 17.5m or 4% of worldwide turnover | [R-UK-FINES] [R-UK-DUAA] |
| **US** | No federal comprehensive law; sector laws + ~24 state laws | Varies: HIPAA 60 days; GLBA (FTC) 30 days; NY DFS 72 hours; SEC 4 business days after materiality | Varies by law | [R-US-SECURE] [R-US-STATES] |
| **Australia** | Privacy Act 1988 (13 Australian Privacy Principles) | Assess within 30 days; notify as soon as practicable | Greater of AUD 50m, 3x the benefit, or 30% of adjusted turnover | [R-AU-NDB] [R-AU-PENALTIES] |
| **Canada** | PIPEDA; Quebec Law 25 | "Real risk of significant harm": as soon as feasible | Quebec: CAD 10m or 2% (administrative) | [R-CA-PIPEDA] [R-CA-LAW25] |
| **New Zealand** | Privacy Act 2020 | As soon as practicable (no 72-hour rule) | NZD 10,000 offence fine for failing to notify | [R-NZ-PRIVACY] |
| **Singapore** | PDPA | 3 calendar days after assessing it's notifiable | 10% of Singapore turnover (over SGD 10m), else SGD 1m | [R-SG-PDPA] |
| **India** | DPDP Act 2023 + Rules 2025 | Detailed report within 72 hours (most duties apply from about May 2027) | INR 250 crore | [R-IN-DPDP] |
| **Brazil** | LGPD | 3 business days, to the ANPD and the people affected | 2% of Brazil revenue, max BRL 50m per infraction | [R-BR-LGPD] |
| **Japan** | APPI | Prompt preliminary report, then a final report | JPY 100m corporate fine for breaching regulator orders | [R-JP-APPI] |
| **Nigeria** | NDPA 2023 | 72 hours | Higher of NGN 10m or 2% of gross revenue | [R-NG-NDPA] |
| **Kenya** | Data Protection Act 2019 | 72 hours | KES 5m or 1% of turnover, **whichever is lower** | [R-KE-DPA] |

## 3. Regions in more detail

### European Union: beyond GDPR

GDPR (modules 02 and 10) is the base. Four newer laws reach service providers:

| Law | Who it reaches | What it means for a supplier | Ref |
|---|---|---|---|
| **NIS2 Directive** | Medium-sized and larger entities in listed sectors, **including managed service providers, managed security service providers, cloud and data-centre providers** | If you're in scope: risk measures approved by management (who can be held liable), incident reporting **24h early warning, 72h notification, final report within a month**, national fines with minimums of EUR 10m / 2%. If you're smaller: expect NIS2 supply-chain clauses from clients. Four member states were referred to the Court of Justice for late transposition in July 2026, so check the national law | [R-EU-NIS2] [R-EU-NIS2-STATUS] |
| **DORA** | Banks, insurers, payment and investment firms, crypto providers, and their **ICT third-party providers** | From 17 January 2025, financial clients must put DORA contract terms in place with ICT suppliers: audit and access rights, incident help, exit plans, subcontracting limits. Critical providers are overseen directly | [R-EU-DORA] |
| **Cyber Resilience Act** | Manufacturers of software and connected products sold in the EU | Actively exploited vulnerabilities and severe incidents reported from **11 September 2026** (24h / 72h); full rules from 11 December 2027. Mostly not pure SaaS | [R-EU-CRA] |
| **Data Act** | Cloud and SaaS providers to EU customers (and connected products) | Switching and exit rights in contracts; **no switching charges from 12 January 2027** | [R-EU-DATA-ACT] |

### United Kingdom

- **Law:** UK GDPR and the Data Protection Act 2018, amended by the **Data (Use and Access) Act 2025** (main changes in force since 5 February 2026). The regulator is now the **Information Commission** (formerly the ICO) since 30 September 2026 [R-UK-DUAA].
- **Breaches:** 72 hours to the regulator unless unlikely to risk people; individuals without undue delay if the risk is high.
- **Transfers:** the EU renewed the UK's adequacy decision in December 2025, so EU-UK data flows freely [R-EU-ADEQUACY].
- **Government suppliers:** **Cyber Essentials** (or Cyber Essentials Plus for higher risk) is required for in-scope central government and NHS contracts that handle personal data or official information [R-UK-CE].
- **Coming:** the **Cyber Security and Resilience Bill** will extend the NIS rules to managed service providers; still a Bill on 1 December 2026 [R-UK-CSRB].

### United States

No single privacy law: a patchwork by sector and state [R-US-SECURE].

| Area | Rule | Ref |
|---|---|---|
| Health | **HIPAA**: business associate agreements, Security Rule, 60-day breach notice (modules 07, 10) | [R-HIPAA-404] |
| Non-bank finance | **GLBA Safeguards Rule**: notify the FTC within 30 days of a breach of 500+ consumers | [R-US-GLBA] |
| New York finance | **NY DFS Part 500**: 72 hours for a cybersecurity incident, 24 hours for a ransom payment, annual certification | [R-US-NYDFS] |
| Listed companies | **SEC**: disclose a material incident within 4 business days of deciding it's material | [R-US-SEC] |
| Children | **COPPA** amended rule: compliance from 22 April 2026 (separate consent for third-party sharing, retention limits, biometrics) | [R-US-COPPA] |
| States | About **24 states** have comprehensive privacy laws; **every state** has a breach-notification law. **California** adds rules on automated decision-making (from 1 January 2027), risk assessments and cybersecurity audits | [R-US-STATES] [R-US-CPPA] |

**Federal and state government suppliers:**

| Scheme | For | Status (December 2026) | Ref |
|---|---|---|---|
| **FedRAMP** | Cloud services to US federal agencies | FedRAMP 20x (faster, Classes A-C) and Rev5 both live; Rev5 expected to close to new certifications around mid-2027 | [R-US-FEDRAMP] |
| **NIST SP 800-171** | Contractors holding controlled unclassified information | Rev 3 published; DoD still enforces Rev 2 | [R-US-800-171] |
| **CMMC 2.0** | US defence contractors | Phase 1 self-assessments since 10 November 2025; **Phase 2 third-party certification suspended** in July 2026 pending review | [R-US-CMMC] |
| **GovRAMP** (formerly StateRAMP) | Cloud for state and local government | Active | [R-US-GOVRAMP] |

### Australia

- **Law:** Privacy Act 1988 and the 13 Australian Privacy Principles, regulated by the OAIC. Most businesses with turnover over AUD 3m are covered, plus some smaller ones (health service providers among them).
- **Breaches:** assess a suspected eligible breach within 30 days; if serious harm is likely, notify the OAIC and the people affected as soon as practicable [R-AU-NDB].
- **New since 2024:** a **statutory privacy tort** (from 10 June 2025), and **from 10 December 2026 privacy policies must disclose automated decisions** that significantly affect people [R-AU-POLA]. Ransomware payments must be reported within 72 hours (Cyber Security Act 2024) [R-AU-CYBER-ACT].
- **Penalties:** for serious interference, the greater of AUD 50m, three times the benefit, or 30% of adjusted turnover [R-AU-PENALTIES].
- **Government suppliers:** Commonwealth agencies must reach **Essential Eight Maturity Level Two**; the **ISM** is the control catalogue; cloud services are assessed by **IRAP** assessors; agencies follow the DTA's AI policy (v2.0) [R-AU-GOV].
- **Transfers:** before sending personal information overseas, take reasonable steps to ensure the recipient complies with the APPs; you generally remain accountable.

### Canada

- **PIPEDA** (federal private sector): report breaches with a real risk of significant harm to the Privacy Commissioner and the people affected, and **keep a record of every breach for two years** [R-CA-PIPEDA].
- **Quebec Law 25**: stricter, fully in force since September 2024, including a privacy impact assessment before transferring data outside Quebec; penalties up to CAD 10m or 2% [R-CA-LAW25].
- **Reform:** Bill C-36 (replacing the lapsed C-27) is at second reading; there's no federal AI law [R-CA-C36].
- **Government cloud:** the federal "Protected B, Medium, Medium" profile.

### Other markets in brief

| Country | What to know | Ref |
|---|---|---|
| **New Zealand** | Notify "as soon as practicable"; a **Biometric Processing Privacy Code** applies to biometrics (new processing since November 2025) | [R-NZ-PRIVACY] |
| **Singapore** | Breach notice within **3 calendar days** of assessing it notifiable; transfers need comparable protection | [R-SG-PDPA] |
| **India** | DPDP Rules notified November 2025 with an 18-month rollout: most duties, incl. 72-hour breach reports, from about **May 2027**. Transfers allowed except to restricted countries | [R-IN-DPDP] |
| **Brazil** | **3 business days** to notify the ANPD and the people affected; an AI bill is still in Congress | [R-BR-LGPD] |
| **Japan** | Preliminary and final breach reports to the PPC; a promotion-focused AI Act (2025) with no penalties | [R-JP-APPI] |
| **Nigeria** | 72-hour breach notice to the NDPC | [R-NG-NDPA] |
| **Kenya** | 72-hour breach notice; penalties capped at the **lower** of KES 5m or 1% of turnover | [R-KE-DPA] |

## 4. Working for governments

Governments rarely accept "we're careful": they name a scheme. Know which one a bid needs **before** you bid, because some take months.

| Country | Scheme | When it's needed |
|---|---|---|
| **US (federal)** | FedRAMP (20x or Rev5); NIST SP 800-171; CMMC for defence | Cloud services to agencies; contractors with controlled unclassified information |
| **US (state and local)** | GovRAMP; state-specific requirements | State, local and education cloud |
| **UK** | Cyber Essentials / Cyber Essentials Plus | Central government and NHS contracts in scope of PPN 014 |
| **Australia** | Essential Eight, ISM controls, IRAP assessment | Commonwealth agencies and their cloud providers |
| **Canada** | Protected B (Medium) cloud profile | Federal cloud |
| **EU** | NIS2 national rules; often ISO/IEC 27001 in tenders | Public bodies and essential sectors |
| **Anywhere** | **ISO/IEC 27001** and **SOC 2** (module 10); **CSA STAR** for cloud (Level 1 self-assessment, Level 2 third-party, and STAR for AI) | Widely accepted as supporting evidence; FedRAMP 20x Class A even builds on an existing SOC 2 Type 2 [R-US-FEDRAMP] [R-CSA-STAR] |

## 5. Working for NGOs and international organisations

- **NGOs** are usually ordinary data controllers under the law of where they operate and whose data they hold: often several laws at once (for example GDPR for EU donors, POPIA and Kenya's law for programme participants). Beneficiary data is often sensitive (health, ethnicity, location, refugee status): treat it as **Restricted** (module 03) everywhere.
- **International organisations** (UN agencies, the ICRC) generally have **privileges and immunities** and apply their own data protection rules; whether a given law binds them is a legal question, so don't state it either way. An EU organisation sending data **to** an international organisation still needs a GDPR transfer basis [R-ICRC].
- **The humanitarian standard:** the ICRC's **Handbook on Data Protection in Humanitarian Action** (3rd edition, 2024), covering data protection by design and government access to humanitarian data in public clouds [R-ICRC].
- **Donors** often impose data and security clauses in grant agreements. They vary, and no single primary source sets them: read each agreement and add its duties to your compliance register.
- **Practical baseline for NGO work:** minimise what you collect, never put beneficiary identities into AI tools without an approved use case (the gateway's default), get explicit agreement before moving data across borders, and plan for a breach that could put people physically at risk, not just embarrass them.

## 6. AI rules worldwide (December 2026)

| Jurisdiction | Status | Ref |
|---|---|---|
| **EU** | **AI Act** in force: prohibitions and AI literacy since February 2025, general-purpose AI since August 2025, high-risk rules delayed to December 2027 (stand-alone) and August 2028 (embedded) | [R-EU-AI-ACT] |
| **US (federal)** | No AI statute; Executive Order 14365 (December 2025) targets state AI laws but **doesn't itself preempt** them | [R-US-EO14365] |
| **US (states)** | **Colorado**: the 2024 AI Act was repealed before taking effect; its replacement (SB 26-189) applies from **1 January 2027** to automated decisions in education, employment, housing, finance, insurance, health care and government services. **Texas** TRAIGA in force since 1 January 2026. **California** automated-decision rules from 1 January 2027 | [R-US-COLORADO] [R-US-TEXAS] [R-US-CPPA] |
| **UK** | No AI statute; regulators apply existing law | |
| **Australia** | No AI statute; automated-decision disclosure in privacy policies from 10 December 2026; the government's own AI policy for agencies | [R-AU-POLA] [R-AU-GOV] |
| **Canada** | No federal AI law | [R-CA-C36] |
| **Japan** | AI Promotion Act (2025): no penalties | [R-JP-APPI] |
| **Brazil** | AI bill still in Congress | [R-BR-LGPD] |
| **South Africa** | No AI law; the draft national AI policy was withdrawn in April 2026 | [R-SA-AI-POLICY] |

Everywhere, **existing privacy law already governs AI that uses personal information**: automated-decision rights (POPIA s 71, GDPR Art 22, California, Colorado, Australia), transparency duties, and security.

## 7. A baseline that works in every jurisdiction

You can't track every law for every engagement, so design to the strictest common requirements, then check the specifics:

| Practice | Why it covers you almost everywhere |
|---|---|
| Escalate suspected incidents internally **within 24 hours** | Meets NIS2's 24h early warning and NY DFS's 24h ransom notice; gives time for 72-hour regimes |
| Be ready to notify a regulator **within 72 hours** | GDPR, UK, NIS2 (notification), Nigeria, Kenya, NY DFS; faster than "as soon as practicable" |
| Know your **3-day** jurisdictions | Singapore (calendar days) and Brazil (business days) are tighter than 72 hours in some cases |
| Answer data subject requests within **one month** | GDPR and UK GDPR; inside most other regimes' limits |
| Written contracts with every processor and AI provider | Required by POPIA, GDPR, HIPAA (BAAs), DORA, and expected everywhere |
| Transfer tools for data leaving a country | GDPR SCCs; similar duties in POPIA, Australia, Singapore, Nigeria, NZ |
| Record of processing and AI register | GDPR Art 30, POPIA, PIPEDA breach records, California assessments |
| A human in the loop for decisions about people | POPIA s 71, GDPR Art 22, Colorado, California, Australia's new disclosure |
| ISO/IEC 27001 controls as the security backbone | Accepted or mapped by nearly every scheme in this module |

## 8. Commonly misstated (corrected)

| Often said | Correct (December 2026) |
|---|---|
| "Colorado's AI Act takes effect in 2026" | It was repealed before taking effect; the replacement applies from 1 January 2027 [R-US-COLORADO] |
| "CMMC third-party certification is required from November 2026" | Phase 2 was suspended in July 2026; self-assessments still apply [R-US-CMMC] |
| "New Zealand has a 72-hour breach rule" | "As soon as practicable" [R-NZ-PRIVACY] |
| "Kenya fines are 5m shillings or 1%, whichever is higher" | Whichever is **lower** [R-KE-DPA] |
| "NIS2 fines are capped at EUR 10m / 2%" | Those are minimum maximums each country must set [R-EU-NIS2] |
| "The SEC gives four days from the breach" | Four business days from deciding it's material [R-US-SEC] |
| "India's breach rules are in force" | Most apply from about May 2027 [R-IN-DPDP] |
| "The ICO" (after 30 September 2026) | The Information Commission [R-UK-DUAA] |
| "The UK Cyber Security and Resilience Act" | Still a Bill on 1 December 2026 [R-UK-CSRB] |
| "FedRAMP Rev5 is over" | Still live alongside 20x [R-US-FEDRAMP] |

## Check yourself

1. A Kenyan NGO asks you to build an AI chatbot for programme participants, funded by an EU donor. Which laws and documents do you check first?
2. A US state government wants your SaaS. Which scheme do you ask about?
3. An Australian client's privacy policy hasn't changed since 2023, and they use AI to approve loans. What changed on 10 December 2026?
4. A data breach affects customers in Singapore, Brazil and the EU. Which deadline is tightest?

*Answers: (1) Kenya's Data Protection Act (72-hour breach notice, transfer rules), the donor's grant agreement data clauses, GDPR if the donor shares EU personal data, and the module 06 PIIA; treat participant data as Restricted. (2) GovRAMP (formerly StateRAMP), plus any state-specific requirements. (3) Privacy policies must now disclose automated decisions that significantly affect people, and the kinds of personal information used. (4) Brazil (3 business days, to the regulator and the people affected) or Singapore (3 calendar days after assessing it notifiable) can be tighter than the EU's 72 hours: start all three clocks at once.*

<!-- references:start (generated by scripts/build_docs.py) -->

## References

| Key | Source | Confidence |
|---|---|---|
| R-POPIA-22 | [POPIA s 22: notification of security compromises](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-POPIA-107 | [POPIA ss 107 and 109: penalties (up to 10 years for some offences) and administrative fines (up to R10 million)](https://www.gov.za/sites/default/files/gcis_document/201409/3706726-11act4of2013protectionofpersonalinforcorrect.pdf) | high |
| R-GDPR-33 | [GDPR Art 33: breach notification to the supervisory authority, without undue delay and where feasible within 72 hours](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-GDPR-83 | [GDPR Art 83: fines up to EUR 10m/2% or EUR 20m/4% of worldwide turnover](https://eur-lex.europa.eu/eli/reg/2016/679/oj) | high |
| R-UK-FINES | [UK Data Protection Act 2018 s 157: fines up to GBP 17.5m or 4% of worldwide turnover](https://www.legislation.gov.uk/ukpga/2018/12/section/157) | high |
| R-UK-DUAA | [UK Data (Use and Access) Act 2025: main data protection changes commenced 5 Feb 2026; the ICO became the Information Commission on 30 Sep 2026](https://www.gov.uk/guidance/data-use-and-access-act-2025-plans-for-commencement) | high |
| R-US-SECURE | [No US federal comprehensive privacy law; SECURE Data Act (H.R. 8413) referred to committee](https://api.congress.gov/v3/bill/119/hr/8413) | high |
| R-US-STATES | [About 24 US states have comprehensive consumer privacy laws by late 2026 (count varies 20-24 by definition); all states have breach notification laws](https://www.multistate.us/insider/2026/10/28/twenty-four-states-now-have-comprehensive-consumer-privacy-laws) | medium |
| R-AU-NDB | [OAIC Notifiable Data Breaches scheme: assess within 30 days; notify 'as soon as practicable' when serious harm is likely (OAIC site not readable automatically)](https://www.oaic.gov.au/) | medium |
| R-AU-PENALTIES | [Australia Privacy Act s 13G: serious interference, body corporate: greater of AUD 50m, 3x the benefit, or 30% of adjusted turnover](https://www.legislation.gov.au/C2022A00083/asmade/2022-12-12/text/original/pdf) | high |
| R-CA-PIPEDA | [Canada PIPEDA: report breaches with a real risk of significant harm to the OPC and individuals; keep records of all breaches for 2 years](https://www.priv.gc.ca/en/privacy-topics/business-privacy/breaches-and-safeguards/privacy-breaches-at-your-business/gd_pb_201810/) | high |
| R-CA-LAW25 | [Quebec Law 25: phased 2022-2024; administrative penalties up to CAD 10m or 2% of worldwide turnover](https://www.cai.gouv.qc.ca/protection-renseignements-personnels/sujets-et-domaines-dinteret/principaux-changements-loi-25) | high |
| R-NZ-PRIVACY | [New Zealand Privacy Act 2020: notify 'as soon as practicable' (no 72-hour rule); Biometric Processing Privacy Code 2025](https://www.privacy.org.nz/) | medium |
| R-SG-PDPA | [Singapore PDPA: notify the PDPC within 3 calendar days of assessing a breach notifiable; fines up to 10% of Singapore turnover](https://sso.agc.gov.sg/Act/PDPA2012) | high |
| R-IN-DPDP | [India DPDP Act 2023 and DPDP Rules 2025 (notified Nov 2025, 18-month rollout to about May 2027); penalties up to INR 250 crore](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf) | high |
| R-BR-LGPD | [Brazil LGPD (Law 13,709/2018): fines up to 2% of Brazil revenue, capped at BRL 50m per infraction; ANPD Res. 15/2024: notify within 3 business days](https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis) | high |
| R-JP-APPI | [Japan APPI: report harmful leaks to the PPC and notify people; corporate fines up to JPY 100m for breaching PPC orders](https://www.ppc.go.jp/files/pdf/APPI_english.pdf) | high |
| R-NG-NDPA | [Nigeria Data Protection Act 2023: notify the NDPC within 72 hours; fines up to the higher of NGN 10m or 2% of gross revenue (secondary source)](https://ndpc.gov.ng/) | medium |
| R-KE-DPA | [Kenya Data Protection Act 2019: notify the Data Commissioner within 72 hours (s 43); penalties up to KES 5m or 1% of turnover, whichever is lower (s 63)](https://www.odpc.go.ke/wp-content/uploads/2024/02/TheDataProtectionAct__No24of2019.pdf) | high |
| R-EU-NIS2 | [NIS2 Directive (EU) 2022/2555: scope incl. managed (security) service providers and cloud; incident reporting 24h / 72h / 1 month; management liability (Art 20); minimum-maximum fines EUR 10m/2% and EUR 7m/1.4%](https://publications.europa.eu/resource/celex/32022L2555) | high |
| R-EU-NIS2-STATUS | [European Commission refers Ireland, Spain, France and the Netherlands to the Court of Justice for not transposing NIS2 (8 July 2026)](https://digital-strategy.ec.europa.eu/en/news/commission-refers-ireland-spain-france-and-netherlands-court-justice-failing-transpose-rules) | high |
| R-EU-DORA | [DORA Regulation (EU) 2022/2554: applies from 17 Jan 2025 to financial entities; Art 30 contract terms for ICT third-party providers; oversight of critical providers](https://publications.europa.eu/resource/celex/32022R2554) | high |
| R-EU-CRA | [Cyber Resilience Act (EU) 2024/2847: vulnerability and incident reporting from 11 Sep 2026; full application 11 Dec 2027; fines up to EUR 15m/2.5%](https://publications.europa.eu/resource/celex/32024R2847) | high |
| R-EU-DATA-ACT | [EU Data Act (EU) 2023/2854: applies from 12 Sep 2025; cloud switching and exit rights; no switching charges from 12 Jan 2027](https://publications.europa.eu/resource/celex/32023R2854) | high |
| R-EU-ADEQUACY | [European Commission adequacy decisions (list incl. UK, Japan, Brazil, Canada, Korea; not South Africa)](https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en) | high |
| R-UK-CE | [UK PPN 014: Cyber Essentials required for in-scope central government and NHS contracts (procurements from 24 Feb 2025)](https://www.gov.uk/government/publications/ppn-014-cyber-essentials-scheme/ppn-014-cyber-essentials-scheme-html) | high |
| R-UK-CSRB | [UK Cyber Security and Resilience Bill: still a Bill on 1 Dec 2026 (Lords consideration of Commons amendments)](https://bills-api.parliament.uk/api/v1/Bills/4035) | high |
| R-HIPAA-404 | [45 CFR 164.404: notice to individuals, without unreasonable delay and within 60 calendar days of discovery](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164) | high |
| R-US-GLBA | [FTC GLBA Safeguards Rule: notify the FTC within 30 days of a breach affecting 500+ consumers (from 13 May 2024)](https://www.ftc.gov/news-events/news/press-releases/2023/10/ftc-amends-safeguards-rule-require-non-banking-financial-institutions-report-data-security-breaches) | high |
| R-US-NYDFS | [NY DFS 23 NYCRR Part 500: notify within 72 hours of a cybersecurity incident, 24 hours of an extortion payment; annual filing by 15 April](https://www.dfs.ny.gov/cybersecurity/submissions) | high |
| R-US-SEC | [SEC Form 8-K Item 1.05: disclose a material cybersecurity incident within four business days of determining materiality](https://www.sec.gov/newsroom/press-releases/2023-139) | high |
| R-US-COPPA | [FTC amended COPPA Rule (published 22 Apr 2025; compliance date 22 Apr 2026)](https://www.federalregister.gov/d/2025-05904) | high |
| R-US-CPPA | [California CPPA regulations: automated decision-making technology from 1 Jan 2027; risk assessments; cybersecurity audit certifications from 2028-2030](https://cppa.ca.gov/regulations/ccpa_updates.html) | high |
| R-US-FEDRAMP | [FedRAMP 20x (Classes A-C available) alongside Rev5, which remains live in Dec 2026](https://www.fedramp.gov/20x/) | high |
| R-US-800-171 | [NIST SP 800-171 Rev 3 (May 2024) for controlled unclassified information; DoD still enforces Rev 2](https://csrc.nist.gov/pubs/sp/800/171/r3/final) | high |
| R-US-CMMC | [CMMC 2.0 DFARS rule effective 10 Nov 2025 (Phase 1 self-assessments); Phase 2 third-party certification suspended 13 July 2026 (law-firm reports; DoD sites not readable)](https://www.federalregister.gov/d/2025-17359) | medium |
| R-US-GOVRAMP | [GovRAMP (formerly StateRAMP): security verification for state and local government cloud](https://govramp.org/) | high |
| R-AU-POLA | [Australia Privacy and Other Legislation Amendment Act 2024: statutory privacy tort from 10 June 2025; automated-decision transparency in privacy policies from 10 Dec 2026](https://www.legislation.gov.au/C2024A00128/asmade/2024-12-10/text/original/pdf) | high |
| R-AU-CYBER-ACT | [Australia Cyber Security Act 2024: report ransomware payments within 72 hours (from 30 May 2025)](https://www.legislation.gov.au/C2024A00098/asmade/2024-11-29/text/original/pdf) | high |
| R-AU-GOV | [Australian Government security: Essential Eight (Maturity Level Two for Commonwealth entities under the PSPF), the ISM, and IRAP assessments for government cloud; DTA AI policy v2.0 from 15 Dec 2025](https://www.cyber.gov.au/) | medium |
| R-CA-C36 | [Canada Bill C-36 (successor to C-27): at second reading, not law](https://www.parl.ca/legisinfo/en/bill/45-1/c-36) | high |
| R-CSA-STAR | [CSA STAR: Level 1 self-assessment, Level 2 third-party (ISO 27001, SOC 2 or C-STAR); STAR for AI](https://cloudsecurityalliance.org/star) | high |
| R-ICRC | [ICRC Handbook on Data Protection in Humanitarian Action (3rd edition, 2024); international organisations' privileges and immunities and GDPR transfers](https://www.icrc.org/) | medium |
| R-EU-AI-ACT | [EU AI Act, Regulation (EU) 2024/1689: prohibitions and AI literacy from 2 Feb 2025; GPAI from 2 Aug 2025; general application 2 Aug 2026; high-risk delayed by the AI Omnibus to 2 Dec 2027 (stand-alone) and 2 Aug 2028 (embedded); applies to non-EU providers and deployers whose output is used in the EU (Art 2)](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai) | high |
| R-US-EO14365 | [US Executive Order 14365 (11 Dec 2025) on state AI laws: directs federal action but does not itself preempt state law](https://www.whitehouse.gov/presidential-actions/2025/12/eliminating-state-law-obstruction-of-national-artificial-intelligence-policy/) | high |
| R-US-COLORADO | [Colorado SB 26-189 (automated decision-making technology), replacing the never-in-force SB 24-205; duties from 1 Jan 2027](https://leg.colorado.gov/bills/sb26-189) | high |
| R-US-TEXAS | [Texas Responsible AI Governance Act (HB 149), effective 1 Jan 2026](https://capitol.texas.gov/BillLookup/History.aspx?LegSess=89R&Bill=HB149) | high |
| R-SA-AI-POLICY | [South Africa has no AI-specific law; the Draft National AI Policy (March 2026) was withdrawn on 26 April 2026](https://www.sanews.gov.za/south-africa/minister-announces-withdrawal-draft-ai-policy) | high |

Full list, with how each source was checked: Annexure B.

<!-- references:end -->
