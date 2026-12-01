# agentic-skills-public

Reusable skills for AI agents, grouped into categories. Each skill is a folder with a `SKILL.md` file that tells a model how to carry out one task step by step.

The skills follow the open `SKILL.md` format. They work in Claude Code as plugins, in claude.ai as uploaded skills, and in any other agent that reads skill folders.

## Install

### Claude Code

Add this repo as a plugin marketplace, then install the categories you want:

```bash
claude plugin marketplace add BLAV-galv/agentic-skills-public
claude plugin install evidence-governance@agentic-skills-public
```

Inside a session, use `/plugin marketplace add BLAV-galv/agentic-skills-public`, then `/plugin` to browse.

### claude.ai

Each skill folder works on its own. Download the folder as a zip, or build one with `python tools/skills.py package <skill-name>`, then upload it under Settings → Capabilities → Skills.

### Other agents

Copy the skill folder into the place your agent framework loads skills from. The `SKILL.md` frontmatter (`name`, `description`) is all a loader needs to find it.

## Categories

| Category | Status | Focus |
|---|---|---|
| [`evidence-governance`](plugins/evidence-governance/) | Publishing | Keeping AI work grounded in evidence: intake review, claim qualification, approval tracking, release review |
| `agent-build` | Planned | Designing, scoping and governing agents and their instructions |
| `woodworking` | Planned | Shop equipment, materials, takeoffs and operation planning |
| `lifestyle` | Planned | Household capacity, meals, schedules and upkeep |

Each category is one plugin, so you can install only the ones you need.

## Catalog

The tables below are generated from the skill files. Don't edit them by hand. Run `python tools/skills.py catalog` instead.

<!-- catalog:start -->

### [evidence-governance](plugins/evidence-governance/)

Skills for keeping AI work grounded in evidence: reviewing submissions, qualifying claims, and tracking approvals.

| Skill | Status | Version | What it does |
|---|---|---|---|
| [`submission-receipt-and-structural-review`](plugins/evidence-governance/skills/submission-receipt-and-structural-review/) | Beta | 0.3 | Inventories submission parts exactly as received, in multipart receipt order, and applies only the structural checks that the applicable submission contract requires. |

<!-- catalog:end -->

## How these skills are made

Each skill starts as a written description of a workflow that was used and refined in real work. A decomposition step splits that description into one source file per skill. A separate compile step drafts each `SKILL.md` from only its own source file, so skills don't pick up each other's rules. Every draft then goes through a human review checklist before it's published:

- The frontmatter `name` matches the folder and follows the naming rules.
- The description says what the skill does and when to use it, in 1,024 characters or fewer.
- Every rule traces back to the source. No invented thresholds, fields or permissions.
- No unresolved `REVIEW:` markers.
- No private or confidential details.

### Status

- **Beta** (versions `0.x`): complete and usable, but still in final review. Rules and output format may change before 1.0.
- **Stable** (versions `1.0` and up): reviewed and approved. Changes follow semantic versioning.

Every skill folder has its own `README.md` with its status, inputs, outputs and limits.

## Repo layout

```
.claude-plugin/marketplace.json     marketplace catalog (one entry per category)
plugins/<category>/
  .claude-plugin/plugin.json        plugin manifest
  README.md                         category overview: why these skills exist, every skill and its status
  skills/<skill-name>/
    SKILL.md                        the skill
    README.md                       introduction for people browsing the repo
    references/                     optional supporting docs
    scripts/                        optional deterministic helpers
                                    (a coming-soon skill's folder holds only README.md)
tools/skills.py                     validate, catalog and package tooling
.github/workflows/validate.yml      runs the validator on every push and pull request
```

## Tooling

Needs Python 3.9+ and PyYAML (`pip install pyyaml`).

```bash
python tools/skills.py validate                 # check the whole repo
python tools/skills.py validate path/to/skill   # check one draft folder
python tools/skills.py catalog                  # regenerate the README tables
python tools/skills.py package <skill-name>     # zip a skill for claude.ai
```

The validator checks that names are kebab-case, unique across the repo, at most 64 characters, and match their folders. It checks that descriptions are present and within 1,024 characters, that each skill has a status (`beta` or `stable`) and a README, that no `REVIEW:` markers are left, and that the marketplace and plugin manifests agree.

## License

[Apache-2.0](LICENSE)
