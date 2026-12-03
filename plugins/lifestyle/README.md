# Lifestyle

![Status: Coming soon](https://img.shields.io/badge/status-coming%20soon-lightgrey)

Skills for running a household realistically: daily plans, meals and shopping, family schedules, household deadlines and home upkeep.

Each skill is a reusable set of instructions for one task. It is not an app, an integration or an automated action.

## How the pieces work together

Meal selection can feed food-restriction checks, preparation timing, shopping and the cooking card. Daily planning provides the time and capacity for those activities and for home and family obligations. These are handoffs between skills, not software integrations.

Two related skills live in [Evidence & Governance](../evidence-governance/) because they apply well beyond the household: [Plain-Language User Rule Capture](../evidence-governance/skills/plain-language-user-rule-capture/) and [Evidence-Based Timing and Pattern Proposals](../evidence-governance/skills/evidence-based-timing-and-pattern-proposals/).

## The skills

All of these are specified and ready to compile. They'll be published here one at a time.

### Planning and meals

| Skill | What it does | For AI builders |
|---|---|---|
| Daily Capacity and Replanning | Builds a realistic day that protects essential routines and commitments, and shows what has to move when plans change. | Capacity-aware scheduling and replanning; returns displacement, tradeoffs and remaining capacity. Reserve time is optional. |
| Project and Upkeep Priorities | Decides what to tackle next by balancing projects with ongoing household upkeep and overdue tasks. | Priority ranking across project actions and upkeep using deadlines, waiting costs, age, spillover and user-defined minimums. |
| Weekly Meal Selection | Chooses a manageable set of meals based on what's on hand, how much effort is realistic, and variety. | Bounded meal-option generation from a user-selected count, recipe inventory, ingredient availability, effort, leftovers and variety. No automatic recipe research. |
| Food Restriction Review | Spots recipe ingredients or substitutions that may violate food restrictions, including ingredients hidden in sauces. | Restriction checking with scoped exceptions and unresolved-evidence reporting. A designated person must check; model review can't certify allergy safety. |

### Preparing, shopping and household routines

| Skill | What it does | For AI builders |
|---|---|---|
| Meal Preparation Lead Times | Works backward from dinner time to plan thawing, soaking, marinating and other advance preparation. | Source-grounded lead-time calculation with deterministic start-by times, missed-window detection and alternative paths. |
| Complete Cooking Card | Provides one complete cooking guide with ingredients, equipment, steps, timing and doneness cues, updated as needed. | One canonical execution card. Planning and cook-day triggers are distinct; reuses compatible cards, enforces food rules and never invents safety times. |
| Shopping and Errands | Turns selected meals into a practical shopping list and groups store visits with other errands. | Ingredient demand minus confirmed inventory, grouped by store and freshness, with travel- and handling-aware errand consolidation. No automatic purchasing. |
| Responsibilities and Habits | Clarifies who owns household responsibilities and builds habits one at a time around existing routines. | Responsibility-area planning and incremental habit formation; preserves reported ownership and excludes monitoring another adult. |

### Family coordination, deadlines and upkeep

| Skill | What it does | For AI builders |
|---|---|---|
| Family Schedule and Care | Checks family plans for schedule clashes, supervision gaps and changes that shift work to another caregiver. | Cross-person conflict and supervision checking with visible responsibility shifts; final decisions stay with parents and caregivers. |
| Household Deadlines | Organizes paperwork and obligations into deadlines, prerequisites and small preparatory actions. | Deadline and prerequisite breakdown with short-task proposals. Doesn't interpret law, submit forms or set reminders. |
| Home Maintenance | Plans home maintenance around required intervals, equipment instructions, weather and available capacity. | Constraint-based maintenance scheduling across intervals, setup, weather, mobility and safety-critical items. |
| Personal Upkeep and Recovery | Makes realistic room for rest, movement and personal care based on your own needs and reported exertion. | User-directed wellbeing planning without invented clinical thresholds or biometric data collection. |

[Back to all categories](../../)
