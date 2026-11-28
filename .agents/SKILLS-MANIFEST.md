# Local Agent Skills — Install Manifest (MX-7140)

Installed: 2026-11-24
Scope: project-local only (`E:\FORGE\MX-714`)

Portable skills live in `.agents/skills/<skill-id>/SKILL.md`. Each skill directory
also carries the upstream `LICENSE` file. This manifest sits outside
`.agents/skills/` on purpose, so OpenCode does not treat it as a flat skill.

## Portable skills

| Skill | Source repository | Source path | Revision (commit) | License |
|---|---|---|---|---|
| `ponytail` | https://github.com/DietrichGebert/ponytail | `skills/ponytail/` | `ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10` (2026-11-22) | MIT |
| `python-type-safety` | https://github.com/wshobson/agents | `plugins/python-development/skills/python-type-safety/` | `c96b5f6552dba32e4492307493ee613581430715` (2026-11-24) | MIT |
| `python-testing-patterns` | https://github.com/wshobson/agents | `plugins/python-development/skills/python-testing-patterns/` | `c96b5f6552dba32e4492307493ee613581430715` (2026-11-24) | MIT |
| `python-packaging` | https://github.com/wshobson/agents | `plugins/python-development/skills/python-packaging/` | `c96b5f6552dba32e4492307493ee613581430715` (2026-11-24) | MIT |
| `python-performance-optimization` | https://github.com/wshobson/agents | `plugins/python-development/skills/python-performance-optimization/` | `c96b5f6552dba32e4492307493ee613581430715` (2026-11-24) | MIT |
| `code-review-excellence` | https://github.com/wshobson/agents | `plugins/developer-essentials/skills/code-review-excellence/` | `c96b5f6552dba32e4492307493ee613581430715` (2026-11-24) | MIT |
| `git-advanced-workflows` | https://github.com/wshobson/agents | `plugins/developer-essentials/skills/git-advanced-workflows/` | `c96b5f6552dba32e4492307493ee613581430715` (2026-11-24) | MIT |
| `systematic-debugging` | https://github.com/obra/superpowers | `skills/systematic-debugging/` | `22f0b463e7a5e579904dd6211a520321035526f7` (2026-11-03) | MIT |
| `test-driven-development` | https://github.com/obra/superpowers | `skills/test-driven-development/` | `22f0b463e7a5e579904dd6211a520321035526f7` (2026-11-03) | MIT |
| `audit-context-building` | https://github.com/trailofbits/skills | `plugins/audit-context-building/skills/audit-context-building/` | `149d7b21f4067765b82e67029730b42d228ef4b4` (2026-11-12) | CC BY-SA 4.0 |
| `differential-review` | https://github.com/trailofbits/skills | `plugins/differential-review/skills/differential-review/` | `149d7b21f4067765b82e67029730b42d228ef4b4` (2026-11-12) | CC BY-SA 4.0 |
| `supply-chain-risk-auditor` | https://github.com/trailofbits/skills | `plugins/supply-chain-risk-auditor/skills/supply-chain-risk-auditor/` | `149d7b21f4067765b82e67029730b42d228ef4b4` (2026-11-12) | CC BY-SA 4.0 |
| `package-python-exe` | https://github.com/AhmedMedani01/package-python-exe | `skills/package-python-exe/` | `392e1a43e6b6e2d8cdd264012b946eeea8d46e20` (2026-11-15) | MIT |

## GSD framework (OpenCode, project-local)

| Item | Value |
|---|---|
| Source repository | https://github.com/gsd-build/get-shit-done (archived; now https://github.com/open-gsd/gsd-core) |
| Install command | `npx get-shit-done-cc@latest --opencode --local` |
| Installed package | `get-shit-done-cc@1.42.3` (npm `latest`) |
| npm `gitHead` | `7dfeb7ad8acbd6febd2c8c6cf7d3dcb7d1aeb7b9` |
| Install location | `E:\FORGE\MX-714\.opencode\` |
| Contents | 67 commands, 33 agents, hooks, `get-shit-done/` core, SDK |
| Files written by installer | `.opencode/command/`, `.opencode/agents/`, `.opencode/get-shit-done/`, `.opencode/hooks/`, `.opencode/opencode.json`, `.opencode/package.json`, `.opencode/settings.json`, `.opencode/.gsd-profile`, `.opencode/gsd-file-manifest.json`, `.opencode/gsd-install-state.json` |

GSD is a framework, not a single skill, so its native `.opencode/` layout was
kept intact instead of being flattened into `.agents/skills/`.

> **Git Tracking Policy:** `.agents/SKILLS-MANIFEST.md` is tracked in Git as the reproducible source of truth for local tooling. Both `.agents/skills/` (13 third-party skills) and `.opencode/` (GSD v1.42.3 via `npx get-shit-done-cc@1.42.3 --opencode --local`) remain locally installed and are excluded from Git tracking via `.gitignore`.
