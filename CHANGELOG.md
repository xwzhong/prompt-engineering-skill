# Release notes

Increment the rightmost version number for each routine release, for example `v2.0.0` → `v2.0.1` → `v2.0.2`. Keep published tags intact. Add the newest entry first and update the version badges in all 12 READMEs.

Run `python -B tools/package.py` before tagging. It checks the version, builds both ZIPs from the same skill, tests each extracted copy and writes `dist/SHA256SUMS`. Attach both archives and the checksum file to the matching GitHub release.

## v2.0.1

- Link directly to [Anthropic’s Claude prompt engineering guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) in every language. The Markdown + XML requirement belongs to this independent project.
- Add installation instructions for Cursor, Codex, Claude Code, GitHub Copilot, Gemini CLI, OpenCode, CodeBuddy, Trae and Trae CN via the [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).
- Add a separate [WorkBuddy upload](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) with [bilingual metadata](https://open.workbuddy.cn/docs/skill), all 12 template pairs and the same offline tests.

## v2.0.0

- Rename the skill to `prompt-engineering-skill` and add localized documentation and templates for 12 languages.

## v1.0.0

- Publish the first backend prompt templates and offline request checks.
