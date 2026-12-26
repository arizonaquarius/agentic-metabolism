# Agentic Metabolism

**How could one person use frontier AI, familiar tools and equipment they already own to serve themselves, their family and their community?**

Consider a family trying to recover a collection of recordings. A model might help a relative work out why some files went missing and write a tool to check future copies. A year later, can someone else in the family find the instructions, restore a recording and play it? Could another household use the same tool with its own files?

Agentic Metabolism (AM) is a noncommercial personal research project. It began with a study of conversation histories and a question about memory. Could a person return to an unfinished investigation and recover the reasons behind an earlier choice? That question now extends to the tools, knowledge and time a person can put at the disposal of others.

## Why build it?

A model can help solve a problem in an afternoon. Whether the result stays useful depends on what the person can keep, understand, run and adapt. A recurring task also costs time, electricity, connectivity and attention. Sometimes the best improvement is a check that runs quietly and gives someone an evening back.

That evening might go toward learning a trade skill, making music or following a question for the pleasure of finding out. A working example built with fictional material could help another learner while the original records stay private.

Three questions guide the work.

- **Can I pick it up again?** Keep original observations, interpretations and corrections distinct so a later reader can reconstruct what was known at the time.
- **Can I do it again?** Turn repeated work into tools that still run when the original assistant is unavailable. Check the result independently.
- **Who decides?** Keep the person’s purpose, the actions they authorized and the effects someone observed separate. An unfinished objective can survive for years while permission to act expires.

The name *Metabolism* refers to the way experience changes practice. A failed restore can become a better check. The record of the failure can help the next person understand why the check exists.

The longer-term aim is a personal cognitive interface for examining evidence, revisiting decisions and trying different tools or models. This repository publishes the research account. A public assistant, production security platform and unrestricted autonomous operation are outside its scope.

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

- Could another person use a method with their own material, without access to the original author’s account?
- Does a new tool leave more time for learning and creative work once its upkeep is counted?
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
