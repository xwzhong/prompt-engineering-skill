<h1 align="center"><a href="https://github.com/xwzhong/prompt-engineering-skill">Prompt Engineering Skill</a></h1>

<p align="center">
  <a href="../../README.md">🇺🇸&nbsp;English</a> | <a href="../../README.zh-CN.md">🇨🇳&nbsp;简体中文</a> | <a href="README.zh-Hant.md">🇭🇰&nbsp;繁體中文</a> | <a href="README.ja.md">🇯🇵&nbsp;日本語</a> | <strong>🇪🇸&nbsp;Español</strong> | <a href="README.de.md">🇩🇪&nbsp;Deutsch</a><br>
  <a href="README.fr.md">🇫🇷&nbsp;Français</a> | <a href="README.pt.md">🇧🇷&nbsp;Português</a> | <a href="README.ru.md">🇷🇺&nbsp;Русский</a> | <a href="README.it.md">🇮🇹&nbsp;Italiano</a> | <a href="README.nl.md">🇳🇱&nbsp;Nederlands</a> | <a href="README.pl.md">🇵🇱&nbsp;Polski</a>
</p>

<p align="center">
  <a href="../../assets"><img src="https://img.shields.io/badge/languages-12-087F71" alt="12 languages"></a>
  <a href="https://github.com/xwzhong/prompt-engineering-skill/releases/tag/v2.0.1"><img src="https://img.shields.io/badge/version-2.0.1-4C6380" alt="v2.0.1"></a>
  <a href="../../SKILL.md"><img src="https://img.shields.io/badge/prompt-Markdown_%2B_XML-6756A4" alt="Markdown + XML"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-475569" alt="MIT"></a>
</p>

**Basada en la [guía oficial de Anthropic sobre ingeniería de prompts para Claude](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview).**

Esta habilidad independiente separa instrucciones y datos con Markdown + XML en los prompts del backend. Incluye plantillas en 12 idiomas para probar la solicitud final sin conexión y conservar el formato de respuesta de tu aplicación.

## Inicio rápido

[**WorkBuddy**](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) · [WorkBuddy ZIP ↓](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill-workbuddy.zip)<br>
En Habilidades → Añadir habilidad → Subir habilidad, selecciona el ZIP sin descomprimirlo.

[**Skills CLI**](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) · Node.js 22.20+ · npm

```sh
npx skills add xwzhong/prompt-engineering-skill -g -a cursor
```

Para otro cliente, sustituye `cursor` por el valor de `-a` de la tabla. Para instalar a mano, extrae el [ZIP estándar](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill.zip) en el directorio indicado.

| Cliente | `-a` | Directorio de instalación manual |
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

### Pruébalo en un chat nuevo

Cursor · `/` → `prompt-engineering-skill`<br>
Codex · `$prompt-engineering-skill`<br>
Claude Code · `/prompt-engineering-skill`

```text
Revisa mi clasificador de comentarios. Mantén los campos JSON.
Prueba qué se envía si el texto contiene una etiqueta de cierre XML.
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
