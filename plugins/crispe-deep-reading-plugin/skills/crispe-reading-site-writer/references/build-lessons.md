# Reusable reading-site lessons / 可复用阅读站点经验

Read this when adapting a deck into a site or shipping a browser-only copy. These lessons generalize the Galaxy build; they do not prove any source system's architecture or performance.
将演示扩展为站点、交付仅浏览版时读取。本经验归纳 Galaxy 建站过程，不证明源系统架构或性能。

## One content model, contextual labels / 一份内容模型与语境化标签

Keep `READ・THINK・APPLY` as an application-oriented study option, alongside topical phrases. Use it when the site's central promise is translating reading and critical thought into action; use topical phrases when identifying the subject is more useful. Keep one selected strapline consistent across the site's entry and reading pages.
将 `READ・THINK・APPLY` 保留为应用型研究选项，与主题短语并存；站点承诺是把阅读与思考转成行动时使用，标识研究对象更重要时用主题短语。选定后一致应用于入口和阅读页。
Keep reviewed content, counts, source outlines and straplines in structured metadata. Generate entry, collection, decks and continuous-reading article from it; do not fix generated HTML alone and leave the next rebuild to restore the bug. Papers use `READ・THINK・PRESENTATION`; studies use 2–3 thematic groups with `・`. Home labels describe the real destination. Preserve canonical anchors across revisions and verify source sequence coverage separately from link existence.
用结构化元数据维护已审内容、计数、原文映射和副标题；由其生成入口、首页、演示和连续文章，不只修生成 HTML 而让重建恢复旧错。论文固定 `READ・THINK・PRESENTATION`，研究用 2–3 组主题短语及 `・`。首页导航符合实际目标，修订保留正式锚点；原文编号覆盖与链接存在性分别检查。

## Evidence revisions propagate / 证据判断变更应贯穿交付
The Galaxy revision showed that a correct critical verdict can still be unreadably abstract. For an unfamiliar developer, introduce the actual shopping/task sequence, first-use terminology and visible examples before architectural critique. Preserve needed stable mock states and incremental structure diagrams in an untimed manual atlas; verify every selected state and actual image path. Use [readability policy](readable-source-states.md), not a universal animation-frame capture rule, and label source mocks and capture adjustments.
Galaxy修订说明正确批判也可能抽象难读；陌生开发者应先真实任务顺序、首用术语及可见例，再架构评审。所需稳定mock状态和增量结构图放无计时手动图集，逐状态及真实图路径核验；用[阅读规则](readable-source-states.md)而非普遍动画逐帧截图，标mock及截图调整。

Before changing a site's final stance, distinguish reconstruction, supported agreement, conditional support, criticism and suspended judgment using [perspective synthesis](perspective-synthesis.md). Preserve earlier valid understanding while correcting unsupported endorsement; summarize multiple defensible conclusions by evidence and decision conditions rather than merely reversing tone to match new feedback.
改变站点最终态度前，用[多立场综合](perspective-synthesis.md)区分机制理解、有据赞同、条件支持、批判与保留判断；纠正无依据背书时保留仍有效的理解，按证据和决策条件综合可辩护结论，不只为迎合新反馈而反转语气。
For multiple substantive sources or a substantial industry comparison, this must be real source-pool subagent analysis (pure 2–5; mixed each ≤5,total ≤10), not a single author writing several attitudes. Each branch argues from evidence and answers objections; the lead explains which arguments it accepts or limits and produces one integrated recommendation. Present the overview, attributed branch reasoning and final rationale as 总—分—总, with actual dispatch/report provenance retained outside the release.
多份实质来源或较多业界比较须按来源池真实派发（纯来源2–5；混合各≤5共≤10）子 Agent，不是一个作者写几种态度；分支据证说理并回应异议，主控解释采纳/限定哪些论点，形成一个综合建议。总览、归因分论、最终理由按总—分—总呈现，真实派发/报告来源留发布版之外。
A critical review can change the conclusion without changing the source. Propagate it through the homepage, narrative, recommendation, report and source log. Preserve the difference between author claims, working notes, examples and analyst inference. Industry feature similarity does not establish architectural necessity. For latency claims, distinguish existing baseline cost from incremental critical-path cost; UI/browser checks cannot validate a production SLO. Do not equate opening an image modal with readable full-image access.
批评可改变结论而不改变来源；将判断同步到首页、正文、建议、报告和记录，区分作者主张、草案、示例及推论。业界功能相似不证明架构必然性；延迟审查区分已有基线与增量关键路径成本，浏览检查不能证明生产 SLO。图片弹窗能打开不等于能读完整原图。

## Separate authoring workspace from browser release / 编写工作区与浏览发布版分离
Keep source snapshots, bundles, scripts, hashes and verification reports in the authoring workspace. For browser-only delivery, copy an explicit allowlist of HTML/CSS/JS/images/fonts actually used, retain licenses for copied vendor assets, and rewrite links to omitted downloads into useful in-site source notes or authorized originals. Embedded runtime assets need no duplicate files. Inspect existing destinations before replacing anything; preserve unrelated content. Update the actual repository entry document, honor an explicitly requested filename, and do not claim remote Pages publication after only a local copy.
编写工作区保留原始快照、内容包、脚本、哈希和验证报告。仅浏览交付以明确白名单复制实际需要的 HTML/CSS/JS/图片/字体，复制第三方资源时保留许可；指向已省略下载的链接改为有用的站内来源说明或获准原文。运行资源已内嵌则不重复复制。替换前检查目标并保留无关内容；更新仓库实际入口文档，也遵守用户明确给定的文件名；只做本地复制不能声称远程 Pages 已发布。

## Verify the deployed artifact, not just its source / 验证部署产物本身
Run internal-link/resource and fragment checks against the final destination over file and HTTP, including a non-root URL prefix when serving under a repository Pages subdirectory. Exercise desktop/mobile home and article layout, long hashes/URLs, deck controls, source-outline links and image fit/pixel modes. Validate only actual deck markup with Reveal-specific checks; regular articles are not failed decks. Reports live outside browser release files. Reuse passed checks for unchanged behavior; rerun when path rewrites or shared runtime change the tested assumptions.
在最终目录通过 file 和 HTTP 检查资源、站内链接和锚点；发布在仓库 Pages 子目录时，HTTP 还应包含非根路径前缀。操作桌面/手机首页与文章，覆盖长哈希/URL、演示控件、原文映射和原图适配/像素模式。仅真实演示用 Reveal 检查，普通文章不是失败演示。报告留在浏览发布文件之外；行为未变复用检查，路径重写或共享运行时改变假设时再测。
