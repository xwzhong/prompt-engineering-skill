"""Offline rendering and contract tests for the two example templates."""
import json
from pathlib import Path
import re
from string import Template
import unittest
from xml.etree import ElementTree
from xml.sax.saxutils import escape


ASSETS = Path(__file__).resolve().parents[1] / "assets"
SYSTEM = (ASSETS / "system.md").read_text(encoding="utf-8")
USER = Template((ASSETS / "user.md").read_text(encoding="utf-8"))


def render_user(feedback: str) -> str:
    if not isinstance(feedback, str):
        raise TypeError("feedback must be a string")
    if re.search(r"[^\t\n\r\x20-\ud7ff\ue000-\ufffd\U00010000-\U0010ffff]", feedback):
        raise ValueError("Invalid XML 1.0 text")
    # Keep embedded Markdown headings inside a single XML text node.
    value = escape(feedback, {"\r": "&#13;", "\n": "&#10;"})
    return USER.substitute(feedback=value)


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
        baseline = sections(render_user(""))
        cases = json.loads((ASSETS / "render-cases.json").read_text(encoding="utf-8"))
        cases["long"] = "x" * 8192
        for case, feedback in cases.items():
            with self.subTest(case=case):
                message = render_user(feedback)
                root = sections(message)
                self.assertTrue(message.startswith("## "))
                self.assertEqual([node.tag for node in root], ["feedback", "task"])
                self.assertEqual(root[0].text or "", feedback)
                self.assertEqual(len(root[0]), 0)
                root[0].text = None
                self.assertEqual(ElementTree.tostring(root), ElementTree.tostring(baseline))
                self.assertEqual(message.count("\n"), USER.template.count("\n"))

    def test_required_input(self):
        with self.assertRaises(TypeError):
            render_user(None)

    def test_invalid_xml_character(self):
        with self.assertRaises(ValueError):
            render_user("a\0b")

    def test_system_examples_match_parser(self):
        self.assertTrue(SYSTEM.startswith("# "))
        examples = sections(SYSTEM).findall("examples/example")
        categories = {parse_category(e.findtext("output")) for e in examples}
        self.assertEqual(categories, {"bug", "request", "other"})

    def test_reject_invalid_output(self):
        for response in ('{"category":', '[]', '{}', '{"category":null}',
                         '{"category":"ok"}', '{"category":"bug","action":"send"}'):
            with self.subTest(response=response), self.assertRaises(ValueError):
                parse_category(response)


if __name__ == "__main__":
    unittest.main()
