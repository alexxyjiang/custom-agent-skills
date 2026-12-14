# Efficiency measurements / 提效实测记录

## Scope / 范围
These are local measured deterministic-presentation checks, not full reading or real analysis-agent timing. All-role one-tenth time remains a target requiring task-specific measurements; no source reading, rebuttal or necessary PDF checks were removed. Both benchmarks are runnable from this directory. Wall-time ratios are descriptive, not flaky pass/fail performance gates.
这是本地确定性呈现的测量，不是全文或真实分析 Agent 计时。各角色十分之一仍是需逐任务测量的目标；没有删除阅读、异议或必要 PDF 检查。两项可重跑，耗时比用于说明，不作不稳定性能通过门槛。

## Repeated render / 重复渲染
- Workload: 20 identical fixture-site renders, 3 samples, median wall time via `perf_counter`; exact frozen-input fingerprint and identical output SHA256 checked.
  负载：相同夹具站点重复渲染 20 次、3 样本、中位 wall time；核固定输入指纹与产物 SHA256 一致。
- Baseline `0.208165s`; reuse `0.010353s`; ratio `0.049734`, approximately `20.107×`; one-tenth target met **for this repeated-render workload only** (most recent run).
  最近一次基线与复用耗时如上，约 20.107 倍；仅该重复渲染场景达到十分之一。
- Assumes a frozen input with fingerprint computed once; first-build, changed-input, full research, independent semantic validation and all-role speedup are not demonstrated.
  假定输入冻结且一次算指纹；不证明首次构建、变更输入、完整研究、独立语义验证或各角色十倍。

## Verification reuse and invalidation / 验证复用与失效
- Actual three-deck Galaxy locale copy checked at desktop/phone: initial layout runner `4.599s`, exact reuse `0.277s`, approximately `16.603×` (runner-internal time, most recent run).
  实际 Galaxy 三演示副本桌面/手机：最近一次首次版式与精确复用如上，约 16.603 倍，仅 runner 内部计时。
- Six scenarios passed: exact reuse, content-byte invalidation, shared-runtime promotion to layout, explicit fresh bypass, deliberate overflow rejection, failed checks never reused.
  六项通过：精确复用、内容变动失效、共享运行变更升级版式、fresh 强制、故意溢出拒绝、失败永不缓存复用。
- Excludes process startup and environment/font inventory setup. Does not justify reusing checks after a source/runtime/path change or treating a passing HTML check as semantic or production-performance evidence.
  不含进程启动、环境/字体枚举；不授权来源/运行时/路径变化后误复用，也不将 HTML 通过当语义或生产性能证据。

## Remaining measurement / 尚待测量
### Additional 5× target against current optimized path / 对当前优化路径追加5倍目标
The second paired cold-preparation run freezes the previous process-parallel implementation as baseline and retains the same three-sample workload, new inputs/new directories, full character/page/block equivalence and all-unread state. Previous optimized wall median `0.718095s`; current mixed thread/process wall median `0.647739s`; additional speedup `1.109×`, ratio `0.902023`. **The requested ≤20% current-time target was not met.** Only unnecessary text/HTML interpreter startup was removed; PDF process startup, first parsing and output writes remain. Neither parsing fidelity, PDF isolation, source quotas nor CRISPE/bilingual checks was relaxed. This is preparation-only timing, not measured semantic comprehension or network performance.
第二轮固定旧进程并行实现作基线，同样三样本、新输入/目录、全部字符/页/块等价及全未读。旧优化wall中位 `0.718095s`，当前线程/进程分工 `0.647739s`，新增 `1.109×`、比例 `0.902023`。**未达到当前时间≤20%目标。**只去掉文本/HTML无谓启动；PDF启动、首次解析和写文件仍在。不放宽完整解析、PDF隔离、来源配额及CRISPE/双语检查；只测准备，不代表语义理解或网络。

### First-time local preparation / 首次本地准备
`cold_source_efficiency.py` used three fresh-input samples, each with five generated 35-page PDFs and five generated 3500-section HTML documents. Both modes parsed once into new directories without report/parse-cache reuse; raw/character/page/block hashes matched and every block remained unread. Serial median wall time including startup was `1.136354s`; bounded process-parallel median was `0.744836s`, `1.526×` (time ratio `0.655461`), **not** the one-tenth target. This measured first-time CPU/disk parsing of synthetic fixtures, not cold OS cache, remote fetching, full semantic/visual reading or actual analytical workers. Process startup limits gains, so use serial preparation for small single sources. The harness requires an existing PyMuPDF environment; the local run used the offline uv package cache, with environment provisioning outside the timed preparation workload.
冷准备脚本三轮新输入，每轮五份生成的35页PDF及五份3500节HTML；两模式均只解析一次、写新目录、不复用报告/解析缓存，核原字节/字符/页/块摘要等价且全未读。含启动串行中位 `1.136354s`、有界进程并行 `0.744836s`，`1.526×`、比例 `0.655461`，**未达**十分之一。只测合成新源 CPU/磁盘解析，不代表 OS 冷缓存、远程获取、完整语义/视觉或分析 worker；启动限制收益，单小源串行。测试需已有 PyMuPDF；本地运行使用离线 uv 包缓存，环境准备不计入准备负载。

Real router/intake, new-source reading, worker dispatch/queueing, review quality, merge and PDF export latency need per-run stage logs. Parallel DAG and pool policies specify an optimization plan, not measured tenfold improvement for these stages. Record bottlenecks honestly when dependencies or host concurrency prevent the target.
真实分流、新来源阅读、派发排队、评论质量、合并及 PDF 延迟需逐运行分段日志；并行 DAG 和配额只是优化方案，不是这些阶段十倍实测。依赖/宿主限制无法达标时如实记瓶颈。
