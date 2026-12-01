# Evidence and Claim Qualification

![Status: Beta](https://img.shields.io/badge/status-beta-orange) ![Version 0.4](https://img.shields.io/badge/version-0.4-blue)

> **Beta.** This skill is complete and usable, but it is still in final review. Its rules and output format may change before version 1.0. Please report problems or suggestions through GitHub issues.

| | |
|---|---|
| **Name** | `evidence-and-claim-qualification` |
| **Category** | evidence-governance |
| **Version** | 0.4 (beta) |
| **License** | Apache-2.0 |

## Description

Qualifies a claim against the evidence it depends on. Records each source basis as inspected, reported, inferred or unavailable, gives a support verdict only to inspected sources, combines them into one claim-level verdict, and records separately whether the supported proposition applies to the target. Keeps contradictions and dated corrections visible instead of resolving them.

**Use when** a material claim depends on a source and needs to be checked against what that source actually supports.

## Why it exists

> I would ask ChatGPT to research a topic, but I needed to be able to trust the output. So I started pasting one model's output into another, or opening a new chat in the same model to red-team its assertions. I wanted the models to leave a trail of breadcrumbs supporting each assertion, and on top of that, I wanted the analysis done through several lenses.

> When I worked on technical topics, or needed to communicate them, I liked to summarize things in plain language. That cut through the buzzwords and jargon and got down to the brass tacks of what was actually being accomplished. AI can be very agreeable, even when told not to be, and it would tell me that what I had created was the best thing since sliced bread. I wanted a real-world checksum, so I challenged the model to restate its assertion in plain language a layperson could understand. Then I could see whether it was really on topic. Some topics were also simply over my head, or not worth specializing in, so I'd ask AI to dumb things down for me.

This skill is the trail of breadcrumbs. For each claim, it shows what evidence was actually inspected, what was only reported, and what couldn't be checked at all.

## What it needs

| Input | Required? |
|---|---|
| The claim, and the version of each source it relies on | Always. Without a claim, the skill asks for one. |
| What was actually read in each source, and anything that couldn't be accessed | Always |
| The target the claim is meant to apply to | Optional. Without one, applicability is recorded as not established. |
| The conditions each source states for itself, such as product, version, period or population | Optional |
| Dated corrections to any source | Optional |

## What it returns

One qualified finding per claim:

1. **The claim and its target**
2. **Each evidence basis**, labeled as one of:
   - *inspected:* read directly in this session
   - *reported:* known only through someone else's statement
   - *inferred:* reasoned, not stated in any source
   - *unavailable:* couldn't be accessed
3. **A support verdict for each inspected source:** supported, partially supported, unsupported, contradicted or indeterminate. Sources that weren't inspected get a note on what's missing instead of a verdict.
4. **One claim-level verdict.** A single contradicting source makes the whole claim contradicted.
5. **Whether the claim applies to the target**, kept separate from whether it's supported: applicable, not applicable or not established, with reasons.
6. **Unresolved items:** disagreements between sources, unavailable originals and corrections that weren't inspected.

## What it does not do

- Treat models agreeing with each other, or a model checking its own work, as verification
- Settle a disagreement by picking one source
- Combine several partial sources into full support. Merging findings is a separate skill, [Multi-Return Synthesis and Deduplication](../multi-return-synthesis-and-deduplication/).
- Let a correction change a verdict unless the correction itself was inspected
- Decide ownership or approval questions. Those stay with you.

## Related skills

- [Submission Receipt and Structural Review](../submission-receipt-and-structural-review/): receives the material before it's qualified
- [Multi-Return Synthesis and Deduplication](../multi-return-synthesis-and-deduplication/)
- [Multi-Lens Experience Extraction](../multi-lens-experience-extraction/)

## Install

In Claude Code:

```bash
claude plugin marketplace add BLAV-galv/agentic-skills-public
claude plugin install evidence-governance@agentic-skills-public
```

For claude.ai or other agents, see the [main README](../../../../README.md#install).

## Files

- [`SKILL.md`](SKILL.md): the instructions the model follows

[Back to Evidence & Governance](../../)
