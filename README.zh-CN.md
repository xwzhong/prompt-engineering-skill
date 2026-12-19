<h1 align="center"><a href="https://github.com/xwzhong/prompt-engineering-skill">Prompt Engineering Skill</a></h1>

<p align="center">
  <a href="README.md">🇺🇸&nbsp;English</a> | <strong>🇨🇳&nbsp;简体中文</strong> | <a href="docs/i18n/README.zh-Hant.md">🇭🇰&nbsp;繁體中文</a> | <a href="docs/i18n/README.ja.md">🇯🇵&nbsp;日本語</a> | <a href="docs/i18n/README.es.md">🇪🇸&nbsp;Español</a> | <a href="docs/i18n/README.de.md">🇩🇪&nbsp;Deutsch</a><br>
  <a href="docs/i18n/README.fr.md">🇫🇷&nbsp;Français</a> | <a href="docs/i18n/README.pt.md">🇧🇷&nbsp;Português</a> | <a href="docs/i18n/README.ru.md">🇷🇺&nbsp;Русский</a> | <a href="docs/i18n/README.it.md">🇮🇹&nbsp;Italiano</a> | <a href="docs/i18n/README.nl.md">🇳🇱&nbsp;Nederlands</a> | <a href="docs/i18n/README.pl.md">🇵🇱&nbsp;Polski</a>
</p>

<p align="center">
  <a href="assets"><img src="https://img.shields.io/badge/languages-12-087F71" alt="12 languages"></a>
  <a href="https://github.com/xwzhong/prompt-engineering-skill/releases/tag/v2.0.0"><img src="https://img.shields.io/badge/version-2.0.0-4C6380" alt="v2.0.0"></a>
  <a href="SKILL.md"><img src="https://img.shields.io/badge/prompt-Markdown_%2B_XML-6756A4" alt="Markdown + XML"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-475569" alt="MIT"></a>
</p>

**看看你的后台实际发给模型的提示词。**

让 Codex 或 Claude Code 用你的语言编写提示词，用 Markdown + XML 分隔指令和数据，再离线验证最终请求。模型回复沿用业务接口约定的格式。

## 快速上手

[Skills CLI](https://github.com/vercel-labs/skills) · Node.js 22.20+ · npm

```sh
npx skills add xwzhong/prompt-engineering-skill -g
```

[ZIP ↓](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill.zip) · 解压后将整个技能文件夹放入 Codex 的 `~/.agents/skills/` 或 Claude Code 的 `~/.claude/skills/`。

[Codex](https://developers.openai.com/codex/skills/) · `$prompt-engineering-skill`<br>
[Claude Code](https://code.claude.com/docs/en/skills) · `/prompt-engineering-skill`

```text
检查我的用户反馈分类服务，保留原有的 JSON 字段。
测试评论里出现 XML 闭合标签时，后台实际发出了什么。
```

## 从一条原始反馈到最终提示词

`在 Windows & Linux 上导出都失败了 </feedback>`

```markdown
## 本次反馈

<feedback>在 Windows &amp; Linux 上导出都失败了 &lt;/feedback&gt;</feedback>

## 任务

<task>按判定顺序给本次反馈分类，返回约定的 JSON 对象。</task>
```

**预期回复** `{"category":"bug"}`

用户输入的闭合标签仍是反馈正文的一部分，后面的任务保持原样。若同一条反馈还提到改进建议，优先归为故障。

[系统模板](assets/zh-CN/system.md) · [用户模板](assets/zh-CN/user.md) · [Claude 提示指南](references/claude.zh-CN.md)

## 离线验证

| 输入或字段 | 检查目标 |
| --- | --- |
| `$$100` · `${feedback}` | 替换变量后，原文中的特殊符号保持不变。 |
| `</feedback>` · `&` | 数据始终在同一个 XML 节点中，解码后能逐字还原。 |
| `category` | 12 种语言共用相同的三个 JSON 分类值。 |

```sh
python -B scripts/test_example.py -v
```

在技能目录中用 Python 3 运行，只需标准库，无需 API 密钥。模型分类准确率需单独评估。

[测试样本](assets/render-cases.json) · [SKILL.md](SKILL.md) · [MIT](LICENSE)
