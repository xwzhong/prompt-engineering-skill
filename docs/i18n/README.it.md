<h1 align="center"><a href="https://github.com/xwzhong/prompt-engineering-skill">Prompt Engineering Skill</a></h1>

<p align="center">
  <a href="../../README.md">🇺🇸&nbsp;English</a> | <a href="../../README.zh-CN.md">🇨🇳&nbsp;简体中文</a> | <a href="README.zh-Hant.md">🇭🇰&nbsp;繁體中文</a> | <a href="README.ja.md">🇯🇵&nbsp;日本語</a> | <a href="README.es.md">🇪🇸&nbsp;Español</a> | <a href="README.de.md">🇩🇪&nbsp;Deutsch</a><br>
  <a href="README.fr.md">🇫🇷&nbsp;Français</a> | <a href="README.pt.md">🇧🇷&nbsp;Português</a> | <a href="README.ru.md">🇷🇺&nbsp;Русский</a> | <strong>🇮🇹&nbsp;Italiano</strong> | <a href="README.nl.md">🇳🇱&nbsp;Nederlands</a> | <a href="README.pl.md">🇵🇱&nbsp;Polski</a>
</p>

<p align="center">
  <a href="../../assets"><img src="https://img.shields.io/badge/languages-12-087F71" alt="12 languages"></a>
  <a href="https://github.com/xwzhong/prompt-engineering-skill/releases/tag/v2.0.0"><img src="https://img.shields.io/badge/version-2.0.0-4C6380" alt="v2.0.0"></a>
  <a href="../../SKILL.md"><img src="https://img.shields.io/badge/prompt-Markdown_%2B_XML-6756A4" alt="Markdown + XML"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-475569" alt="MIT"></a>
</p>

**Verifica cosa invia davvero il tuo backend al modello.**

Chiedi a Codex o Claude Code di scrivere prompt in italiano, separare istruzioni e dati con Markdown + XML e testare la richiesta finale offline. Il formato di risposta della tua applicazione rimane invariato.

## Avvio rapido

[Skills CLI](https://github.com/vercel-labs/skills) · Node.js 22.20+ · npm

```sh
npx skills add xwzhong/prompt-engineering-skill -g
```

[ZIP ↓](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill.zip) · Estrai la cartella in `~/.agents/skills/` per Codex o in `~/.claude/skills/` per Claude Code.

[Codex](https://developers.openai.com/codex/skills/) · `$prompt-engineering-skill`<br>
[Claude Code](https://code.claude.com/docs/en/skills) · `/prompt-engineering-skill`

```text
Controlla il mio classificatore di commenti. Mantieni i campi JSON e verifica cosa viene inviato quando un commento contiene un tag XML di chiusura.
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
