# Commercial Resistance

**A living record of encounters between independent personal computation and commercial infrastructure.**

Agentic Metabolism (AM) is a noncommercial personal research project. Its steward seeks to preserve experience, develop dependable tools, and make personally held information useful across time, models and services. Much of that work relies on infrastructure provided by commercial organizations.

This page documents what happens when those objectives encounter existing product boundaries, contractual restrictions, technical controls and institutional assumptions. Commercial resistance describes friction experienced by the steward; it does not establish an unlawful practice, hostile intent or even that a restriction is unjustified. Cooperative resolutions and our own errors belong in the record too.

The question is not whether commercial services should exist, or whether they should impose no restrictions. It is how much independently directed computation a person can undertake while remaining a customer of those services.

## Encounter register

| ID | Period | Encounter | Status |
| --- | --- | --- | --- |
| AM-CR-001 | November 2026 | Personal financial-record acquisition | Access restriction observed; alternate workflow reportedly succeeded |
| AM-CR-002 | November 2026 | Google Workspace AI Tools Addendum | Published policy; applicability unresolved |
| AM-CR-003 | November 2026 | Independent cross-account phishing analysis | Successful investigation; future retention question unresolved |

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

## Method and publication boundary

- Assign stable encounter IDs. Distinguish observed events, steward reports, published policy, interpretation and open questions.
- Identify the original objective and the practical effect of a restriction. Record the provider's stated rationale and viable competing explanations.
- Preserve corrections and cooperative outcomes, including cases where a model or steward misunderstood a boundary. Do not silently replace the historical account.
- Keep original evidence and sensitive operational detail in authorized private custody where permitted. Public entries are separately authored summaries, not mirrors of private artifacts. Omit personal identifiers, account-specific data, secrets, private links and active malicious destinations. Public evidence gaps must remain visible.
- Treat policy applicability, contractual authorization and provider motive as distinct questions. Do not attempt to evade technical or contractual controls to generate evidence.

This is a selective research record, not a complaint database, a representative survey of providers, legal advice, or evidence of a general anticompetitive practice. Its purpose is to make real encounters legible enough to learn from, compare and revisit. A future correction is a useful result, not a failure of the project.

[Return to the project overview](README.md) · [Research direction](DIRECTION.md) · [Demonstrated status](STATUS.md)
