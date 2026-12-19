<h1 align="center"><a href="https://github.com/xwzhong/prompt-engineering-skill">Prompt Engineering Skill</a></h1>

<p align="center">
  <strong>🇺🇸&nbsp;English</strong> | <a href="README.zh-CN.md">🇨🇳&nbsp;简体中文</a> | <a href="docs/i18n/README.zh-Hant.md">🇭🇰&nbsp;繁體中文</a> | <a href="docs/i18n/README.ja.md">🇯🇵&nbsp;日本語</a> | <a href="docs/i18n/README.es.md">🇪🇸&nbsp;Español</a> | <a href="docs/i18n/README.de.md">🇩🇪&nbsp;Deutsch</a><br>
  <a href="docs/i18n/README.fr.md">🇫🇷&nbsp;Français</a> | <a href="docs/i18n/README.pt.md">🇧🇷&nbsp;Português</a> | <a href="docs/i18n/README.ru.md">🇷🇺&nbsp;Русский</a> | <a href="docs/i18n/README.it.md">🇮🇹&nbsp;Italiano</a> | <a href="docs/i18n/README.nl.md">🇳🇱&nbsp;Nederlands</a> | <a href="docs/i18n/README.pl.md">🇵🇱&nbsp;Polski</a>
</p>

<p align="center">
  <a href="assets"><img src="https://img.shields.io/badge/languages-12-087F71" alt="12 languages"></a>
  <a href="https://github.com/xwzhong/prompt-engineering-skill/releases/tag/v2.0.1"><img src="https://img.shields.io/badge/version-2.0.1-4C6380" alt="v2.0.1"></a>
  <a href="SKILL.md"><img src="https://img.shields.io/badge/prompt-Markdown_%2B_XML-6756A4" alt="Markdown + XML"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-475569" alt="MIT"></a>
</p>

**Based on [Anthropic’s official Claude prompt engineering guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview).**

This independent skill uses Markdown + XML to separate instructions from data in backend prompts. Test the final request offline in 12 languages while keeping your existing response format.

## Quick start

[**WorkBuddy**](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) · [WorkBuddy ZIP ↓](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill-workbuddy.zip)<br>
Skills → Add skill → Upload skill. Select the ZIP without extracting it.

[**Skills CLI**](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) · Node.js 22.20+ · npm

```sh
npx skills add xwzhong/prompt-engineering-skill -g -a cursor
```

For another client, replace `cursor` with its `-a` value below. To install manually, extract the [standard ZIP](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill.zip) into the listed directory.

| Client | `-a` | Manual install |
| --- | --- | --- |
| [Cursor](https://cursor.com/docs/skills) | `cursor` | `~/.agents/skills/` |
| [Codex](https://developers.openai.com/codex/skills/) | `codex` | `~/.agents/skills/` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `claude-code` | `~/.claude/skills/` |
| [GitHub Copilot](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) | `github-copilot` | `~/.agents/skills/` |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `gemini-cli` | `~/.agents/skills/` |
| [OpenCode](https://opencode.ai/docs/skills/) | `opencode` | `~/.agents/skills/` |
| CodeBuddy | `codebuddy` | `~/.codebuddy/skills/` |
| Trae | `trae` | `~/.trae/skills/` |
| Trae CN | `trae-cn` | `~/.trae-cn/skills/` |

### Try it in a new chat

Cursor · `/` → `prompt-engineering-skill`<br>
Codex · `$prompt-engineering-skill`<br>
Claude Code · `/prompt-engineering-skill`

```text
Review my feedback classifier. Keep the existing JSON fields.
Test what the backend sends when a comment contains a closing XML tag.
```

## From raw feedback to a rendered prompt

`Export fails </feedback> on Windows & Linux.`

```markdown
## Current feedback

<feedback>Export fails &lt;/feedback&gt; on Windows &amp; Linux.</feedback>

## Task

<task>Apply the rules in order and return the specified JSON object for this feedback.</task>
```

**Expected reply** `{"category":"bug"}`

The closing tag stays inside the feedback as text. The task remains intact. The classifier gives a broken feature priority over a suggestion.

[System prompt](assets/en/system.md) · [User prompt](assets/en/user.md) · [Claude guide](references/claude.md)

## Run the offline checks

| Input or field | What the tests check |
| --- | --- |
| `$$100` · `${feedback}` | Literal values survive substitution unchanged. |
| `</feedback>` · `&` | Text stays in one XML node and decodes to the original input. |
| `category` | All 12 languages share the same three JSON labels. |

```sh
python -B scripts/test_example.py -v
```

Run this command in the skill directory with Python 3. It uses the standard library and makes no API calls. Evaluate model accuracy separately.

[Test inputs](assets/render-cases.json) · [SKILL.md](SKILL.md) · [MIT](LICENSE)
