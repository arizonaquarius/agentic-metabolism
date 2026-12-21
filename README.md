# Agentic Metabolism

**Research into durable personal context, independent operational tools, and bounded agency.**

When a subscription comes up for renewal, can you recover the reasons you decided to keep it last year? The answer may be scattered across conversations and documents. A summary of the decision may leave out the problem you were trying to solve or the alternative you meant to try.

Agentic Metabolism (AM) is an experimental personal institution that grew in part from a study of personal conversation histories. Its aim is to preserve the reasoning behind decisions, turn recurring work into tools a person can use without a model, and give that person an independent way to check the results.

Three complementary concerns shape the research.

- **Information continuity.** Where did a claim originate? Was it observed, inferred, disputed, or corrected? Can we reconstruct what was understood *at the time*, before later evidence arrived?
- **Operational competence.** What can dependable, independently usable tools collect, transform, verify, maintain or recover without needing a reasoning model?
- **Governed action.** What does the person want? What may a model propose? What was authorized, within which limits, and what independent evidence tells us what actually happened?

A newer AI summary should not quietly replace original evidence. A persistent reminder should not become standing permission to act. A model reporting success is not the same thing as observing an effect.

AM is a **non-commercial personal research and development project**. Small working components coexist with unfinished integration and architectural experiments. It is not a publicly available personal assistant, a production security platform, or an unrestricted autonomous system.

## Why build it?

The longer-term ambition is a **personal cognitive interface** where a person can revisit observations, inspect changes of mind, recover unfinished objectives, test competing interpretations and enlist replaceable models and tools. The original evidence remains available for challenge and correction. The person remains responsible for intent and consequential authorization.

Consider a recurring check on a collection of files. Keep the reason for selecting them and an inventory of what belongs in the collection. Use a tool to compare a copy against that inventory. Then try restoring the material and using it. A matching copy answers only the first question about recovery.

“Metabolism” is a metaphor for how experience feeds back into practice. A failed restore might change the procedure, prompt a better check or reopen the original decision. The record should preserve the failure and the person's reasons for changing course.

## Architectural separation

Four logical responsibilities support this practice.

| Component | Intended responsibility |
| --- | --- |
| **Core** (`am-core`) | Bring the original objective, relevant evidence, earlier decisions and corrections back into view for the task at hand. |
| **Utilities** (`am-utilities`) | Give a person or an authorized agent repeatable tools for work such as inventory and comparison, usable without Core or a reasoning model. |
| **Phygitals** (`am-phygitals`) | Preserve originals and their provenance, record what was accepted into custody and test what can be recovered. |
| **Glass** (`am-glass`) | Let a person inspect the evidence, see what changed and decide what still needs attention. |

The architecture also distinguishes information, proposals, authority, execution, and observation. These are boundaries across components, rather than additional mandatory services.

| Responsibility | Boundary |
| --- | --- |
| **Information plane** | Preserve evidence, attributed interpretation, corrections, and historical context. Information grants no execution rights. |
| **Proposal layer** | Models suggest actions and explain uncertainty. A proposal is not permission. |
| **Scoped authority** | A human or explicitly authorized principal decides which actions, lifetimes, and resources are allowed. |
| **Execution** | Work is constrained by reviewed interfaces and runtime boundaries, not assumed model obedience. |
| **Independent observation** | Record outcomes, resource use, failures, and uncertainty without treating an agent's self-report as proof. |

This conceptual map leaves room to combine responsibilities in different ways. Only parts of it have been implemented.

## Evidence-backed progress

As of **December 20, 2026**, the latest promoted private checkpoint remains **v0.5.0**. It lets a reader reconstruct what a fixed set of sources supported before a later correction.

Since then, the project has recorded separate restores of selected material and tested whether a reader could keep using Glass through a change of release. A later review of December 6 records showed that an authorized client could read the same accepted private edition of Bank of Me, AM's financial reading project, when a release was activated, rolled back to the previous release and activated again.

The project also studied how a person reviews proposed annotations. Given a fixed response and three fictional documents, the Steward revised and kept one source-linked relationship and declined three standalone annotations. The exercise used no model and did not test reasoning quality.

Through human coordination, two development environments contributed separately checked tools. Both ran local development checks without model inference. Two cases show why the choice of check matters. Diagnostic reports kept arriving while functional service checks failed. In a fictional replay, balances matched while an unresolved item disappeared from review.

Wider recovery, review completeness and the limits of delegated action remain open. Hostile workload admission remains closed, and an earlier regression discrepancy is unexplained.

## Questions worth testing

- Can past decisions be reconstructed without importing facts learned later?
- When a synthesized memory conflicts with original evidence, what should survive and how should the disagreement be represented?
- Does carefully selected, source-linked context improve subsequent model reasoning?
- How can an objective remain available for years without becoming indefinite authority?
- What would count as independent evidence that an external action occurred, failed, or remains uncertain?

[Evidence and limits](STATUS.md) · [Proposed tests](DIRECTION.md#tests-from-ordinary-use) · [Commercial encounter register](COMMERCIAL_RESISTANCE.md#encounter-register)

## Defensive research and publication boundary

Security properties are hypotheses until tested against specific invariants. Adversarial validation is limited to owned or expressly authorized test environments. Untrusted workloads are research specimens, not the intended ordinary operation of an assistant.

This public repository is a **separately authored description**, not a mirror of the private codebase. Detailed implementation, test evidence, machine configuration, credentials, and personal material remain private. The internal results described here cannot be reproduced from the public repository alone.

[AGENTS.md](AGENTS.md) describes proposal branches, privacy review and the small disclosure check.

**Documentation license:** The original text in this public README, [DIRECTION.md](DIRECTION.md), [STATUS.md](STATUS.md), [COMMERCIAL_RESISTANCE.md](COMMERCIAL_RESISTANCE.md), and [AGENTS.md](AGENTS.md) is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE-DOCS.md). Reuse and adaptation are welcome with appropriate attribution. The grant covers the specified public documentation, not implementation code, private research artifacts, or third-party material.

**Software license:** Not yet selected. A future public software release may be open-source under a separately chosen software license.
