# Five reading routes and consistency review / 五种阅读动线与自洽性走查

The arrows below are skill/role handoffs, not separate agents. Router only classifies. Complex tasks have exactly one orchestrator lead and 2–5 actual analytical workers for pure tasks; mixed tasks have paper/document pools each ≤5, total ≤10; each worker may load the appropriate analyst and later the reviewer using the same identity. The lead owns budgets, merges, and reasoned decisions. Linker/reviewer calls by an existing worker do not create new agents. Site/deck requests alone do not add analytical complexity.
箭头是 skill/角色交接，不是每个都新 Agent。router 只分流，复杂任务唯一编排主控加纯来源共 2–5 个真实分析 worker；混合论文/非论文池各 ≤5、总计 ≤10；每人先加载对应分析师，后可同身份转评论员。预算、合并及裁决归主控；worker 加载关联/评论不增人数。建站/演示请求本身不增加研究复杂性。

## 1. Single paper / 单篇论文
```text
router → paper-analyst → source report → current lead's scoped conclusion
                                └─ [site requested] → site-writer → html-slides → HTML checks
                                                           └─ [deck PDF requested] → PDF exporter
```
For a simple supplied paper, C0 is the direct call's existing source approval; no separate orchestrator, mandatory workers or linker. C1 reads the whole paper under the paper standard. C2 is an explicit no-op (`relations: []` for a site); the lead may use ordinary appraisal lenses without pretending to have independent reviews. If the single paper itself needs substantial industry comparison or independent complex reasoning, escalate once to route 4's orchestrator structure, retaining paper-analyst instead of document-analyst. A bare topic with no named source is discovery, not this route.
简单已给定单论文：C0 是直接调用已获来源授权，不另调编排、不强制 worker/linker；C1 守全文标准，C2 显式 no-op，站点关系为空；主控可做普通评估但不冒称独立评论。若单论文本身需较多业界比较或独立复杂推理，则提升为第 4 种编排结构，但使用论文分析师。无具名来源的主题属于发现，不是此动线。

## 2. Paper collection / 论文集合
```text
router → reading-orchestrator [C0: versions, approvals, one global budget]
           ├─ 2–5 workers: paper-analyst [C1; multiple papers per worker if needed]
           ├─ same workers: perspective-reviewer [different questions; reused evidence]
           └─ evidence-linker [C2: ready endpoint reports, supported relations only]
         lead: dispositions + reasons → one synthesis report
           └─ [site/deck requested] site-writer [C3] → html-slides → HTML checks → [deck PDF] exporter
```
At least two independent substantive papers trigger real multi-agent analysis. Per-paper reading alone is not different-angle review: reuse workers for value, objections and alternatives. More than five papers do not create more than five analytical identities. C2 has no forced edge; a collection can legitimately produce an empty relation set with reasons. Report-only output stops after source/link/review synthesis. No subordinate collection orchestrator is dispatched, and no nested budget is allocated.
至少两篇独立实质论文触发真实多人；逐篇读不是多视角，复用 worker 审价值、异议及替代。超过五篇仍不超五身份。C2 不强建边，可说明理由返回空集；只要报告则综合后停。不派子集合编排器、不创建嵌套预算。

## 3. Simple non-paper material / 简单非论文材料
```text
router → document-analyst → source-native report → current lead's conclusion
                                  └─ [site/deck requested] site-writer → html-slides → checks
                                                                   └─ [deck PDF] exporter
```
One document/article/spec with no independent complexity or substantial comparison needs no orchestrator or mandatory reviewer pool. Document C1 inspects agreed sections/figures and distinguishes proposal/mock/documentation/observation/measurement. Do not invent a paper venue, experiments or Related Work. C2 is no-op; a requested site uses `study` and meaningful phrase groups. Prose-only reading requires no score, bundle or presentation libraries.
单文档/文章/规范且无独立复杂性、较多对比，不调编排、不强制评论池；文档 C1 检查约定章节/图并区分方案/mock/文档/观察/实测，不编会议实验或 Related Work。C2 no-op；请求站点用 study 和主题短语，纯正文不需评分、包或呈现库。

## 4. Complex non-paper material / 复杂非论文材料
```text
router → reading-orchestrator [C0]
           ├─ 2–5 actual workers: document-analyst [C1]
           ├─ same workers: perspective-reviewer [distinct arguments + rebuttals]
           └─ evidence-linker [C2 only if multiple substantive sources; empty allowed]
         lead: assess all arguments → reasoned conditional opinion
           └─ [requested] site-writer → html-slides → checks → [deck PDF] exporter
```
Triggers include at least two substantive documents, one independently complex design, or substantial industry comparison. An independently complex *single* source still needs different-angle workers but has C2 no-op; a design document plus three product references has document-native per-source appraisal and same-task capability comparison. Industry evidence is not automatically equivalent to a backend benchmark. If agents are unavailable/prohibited, obtain approval for a visibly single-agent fallback rather than silently lowering the standard.
包括至少两份实质文档、独立复杂单设计或较多业界比较。复杂但单来源仍有多角度 worker，C2 却 no-op；设计加三个产品做逐来源文档评估及同任务能力比较，不把业界功能当后端基准。Agent 不支持/禁止时先确认显式单 Agent 回退，不静默降标准。

## 5. Complex mixed material / 复杂混合材料
```text
router → reading-orchestrator [one C0, one lead, one budget]
           ├─ paper pool ≤5 + document/industry pool ≤5, total ≤10
           │    ├─ paper-analyst for papers
           │    └─ document-analyst for documents/product evidence
           ├─ evidence-linker for supported cross-source relations [C2]
           └─ same workers: perspective-reviewer for cross-source angles
         lead: reasoned adjudication → one integrated synthesis
           └─ [requested] site-writer [study identity] → html-slides → checks → [deck PDF] exporter
```
One paper plus one independent document already meets the two-substantive-source rule. Never send the paper subset to a second orchestrator: that would duplicate C0, budgets and final ownership. A worker can appraise multiple source types with the matching skills, but must state actual coverage. A documented product claim does not gain empirical strength by being compared with a paper. Keep facts, typed evidence relations and reviewer opinions distinct, and preserve the lead's unresolved dissent. Mixed is a routing classification; the existing site enum remains `study` (no new v1 value).
一论文加一独立文档已满足两来源；不把论文子集再送第二编排，否则重复 C0/预算/最终归属。worker 可对多个类型分别用匹配 skill，实读覆盖如实；产品声明不因和论文对比就升级实证。事实、类型关系、评论观点分开，保留主控未决异议。mixed 是路由分类，站点仍用既有 study，不加 v1 枚举。

## Shared optional tail and stage interfaces / 共用可选尾部与阶段接口
- Reports are the default. Site requests require a complete current v1 bundle and relative report/assets; this is adaptation of completed analysis, not a reason to rerun C1 or demand new reviewer fields. Single-source reports can skip C2, while stage IDs and empty relations stay valid.
  默认交报告；站点才要求完整 v1 包和相对报告/资源，这是适配已完成分析，不重读 C1、不加 reviewer 必填。单来源可跳 C2，编号与空关系仍有效。
- Writer owns HTML generation/layout checks; use html-slides only for deck authoring. Exporter accepts verified HTML reading decks when specifically asked for deck PDF. Do not force a prose PDF into this tail or produce HTML/PDF after report-only requests.
  writer 管 HTML 生成与版式，html-slides 仅为演示写作知识；exporter 仅接明确演示 PDF 请求的已验 HTML，不把正文 PDF 强塞此尾部，不在仅报告时产 HTML/PDF。
- Direct analyst/linker/reviewer/writer/exporter calls resume at their role; do not loop through router/orchestrator unless genuinely new complex scope needs coordination. Approval and source budgets are not multiplied by stages or workers.
  直接分析/关联/评论/写作/导出从原角色续接，不因加载而回 router/编排；仅新复杂范围需协调。授权与预算不随阶段/人数倍增。

## Logic audit / 自洽性审阅
| Check / 检查 | Resolution / 处理 |
|---|---|
| Who is lead? / 谁主控？ | Simple: current caller; complex: one orchestrator. Router never takes over C0. / 简单为当前调用者，复杂为唯一编排，router 不持有 C0。 |
| Who reads documents? / 谁读文档？ | Explicit document analyst, not reviewer or PDF-only paper analyst. / 明确文档分析师，不由评论员或论文分析师代替。 |
| Single source but complex? / 单来源却复杂？ | Multiple angles, no fabricated cross-source edges. / 多视角但不编跨来源关系。 |
| Collection but report-only? / 集合仅要报告？ | Synthesize and stop before C3. / 综合后停于 C3 前。 |
| Multiple skills vs multiple agents? / 技能数与人数？ | Role loads do not allocate new workers; reuse the same identities within source-pool limits. / 加载角色不新派，复用同组且遵守来源池配额的身份。 |
| Mixed ownership collision? / 混合主控冲突？ | No paper sub-orchestrator or nested budgets. / 无论文子编排、无嵌套预算。 |
| Unsupported relation or product claim? / 无据关系或产品声明？ | Empty C2 permitted; evidence status never upgraded by review. / C2 可空，评论不升级证据。 |
| Runtime proof? / 实跑证明？ | Route tests validate control logic only; worker receipts and evidence require actual task execution. / 路由测试只证控制逻辑，真实任务再核回执和证据。 |

## Mixed-pool amendment / 混合配额修订
Pure routes remain ≤5 analytical identities; complex mixed paper/document routes allow each pool ≤5, total ≤10. Each identity belongs to exactly one source pool and is reused for review/linking; no third reviewer pool. This amendment supersedes any earlier five-total wording in the five-route walkthrough.
纯来源仍≤5，复杂混合论文和非论文各≤5共≤10，身份固定归池并复用评论/关联，不设第三评论池；本修订替代动线中原全局五人措辞。
