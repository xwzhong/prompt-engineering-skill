"""Offline rendering and contract tests for all localized template pairs."""
import json
from pathlib import Path
import re
from string import Template
import unittest
from xml.etree import ElementTree
from xml.sax.saxutils import escape


ROOT = Path(__file__).resolve().parents[1]
# WorkBuddy bundles the same template pairs under templates/.
ASSETS = ROOT / "assets" if (ROOT / "assets").is_dir() else ROOT / "templates"
LOCALES = ("en", "zh-CN", "zh-Hant", "ja", "es", "de", "fr", "pt", "ru", "it", "nl", "pl")


def template(locale: str, role: str) -> str:
    if locale not in LOCALES or role not in ("system", "user"):
        raise ValueError("Unsupported locale or role")
    return (ASSETS / locale / (role + ".md")).read_text(encoding="utf-8")


def render_user(feedback: str, locale: str = "en") -> str:
    if not isinstance(feedback, str):
        raise TypeError("feedback must be a string")
    if re.search(r"[^\t\n\r\x20-\ud7ff\ue000-\ufffd\U00010000-\U0010ffff]", feedback):
        raise ValueError("Invalid XML 1.0 text")
    # Keep embedded Markdown headings inside a single XML text node.
    value = escape(feedback, {"\r": "&#13;", "\n": "&#10;"})
    return Template(template(locale, "user")).substitute(feedback=value)


def parse_category(response: str) -> str:
    result = json.loads(response)
    if not isinstance(result, dict) or set(result) != {"category"}:
        raise ValueError("Expected only category")
    if result["category"] not in ("bug", "request", "other"):
        raise ValueError("Unknown category")
    return result["category"]


def sections(message):
    # These example templates use XML fragments with Markdown between them.
    return ElementTree.fromstring(f"<message>{message}</message>")


class FeedbackTests(unittest.TestCase):
    def test_message_boundaries(self):
        cases = json.loads((ASSETS / "render-cases.json").read_text(encoding="utf-8"))
        cases["long"] = "x" * 8192
        for locale in LOCALES:
            source = template(locale, "user")
            baseline = sections(render_user("", locale))
            for case, feedback in cases.items():
                with self.subTest(locale=locale, case=case):
                    message = render_user(feedback, locale)
                    root = sections(message)
                    self.assertTrue(message.startswith("## "))
                    self.assertEqual([node.tag for node in root], ["feedback", "task"])
                    self.assertTrue(root[1].text.strip())
                    self.assertEqual(root[0].text or "", feedback)
                    self.assertEqual(len(root[0]), 0)
                    root[0].text = None
                    self.assertEqual(ElementTree.tostring(root), ElementTree.tostring(baseline))
                    self.assertEqual(message.count("\n"), source.count("\n"))

    def test_locales(self):
        self.assertEqual({p.name for p in ASSETS.iterdir() if p.is_dir()}, set(LOCALES))
        for role in ("system", "user"):
            self.assertEqual(len({template(loc, role) for loc in LOCALES}), len(LOCALES))
        with self.assertRaises(ValueError):
            render_user("test", "../")

    def test_required_input(self):
        with self.assertRaises(TypeError):
            render_user(None)

    def test_invalid_xml_character(self):
        with self.assertRaises(ValueError):
            render_user("a\0b")

    def test_system_examples_match_parser(self):
        for locale in LOCALES:
            with self.subTest(locale=locale):
                system = template(locale, "system")
                self.assertTrue(system.startswith("# "))
                root = sections(system)
                self.assertEqual([node.tag for node in root],
                                 ["role", "instructions", "output_contract", "examples"])
                examples = root.findall("examples/example")
                categories = [parse_category(e.findtext("output")) for e in examples]
                self.assertEqual(categories, ["bug", "request", "other"])
                for example in examples:
                    value = example.findtext("feedback")
                    self.assertTrue(value)
                    self.assertEqual(sections(render_user(value, locale))[0].text, value)

    def test_reject_invalid_output(self):
        for response in ('{"category":', '[]', '{}', '{"category":null}',
                         '{"category":"ok"}', '{"category":"bug","action":"send"}'):
            with self.subTest(response=response), self.assertRaises(ValueError):
                parse_category(response)


if __name__ == "__main__":
    unittest.main()
