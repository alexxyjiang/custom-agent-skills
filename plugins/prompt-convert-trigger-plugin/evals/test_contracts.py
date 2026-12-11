"""Static workflow contracts only; not a model-behavior or speed benchmark.

仅验证静态流程契约，不是模型行为或提速评测。
Run / 运行: python3 -m unittest discover -s plugins/prompt-convert-trigger-plugin/evals -v
"""
import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[3]
NAMES = ("prompt-convert-trigger", "costar-coach", "crispe-coach", "rtf-coach")
EXPECTED = dict(zip(NAMES, ("1.5.0", "1.5.0", "1.5.0", "1.1.0")))


def skill_path(name):
    return ROOT / "plugins" / (name + "-plugin") / "skills" / name / "SKILL.md"


class WorkflowContracts(unittest.TestCase):
    def test_versions_and_repo_symlinks(self):
        for name in NAMES:
            with self.subTest(skill=name):
                path = skill_path(name)
                text = path.read_text()
                self.assertEqual(re.search(r"^version: (\S+)$", text, re.M)[1], EXPECTED[name])
                self.assertIn('  version: "' + EXPECTED[name] + '"', text)
                manifest = json.loads((path.parents[2] / ".claude-plugin/plugin.json").read_text())
                self.assertEqual(manifest["version"], EXPECTED[name])
                self.assertEqual((ROOT / "skills" / name / "SKILL.md").resolve(), path.resolve())
                self.assertTrue(path.resolve().is_relative_to(ROOT))

    def test_coaches_author_only_and_keep_frameworks(self):
        frameworks = {
            "costar-coach": ("Context", "Objective", "Style", "Tone", "Audience", "Response"),
            "crispe-coach": ("Context", "Role", "Instruction", "Specification", "Performance", "Example"),
            "rtf-coach": ("Role", "Task", "Format"),
        }
        for name, labels in frameworks.items():
            with self.subTest(skill=name):
                text = skill_path(name).read_text()
                blocks = re.findall(r"```text\n(.*?)```", text, re.S)
                self.assertEqual(len(blocks), 1)
                self.assertEqual(re.findall(r"^\[([^]]+)\]$", blocks[0], re.M), ["Behavioral Rules", *labels])
                for phrase in ("prompt-convert-trigger", "prompt-only", "once", "verification", "waive"):
                    self.assertIn(phrase, text)
                for obsolete in ("Ready to run this prompt?", "execute now /", "then execute /", "yes → write the explanation"):
                    self.assertNotIn(obsolete, text)

    def test_trigger_owns_ordered_gates(self):
        text = skill_path(NAMES[0]).read_text()
        headings = ("**Orient.", "**Understanding → confirmation 1.",
                    "**Optimize after confirmation 1.", "**Plan the shortest complete path.",
                    "**Author and review.", "**Final prompt → confirmation 2.", "**Execute and verify.")
        offsets = [text.index(h) for h in headings]
        self.assertEqual(offsets, sorted(offsets))
        for phrase in ("T1 ≤ T0/10", "do not invent durations", "unless explicitly told not to",
                       "earlier yes to understanding is not final consent", "not restart both gates",
                       "Prompt-only requests never execute", "authorized preparation",
                       "execute an existing coach-authored prompt always continues"):
            self.assertIn(phrase, text)
        self.assertNotIn("let that coach own refinement/execution confirmation", text)

    def test_reference_and_scenarios_are_available(self):
        path = skill_path(NAMES[0])
        reference = path.parent / "references/workflow-cases.md"
        self.assertTrue(reference.is_file())
        self.assertIn("references/workflow-cases.md", path.read_text())
        cases = json.loads((Path(__file__).parent / "evals.json").read_text())
        self.assertEqual(len(cases["evals"]), 12)
        self.assertEqual(len({case["id"] for case in cases["evals"]}), 12)
        self.assertIn("not executed", cases["evaluation_status"])
        for case in cases["evals"]:
            self.assertTrue(all(case.get(key) for key in ("name", "prompt", "expected_output")))
        self.assertIn("not a measured tenfold improvement", reference.read_text())

    def test_marketplace_descriptions_match_manifests(self):
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        entries = {p["name"]: p for p in market["plugins"]}
        for name in NAMES:
            manifest = json.loads((skill_path(name).parents[2] / ".claude-plugin/plugin.json").read_text())
            self.assertEqual(entries[manifest["name"]]["description"], manifest["description"])
            self.assertIn("prompt", manifest["description"].lower())


if __name__ == "__main__":
    unittest.main()
