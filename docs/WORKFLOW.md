# docs/WORKFLOW.md — MX-714 Development Workflow

> This document defines how work is assigned, executed, handed off, reviewed, and committed across all agents in the MX-714 multi-agent development model.
> All agents must follow this workflow. Deviations require explicit human approval.

---

## Task Assignment

### Who Does What

| Agent | Responsibility |
|-------|---------------|
| **Claude** | Approves all architecture decisions; performs technical reviews; defines implementation constraints; resolves conflicts |
| **ChatGPT** | Prepares technical specifications; writes execution prompts for implementation agents; structures GSD plan files |
| **Codex** | Implements approved tasks; performs repository operations |
| **OpenCode** | Implements approved tasks; performs repository operations using GSD workflows |
| **Antigravity** | Implements approved tasks; leads UI and visual work |
| **GitHub Copilot** | Supports implementation agents with inline suggestions and code completion |
| **Jules** | Performs independent code and security audits; reviews security-critical changes |

### Assignment Flow

```
Human owner → Claude (approve architecture) → ChatGPT (write execution prompt)
     → Implementation agent (Codex / OpenCode / Antigravity)
     → Jules (audit, if security-critical)
     → Claude (review, if architectural impact)
     → Human owner (approve commit / merge)
```

---

## Agent Handoffs

### At Session Start — Every Agent Must:
1. Read `AGENTS.md` (operating rules and Git safety)
2. Read `MEMORY.md` (current project truths)
3. Read `.planning/STATE.md` (current phase and plan position)
4. Read the specific plan file for the current task (`.planning/phases/<phase>/<plan>.md`)
5. Read any docs listed as mandatory for the task type (see `AGENTS.md`)

### At Session End — Every Agent Must:
1. Update `.planning/STATE.md` to reflect actual progress
2. Update `MEMORY.md` if any project truths have changed
3. Update the relevant `docs/` files if the work changed documented facts
4. Report `git status` (staged, unstaged, untracked)
5. List what was done and what remains

### Context Handoff Package
When handing off to another agent, provide:
- Summary of work completed
- Files created or modified (with paths)
- Current `git status` output
- Any decisions made or questions raised
- Next step and which agent should handle it

---

## Execution Prompts

ChatGPT prepares execution prompts for implementation agents using GSD plan templates.

### Execution Prompt Structure
Each execution prompt must include:
- **Task reference:** Phase and plan ID (e.g., `01-03`)
- **Objective:** What must be achieved
- **Constraints:** What must not change
- **Mandatory reading:** Files the agent must read before starting
- **Deliverables:** Specific files or outcomes expected
- **Success criteria:** How to verify completion
- **Git instructions:** Exactly what to commit and how

GSD plan templates are in `.opencode/command/`. Use them as the base for all plan files.

---

## Code Reviews

### When a Review Is Required
- All implementation work before merging
- Always after Cerberus or signing code changes
- Always after changes to the calculator engine
- Always after changes to device fingerprinting

### Review Assignment
| Change Type | Reviewer |
|------------|---------|
| Calculator engine logic | Claude |
| Cerberus / licensing code | Jules + Claude |
| Signing and cryptographic code | Jules (mandatory) |
| UI / rendering changes | Antigravity lead + Claude |
| Documentation only | No formal review required |
| Architecture decisions | Claude (approval required before implementation) |

---

## Testing

Testing must pass before any commit to `main`. Mathematical correctness is non-negotiable.

| Area | Requirement |
|------|-------------|
| Calculator engine | Regression tests against Casio fx-991EX known results |
| Mathematical functions | Edge case tests: overflow, underflow, division by zero, complex expressions |
| Mode behaviour | Test degrees / radians / gradians switching |
| Licensing | Activation, expiry, grace period, tampering — all scenarios |
| UI interactions | Keypad behaviour regression; no changes to existing interactions |
| Installer | Clean install, upgrade, clean uninstall |

See `docs/TESTING.md` for the full testing strategy.

---

## Git Commits

### Commit Format — Conventional Commits

```
type(scope): short description

[optional body]
[optional footer]
```

**Types:** `feat`, `fix`, `docs`, `chore`, `refactor`, `test`, `style`, `ci`

**Scope examples:** `agents`, `memory`, `cerberus`, `engine`, `ui`, `installer`, `planning`, `docs`

**Examples:**
```
docs(agents): add AGENTS.md with universal agent instructions
docs(planning): add ROADMAP.md and STATE.md for Phase 1
feat(engine): implement expression parser with regression tests
fix(cerberus): correct grace period calculation off-by-one
```

### Commit Rules
- One logical change per commit — never bundle unrelated changes
- Never use `git add .` — stage files individually
- Always review `git diff --staged` before committing
- Never commit generated files, secrets, or private keys
- Always report proposed commits to the human owner before executing (unless the plan is marked `autonomous: true` and explicitly approved)

---

## Approval Requirements

| Action | Requires |
|--------|---------|
| Architecture decision | Claude explicit approval |
| Framework selection | Claude explicit approval |
| Security-critical code | Jules review before merge |
| Cerberus implementation | Phase 2 recovery complete + Claude approval |
| Breaking change to calculator behaviour | Claude approval + regression tests |
| Any commit to `main` | Human owner confirmation (or approved autonomous plan) |

---

## Documentation Updates

Every phase must maintain documentation currency:

| When | What to Update |
|------|---------------|
| Phase complete | `.planning/STATE.md`, `.planning/MILESTONES.md` |
| Project truth changes | `MEMORY.md` |
| New decision approved | `docs/DECISIONS.md` |
| Architecture change | `docs/ARCHITECTURE.md` |
| New dependency added | `docs/AUDIT.md` (dependency audit section) |
| Security finding | `docs/SECURITY.md` |
| Audit complete | `docs/AUDIT.md` (findings section) |
| Software shipped | `docs/CHANGELOG.md` |

---

## GSD Workflow Commands

The GSD framework (v1.42.3) provides structured workflow commands in `.opencode/command/`.

Before starting any multi-step task, check:
```
.opencode/command/
```
for relevant commands covering plan creation, state management, review workflows, and commit preparation.
