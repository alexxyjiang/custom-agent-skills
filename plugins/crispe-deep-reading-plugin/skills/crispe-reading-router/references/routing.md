# Entry routing and compatible source appraisal / 入口路由与兼容来源评估

## Entry decision / 入口判断
The authoritative call sequences are [the five scenarios](scenarios.md). Router only selects the route: simple single sources call the matching analyst; every complex/collection task uses one general orchestrator. Direct role calls, valid C1/C2 handoffs and presentation edits retain their entry points. Mixed is a routing classification, stored as `study` for a mixed research site, not a new enum. Never classify by PDF extension or internal storage keys alone.
权威调用序列见[五场景](scenarios.md)；router 只分流，简单单来源直达对应分析师，复杂/集合均用唯一通用编排。直接角色调用、有效 C1/C2 交接和呈现修改保留原入口。mixed 是路由分类，混合研究站存 study，不加枚举，不只按 PDF 或存储键分类。

| Actual material / 材料 | C1 route / 分析路线 | C2 relation policy / 关系策略 | C3 identity / 站点身份 |
|---|---|---|---|
| Papers as primary targets / 论文为主 | Paper analyst; general orchestrator for complex/collection tasks / 论文分析师，复杂/集合才通用编排 | Existing typed evidence edges / 原类型证据边 | `papers`; `READ・THINK・PRESENTATION` |
| Documents, specs, webpages / 文档规范网页 | Document analyst; general orchestrator for complex/collection tasks / 文档分析师，复杂/集合才通用编排 | Only evidenced relations; empty allowed / 只记有据关系，可空 | `study`; 2–3 topical phrase groups / 主题短语 |
| Product/industry comparison / 业界对比 | Bounded approved products, same-task matrix, dated status / 有限产品、同任务矩阵、有日期状态 | Similar UI is not backend equivalence / UI 相似不等于后端同构 | `study`; topic-specific or `READ・THINK・APPLY` |
| Mixed sources / 混合 | Per-source paper/document standards, one global scope / 逐来源标准，全局范围 | Do not pool incompatible metrics or invent citations / 不合并不可比指标、不编引用 | `study`, unless an existing paper-primary identity was explicitly approved / 已确认论文为主身份则保留 |

## Existing v1 source mapping / 沿用 v1 来源映射
Do not rename or remove `papers`, `paper_id`, `approved_full_text`, `claims`, `relations` or report fields. For non-paper studies these keys store approved source records. Preserve IDs and count every substantive accessed source against the declared access budget; record this mapping in the scope log. A source URL must be real and its version/dated snapshot truthful; unresolved local-only provenance remains an explicit partial handoff rather than a fabricated HTTP link.
不改/删既有 papers、paper_id、approved_full_text、claims、relations 或报告字段；非论文研究中这些键存获批来源记录。保留 id，实质访问来源计入声明预算，并在日志说明映射。来源 URL 必须真实，版本/日期快照准确；仅本地且未解来源显式部分交接，不编 HTTP 地址。

- `read_coverage`: record the actual document sections/figures/version inspected, with unread portions explicit. Source-native completeness replaces a nonexistent Related Work section, not the duty to read relevant evidence.
  覆盖按实际文档章节/图示/版本记录，未读明确；无 Related Work 不编造，但不免除阅读相关证据。
- Claim `paper-claim` in a non-paper source is a compatibility enum meaning an attributed source-author claim, not scholarly validation. Add the source type and limitation in claim/report prose. `external-evidence` and `analyst-inference` keep their meanings.
  非论文 paper-claim 仅兼容表示原作者主张，不是科研认证；正文写来源类型与限制。其他证据/推论枚举含义不变。
- A required numeric 1–4 card score for a study is an explicitly labeled reading-priority/relevance judgment, grounded in existing claim IDs; it is not field-defining scientific impact, product superiority or engineering readiness. Explain the scope in its rationale and visible collection prose. Do not change paper score semantics for existing paper projects.
  研究卡片必需的 1–4 数值明确解释为阅读优先级/相关性，依现有主张 id；不是科研影响、产品优劣或工程成熟度，理由与首页文字说明范围。不改变既有论文评分语义。
- Relations use only existing types when their evidence warrants it. Do not turn two documents mentioning a concept into `cites`, or product similarity into `replicates`. Unrelated source groups may have no edges.
  仅在证据支持时用既有关系类型，不把提同概念当引用、不把产品相似当重复验证；来源组可无边。

## Compatibility and completion / 兼容与完成
The router adds no mandatory project field or approval to an existing C0–C3 handoff. The current direct-call lead handles simple tasks; one general orchestrator owns complex C0/scheduling/synthesis; paper/document analysts own their respective C1 standard. Cross-source C2 and requested C3 preserve v1 transport, and single-source C2 is an explicit no-op. Reviewers reuse the source pools (pure ≤5; mixed each ≤5,total ≤10); final synthesis stays with the current lead. Do not call a second paper-only orchestrator for mixed inputs.
router 不给旧 C0–C3 添字段或授权；简单任务由当前调用主控持有，复杂 C0/调度/综合归唯一通用编排，两类分析师各管 C1。跨来源 C2 与按需 C3 保留 v1，单来源 C2 显式 no-op。评论共用来源池（纯来源 ≤5；混合各 ≤5、总计 ≤10）、综合仍归当前主控；混合不再调第二个论文专用编排。
