<h1 align="center"><a href="https://github.com/xwzhong/prompt-engineering-skill">Prompt Engineering Skill</a></h1>

<p align="center">
  <a href="../../README.md">🇺🇸&nbsp;English</a> | <a href="../../README.zh-CN.md">🇨🇳&nbsp;简体中文</a> | <a href="README.zh-Hant.md">🇭🇰&nbsp;繁體中文</a> | <a href="README.ja.md">🇯🇵&nbsp;日本語</a> | <a href="README.es.md">🇪🇸&nbsp;Español</a> | <strong>🇩🇪&nbsp;Deutsch</strong><br>
  <a href="README.fr.md">🇫🇷&nbsp;Français</a> | <a href="README.pt.md">🇧🇷&nbsp;Português</a> | <a href="README.ru.md">🇷🇺&nbsp;Русский</a> | <a href="README.it.md">🇮🇹&nbsp;Italiano</a> | <a href="README.nl.md">🇳🇱&nbsp;Nederlands</a> | <a href="README.pl.md">🇵🇱&nbsp;Polski</a>
</p>

<p align="center">
  <a href="../../assets"><img src="https://img.shields.io/badge/languages-12-087F71" alt="12 languages"></a>
  <a href="https://github.com/xwzhong/prompt-engineering-skill/releases/tag/v2.0.0"><img src="https://img.shields.io/badge/version-2.0.0-4C6380" alt="v2.0.0"></a>
  <a href="../../SKILL.md"><img src="https://img.shields.io/badge/prompt-Markdown_%2B_XML-6756A4" alt="Markdown + XML"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-475569" alt="MIT"></a>
</p>

**Prüfe, was dein Backend tatsächlich an das Modell sendet.**

Mit Codex oder Claude Code erstellst du deutschsprachige Prompts, trennst Anweisungen und Daten mit Markdown + XML und testest die fertige Anfrage offline. Das Antwortformat deiner Anwendung bleibt erhalten.

## Schnellstart

[Skills CLI](https://github.com/vercel-labs/skills) · Node.js 22.20+ · npm

```sh
npx skills add xwzhong/prompt-engineering-skill -g
```

[ZIP ↓](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill.zip) · Entpacke den Ordner für Codex nach `~/.agents/skills/` oder für Claude Code nach `~/.claude/skills/`.

[Codex](https://developers.openai.com/codex/skills/) · `$prompt-engineering-skill`<br>
[Claude Code](https://code.claude.com/docs/en/skills) · `/prompt-engineering-skill`

```text
Prüfe meine Klassifizierung von Rückmeldungen. Behalte die JSON-Felder bei und teste, was bei einem schließenden XML-Tag im Text gesendet wird.
```

## Von der Rückmeldung zum fertigen Prompt

`Der Export scheitert </feedback> unter Windows & Linux.`

```markdown
## Aktuelle Rückmeldung

<feedback>Der Export scheitert &lt;/feedback&gt; unter Windows &amp; Linux.</feedback>

## Aufgabe

<task>Prüfe die Regeln der Reihe nach und gib die Kategorie im angegebenen JSON-Format zurück.</task>
```

**Erwartete Antwort** `{"category":"bug"}`

Das schließende Tag bleibt Teil der Rückmeldung. Die Aufgabe bleibt unverändert. Enthält die Nachricht auch einen Vorschlag, hat die Fehlermeldung Vorrang.

[Systemprompt](../../assets/de/system.md) · [Benutzerprompt](../../assets/de/user.md) · [Claude-Leitfaden](../../references/claude.md)

## Offline testen

| Eingabe oder Feld | Was geprüft wird |
| --- | --- |
| `$$100` · `${feedback}` | Der eingegebene Text bleibt bei der Ersetzung unverändert. |
| `</feedback>` · `&` | Der Text bleibt in einem XML-Knoten und lässt sich vollständig wiederherstellen. |
| `category` | Alle 12 Sprachen verwenden dieselben drei JSON-Werte. |

```sh
python -B scripts/test_example.py -v
```

Führe den Befehl im Skill-Ordner mit Python 3 aus. Die Tests verwenden nur die Standardbibliothek und rufen keine API auf. Die Modellgenauigkeit wird separat geprüft.

[Testdaten](../../assets/render-cases.json) · [SKILL.md](../../SKILL.md) · [MIT](../../LICENSE)
