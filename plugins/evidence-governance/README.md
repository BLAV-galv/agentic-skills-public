# Evidence & Governance

## Why these skills exist

**AI drifts, inflates and forgets. These skills keep it grounded and keep a person in charge.**

Each one came from a barrier I hit while getting real work done across different AI models.

In long chats, models brought back bogus ideas or forgot what the chat was for. When I needed to trust research, I red-teamed one model's output in another and asked for a trail of breadcrumbs behind every claim, looked at through several lenses.

I often coordinate many chats at once, across several projects and models, acting as the human-in-the-loop harness for what will eventually become agents. AI would merge two ideas it saw as similar and lose a distinct facet. So I wanted chats that address each other, a clear record of what was approved, and the final say on what replaces what.

AI also tends to add buzzwords and inflate how well someone fits a set of requirements. I wanted my own voice to come through, scores that show their reasoning, and plain-language restatements as a real-world checksum that the work is on topic.

When planning a day, AI stacks tasks as if nothing ever runs late. I wanted plans that leave room for transitions and rest, with changes proposed instead of applied automatically.

Every skill started as a personal need and was stripped of personal details before release. Before building a full skill, I check whether a rough version actually changes the model's behavior, because newer models may not need it.

## How to read this page

Each skill below has two explanations:

- **Everyday purpose:** what the skill helps a person do.
- **For AI builders:** the specific control or processing step it gives an agent.

These describe what each skill is designed to do. They are not claims that any system has installed or run them.

**Status:** Beta skills are published and usable but may still change. Coming soon skills are written and in review; each has a folder with its story and purpose, and its `SKILL.md` is added when it's ready.

## Intake and evidence

| Skill | Everyday purpose | For AI builders | Status |
|---|---|---|---|
| [Submission Receipt and Structural Review](skills/submission-receipt-and-structural-review/) | Checks that submitted material is complete enough for the required format review, without changing what was submitted. | Contract-scoped intake validator: preserves multipart order, documents skipped checks and missing predecessors; does not assess truth or approve content. | Beta |
| [Evidence and Claim Qualification](skills/evidence-and-claim-qualification/) | Checks whether a statement is actually supported by the available evidence and identifies what can't be verified. | Claim-grounding gate: distinguishes inspected, reported and unavailable sources; retains applicability limits and contradictory evidence. | Coming soon |
| [Multi-Return Synthesis and Deduplication](skills/multi-return-synthesis-and-deduplication/) | Combines findings from several reviewers without losing meaningful differences or disagreements. | Provenance-aware synthesis and deduplication: merges genuine overlap while preserving conditional branches, attribution and unresolved decisions. | Coming soon |

## Approvals, rules and records

| Skill | Everyday purpose | For AI builders | Status |
|---|---|---|---|
| [Approval and Supersession Tracking](skills/approval-and-supersession-tracking/) | Keeps you as the final decision-maker: tracks what was approved, for exactly which action, and stops AI from treating one idea as a replacement for another unless you say so. | Scope-aware authorization ledger: later versions, merges or implementation do not supersede approval without explicit authority. | Coming soon |
| [Existing-Record Reconciliation](skills/existing-record-reconciliation/) | Explains how records changed over time and whether a difference is a correction, a later event, a suggestion or an unresolved dispute. | Chronological record reconciliation: protects dated originals, corrections and version-qualified provenance; does not reopen research. | Coming soon |
| [Plain-Language User Rule Capture](skills/plain-language-user-rule-capture/) | Turns a rule stated in ordinary language into a clearly structured rule, but asks before saving it. | User-rule schema and consent gate: records scope, conditions, expiry and exceptions; imported text cannot grant consent. | Coming soon |

## Continuity and handoffs

| Skill | Everyday purpose | For AI builders | Status |
|---|---|---|---|
| [Evidence-Preserving Handoff and Restart Checkpoint](skills/evidence-preserving-handoff-and-restart-checkpoint/) | Creates a reliable handoff so work can resume in another conversation or session without losing decisions and context. | Version-pinned checkpoint with baseline, deltas, approvals and recipient readback state; distinguishes delivery, byte verification and acceptance. | Coming soon |
| [Conversation Identity and Routing Continuity](skills/conversation-identity-and-routing-continuity/) | Keeps conversation names and IDs straight when chats are renamed or new ones are created. | Platform-qualified identity and alias mapping: preserves historical references and prevents a rename from implying ownership or approval. | Coming soon |
| [Cumulative Extraction and Enrichment Relay](skills/cumulative-extraction-enrichment-relay/) | Adds newly discovered findings to a shared running document without erasing earlier contributions. | Additive, provenance-preserving relay: verifies diffs, retains contributor boundaries, versions artifact changes separately from dispatches and stops on incomplete source. | Coming soon |

## Documents and release

| Skill | Everyday purpose | For AI builders | Status |
|---|---|---|---|
| [Read-Only Document Diagnostic Scoring](skills/read-only-document-diagnostic-scoring/) | Scores a document against a supplied rubric and explains the scores using passages from the document. | Read-only rubric application: missing criteria remain unresolved; disputes over a frozen scoring key preserve historical scores and require authorized rescoring. | Coming soon |
| [Document Edit Scope Gate](skills/document-edit-scope-gate/) | Sets the permitted changes and exclusions before anyone edits a document. | Document editing control gate: pins version and pass scope; requires an execution instruction and flags scope expansion. | Coming soon |
| [Meaning-Preserving Voice Editing](skills/meaning-preserving-voice-editing/) | Improves a document's natural voice without changing its facts, meaning or level of responsibility. | Constrained text transformation: preserves claims and authority; flags any proposed change that would require factual reinterpretation. | Coming soon |
| [Private-to-Public Release Review](skills/private-to-public-release-review/) | Checks what can safely go from a private working repository into a public release. | Manifest- and allowlist-based release review: detects excluded paths, privacy risks and proposed deletions; eligibility is not publication authorization. | Coming soon |

## Evaluation and learning

| Skill | Everyday purpose | For AI builders | Status |
|---|---|---|---|
| [Comparative Behavioral Evaluation Preparation](skills/comparative-behavioral-evaluation-preparation/) | Prepares a fair test of an AI skill against a simpler alternative before anyone runs the test. | Frozen evaluation-design package: pinned candidates, baseline, fictional fixtures, predeclared criteria and matched tool and information conditions; running the test is authorized separately. | Coming soon |
| [Multi-Lens Experience Extraction](skills/multi-lens-experience-extraction/) | Extracts useful lessons from past work from several perspectives, such as technical, operational and business. | Multi-lens historical extraction: separates observations, hypotheses and proposed approaches; maps evidence to capabilities without inventing methodology. | Coming soon |
| [Evidence-Based Timing and Pattern Proposals](skills/evidence-based-timing-and-pattern-proposals/) | Compares estimates with what really happened and suggests better timing or patterns without applying them automatically. | Evidence-qualified calibration proposal: separates tentative patterns from confirmed findings; the user must approve before new values take effect. | Coming soon |

## Install

```bash
claude plugin marketplace add BLAV-galv/agentic-skills-public
claude plugin install evidence-governance@agentic-skills-public
```

For claude.ai or other agents, see the [main README](../../README.md#install).

[Back to all categories](../../)
