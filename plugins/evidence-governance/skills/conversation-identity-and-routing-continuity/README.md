# Conversation Identity and Routing Continuity

![Status: Specified](https://img.shields.io/badge/status-specified-lightgrey)

> **Specified and ready to compile.** Its `SKILL.md` will be added here once it's compiled and reviewed. Watch or star the repo to hear when it's published.

| | |
|---|---|
| **Name** | `conversation-identity-and-routing-continuity` |
| **Category** | evidence-governance |
| **Status** | Specified |

## What it does

**Everyday purpose:** Keeps conversation names and IDs straight when chats are renamed or new ones are created.

**For AI builders:** Platform-qualified identity and alias mapping: preserves historical references and prevents a rename from implying ownership or approval.

## Why it exists

> Coordination was its own problem. I use AI a little differently: I set up management chats, master coordinator chats, and specialist chats for research or particular tasks. Each one is a future component of an agent. For now, I'm the human-in-the-loop harness, often coordinating many chats at once across several projects and different AI models. So I built a routing skill that has my chats address each other automatically, with a "to and from" header block like an email and chat titles renamed so I can keep track. When I develop a lot of work in one model and then switch to another, I also need to reconcile the two. The headers quietly help with that too: each chat shows the last to-and-from exchange, and the history becomes a handy log of every interaction. I've installed LangGraph and Deep Agents and am starting to turn these chats into agents. Until then, the mental overhead of coordinating that much information is the real challenge.

## Related skills

- [Evidence-Preserving Handoff and Restart Checkpoint](../evidence-preserving-handoff-and-restart-checkpoint/)
- [Cumulative Extraction and Enrichment Relay](../cumulative-extraction-enrichment-relay/)

[Back to Evidence & Governance](../../)
