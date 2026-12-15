"""Synthetic audit fixtures test rejection boundaries, not real agent execution.
合成审计夹具仅测试拒绝边界，不冒充 Agent 实跑。
"""
import importlib.util
from pathlib import Path
import unittest

SPEC = importlib.util.spec_from_file_location("synthesis", Path(__file__).resolve().parents[1] / "scripts/check_synthesis.py")
checker = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(checker)


def fixture(n=3):
    workers = []
    for i in range(n):
        argument = dict(id=f"a{i}", claim="Scoped claim", evidence=[dict(source_id="source-a", locator="§2")],
                        reasoning="Evidence supports this bounded inference", assumptions="Same stated workload",
                        limits="No production measurement", counterargument="Alternative explanation",
                        response="Concede uncertainty", implication="Run isolated trial", reconsideration="New trace evidence")
        workers.append(dict(id=f"w{i}", agent_id=f"synthetic-agent-{i}", pool="paper" if i % 2 == 0 else "document", question=f"Distinct analytical question {i}",
                            coverage="Synthetic fixture only; not a reading record", arguments=[argument]))
    lead = dict(agent_id="synthetic-lead", opinion="Conditional trial", rationale="Evidence does not support full adoption",
                common_ground="Mechanism is understood", unresolved="Incremental latency", next_checks="Compare traces",
                reconsideration="Preagreed latency and quality gates", decisions=[dict(argument_id=f"a{i}", disposition="qualify", reason="Retain value but limit performance claim") for i in range(n)])
    return dict(sources=[dict(id="source-a", kind="document"), dict(id="source-b", kind="paper")],
                complexity=dict(independently_complex=False, industry_comparison=False, reason="Two substantive works"),
                mode="multi-agent", workers=workers, lead=lead)


class SynthesisContractChecks(unittest.TestCase):
    def test_unified_entry_and_renamed_plugin_discovery(self):
        import json
        skills=Path(__file__).resolve().parents[2]
        repo=Path(__file__).resolve().parents[5]
        plugin=skills.parent
        manifest=json.loads((plugin/".claude-plugin/plugin.json").read_text())
        self.assertEqual(manifest["name"],"crispe-deep-reading-plugin")
        self.assertEqual(manifest["version"],"3.1.0")
        market=json.loads((repo/".claude-plugin/marketplace.json").read_text())
        matches=[p for p in market["plugins"] if p["name"]==manifest["name"]]
        self.assertEqual(len(matches),1)
        self.assertEqual(matches[0]["source"],"./plugins/crispe-deep-reading-plugin")
        self.assertEqual(matches[0]["description"],manifest["description"])
        self.assertFalse(any(p["name"]=="crispe-deep-paper-reading-plugin" for p in market["plugins"]))
        entry=skills/"crispe-reading-router/SKILL.md"
        self.assertEqual((repo/"skills/crispe-reading-router/SKILL.md").resolve(),entry.resolve())
        text=entry.read_text()
        self.assertIn("before C0",text)
        for heading in ("Context","Role","Instruction","Specification","Performance","Example"):
            self.assertIn("## ["+heading+"]",text)
        self.assertIn("Do not recursively route",text)
        for path in skills.glob("*/SKILL.md"):
            self.assertEqual((repo/"skills"/path.parent.name/"SKILL.md").resolve(),path.resolve())
            self.assertIn("version: 3.1.0",path.read_text())

    def test_reviewer_discovery_version_and_framework(self):
        skill=Path(__file__).resolve().parents[2]/"crispe-perspective-reviewer/SKILL.md"
        text=skill.read_text()
        self.assertIn("name: crispe-perspective-reviewer",text)
        self.assertIn("version: 3.1.0",text)
        self.assertIn('version: "3.1.0"',text)
        for heading in ("Context","Role","Instruction","Specification","Performance","Example"):
            self.assertIn("## ["+heading+"]",text)
        repo=Path(__file__).resolve().parents[5]
        self.assertEqual((repo/"skills/crispe-perspective-reviewer/SKILL.md").resolve(),skill.resolve())

    def test_existing_stage_handoff_preserved(self):
        skills=Path(__file__).resolve().parents[2]
        contract=(skills/"crispe-reading-orchestrator/references/contracts.md").read_text()
        self.assertIn("C0–C3",contract)
        self.assertIn("old bundles need no reviewer field or migration",contract)
        import json
        fixture=json.loads((Path(__file__).parent/"contract-fixtures.json").read_text())["zh-CN"]
        spec=importlib.util.spec_from_file_location("legacy_builder",skills/"crispe-reading-site-writer/scripts/build_site.py")
        builder=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(builder)
        self.assertNotIn("reviewers",fixture)
        self.assertEqual(len(builder.validate(fixture,Path(__file__).parent)),2)

    def reject(self, mutate):
        data = fixture()
        mutate(data)
        with self.assertRaises((ValueError, KeyError, TypeError)):
            checker.validate(data)

    def test_two_to_five_workers_valid(self):
        for n in range(2, 6):
            with self.subTest(n=n):
                self.assertEqual(checker.validate(fixture(n))["workers"], n)

    def test_one_worker_is_not_multi_agent(self):
        with self.assertRaises(ValueError):
            checker.validate(fixture(1))

    def test_mixed_ten_workers_are_valid(self):
        self.assertEqual(checker.validate(fixture(10))["workers"],10)

    def test_mixed_eleven_workers_exceed_total_cap(self):
        with self.assertRaises(ValueError):
            checker.validate(fixture(11))

    def test_mixed_pool_cannot_exceed_five(self):
        data=fixture(7)
        for w in data["workers"]:w["pool"]="paper"
        data["workers"][-1]["pool"]="document"
        with self.assertRaises(ValueError):checker.validate(data)

    def test_pure_pool_cannot_exceed_five(self):
        data=fixture(6)
        data["sources"][1]["kind"]="document"
        data["sources"][0]["kind"]="document"
        for w in data["workers"]:w["pool"]="document"
        with self.assertRaises(ValueError):checker.validate(data)

    def test_mixed_pool_membership_required(self):
        self.reject(lambda d:d["workers"][0].pop("pool"))

    def test_duplicate_agent_identity_rejected(self):
        self.reject(lambda d: d["workers"][1].update(agent_id=d["workers"][0]["agent_id"]))

    def test_identical_assignments_rejected(self):
        self.reject(lambda d: d["workers"][1].update(question=d["workers"][0]["question"]))

    def test_all_reasoning_fields_required(self):
        for field in ("reasoning", "assumptions", "limits", "counterargument", "response", "implication", "reconsideration"):
            with self.subTest(field=field):
                self.reject(lambda d: d["workers"][0]["arguments"][0].pop(field))

    def test_evidence_locator_required(self):
        self.reject(lambda d: d["workers"][0]["arguments"][0]["evidence"][0].pop("locator"))

    def test_unapproved_source_reference_rejected(self):
        self.reject(lambda d: d["workers"][0]["arguments"][0]["evidence"][0].update(source_id="missing"))

    def test_omitting_dissent_rejected(self):
        self.reject(lambda d: d["lead"]["decisions"].pop())

    def test_every_decision_needs_reason(self):
        self.reject(lambda d: d["lead"]["decisions"][0].update(reason=""))

    def test_lead_cannot_be_a_worker(self):
        self.reject(lambda d: d["lead"].update(agent_id=d["workers"][0]["agent_id"]))

    def test_lead_needs_integrated_opinion_and_rationale(self):
        for field in ("opinion", "rationale", "unresolved", "next_checks", "reconsideration"):
            with self.subTest(field=field):
                self.reject(lambda d: d["lead"].pop(field))

    def test_simple_single_source_does_not_require_workers(self):
        data = fixture(0)
        data["sources"] = data["sources"][:1]
        data["mode"] = "single-agent"
        self.assertFalse(checker.validate(data)["multi_agent_required"])

    def test_multiple_documents_require_multi_agent(self):
        self.reject(lambda d: d.update(mode="single-agent"))

    def test_industry_sources_follow_the_same_substantive_count(self):
        data=fixture(0)
        for source in data["sources"]:
            source["kind"]="industry"
        data["mode"]="single-agent"
        with self.assertRaises(ValueError):
            checker.validate(data)

    def test_single_source_industry_or_complexity_triggers(self):
        for flag in ("industry_comparison", "independently_complex"):
            data = fixture(0)
            data["sources"] = data["sources"][:1]
            data["complexity"][flag] = True
            data["mode"] = "single-agent"
            with self.subTest(flag=flag), self.assertRaises(ValueError):
                checker.validate(data)

    def test_auxiliary_does_not_trigger_source_count(self):
        data = fixture(0)
        data["sources"][1]["kind"] = "auxiliary"
        data["mode"] = "single-agent"
        self.assertFalse(checker.validate(data)["multi_agent_required"])

    def test_fallback_requires_explicit_approval(self):
        data = fixture(0)
        data.update(mode="single-agent-fallback", fallback_reason="Host has no agent support")
        with self.assertRaises(ValueError):
            checker.validate(data)
        data["fallback_approved"] = True
        self.assertEqual(checker.validate(data)["mode"], "single-agent-fallback")


if __name__ == "__main__":
    unittest.main()
