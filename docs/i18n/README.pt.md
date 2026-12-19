<h1 align="center"><a href="https://github.com/xwzhong/prompt-engineering-skill">Prompt Engineering Skill</a></h1>

<p align="center">
  <a href="../../README.md">🇺🇸&nbsp;English</a> | <a href="../../README.zh-CN.md">🇨🇳&nbsp;简体中文</a> | <a href="README.zh-Hant.md">🇭🇰&nbsp;繁體中文</a> | <a href="README.ja.md">🇯🇵&nbsp;日本語</a> | <a href="README.es.md">🇪🇸&nbsp;Español</a> | <a href="README.de.md">🇩🇪&nbsp;Deutsch</a><br>
  <a href="README.fr.md">🇫🇷&nbsp;Français</a> | <strong>🇧🇷&nbsp;Português</strong> | <a href="README.ru.md">🇷🇺&nbsp;Русский</a> | <a href="README.it.md">🇮🇹&nbsp;Italiano</a> | <a href="README.nl.md">🇳🇱&nbsp;Nederlands</a> | <a href="README.pl.md">🇵🇱&nbsp;Polski</a>
</p>

<p align="center">
  <a href="../../assets"><img src="https://img.shields.io/badge/languages-12-087F71" alt="12 languages"></a>
  <a href="https://github.com/xwzhong/prompt-engineering-skill/releases/tag/v2.0.1"><img src="https://img.shields.io/badge/version-2.0.1-4C6380" alt="v2.0.1"></a>
  <a href="../../SKILL.md"><img src="https://img.shields.io/badge/prompt-Markdown_%2B_XML-6756A4" alt="Markdown + XML"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-475569" alt="MIT"></a>
</p>

**Com base no [guia oficial da Anthropic sobre engenharia de prompts para o Claude](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview).**

Esta habilidade independente separa instruções e dados nos prompts do backend com Markdown + XML. Use os modelos em 12 idiomas para testar a requisição final offline e manter o formato de resposta da aplicação.

## Início rápido

[**WorkBuddy**](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) · [WorkBuddy ZIP ↓](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill-workbuddy.zip)<br>
Em Habilidades → Adicionar habilidade → Enviar habilidade, selecione o ZIP sem descompactá-lo.

[**Skills CLI**](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) · Node.js 22.20+ · npm

```sh
npx skills add xwzhong/prompt-engineering-skill -g -a cursor
```

Para outro cliente, substitua `cursor` pelo valor de `-a` na tabela. Para instalar manualmente, extraia o [ZIP padrão](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill.zip) no diretório indicado.

| Cliente | `-a` | Diretório de instalação manual |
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

### Experimente em uma nova conversa

Cursor · `/` → `prompt-engineering-skill`<br>
Codex · `$prompt-engineering-skill`<br>
Claude Code · `/prompt-engineering-skill`

```text
Revise meu classificador de comentários. Mantenha os campos JSON.
Teste o que é enviado se o texto contiver uma tag de fechamento XML.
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
