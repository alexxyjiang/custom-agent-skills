#!/usr/bin/env python3
"""Export metadata projections from one canonical tool contract; no server execution."""
import argparse
import json
from pathlib import Path


def projections(contract):
    name = contract["name"]
    source_input = contract["inputSchema"]
    source_output = contract["outputSchema"]
    binding = contract.get("protocolBindings", {}).get("http")
    mcp = {"name": name, "description": contract["description"],
           "inputSchema": source_input, "outputSchema": source_output}
    spec = {"openapi": "3.1.0", "info": {"title": name, "version": contract["version"]},
            "paths": {}, "components": {"schemas": {"ToolInput": source_input,
                                                       "ToolOutput": source_output}}}
    if binding:
        query = binding["inputLocation"] == "query"
        if binding.get("responseEnvelope") == "content":
            spec["components"]["schemas"]["HttpResult"] = {
                "type": "object", "required": ["type", "content"], "properties": {
                    "type": {"const": binding["elementType"]},
                    "content": {"$ref": source_output["$id"]}}}
            response_ref = "#/components/schemas/HttpResult"
        else:
            response_ref = "#/components/schemas/ToolOutput"
        operation = {"operationId": name, "description": contract["description"],
                     "responses": {"200": {"description": "Successful structured result",
                         "content": {"application/json": {"schema": {"$ref": response_ref}}}}}}
        if query:
            operation["parameters"] = [{"name": key, "in": "query", "required": key in source_input.get("required", []),
                "schema": value} for key, value in source_input.get("properties", {}).items()]
        else:
            operation["requestBody"] = {"required": True, "content": {
                "application/json": {"schema": {"$ref": "#/components/schemas/ToolInput"}}}}
        spec["paths"][binding["path"]] = {binding["method"]: operation}
    return {"input.schema.json": source_input, "output.schema.json": source_output,
            "mcp-tool.json": mcp, "openapi.json": spec}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("contract", type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()
    contract = json.loads(args.contract.read_text())
    artifacts = projections(contract)
    if not args.output_dir.parent.is_dir():
        parser.error("Output parent directory must exist")
    args.output_dir.mkdir(exist_ok=True)
    for name, value in artifacts.items():
        path = args.output_dir / name
        if path.exists():
            parser.error(f"Refusing to overwrite: {path}")
    for name, value in artifacts.items():
        (args.output_dir / name).write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")
    print("Exported schema and protocol metadata; adapters are not implemented.")


if __name__ == "__main__":
    main()
