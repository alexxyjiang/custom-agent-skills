# Verification and evolution / 验证与演进

1. Validate canonical schemas with a mature validator for the chosen dialect, then examples and serialized
   runtime fixtures. Test wrong scalar types, omission/null, extra input fields and invalid output.
   成熟同方言校验器先验证 schema，再验证示例/真实序列化结果，覆盖类型、缺失/空、额外参数及非法输出。
2. Compare registered input schema with the canonical contract. Validate converter envelopes exactly;
   private search candidate pools must not become model/MCP output.
   比对注册契约，校验实际封装，内部候选不进入模型或 MCP 输出。
3. Check MCP and OAS projections against canonical schemas. Exercise actual adapters before claiming
   protocol integration; metadata export alone proves only export consistency.
   检查投影一致，实际协议适配测试后才声称已接入；仅导出只证明元数据一致。
4. Add optional output field without editing FTL; verify old consumers retain known fields. Removing or
   requiring fields, narrowing enum/range, or changing envelope requires a compatibility decision.
   新增可选输出不改 FTL；破坏性变化须显式兼容性决策。
5. Test semantic invariants separately: date windows [-5,+45], civil-day offsets, sorted single-word
   keywords <=10, regional IDs, estimates, hard filters, histogram quota and listing group provenance.
   语义独立测试：窗口、日期差、排序关键词、地区、预测、硬过滤、配额及来源。
6. Report precisely: schema checks, adapter tests, model trajectory evaluations and live upstream checks
   are different verification levels. Evals in this package are prompts, not executed benchmarks.
   如实区分 schema/适配/模型轨迹/上游；本包 evals 是提示词，不是已执行基准。

Examples can be checked using jsonschema Draft202012Validator if already available. Do not install it
implicitly. The bundled export script uses standard Python only and is not a schema validator.
已有 jsonschema 时可验证，缺失不隐式安装；导出脚本仅标准库，不冒充 schema 校验器。
