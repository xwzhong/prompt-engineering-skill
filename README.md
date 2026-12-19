<h1 align="center"><a href="https://github.com/xwzhong/prompt-engineering-skill">Prompt Engineering Skill</a></h1>

<p align="center">
  <strong>🇺🇸&nbsp;English</strong> | <a href="README.zh-CN.md">🇨🇳&nbsp;简体中文</a> | <a href="docs/i18n/README.zh-Hant.md">🇭🇰&nbsp;繁體中文</a> | <a href="docs/i18n/README.ja.md">🇯🇵&nbsp;日本語</a> | <a href="docs/i18n/README.es.md">🇪🇸&nbsp;Español</a> | <a href="docs/i18n/README.de.md">🇩🇪&nbsp;Deutsch</a><br>
  <a href="docs/i18n/README.fr.md">🇫🇷&nbsp;Français</a> | <a href="docs/i18n/README.pt.md">🇧🇷&nbsp;Português</a> | <a href="docs/i18n/README.ru.md">🇷🇺&nbsp;Русский</a> | <a href="docs/i18n/README.it.md">🇮🇹&nbsp;Italiano</a> | <a href="docs/i18n/README.nl.md">🇳🇱&nbsp;Nederlands</a> | <a href="docs/i18n/README.pl.md">🇵🇱&nbsp;Polski</a>
</p>

<p align="center">
  <a href="assets"><img src="https://img.shields.io/badge/languages-12-087F71" alt="12 languages"></a>
  <a href="https://github.com/xwzhong/prompt-engineering-skill/releases/tag/v2.0.0"><img src="https://img.shields.io/badge/version-2.0.0-4C6380" alt="v2.0.0"></a>
  <a href="SKILL.md"><img src="https://img.shields.io/badge/prompt-Markdown_%2B_XML-6756A4" alt="Markdown + XML"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-475569" alt="MIT"></a>
</p>

**See what your backend actually sends to the model.**

Ask Codex or Claude Code to write prompts in your language, separate instructions from data with Markdown + XML, and test the final request offline. Keep the response format your application already uses.

## Quick start

[Skills CLI](https://github.com/vercel-labs/skills) · Node.js 22.20+ · npm

```sh
npx skills add xwzhong/prompt-engineering-skill -g
```

[ZIP ↓](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill.zip) · Extract the folder into `~/.agents/skills/` for Codex or `~/.claude/skills/` for Claude Code.

[Codex](https://developers.openai.com/codex/skills/) · `$prompt-engineering-skill`<br>
[Claude Code](https://code.claude.com/docs/en/skills) · `/prompt-engineering-skill`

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
