<h1 align="center"><a href="https://github.com/xwzhong/prompt-engineering-skill">Prompt Engineering Skill</a></h1>

<p align="center">
  <a href="../../README.md">🇺🇸&nbsp;English</a> | <a href="../../README.zh-CN.md">🇨🇳&nbsp;简体中文</a> | <a href="README.zh-Hant.md">🇭🇰&nbsp;繁體中文</a> | <a href="README.ja.md">🇯🇵&nbsp;日本語</a> | <a href="README.es.md">🇪🇸&nbsp;Español</a> | <a href="README.de.md">🇩🇪&nbsp;Deutsch</a><br>
  <a href="README.fr.md">🇫🇷&nbsp;Français</a> | <a href="README.pt.md">🇧🇷&nbsp;Português</a> | <strong>🇷🇺&nbsp;Русский</strong> | <a href="README.it.md">🇮🇹&nbsp;Italiano</a> | <a href="README.nl.md">🇳🇱&nbsp;Nederlands</a> | <a href="README.pl.md">🇵🇱&nbsp;Polski</a>
</p>

<p align="center">
  <a href="../../assets"><img src="https://img.shields.io/badge/languages-12-087F71" alt="12 languages"></a>
  <a href="https://github.com/xwzhong/prompt-engineering-skill/releases/tag/v2.0.1"><img src="https://img.shields.io/badge/version-2.0.1-4C6380" alt="v2.0.1"></a>
  <a href="../../SKILL.md"><img src="https://img.shields.io/badge/prompt-Markdown_%2B_XML-6756A4" alt="Markdown + XML"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-475569" alt="MIT"></a>
</p>

**На основе [официального руководства Anthropic по составлению промптов для Claude](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview).**

Этот независимый навык разделяет инструкции и данные в серверных промптах с помощью Markdown + XML. Шаблоны на 12 языках позволяют проверить итоговый запрос без подключения к сети и сохранить формат ответа приложения.

## Быстрый старт

[**WorkBuddy**](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) · [WorkBuddy ZIP ↓](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill-workbuddy.zip)<br>
Выберите «Навыки → Добавить навык → Загрузить навык» и укажите ZIP-файл, не распаковывая его.

[**Skills CLI**](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) · Node.js 22.20+ · npm

```sh
npx skills add xwzhong/prompt-engineering-skill -g -a cursor
```

Для другого клиента замените `cursor` значением `-a` из таблицы. Для ручной установки распакуйте [стандартный ZIP](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill.zip) в указанный каталог.

| Клиент | `-a` | Каталог для ручной установки |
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

### Попробуйте в новом чате

Cursor · `/` → `prompt-engineering-skill`<br>
Codex · `$prompt-engineering-skill`<br>
Claude Code · `/prompt-engineering-skill`

```text
Проверь классификатор отзывов. Сохрани поля JSON.
Покажи, что отправляется модели, если в отзыве есть закрывающий тег XML.
```

## От исходного отзыва до готового промпта

`Экспорт не работает </feedback> в Windows & Linux.`

```markdown
## Текущий отзыв

<feedback>Экспорт не работает &lt;/feedback&gt; в Windows &amp; Linux.</feedback>

## Задача

<task>Примени правила по порядку и верни категорию в указанном формате JSON.</task>
```

**Ожидаемый ответ** `{"category":"bug"}`

Закрывающий тег остаётся частью отзыва. Текст задания не меняется. Если автор ещё и предлагает улучшение, ошибка имеет приоритет.

[Системный промпт](../../assets/ru/system.md) · [Промпт пользователя](../../assets/ru/user.md) · [Руководство по Claude](../../references/claude.md)

## Локальные тесты

| Входные данные или поле | Что проверяют тесты |
| --- | --- |
| `$$100` · `${feedback}` | При подстановке исходный текст сохраняется без изменений. |
| `</feedback>` · `&` | Текст остаётся в одном узле XML и восстанавливается без потерь. |
| `category` | Во всех 12 языках используются одни и те же три значения JSON. |

```sh
python -B scripts/test_example.py -v
```

Выполните команду в папке навыка с помощью Python 3. Тесты используют только стандартную библиотеку без вызовов API. Точность модели оценивается отдельно.

[Тестовые данные](../../assets/render-cases.json) · [SKILL.md](../../SKILL.md) · [MIT](../../LICENSE)
