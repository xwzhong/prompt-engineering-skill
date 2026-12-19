<h1 align="center"><a href="https://github.com/xwzhong/prompt-engineering-skill">Prompt Engineering Skill</a></h1>

<p align="center">
  <a href="../../README.md">🇺🇸&nbsp;English</a> | <a href="../../README.zh-CN.md">🇨🇳&nbsp;简体中文</a> | <a href="README.zh-Hant.md">🇭🇰&nbsp;繁體中文</a> | <strong>🇯🇵&nbsp;日本語</strong> | <a href="README.es.md">🇪🇸&nbsp;Español</a> | <a href="README.de.md">🇩🇪&nbsp;Deutsch</a><br>
  <a href="README.fr.md">🇫🇷&nbsp;Français</a> | <a href="README.pt.md">🇧🇷&nbsp;Português</a> | <a href="README.ru.md">🇷🇺&nbsp;Русский</a> | <a href="README.it.md">🇮🇹&nbsp;Italiano</a> | <a href="README.nl.md">🇳🇱&nbsp;Nederlands</a> | <a href="README.pl.md">🇵🇱&nbsp;Polski</a>
</p>

<p align="center">
  <a href="../../assets"><img src="https://img.shields.io/badge/languages-12-087F71" alt="12 languages"></a>
  <a href="https://github.com/xwzhong/prompt-engineering-skill/releases/tag/v2.0.0"><img src="https://img.shields.io/badge/version-2.0.0-4C6380" alt="v2.0.0"></a>
  <a href="../../SKILL.md"><img src="https://img.shields.io/badge/prompt-Markdown_%2B_XML-6756A4" alt="Markdown + XML"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-475569" alt="MIT"></a>
</p>

**バックエンドが実際にモデルへ送るプロンプトを確認できます。**

Codex や Claude Code で日本語のプロンプトを作成し、Markdown + XML で指示とデータを分けます。既存の応答形式を維持したまま、送信直前のリクエストをオフラインで検証できます。

## クイックスタート

[Skills CLI](https://github.com/vercel-labs/skills) · Node.js 22.20+ · npm

```sh
npx skills add xwzhong/prompt-engineering-skill -g
```

[ZIP ↓](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill.zip) · 展開したフォルダーを Codex の `~/.agents/skills/` または Claude Code の `~/.claude/skills/` に入れてください。

[Codex](https://developers.openai.com/codex/skills/) · `$prompt-engineering-skill`<br>
[Claude Code](https://code.claude.com/docs/en/skills) · `/prompt-engineering-skill`

```text
フィードバックの分類処理を確認してください。JSON のフィールドは変えずに、投稿に XML の終了タグが含まれる場合の送信内容をテストしてください。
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
