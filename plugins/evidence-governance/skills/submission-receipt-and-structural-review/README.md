# submission-receipt-and-structural-review

![Status: Beta](https://img.shields.io/badge/status-beta-orange) ![Version 0.3](https://img.shields.io/badge/version-0.3-blue)

> **Beta.** This skill is complete and usable, but it is still in final review. Its rules and output format may change before version 1.0. Please report problems or suggestions through GitHub issues.

| | |
|---|---|
| **Name** | `submission-receipt-and-structural-review` |
| **Category** | evidence-governance |
| **Version** | 0.3 (beta) |
| **License** | Apache-2.0 |

## Description

Inventories submission parts exactly as received, in multipart receipt order, and applies only the structural checks that the applicable submission contract requires. Reports the structural result, as the contract or validator defines it, separately from checks performed, checks skipped, missing predecessor history, failed or unavailable validation, warnings and coverage. When no applicable submission contract is supplied, returns an ordered receipt only and requests the contract. Never sorts, repairs or replaces submissions, and does not appraise evidence or accept content.

**Use when** submission parts arrive and need a receipt and a contract-scoped structural review.

## Why it exists

When an agent receives work from other agents or people, it tends to tidy the material, fill gaps and report success. This skill does the opposite. It records what actually arrived, in the order it arrived, runs only the checks the contract calls for, and reports honestly what was checked, what was skipped and why. A clean result never hides missing history or a validator that didn't run.

## What it needs

| Input | Required? |
|---|---|
| Submission parts, unchanged, in the order received | Always |
| The submission contract that applies | For structural review. Without it, the skill returns a receipt only and asks for the contract. |
| Parameters the contract's checks need | Only when the contract requires them |
| Earlier records the contract's history checks depend on | Only when the contract requires them |
| A submission-specific validator | Only when the contract requires one. The validator comes with the contract and is not part of this skill. |

## What it returns

A receipt and structural review with eight distinct parts:

1. Receipt inventory
2. Structural result, or a clear statement that none is available
3. Checks performed
4. Checks skipped, with reasons
5. Missing history
6. Failed or unavailable validation
7. Warnings
8. Coverage: what the review examined and where it stopped

## What it does not do

- Sort, repair or replace submissions
- Add checks the contract doesn't require
- Appraise evidence or accept and approve content. Those are separate tasks.

## Install

In Claude Code:

```bash
claude plugin marketplace add BLAV-galv/agentic-skills-public
claude plugin install evidence-governance@agentic-skills-public
```

For claude.ai or other agents, see the [main README](../../../../README.md#install).

## Files

- [`SKILL.md`](SKILL.md): the instructions the model follows
