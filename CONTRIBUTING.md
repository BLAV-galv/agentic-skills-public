# How this repo works

## Repo layout

```
.claude-plugin/marketplace.json     marketplace catalog (one entry per category)
plugins/<category>/
  .claude-plugin/plugin.json        plugin manifest
  README.md                         category overview: why these skills exist, every skill and its status
  skills/<skill-name>/
    README.md                       the skill's story, purpose, inputs and outputs
    SKILL.md                        the instructions a model follows (added when the skill is published)
    references/                     optional supporting docs
    scripts/                        optional deterministic helpers
tools/skills.py                     validate, catalog and package tooling
.github/workflows/validate.yml      runs the checks on every push and pull request
```

Each category is one Claude Code plugin, so people can install only the categories they need. A category folder with only a `README.md` is coming soon: it gets its `.claude-plugin/plugin.json` and a marketplace entry when its first skill is published. Likewise, a skill folder with only a `README.md` is a specified skill that hasn't been compiled yet.

## How a skill gets published

Each skill starts as a written description of a workflow used and refined in real work. A draft `SKILL.md` is written from that description alone, so skills don't pick up each other's rules. Every draft goes through a review checklist before it's published:

- The frontmatter `name` matches the folder and follows the naming rules.
- The description says what the skill does and when to use it, in 1,024 characters or fewer.
- Every rule traces back to the source. No invented thresholds, fields or permissions.
- No unresolved `REVIEW:` markers.
- No private or confidential details.

## Status and versions

- **Specified**: fully defined and ready to compile. The skill's README describes it; its `SKILL.md` isn't published yet.
- **Beta** (`0.x`): complete and usable, but still in final review. Rules and output format may change before 1.0.
- **Stable** (`1.0` and up): reviewed and approved. Changes follow semantic versioning.

## Tooling

Needs Python 3.9+ and PyYAML (`pip install pyyaml`).

```bash
python tools/skills.py validate                 # check the whole repo
python tools/skills.py validate path/to/skill   # check one draft folder
python tools/skills.py catalog                  # regenerate the README skill table
python tools/skills.py package <skill-name>     # zip a skill for claude.ai
```

The validator checks that names are kebab-case, unique across the repo, at most 64 characters and match their folders. It checks that descriptions are present and within 1,024 characters, that each published skill has a status (`beta` or `stable`) and a README, that no `REVIEW:` markers are left, and that the marketplace and plugin manifests agree.

Don't edit the "Published skills" table in the main README by hand. Run `python tools/skills.py catalog` instead.
