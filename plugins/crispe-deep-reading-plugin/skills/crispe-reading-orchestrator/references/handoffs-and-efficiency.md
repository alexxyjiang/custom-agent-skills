# Role completion, handoffs and efficiency / 角色完成、交接与效率

## Shared working root / 共用工作根
Use one user-approved `<work>/` and one lead. Paths below are defaults; reuse explicit existing paths rather than migrating a resumed project. Sidecars are workflow artifacts, not new required v1 fields. Reports-only tasks do not create a site bundle. Browser releases exclude private run receipts, scripts and audit caches.
使用一个获批工作根和一个主控；下列为缺省，用户或续接已有路径优先，不强搬目录。sidecar 是流程资料，不是 v1 新必填；仅报告不建站点包；浏览发布不含私有回执、脚本或审计缓存。

```text
<work>/
  scope/brief.md                  # source IDs/versions, approvals, exclusions, output
  scope/plan.json                 # optional route/pools/tasks/critical path estimates
  sources/<source-id>/            # pinned approved sources and provenance
  reports/sources/<source-id>.md  # C1 reading/coverage/claims; private fragments in staging
  reports/relations.md            # C2 evidence table or explicit no-op reason
  reports/reviews/<worker-id>.md  # located arguments, objections/responses
  reports/synthesis.md            # lead dispositions + one reasoned opinion
  reports/handoff.json            # optional artifact/ownership/completion audit
  staging/<pool>/<worker-id>/     # worker-exclusive fragments/assets; no shared writes
  project.<locale>.json           # only when publishing, unchanged v1
  site/                          # generated browser artifact
  exports/                       # requested deck PDFs + .export.json
  checks/                        # tests, fingerprints, efficiency measurements; outside site
```

## Completion gates by role / 逐角色完成门槛
| Role / 角色 | Required input / 输入 | Deliverable and actual completion / 交付与实际完成 |
|---|---|---|
| Router / 分流 | Goal + source metadata, prior state / 目标、来源元数据、原状态 | Route reason and downstream skill in conversation or brief; no reading/dispatch claim. / 分流理由和目标；不称阅读或派发。 |
| Orchestrator / 编排 | Brief + approvals + available tools / 简报、授权、工具 | C0 finite source/budget ledger; task/pool ownership; complete/partial/blocked states; final synthesis accounting for every review argument. / 有限台账、任务/池归属、真实完成状态、覆盖全部评论的综合。 |
| Paper analyst / 论文分析 | Pinned approved paper and task / 固定论文任务 | Source report with all required pages/figures/supplements actually inspected, claim locators and limits; incomplete material stays partial. / 真实全文覆盖及定位，未全读保留部分状态。 |
| Document analyst / 文档分析 | Approved source-native document/product material / 原生文档资料 | Source report with agreed sections/figures/states, proposal vs measured status; no fictional scholarly fields. / 约定章节/图/状态及草案实测区分。 |
| Evidence linker / 关联 | Ready endpoint reports and claims / 已就绪双端 | relations.md and optional v1 relation fragments, supported type/status/locators; no-op recorded when single-source/no supported edge. / 有据关系表/片段或显式 no-op。 |
| Perspective reviewer / 评论 | Existing source reports + distinct question + real identity / 报告、差异问题、身份 | Private review with claim/evidence/reasoning/objection/response/conditions; actual coverage; no final lead verdict. / 私有完整论证及覆盖，不替主控裁决。 |
| Site writer / 写作 | Reviewed synthesis, source reports, v1 bundle and real assets / 综合、报告、包、资源 | Verified site with source/outline links and actual checks; no coverage/evidence promotion. / 真实验过站点，不升级证据。 |
| PDF exporter / 导出 | Verified specific HTML deck + explicit request / 已验具体演示和请求 | Actual searchable PDF + export report after text/pages/layout/link checks; preserve old output on failure. / 实际 PDF 及检查，不以计划称导出。 |

The lead inspects artifacts against these gates before accepting a handoff, not just file existence. Record who produced/reviewed each output, inspected scope, and which check ran. New, corrected and reused evidence retain source/version IDs. Mark `partial`, `blocked` or `not-requested` instead of silently passing. The optional `scripts/check_handoffs.py` checks paths/roles/check records, not semantic truth; prose-led legacy handoffs remain valid with equivalent review.
主控按门槛验内容，不只看文件；记录产出/复核者、实读和真实运行检查。新/修正/复用证据保留版本 id；部分、阻塞、未请求明确标记，不暗过。可选交接检查器检查路径/角色/记录，不证明内容真伪；等价正文走查的旧递交仍有效。

## One-tenth-time target / 耗时十分之一目标
For each role estimate the simplest complete baseline T0 and proposed critical path T1, aiming at T1 ≤ T0/10 while preserving approved reading, reasoning, source fidelity and necessary checks. Record assumptions, measured wall time when available, scope and output equivalence. If unattainable, report the measured/estimated ratio and bottleneck; do not fabricate 10× speedup, shrink requirements or block forever. Never time only model tokens and call it end-to-end speed. Parallelism is bounded by the actual host, source budgets and dependency readiness, not by an aspirational worker count.
逐角色以最简单完整路径 T0 为基线、提出关键路径 T1，目标 T1≤T0/10；保留阅读、推理、溯源和必要验证。记录假设、可用实测 wall time、范围及产物等价；不可达则报告比率瓶颈，不编十倍、不删要求、不无限阻塞。token 时间不是端到端耗时；并行受真实宿主、预算和依赖就绪限制。

| Role / 角色 | Efficiency strategy / 提效方案 |
|---|---|
| Router | One metadata pass; deduplicate by work/version; resolve route once; skip on resume. / 一次元数据去重分流，续接跳过。 |
| Orchestrator | Build dependency DAG, dispatch ready source jobs together; reserve global budgets once; mixed paper/document pools each ≤5,total ≤10, pure ≤5; merge once at the barrier, reuse workers for review. / DAG 就绪批派、全局预算一次预留、双池各≤5总≤10/纯池≤5、屏障合并一次、复用评论。 |
| Paper analyst | Reuse exact-version complete reading reports when question coverage suffices; inspect only changed/missing evidence on revision. For new papers use supported page chunks and batch extraction without skipping required pages. / 精确版本完整报告可复用，修订只核变化/缺口；新论文分块批提取但不跳必读。 |
| Document analyst | Index sections/lines/figures once; batch independent source access under budget; reuse dated snapshots; fetch only needed verified deltas on revision. / 索引一次、来源批取、固定快照复用、修订仅核增量。 |
| Linker | Candidate edge shortlist, reuse endpoint claims and comparability; no blind all-pairs, rerender or full rereading; parallel independent ready pairs within existing pools. / 短名单避免全配对、复用双端、不重读重绘、就绪独立关系在既有池内并行。 |
| Reviewer | Small relevant evidence pack, one distinct question, first-pass independence; parallel review on existing workers, only focused rebuttal after; don't reread all sources or duplicate active reviews. / 小证据包、差异问题、独立首轮、原worker并审、聚焦回应，不重复全文。 |
| Writer | One frozen content model for decks/article/index, shared offline assets, one render; incremental edits and exact-fingerprint passed-check reuse; split only no-fit pages. / 固定内容模型一次生成，多产物复用、增量改、精确通过指纹复用。 |
| Exporter | Reuse verified exact HTML/font/runtime fingerprint, batch independent exports with memory bounds and distinct paths; retain mandatory actual PDF checks for changed exports. / 精确 HTML/字体/运行时复用、受内存限独立导出，变化 PDF 实际检查保留。 |

## Efficiency evidence / 提效证据
Skill-definition edits also pass [CRISPE and bilingual review](skill-quality.md): structural order and real bilingual obligations are separate gates. A fingerprinted review is an actual agent review record, not formal semantic certification or human acceptance.
技能定义修改还需通过[CRISPE 与双语审阅](skill-quality.md)：结构顺序与双语真实义务分开验，指纹审阅是实际 Agent 记录，不是形式语义认证或人工验收。
For genuinely new sources use [cold-source reading](cold-source-reading.md): one approved acquisition/parse owner, full bounded blocks with unread states, independent process-isolated PDF extraction and ready-branch pipelining. Measure acquisition/preparation separately from required semantic and visual reading; no cached report or render timing stands in for a first read.
真正新源按[首次阅读路径](cold-source-reading.md)：获批获取/解析单负责人、完整有界块全部初始未读、PDF 进程隔离及就绪流水。获取/准备与必需语义/视觉阅读分别计时，不拿缓存报告或渲染计时代替首次读。

Use `evals/efficiency_check.py` to measure an actual repeated deterministic-render workload with and without exact-input reuse. It compares output digests and measures both execution paths with `perf_counter`. Its speed ratio covers repeated rendering overhead only, not full reading, real worker latency, scholarly validity or all-role 10× improvement. Additional actual tasks should log source-reading, dispatch, merge, render, validation and export times separately; never fill unmeasured stages with invented timing. A DAG latency simulation can guide scheduling but is not a measured agent benchmark.
效率脚本实测重复确定性渲染在精确输入复用前后的开销，核产物摘要并计两路径 wall time；比率仅覆盖重复渲染，不代表全文、多 Agent 延迟、科学有效或每角色十倍。真实项目另记读、派发、合并、渲染、验证、导出分段时间，未测不编；DAG 仿真仅规划，不当 Agent 实测。
