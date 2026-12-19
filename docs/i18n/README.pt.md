<h1 align="center"><a href="https://github.com/xwzhong/prompt-engineering-skill">Prompt Engineering Skill</a></h1>

<p align="center">
  <a href="../../README.md">🇺🇸&nbsp;English</a> | <a href="../../README.zh-CN.md">🇨🇳&nbsp;简体中文</a> | <a href="README.zh-Hant.md">🇭🇰&nbsp;繁體中文</a> | <a href="README.ja.md">🇯🇵&nbsp;日本語</a> | <a href="README.es.md">🇪🇸&nbsp;Español</a> | <a href="README.de.md">🇩🇪&nbsp;Deutsch</a><br>
  <a href="README.fr.md">🇫🇷&nbsp;Français</a> | <strong>🇧🇷&nbsp;Português</strong> | <a href="README.ru.md">🇷🇺&nbsp;Русский</a> | <a href="README.it.md">🇮🇹&nbsp;Italiano</a> | <a href="README.nl.md">🇳🇱&nbsp;Nederlands</a> | <a href="README.pl.md">🇵🇱&nbsp;Polski</a>
</p>

<p align="center">
  <a href="../../assets"><img src="https://img.shields.io/badge/languages-12-087F71" alt="12 languages"></a>
  <a href="https://github.com/xwzhong/prompt-engineering-skill/releases/tag/v2.0.0"><img src="https://img.shields.io/badge/version-2.0.0-4C6380" alt="v2.0.0"></a>
  <a href="../../SKILL.md"><img src="https://img.shields.io/badge/prompt-Markdown_%2B_XML-6756A4" alt="Markdown + XML"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-475569" alt="MIT"></a>
</p>

**Confira o que o seu backend realmente envia ao modelo.**

Peça ao Codex ou ao Claude Code para escrever prompts em português, separar instruções e dados com Markdown + XML e testar a requisição final offline. Sua aplicação mantém o formato de resposta que já usa.

## Início rápido

[Skills CLI](https://github.com/vercel-labs/skills) · Node.js 22.20+ · npm

```sh
npx skills add xwzhong/prompt-engineering-skill -g
```

[ZIP ↓](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill.zip) · Extraia a pasta em `~/.agents/skills/` para o Codex ou em `~/.claude/skills/` para o Claude Code.

[Codex](https://developers.openai.com/codex/skills/) · `$prompt-engineering-skill`<br>
[Claude Code](https://code.claude.com/docs/en/skills) · `/prompt-engineering-skill`

```text
Revise meu classificador de comentários. Mantenha os campos JSON e teste o que é enviado quando o texto contém uma tag XML de fechamento.
```

## Do comentário original ao prompt final

`A exportação falha </feedback> no Windows & Linux.`

```markdown
## Comentário atual

<feedback>A exportação falha &lt;/feedback&gt; no Windows &amp; Linux.</feedback>

## Tarefa

<task>Aplique as regras na ordem indicada e retorne a categoria no formato JSON solicitado.</task>
```

**Resposta esperada** `{"category":"bug"}`

A tag de fechamento continua no texto do comentário. A tarefa permanece intacta. Se a mensagem também trouxer uma sugestão, a falha tem prioridade.

[Prompt do sistema](../../assets/pt/system.md) · [Prompt do usuário](../../assets/pt/user.md) · [Guia do Claude](../../references/claude.md)

## Testes offline

| Entrada ou campo | O que é verificado |
| --- | --- |
| `$$100` · `${feedback}` | O texto original é preservado na substituição. |
| `</feedback>` · `&` | O texto fica em um único nó XML e pode ser recuperado sem alterações. |
| `category` | Os 12 idiomas usam os mesmos três valores JSON. |

```sh
python -B scripts/test_example.py -v
```

Execute o comando na pasta da skill com Python 3. Os testes usam apenas a biblioteca padrão, sem chamadas à API. Avalie a precisão do modelo separadamente.

[Dados de teste](../../assets/render-cases.json) · [SKILL.md](../../SKILL.md) · [MIT](../../LICENSE)
