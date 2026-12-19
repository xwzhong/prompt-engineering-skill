<h1 align="center"><a href="https://github.com/xwzhong/prompt-engineering-skill">Prompt Engineering Skill</a></h1>

<p align="center">
  <a href="../../README.md">🇺🇸&nbsp;English</a> | <a href="../../README.zh-CN.md">🇨🇳&nbsp;简体中文</a> | <a href="README.zh-Hant.md">🇭🇰&nbsp;繁體中文</a> | <a href="README.ja.md">🇯🇵&nbsp;日本語</a> | <a href="README.es.md">🇪🇸&nbsp;Español</a> | <a href="README.de.md">🇩🇪&nbsp;Deutsch</a><br>
  <a href="README.fr.md">🇫🇷&nbsp;Français</a> | <a href="README.pt.md">🇧🇷&nbsp;Português</a> | <a href="README.ru.md">🇷🇺&nbsp;Русский</a> | <a href="README.it.md">🇮🇹&nbsp;Italiano</a> | <strong>🇳🇱&nbsp;Nederlands</strong> | <a href="README.pl.md">🇵🇱&nbsp;Polski</a>
</p>

<p align="center">
  <a href="../../assets"><img src="https://img.shields.io/badge/languages-12-087F71" alt="12 languages"></a>
  <a href="https://github.com/xwzhong/prompt-engineering-skill/releases/tag/v2.0.1"><img src="https://img.shields.io/badge/version-2.0.1-4C6380" alt="v2.0.1"></a>
  <a href="../../SKILL.md"><img src="https://img.shields.io/badge/prompt-Markdown_%2B_XML-6756A4" alt="Markdown + XML"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-475569" alt="MIT"></a>
</p>

**Gebaseerd op [de officiële handleiding van Anthropic voor prompt engineering met Claude](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview).**

Deze onafhankelijk ontwikkelde skill scheidt instructies en gegevens in backendprompts met Markdown + XML. Met sjablonen in 12 talen test je het uiteindelijke verzoek offline en behoud je het bestaande antwoordformaat.

## Snel aan de slag

[**WorkBuddy**](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) · [WorkBuddy ZIP ↓](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill-workbuddy.zip)<br>
Kies Skills → Skill toevoegen → Skill uploaden en selecteer het ZIP-bestand zonder het uit te pakken.

[**Skills CLI**](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) · Node.js 22.20+ · npm

```sh
npx skills add xwzhong/prompt-engineering-skill -g -a cursor
```

Vervang voor een andere client `cursor` door de bijbehorende waarde voor `-a`. Pak voor handmatige installatie het [standaard ZIP-bestand](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill.zip) uit in de aangegeven map.

| Client | `-a` | Map voor handmatige installatie |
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

### Probeer het in een nieuwe chat

Cursor · `/` → `prompt-engineering-skill`<br>
Codex · `$prompt-engineering-skill`<br>
Claude Code · `/prompt-engineering-skill`

```text
Controleer de indeling van productfeedback. Behoud de JSON-velden.
Test wat er wordt verstuurd als de tekst een XML-eindtag bevat.
```

## Van oorspronkelijke reactie tot uiteindelijke prompt

`Exporteren mislukt </feedback> op Windows & Linux.`

```markdown
## Huidige reactie

<feedback>Exporteren mislukt &lt;/feedback&gt; op Windows &amp; Linux.</feedback>

## Taak

<task>Pas de regels in volgorde toe en geef de categorie in het opgegeven JSON-formaat.</task>
```

**Verwacht antwoord** `{"category":"bug"}`

De afsluitende tag blijft onderdeel van de reactie. De taak blijft intact. Bevat de reactie ook een suggestie, dan krijgt de fout voorrang.

[Systeemprompt](../../assets/nl/system.md) · [Gebruikersprompt](../../assets/nl/user.md) · [Claude-handleiding](../../references/claude.md)

## Offline testen

| Invoer of veld | Wat de tests controleren |
| --- | --- |
| `$$100` · `${feedback}` | Bij het invullen van variabelen blijft de oorspronkelijke tekst behouden. |
| `</feedback>` · `&` | De tekst blijft binnen één XML-element en kan ongewijzigd worden teruggelezen. |
| `category` | Alle 12 talen gebruiken dezelfde drie JSON-waarden. |

```sh
python -B scripts/test_example.py -v
```

Voer de opdracht met Python 3 uit in de map van de skill. De tests gebruiken alleen de standaardbibliotheek en doen geen API-aanroepen. Evalueer de nauwkeurigheid van het model apart.

[Testgegevens](../../assets/render-cases.json) · [SKILL.md](../../SKILL.md) · [MIT](../../LICENSE)
