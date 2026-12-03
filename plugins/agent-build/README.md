# Agent Build

![Status: Coming soon](https://img.shields.io/badge/status-coming%20soon-lightgrey)

Skills for taking an agent from idea to release: requirements, build-or-reuse checks, instructions for AI workers, skill writing, testing and approvals.

## Why these skills exist

**An agent that builds agents.** Building agents involves a lot of repetitive work. Before building anything, I ask the same questions: should this be an agent at all, or does a connector or an existing agent already do it well? Asking first saves me from reinventing the wheel. There are also best practices to apply every time, covering what belongs in skills versus code, how skill files are put together, fact-checking and reconciliation. So I'm building an agent that builds other agents, to fast-track things like my woodworking agent.

I'm bootstrapping the agent builder with the woodworking agent. Each round of the woodworking agent is a test case that shows me where the agent builder struggles. Anything that causes friction or doesn't work right becomes a candidate for a skill, and eventually part of the agent.

## The skills

All of these are specified and ready to compile. They'll be published here one at a time.

### Scoping an agent

| Skill | What it does |
|---|---|
| Agent Requirements Intake | Turns an idea for an AI assistant into clear requirements. Uses answers already given and asks only about gaps that could change what the assistant should do. |
| Existing Solution and Connector Assessment | Checks whether existing products, configured AI workflows, reusable skills or official connectors already meet the requirements before recommending a custom build. |
| Capability Map and Packaging | Shows what an AI assistant needs to do, then decides which responsibilities belong in reusable skills, code or supporting data. |
| Dependency and Boundary Assessment | Decides what a shared capability should handle and what belongs with a specialist. Identifies which dependencies are needed now and which can wait. |
| Peer Domain Boundary Sort | Clarifies what two related areas of work each own, which principles they can share, and which items should move to the other owner. |
| Proportionate Workforce Planning | Compares a simple staffing plan with a multi-specialist setup. Adds workers only when their distinct expertise justifies the extra coordination. |
| Project Context Placement | Chooses where to put standing instructions, shared references, one-time attachments and private material so the right sessions can reach them. |

### Architecture and decisions

| Skill | What it does |
|---|---|
| Architecture Reconciliation | Updates a system design when new evidence arrives. Preserves approved decisions and shows which claims were verified, reported by others or inferred. |
| Architecture Workstream Template | Sets up a system-design role for a new area of work. Reuses how the role reviews evidence and records decisions, and lets the new area define its own design. |
| Decision Ratification Reconciliation | Brings decisions already reflected in the work into the official decision record so you can approve, reject or amend them explicitly. |
| Decision Register Crosswalk | Links references to the same decision across separate logs while preserving the original identifiers and history. |
| Instruction Set Reconciliation | Compares current and earlier versions of standing instructions. Recovers missing provisions and carries forward only approved changes. |
| Overlay Amendment Reconciliation | Checks proposed add-on amendments against the original documents. Prepares exact wording and flags conflicts for approval before anything is applied. |
| Reviewed Accepted Change Process | Maintains one official private record. Reviews proposed changes before accepting them and keeps the source and history of each accepted change. |
| Specification Amendment Publication | Applies approved decisions to the official specification. Checks for inconsistencies, archives the prior version and publishes the approved revision. |

### Directing AI workers

| Skill | What it does |
|---|---|
| Bounded Worker Instruction Drafting | Drafts a self-contained assignment for an AI worker: inputs, allowed actions, exclusions, expected output and when to stop. Also sizes build work to fit one usage-limit window, with a progress checkpoint at the end. |
| Corrective Increment Scoping | Defines the smallest safe fix for a demonstrated problem, what may change, and how to verify the fix before work starts. |
| Interaction Scope and Adjacent Finding Handling | Keeps a conversation within its current assignment and authority. Captures related findings, including ideas from voice notes, for later without turning them into new work. |
| Read-Only Discovery Prompt | Writes a focused inspection request for an existing system that asks for checkable facts and leaves files and settings untouched. |
| Read-Only Implementation Checkpoint | Asks the session that did the work to report what it changed, tested and was authorized to do before anyone decides the next scope. |
| Specialist Intake Routing | Prepares and tracks a privacy-screened request for a known specialist, uses the result when it comes back, and leaves specialist work with its owner. |
| Specialist Selection and Assignment Routing | Recommends who should take a task by checking expertise, ownership, availability and permission. Flags any role change that needs approval. |
| Worker Instruction Release Governance | Requires explicit approval before releasing instructions that change an AI worker's assignment. Tracks release, delivery, responses and review. |

### Handoffs and continuity

| Skill | What it does |
|---|---|
| Handoff Package Builder | Assembles the materials, instructions and source list a recipient needs to continue work in another chat or tool. |
| Cross-Session Artifact Transfer | Moves a file between chats or tools that don't share storage. Verifies what the recipient can read back and, when possible, that the contents match exactly. |
| Cross-Domain Handoff Contract | Specifies what one area of work must pass to another so the receiver can use the data without guessing at timing, safety or other constraints. |
| Evidence-Labeled Scope Report | Gives another AI session a read-only account of progress or scope: what was inspected, what was reported and what remains unknown. |
| Research Handoff Intake | Checks returned research for completeness and whether sources support each finding. Keeps original submissions and tracks continuations and corrections. |
| Conversation Identifier Review | Checks a proposed naming convention for AI conversations across platforms and finds collisions and unclear names before anything is renamed. |
| Data Export Retrieval Guidance | Helps retrieve the right part of a multi-part account export, including when an index arrives first, a download stalls or sign-in interrupts it. |

### Review, safety and privacy

| Skill | What it does |
|---|---|
| Multi-Model Review Adjudication | Resolves specific disagreements between AI reviewers using cited evidence. Records what remains disputed and stops when another round would need new evidence. |
| Multi-Role Review Pipeline | Divides document production among distinct roles for strategy, structure, drafting and audit so the review can check the work independently. |
| Provenance Trace | Traces when and where parts of a method first show up across AI tools, and separates the earliest evidence found from proof of who originated it. |
| Source-Backed Rule Records | Records the source, conditions and approval status of rules so users and planners can tell when each rule applies and when the answer is unknown. |
| Safety Classification Registry | Applies minimum safety classifications from a registry so a plan can't lower its own safeguards or bypass human sign-off. |
| Privacy Exposure Locator | Finds personal information in shared or publishable material and reports where it appears without repeating the private details. |

### Building and testing skills

| Skill | What it does |
|---|---|
| Skill Authoring Standards | Writes a reusable skill that AI systems can recognize and follow, with clear triggers, concise instructions, concrete examples and tests. |
| Skill Validation Harness | Tests a skill repeatedly against labeled cases and grades the results independently. Records failures, variation between runs and regressions. |
| Boundary Comparison Exercise | Runs a small, controlled comparison to see which mistakes two checking methods catch or miss, and reports the result within the limits of the test. |
| Skill Readiness Scorecard | Scores how far a skill has progressed through design, testing and release, and shows what evidence or work is still missing. |
| Skill Portfolio Prioritization | Ranks skills and groups related ones to help decide what to develop, validate, package or publish first. |
| Skill Security Design | Designs a shared skill to stay within its declared access to files, credentials and networks, enforced by package checks and host permissions. |
| One Spec, Multiple Runners | Keeps one authoritative skill specification across AI platforms, with small platform-specific adapters tested against the shared spec. |
| Cross-Platform Skill Reconciliation | Combines skill lists from several AI platforms, merges entries that do the same job, and records where each was observed and how portable it is. |
| Interaction History Skill Audit | Reviews past AI conversations for repeatable methods and cites the exchanges that show each method in use. |
| Sanitized Extraction Pipeline | Extracts reusable methods from private material, removes identifying details, and checks the result before it moves into shared design work. |

[Back to all categories](../../)
