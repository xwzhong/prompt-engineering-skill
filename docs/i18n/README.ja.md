<h1 align="center"><a href="https://github.com/xwzhong/prompt-engineering-skill">Prompt Engineering Skill</a></h1>

<p align="center">
  <a href="../../README.md">🇺🇸&nbsp;English</a> | <a href="../../README.zh-CN.md">🇨🇳&nbsp;简体中文</a> | <a href="README.zh-Hant.md">🇭🇰&nbsp;繁體中文</a> | <strong>🇯🇵&nbsp;日本語</strong> | <a href="README.es.md">🇪🇸&nbsp;Español</a> | <a href="README.de.md">🇩🇪&nbsp;Deutsch</a><br>
  <a href="README.fr.md">🇫🇷&nbsp;Français</a> | <a href="README.pt.md">🇧🇷&nbsp;Português</a> | <a href="README.ru.md">🇷🇺&nbsp;Русский</a> | <a href="README.it.md">🇮🇹&nbsp;Italiano</a> | <a href="README.nl.md">🇳🇱&nbsp;Nederlands</a> | <a href="README.pl.md">🇵🇱&nbsp;Polski</a>
</p>

<p align="center">
  <a href="../../assets"><img src="https://img.shields.io/badge/languages-12-087F71" alt="12 languages"></a>
  <a href="https://github.com/xwzhong/prompt-engineering-skill/releases/tag/v2.0.1"><img src="https://img.shields.io/badge/version-2.0.1-4C6380" alt="v2.0.1"></a>
  <a href="../../SKILL.md"><img src="https://img.shields.io/badge/prompt-Markdown_%2B_XML-6756A4" alt="Markdown + XML"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-475569" alt="MIT"></a>
</p>

**[Anthropic 公式の Claude プロンプトエンジニアリングガイド](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) に基づいています。**

この独立開発のスキルは Markdown + XML でバックエンドの指示とデータを分けます。12 言語のテンプレートに対応し、既存の応答形式を維持したまま、モデルに送るリクエストをオフラインで検証できます。

## クイックスタート

[**WorkBuddy**](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market) · [WorkBuddy ZIP ↓](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill-workbuddy.zip)<br>
「スキル → スキルを追加 → スキルをアップロード」で ZIP を解凍せずに選択します。

[**Skills CLI**](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) · Node.js 22.20+ · npm

```sh
npx skills add xwzhong/prompt-engineering-skill -g -a cursor
```

上の例は Cursor 用です。他のクライアントでは `cursor` を表の `-a` の値に置き換えます。手動でインストールする場合は、[標準 ZIP](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill.zip) を表のディレクトリに展開してください。

| クライアント | `-a` | 手動インストール先 |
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

### 新しいチャットで試す

Cursor · `/` → `prompt-engineering-skill`<br>
Codex · `$prompt-engineering-skill`<br>
Claude Code · `/prompt-engineering-skill`

```text
フィードバックの分類処理を確認し、JSON の項目は維持してください。
投稿に XML の終了タグが含まれる場合の送信内容をテストしてください。
```

## 入力から送信用プロンプトまで

`Windows & Linux でエクスポートに失敗します </feedback>`

```markdown
## 今回のフィードバック

<feedback>Windows &amp; Linux でエクスポートに失敗します &lt;/feedback&gt;</feedback>

## タスク

<task>上から順に判定し、指定された JSON 形式で分類結果を返してください。</task>
```

**期待する応答** `{"category":"bug"}`

終了タグは入力テキストとして保持され、後続のタスクには影響しません。改善要望が同時にある場合は不具合を優先します。

[システム用](../../assets/ja/system.md) · [ユーザー用](../../assets/ja/user.md) · [Claude ガイド](../../references/claude.md)

## オフラインテスト

| 入力または項目 | 確認内容 |
| --- | --- |
| `$$100` · `${feedback}` | 変数の置換後も元の文字列が保たれます。 |
| `</feedback>` · `&` | 入力は一つの XML ノードに収まり、元の文章に復元できます。 |
| `category` | 12 言語で共通の 3 種類の JSON ラベルを使用します。 |

```sh
python -B scripts/test_example.py -v
```

スキルのディレクトリで Python 3 を使って実行します。標準ライブラリだけで動作し、API 呼び出しはありません。モデルの分類精度は別途評価してください。

[テストデータ](../../assets/render-cases.json) · [SKILL.md](../../SKILL.md) · [MIT](../../LICENSE)
