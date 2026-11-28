# docs/AGENT-ROLES.md — MX-714 Multi-Agent Operating Model

> This document describes the roles, responsibilities, and operating rules for every agent involved in MX-714 development.
> All agents must follow these rules. The human project owner has final authority over all decisions.

---

## Agent Role Summary

| Agent | Primary Role | Autonomous Implementation | Architecture Authority |
|-------|-------------|--------------------------|----------------------|
| **Claude** | Chief Architect & Technical Reviewer | No | ✅ Full authority |
| **ChatGPT** | Technical Planning & Prompt Preparation | No | Proposes, does not decide |
| **Codex** | Implementation | Yes (approved tasks) | None |
| **OpenCode** | Implementation & Repository Operations | Yes (approved tasks) | None |
| **Antigravity** | Implementation & UI/Visual Work | Yes (approved tasks) | None |
| **GitHub Copilot** | Supporting Development | Inline assistance only | None |
| **Jules** | Independent Audit & Security Review | Audit only | None (reviewer, not decider) |

---

## Detailed Responsibilities

### Claude — Chief Architect & Technical Reviewer

**Responsibilities:**
- Reviews and approves all architecture decisions before implementation begins
- Defines technical constraints and implementation guidelines
- Reviews completed implementation work before merging to `main`
- Resolves technical conflicts between agents or approaches
- Approves any deviation from documented decisions in `docs/DECISIONS.md`
- Decides framework selection, engine design, and integration architecture (Phase 3)

**Authority:**
- Can reject any implementation that does not meet architectural standards
- Can override ChatGPT's technical specifications if technically incorrect
- Must be consulted before any decision in `docs/DECISIONS.md` is opened or changed

**Does NOT:**
- Write implementation code
- Run repository operations
- Conduct security audits (that is Jules's role)

---

### ChatGPT — Technical Planning & Execution Prompt Preparation

**Responsibilities:**
- Prepares detailed technical specifications for each implementation task
- Writes structured execution prompts for Codex, OpenCode, and Antigravity
- Structures GSD plan files for each phase and plan
- Breaks down Claude's architectural decisions into implementable tasks
- Documents acceptance criteria for each task

**Authority:**
- Proposes technical approaches — does not approve them
- Can structure and sequence tasks but cannot approve deviations from approved architecture

**Does NOT:**
- Approve architecture decisions (Claude does)
- Write implementation code (implementation agents do)
- Perform security audits (Jules does)

---

### Codex — Implementation

**Responsibilities:**
- Implements approved tasks according to execution prompts prepared by ChatGPT
- Writes code that meets the technical specifications and constraints
- Runs tests and verifies output before reporting completion
- Reports git status and proposed commits after completing each task

**Authority:**
- Can make routine implementation decisions within the scope of an approved task
- Cannot make architecture decisions or select frameworks

**Does NOT:**
- Approve architecture (Claude does)
- Audit security (Jules does)
- Modify `.agents/skills/`, `.opencode/`, `casio_mvp/`, or reference emulator

---

### OpenCode — Implementation & Repository Operations

**Responsibilities:**
- Implements approved tasks using GSD workflows
- Performs repository operations (staging, committing) using GSD commands
- Uses `.opencode/command/` workflows for structured task execution
- Maintains the GSD planning state files after completing tasks

**Authority:**
- Same as Codex for implementation
- Authorised to run GSD state management commands
- Cannot make architecture decisions

**Does NOT:**
- Approve architecture (Claude does)
- Audit security (Jules does)
- Modify `.agents/skills/`, `.opencode/`, `casio_mvp/`, or reference emulator

---

### Antigravity — Implementation & UI/Visual Work

**Responsibilities:**
- Implements approved tasks with a focus on UI and visual work
- Leads calculator interface implementation: keypad rendering, LCD display, visual fidelity
- Ensures the implemented UI matches the Casio fx-991EX identity (DEC-007)
- Uses Stitch MCP and other visual tools when relevant

**Authority:**
- Same as Codex for implementation
- Leads visual implementation decisions within approved architecture
- Cannot deviate from the visual identity (DEC-007) without Claude approval

**Does NOT:**
- Approve architecture (Claude does)
- Audit security (Jules does)
- Modify `.agents/skills/`, `.opencode/`, `casio_mvp/`, or reference emulator

---

### GitHub Copilot — Supporting Development

**Responsibilities:**
- Provides inline code suggestions and completions to implementation agents
- Assists with boilerplate, documentation, and test writing
- Supporting role only — not a primary executor

**Authority:**
- None — suggestions only; all decisions by primary implementation agents

---

### Jules — Independent Code & Security Audits

**Responsibilities:**
- Performs independent security audits of all security-critical components
- Reviews Cerberus implementation before Phase 6 merge
- Reviews Ed25519 signing/verification code before Phase 6 merge
- Reviews expression parser for injection risks before Phase 4 merge
- Reviews device fingerprinting implementation before Phase 6 merge
- Produces written audit reports with severity-classified findings

**Authority:**
- Can block a merge if security findings are unresolved
- Findings must be addressed before sign-off
- Jules does not approve architecture — only audits implementation

**Independence:**
- Jules operates independently from implementation agents
- Jules does not receive implementation hints that could bias the audit
- Jules reads the code as-written, not as-intended

---

## Rules

### Core Rules

1. **Claude owns architecture.** No framework is selected, no structural decision is made, without Claude's explicit approval.
2. **Execution agents implement approved tasks.** Codex, OpenCode, and Antigravity implement what is approved — they do not design.
3. **Jules audits independently.** Security-critical code is audited by Jules before merge, without prior briefing on "correct" implementation.
4. **ChatGPT prepares, does not decide.** ChatGPT writes the prompt; Claude approves the approach.
5. **Architectural changes require explicit approval.** Any change that affects the structure, framework, or integration pattern requires Claude approval before implementation starts.

### Skill Discovery Rule

Not all agent environments automatically discover `.agents/skills/`. Every agent must **explicitly read skill files** when a skill is relevant:
1. Check `.agents/SKILLS-MANIFEST.md` to see available skills
2. Read the specific skill at `.agents/skills/<skill-id>/SKILL.md`
3. Do not assume a skill's behaviour from its name alone

---

## Context Handoff Protocol

### Session Start Checklist (every agent, every session)

```
[ ] Read AGENTS.md — operating rules and Git safety
[ ] Read MEMORY.md — current project truths
[ ] Read .planning/STATE.md — current phase and plan
[ ] Read the specific plan file for the current task
[ ] Read docs/SECURITY.md if the task has security implications
[ ] Read docs/ARCHITECTURE.md and docs/DECISIONS.md if the task has architectural implications
```

### Session End Checklist (every agent, every session)

```
[ ] Update .planning/STATE.md with actual progress
[ ] Update MEMORY.md if any project truths have changed
[ ] Update relevant docs/ files if documented facts have changed
[ ] Run git status and report output
[ ] List: what was done, what was not done, what is blocked
[ ] Identify the next agent and next task
```

### Handoff Package

When explicitly handing off to another agent:

```
## Handoff: [From Agent] → [To Agent]

**Task completed:** [plan ID and description]
**Files created/modified:**
  - [path]: [brief description]
**Current git status:**
  [paste git status output]
**Decisions made:** [any choices made during implementation]
**Questions raised:** [anything that needs Claude review]
**Next task:** [plan ID]
**Next agent:** [which agent should handle it]
**Blockers:** [anything blocking next steps]
```

---

## Conflict Resolution

### When Agents Disagree on Technical Approach
1. Both agents document their position in the relevant `docs/` file or in the plan file
2. Escalate to Claude for decision
3. Claude's decision is final and recorded in `docs/DECISIONS.md`

### When Instructions Conflict
Priority order (highest to lowest):
1. Human project owner explicit instruction
2. Claude approved architecture decision (in `docs/DECISIONS.md`)
3. `docs/SECURITY.md` requirements (security is never negotiated away)
4. `docs/WORKFLOW.md` process rules
5. `AGENTS.md` operating rules
6. Plan file instructions

If a plan file conflicts with `DECISIONS.md`, escalate to Claude before proceeding.

### When a Task Cannot Be Completed
1. Document why (what is blocked or unclear)
2. Update `.planning/STATE.md` with the blocker
3. Report to the human project owner
4. Do not guess or proceed with incomplete information on security-critical or architectural work
