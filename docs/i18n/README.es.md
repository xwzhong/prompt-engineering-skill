<h1 align="center"><a href="https://github.com/xwzhong/prompt-engineering-skill">Prompt Engineering Skill</a></h1>

<p align="center">
  <a href="../../README.md">🇺🇸&nbsp;English</a> | <a href="../../README.zh-CN.md">🇨🇳&nbsp;简体中文</a> | <a href="README.zh-Hant.md">🇭🇰&nbsp;繁體中文</a> | <a href="README.ja.md">🇯🇵&nbsp;日本語</a> | <strong>🇪🇸&nbsp;Español</strong> | <a href="README.de.md">🇩🇪&nbsp;Deutsch</a><br>
  <a href="README.fr.md">🇫🇷&nbsp;Français</a> | <a href="README.pt.md">🇧🇷&nbsp;Português</a> | <a href="README.ru.md">🇷🇺&nbsp;Русский</a> | <a href="README.it.md">🇮🇹&nbsp;Italiano</a> | <a href="README.nl.md">🇳🇱&nbsp;Nederlands</a> | <a href="README.pl.md">🇵🇱&nbsp;Polski</a>
</p>

<p align="center">
  <a href="../../assets"><img src="https://img.shields.io/badge/languages-12-087F71" alt="12 languages"></a>
  <a href="https://github.com/xwzhong/prompt-engineering-skill/releases/tag/v2.0.0"><img src="https://img.shields.io/badge/version-2.0.0-4C6380" alt="v2.0.0"></a>
  <a href="../../SKILL.md"><img src="https://img.shields.io/badge/prompt-Markdown_%2B_XML-6756A4" alt="Markdown + XML"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-475569" alt="MIT"></a>
</p>

**Comprueba qué envía tu aplicación al modelo.**

Pide a Codex o Claude Code que redacte prompts en español, separe las instrucciones de los datos con Markdown + XML y pruebe la petición final sin conexión. Conserva el formato de respuesta de tu aplicación.

## Inicio rápido

[Skills CLI](https://github.com/vercel-labs/skills) · Node.js 22.20+ · npm

```sh
npx skills add xwzhong/prompt-engineering-skill -g
```

[ZIP ↓](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill.zip) · Extrae la carpeta en `~/.agents/skills/` para Codex o en `~/.claude/skills/` para Claude Code.

[Codex](https://developers.openai.com/codex/skills/) · `$prompt-engineering-skill`<br>
[Claude Code](https://code.claude.com/docs/en/skills) · `/prompt-engineering-skill`

```text
Revisa mi clasificador de comentarios. Mantén los campos JSON y prueba qué se envía si un comentario contiene una etiqueta de cierre XML.
```

## Del comentario original al prompt final

`La exportación falla </feedback> en Windows & Linux.`

```markdown
## Comentario actual

<feedback>La exportación falla &lt;/feedback&gt; en Windows &amp; Linux.</feedback>

## Tarea

<task>Aplica las reglas en orden y devuelve la clasificación en el formato JSON indicado.</task>
```

**Respuesta esperada** `{"category":"bug"}`

La etiqueta de cierre sigue siendo parte del comentario. La tarea queda intacta. Si el mensaje también incluye una sugerencia, el fallo tiene prioridad.

[Prompt del sistema](../../assets/es/system.md) · [Prompt del usuario](../../assets/es/user.md) · [Guía de Claude](../../references/claude.md)

## Pruebas sin conexión

| Entrada o campo | Qué se comprueba |
| --- | --- |
| `$$100` · `${feedback}` | Los valores literales se conservan tras la sustitución. |
| `</feedback>` · `&` | El texto queda en un único nodo XML y se recupera sin cambios. |
| `category` | Los 12 idiomas comparten las mismas tres etiquetas JSON. |

```sh
python -B scripts/test_example.py -v
```

Ejecuta el comando en la carpeta de la skill con Python 3. Solo usa la biblioteca estándar y no realiza llamadas a la API. Evalúa la precisión del modelo por separado.

[Datos de prueba](../../assets/render-cases.json) · [SKILL.md](../../SKILL.md) · [MIT](../../LICENSE)
