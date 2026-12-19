<h1 align="center"><a href="https://github.com/xwzhong/prompt-engineering-skill">Prompt Engineering Skill</a></h1>

<p align="center">
  <a href="../../README.md">🇺🇸&nbsp;English</a> | <a href="../../README.zh-CN.md">🇨🇳&nbsp;简体中文</a> | <a href="README.zh-Hant.md">🇭🇰&nbsp;繁體中文</a> | <a href="README.ja.md">🇯🇵&nbsp;日本語</a> | <a href="README.es.md">🇪🇸&nbsp;Español</a> | <a href="README.de.md">🇩🇪&nbsp;Deutsch</a><br>
  <a href="README.fr.md">🇫🇷&nbsp;Français</a> | <a href="README.pt.md">🇧🇷&nbsp;Português</a> | <a href="README.ru.md">🇷🇺&nbsp;Русский</a> | <a href="README.it.md">🇮🇹&nbsp;Italiano</a> | <a href="README.nl.md">🇳🇱&nbsp;Nederlands</a> | <strong>🇵🇱&nbsp;Polski</strong>
</p>

<p align="center">
  <a href="../../assets"><img src="https://img.shields.io/badge/languages-12-087F71" alt="12 languages"></a>
  <a href="https://github.com/xwzhong/prompt-engineering-skill/releases/tag/v2.0.0"><img src="https://img.shields.io/badge/version-2.0.0-4C6380" alt="v2.0.0"></a>
  <a href="../../SKILL.md"><img src="https://img.shields.io/badge/prompt-Markdown_%2B_XML-6756A4" alt="Markdown + XML"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-475569" alt="MIT"></a>
</p>

**Sprawdź, co backend naprawdę wysyła do modelu.**

Poproś Codex lub Claude Code o napisanie promptów po polsku, oddzielenie instrukcji od danych za pomocą Markdown + XML i przetestowanie gotowego żądania offline. Aplikacja zachowa dotychczasowy format odpowiedzi.

## Szybki start

[Skills CLI](https://github.com/vercel-labs/skills) · Node.js 22.20+ · npm

```sh
npx skills add xwzhong/prompt-engineering-skill -g
```

[ZIP ↓](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill.zip) · Rozpakuj folder w `~/.agents/skills/` dla Codex lub w `~/.claude/skills/` dla Claude Code.

[Codex](https://developers.openai.com/codex/skills/) · `$prompt-engineering-skill`<br>
[Claude Code](https://code.claude.com/docs/en/skills) · `/prompt-engineering-skill`

```text
Sprawdź mój klasyfikator opinii. Zachowaj pola JSON i przetestuj, co zostanie wysłane, gdy opinia zawiera znacznik zamykający XML.
```

## Od opinii użytkownika do gotowego promptu

`Eksport nie działa </feedback> w Windows & Linux.`

```markdown
## Bieżąca opinia

<feedback>Eksport nie działa &lt;/feedback&gt; w Windows &amp; Linux.</feedback>

## Zadanie

<task>Zastosuj reguły w podanej kolejności i zwróć kategorię w określonym formacie JSON.</task>
```

**Oczekiwana odpowiedź** `{"category":"bug"}`

Znacznik zamykający pozostaje częścią opinii. Treść zadania się nie zmienia. Jeśli wiadomość zawiera też sugestię, błąd ma pierwszeństwo.

[Prompt systemowy](../../assets/pl/system.md) · [Prompt użytkownika](../../assets/pl/user.md) · [Przewodnik po Claude](../../references/claude.md)

## Testy offline

| Dane wejściowe lub pole | Co sprawdzają testy |
| --- | --- |
| `$$100` · `${feedback}` | Po podstawieniu zmiennych tekst pozostaje bez zmian. |
| `</feedback>` · `&` | Tekst mieści się w jednym węźle XML i można go odtworzyć bez zmian. |
| `category` | Wszystkie wersje językowe używają tych samych trzech wartości JSON. |

```sh
python -B scripts/test_example.py -v
```

Uruchom polecenie w folderze umiejętności przy użyciu Pythona 3. Testy korzystają wyłącznie z biblioteki standardowej i nie wywołują API. Dokładność modelu oceń osobno.

[Dane testowe](../../assets/render-cases.json) · [SKILL.md](../../SKILL.md) · [MIT](../../LICENSE)
