# Collaboration walkthrough for human review / 多技能协作人工走查

Status: agent-performed document/interface review; human acceptance is pending. No new research or actual multi-agent run is implied. Version baseline: suite 3.0.0, portable bundle schema_version 1.
状态：Agent 已做文档/接口走查，人工验收待确认；不表示新增研究或实际跑过多 Agent。基线为套件 3.0.0、项目 schema_version 1。

## Main chain and sidecar / 主链与旁路

```text
crispe-reading-router / C0 前统一入口
    ├─ simple single paper → paper-analyst → report
    ├─ simple single document → document-analyst → report
    └─ complex/collection of any type → one crispe-reading-orchestrator
    ↓ complex route below; simple routes reuse optional requested output tail
C0 scope / 范围授权
    ↓ approved versions + shared budgets / 授权版本与全局预算
C1 paper-analyst or document-analyst / 按来源标准分析
    ↓ reports + claims + coverage / 原报告接口
C2 evidence-linker / 有据关系；单来源 no-op，无据可空
    ↓ same project.<locale>.json + reports / 原项目接口
C3 [only if requested] site-writer → html-slides / 按需建站
    ↓ verified HTML / 已验证网页
crispe-reading-pdf-exporter / 仅明确演示 PDF 时

C1/C2 ready evidence ─→ crispe-perspective-reviewer (worker role)
                           ↓ reasoned reports / 说理评论
                       lead adjudication / 主控综合
                           ↓ existing reports attached to C3 / 随原报告递交
```

The reviewer is a separate skill, not another required C-numbered stage or project field. Source reading, relations and presentation can be resumed at their original checkpoints. Complex analysis must complete genuine different-angle review before claiming final synthesis; a valid old bundle can still render a clearly limited draft. A direct reviewer call can return one prose review without activating the whole chain.
评论员是独立 skill，不是新增强制 C 阶段或字段；来源、关系和呈现仍按原检查点续接。复杂分析在声称最终综合完成前须做真实多角度评论，结构有效的旧包仍可渲染为有明确限制的草稿。直接调用评论员可只返回一份正文，不激活整链。

## Stage-by-stage ownership / 逐段职责

The router only classifies. Simple single sources go to the corresponding analyst under the current call lead; every complex/collection task uses one general orchestrator, including mixed work without a paper sub-orchestrator. C1 has explicit paper/document analysts; C2 may be no-op, and C3/PDF are requested tails. Resume/direct calls do not restart intake. Mixed sites use `study`, not a new enum. [Five scenarios](../../crispe-reading-router/references/scenarios.md) are the detailed review target.
router 只分流；简单单来源交对应分析师且当前调用者主控，全部复杂/集合共用通用编排，混合不另起论文子编排。C1 明确两类分析师、C2 可 no-op、C3/PDF 按需。续接/直接调用不重启；混合站用 study 不加枚举。详细审阅以[五场景](../../crispe-reading-router/references/scenarios.md)为准。

| Stage / 阶段 | Input / 输入 | Owner output / 所属产物 | Boundary / 不越界 |
|---|---|---|---|
| C0 lead / 主控 | User goal, supplied/approved sources / 目标及来源 | Versioned scope, budgets, exclusions, stop conditions / 固定范围预算 | No unnamed extra full texts / 不扩未具名全文 |
| C1 analyst / 分析师 | Approved source and question / 获批来源问题 | Full-reading report, coverage, claims, score, visuals / 全文报告、覆盖、主张、评分、原图清单 | No abstract-only full-reading claims / 不凭摘要称精读 |
| C1 document analyst / 文档分析师 | Approved document/product source / 获批文档产品来源 | Source-native report, status, coverage and claims / 原生报告、状态、覆盖、主张 | No invented paper structure or measured claims / 不编论文结构或实测 |
| C2 cross-link / 互链 | Endpoint reports and same v1 bundle / 双端报告及原包 | Typed relations, comparability, stable anchors / 类型关系、可比性、锚点 | No inferred relations promoted to fact / 不把猜关系变事实 |
| Reviewer sidecar / 评论旁路 | Existing evidence, distinct question, actual worker ID / 既有证据、差异问题、真实身份 | Located evidence + argument + objection/response / 定位证据、推理、异议回应 | No new scope, shared mutations or final lead verdict / 不扩范围、不改共享、不替主控裁决 |
| Lead synthesis / 主控综合 | Every worker argument / 全部论证 | Accept/qualify/reject/unresolved with reasons; one integrated opinion / 有理由逐项裁决及一个综合意见 | No vote-counting or omitted dissent / 不投票、不漏强异议 |
| C3 writer / 写作者 | Original bundle/reports plus review if available / 原包报告及可用评论 | Overview → branches → synthesis, stable links and offline site / 总分总及可读站点 | No new research or invented execution / 不补研究、不编执行 |
| html-slides / 写作知识 | Frozen narrative/design / 固定叙事设计 | Reveal structure/configuration knowledge / Reveal 结构配置 | No second competing renderer or research / 不造第二呈现器、不研究 |
| PDF export / 导出 | Verified HTML and explicit PDF request / 已验 HTML 及 PDF 请求 | Searchable PDF and actual checks / 可搜索 PDF 及检查 | No content redesign or paper reading / 不重读或重设计 |

## Agent scheduling / Agent 调度
At least two substantive papers/documents, substantial industry comparison or independent complexity triggers 2–5 analytical agents for pure-source tasks, or mixed paper/document pools each ≤5,total ≤10. Reuse source readers as reviewers with different questions; do not create five reading agents plus five critics. Typical split: mechanism/value, engineering/counterexample, industry alternatives. More than five sources can be divided across the same workers. Workers do not nest or write shared artifacts. Review-role availability does not itself prove a separate agent ran: verify dispatch receipts. If required agent support is unavailable/prohibited, ask before a labeled single-agent fallback. Independent render/export jobs are tool work, not extra analytical votes.
至少两份实质来源、较多业界比较或独立复杂性触发纯来源总计 2–5 个真实分析 Agent，混合材料双池各 ≤5、总计 ≤10；精读 worker 以不同问题复用为评论员，不搞五名阅读再五名批判。常见三分工：机制价值、工程反例、行业替代；超过五份来源仍分给同一组。worker 不嵌套、不写共享；评论 skill 可用不代表另一个 Agent 真跑过，核派发回执。所需 Agent 不可用/禁止时先问再标单 Agent 回退；独立渲染/导出是工具工作，不算额外分析投票。

## Manual review findings / 文档人工式走查结果
- Preserved: C0–C3 names/order, v1 bundle required fields, claim/relation ownership, report paths, source approvals and resume semantics. Existing fixture bundles validate without reviewer/audit fields.
  已保留：C0–C3 名称顺序、v1 必填字段、主张/关系职责、报告路径、来源授权及续接；旧夹具无需 reviewer/audit 字段仍可验证。
- Clarified: optional skill/sidecar does not mean complex-task evidence review may be skipped. Missing review leaves a visible quality gap, not a structural migration or destruction of completed stages.
  已澄清：skill/sidecar 可选不等于复杂任务可省评论；缺评论是显式质量缺口，不是结构迁移或推翻已完成阶段。
- Clarified: the lead owns synthesis, reviewers own arguments, writer owns presentation. Reviewer suggestions cannot silently overwrite source claims/scores/relations.
  已澄清：主控管综合、评论员管分论、writer 管呈现；建议不能静默改写来源主张、评分或关系。
- Verification limits: structural tests cannot prove actual delegation, evidence quality or industry capability status. Semantic review compares outputs with real sources/receipts; product documentation is not independent measurement.
  验证边界：结构测试不证明真实派发、证据质量或产品能力状态；语义走查须对真实来源/回执，产品文档不当独立测量。

## Human acceptance checklist / 供你确认的清单
0. Does the new pre-C0 entry route papers/documents/mixed sources correctly without adding duplicate intake? / 新 C0 前入口按材料分流且不重复接待是否正确？
1. Is `crispe-perspective-reviewer` the desired name and standalone role within this suite? / 名称及套件内独立角色是否合适？
2. Is the unchanged staged main chain plus C1/C2 sidecar review the intended integration? / 保留主链并在 C1/C2 旁路评论是否符合预期？
3. Is the pure ≤5 / mixed dual-pool ≤10 analytical-agent budget, with worker reuse, the desired budget? / 纯来源总计最多五人、混合双池各最多五人共十人并复用是否正确？
4. Is overview → attributed reasoning → one lead opinion, retaining dissent and reasons, the desired site structure? / 总览→归因论证→主控单一意见且保留异议理由是否正确？
5. Are both prose review reports and an optional audit JSON acceptable, with no v1 migration? / 正文报告与可选 JSON 均可、不迁移 v1 是否正确？

These are review items, not recorded human approval. Capture corrections before declaring the workflow human-accepted.
这些是待审项目，不是已获人工同意；先收修订意见，再声称人工验收。
