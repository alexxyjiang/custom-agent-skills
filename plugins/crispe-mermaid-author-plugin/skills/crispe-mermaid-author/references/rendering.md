# Rendering and Clipping / 渲染与裁切

## Identify the pipeline / 确认渲染链路

Distinguish browser-side Mermaid, editor export, server-generated SVG and `<img>` loading a previously generated SVG. Chrome does not contain a native Mermaid renderer. Inspect actual renderer/version/configuration, fonts and SVG/image responses before changing dimensions.
区分网页端 Mermaid、编辑器导出、服务端 SVG 和 img 加载既有 SVG；Chrome 不内建 Mermaid。调整尺寸前检查实际渲染器/版本/配置、字体和 SVG/图片响应。

Use an existing compatible runtime. The caller's permissions govern installing missing packages/browsers/fonts; do not infer permission from example commands. Record actual versions, not a permanent hard-coded compatibility promise.
复用已有兼容运行时；缺包/浏览器/字体安装遵循当前授权，示例命令不代表许可；记录实际版本，不固化永久兼容承诺。

## Fonts and measurement / 字体与度量

Set the same shared font stack in root/theme. When controlling the renderer, define/load font faces and required bold/italic variants, await `document.fonts.load(...)` and `document.fonts.ready`, then render. Verify actual availability/fallback: waiting on a named family alone does not prove that family is installed.
根/主题字体栈一致；可控渲染端先定义/加载字体及所需粗斜体，等待 fonts.load 和 fonts.ready 后再渲染。核对实际可用性/回退；等待某字体名不证明它已安装。

SVG generated elsewhere needs consistent generation/display font metrics. Embed permitted fonts or create an appropriately self-contained SVG when needed. Waiting for fonts on a consuming page cannot repair layout already generated with incorrect metrics.
异地生成 SVG 须保证生成/显示字体度量一致，按需嵌入获准字体或自包含 SVG；显示页等待字体不能修复已用错误度量生成的布局。

## SVG and HTML / SVG 与 HTML

- Keep default node dimensions. For exported SVG, derive intrinsic width/height from the actual viewBox; this is not a fixed-node Markdown policy.
  节点默认尺寸；SVG 固有宽高可由实际 viewBox 推导，这不是固定 Markdown 节点尺寸。
- For `<img>` check decode, loading, intrinsic size and viewBox. Cache keys include renderer version, configuration and font identity, avoiding stale SVG or failed-request reuse.
  img 检查解码、加载、固有尺寸和 viewBox；缓存包含版本/配置/字体身份，避免旧 SVG/失败请求复用。
- Preserve responsiveness. For explicit detailed-view/export needs, use an honest original-size/scroll viewer rather than nowrap/padding patches hiding clipped text. A compact overview should remain readable without relying on a huge zoomed view.
  保留响应式；明确详图/导出需求可用原尺寸/滚动查看器，不用 nowrap/padding 掩盖裁切；简图本身应可读。
- For required offline HTML, render inline SVG and eliminate executable scripts and required external resources; validate local-file loading with network blocked. Preserve text links without requiring navigation. Source directives may be replaced by trusted renderer configuration; report the effective settings.
  必需离线 HTML 时内嵌 SVG、移除可执行脚本和必需外部资源，断网验证本地加载；文字外链无需访问。源 init 可由可信渲染配置替代，报告生效设置。
- If a required artifact cannot be rendered, retain source, explain the blocker and obtain the missing runtime decision. A CDN-only page is not an offline substitute.
  必需产物无法渲染时保留源、说明阻塞并确认缺失运行时；仅 CDN 页不是离线替代。

## Verification ladder / 验证层级

| Level / 层级 | What it establishes / 能证明什么 |
| --- | --- |
| Structure / 结构 | Fences, references, input-to-topology mapping, approved authored color names / 围栏、引用、事实到拓扑、获准显式颜色 |
| Parser / 解析 | Source accepted by the recorded Mermaid version / 所记录版本接受源码 |
| Rendering / 渲染 | Actual SVG/image generated; effective options and font state recorded / 实际生成 SVG/图片并记录配置及字体状态 |
| Browser geometry/image / 浏览器几何/图片 | Visible output, node/edge-label bounds, viewBox, decode and loading as applicable / 可见输出、节点/连线标签边界、viewBox、解码/加载 |
| Visual review / 视觉检查 | Readable labels, lines, legends and relationships in the target presentation / 目标展示中标签、连线、图例和关系可读 |

Do not collapse these levels. Parser success is not rendering, geometry is not complete visual approval, and a historical smoke check is not fresh delivery validation or a behavioral skill benchmark. Inspect edge labels as well as nodes; a node-only checker leaves edge coverage unknown.
不混同层级：解析不等于渲染，几何不等于完整视觉通过，历史冒烟不等于本次验证或行为基准；检查连线标签及节点，仅节点检查不能声称覆盖连线。


## Shared rendering module / 共享渲染模块

Use [mermaid-renderer.mjs](../scripts/mermaid-renderer.mjs) through a confirmed installed skill directory. It accepts an existing Playwright page; the caller owns page setup, source HTML escaping, network blocking, browser lifecycle and document writing. The runtime path contains the dependencies declared in [package.json](../scripts/package.json); the caller additionally provides its own browser/document dependencies. Reuse a compatible approved runtime; do not implicitly install packages.
通过已确认安装目录加载共享模块，接受已有 Playwright page；调用方负责页面准备、源 HTML 转义、网络阻断、浏览器生命周期及文档写入。运行时目录包含 package.json 声明依赖，调用方提供自身浏览器/文档依赖；复用兼容获准运行时，不隐式安装。

- `diagramCss`: shared diagram containers, responsive SVG and optional original-size viewer; caller may include it in its document CSS without restating the policy.
  共享图容器、响应式 SVG 与原尺寸查看器样式，调用方直接加入文档 CSS，不复述规范。
- `prepareMermaid(page, {runtime})`: bundle the existing Mermaid dependency in memory, inject into the page and return its actual version.
  内存打包已有 Mermaid、注入页面并返回实际版本。
- `renderMermaid(page)`: consume `code.language-mermaid` blocks, await configured fonts, parse/render to inline SVG, replace source blocks and remove renderer scripts; return diagram/node counts, layout dimensions, effective config and font-wait status. Source init directives are intentionally replaced by trusted module configuration; no claim that arbitrary source configurations survive. This built-in profile reproduces the previous plan renderer: base theme, shared font, rounded flowchart edges, HTML labels, plum edge labels and azure groups. It is not a renderer for unverified custom profiles.
  消费 code.language-mermaid，等待配置字体、解析/渲染内嵌 SVG、替换源块并删除脚本；返回图/节点数量、尺寸、生效配置及字体等待状态。源 init 由可信模块配置替代，不声称任意配置被保留。内置规范复现原计划渲染器：base 主题、共享字体、圆角流程线、HTML 标签、plum 连线标签、azure 分组；不是未经核实自定义配置的通用渲染承诺。
- `verifyDiagramGeometry(page)`: inspect primary diagrams, node-label bounds and edge-label containment in the SVG viewport, visibility and duplicate SVG IDs; return findings. `assertDiagramGeometry(report, expectedCount)` rejects failures centrally. Edge containment does not establish all edge-label/line separation or readability; visual review remains separate.
  核对主图、节点标签边界、连线标签在 SVG 视口内、可见性及重复 SVG ID；返回结果，assertDiagramGeometry 集中拒绝失败。连线包含检查不证明所有线/标签分离和可读性，视觉审查另做。

Original-size views clone SVG with an exact old-to-new ID map and update URL/href/style references; do not rewrite arbitrary substrings, which can corrupt overlapping IDs. Source identity hashes, whole-document script/offline checks and output overwrite protection remain caller responsibilities.
原尺寸视图复制 SVG 时准确映射旧/新 ID，并更新 URL/href/style 引用；不做任意子串替换，避免重叠 ID 损坏。源哈希、整页脚本/离线检查及覆盖保护仍由调用方负责。

Contrast and palette requirements remain the authoring contract: the module reports rendering/geometry, not a complete palette/contrast audit. For actual color changes apply colors.md and validate relevant resolved pairs separately. Font waits do not independently certify installed preferred fonts.
色表及对比度仍为编写契约：模块报告渲染/几何，不是完整色表/对比度审计。实际调色按 colors.md 另验相关实际配对；字体等待不独立证明首选字体已安装。
