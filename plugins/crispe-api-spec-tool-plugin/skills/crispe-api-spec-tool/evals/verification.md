# Verification record / 验证记录

Date: 2026-12-14. Skill authoring/package checks, not application migration or model benchmark.
日期：2026-12-14；仅技能与包验证，非应用迁移或模型基准。

Passed / 已通过：
- skill-creator quick_validate.py: frontmatter and skill format / 元数据格式检查。
- 4 test_export_contract.py tests: canonical projection identity, runtime-context omission, optional
  output evolution and direct-result/HTTP-envelope mapping / 单一投影、上下文排除、可选演进及封装映射。
- Export CLI: four JSON files generated in an isolated temporary directory / 隔离目录导出四份 JSON。
- Marketplace/plugin manifest consistency and top-level symlink / 注册清单与软链接一致。
- JSON parsing and git diff whitespace checks / JSON 解析及空白检查。

Not executed / 未执行：
- Draft 2020-12 schema meta-validation and full example validation: jsonschema unavailable; no package
  installed implicitly / 缺 jsonschema，未隐式安装，未执行完整方言及示例校验。
- Real Spring AI/MCP/HTTP adapters, live search and with-skill/baseline model evals / 真实适配、搜索及模型对照。

Run the following with a pre-existing jsonschema environment / 已具备 jsonschema 时执行：
```bash
python3 scripts/validate_examples.py
```
