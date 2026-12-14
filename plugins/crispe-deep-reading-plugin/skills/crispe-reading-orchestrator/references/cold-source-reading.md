# First-time source reading: no report/cache prerequisite / 首次新源阅读：不依赖已有报告或缓存

## Shortest complete path / 最短完整路径
1. **Approve and identify once.** Reserve each substantive work/version once in C0, deduplicate PDF/HTML mirrors, and assign one source owner plus review questions. Probe the actual approved URL/local file early. Authentication, missing format or tool failure becomes a blocked source; retry only after a changed condition, not an unbounded repeated fetch.
   **一次授权定位。** C0 按实质作品/版本预留、去重 PDF/HTML 镜像，指定一个来源负责人及评论问题。尽早探测获批 URL/本地文件；认证、格式、工具失败标阻塞，条件变化后才重试，不无限重取。
2. **Acquire independent approved sources in bounded batches.** Use host fetch/browser tools with their supported batch/parallel operations; no new endpoints, unapproved supplements or silent installs. Keep full bytes, version, URL, hash and access status. A page behind SSO can use an approved local export of the same version. Pool budgets stay global: paper ≤5/document-industry ≤5, mixed total ≤10. Tool I/O lanes do not prove actual analytical agents ran.
   **有界批取独立来源。** 用宿主 fetch/browser 支持的批处理/并行，不增端点、不取未授权补充、不静默安装。保留完整字节、版本、URL、哈希和访问状态；SSO 可用获准同版导出。论文≤5/文档行业≤5、混合总≤10，预算全局，工具 I/O 不表示分析 Agent 真派发。
3. **Parse/index once, not once per downstream role.** Prepare new local files with `scripts/prepare_sources.py`. Text/HTML use built-in parsing; PDF text uses an already available PyMuPDF environment and process isolation (not thread-unsafe parallel PDF access). Preserve originals and every extracted character/page in bounded blocks, plus figure/dynamic-content warnings. The tool does not browse or install packages, and never labels extracted blocks read.
   **只解析索引一次，不让各角色重复解析。** 用准备脚本处理新本地文件；文本/HTML 内置解析，PDF 用已可用 PyMuPDF 和进程隔离，避免不安全的线程并行。保留原件及全部提取字符/页的有界分块，并标图和动态内容警告；脚本不浏览、不装包、不把提取块标已读。
4. **Read complete bounded blocks with explicit coverage.** Batch multiple contiguous blocks/pages only within actual tool/context limits. One source owner reads every required block and visually inspects required figures/equations/tables and empty/scanned/dynamic states in the original. Reading can overlap other sources' acquisition/preparation; do not wait for the slowest unrelated source before starting a ready one. No summary-only replacement, keyword-only page sampling or dropping references/appendices required by paper policy. If a single source exceeds context, resume the same identity with cumulative verified coverage rather than multiplying source pools.
   **成块完整读并显式覆盖。** 仅在工具/上下文真支持时批读连续块/页；来源负责人读完全部必读块，回原件核图/式/表、空白扫描和动态状态。某源就绪可与其他源获取/准备重叠，不等无关最慢来源；不以摘要替全文、不只抽关键词页、不跳论文政策必读参考/附录。单源超上下文时同身份累积覆盖续接，不倍增人数池。
5. **Produce evidence during the first read.** Maintain `reports/sources/<id>.md` and an optional `checks/coverage/<id>.json` keyed to source SHA256: required block/page IDs, actually inspected IDs, visual checks, unread reasons and claim locators. A preparation manifest starts every block `unread`; only actual agent inspection may change coverage in a separate record. All required text inspected plus the source-native visual/supplement obligations—not successful parsing—allows full-read status. Failed/scanned pages remain gaps until recovered.
   **首次读时顺手产证据。** 来源报告及可选覆盖 JSON 按源哈希记必读块/页、实读 id、视觉检查、未读原因及主张定位。准备清单全部 unread，只有真实阅读能在独立记录更新；全文要满足必读文本及原生视觉/补充义务，不是解析通过。失败/扫描页在恢复前仍缺口。
6. **Pipeline dependency-ready work.** Link only ready endpoint pairs; review questions start when their needed evidence is ready, using the existing source-pool identities and compact evidence packs. The main lead does not reread/parse the entire collection solely to merge reports; verify decisive claims and missing/disputed passages. Final synthesis waits for all required branches or discloses partial status. C3 receives frozen evidence once; no repeated fetching at presentation time.
   **按依赖流水。** 关系只做双端就绪；评论所需证据齐即在原来源池身份上用小证据包启动。主控合并不为合并重读/重解析整集合，只核决定性主张及缺失/争议段；最终综合等待必需分支或显式部分状态。C3 只收一次冻结证据，不在呈现时重取。

## Preparation interface / 准备接口
Input manifest is private workflow metadata, not a new mandatory project field:
输入清单是私有流程元数据，不是项目新增必填：

```json
{"sources":[{"id":"design","work_id":"design-v1","kind":"document","version":"v1","approved":true,"path":"../sources/design.html"}]}
```

```bash
python3 <orchestrator>/scripts/prepare_sources.py scope/sources.json --output staging/new-source-packs --concurrency 5
```

Output must be a new directory under a verified existing parent. Each source produces preserved `original.*`, full `block-*.txt`, and `reading-pack.json` with raw/block hashes, original page/character spans, all-unread block states and limitations. Root `preparation.json` records actual elapsed preparation, aliases and independent failures. Mirrors share a canonical read target but their alternate representations remain uninspected, not silently counted as full reading. Unsupported dependencies leave blocked reports without canceling unrelated sources. PDF parse processes are tool workers, not proof of analytical subagents or visual inspection.
输出必须是已核父目录下新目录。每源产原件、完整文本块和含原/块哈希、原页/字符区间、全部未读状态及局限的清单；根报告记实际准备耗时、别名、独立失败。镜像共用一个阅读目标，但替代表示仍未检查，不暗算全文。缺依赖标阻塞、不取消独立来源；PDF 解析进程是工具 worker，不证明分析 Agent 或视觉阅读。

## Time model and truthful measurements / 时间模型与真实测量
Second-pass optimization compares against the previous optimized implementation, targeting ≤20% of its current elapsed time (an additional 5×), not reusing the original serial baseline to inflate the gain. The current preparer uses threads for text/HTML I/O and isolated processes only for PDFs, with source-pool lane limits unchanged. This avoids needless interpreter startup; HTML parsing remains exact, not regex-based truncation. A single-lane mixed-format source pool drains earlier work before starting the other format. CRISPE structure and fingerprinted bilingual semantic review remain mandatory skill-edit gates.
第二轮以上一已优化实现为基线，目标当前耗时≤20%即新增5倍，不拿最初串行基线夸大收益。现准备器文本/HTML用线程、仅PDF用隔离进程，来源池路数不变，避免无谓解释器启动；HTML仍完整解析，不以正则截断。单路混合格式先排空已有任务再启动另一格式。技能修改仍强制CRISPE结构及指纹双语语义审阅。

Separate T_acquire, T_prepare, T_read, T_visual, T_review and T_merge. Parallel acquisition/preparation and overlapping ready branches reduce the critical path, but required new tokens/pages and visual reasoning impose a floor; a single short local source may get slower with process startup. Prefer serial preparation for one small source; avoid process fan-out unless enough independent work justifies it. Ten lanes give an upper bound on parallel preparation gain, not guaranteed tenfold end-to-end speed. Stop optimizing when extra scheduling costs exceed saved work.
分开获取、准备、阅读、视觉、评论和合并时间；并行获取/准备与就绪分支重叠可缩关键路径，但新 token/页及视觉推理有下限，单短本地源可能因启动进程更慢。一份小源优先串行，独立工作够多才进程并发；十路只是并行准备收益上界，不保证端到端十倍。调度成本超收益就停止扩张。

Use the cold-preparation benchmark with new inputs and new output directories for both baseline and optimized modes; neither path may reuse a previous parsed pack/report. Verify byte/character/page and failure-state equivalence before reporting speed. Report disk-cache/OS/runtime and synthetic-fixture limits; this is not cold hardware cache, network performance or model comprehension. A result below 10× is reported as such, with remaining semantic/visual timing unmeasured unless actually executed.
用新输入、新输出目录做冷准备基准，两路径都不复用解析包/报告；先核字节/字符/页及失败状态等价再报速度。说明 OS 磁盘缓存、运行时、合成夹具限制；这不是硬件冷缓存、网络或模型理解。未达十倍如实报告，未实际做的语义/视觉计时保持未测。
