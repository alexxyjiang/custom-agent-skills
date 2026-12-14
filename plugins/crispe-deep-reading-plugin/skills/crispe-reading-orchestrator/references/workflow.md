# Bounded workflow and checkpoints / 有界工作流与检查点

## C0 — Scope and discovery / 范围与发现

Create a scope draft and a candidate ledger in `scope.search_log` (strings, per contracts). Record exact query, source, cutoff, counters and include/defer/exclude decisions. `scope.exclusions` holds explicit exclusions. Use finite per-call result limits; do not fetch broad results and truncate only after examining them. Offline means zero network calls; set metadata budget to zero if none is needed. A scoped search is not an exhaustive/systematic review. Do not request additional full texts to fill a quota.
创建范围草稿及 `scope.search_log` 候选台账（按约定使用字符串），记录查询、来源、截止、计数和纳入/暂缓/排除；明确排除放 `scope.exclusions`。每次请求有限条数，不能先大量获取检查再截断。离线不联网；无需元数据检索时预算设零。有界检索不等于穷尽/系统综述，不能为凑篇数额外取全文。

**Artifact:** draft `project.<locale>.json` with `papers: []`, `relations: []`, scope, title, locale and version 1. Candidates can live entirely in the log until identity/version/source is resolved. **Checkpoint:** state scope, limits and a named/versioned proposed full-text set; block new full texts until approved. User-named targets already satisfy this approval, subject to budget consistency.
**产物：** 草稿项目包含空论文/关系数组、范围、标题、语言及版本 1；候选身份/版本/来源未解时留日志即可。**检查点：** 展示范围、上限和具名版本集合；新全文未授权先暂停。用户已指定目标无需重复授权，但须满足预算。

## C1 — Analyst reading / 分析师阅读

Select the analyst per actual source type: `crispe-paper-analyst` for papers, `crispe-document-analyst` for documents/articles/specs/product material. Mixed tasks share one orchestrator, not a nested paper orchestrator. The full-paper requirements below apply to papers; documents inspect all agreed source-native sections/figures/examples and record real coverage without fabricated scholarly structure. Both return the existing report/claim/coverage/visual payloads. A report-only task ends after appraisal, applicable links and reasoned review synthesis; C3 and deck PDF are requested output tails only. C2 is explicitly skipped for a single source, even if independently complex and multi-agent.
按实际来源选择两类分析师，混合共用唯一编排、不嵌套论文编排。下述全文论文要求只适用论文；文档读约定原生章节/图/例、如实记覆盖，不编学术结构。双方返原报告/主张/覆盖/图载荷。仅报告在评估、适用关系和说理综合后结束；C3/演示 PDF 仅按需。单来源即使独立复杂且多人，C2 仍显式跳过。

For each target, pass question, pinned identity/URL, local file if any, approval list, budgets, exclusions and locale. Request the analyst's actual full-paper report and page-by-page inventory, evidence locators, limitations, and any pedagogical examples with truthful execution status. Keep the analyst's own reading-priority judgment distinct from unsupported cross-paper numerical ranking. Do not score an unread target from its abstract.
逐篇传递问题、固定身份/URL、本地文件、授权集、预算、排除和语言；要求实际全文报告、逐页清单、证据定位、局限及如实标执行状态的教学示例。分析师阅读价值判断不同于无依据的跨论文数值排名；不能根据摘要给未读目标评分。

**Artifacts:** relative `reports/<paper-id>.md`; `papers[]` with coverage, claims and optional examples. Record total pages, inspected ranges and missing ranges in report and coverage. Read appendices/supplements included with the target; separately discovered full-text supplements or other papers require checking the named scope. Keep unapproved material unread. **Checkpoint:** verify every declared full-text target really has no unread material. If partial, state why, offer resume/available-file recovery and proceed to a limited handoff only with that limitation visible. Do not automatically purchase, install tools or widen scope.
**产物：** 相对报告和带覆盖/主张/可选示例的论文对象；报告及覆盖记录总页数、已读与未读。目标随附附录/补充材料应读；另发现的全文补充材料或论文先核对具名范围，未获批不读。**检查点：** 全文目标确无未读材料；部分覆盖则说明原因、可续读/补文件，并仅以显式限制交接，不自动付费、装工具或扩范围。

## C2 — Cross-link / 关系构建

Pass the same bundle, reports and scope to `crispe-evidence-linker`. Ask for a typed claim relation table, versioned endpoint evidence, comparability reasons, and navigation anchors, not an entire HTML site. Start stable content slide ids in `papers[].slides`; keep enough content to explain the evidence rather than making empty anchors. Cross-link may author focused relation/gap slides and links, not rewrite analyst reports. If only one paper is in scope, an empty relation array is valid.
把同一项目包、报告和范围交 cross-link，要求有类型主张关系、版本端点证据、可比理由和导航锚点，而非完整 HTML。在论文幻灯片数组建立稳定内容页 id，内容须能解释证据，不能只放空锚点。cross-link 可写聚焦关系/缺口页和链接，不重写分析报告。只有一篇时关系数组可为空。

**Artifacts:** enriched `claims`, `relations`, content slide anchors and `slides[].links`, plus a relation review section in existing reports. **Checkpoint:** review each edge's type/status, both endpoint claims and locators, comparability and direction. No edge is verified merely because it is plausible. Unresolved edges remain visible as unverified, or stay in a report if valid navigation is not yet possible.
**产物：** 增补主张、关系、内容锚点、链接和报告关系复核节。**检查点：** 逐边复核类型/状态、双端主张/定位、可比性及方向；看似合理不等于已核实。未解决边明确未核实，若无法有效导航则暂存报告。

## C3 — Writer and deterministic builder / 写作与确定性构建

For complex analyses, different-angle review uses existing workers with the optional `crispe-perspective-reviewer` role alongside C1/C2 under the shared source-pool limits (pure ≤5; mixed each ≤5, total ≤10). Every review returns claim → located evidence → reasoning → assumptions/limits → strongest objection/response → decision/reconsideration conditions; the lead records dispositions and one reasoned opinion. Attach these reports to the existing C2→C3 handoff. The [audit sidecar](../../crispe-reading-site-writer/references/synthesis-audit.md) is optional transport, never a new mandatory project field or renamed checkpoint. A legacy v1 bundle/report handoff remains accepted; incomplete synthesis is visibly pending rather than deleting or blocking unrelated completed stages. Finish the required review before claiming final complex-analysis synthesis. Simple single-source tasks retain single-agent mode.
复杂分析在 C1/C2 旁路用既有 worker 和可选 `crispe-perspective-reviewer` 角色，多角度共用来源池上限（纯来源 ≤5；混合每池 ≤5、总计 ≤10）。各评论给主张→定位证据→推理→假设/局限→最强异议/回应→决策/重评条件，主控记录裁决及一个说理意见；报告附于原 C2→C3 交接。[审计 sidecar](../../crispe-reading-site-writer/references/synthesis-audit.md)是可选传输，不加必填字段、不重命名检查点。旧 v1 包/报告仍可交接，综合未完成显式待办，不删除或阻塞无关已完成阶段；称最终复杂综合完成前须做所需评论。简单单来源保留单 Agent 模式。

Supply the requested `project.<locale>.json` and all relative reports/assets to `crispe-reading-site-writer`. Request teaching-first lead/cards/takeaways, examples and appendix coverage notes, preservation of stable ids and evidence, and accessible navigation/figures. The writer owns deck structure/style/HTML integration. Reordering slides is fine; changing/removing ids requires updating and revalidating all references. The writer must not silently summarize away unread material, convert inferred claims to author claims or turn unresolved relations into conclusions.
将项目包与所有相对报告/资源交 slides writer；要求教学优先的引导/卡片/收获、示例及覆盖附录，保留稳定 id 与证据，提供可访问导航/图示。writer 负责整套结构/样式/HTML 集成；可重排，改/删 id 须同步更新并核查所有引用。不能隐去未读材料、将推断改成作者主张或把未解决关系写成定论。

**Artifact:** reviewed portable bundle and the writer's requested deterministic presentation outputs. **Checkpoint:** validate all contract fields, ids, links, figures, evidence and honest execution/read coverage before building; inspect rendered navigation after building. If writer/builder is unavailable, deliver the valid bundle as a pending presentation handoff, not a completed HTML deck. A builder failure does not invalidate good research or justify researching new claims.
**产物：** 审核后的可移植包及 writer 所需确定性呈现输出。**检查点：** 构建前核查全部约定字段、id、链接、图、证据及执行/阅读真实性；构建后检查导航。writer/构建器不可用则交待呈现的有效包，不冒称完成 HTML。构建失败不否定已有研究，也不能成为补新主张的借口。

Checkpoints are explicit recorded quality states, not repeated permission prompts. Pause for a user decision at new full-text/scope approvals, ambiguous targets, or a genuine blocker; proceed through satisfied checkpoints using existing authorization.
检查点是显式质量记录，不是重复权限提示；只有新全文/范围授权、目标歧义或真实阻塞才暂停请求用户决定，已满足检查点沿用授权继续。

## Visual and layout checkpoints / 图表与版式检查点
C1 records paper.visuals before writer generation: selected main point → claim → original figure/table locator → target slide → ready/missing. C3 reconciles visual_refs and actual assets, and blocks missing originals for figure-based main arguments. Shared figures require a key main target and explicit dependent links. Review main text fit before building: no non-code scrolling by default, reflow or add consecutive pages instead; hard exceptions require text_scroll_reason.
C1在生成前记录重点→主张→原图表定位→目标页→就绪/缺失；C3核对引用和实际资源，主线依赖缺图阻断。同图须主线关键目标及依赖链接。构建前审文字适配，非代码默认无滚动，优先重排/连续页，困难例外记录原因。

## Bounded parallel execution / 有界并行执行
The coordinator owns approved versions, global budgets/log, the final bundle and synthesis. At least two substantive papers/documents, substantial industry comparison or an independently complex question require 2–5 actual analytical subagents for pure tasks, or 2–10 across mixed paper/document pools (each ≤5; default 2+2), counting source readers and perspective analysts together. Reuse workers across sources/phases; no nested spawning or extra sequential workers to evade the cap. A single simple source needs no delegation by count. Capacity may reduce simultaneous concurrency, not turn one agent's role-play into multiple agents; ask before a disclosed single-agent fallback if genuine subagents are unavailable/prohibited. Dispatch only relevant definitions, frozen sources, distinct questions, criteria, budgets and private output paths.
主控持有授权版本、全局预算/日志、最终项目及综合。至少两篇/份实质来源、较多业界对比或独立复杂问题要求纯来源总共 2–5 个真实分析子 Agent；混合论文/非论文池各 ≤5、总计 ≤10（通常2+2），精读与视角分析合计。跨来源/阶段复用，不嵌套、不用额外串行 worker 绕过上限；简单单来源不按数量触发。容量可降低同时并发，不能把单 Agent 角色扮演算多人；不支持/禁止时先问再做显式单 Agent 回退。派发仅传相关定义、固定来源、差异化问题、标准、预算和私有输出路径。

Before dispatch, reserve each named full text once globally (the existing approved-version cap is not multiplied per worker). Partition metadata/query/time budgets so assigned allowances never exceed the remaining total. Workers report actual use and cannot borrow others' allowances, fetch new full texts, install dependencies or spawn nested agents. The coordinator may reallocate unused allowance after results arrive, without increasing total limits. A paper failure stays partial and does not cancel unrelated successful work or silently increase scope.
派发前每具名全文在全局预留一次，原上限不能按worker倍增。元数据/查询/时间额度分区，分配合计不超剩余总预算；worker回报实际用量，不借他人额度、不扩全文/装依赖/嵌套派发。主控收到结果后可转移未用额度，但不增加总限。单篇失败保持partial，不取消独立成功任务或暗扩范围。

Workers write reports/<paper-id>.md and namespaced assets in assigned staging roots, plus a paper-object fragment and budget/evidence summary. Fragments are intermediate data, not alternative final per-paper project bundles. No worker writes the shared project, search log, collection, shared cache or another worker's files. The coordinator merges by stable paper/claim/visual ids, rejects duplicate/colliding outputs, aggregates budget use and freezes the merged input before generation/verification. Final coverage and scientific scores require the same reading/appraisal checks as sequential work.
worker在指定暂存根写论文报告、带论文命名空间的资源、paper对象片段及预算/证据摘要；片段仅中间数据，不替代最终统一项目。不得写共享项目/日志/集合/缓存或他人文件。主控按稳定id合并、拒绝碰撞、汇总用量，再冻结生成/验证输入；并行不降低覆盖及评分标准。

| Stage / 阶段 | Parallel unit / 并行单元 | Dependency / 前置与汇总 |
|---|---|---|
| Analyst reading / 精读 | one approved paper per worker / 每worker一篇获批论文 | source/scope/budget frozen first; coordinator merges reports / 先冻结来源范围预算，再主控合并 |
| Original extraction / 原图提取 | independent reviewed PDF crops / 独立已核实PDF裁图 | page/locator checked; distinct asset paths; one visual review owner / 先核对页定位、独立路径、统一视觉核验 |
| Cross-link review / 互链 | preselected independent endpoint pairs / 已选独立双端关系 | both reports ready; edge fragments only; do not generate all pairs blindly / 双端就绪仅交边片段，不为并行盲增全配对 |
| Deck authoring / 论文页写作 | independent papers/locales after evidence merge / 合并证据后的独立论文语言 | immutable bundle/anchor plan; coordinator integrates once / 固定项目锚点，主控只集成一次 |
| Rendered verification / 渲染验证 | independent deck/locale checks / 独立deck/语言 | generated site frozen; each worker separate cache/report / 站点冻结，各自缓存报告 |
| PDF export / PDF导出 | one verified deck per export / 每次一份已验deck | distinct PDF/report paths; cap browser workers for memory / 输出独立，浏览器并发受内存约束 |

Only dispatch work whose inputs are ready and output paths are disjoint. Reuse fingerprint-passed results before dispatch; do not duplicate a worker's active work. Integrating the final collection, updating canonical links/aliases, merging budgets/evidence or writing shared caches is serialized. Cancel/stop cleanly at user scope changes and preserve completed artifacts. Report actual concurrent workers and elapsed time; do not claim parallel execution when only documenting the plan.
仅派发输入就绪且输出不冲突任务；先复用指纹通过结果，不重复worker正在做的工作。最终集合、正式链接/alias、预算证据合并及共享缓存写入顺序执行。用户改范围时干净停派并保留完成产物，报告真实并发worker和耗时，不把文档计划称为实际并行执行。
