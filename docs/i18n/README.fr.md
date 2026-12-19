<h1 align="center"><a href="https://github.com/xwzhong/prompt-engineering-skill">Prompt Engineering Skill</a></h1>

<p align="center">
  <a href="../../README.md">🇺🇸&nbsp;English</a> | <a href="../../README.zh-CN.md">🇨🇳&nbsp;简体中文</a> | <a href="README.zh-Hant.md">🇭🇰&nbsp;繁體中文</a> | <a href="README.ja.md">🇯🇵&nbsp;日本語</a> | <a href="README.es.md">🇪🇸&nbsp;Español</a> | <a href="README.de.md">🇩🇪&nbsp;Deutsch</a><br>
  <strong>🇫🇷&nbsp;Français</strong> | <a href="README.pt.md">🇧🇷&nbsp;Português</a> | <a href="README.ru.md">🇷🇺&nbsp;Русский</a> | <a href="README.it.md">🇮🇹&nbsp;Italiano</a> | <a href="README.nl.md">🇳🇱&nbsp;Nederlands</a> | <a href="README.pl.md">🇵🇱&nbsp;Polski</a>
</p>

<p align="center">
  <a href="../../assets"><img src="https://img.shields.io/badge/languages-12-087F71" alt="12 languages"></a>
  <a href="https://github.com/xwzhong/prompt-engineering-skill/releases/tag/v2.0.0"><img src="https://img.shields.io/badge/version-2.0.0-4C6380" alt="v2.0.0"></a>
  <a href="../../SKILL.md"><img src="https://img.shields.io/badge/prompt-Markdown_%2B_XML-6756A4" alt="Markdown + XML"></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/license-MIT-475569" alt="MIT"></a>
</p>

**Vérifiez ce que votre application envoie réellement au modèle.**

Demandez à Codex ou Claude Code de rédiger vos prompts en français, de séparer les consignes des données avec Markdown + XML et de tester la requête finale hors ligne. Votre application conserve son format de réponse.

## Démarrage rapide

[Skills CLI](https://github.com/vercel-labs/skills) · Node.js 22.20+ · npm

```sh
npx skills add xwzhong/prompt-engineering-skill -g
```

[ZIP ↓](https://github.com/xwzhong/prompt-engineering-skill/releases/latest/download/prompt-engineering-skill.zip) · Décompressez le dossier dans `~/.agents/skills/` pour Codex ou dans `~/.claude/skills/` pour Claude Code.

[Codex](https://developers.openai.com/codex/skills/) · `$prompt-engineering-skill`<br>
[Claude Code](https://code.claude.com/docs/en/skills) · `/prompt-engineering-skill`

```text
Vérifie mon système de tri des retours. Garde les champs JSON et teste la requête envoyée lorsqu’un commentaire contient une balise XML fermante.
```

## Du commentaire au prompt final

`L’export échoue </feedback> sous Windows & Linux.`

```markdown
## Retour à classer

<feedback>L’export échoue &lt;/feedback&gt; sous Windows &amp; Linux.</feedback>

## Tâche

<task>Applique les règles dans l’ordre et renvoie la catégorie au format JSON indiqué.</task>
```

**Réponse attendue** `{"category":"bug"}`

La balise fermante reste dans le texte du commentaire. La tâche reste intacte. Si le message contient aussi une suggestion, la panne est prioritaire.

[Prompt système](../../assets/fr/system.md) · [Prompt utilisateur](../../assets/fr/user.md) · [Guide Claude](../../references/claude.md)

## Tests hors ligne

| Entrée ou champ | Point vérifié |
| --- | --- |
| `$$100` · `${feedback}` | La substitution préserve le texte saisi. |
| `</feedback>` · `&` | Le texte reste dans un seul nœud XML et peut être restitué à l’identique. |
| `category` | Les 12 langues partagent les trois mêmes valeurs JSON. |

```sh
python -B scripts/test_example.py -v
```

Exécutez la commande dans le dossier de la compétence avec Python 3. Les tests utilisent la bibliothèque standard sans appel à une API. Évaluez la précision du modèle séparément.

[Jeux de test](../../assets/render-cases.json) · [SKILL.md](../../SKILL.md) · [MIT](../../LICENSE)
