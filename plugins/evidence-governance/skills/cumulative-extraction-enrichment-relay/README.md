# Cumulative Extraction and Enrichment Relay

![Status: Specified](https://img.shields.io/badge/status-specified-lightgrey)

> **Specified and ready to compile.** Its `SKILL.md` will be added here once it's compiled and reviewed. Watch or star the repo to hear when it's published.

| | |
|---|---|
| **Name** | `cumulative-extraction-enrichment-relay` |
| **Category** | evidence-governance |
| **Status** | Specified |

## What it does

**Everyday purpose:** Adds newly discovered findings to a shared running document without erasing earlier contributions.

**For AI builders:** Additive, provenance-preserving relay: verifies diffs, retains contributor boundaries, versions artifact changes separately from dispatches and stops on incomplete source.

## Why it exists

> Every one of these skills started with a personal need. I used extraction and enrichment methods to go through old chat history and gather ideas into early skill drafts, then reconciled them through a long review process. Before a skill could be useful to everyone, it had to be stripped of specific personal content and made general. That matters more with AI than it might seem, because models can piece together scattered details into a very specific picture of a person. So I removed anything that could compromise me personally or the quality of the finished skill.

> Coordination was its own problem. I use AI a little differently: I set up management chats, master coordinator chats, and specialist chats for research or particular tasks. Each one is a future component of an agent. For now, I'm the human-in-the-loop harness, often coordinating many chats at once across several projects and different AI models. So I built a routing skill that has my chats address each other automatically, with a "to and from" header block like an email and chat titles renamed so I can keep track. When I develop a lot of work in one model and then switch to another, I also need to reconcile the two. The headers quietly help with that too: each chat shows the last to-and-from exchange, and the history becomes a handy log of every interaction. I've installed LangGraph and Deep Agents and am starting to turn these chats into agents. Until then, the mental overhead of coordinating that much information is the real challenge.

This skill is the extraction and enrichment step. As each chat or model adds findings to a shared running document, it keeps every earlier contribution and records who added what.

## Related skills

- [Existing-Record Reconciliation](../existing-record-reconciliation/)
- [Multi-Lens Experience Extraction](../multi-lens-experience-extraction/)
- [Private-to-Public Release Review](../private-to-public-release-review/)

[Back to Evidence & Governance](../../)
