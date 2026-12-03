# Evidence-Preserving Handoff and Restart Checkpoint

![Status: Specified](https://img.shields.io/badge/status-specified-lightgrey)

> **Specified and ready to compile.** Its `SKILL.md` will be added here once it's compiled and reviewed. Watch or star the repo to hear when it's published.

| | |
|---|---|
| **Name** | `evidence-preserving-handoff-and-restart-checkpoint` |
| **Category** | evidence-governance |
| **Status** | Specified |

## What it does

**Everyday purpose:** Creates a reliable handoff so work can resume in another conversation or session without losing decisions and context.

**For AI builders:** Version-pinned checkpoint with baseline, deltas, approvals and recipient readback state; distinguishes delivery, byte verification and acceptance.

## Why it exists

> With facts and data, persistence was the problem once a chat got long. Early on, models like ChatGPT would bring back bogus ideas from the compressed profile they share across chats. Or ChatGPT would forget what I had started the chat to accomplish, and I would drift off on a tangent. I needed a way to keep the facts straight.

> Coordination was its own problem. I use AI a little differently: I set up management chats, master coordinator chats, and specialist chats for research or particular tasks. Each one is a future component of an agent. For now, I'm the human-in-the-loop harness, often coordinating many chats at once across several projects and different AI models. So I built a routing skill that has my chats address each other automatically, with a "to and from" header block like an email and chat titles renamed so I can keep track. When I develop a lot of work in one model and then switch to another, I also need to reconcile the two. The headers quietly help with that too: each chat shows the last to-and-from exchange, and the history becomes a handy log of every interaction. I've installed LangGraph and Deep Agents and am starting to turn these chats into agents. Until then, the mental overhead of coordinating that much information is the real challenge.

When a chat gets too long, or work has to move to another chat or model, this skill packages what's been decided so the next session starts from the facts instead of a fuzzy summary.

## Related skills

- [Conversation Identity and Routing Continuity](../conversation-identity-and-routing-continuity/)
- [Approval and Supersession Tracking](../approval-and-supersession-tracking/)
- [Cumulative Extraction and Enrichment Relay](../cumulative-extraction-enrichment-relay/)

[Back to Evidence & Governance](../../)
