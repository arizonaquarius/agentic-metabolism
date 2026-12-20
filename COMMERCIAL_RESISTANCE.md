<a name="commercial-resistance"></a>

# Commercial Encounters

**A living record of encounters between independent personal computation and commercial infrastructure.**

Agentic Metabolism (AM) is a noncommercial personal research project. Its steward seeks to preserve experience, develop dependable tools, and make personally held information useful across time, models and services. Much of that work relies on infrastructure provided by commercial organizations.

Commercial interests are legitimate. For each encounter, AM asks what the provider told the consumer, what its systems and staff did, which rights and obligations applied, and what the person could actually do. Could the consumer see the competing interests when making a choice?

Originally titled *Commercial Resistance*, this record uses *Encounters* because cooperation, restrictions and corrections to AM’s own readings all belong here. The original filename and AM-CR identifiers keep earlier citations usable.

## Encounter register

| ID | Period | Encounter | Status |
| --- | --- | --- | --- |
| AM-CR-001 | November 2026 | Personal financial-record acquisition | Access restriction observed; alternate workflow reportedly succeeded |
| AM-CR-002 | November 2026 | Google Workspace AI Tools Addendum | Published policy; applicability unresolved |
| AM-CR-003 | November 2026 | Independent cross-account phishing analysis | Successful investigation; future retention question unresolved |
| AM-CR-008 | December 6, 2026 account | Choosing a maintenance tool | Subscription allowed to lapse, replacement preferred |
| AM-CR-009 | December 8, 2026 account | Reading selected app records | Broader privileges investigated, purchase criteria changed |
| AM-CR-011 | December 17, 2026 account | Correcting a sent message | Editing control could not be found, cause and duration unresolved |

### AM-CR-001 — Acquiring personal financial records

**Objective.** Acquire existing financial records for independent reconciliation and preservation. The intended workflow was read-only, personally authorized, and did not involve automated trading or financial transactions.

**Encounter.** An attempted cloud-browser sign-in to Charles Schwab encountered an access restriction. The assisting AI subsequently extended its interpretation of the restriction to a proposed local-browser workflow that had not been tested. The steward challenged that generalization.

**Outcome.** The steward subsequently reported successful read-only snapshots using a manually authenticated browser session on personally operated hardware. This does not establish that Schwab approved the workflow, nor that the provider's terms permit every form of automation.

**Why it matters.** A restriction imposed in one environment may propagate into other environments through an agent's interpretation, even when the provider has not explicitly applied the restriction there. Agent judgment is itself part of the access boundary and must remain open to correction.

**Evidence and limits.** This is a public summary of private contemporaneous project discussions and steward-reported outcomes. Original correspondence, browser artifacts and financial records are not published. The applicable agreement version, precise scope of the restriction and provider authorization remain to be reconciled. No contractual violation or provider motive is established here.

### AM-CR-002 — Restrictions on agentic access and derived information

**Objective.** Use personally authorized tools and replaceable inference providers to reason over personal information and maintain useful context across time.

**Encounter.** Google's [Workspace AI Tools Addendum](https://workspace.google.com/terms/ai-tools/), marked last modified November 24, 2026, specifies a Google MCP requirement for covered AI-driven access. It also addresses purpose limitation, retention and product development. Its definition of Google Technical Information includes certain derived findings and indexes, but expressly excludes user data. Section 2(b) sets a 30-day retention limit for that defined technical-information category; §2(d) addresses retention following disconnection or revocation; §2(g) restricts use of covered information to develop similar services. Section 3 describes possible access restrictions. Section 4 identifies third-party tool risks including unauthorized access, model training and credential compromise.

**Why it matters.** A personal research system may accumulate useful knowledge without being a commercial software business. Ambiguity about the treatment of locally produced findings and noncommercial tools can make it difficult to determine whether durable independent context is permitted.

**Status.** The policy text is publicly inspectable. Its application to AM's specific personal-account workflows, independently exported information, and particular derived findings has not been established. No enforcement against AM was observed in this encounter. Security and privacy rationales deserve consideration; commercial incentives are a subject for inquiry, not an established explanation for the policy.

**Source.** Google, [Workspace AI Tools Addendum](https://workspace.google.com/terms/ai-tools/), reviewed November 30, 2026. The linked page may change. A dated source capture remains an evidence-preservation task.

### AM-CR-003 — Independent security analysis across accounts

**Objective.** Investigate recurring suspicious correspondence across two personal mailboxes using an independently directed AI assistant.

**Observation.** The November 30 investigation examined a bounded sample of quarantined mail, comparing summaries, original headers and message content without navigating to suspicious destinations. It found recurring identifiers and shared template characteristics across apparently separate scam messages. One suspicious form notification had valid email authentication from the legitimate form-notification service. The mail provider had successfully quarantined it. The investigation also identified potentially important non-scam correspondence in quarantine.

**Why it matters.** Authentication, content legitimacy and the recipient's interests are different properties. Provider-operated filtering can be valuable while independently directed correlation adds complementary security and context. A longitudinal, privacy-conscious record of suspicious activity is a proposed application of AM's preservation methods.

**Status.** The investigation succeeded. A persistent threat observatory has not been implemented. Whether particular API-derived findings can be retained under the applicable policies remains unresolved; this is not evidence that Google blocked the investigation or that the proposed register is necessarily prohibited.

**Evidence and limits.** Public summary of a private, contemporaneous investigation, not an independently reproducible security audit. Account identifiers, tracking values, raw MIME, live suspicious URLs and private correspondence are intentionally omitted. The precise attack mechanisms and operator identities were not established. The sample does not establish account compromise or individualized targeting.

### AM-CR-008 — Choosing a maintenance tool

**Objective.** Inspect what a maintenance tool would do and direct the work personally.

**Encounter and outcome.** On December 6, 2026, the Steward reported letting a CCleaner subscription lapse after the change in direction with version 7. The Steward preferred FluentCleaner for inspecting and directing maintenance. December 6 dates the account. The lapse date is unknown.

**Evidence and limits.** The [Winapp2 maintainers](https://github.com/MoscaDotTo/Winapp2/blob/f967330a5cf0e701954fb51726e85722d0d36487/README.md#ccleaner-7) describe a change in how CCleaner 7 loads standalone rules and a later community adaptation. [FluentCleaner's documentation](https://github.com/builtbybel/FluentCleaner/blob/f73c89a05df3d604d517bc93649e15cd3a37d639/README.md) describes support for Winapp2 rules. The Steward's preference does not establish which rules work in each version or whether the tools produce equivalent results.

**Design question.** Can AM preserve a maintenance procedure in a form the person can inspect, change and check against the same expected results when replacing the tool?

### AM-CR-009 — Reading selected app records

**Objective.** Read selected app records on a Samsung phone without changing them.

**Encounter and outcome.** On December 8, 2026, the Steward reported difficulty inspecting the records. The experience led the Steward to investigate broader privileges and change the criteria for a future phone purchase. The Steward reported neither a device modification nor a purchase.

**Evidence and limits.** [Android's application sandbox documentation](https://source.android.com/docs/security/app-sandbox) explains how isolation protects apps and their data from unauthorized access by other apps. The cause of the difficulty in this instance remains unverified.

**Design question.** Could a narrowly scoped, read-only export or permission give the person the records needed for AM while reducing pressure to seek wider access?

<a name="am-cr-011"></a>

### AM-CR-011 — Correcting a sent message

**Objective.** Correct a message already sent in a ChatGPT conversation.

**Encounter and outcome.** On December 17, 2026, the Steward reported being unable to find the editing control for a sent message. That interrupted a familiar way of correcting a conversation.

**Evidence and limits.** [OpenAI Support replies on December 16 and 17](https://community.openai.com/t/bug-edit-button-no-longer-appears-for-sent-messages-in-new-chats-on-chatgpt-web/1431501?page=2) acknowledge reports and describe differing experiences. The cause and duration of the Steward's difficulty remain open. [OpenAI's export documentation](https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data) distinguishes the viewer from the underlying data files. Neither the missing control nor a change in the viewer demonstrates loss of conversation history.

**Design question.** Can AM trace a correction and the branches that followed it across exports, even when the interface changes? The proposed [conversation export coverage test](DIRECTION.md#conversation-export-coverage) starts with the underlying records.

## Method and publication boundary

- Give each encounter a stable ID and date. Record the objective, access method, practical result and limits. Apply the same standard to a restriction, a cooperative resolution or an improvement. For example, record what a better export, documented API, locally operated tool, clearer privacy control or change in law lets a person do.
- Attribute each claim. Identify direct observations and steward reports separately. Link to the provider’s own disclosure and give its stated justification fairly. Record independent evidence for that explanation, competing evidence and any gaps. Label legal readings as interpretations and possible commercial incentives as hypotheses.
- Cite dated primary sources directly. For agreements, identify the product, version or revision date, effective date, retrieval date and relevant sections. Mark unavailable details as unknown. Where permitted, keep dated PDFs, screenshots, correspondence and notes of technical observations in authorized private custody.
- Append dated corrections and counterevidence under the same ID. Retain the earlier reading and policy version so a reader can tell whether the terms, the access method or AM’s understanding changed.
- Write a separate, concise public account and identify what its evidence supports. Omit identifying combinations of details, raw artifacts, private links and active malicious destinations. Respect technical and contractual controls when gathering evidence. Review the complete public account against the [publication boundary](AGENTS.md#publication-boundary).

## Continuing research questions

These questions guide future case selection. The register is selective and supports conclusions only about the circumstances documented.

| Subject | Question to investigate across encounters |
| --- | --- |
| Data portability | Can a person obtain complete, usable, machine-readable records of their activity directly? Which records or formats require a designated intermediary? |
| Purpose transparency | When accepting terms or granting a permission, can a person distinguish security and authentication from analytics, personalization, advertising and behavioral tracking? |
| Independent computation | How do terms for third-party tools, local processing and derived findings affect what a person can learn from data they legitimately acquired? |
| Choice and interoperability | What differences in coverage, cost or functionality do approved intermediaries and independent noncommercial tools experience? |
| Continuity | When an account, subscription or integration ends, which records remain accessible and what may the person keep or use of local copies and derived knowledge? |
| Security and proportionality | Which documented risks does a restriction address? Could a narrower permission or read-only export offer comparable protection? |
| Practical exercise of rights | How much time, paperwork or reliance on another provider does it take to exercise a right in practice? |

Autonomy does not require automation. When an integration ends, a manual download, a formal records request or, where applicable, escalation to a regulator may preserve access. Record what each route actually yields and the effort it takes.

## U.S. legal research references

Primary sources reviewed November 30, 2026. Before applying one to an encounter, check the jurisdiction, product, account, relevant dates, exceptions and later orders or amendments.

- **Financial data access.** Congress enacted Dodd-Frank §1033 on July 21, 2010. Subsections (a)–(c) address electronic access on request, subject to Bureau rules and statutory exceptions. Section 1033 itself imposes no duty to keep records. The CFPB’s November 18, 2024 final rule specified January 17, 2025 as its effective date and a separate schedule for compliance. [12 U.S.C. §5533](https://www.govinfo.gov/content/pkg/USCODE-2024-title12/html/USCODE-2024-title12-chap53-subchapV-partC-sec5533.htm) · [89 FR 90838, dates and §1033.121](https://www.govinfo.gov/content/pkg/FR-2024-11-18/pdf/2024-25079.pdf)
- **Litigation.** In *Forcht Bank v. CFPB*, the district court’s October 29, 2025 order stayed the rule and barred CFPB enforcement pending reconsideration. On March 30, 2026 the Sixth Circuit paused briefing in the pending appeals. Check subsequent orders before relying on a compliance date. [District court order, pp. 17–18](https://www.govinfo.gov/content/pkg/USCOURTS-kyed-5_24-cv-00304/pdf/USCOURTS-kyed-5_24-cv-00304-1.pdf) · [Sixth Circuit order, Nos. 25-6164 and 26-5005](https://www.troutman.com/wp-content/uploads/2026/04/Forcht-v.-CFPB-March-30327466103.1.pdf)
- **Reconsideration.** The CFPB sought comment on representation, fees, security and privacy in August 2025. The revision received for regulatory review on August 4, 2026 was at the proposed-rule stage. [CFPB advance notice](https://www.consumerfinance.gov/rules-policy/rules-under-development/personal-financial-data-rights-reconsideration/) · [OIRA review, RIN 3170-AB39](https://www.reginfo.gov/public/do/eoDetails?rrid=1495765)
- **Account statements.** Regulation E §1005.9(b) governs periodic statements for covered electronic fund transfer accounts, with exceptions in (c). FINRA Rule 2231(a)–(b) separately addresses quarterly statements for qualifying brokerage accounts. These provisions concern statement delivery. Access by a particular software tool requires its own authority. [Regulation E, April 19, 2023 version](https://www.consumerfinance.gov/rules-policy/regulations/1005/2023-04-19/9/) · [FINRA Rule 2231](https://www.finra.org/rules-guidance/rulebooks/finra-rules/2231) · [FINRA Notice 23-02, amendments effective January 1, 2024](https://www.finra.org/sites/default/files/2023-01/Regulatory-Notice-23-02.pdf)
- **Privacy choices.** Section IV of the FTC’s September 2022 staff report examines how interface design can obscure privacy choices. It offers nonbinding research for examining a consent screen. [FTC, *Bringing Dark Patterns to Light*](https://www.ftc.gov/reports/bringing-dark-patterns-light)

[Return to the project overview](README.md) · [Research direction](DIRECTION.md) · [Demonstrated status](STATUS.md)
