# Synthesis audit sidecar / 综合审计 sidecar

This optional separate JSON report records the analytical workflow; it does not extend `project.<locale>.json` or replace the C0–C3 handoff. When using it, run `python3 <skill-dir>/scripts/check_synthesis.py reports/synthesis-audit.json`; prose reports with equivalent argument/decision traceability remain valid. The checker validates structure, not source truth or actual agent execution. Verify agent/run IDs and report paths against real dispatch receipts; never invent them to satisfy the checker.
此可选独立 JSON 记录分析流程，不扩展项目包、不替代 C0–C3 递交。采用时运行检查器，具有等价论点/裁决追溯的正文报告仍有效。检查仅核结构，不证明来源真伪或 Agent 实跑；标识和报告路径须核对真实回执，不为过检查编造。

## Fields / 字段
- `sources`: unique `id` and `kind` (`paper`, `document`, `industry`, `auxiliary`). Each row is a deduplicated substantive work; classify mirrors/translations/generated navigation as auxiliary rather than padding source counts.
  `sources`：唯一 `id` 及类型；每行一份去重实质来源，镜像/翻译/生成导航作辅助，不凑触发数量。
- `complexity`: `independently_complex` boolean, `industry_comparison` boolean, and nonempty `reason`. Two substantive papers/documents (including `industry` documents) in any combination or either boolean trigger multi-agent analysis. One simple source does not.
  `complexity`：独立复杂性、业界多来源比较两个布尔及非空理由；实质论文/文档合计两份或任一布尔触发，多数单一简单来源不触发。
- `mode`: `multi-agent`, `single-agent`, or `single-agent-fallback`. Fallback requires nonempty `fallback_reason` and `fallback_approved: true`; it remains visibly not completed multi-agent review.
  `mode`：多 Agent、单 Agent 或单 Agent 回退；回退需理由及明确同意标记，仍不称完成多人评审。
- `workers`: actual unique `id`, `agent_id`, `question`, `coverage`, and `arguments`. Multi-agent mode has 2–5 workers for a pure source pool; mixed sources require explicit worker.pool (paper/document), each ≤5,total ≤10, at least one per pool. Questions and agent IDs are distinct; the lead is separate. Workers reused across stages appear once. No nested analysts or hidden extra reviewer batches.
  `workers`：真实唯一 worker/Agent 标识、问题、覆盖和论点；多 Agent 纯池2–5人；混合须逐worker记录pool为paper/document，各≤5总≤10且每池至少一人，问题和身份不同，主控不计入。复用只记一次，不嵌套或暗增批次。
- Each argument: globally unique `id`, `claim`, nonempty `evidence` array (`source_id`, `locator`), `reasoning`, `assumptions`, `limits`, `counterargument`, `response`, `implication`, `reconsideration`. Text fields are nonempty; use an explicit truthful “none identified within inspected scope” when appropriate, not an empty omission. Evidence may support uncertainty; it need not prove a positive claim.
  每论点：全局唯一 id、主张、非空证据数组（来源 id、定位）、推理、假设、局限、反对意见、回应、含义和重评条件；文本非空，无相应内容时如实说明范围内未发现，不能留空。证据可支撑未知，不必证明正面主张。
- `lead`: actual `agent_id`; `decisions` covers every returned argument exactly once with `argument_id`, `disposition` (`accept`, `qualify`, `reject`, `unresolved`) and `reason`; `opinion`, `rationale`, `common_ground`, `unresolved`, `next_checks`, `reconsideration` are nonempty text. State when nothing remains unresolved rather than omitting that field. In a single-agent mode `workers`/`decisions` may be empty; retain the lead's rationale and uncertainty.
  `lead`：真实身份；对每个返回论点恰好一次裁决、状态及理由；有非空综合意见、综合理由、共同认识、未决、后续验证和重评条件。无未决时说明而非省略。单 Agent 的 worker/裁决可空，但主控理由与不确定性保留。

Keep the audit/report in the authoring workspace. Publish readable attributed branches and one integrated rationale, not raw agent logs or private tool receipts. Static validation cannot determine whether a source count or complexity declaration was truthful: the lead must audit those against the approved scope.
审计/报告留编写工作区；浏览版展示可读归因分论和综合理由，不放原始日志或私有工具回执。静态检查无法判断数量或复杂度声明是否真实，主控仍须与获批范围核对。
