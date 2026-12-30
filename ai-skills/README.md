# AI Skills

Small, reusable Agent Skills: FastAPI, Angular, ASP.NET Core, code review, Git, and writing new skills.

## Install into a project
Needs a recent GitHub CLI with `gh skill`. Run from your project folder.

```bash
# Cursor, Codex, Copilot, Gemini CLI, Antigravity share .agents/skills
gh skill install /path/to/ai-skills --from-local --all --agent universal

# Claude Code
gh skill install /path/to/ai-skills --from-local --all --agent claude-code
```

After publishing, replace `/path/to/ai-skills --from-local` with `YOUR-USER/ai-skills`; `gh skill update` can then pull changes.
Without `gh`, copy the folders from `skills/` into `.agents/skills/` or `.claude/skills/`.

## Check
```bash
pip install pyyaml
python scripts/validate.py
```

The `docs` field points to official documentation for further reading.
