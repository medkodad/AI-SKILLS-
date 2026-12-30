<div align="center">

# AI Skills

**Small, focused Agent Skills you can reuse in any project.**

[![validate-skills](https://github.com/medkodad/ai-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/medkodad/ai-skills/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/format-Agent%20Skills-6f42c1)](https://agentskills.io/specification)

</div>

## Why

AI coding agents know the frameworks, but not your habits. Each skill is a short `SKILL.md` with the rules and checks to apply, loaded only when the task calls for it.

## Skills

| Skill | Category | Use it to |
|---|---|---|
| [`fastapi-api`](skills/fastapi-api/SKILL.md) | Backend | Build and fix FastAPI endpoints, models, auth and tests |
| [`aspnet-core`](skills/aspnet-core/SKILL.md) | Backend | Work on ASP.NET Core and EF Core apps |
| [`angular-app`](skills/angular-app/SKILL.md) | Frontend | Build components, services, routes and forms |
| [`code-review`](skills/code-review/SKILL.md) | Quality | Find bugs and security problems in a diff |
| [`git-workflow`](skills/git-workflow/SKILL.md) | Workflow | Prepare clean commits and pull requests |
| [`skill-writer`](skills/skill-writer/SKILL.md) | Meta | Turn a repeated task or mistake into a new skill |

## Quick start

With a recent [GitHub CLI](https://cli.github.com/), run this inside your project:

```bash
# Agents that share .agents/skills (Cursor, Codex, Copilot, Gemini CLI, Antigravity)
gh skill install medkodad/ai-skills --all --agent universal

# Claude Code
gh skill install medkodad/ai-skills --all --agent claude-code
```

Update later with `gh skill update`.

**Manual install:** copy the folders from `skills/` into your agent's skills directory, for example `.agents/skills/`, `.claude/skills/` or `.windsurf/skills/`.

## Usage

Just describe your task. Agents that support Agent Skills pick a skill from its description:

> Add a protected endpoint to update a user profile.

You can also name one: *“Use the code-review skill on my branch.”*

## Structure

```text
ai-skills/
├── skills/<name>/SKILL.md   # one folder per skill
├── scripts/validate.py      # format checks
├── .github/workflows/       # CI
├── LICENSE
└── README.md
```

## Contributing

1. Create `skills/<name>/SKILL.md` (the `skill-writer` skill can help).
2. Make the description say what the skill does and when to use it.
3. Run the checks:

```bash
pip install pyyaml
python scripts/validate.py
```

4. Open a pull request.

## Security

Read a skill before installing it: it gives instructions to an agent that may run commands. Never put secrets in a skill.

## License

[MIT](LICENSE) © Mohammed Kodad
