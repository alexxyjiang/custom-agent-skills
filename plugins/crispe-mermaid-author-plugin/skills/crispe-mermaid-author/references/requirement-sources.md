# Requirement Sources and Integration / 需求来源与接入

## Source identity / 来源身份

The extraction reviewed the repository `skills/` symlink entries and the local agents skill directory on 2026-11-27. Repository sources below are relative to the custom-agent-skills root; installed sources are relative to an agents skill root, not a required home path. Line locators describe that reviewed snapshot and may move. Similar copies are not counted as independent preferences.
2026-11-27 提炼时检查仓库 skills 符号链接入口及本地 agents 技能目录。下方仓库路径相对 custom-agent-skills 根，安装路径相对 agents skill 根，不要求特定 home；行号对应当时快照，后续可能移动。相似副本不算独立偏好证据。

## Coverage / 覆盖记录

| Source / 来源 | Evidence / 证据定位 | Shared destination / 共享落点 |
| --- | --- | --- |
| Installed `crispe-system-architect/DOCUMENT-TEMPLATES.md` | Mermaid Authoring Style, lines 138–187; fonts 145–150, config 152–169, calls 173–178, rendering 182–187 / Mermaid 风格、字体/配置/调用/渲染 | SKILL baseline; code-diagrams; rendering / 主规范及按需参考 |
| Repository `plugins/crispe-system-architect-plugin/skills/crispe-system-architect/DOCUMENT-TEMPLATES.md` | Same baseline plus Change-Plan Palette, lines 190–199 / 同基线加修改配色 | colors; code-diagrams / 色表及代码图 |
| Installed `crispe-system-architect/QUICK-MODE.md` and corresponding repository copy | Diagram rules, lines 273–279; validation 419 / 图规则及验证 | Direction, nonduplication, evidence and honest checks; domain semantics remain caller-owned / 方向、去重、证据、真实检查；领域语义留调用方 |
| Repository `plugins/crispe-system-architect-plugin/skills/crispe-code-planner/SKILL.md` | Diagram step 55–60; shared style 70–73; checks 79–84 / 图步骤、样式、检查 | Conditional change profile; file-count threshold and plan artifacts stay caller-owned / 按需修改规范；门槛/计划产物留调用方 |
| Same planner `assets/DIAGRAM-TEMPLATE.md` | lines 9–30; gray external stroke and white/black text / 配置、状态、灰描边及黑白文字 | Existing palette and illustrative change example / 原配色及教学修改图 |
| Same planner `RENDERING.md` and `scripts/RENDER-PLAN.mjs` | Rendering contract 23–36; script initialization 67–84 and geometry 105–118 / 渲染契约、初始化、几何 | Rendering guidance; script's node-only geometry is not edge/visual validation / 渲染参考；脚本仅节点几何不等于连线/视觉检查 |
| Installed `github-deep-research/SKILL.md` and `assets/report_template.md` | Mermaid examples 92–122, output 144; report architecture 74–83 / 图示例及架构模板 | Useful flow/Gantt/pie selection; replace abbreviated unquoted flow labels in future authored output / 按需图型，新图统一带引号标签 |
| Installed `markdown_to_google_doc/SKILL.md` | Conversion 35–55 and V3 at 106 / 转换及 V3 | Carrier awareness; Lucidchart creation/publishing stays caller-owned / 载体意识；Lucidchart/发布留调用方 |
| Installed `crispe-reading-site-writer/references/paper-figures.md` | Selection/extraction 4–9; main-point gate 46–48 / 原图选择、提取、主线门槛 | Boundary: Mermaid teaching diagrams do not replace required original evidence / Mermaid 教学图不替代必需原图 |
| Installed `doc-writer/SKILL.md`; `scientific-critical-thinking/SKILL.md` | More-than-three moving parts at 305; explicit-request-only figures at 57 / 作图时机不同 | Diagram necessity stays caller-owned / 作图时机留调用方 |
| User confirmation in this task / 本次用户确认 | Shared reuse; CRISPE; crispe- prefix; name; repository-only plugin; optional blue/white tables; discuss new colors first / 共享、结构、命名、仓库位置及扩表约束 | SKILL structure, plugin layout and colors / 技能结构、plugin 及色表 |

## Differences resolved by scope / 按范围处理差异

The repository architect includes the change palette that the installed copy lacks. Preserve it conditionally rather than choosing an older copy or making every diagram a change plan. Research examples are abbreviated, so new output follows the stronger shared label conventions. Markdown Mermaid and Google Doc Lucidchart delivery are carrier-specific, not conflicting universal rules.
仓库架构版多了安装版没有的修改色表，按需保留而非舍弃或套所有图；研究例较简略，新图遵循更完整共享标签规则。Markdown Mermaid 与 Google Doc Lucidchart 为载体差异，不是统一规则冲突。

## Suggested migration / 建议接入

1. In architect DOCUMENT-TEMPLATES/QUICK-MODE, replace duplicated shared authoring policy with a declared dependency on `crispe-mermaid-author`; keep pipeline topology and document-specific requirements. Update existing links/agent check references together.
   架构模板/Quick 将重复规则改为声明公共依赖，保留流水线拓扑和文档约定，同步引用/角色检查指向。
2. Code planner invokes the common skill at its diagram step, passing responsibility/status mappings and offline requirements. Keep its count threshold and MD/HTML naming; adapt rendering code only after inspecting compatibility.
   代码计划在图步骤调用并传状态/职责/离线要求，保留数量门槛和命名；渲染代码检查兼容后再调整。
3. Research may adopt the baseline for Mermaid authoring; Google Doc conversion keeps its Lucidchart adapter. Paper-original workflows retain their assets and provenance.
   研究可接入 Mermaid 基线，Google Doc 保留 Lucidchart 转换，论文原图保留资产与溯源。

Resolve the common skill by name using the host loader or a confirmed installation path. Independently installed plugins do not have guaranteed sibling directories. State the dependency and missing-skill behavior; do not copy the policy or invent plugin dependency metadata. The following migration section records caller adoption after the initial release.
通过宿主名称加载或确认路径解析公共技能；独立安装 plugin 不保证兄弟目录。声明依赖及缺失处理，不复制规则、不虚构 plugin 依赖字段。下方迁移记录说明初始发布后的调用方接入。

## Initial technical validation / 初始技术验证

On 2026-11-27, skill metadata validation, relative-reference resolution, plugin/marketplace consistency, repository symlink resolution, all 38 approved names' HEX/RGB/browser-CSS consistency and explicit sample color checks passed. Three sample diagrams rendered using Mermaid 11.17.2 and Chrome 156.0.8078.109 with network blocked: 5/5/2 nodes, no checked node-label overflow or edge-label viewBox overflow. Fonts were awaited, but preferred-font installation was not independently established. Visual review and behavioral/trigger benchmarks were not performed. These are historical technical checks, not guarantees for other viewers or fresh caller output.
2026-11-27：技能元数据、相对引用、plugin/marketplace 一致性、仓库符号链接、38 个颜色 HEX/RGB/浏览器 CSS 对照及样例显式颜色检查通过。Mermaid 11.17.2、Chrome 156.0.8078.109 断网渲染三图，节点为 5/5/2，所检查节点标签无溢出、连线标签未超出 viewBox。已等待字体，未独立确认首选字体安装；未做视觉审查或行为/触发基准。此为历史技术检查，不保证其他查看器或新交付图。

## Color-family extension / 色系增补

User-approved optional representatives: red → crimson, orange → tomato, yellow → goldenrod, pink → plum, cyan → aquamarine. Only crimson and aquamarine are new names; the union is now 40. These are optional choices and do not change the existing semantic status mapping. The initial 38-color rendering check above remains a historical record.
用户获准备选代表：红 → crimson、橙 → tomato、黄 → goldenrod、粉 → plum、青 → aquamarine；仅 crimson/aquamarine 为新名称，并集现为 40。备选不改变现有状态映射。上方初始 38 色渲染检查保留为历史记录。

## Palette ordering and contrast / 色表排序与对比度

User added violet, limegreen and silver, bringing the union to 43 names. Palette order is predefined → blue → white → other available, each sorted alphabetically by lowercase name with later lookup duplicates omitted. Color adjustment pairs require an unrounded WCAG relative-luminance contrast ratio >= 1.1459:1. Previous validation records remain historical.
用户新增 violet、limegreen、silver，并集达 43 项；按预定义 → 蓝色 → 白色 → 其他可用排列，每表小写名称字母序，后表查值行去重。调色相关配对未舍入 WCAG 相对亮度比值 >= 1.1459:1。旧验证记录保留为历史。

## Release identity / 发布身份

The initial release is 1.0.0, as confirmed by the user; intermediate drafting versions are not published releases. The extraction also inspected local uncommitted architect/planner files. Those snapshot references document provenance, not a dependency on already published planner files; the common skill's rules and examples are self-contained.
用户确认初始发布为 1.0.0；草稿中间版本不视为已发布版本。提炼亦检查了本地未提交的架构/规划文件，相关快照引用用于溯源，不代表依赖已发布的规划文件；公共技能规则与示例自足。

## Caller migration / 调用方迁移

Version 1.0.1 centralizes all Mermaid authoring/formatting in this skill. Architect DOCUMENT-TEMPLATES/QUICK-MODE and its reader/documenter/author prompts now retain source semantics, diagram timing/placeholders and extension reports only. Quick examples moved to flow-examples.md; decision diamonds and requested plain-text fallbacks are explicit there. Planner's duplicate DIAGRAM-TEMPLATE.md was removed after its example/style coverage was confirmed in code-diagrams.md/colors.md.
1.0.1 将 Mermaid 编写/格式集中到公共技能；架构模板/Quick 及 Reader/Documenter/Author 提示只保留源码语义、时机/占位和外延报告。Quick 示例迁入 flow-examples，决策菱形及按需纯文本替代明确化。规划图模板确认被代码图/色表覆盖后删除。

Planner RENDER-PLAN.mjs now loads scripts/mermaid-renderer.mjs from an explicit --mermaid-skill path. The common module owns diagram CSS/configuration, font waiting, bundling, inline SVG, original-size ID/reference remapping and diagram geometry. The caller retains plan naming, body typography/layout, Markdown parsing, source escaping/media placeholders, network blocking, browser lifecycle, SHA-256, local-file document checks and writes. Runtime dependencies are separated: common mermaid/esbuild, caller marked/playwright. No installed-global copies were modified. The architect/plugin suite advances from the approved local 2.0.4 draft to 2.0.5.
规划通过显式外延路径加载共享模块；公共模块负责图 CSS/配置、字体等待、打包、SVG、原尺寸 ID/引用映射和几何。调用方保留命名、正文排版、Markdown、源转义/媒体占位、网络阻断、浏览器、哈希、本地文档检查与写入。依赖分离为公共 mermaid/esbuild 和调用方 marked/playwright；不修改全局副本。架构/plugin 从已批准本地 2.0.4 草稿升为 2.0.5。

### Migration validation / 迁移验证

The migrated pipeline rendered all five examples with Mermaid 11.17.2 and Chrome 156.0.8078.109, then loaded the HTML offline: node counts 5/5/2/5/9, no checked node or edge-viewport overflow, no duplicate IDs, no unresolved original-size URL references and zero scripts. Diagram-free generation, malformed-source rejection without output, overwrite protection, explicit extension-path requirement and approved --force regeneration passed. The shared failure gate rejects node/edge/duplicate-ID/visibility/count errors. Actual relative resource references and registry descriptions resolve; caller Markdown no longer contains Mermaid source fences, classDef, htmlLabels, curve or duplicate-template references. The standard validator passes for the common skill; architect/planner preserve their existing host-specific version/argument-hint fields and pass YAML/name/description checks. No human visual certification or skill-trigger benchmark was performed; preferred-font availability and complete palette/contrast auditing were not independently established by these rendering checks.
迁移后五例使用 Mermaid 11.17.2、Chrome 156.0.8078.109 渲染并离线加载，节点 5/5/2/5/9，所检查节点/连线视口无溢出、无重复 ID、原尺寸 URL 引用齐全、脚本为零。无图生成、错误源码拒绝且不产文件、覆盖保护、显式外延路径及获准 force 重生成通过；共享门禁拒绝节点/连线/ID/可见性/数量错误。实际资源引用及注册描述一致，调用方 Markdown 不再有 Mermaid 源围栏、classDef、htmlLabels、curve 或重复图模板引用。公共技能通过标准验证器；架构/规划保留既有宿主 version/argument-hint 扩展并通过 YAML/名称/描述检查。未做人类视觉认证或触发基准；渲染检查不独立证明首选字体可用或完整色表/对比度审计。
