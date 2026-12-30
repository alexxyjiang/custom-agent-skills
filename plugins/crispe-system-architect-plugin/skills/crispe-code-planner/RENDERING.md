# Offline Plan Document / 离线计划文档

## Setup and invocation / 准备与调用

Always generate matching HTML, including diagram-free plans. Markdown remains the source; regenerate HTML after edits. This caller owns plan naming, Markdown-to-HTML, body layout, file writing and whole-document offline checks. Mermaid generation is delegated to `crispe-mermaid-author`; load it through the host or pass its confirmed installed directory. Missing extension/runtime decisions require confirmation before proceeding.
始终生成同名 HTML，包括无图计划；Markdown 为源，修改后同步生成 HTML。本技能负责计划命名、Markdown 转 HTML、正文排版、文件写入及整页离线检查；Mermaid 生成委派外延技能，通过宿主加载或传已确认安装目录。缺外延/运行时先确认。

Use an already installed, reviewed `crispe-mermaid-author` through the host loader or a confirmed local path. If unavailable, report the blocked diagram step and continue feasible work. Installation/activation is outside this workflow; companion source links are provenance only.
仅通过宿主加载器或已确认本地路径使用已安装并审查的 `crispe-mermaid-author`；不可用则报告图表阻塞，继续可做工作。安装/激活不在本流程内，协作来源链接仅标出处。

The local document runtime requires marked and playwright plus an installed approved Chromium browser. The extension defines its own runtime requirements; consult its rendering reference and use a compatible existing combined runtime. Do not install dependencies without approval.
文档运行时需 marked、playwright 和已安装获准 Chromium；外延定义自身运行时要求，读取其渲染参考并复用兼容联合运行时；安装须有授权。

```bash
# Use actual confirmed paths / 使用已确认实际路径
node PLANNER_SKILL_DIR/scripts/RENDER-PLAN.mjs REPO_DIR/FEATURE_PLAN.md --runtime RUNTIME_DIR --mermaid-skill MERMAID_SKILL_DIR
# Only after inspecting existing HTML edits / 核对已有 HTML 改动后才覆盖
node PLANNER_SKILL_DIR/scripts/RENDER-PLAN.mjs REPO_DIR/FEATURE_PLAN.md --runtime RUNTIME_DIR --mermaid-skill MERMAID_SKILL_DIR --force
```

Use --browser PATH when the approved browser is not the installed Google Chrome. The script does not install browsers or execute repository code. Keep --mermaid-skill explicit; separately installed plugins do not guarantee sibling paths.
获准浏览器不是已安装 Chrome 时使用 --browser PATH；脚本不安装浏览器、不执行仓库代码。显式传外延目录，不假定独立 plugin 为兄弟路径。

## Document handoff / 文档交接

Validate offline local-file loading, no executable scripts, matching diagram inventory and required compact/detailed views. Retain the extension’s effective configuration and actual diagram report without restating its rules. Source HTML is escaped, external media become descriptive placeholders and text links remain without navigation. If required HTML fails, retain Markdown and disclose the blocker instead of claiming complete delivery.
检查离线本地加载、无可执行脚本、图清单一致与必需简/详视图；保留外延生效配置及实际报告，不复述其规则。源 HTML 转义、外部媒体替换说明占位、文字外链保留但不访问；必需 HTML 失败时保留 Markdown 并说明阻塞，不声称完成。
