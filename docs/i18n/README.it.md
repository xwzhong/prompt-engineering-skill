<h1 align="center"><a href="https://github.com/xwzhong/prompt-engineering-skill">Prompt Engineering Skill</a></h1>

<p align="center">
  <a href="../../README.md">🇺🇸&nbsp;English</a> | <a href="../../README.zh-CN.md">🇨🇳&nbsp;简体中文</a> | <a href="README.zh-Hant.md">🇭🇰&nbsp;繁體中文</a> | <a href="README.ja.md">🇯🇵&nbsp;日本語</a> | <a href="README.es.md">🇪🇸&nbsp;Español</a> | <a href="README.de.md">🇩🇪&nbsp;Deutsch</a><br>
  <a href="README.fr.md">🇫🇷&nbsp;Français</a> | <a href="README.pt.md">🇧🇷&nbsp;Português</a> | <a href="README.ru.md">🇷🇺&nbsp;Русский</a> | <strong>🇮🇹&nbsp;Italiano</strong> | <a href="README.nl.md">🇳🇱&nbsp;Nederlands</a> | <a href="README.pl.md">🇵🇱&nbsp;Polski</a>
</p>

<p align="center">
  <a href="../../assets"><img src="https://img.shields.io/badge/languages-12-087F71" alt="12 languages"></a>
  <a href="https://github.com/xwzhong/prompt-engineering-skill/releases/tag/v2.0.1"><img src="https://img.shields.io/badge/version-2.0.1-4C6380" alt="v2.0.1"></a>
  <a href="../../SKILL.md"><img src="https://img.shields.io/badge/prompt-Markdown_%2B_XML-6756A4" alt="Markdown + XML"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-475569" alt="MIT"></a>
</p>

**Basata sulla [guida ufficiale di Anthropic al prompt engineering per Claude](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview).**

Questa skill indipendente separa le istruzioni dai dati nei prompt del backend con Markdown + XML. Usa i modelli in 12 lingue per verificare la richiesta finale offline e mantenere il formato di risposta dell’applicazione.

## Avvio rapido

[**WorkBuddy**](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) · [WorkBuddy ZIP ↓](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill-workbuddy.zip)<br>
In Skill → Aggiungi skill → Carica skill, seleziona il file ZIP senza estrarlo.

[**Skills CLI**](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) · Node.js 22.20+ · npm

```sh
npx skills add xwzhong/prompt-engineering-skill -g -a cursor
```

Per un altro client, sostituisci `cursor` con il valore di `-a` indicato nella tabella. Per l’installazione manuale, estrai lo [ZIP standard](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill.zip) nella cartella indicata.

| Client | `-a` | Cartella di installazione manuale |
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

### Prova in una nuova chat

Cursor · `/` → `prompt-engineering-skill`<br>
Codex · `$prompt-engineering-skill`<br>
Claude Code · `/prompt-engineering-skill`

```text
Controlla il classificatore di commenti. Mantieni i campi JSON.
Verifica cosa viene inviato se il testo contiene un tag XML di chiusura.
```

## Dal commento originale al prompt finale

`L’esportazione fallisce </feedback> su Windows & Linux.`

```markdown
## Commento attuale

<feedback>L’esportazione fallisce &lt;/feedback&gt; su Windows &amp; Linux.</feedback>

## Compito

<task>Applica le regole nell’ordine indicato e restituisci la categoria nel formato JSON richiesto.</task>
```

**Risposta prevista** `{"category":"bug"}`

Il tag di chiusura resta parte del commento. Il compito rimane invariato. Se il messaggio contiene anche un suggerimento, il guasto ha la precedenza.

[Prompt di sistema](../../assets/it/system.md) · [Prompt utente](../../assets/it/user.md) · [Guida a Claude](../../references/claude.md)

## Test offline

| Input o campo | Cosa verificano i test |
| --- | --- |
| `$$100` · `${feedback}` | La sostituzione mantiene il testo originale. |
| `</feedback>` · `&` | Il testo rimane in un unico nodo XML e si recupera senza modifiche. |
| `category` | Le 12 lingue condividono gli stessi tre valori JSON. |

```sh
python -B scripts/test_example.py -v
```

Esegui il comando nella cartella della skill con Python 3. I test usano solo la libreria standard senza chiamate API. Valuta a parte la precisione del modello.

[Dati di prova](../../assets/render-cases.json) · [SKILL.md](../../SKILL.md) · [MIT](../../LICENSE)
