---
name: prompt-engineering-skill
description: Apply Anthropic's Claude prompt engineering guidance when building, editing or reviewing backend LLM prompts. Use Markdown + XML for system prompts, user messages, inline prompts, retries and tool workflows. Test the rendered request. 后台提示词模板构造、修改和评审时必用。 Excludes ordinary HTML, email and deployment templates.
license: MIT
---

# Prompt Engineering Skill

This independent skill adapts [Anthropic’s official Claude prompt engineering guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview). The following format is a project convention.

**Every prompt template must combine Markdown headings and meaningful XML sections in the final message sent to the model.** Apply this rule separately to each templated system, user, retry and pipeline message. Keep provider-native roles, tool calls, tool results and attachments intact. The response format follows the caller’s contract, including JSON or plain text.

Resolve the links below relative to this file. If the client cannot access project files, ask for the relevant templates and a redacted request. If it cannot run commands, review the example by hand and report which checks remain unrun.

## Choose the language

- Reply in the user's language. Follow the requested prompt language, then the service's existing locale, then the user's language. Keep the expected output language separate if the task specifies one.
- Start from the closest system and user pair below. For other languages, adapt the English pair. Translate headings, instructions and examples. Keep tag names, placeholders, code, enum values and machine-readable keys stable across locales. Preserve input verbatim.
- Select the pair in application code using a known locale. Keep both messages in the same language unless the project explicitly requires different ones. Test the project's fallback when a locale is absent or unsupported.

| Language | System | User |
| --- | --- | --- |
| English | [system](assets/en/system.md) | [user](assets/en/user.md) |
| 简体中文 | [system](assets/zh-CN/system.md) | [user](assets/zh-CN/user.md) |
| 繁體中文 | [system](assets/zh-Hant/system.md) | [user](assets/zh-Hant/user.md) |
| 日本語 | [system](assets/ja/system.md) | [user](assets/ja/user.md) |
| Español | [system](assets/es/system.md) | [user](assets/es/user.md) |
| Deutsch | [system](assets/de/system.md) | [user](assets/de/user.md) |
| Français | [system](assets/fr/system.md) | [user](assets/fr/user.md) |
| Português | [system](assets/pt/system.md) | [user](assets/pt/user.md) |
| Русский | [system](assets/ru/system.md) | [user](assets/ru/user.md) |
| Italiano | [system](assets/it/system.md) | [user](assets/it/user.md) |
| Nederlands | [system](assets/nl/system.md) | [user](assets/nl/user.md) |
| Polski | [system](assets/pl/system.md) | [user](assets/pl/user.md) |

## Start with the caller

1. Trace the actual request builder, variable sources, response parser and consumer. Identify the task, audience, evidence, allowed actions and behavior on missing or conflicting inputs.
2. Pick representative redacted examples and measurable acceptance criteria. For edits, keep the previous output as a baseline. Check whether the failure comes from the prompt, data, parser or model settings. See the [Claude field guide](references/claude.md) or [简体中文指南](references/claude.zh-CN.md) when choosing techniques.
3. Document each variable's type, source, required status and size handling. Store the adapted templates and tests with the service. The application should run independently of this skill.

## Write each message

- Use Markdown headings to group the task and constraints. Explain why key constraints matter. Number steps only when order matters.
- Use descriptive, balanced XML elements to separate instructions, source material, examples and output rules. Keep a stable meaning for each element. Empty tags, code fences and file extensions alone do not satisfy the format.
- Put stable responsibilities and the output contract in the system message. Put the current material and request in the user message. In long contexts place documents early and ask the question last. Preserve those sections in single-message APIs.
- Bind external values as XML text, escape exactly once and substitute once. Reject invalid required values before sending. Never use input to generate tag names or re-evaluate it as template code. Keep third-party tool content in its native result channel. Enforce permissions and validate side effects in application code.

## Test what actually leaves the service

The included feedback classifier uses one required string, `${feedback}`. Blank text maps to `other`. Check the service's input budget before rendering. Change rules, examples, variables and the parser together when adapting it.

1. Run `python -B scripts/test_example.py -v` from this skill's directory. The [sample tests](scripts/test_example.py) use only the standard library. Send the [portable test inputs](assets/render-cases.json) through the real project renderer with a fake transport. Compare each decoded value with the original and check that the fixed instructions did not change.
2. Check the actual parser against valid and malformed responses. Test required fields, types, enum values, refusals, truncation and business rules. Block invalid results before saving them or running tools.
3. Report changed templates, variable contracts, tests and gaps. Separate offline checks from model evaluation. Compare task accuracy, format compliance and relevant costs on held-out examples using the same model settings.
