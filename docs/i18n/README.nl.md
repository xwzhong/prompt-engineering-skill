<h1 align="center"><a href="https://github.com/xwzhong/prompt-engineering-skill">Prompt Engineering Skill</a></h1>

<p align="center">
  <a href="../../README.md">🇺🇸&nbsp;English</a> | <a href="../../README.zh-CN.md">🇨🇳&nbsp;简体中文</a> | <a href="README.zh-Hant.md">🇭🇰&nbsp;繁體中文</a> | <a href="README.ja.md">🇯🇵&nbsp;日本語</a> | <a href="README.es.md">🇪🇸&nbsp;Español</a> | <a href="README.de.md">🇩🇪&nbsp;Deutsch</a><br>
  <a href="README.fr.md">🇫🇷&nbsp;Français</a> | <a href="README.pt.md">🇧🇷&nbsp;Português</a> | <a href="README.ru.md">🇷🇺&nbsp;Русский</a> | <a href="README.it.md">🇮🇹&nbsp;Italiano</a> | <strong>🇳🇱&nbsp;Nederlands</strong> | <a href="README.pl.md">🇵🇱&nbsp;Polski</a>
</p>

<p align="center">
  <a href="../../assets"><img src="https://img.shields.io/badge/languages-12-087F71" alt="12 languages"></a>
  <a href="https://github.com/xwzhong/prompt-engineering-skill/releases/tag/v2.0.0"><img src="https://img.shields.io/badge/version-2.0.0-4C6380" alt="v2.0.0"></a>
  <a href="../../SKILL.md"><img src="https://img.shields.io/badge/prompt-Markdown_%2B_XML-6756A4" alt="Markdown + XML"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-475569" alt="MIT"></a>
</p>

**Controleer wat je backend precies naar het model stuurt.**

Laat Codex of Claude Code Nederlandstalige prompts schrijven, instructies en gegevens scheiden met Markdown + XML en het uiteindelijke verzoek offline testen. Je toepassing houdt hetzelfde antwoordformaat.

## Snel aan de slag

[Skills CLI](https://github.com/vercel-labs/skills) · Node.js 22.20+ · npm

```sh
npx skills add xwzhong/prompt-engineering-skill -g
```

[ZIP ↓](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill.zip) · Pak de map uit in `~/.agents/skills/` voor Codex of `~/.claude/skills/` voor Claude Code.

[Codex](https://developers.openai.com/codex/skills/) · `$prompt-engineering-skill`<br>
[Claude Code](https://code.claude.com/docs/en/skills) · `/prompt-engineering-skill`

```text
Controleer mijn indeling van productfeedback. Behoud de JSON-velden en test wat er wordt verstuurd als een reactie een afsluitende XML-tag bevat.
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
