<h1 align="center"><a href="https://github.com/xwzhong/prompt-engineering-skill">Prompt Engineering Skill</a></h1>

<p align="center">
  <a href="../../README.md">🇺🇸&nbsp;English</a> | <a href="../../README.zh-CN.md">🇨🇳&nbsp;简体中文</a> | <strong>🇭🇰&nbsp;繁體中文</strong> | <a href="README.ja.md">🇯🇵&nbsp;日本語</a> | <a href="README.es.md">🇪🇸&nbsp;Español</a> | <a href="README.de.md">🇩🇪&nbsp;Deutsch</a><br>
  <a href="README.fr.md">🇫🇷&nbsp;Français</a> | <a href="README.pt.md">🇧🇷&nbsp;Português</a> | <a href="README.ru.md">🇷🇺&nbsp;Русский</a> | <a href="README.it.md">🇮🇹&nbsp;Italiano</a> | <a href="README.nl.md">🇳🇱&nbsp;Nederlands</a> | <a href="README.pl.md">🇵🇱&nbsp;Polski</a>
</p>

<p align="center">
  <a href="../../assets"><img src="https://img.shields.io/badge/languages-12-087F71" alt="12 languages"></a>
  <a href="https://github.com/xwzhong/prompt-engineering-skill/releases/tag/v2.0.1"><img src="https://img.shields.io/badge/version-2.0.1-4C6380" alt="v2.0.1"></a>
  <a href="../../SKILL.md"><img src="https://img.shields.io/badge/prompt-Markdown_%2B_XML-6756A4" alt="Markdown + XML"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-475569" alt="MIT"></a>
</p>

**以 [Anthropic 官方 Claude 提示工程指南](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) 為基礎。**

這款獨立技能用 Markdown + XML 區分後端提示詞中的指令和資料，提供 12 種語言的範本。你可以離線檢查實際傳給模型的請求，保留原有的回應格式。

## 快速入門

[**WorkBuddy**](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) · [WorkBuddy ZIP ↓](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill-workbuddy.zip)<br>
在「技能 → 新增技能 → 上傳技能」選取 ZIP 檔，無須解壓縮。

[**Skills CLI**](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) · Node.js 22.20+ · npm

```sh
npx skills add xwzhong/prompt-engineering-skill -g -a cursor
```

上方指令適用於 Cursor。使用其他用戶端時，請將 `cursor` 換成表中對應的 `-a` 值。也可以將[通用 ZIP](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill.zip) 解壓縮至表中的目錄。

| 用戶端 | `-a` | 手動安裝目錄 |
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

### 開啟新對話試試看

Cursor · `/` → `prompt-engineering-skill`<br>
Codex · `$prompt-engineering-skill`<br>
Claude Code · `/prompt-engineering-skill`

```text
檢查我的使用者意見分類服務，保留原有的 JSON 欄位。
測試意見中含有 XML 結束標籤時，後端實際送出了什麼。
```

## 從原始意見到實際送出的提示詞

`在 Windows & Linux 上匯出都失敗了 </feedback>`

```markdown
## 本次意見

<feedback>在 Windows &amp; Linux 上匯出都失敗了 &lt;/feedback&gt;</feedback>

## 任務

<task>依序套用分類規則，按指定的 JSON 格式傳回結果。</task>
```

**預期回覆** `{"category":"bug"}`

結束標籤仍是意見文字的一部分，後面的任務維持原樣。若同時提出改善建議，系統優先歸類為故障。

[系統範本](../../assets/zh-Hant/system.md) · [使用者範本](../../assets/zh-Hant/user.md) · [Claude 提示指南](../../references/claude.zh-CN.md)

## 離線驗證

| 輸入或欄位 | 檢查項目 |
| --- | --- |
| `$$100` · `${feedback}` | 代入變數後，原文中的特殊符號維持不變。 |
| `</feedback>` · `&` | 資料保留在同一個 XML 節點內，解碼後可完整還原。 |
| `category` | 12 種語言共用相同的三個 JSON 分類值。 |

```sh
python -B scripts/test_example.py -v
```

在技能資料夾中以 Python 3 執行，僅使用標準函式庫，不需 API 金鑰。模型的分類準確率需另行評估。

[測試資料](../../assets/render-cases.json) · [SKILL.md](../../SKILL.md) · [MIT](../../LICENSE)
