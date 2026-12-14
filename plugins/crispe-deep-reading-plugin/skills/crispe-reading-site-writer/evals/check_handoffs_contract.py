import importlib.util
from pathlib import Path
import tempfile
import unittest

path=Path(__file__).resolve().parents[2]/"crispe-reading-orchestrator/scripts/check_handoffs.py"
spec=importlib.util.spec_from_file_location("handoffs",path)
module=importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class HandoffChecks(unittest.TestCase):
    def test_complete_requires_actual_artifact_and_checks(self):
        with tempfile.TemporaryDirectory() as name:
            root=Path(name)
            (root/"report.md").write_text("Fixture evidence report; not a real source reading")
            item=dict(id="c1",role="document-analyst",producer="fixture",scope="fixture",state="complete",
                      outputs=["report.md"],checks=[dict(name="fixture review",status="passed")],accepted_by="fixture-lead")
            data=dict(handoffs=[item])
            self.assertEqual(module.validate(data,root)["handoffs"],1)
            item["checks"][0]["status"]="not-run"
            with self.assertRaises(ValueError):module.validate(data,root)

    def test_missing_outputs_rejected(self):
        data=dict(handoffs=[dict(id="c1",role="paper-analyst",producer="fixture",scope="fixture",state="complete")])
        with self.assertRaises(ValueError):module.validate(data,Path.cwd())

    def test_noop_requires_reason(self):
        item=dict(id="c2",role="evidence-linker",producer="fixture",scope="single source",state="no-op")
        with self.assertRaises(ValueError):module.validate(dict(handoffs=[item]),Path.cwd())
        item["reason"]="Single source; no cross-source relations"
        self.assertEqual(module.validate(dict(handoffs=[item]),Path.cwd())["handoffs"],1)

    def test_reuse_requires_fingerprint(self):
        with tempfile.TemporaryDirectory() as name:
            root=Path(name);(root/"a").write_text("fixture")
            item=dict(id="c3",role="site-writer",producer="fixture",scope="fixture",state="complete",outputs=["a"],accepted_by="lead",checks=[dict(name="bounds",status="reused")])
            with self.assertRaises(ValueError):module.validate(dict(handoffs=[item]),root)
            item["checks"][0]["fingerprint"]="synthetic-test-fingerprint"
            module.validate(dict(handoffs=[item]),root)

    def test_escape_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            item=dict(id="c1",role="paper-analyst",producer="fixture",scope="fixture",state="partial",reason="fixture",outputs=["../outside"])
            with self.assertRaises(ValueError):module.validate(dict(handoffs=[item]),Path(name))


if __name__=="__main__":unittest.main()
