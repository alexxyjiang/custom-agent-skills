"""Cold preparation and skill quality rejection tests; no semantic-reading claims.
冷准备及技能质量拒绝测试，不宣称语义阅读完成。
"""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
import subprocess
import sys

SCRIPTS = Path(__file__).resolve().parents[2] / "crispe-reading-orchestrator/scripts"


def load(name):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


prepare = load("prepare_sources")
quality = load("check_skill_quality")


class ColdSourceChecks(unittest.TestCase):
    def manifest(self, root, text="Full source text 中文\nEND", suffix=".md"):
        (root / ("source" + suffix)).write_text(text)
        source = dict(id="source-a", kind="document", version="v1", approved=True, path="source" + suffix)
        path = root / "manifest.json"
        path.write_text(json.dumps(dict(sources=[source])))
        return path, source

    def test_complete_characters_and_unread_states(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name)
            text = "源文本 mixed text\n" * 10
            manifest, _ = self.manifest(root, text)
            report = prepare.prepare(manifest, root / "pack", max_chars=7)
            self.assertFalse(report["cache_used"])
            folder = root / "pack/source-a"
            pack = json.loads((folder / "reading-pack.json").read_text())
            self.assertEqual("".join((folder / b["path"]).read_text() for b in pack["blocks"]), text)
            self.assertTrue(all(b["inspection"] == "unread" for b in pack["blocks"]))
            self.assertEqual((folder / "original.md").read_text(), text)
            self.assertEqual(pack["status"], "prepared-not-read")

    def test_mirrors_deduplicated_but_not_marked_inspected(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name); manifest, source = self.manifest(root)
            source["work_id"] = "same-work"
            alias = dict(source, id="mirror")
            manifest.write_text(json.dumps(dict(sources=[source, alias])))
            sources, aliases = prepare.load_manifest(manifest)
            self.assertEqual((len(sources), len(aliases)), (1, 1))
            self.assertIn("not inspected", aliases[0]["reason"])

    def test_unapproved_or_remote_input_rejected(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name); manifest, source = self.manifest(root)
            for change in (dict(approved=False), dict(path="https://example.com/paper.pdf"), dict(id="../escape")):
                manifest.write_text(json.dumps(dict(sources=[dict(source, **change)])))
                with self.assertRaises(ValueError):
                    prepare.load_manifest(manifest)

    def test_existing_output_not_overwritten(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name); manifest, _ = self.manifest(root)
            output = root / "pack"; output.mkdir(); (output / "user-file").write_text("keep")
            with self.assertRaises(ValueError):prepare.prepare(manifest, output)
            self.assertEqual((output / "user-file").read_text(), "keep")

    def test_html_projection_flags_dynamic_and_visual_gaps(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name); manifest, _ = self.manifest(root, '<h1>Title</h1><script>hidden secret</script><img alt="chart"><p>Body</p>', ".html")
            prepare.prepare(manifest, root / "pack")
            folder = root / "pack/source-a"; pack = json.loads((folder / "reading-pack.json").read_text())
            text = "".join((folder / b["path"]).read_text() for b in pack["blocks"])
            self.assertIn("Body", text); self.assertNotIn("hidden secret", text)
            self.assertTrue(pack["dynamic_content"] and pack["visuals"] and pack["limitations"])

    def test_empty_page_is_coverage_gap(self):
        self.assertTrue(prepare.chunks([dict(locator="PDF page 2", text="")], 100)[0]["needs_visual_recovery"])

    def test_invalid_source_does_not_cancel_other_serial_sources(self):
        with tempfile.TemporaryDirectory() as name:
            root = Path(name); manifest, source = self.manifest(root)
            (root / "binary.md").write_bytes(b"\xff\xfe\xff")
            manifest.write_text(json.dumps(dict(sources=[source, dict(source, id="bad", path="binary.md")])))
            report = prepare.prepare(manifest, root / "pack", sequential=True)
            self.assertEqual(report["status"], "partial")
            self.assertEqual([s["status"] for s in report["sources"]], ["prepared-not-read", "blocked"])
            self.assertTrue((root / "pack/bad/original.md").is_file())

    def test_pure_preparation_ceiling(self):
        with tempfile.TemporaryDirectory() as name:
            root=Path(name);manifest,_=self.manifest(root)
            with self.assertRaises(ValueError):prepare.prepare(manifest,root/"pack",concurrency=6)
            self.assertFalse((root/"pack").exists())


    def test_parallel_cli_text_sources_preserve_all_content(self):
        with tempfile.TemporaryDirectory() as name:
            root=Path(name);manifest,source=self.manifest(root)
            sources=[]
            for i in range(3):
                (root/f"source-{i}.md").write_text(f"Entire new source {i} 中文\nEND")
                sources.append(dict(source,id=f"new-{i}",path=f"source-{i}.md"))
            manifest.write_text(json.dumps(dict(sources=sources)))
            output=root/"parallel"
            result=subprocess.run([sys.executable,"-B",str(SCRIPTS/"prepare_sources.py"),str(manifest),"--output",str(output),"--concurrency","3"],capture_output=True,text=True)
            self.assertEqual(result.returncode,0,result.stderr)
            report=json.loads((output/"preparation.json").read_text())
            self.assertFalse(report["cache_used"])
            self.assertEqual(len(report["sources"]),3)
            for i in range(3):
                folder=output/f"new-{i}";pack=json.loads((folder/"reading-pack.json").read_text())
                self.assertEqual("".join((folder/b["path"]).read_text() for b in pack["blocks"]),f"Entire new source {i} 中文\nEND")


class SkillQualityChecks(unittest.TestCase):
    def text(self):
        return '---\nname: fixture\nversion: 3.0.0\nmetadata:\n  version: "3.0.0"\n---\n' + "\n".join("## [" + h + "] / 中文标题\nRead approved sources only.\n只读获批来源。\n" for h in quality.FRAMEWORK)

    def inspect(self, text):
        with tempfile.TemporaryDirectory() as name:
            root=Path(name)/"fixture";root.mkdir();path=root/"SKILL.md";path.write_text(text)
            return quality.inspect(path)

    def test_valid_crispe(self):
        self.assertFalse(self.inspect(self.text())["errors"])

    def test_missing_duplicate_reordered_sections_rejected(self):
        for text in (self.text().replace("## [Role]", "## Role"), self.text()+"\n## [Role]\nEnglish text\n中文说明", self.text().replace("[Role]", "[TEMP]").replace("[Context]", "[Role]").replace("[TEMP]", "[Context]")):
            with self.subTest(text=text[-60:]):self.assertTrue(self.inspect(text)["errors"])

    def test_missing_language_rejected(self):
        self.assertTrue(self.inspect(self.text().replace("只读获批来源。", ""))["errors"])

    def test_numeric_and_polarity_risks_not_certification(self):
        risks=quality.risk_pairs("Use no more than 5 workers.\n使用 10 个 worker。")
        self.assertIn("numeric-difference",[x["kind"] for x in risks])
        self.assertIn("polarity-review",[x["kind"] for x in risks])

    def test_unreviewed_or_stale_review_not_passed(self):
        result=self.inspect(self.text());self.assertEqual(quality.review_status(result,{}),"semantic-review-pending")
        entry=dict(sha256=result["sha256"],reviewer="fixture",notes="Synthetic fixture only",sections={k:dict(sha256=v,verdict="aligned",reason="Synthetic fixture") for k,v in result["sections"].items()})
        ledger=dict(skills={"fixture":entry})
        self.assertEqual(quality.review_status(result,ledger),"agent-reviewed-aligned")
        entry["sha256"]="stale"
        self.assertEqual(quality.review_status(result,ledger),"semantic-review-pending")

    def test_unresolved_warning_cannot_hide_behind_section_approval(self):
        result=self.inspect(self.text()+"\n\nUse no more than 5 workers.\n使用 10 个 worker。\n")
        self.assertTrue(result["risks"])
        entry=dict(sha256=result["sha256"],reviewer="fixture",notes="Synthetic fixture",sections={k:dict(sha256=v,verdict="aligned",reason="fixture") for k,v in result["sections"].items()})
        self.assertEqual(quality.review_status(result,dict(skills={"fixture":entry})),"semantic-review-pending")


if __name__ == "__main__":unittest.main()
