# Multi-perspective takeaways / 多立场综合总结

## Purpose and boundaries / 目的与边界
Use this method when a reading site's conclusion needs to distinguish understanding, endorsement, criticism and action, or when new feedback changes the interpretation. A stance is an analytical lens, not an emotion, an extra source, or a fictional person's opinion. Understanding a claim does not endorse it; lacking evidence does not establish that it is false. Use the same inspected evidence across lenses and preserve its limitations.
站点结论需区分理解、赞同、批判和行动，或反馈改变解读时使用。立场是分析视角，不是情绪、额外来源或虚构人物意见。理解主张不等于认同，缺少证据不等于证明错误；不同视角共用已检查证据并保留其局限。

## Common lenses / 常见立场
Select only lenses that change a meaningful conclusion or decision; this is a menu, not a checklist to fill on every page.
仅选能改变重要结论或决策的立场；下表是备选菜单，不要求每页全部填满。

| Lens / 立场 | Question and useful conclusion / 核心问题与可用结论 |
|---|---|
| Understanding / 理解 | What is actually claimed, and how does it work? Reconstruct the mechanism without endorsing its effects. / 实际主张和机制是什么？准确重构，不替效果背书。 |
| Charitable reconstruction / 善意重构 | What is the strongest reasonable interpretation consistent with the text? State extra assumptions explicitly. / 与原文一致的最强合理解释是什么？显式标注额外假设。 |
| Evidence-backed agreement / 有依据赞同 | Which specific claim is supported, by which evidence and in which scope? / 具体赞同哪项主张、凭何证据、限何范围？ |
| Conditional agreement / 条件性赞同 | Under what workload, data, budget or contract would it be acceptable? / 在何种负载、数据、预算或契约下可以接受？ |
| Skepticism / 审慎怀疑 | Which decisive evidence is missing? Withhold judgment rather than asserting failure. / 缺哪项关键证据？暂不认可，不直接断言失败。 |
| Critical appraisal / 批判审查 | Are there invalid inferences, hidden costs, unfair baselines or unresolved dependencies? / 有无推理跳跃、隐性成本、不公平基线或未闭合依赖？ |
| Counterexample / 反例检验 | What concrete case challenges a universal claim, and which assumption does it break? / 哪个具体场景挑战普遍主张，破坏了哪项假设？ |
| Falsification-oriented / 可证伪检验 | What observation or experiment would overturn the judgment? / 什么观测或实验能推翻当前判断？ |
| Comparative / 比较权衡 | Does a simpler alternative achieve the same goal at lower cost under comparable conditions? / 相同条件下，更简单替代能否以更低成本达成目标？ |
| Pragmatic adaptation / 务实借鉴 | Which separable mechanism can we reuse without accepting the whole architecture? / 不接受整套架构时，哪些独立机制仍可借用？ |
| User/task-centered / 用户与任务视角 | Who benefits, who pays, and does task success improve? / 谁受益、谁承担成本，任务成功是否改善？ |
| Engineering/operations / 工程与运维视角 | What is implementable, observable, recoverable and affordable? / 是否可实现、可观测、可恢复且成本可承受？ |
| Long-term/evolutionary / 长期与演进视角 | How do maintenance, migration and lock-in change the conclusion over time? / 维护、迁移和绑定成本如何改变长期判断？ |
| Suspension / 保留判断 | Is evidence insufficient or genuinely conflicting? State what remains undecidable. / 证据不足或真正冲突时，哪些问题暂时无法判断？ |

## Lead-agent overview → worker arguments → reasoned synthesis / 主控总览 → 子任务分论 → 有理由的综合

### Trigger and hard cap / 触发与硬上限
Use multiple actual analysis subagents when the approved task includes **at least two substantive papers, at least two substantive documents, or substantial multi-source industry research such as a three-product comparison**. One paper/document alone does not trigger delegation by count; an independently complex question or substantial industry comparison may still trigger it. Count distinct substantive source works, not mirrored formats, translations, generated reports, navigation pages or repeated copies. Do not fetch extra material merely to cross the threshold. For a simple single-source task the lead agent may apply relevant lenses itself and must say so honestly.
获批任务含**至少两篇实质论文、至少两份实质文档，或需要较多业界资料的研究（如三个竞品对比）**时，使用多个真实分析子 Agent。单篇/单份不按数量触发；问题本身复杂或需较多业界比较仍可触发。统计独立实质来源，不把同文不同格式、翻译、生成报告、导航页或重复副本算新来源；不为达到阈值扩资料。简单单来源可由主 Agent 自行采用相关视角并如实说明。

Pure paper or pure non-paper complex tasks use 2–5 actual analytical workers total. Complex mixed tasks use two source pools: **paper ≤5, document/industry ≤5, total ≤10**, at least one per pool and two overall; normally start 2+2. Each identity belongs to exactly one pool for the whole run even when reviewing both source types. Reuse these identities for linking and review: no third reviewer pool, nested spawning or sequential batches to evade caps. Host limits may require smaller concurrent waves. The lead is separate; tool/render subprocesses are not analysts or independent opinions. If actual agents are unavailable/prohibited, disclose and ask before a labeled single-agent fallback.
纯论文或纯非论文复杂任务总计 2–5 个真实分析 worker；复杂混合分 **论文 ≤5、文档/行业 ≤5、总计 ≤10**，每池至少一人、总计至少两人，通常先 2+2。同身份全程只归一个池，即使评论涉及两类来源；关联/评论复用原身份，不设第三评论池、不嵌套、不用串行批次绕配额。宿主更低则分波次并发；主控不计 worker，工具/渲染不是分析员或独立意见。无真实 Agent 或禁止时说明、先问再标记单 Agent 回退。

### Lead brief and worker assignments / 主控简报与分工
The lead states the overall question, source/version set, actual complexity trigger, acceptance criteria, exclusions, shared evidence inventory and a source-pool assignment map. Its opening overview is the question and provisional decision frame, not a demanded verdict. Give workers independent, materially different analytical questions; an assigned lens is not an instruction to agree or disagree. A useful three-way split is (1) faithful mechanism and best supported benefit, (2) counterexamples, costs and engineering feasibility, (3) comparable alternatives/industry capabilities and adoption conditions. A user/task or long-term specialist may be added when needed. One-worker-per-paper reading alone does not fulfill different-angle review: reuse those workers to challenge cross-source claims after source reports are ready.
主控先给总问题、来源版本集、实际触发原因、验收、排除、共享证据清单及来源池 worker 分工图。开场总览是问题与暂定决策框架，不是要求接受的结论。每 worker 的分析问题独立且有实质差异，指定视角不强迫赞同/反对。常用三分工：①忠实机制及最有据价值；②反例、成本与工程可行性；③可比替代/业界能力与采用条件；有必要再加用户任务或长期演进。仅按论文逐篇派发不等于多角度审查：来源报告就绪后复用这些 worker 质询跨来源主张。

Freeze a common approved-source baseline, divide global budgets rather than multiplying them, isolate outputs, and reuse full-reading reports. Workers may inspect relevant original passages to verify a disputed point, but do not claim independent full reading when they only received reports. First-pass workers receive the question and evidence, not each other's verdicts; focused follow-up can then exchange the strongest objection. Keep disagreement about facts separate from assumptions, priorities and contexts. The lead retains shared-file ownership and does not duplicate active worker analysis.
固定共同获批来源基线，全局预算分配而非倍增，输出隔离并复用精读报告。worker 可为争议核验原文片段，只读报告时不能冒称独立全文精读。首轮各 worker 接收问题与证据，不预先接收他人结论；之后可围绕最强异议做聚焦回应。区分事实、假设、优先级与情境分歧；主控持有共享文件且不重复进行活跃 worker 的分析。

### Each worker must argue its view / 每个子 Agent 必须说理证明
Return an actual agent/run identifier, assigned question, inspected source/coverage and a concise position. Each material argument must include **a scoped claim, precise evidence references, the reasoning connecting evidence to claim, explicit assumptions/limits, the strongest relevant counterargument with a response, a decision implication and a reconsideration condition**. A response may concede or narrow the claim. A position label or summary alone is insufficient; “unproven” is a valid conclusion when explained. Empirical support, formal proof and engineering inference must remain distinct: “prove the viewpoint” does not authorize inventing experiments or upgrading inference into proof. Report missing evidence and actual budget use.
交付真实 agent/run 标识、分配问题、实读来源/覆盖及简洁立场。每个重要论点须含**有范围的主张、精确证据引用、证据到主张的推理、明确假设/局限、最强相关反对意见及回应、决策含义和重评条件**。回应可承认异议或缩小结论；只有立场标签或摘要不合格，有理由的“尚未证明”是有效结论。区分实证支持、形式证明及工程推断，“证明观点”不授权编实验或把推断升为证明。回报证据缺口及真实预算用量。

### Lead-agent adjudication and site layout / 主 Agent 裁决与站点结构
Read every returned argument and verify disputed decisive locators before synthesizing. For each material argument record **accept / qualify / reject / unresolved**, the reason, its source/worker provenance and how it changes the decision. Reconcile contradictions or preserve them explicitly; do not silently omit the strongest dissent, count votes, concatenate reports, or let a confident worker substitute for evidence. Separate subagents sharing one source are still not independent empirical replications.
主控阅读全部返回论证，综合前核对有决定性的争议定位。逐项重要论点记录**采纳/限定/拒绝/未决**、理由、来源/worker 归因及对决策的影响。解决矛盾或显式保留，不能静默删最强异议、数票、拼报告，或以 worker 自信替代证据。多个 Agent 共用同一来源仍不构成独立实证重复验证。

Present the site as **overview conclusion → attributed branch arguments → one lead-agent synthesis with reasons** (总—分—总). Lead with a concise current recommendation and scope; expose each worker's reasoning/evidence and counterargument on readable linked pages; finish with one integrated opinion explaining decisive evidence, accepted value, rejected or qualified claims, residual dissent/unknowns and next validation/reconsideration conditions. This opinion may be conditional or suspend adoption: “one opinion” does not require certainty or eliminate dissent. Link the overview back to the full rationale. Use existing claims/cards/takeaway/report fields, and keep audit artifacts separate from the browser release.
站点采用**总览结论 → 有归因的分支论证 → 主控有理由的单一综合意见**，即总—分—总。先简述当前建议和范围；以可读互链页展示各 worker 的推理、证据和反对意见；最后形成一个整合意见，解释决定性证据、采纳价值、拒绝/限定主张、剩余异议/未知及下一步验证/重评条件。该意见可有条件或暂缓采用，“一个意见”不等于确定无疑或消灭异议。总览回链完整理由；复用既有 claims/cards/takeaway/report，审计资料不混入浏览发布版。

The optional `crispe-perspective-reviewer` skill implements one worker's role alongside the unchanged analyst→cross-link→writer handoff. Keep reasoned reviews and lead decisions in existing prose reports, or use the optional [synthesis audit sidecar](synthesis-audit.md); `check_synthesis.py` checks its count/traceability. Neither format adds mandatory v1 fields or a new numbered stage. Compare claimed identities/coverage with real dispatch receipts; structural checks cannot certify source truth or execution.
可选 `crispe-perspective-reviewer` 执行单个 worker 的评论角色，旁路协作不改变分析→互链→写作接口。说理评论及主控裁决可保留在既有正文报告，或采用可选[综合审计 sidecar](synthesis-audit.md)并用检查器核人数/追溯；均不加 v1 必填字段或编号阶段。标识/覆盖须核真实回执，结构检查不证明证据真实或执行。

## From lenses to a synthesis / 从立场到综合意见
1. Establish one factual floor: exact claim, source/version/locator, observations, unknowns and evidence type. Reuse existing claim IDs; do not generate additional research just to populate opinions.
   先固定事实底座：准确主张、来源/版本/定位、观测、未知与证据类型；复用已有主张 id，不为填意见额外扩大研究。
2. Select a small relevant subset, typically 3–5 lenses for a substantial site summary, fewer when sufficient. If the complexity trigger above applies, obtain those perspectives from actual subagents under the source-pool limits rather than one agent role-playing them. Keep faithful reconstruction, strongest supported benefit and strongest relevant objection distinct; do not manufacture disagreement when evidence converges.
   为实质性站点总结选少量相关立场，通常 3–5 个，够用时更少；符合上述复杂度触发时，由遵守来源池配额的真实子 Agent 提供，不由单 Agent 扮演。区分忠实理解、最有据价值和最相关强异议；证据一致不制造分歧。
3. For each selected lens write: **stance → scoped conclusion → evidence/locator → assumptions and limits → what would change it → decision implication**. Identify it as analyst interpretation unless an actual inspected speaker/source holds that view. Stakeholder impact inferred by the analyst is not stakeholder testimony.
   每个立场写清：**立场 → 有范围的结论 → 证据/定位 → 假设与局限 → 什么会改变判断 → 决策影响**。除非真实已读来源明确持该观点，否则标为分析者解读；推断干系人影响不是干系人证词。
4. Synthesize by evidence quality and applicability, not vote count or equal airtime: **shared ground; conditional agreement; unresolved disagreement/unknowns; current recommendation; reconsideration triggers**. Explain whether disagreement concerns facts, assumptions, priorities or applicable contexts. Multiple lenses are not independent confirmations, and a synthesis may conclude that one view is unsupported.
   按证据质量与适用性综合，不数票、不均分篇幅：**共同认识、条件性共识、未决分歧/未知、当前建议、重新评估触发条件**。说明分歧来自事实、假设、优先级还是适用情境；多个视角不是多份独立证据，也可明确某观点无依据。
5. Keep page-level takeaways short and scoped; reserve the matrix and synthesis for appropriate summary/continuation pages. Preserve canonical anchors and links to the original evidence. Use existing claims/cards/takeaway/report fields; no schema extension is required. If a reader requested a particular stance, lead with it while preserving evidence and material counterevidence.
   单页 takeaway 保持简短且有范围，矩阵与综合意见放总结或续页；保留正式锚点和原始证据链接。复用 claims/cards/takeaway/report 字段，不需扩 schema。读者指定某立场时可优先呈现，但保留证据及重要反证。

## Optional industry capability comparison / 按需业界能力对比
When a takeaway depends on feasibility, alternatives, maturity or adoption, check whether inspected industry evidence would materially change the recommendation. Reuse approved product research first. If more research is needed, propose a bounded candidate set and selection rationale; do not silently expand the agreed sources, assume a Top 3, or let presentation work replace analysis. Respect explicit research budgets and confirmation boundaries; ask one focused scope question when needed. No comparison is necessary for a narrow source-only summary.
当 takeaway 涉及可行性、替代方案、成熟度或采用决策时，判断业界证据是否会实质改变建议。先复用获批产品研究；需新增研究时提出有边界的候选及选择依据，不静默扩来源、不默认 Top 3、不以呈现代替分析。遵守研究预算与确认边界，必要时一次澄清范围；仅总结原文的小任务不必强加竞品调研。

Use the same user task, capability definition and acceptance criteria across products and the proposal. Relevant dimensions may include entry/interaction, intent/refinement, inventory grounding and freshness, comparison/explanation, context/state continuity, latency/cost, availability/regions/plan, integration contracts, failure recovery and operational maturity. Choose pertinent dimensions only. For each cell record the concrete capability, dated source/locator, evidence status (observed, documented, announced, unknown) and limits. “Observed” requires an actual recorded check; official documentation remains documented rather than independent validation. Unknown is not absent, and a launch announcement alone does not establish current universal availability.
对产品与待评方案使用相同用户任务、能力定义和验收条件。按需选入口/交互、意图/筛选、库存关联与新鲜度、比较/解释、上下文/状态延续、延迟/成本、可用地区/套餐、集成契约、失败恢复和运维成熟度。每格写具体能力、有日期的来源/定位、证据状态（实际观察、文档描述、已宣布、未知）及局限。“实际观察”必须有真实检查记录；官方文档仍是文档证据，不等于独立验证。未知不等于不存在，发布公告不证明当前全面可用。

Feed the matrix into relevant lenses: agreement can cite demonstrated usefulness, skepticism can expose coverage or evidence gaps, comparison can identify a simpler alternative, and pragmatic adaptation can isolate reusable mechanisms. Similar UI behavior does not prove the same backend design, necessity of a unified architecture, comparable latency, or causal benefit. Do not rank, pool metrics or claim leadership without comparable tasks, data, resources and evaluation. Finish with what to borrow, what not to infer, remaining gaps and a local validation/decision condition. Attribute real product claims; do not invent customer or competitor opinions.
将矩阵用于相关立场：赞同可引用有依据的用途，怀疑指出覆盖或证据缺口，比较识别更简单替代，务实借鉴抽取可复用机制。相似 UI 不证明后端相同、大一统架构必要、延迟可比或因果收益。任务、数据、资源和评测不可比时不排名、不合并指标、不称行业领先。最终说明借什么、不能推出什么、剩余缺口及本地验证/决策条件；真实产品声明准确归因，不编用户或竞品观点。

### Capability comparison example / 能力对比示例
For Galaxy, compare a task such as “refine existing listing candidates without losing context” across the approved Amazon, Google and ChatGPT material. Describe documented inline comparison, dynamically updated result panels or candidate feedback only at the scope/date actually inspected. Mark backend routing and incremental keyword latency unknown when not disclosed. The combined takeaway may favor trying a feedback mechanism while withholding endorsement of Galaxy's mandatory front door. Product capability evidence strengthens or narrows a lens; it is not an extra analyst vote.
Galaxy 可选“保留上下文并筛选现有 listing 候选”任务，对照获批的 Amazon、Google、ChatGPT 材料；仅按已检查范围和日期描述文档中的原位比较、动态结果面板或候选反馈。未公开的后端路由、关键词增量延迟标未知。综合意见可支持试验反馈机制，同时保留对 Galaxy 强制前门的判断。产品能力证据用于增强或限定立场，不算额外分析者投票。

## Galaxy example / Galaxy 示例
The following is a teaching outline of possible argument branches, not a record of dispatched agents or independent experiments. The actual Galaxy-style task spans multiple documents and three products, so it triggers 2–5 real analytical subagents. A practical assignment is mechanism/value, engineering/latency criticism, and industry alternatives; each must supply evidence and reasoning before the lead can issue the synthesis below as an actual result.
下表是可能论证分支的教学提纲，不是已派发 Agent 或独立实验记录。Galaxy 式任务涉及多文档与三个产品，应触发 2–5 个真实分析子 Agent；可分机制/价值、工程/延迟批判、业界替代三组，每组实际提供证据和推理后，主控才能将下述综合作为实际结果交付。

| Lens / 立场 | Conclusion with evidence and boundary / 结论、证据与边界 |
|---|---|
| Understanding / 理解 | Principles 1–2 propose intent-based routing with a keyword path avoiding the LLM; this explains the intended mechanism, not measured low latency. / 原则 1–2 提出按意图路由，关键词绕过 LLM；只解释机制，不证明低延迟。 |
| Conditional agreement / 条件性赞同 | Retaining existing keyword behavior is valuable if new routing stays off its blocking path or fits a measured budget; this is a condition, not an observed result. / 若新增路由不阻塞原搜索或落入实测预算，保留关键词路径有价值；这是条件而非实测。 |
| Critical appraisal / 批判审查 | Avoiding the LLM does not remove detection, memory or orchestration costs. The source labels ~25 ms as TODAY, so it cannot automatically be charged entirely as new cost. / 绕过 LLM 不消除检测、memory 和编排成本；原文约 25 ms 标为 TODAY，也不能全部算新增。 |
| Comparative adaptation / 比较借鉴 | Explicit Ask/Compare is a testable alternative; shared components can be reused without committing every search to global orchestration. Its relative benefit remains unmeasured. / 显式 Ask/Compare 可作对照；复用组件不必让所有搜索走全局编排，其相对收益仍未测。 |
| Suspension and test / 保留判断与验证 | Neither “latency preserved” nor “detection definitely exceeds budget” is established. Compare old/new critical-path traces and p95/p99 under comparable load and quality. / 尚不能证明维持延迟，也不能断言检测必然超预算；需同负载与质量下的新旧 trace 和 p95/p99。 |

**Synthesis:** useful intent/ability reuse ideas; conditional support for preserving search; unresolved net latency and contracts; recommend an isolated opt-in prototype; reconsider after versioned contracts and agreed quality/latency gates pass. This does not average endorsement and criticism into a vague middle position.
**综合：**意图及能力复用有借鉴价值；条件支持保留搜索；净延迟与契约未决；当前建议隔离、显式触发的原型；版本化契约及约定质量/延迟闸门通过后重评。不把赞同与批判平均成模糊中间立场。

## Review checks / 审阅检查
- Are author claims, observations, user feedback and analyst lenses distinguishable? Can each material conclusion resolve to evidence and a scope, including “not established” where needed?
  作者主张、观测、用户反馈和分析立场是否可区分？每项重要结论能否定位证据及范围，必要时明确“尚未建立”？
- Does the summary retain both the best supported value and the strongest relevant objection, without equal-weighting weak claims or inventing opinions, speakers or consensus?
  是否保留最有依据的价值与最相关的强反对意见，又不把弱主张等权处理、不编意见、发言者或共识？
- Is the recommendation actionable and conditional, with unresolved issues and observations that would change it? Does revised judgment propagate to the homepage, narrative and report without rewriting the source?
  建议是否可行动且有条件，说明未知与改变判断的观测？修订是否贯穿首页、正文和报告，而不改写来源？

These are semantic review checks, not claims that a static text matcher can validate evidence quality. Use the accompanying behavioral cases in `evals/perspective-cases.json`; record observed outputs separately from expected results.
这些是语义审阅项，不声称静态文本匹配能验证证据质量。行为场景见 `evals/perspective-cases.json`，实际输出与预期结果分别记录。
