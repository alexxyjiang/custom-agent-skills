# Template-derived design / 模板提炼设计

## Provenance / 来源
Inspected local `~/paper-reading-slides`: `index.html`, `react.html`, `reflexion.html`, `hipporag.html`; the path is a session input, not an installed dependency. The bundled renderer is a new implementation of the observed design grammar, not a copy of paper-specific HTML or image payloads.
已检查上述本地索引、ReAct、Reflexion、HippoRAG 页面；该路径是本次输入，不是安装依赖。内置生成器重新实现所观察到的设计规则，不复制论文正文或图片负载。

## Tokens and layouts / 变量与版式
- Stage 1600×900; Ivory #fffff0 outer webpage background, GhostWhite #f8f8ff slide, MidnightBlue/Navy text, LightSteelBlue #b0c4de borders, RoyalBlue #4169e1 accent.
  1600×900固定画布，在Ivory #fffff0网页外背景中等比例缩放；slide为GhostWhite #f8f8ff，正文、边框及强调色如上。
- RoyalBlue `#4169e1`: primary accent. Semantic cards use AliceBlue `#f0f8ff`, Honeydew `#f0fff0`, Ivory `#fffff0`, and MistyRose `#ffe4e1`; retain 16px corners, generous gutters and role-specific local fonts.
  皇家蓝作为主强调色；机制、证据、提醒和反例分别采用上述标准浅蓝、浅绿、浅黄、浅红卡片，保留16px圆角和充分间距。
- Chapter pill → informative question/title → lead → two/three panels → takeaway → source strip. Code left, explanation/state right. Collection page uses responsive topic groups and linked cards, not the fixed slide stage.
  章节标签→问题标题→导语→双/三栏→要点→来源条。代码左侧、解释和状态右侧；集合页响应式主题卡片，不受固定画布限制。

## Narrative and interactions / 叙事与交互
Use the same concrete problem across consecutive pages: failure → mechanism → state trace → function → result → counterexample. Keep original results and teaching simulations distinctly labeled. Main pages link to evidence appendix; appendix links return to narrative. Do not inherit claims such as zero hallucination or direct historical causation merely because a template says so.
连续页面沿用同一具体问题：失败→机制→状态轨迹→函数→结果→反例。原始结果和教学模拟明确区分；正文跳证据附录，附录可返回正文。不能因模板如此书写就继承“零幻觉”或直接历史因果等主张。

Required interactions: previous/next, TOC, page/progress, stable `#slide-<id>` anchors, Home/End and arrow keys, focus restoration, code line-step highlighting, original figure enlargement, cross-paper links, collection return, reduced motion and printable linear reading.
必需交互：翻页、目录、页码/进度、稳定锚点、Home/End/方向键、焦点恢复、代码行步骤高亮、原图放大、跨论文链接、回索引、减少动画及线性打印。

## Content density / 信息密度
Target titles ≤70 characters, leads ≤240, two/three cards with short paragraphs, and ≤22 displayed code lines. These are authoring heuristics, not scientific limits. A full function can live in an example file; split its explanation into pages. Check rendered sizes, not character count alone. Original image zoom never replaces legible captions.
建议标题≤70 字符、导语≤240、双/三卡短段落及每页≤22 行代码，作为编写提示而非科学限制。完整函数可单独保存，讲解拆页。最终看实际渲染，不仅看字数；图片放大不能代替可读图注。

## Typography and rendering / 字体与渲染
- Titles, navigation, buttons and UI: `"Iosevka Aile", "Noto Sans CJK SC", sans-serif`.
  标题、导航、按钮及界面按上述顺序回退。
- Prose and explanatory text: `"Iosevka Etoile", "Noto Serif CJK SC", serif`.
  正文及解释文字按上述顺序回退。
- Code, JSON and execution records: `"IosevkaAlexJiang", "Noto Sans Mono CJK SC", monospace`.
  代码、JSON和运行记录按上述顺序回退。

Use bundled KaTeX for inline `\(x\)` and display `\[x\]` / `$$x$$`; keep its own math font families. Never scan pre/code or single-dollar prices. Use bundled PrismJS with its official default prism.css theme, without application token/background recoloring. Keep KaTeX default colors unchanged. Tokenize an entire block so multiline strings stay correct; preserve exact 1-based line wrappers for walkthroughs and copy only original source. Both libraries and WOFF2 math fonts are embedded in generated HTML; inspect `assets/vendor/manifest.json` and packaged MIT licenses for provenance.
采用内置KaTeX处理行内与独立公式并保留数学字体；不扫描pre/code或单美元价格。代码用PrismJS官方默认prism.css，不覆盖语法或背景颜色；KaTeX默认色表不变。整块分词保证多行字符串，保留一基行包装与纯源码复制。两库与数学WOFF2字体内嵌HTML；来源及MIT许可见vendor清单和许可文件。

## Playback observability and recovery / 播放可观察性与恢复
A pressed button is not proof of autoplay. Show seconds until the next slide and localized waiting reasons. Observe all details toggle events with capture, including dynamically added nodes; use one cancellable deadline/timer with a recovery fallback. Reconcile modal/tab changes without resetting a live deadline. Real-time regression must run against the user's generated file and the generator output, including the non-code details close/resume path.
按钮按下不代表播放正常；显示下一页倒计时及等待原因。捕获所有details事件含动态节点，单可取消计时器/截止时间并有恢复兜底；弹窗/页签变化协调状态但不重置有效截止时间。真实计时回归同时覆盖用户文件及生成输出，包含非代码区详情收起恢复。

## Named palette / 标准命名配色
Keep blue application chrome (RoyalBlue #4169e1, MidnightBlue #191970, Navy #000080, SteelBlue #4682b4, LightSteelBlue #b0c4de). Preserve semantic pastel cards: mechanism AliceBlue #f0f8ff, evidence Honeydew #f0fff0 or MintCream #f5fffa, caution Ivory #fffff0 or OldLace #fdf5e6, counterexample MistyRose #ffe4e1 or LavenderBlush #fff0f5; neutral WhiteSmoke #f5f5f5, Linen #faf0e6 or White #ffffff. Use basic named colors for semantic borders and neutral values. Write application hex values in lowercase. Prism default theme and KaTeX styles are independent of this palette; do not normalize their vendor colors. Original paper artwork remains unchanged.
页面框架采用上述标准蓝色色表，保留机制蓝/证据绿/提醒黄/反例红等浅色语义卡片及中性背景；语义边框和中性色使用基本命名色。应用十六进制全部小写；Prism默认主题和KaTeX不参与应用色表归一，不修改第三方颜色；论文原图不改色。

## Surface boundaries / 背景区域边界
The webpage area outside the slide frame is always Ivory #fffff0, including letterboxing around the uniformly scaled stage on desktop and phone. Keep this separate from the slide canvas (#f8f8ff), semantic pastel cards, blue navigation chrome, and figure/zoom surfaces (#ffffff). Prism uses its unmodified default theme; KaTeX retains default colors. Do not recolor original figures; reconstruct PDF soft masks or render white-background crops when necessary for readable labels/axes. Use lowercase authored hex values throughout.
桌面及手机等比缩放后，slides外框外的网页区域（含上下/左右留白）统一Ivory #fffff0。与slide画布#f8f8ff、浅色语义卡片、蓝色导航及图表/放大白底#ffffff区分。Prism使用未改动默认主题，KaTeX默认色不变；原图不染色，必要时恢复PDF软蒙版或白底裁图保证标签坐标可读。自有十六进制全部小写。

## Contents introduction / 目录导语

For application-oriented non-paper studies, `READ・THINK・APPLY` is a recommended three-group strapline: reading → critical reasoning → practical action. A topic-specific two-group title can instead describe the subject, e.g. `DESIGN PRINCIPLES・INVENTORY DISCOVERY`. Choose the one that best describes the site; this is not a replacement for the fixed paper strapline or a reason to mix multiple site identities across entry pages.
面向落地的非论文研究推荐三组副标题 `READ・THINK・APPLY`：阅读 → 批判思考 → 实践应用；也可用更具体的双组主题，如 `DESIGN PRINCIPLES・INVENTORY DISCOVERY`。按站点定位选择，不替代论文固定副标题，也不因此在不同入口混用站点身份。

The collection strapline uses U+30FB `・`: papers keep `READ・THINK・PRESENTATION`; non-paper studies choose 2–3 accurate thematic phrase groups, e.g. `DESIGN PRINCIPLES・INVENTORY DISCOVERY`. Derive the entry, locale index and custom article strapline from `content_kind`/`tagline_terms`, not competing hard-coded mottos. This rule targets thematic straplines, not multiplication signs in formulas, dimensions, source quotations or unrelated UI punctuation. Keep phrases legible and allow natural wrapping between groups on narrow screens.
集合副标题使用 U+30FB `・`：论文保留 `READ・THINK・PRESENTATION`；非论文研究根据主题拟定 2–3 组准确短语，如 `DESIGN PRINCIPLES・INVENTORY DISCOVERY`。入口、语言首页及自定义文章副标题统一来自 `content_kind`/`tagline_terms`，不硬编码冲突口号。规则仅针对主题副标题，不替换公式乘号、尺寸、原文引用或无关界面标点；保持可读，窄屏可在词组间自然换行。
Reuse paper.summary from the collection card as the table-of-contents introduction, following the page language. Do not expose raw read_coverage states or an empty “Unread:” label as reader-facing introductory copy. Retain the actual coverage record in the project/report and any substantive limitations in the relevant evidence slides.
目录导语复用集合卡片的paper.summary并跟随页面语言；不把原始read_coverage状态或空未覆盖标签作为读者导语。真实覆盖记录保留在项目/报告，实质局限放相应证据页。

## References and overlap / 引用与重叠
Current-paper footer/figure locators are static italic underlined #4169e1 text; external paper, third-party and slide navigation links retain href with the same style. URL identity distinguishes references, including arXiv abs/pdf/html forms and versions. Preserve provenance in JSON. Do not tolerate overlapping paint: check card descendants against takeaway/footer after final rendering and split dense figure notes into adjacent pages. Keep all existing anchors valid.
本论文底部/图定位为斜体下划线皇家蓝静态文字；外部论文/第三方/页面导航保留同样样式的href。URL身份区分引用，含arXiv不同形式及版本；JSON保留溯源。检查最终绘制卡片子元素与要点/页脚，不容忍覆盖；图旁长解释拆相邻页并保留锚点。

Use one uniform site-wide font size per text role with a `>=12pt` (`16px`) floor: body prose (`20px`), slide cross-links (`16px`), and bottom original citations plus uncommon-term footnotes (`16px`). Do not assume specialized notations such as `Union@k` or `pass@k` are familiar: explain them in same-slide `slide.footnotes` (verified to appear on that slide, deduplicated to once per deck across parameterized instances such as `Union@16` → `Union@k` or `pass@1` → `pass@k`, ordered top-to-bottom and left-to-right to match slide reading order, and written as one concise sentence) placed immediately above `.takeaway` in the exact same font and size as the bottom citation strip. Consolidate terms recurring across multiple papers or appearing in industry benchmark papers into an alphabetically sorted `Key concepts` (`重要概念`) section with detailed explanations placed directly after the paper topic groups in `index.html`. When `paper.paper_code` metadata is present (`A` seeds, `L` overriding non-`A` `4/4` leaders, `B`/`C`... by citation depth, all continuous from `1` without gaps), render a `Paper index` (`论文编号`) section immediately after `Connections and evidence` (`论文关系与证据`) in `A1: arXiv:2612.34628v1 - SMAT` format (supporting arXiv, OpenReview, ACL Anthology, PMLR, NeurIPS, AAAI, CVF, ACM DL, IEEE Xplore, USENIX, DOI, bioRxiv, medRxiv, PubMed/PMC, Zenodo, SSRN, HAL, OSF and Semantic Scholar), use the same full format when citing papers in slides, and qualify paper-internal entity IDs (e.g. `智能体 A3`) so they are unambiguous. Deduplicate slide links against `relations`, strip verification status tags (`verified`/`provisional`/`已核实`/`暂定对照`) from slide link text, trim labels to fit a compact horizontal flex-wrap strip, and hide duplicate in-slide `<header>` on screen (restored only in print/PDF) since `#top-bar` and `#bottom-bar` already display chapter/source and page number. When a collection has more than 5 papers, compress `paper.topic` into `<=5` thematic groups with top jump pills and reader-facing names.
全站按角色采用统一字号且不低于 `12pt`（`16px`）：正文统一 `20px`、页内关联链接统一 `16px`、底部原文引用与非常见术语脚注统一 `16px`。不假设 `Union@k`、`pass@k` 等非常见标记人尽皆知：须在同页通过 `slide.footnotes` 附一句话简要脚注（校验必须出现在本页、整份论文 slides 内同一概念及 `Union@16`→`Union@k` / `pass@1`→`pass@k` 等参数特例仅出现一次，并按页面从上到下、从左到右的关键词出现顺序排列），紧邻 `.takeaway` 上方且与底部引用同字体同字号。跨多论文或行业标杆论文中的术语另集中在 `index.html` 论文分组后的“重要概念”区做详细解释，整体按字母序排列。启用 `paper.paper_code` 内部编号（`A` 组起始、`L` 组覆盖非 `A` 组 `4/4`、`B`/`C`... 按引用深度且各组从 `1` 起连续不跳号）时，在“论文关系与证据”后插入“论文编号”节，按 `A1: arXiv:2612.34628v1 - SMAT`（支持 arXiv、OpenReview、ACL Anthology、PMLR、NeurIPS、AAAI、CVF、ACM DL、IEEE Xplore、USENIX、DOI、bioRxiv、medRxiv、PubMed/PMC、Zenodo、SSRN、HAL、OSF 与 Semantic Scholar）列出并在 slides 中沿用完整引用格式，同时对论文内部代号（如 `智能体 A3`）加注角色词以防歧义。页内链接与 `relations` 去重，去除核实状态词（`verified`/`provisional`/`已核实`/`暂定对照`），按空间精简并用横向换行条排版；屏幕视图隐藏页内重复 `<header>`（仅打印/PDF 恢复），因 `#top-bar` 与 `#bottom-bar` 已承载章节来源与页码。集合超过 5 篇论文时，将 `paper.topic` 压缩至 `<=5` 个主题分组并配顶部跳转胶囊，使用面向读者的分组名。

## Heading and appendix layout / 标题与附录布局
Use `[Title]・[Source]` in the chapter heading and browser tab (Motivation・arXiv 2304.03442 v2). Embed key figures directly in the main narrative with substantive explanation; reference-level figures remain in the final appendix. Keep one complete unique occurrence, shared references/return links, one textual caption and full-resolution zoom. Do not generate caption-only placeholder pages.
章节标题栏及页签使用上述格式；关键图随实质解释直接嵌入主线，参考图留末尾附录；每图完整唯一、共享引用回链、单图注及放大，不生成图注式占位页。

For adaptive image/text pairs, each region must occupy >=30% of total layout width in left/right modes or >=30% of total height in top/bottom modes. Reject insufficient candidates and choose another mode or revise the explanation; keep type size and image ratio unchanged.
自适应图文左右各至少整体宽30%，上下各至少整体高30%；不足的候选拒绝，换版或调整解释，不改字号或图比例。

## Formula fitting and verification / 公式适配与验证
Display math may wrap at KaTeX base-unit boundaries without altering the TeX annotation. If the widest indivisible unit or an inline formula still exceeds the card, retry full-width stacked cards, preserving type size, and recheck all text/card/takeaway/footer bounds. Keep fractions, roots, matrices and aligned environments intact; do not insert arbitrary string breaks into TeX commands. Authored aligned/split expressions can improve line meaning. Mark no-fit results, rather than silently accepting a scrollbar. Refit after fonts ready, slide activation and resize; coordinate figure fitting after math height changes. Verify physical bounds at desktop and phone-scaled stage sizes and confirm the exact original TeX annotation remains unchanged.
独立数学沿KaTeX语义单元折行，TeX注释不变；最宽不可分单元或行内公式仍越界则全宽纵排卡片，保留字号并检查文字/卡片/要点/页脚边界。分式、根式、矩阵和aligned保持整体，不在TeX命令中随意插断点；必要时作者用aligned/split提升语义。无可行版标失败，不能默认滚动条算通过。字体/切页/resize后重测，数学高度变化后协调图布局；桌面及手机缩放均测且核对原TeX注释完全保留。

## Locator consistency / 定位一致性
Captions explain the figure; footer markers carry the verified section/figure/page locator once. Use the same locator for links to that figure inside the deck, e.g. §4.1, Figure 6, p.9-10. Claim-kind/coverage metadata is not visible footer copy. Canonicalization removes PDF prefixes and spacing differences without inventing sections or page ranges. Correct provenance errors only against the pinned source.
图注解释图意，页底统一一次节/图/页定位，站内链接复用同定位；主张类型/覆盖元数据不写可见页底。规范化只去PDF前缀和空格差异，不造节页；来源错误须按固定原文核对。

## Reveal scale, controls and numbering / Reveal缩放、控件与页码
Reveal owns proportional scaling at phone, 1600×900, 2560×1440 and 3840×2160 sizes; allow upscaling beyond 1 while preserving the Ivory letterbox. Disable automatic scroll-view activation and duplicate hash handling. Bottom controls must receive real pointer clicks above Reveal's non-interactive slides container. Pad the current page to the total-page digit width in both header and footer: `1 / 4`, `08 / 16`, `004 / 105`.
Reveal负责手机至4K等比缩放，允许大于1倍放大并保留Ivory留白；禁自动滚动视图及重复hash处理。底栏控件须可真实点击，不被Reveal容器屏蔽。顶底页码按总页数位数补零，格式如上。

## Walkthrough rail bounds and inline math / 步骤轨道边界与内联公式
A walkthrough shares the body with cards and links; budget badges, all step headings, the longest selected state, limitations, sources, record summary and controls at their natural heights. Keep min-height:0, but do not use scrolling or clipping as a publication fix. Reflow or split formula/code lessons first. Only a slide with an explicitly reviewed text_scroll_reason may use a bounded scrolling rail. Verify every step and execution-record state against body/footer/navigation bounds without shrinking type.
步骤与卡片/链接共享正文，按标签、全部步骤标题、最长选中状态、局限、来源、记录摘要及控件的自然高度占位。保持min-height:0，但不以滚动/裁切作为发布修法；先重排或拆公式/代码页。仅已记录text_scroll_reason的困难例外可用受限滚动轨道。逐步及记录展开/收起均检查正文/页脚/底栏边界，不缩字号。
Support paired single-dollar inline TeX in authored prose (including step explanations), e.g. $r_\theta(x,y)$, while preserving escaped dollars, $$display math$$, price text such as $5 and $10, and code. To avoid ambiguous currency parsing, numeric-leading expressions use explicit \( ... \) delimiters instead of single dollars. Keep KaTeX trust:false and ignore pre/code and execution records; verify original annotations after rendering.
支持正文和步骤说明的单美元内联TeX，同时保留转义美元、双美元独立公式、价格及源码。为避免与货币混淆，数字开头表达式使用显式反斜线括号，不用单美元。KaTeX保持trust:false，不扫描pre/code及运行记录，渲染后核对原公式注释。

## Prefer no scrolling for prose / 正文优先无滚动
Outside source-code pre blocks, avoid both horizontal and vertical scrollbars in main content, including steps and figure notes. Budget the whole slide (headers, leads, cards, steps, caption, links, takeaway, footer and navigation gap); use full-width rows or split coherent continuations while preserving readable fonts. A bounded scrolling rail is only a temporary containment fallback or an explicitly reasoned hard-layout exception, never the default publication fix.
源码pre以外，主内容含步骤及图旁说明尽量无横纵滚动条。按整页头/导语/卡片/步骤/图注/链接/要点/页脚/底栏留白计算占位，优先全宽行或连贯拆页，保持字号。有限滚动轨道仅作临时防溢出或有理由困难例外，不能作为默认发布修法。

## Related visual groups / 关联图表组合
A slide may use figures (an array of one to three complete original figure objects) instead of figure. Never use both. Record figure_group_context explaining their shared question, experiment, mechanism or comparison; unrelated artwork must stay separate. Each original keeps its own localized caption, provenance and zoom, and appears only once in the deck. visual_refs may map several inventory items to this one group slide.
单页可用figures数组代替figure，含一至三张完整原图，不可两字段并用。figure_group_context说明共同问题、实验、机制或比较，无上下文关联不可拼图。每图保留独立本地化图注、溯源及放大，全站仅唯一展示；多个visual_refs可映射同一组合页。
For left/right image-text modes, stack the related originals vertically inside the image region; for top/bottom modes, arrange them horizontally. The image region and prose region still each require >=30% of total layout width/height respectively; this is a region-level minimum, not a license to make individual figures unreadable. Preserve ratio, complete artwork and font sizes; fall back or split if captions, labels or notes do not fit. No prose scrolling as a routine fallback.
左右图文时图区上下排，上下图文时图区左右排，最多三张。图文区原先各至少30%宽/高不变；这针对区域，不代表允许单图不可读。保留比例、完整图及字号，图注标签说明放不下则回退/拆页，不以文字滚动常规兜底。

### Co-locate grouped explanations / 多图说明同页
When related originals share a slide, place their shared context and per-figure explanations together in figure_notes, stacking short cards in the available text region. Use the existing blank space before adding a separate text-only continuation. Split only if complete artwork and readable prose cannot fit without scrolling; old removed slide ids may be retained as aliases on the merged target.
关联图表同页时，将共同背景和各图说明合入figure_notes，在可用文字区叠放短卡片；先利用留白，不额外创建只有说明的续页。完整图与可读文字确实无法无滚动适配才拆页；被合并旧页id可在目标aliases中保留跳转。

## Generation attribution / 生成署名
Use the localized credit “由 crispe-deep-reading 生成” / “Generated with crispe-deep-reading”, linking the name to `https://github.com/alexxyjiang/custom-agent-skills/tree/master/plugins/crispe-deep-reading-plugin`. Preserve it in root/locale collections and custom continuous-reading pages, not the former paper-only name/link. Attribution is provenance, not proof every optional skill or product check ran.
阅读站点用上述中英文署名，名称链接至指定插件地址；根/语言首页和自定义连续阅读页均保留，不用旧论文专用名/链接。署名仅标来源，不证明所有可选skill或产品检查均已运行。

## Yellow family and presentation chrome / 黄色系与演示框架
The approved optional yellow family has the same selection status as blue: DarkKhaki #bdb76b, Gold #ffd700, Khaki #f0e68c, PeachPuff #ffdab9, Yellow #ffff00, PaleGoldenrod #eee8aa, Moccasin #ffe4b5, PapayaWhip #ffefd5, LightGoldenrodYellow #fafad2, LemonChiffon #fffacd and LightYellow #ffffe0. Select by purpose/legibility; do not require every color or change evidence semantics. App hex stays lowercase, vendor/original colors unchanged. Mermaid uses its own approved named-color contract.
上述11种黄色作为与蓝色同级的获准备选，按用途/可读性选用，不强制全用或改变证据语义；应用hex小写，第三方和原图不染色，Mermaid遵循自身命名色契约。
For generated presentation chrome and themes, [navigation.md](navigation.md) supersedes the former dark bottom bar: light top/bottom controls, yellow optional theme, Gold/RoyalBlue laser and FireBrick #b22222 countdown. This override is scoped to navigation/theme surfaces; preserve original figures, Prism and KaTeX.
生成演示框架/主题按导航契约替代旧深色底栏：浅色上下栏、可选黄主题、Gold/RoyalBlue激光及FireBrick #b22222倒计时；覆盖只针对导航/主题，不改原图、Prism和KaTeX。
