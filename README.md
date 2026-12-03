# agentic-skills-public

Every skill here came from a barrier I hit while getting real work done across different AI models. I looked back at how I actually use AI, pulled out the workflows that kept repeating, and turned them into reusable skills.

## How to use this repo

Skills are grouped into four folders, one per category:

| Category | What it's for | Status |
|---|---|---|
| [Evidence & Governance](plugins/evidence-governance/) | Keeping AI grounded in evidence and keeping a person in charge of decisions | Publishing |
| [Agent Build](plugins/agent-build/) | Taking an agent from idea to release: requirements, build-or-reuse checks, skill writing, testing and approvals | Coming soon |
| [Woodworking](plugins/woodworking/) | Running a small shop: equipment and material inventory, measurements, purchasing, production planning, safety readiness and costing | Coming soon |
| [Lifestyle](plugins/lifestyle/) | Realistic daily plans, meals and shopping, family schedules, household deadlines and home upkeep | Coming soon |

Each category's page explains why its skills exist and lists every skill in it. Evidence & Governance has a folder for each skill, with a README now and a `SKILL.md` once published. The other categories list their skills on the category page; folders are added as skills are compiled.

**Each category is generally a candidate for an agent.** I'm building toward a woodworking agent for my small business and an agent that builds other agents. Skills aren't locked to their category, though. Some Evidence & Governance skills will likely become part of the woodworking agent where they fit.

**You can mix and match.** Take skills from any category and combine them for your own purposes. Each skill works on its own.

## Install

In Claude Code, add this repo as a marketplace, then install a category:

```bash
claude plugin marketplace add BLAV-galv/agentic-skills-public
claude plugin install evidence-governance@agentic-skills-public
```

To use a single skill in claude.ai, download its folder as a zip and upload it in claude.ai's skills settings. For other agent frameworks, copy the skill folder to wherever your framework loads skills from.

## Published skills

<!-- catalog:start -->

### [evidence-governance](plugins/evidence-governance/)

Skills for keeping AI work grounded in evidence: reviewing submissions, qualifying claims, and tracking approvals.

| Skill | Status | Version | What it does |
|---|---|---|---|
| [`evidence-and-claim-qualification`](plugins/evidence-governance/skills/evidence-and-claim-qualification/) | Beta | 0.4.1 | Qualifies a claim against the evidence it depends on. |
| [`submission-receipt-and-structural-review`](plugins/evidence-governance/skills/submission-receipt-and-structural-review/) | Beta | 0.3 | Inventories submission parts exactly as received, in multipart receipt order, and applies only the structural checks that the applicable submission contract requires. |

<!-- catalog:end -->

**Beta** skills are complete and usable but may still change before 1.0.

## Disclaimer

These skills are instructions for AI models, shared as-is with no warranty. They don't replace professional judgment. Check AI output yourself, especially anything involving safety, food restrictions, legal or financial matters. You're responsible for how you use them.

## License

[Apache-2.0](LICENSE). See [CONTRIBUTING](CONTRIBUTING.md) for how the repo is organized and checked.
