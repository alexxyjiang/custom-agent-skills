import json
import tempfile
import unittest
from pathlib import Path
from export_contract import projections

BASE = Path(__file__).resolve().parents[1]


class ContractExportTest(unittest.TestCase):
    def test_projections_reuse_canonical_schemas(self):
        for path in (BASE / "assets").glob("*.contract.json"):
            contract = json.loads(path.read_text())
            exported = projections(contract)
            self.assertEqual(exported["mcp-tool.json"]["inputSchema"], contract["inputSchema"])
            self.assertEqual(exported["mcp-tool.json"]["outputSchema"], contract["outputSchema"])
            self.assertEqual(exported["openapi.json"]["components"]["schemas"]["ToolInput"], contract["inputSchema"])
            self.assertEqual(exported["openapi.json"]["components"]["schemas"]["ToolOutput"], contract["outputSchema"])

    def test_date_runtime_context_is_not_an_argument(self):
        contract = json.loads((BASE / "assets/date-time.contract.json").read_text())
        self.assertEqual(set(contract["inputSchema"]["properties"]), {"timeZone"})
        self.assertNotIn("timing", contract["outputSchema"]["$defs"]["Festival"]["properties"])
        for example in contract["examples"]:
            self.assertEqual(set(example["output"]), set(contract["outputSchema"]["required"]))
            for festival in example["output"]["festivals"]:
                self.assertEqual(set(festival), set(contract["outputSchema"]["$defs"]["Festival"]["required"]))
                words = festival["productKeywords"]
                self.assertLessEqual(len(words), 10)
                self.assertEqual(words, sorted(set(words)))
                self.assertTrue(all(word.isascii() and word.isalpha() and word.islower() for word in words))

    def test_optional_addition_propagates_without_prompt_edits(self):
        contract = json.loads((BASE / "assets/date-time.contract.json").read_text())
        contract["outputSchema"]["properties"]["optionalLabel"] = {"type": "string"}
        exported = projections(contract)
        self.assertIn("optionalLabel", exported["mcp-tool.json"]["outputSchema"]["properties"])
        self.assertIn("optionalLabel", exported["openapi.json"]["components"]["schemas"]["ToolOutput"]["properties"])

    def test_date_http_envelope_maps_direct_output(self):
        contract = json.loads((BASE / "assets/date-time.contract.json").read_text())
        spec = projections(contract)["openapi.json"]
        envelope = spec["components"]["schemas"]["HttpResult"]
        self.assertEqual(envelope["properties"]["content"]["$ref"], contract["outputSchema"]["$id"])
        self.assertEqual(envelope["properties"]["type"]["const"], "currentDateTimeContext")
        self.assertEqual(spec["paths"]["/buyer/date-time"]["get"]["parameters"][0]["name"], "timeZone")


if __name__ == "__main__":
    unittest.main()
