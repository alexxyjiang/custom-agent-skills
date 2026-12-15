"""Five-route control logic checks; synthetic metadata is not actual multi-agent execution.
五动线控制检查；合成元数据不是实际多 Agent 执行。
"""
import importlib.util
from pathlib import Path
import unittest

SKILLS = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location("routes", SKILLS / "crispe-reading-router/scripts/plan_route.py")
routes = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(routes)


def request(*kinds, **kwargs):
    return dict(sources=[dict(work_id=f"work-{i}", kind=kind) for i, kind in enumerate(kinds)], **kwargs)


class RouteChecks(unittest.TestCase):
    def test_single_paper(self):
        result = routes.plan(request("paper"))
        self.assertEqual(result["calls"], [routes.PAPER])
        self.assertEqual((result["workers"], result["c2"], result["output"]), (0, "explicit-no-op", "report"))

    def test_paper_collection(self):
        result = routes.plan(request("paper", "paper"))
        self.assertEqual(result["calls"], [routes.ORCHESTRATOR, routes.PAPER, routes.REVIEWER, routes.LINKER])
        self.assertEqual(result["workers"], 3)
        self.assertNotIn(routes.WRITER, result["calls"])

    def test_simple_document(self):
        result = routes.plan(request("document"))
        self.assertEqual(result["calls"], [routes.DOCUMENT])
        self.assertEqual(result["content_kind"], "study")

    def test_complex_documents(self):
        result = routes.plan(request("document", "document", site=True))
        self.assertEqual(result["calls"], [routes.ORCHESTRATOR, routes.DOCUMENT, routes.REVIEWER, routes.LINKER, routes.WRITER, "html-slides"])
        self.assertEqual(result["output"], "reading-site")

    def test_complex_mixed(self):
        result = routes.plan(request("paper", "document", "industry", site=True, deck_pdf=True))
        self.assertEqual(result["calls"].count(routes.ORCHESTRATOR), 1)
        self.assertEqual(result["analysts"], [routes.PAPER, routes.DOCUMENT])
        self.assertEqual(result["content_kind"], "study")
        self.assertLess(result["calls"].index(routes.WRITER), result["calls"].index(routes.EXPORTER))

    def test_one_complex_document_has_review_but_no_edges(self):
        result = routes.plan(request("document", independently_complex=True))
        self.assertIn(routes.REVIEWER, result["calls"])
        self.assertNotIn(routes.LINKER, result["calls"])
        self.assertEqual(result["c2"], "explicit-no-op")

    def test_one_complex_paper_preserves_paper_standard(self):
        result = routes.plan(request("paper", independently_complex=True))
        self.assertEqual(result["analysts"], [routes.PAPER])
        self.assertEqual(result["workers"], 3)

    def test_industry_comparison_triggers_orchestrator(self):
        result = routes.plan(request("industry", industry_comparison=True))
        self.assertTrue(result["complex"])
        self.assertEqual(result["analysts"], [routes.DOCUMENT])

    def test_pdf_only_requests_make_verified_html_tail(self):
        result = routes.plan(request("paper", deck_pdf=True))
        self.assertEqual(result["calls"], [routes.PAPER, routes.WRITER, "html-slides", routes.EXPORTER])
        self.assertEqual(result["workers"], 0)

    def test_site_does_not_create_research_complexity(self):
        result = routes.plan(request("document", site=True))
        self.assertFalse(result["complex"])
        self.assertNotIn(routes.ORCHESTRATOR, result["calls"])

    def test_mirrors_deduplicated(self):
        data = dict(sources=[dict(work_id="same-paper", kind="paper"), dict(work_id="same-paper", kind="paper")])
        result = routes.plan(data)
        self.assertEqual(result["source_count"], 1)
        self.assertFalse(result["complex"])

    def test_auxiliary_not_counted(self):
        result = routes.plan(request("document", "auxiliary"))
        self.assertEqual(result["source_count"], 1)

    def test_conflicting_mirror_types_rejected(self):
        with self.assertRaises(ValueError):
            routes.plan(dict(sources=[dict(work_id="same", kind="paper"), dict(work_id="same", kind="document")]))

    def test_worker_limit_shared_across_roles(self):
        for n in (1, 11, True):
            with self.subTest(n=n), self.assertRaises(ValueError):
                routes.plan(request("paper", "document", workers=n))
        result = routes.plan(request(*(["document"] * 8), workers=5))
        self.assertEqual(result["workers"], 5)
        self.assertTrue(result["worker_reuse"])

    def test_mixed_dual_pool(self):
        result=routes.plan(request("paper","document",pools={"paper":5,"document":5}))
        self.assertEqual(result["workers"],10)
        self.assertEqual(result["worker_limit"],10)
        for pools in ({"paper":6,"document":4},{"paper":5,"document":0},{"paper":3,"document":3,"review":1}):
            with self.subTest(pools=pools),self.assertRaises(ValueError):
                routes.plan(request("paper","document",pools=pools))

    def test_pure_six_rejected(self):
        with self.assertRaises(ValueError):routes.plan(request("paper","paper",workers=6))

    def test_simple_task_cannot_claim_multiple_workers(self):
        with self.assertRaises(ValueError):
            routes.plan(request("paper", workers=3))

    def test_all_planned_skills_discoverable(self):
        repo = Path(__file__).resolve().parents[5]
        for name in (routes.PAPER, routes.DOCUMENT, routes.ORCHESTRATOR, routes.REVIEWER, routes.LINKER, routes.WRITER, routes.EXPORTER, "crispe-reading-router"):
            path = SKILLS / name / "SKILL.md"
            self.assertTrue(path.is_file())
            self.assertEqual((repo / "skills" / name / "SKILL.md").resolve(), path.resolve())
            self.assertIn("name: " + name, path.read_text())

    def test_all_roles_reference_completion_and_efficiency_gates(self):
        import json
        plugin=SKILLS.parent
        self.assertEqual(json.loads((plugin/".claude-plugin/plugin.json").read_text())["version"],"3.1.0")
        paths=list(SKILLS.glob("*/SKILL.md"))
        self.assertEqual(len(paths),8)
        for path in paths:
            with self.subTest(role=path.parent.name):
                text=path.read_text()
                self.assertIn("version: 3.1.0",text)
                self.assertIn('version: "3.1.0"',text)
                self.assertIn("handoffs-and-efficiency.md",text)
                self.assertIn("T1 ≤ T0/10",text)
                self.assertIn("total ≤10",text)


if __name__ == "__main__":
    unittest.main()
