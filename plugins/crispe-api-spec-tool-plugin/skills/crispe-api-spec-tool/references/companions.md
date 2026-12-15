# Public skill reuse / 公开技能复用

Reviewed sources on 2026-12-14 / 2026-12-14 核查原始来源：
- https://github.com/anthropics/skills/tree/main/skills/mcp-builder
- https://github.com/wshobson/agents/tree/main/plugins/documentation-generation/skills/openapi-spec-generation
- https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/tree/main/skills/tool-design

Read only the companion relevant to the task. Core workflow remains independent of companions.
仅加载任务相关参考，主流程不依赖其可用性。

mcp-builder provides a useful what/when/returns convention, outputSchema/structuredContent, actionable
errors and evaluations. Map its examples to the existing Kotlin/Spring AI stack; do not generate a new
MCP server or upgrade its SDK unless requested.
mcp-builder 可复用描述、输出、错误和评测；映射到当前栈，未请求不新建服务或升级 SDK。

openapi-spec-generation supports reusable components, design-first contracts and error/null clarity.
The existing debug console OAS 3.0 document should remain authoritative until an approved 3.1 migration;
2020-12 keywords are not automatically valid in OAS 3.0 Schema Objects.
OpenAPI 技能支持复用组件及设计优先；现有 OAS 3.0 在迁移获准前保持权威，不能直接塞入所有 2020-12 关键字。

tool-design helps audit selection ambiguity and bloated signatures. Its ServerName:tool_name convention
is host-specific, not a universal MCP requirement. Avoid renaming stable tool names or merging distinct
read/action behaviors simply to reduce tool count.
tool-design 用于歧义及参数膨胀审查；命名取决宿主，不为减工具数而破坏稳定名称或合并不同职责。

Official references take precedence for protocol facts / 协议事实以官方规范核实：
- https://modelcontextprotocol.io/specification/2025-06-18/server/tools
- https://docs.spring.io/spring-ai/reference/api/tools.html
- https://spec.openapis.org/oas/v3.1.1.html
- https://json-schema.org/draft/2020-12/json-schema-core.html

Online docs can describe newer framework versions. Verify the installed ToolDefinition/ToolCallback,
result converter and MCP server capabilities before producing runnable adapter code.
在线文档可能更新；输出可运行代码前核查本地实际 API 与转换、MCP 能力。


## Availability and missing-companion notice / 可用状态与缺失提示
Check only selected companions: host registry → configured project/user roots → optional
`~/.agents/skills/<name>/SKILL.md` or `~/.claude/skills/<name>/SKILL.md`. Expand home paths,
resolve symlinks, avoid unrelated directory scans and resolve helper scripts from the loaded skill.
只检查所选技能：注册表、配置根目录、可选常见路径；展开home、软链去重，不扫无关目录，脚本相对所加载技能解析。

- `available`: host can load it or local definition and needed references are readable.
  可用：可加载或本地定义及所需参考可读。
- `missing`: neither registry nor configured paths contain a readable definition.
  缺失：注册表及配置路径均无可读定义。
- `installed-but-unusable`: required helper/package/network/service fails; report the exact limitation.
  已安装但不可用：具体脚本/包/网络/服务失败；文件存在不证明可运行，重装不解决运行依赖。

Example notice (show only actually selected missing/unusable skills) / 提示模板（仅列实际所选缺失或不可用项）：

> `mcp-builder` is missing. Original source: [anthropics/skills](https://github.com/anthropics/skills),
> [definition](https://github.com/anthropics/skills/blob/main/skills/mcp-builder/SKILL.md).
> Companion-assisted MCP review/evaluation is unavailable; local schema/adapter work can continue.
> Installation is optional and requires an explicit request plus review of a fixed source revision,
> installer and destination. I have not installed or invoked it.
>
> 缺少 `mcp-builder`。原始来源：[anthropics/skills](https://github.com/anthropics/skills)，
> [定义](https://github.com/anthropics/skills/blob/main/skills/mcp-builder/SKILL.md)。
> 无法使用该协作技能做 MCP 评审/评测，本地契约工作可继续。安装可选，须明确请求并先审固定版本、
> 安装器及目标；当前未安装、未调用。

For explicit setup, provide a concrete command against the verified local checkout only after the
selected skill, immutable revision, reviewed files and approved destination are known. Source URLs
with main branches above are navigation/provenance links, not immutable install targets.
明确配置时，固定版本、已审文件、所选技能和目标核实后才给本地检出安装命令；main 链接非固定安装目标。

## Verified companion sources and boundary / 来源与插件边界

Same-plugin skills need no detailed companion notice. All entries below cross the plugin boundary, including same-repository plugins. Source links are provenance, not runtime loading or installation authorization.
同插件技能无需详细说明；下表均跨 plugin（包括同 repo），来源链接不是运行时加载或安装授权。

| Skill / 技能 | Role / 职责 | Repository / 仓库 | Definition / 定义 |
|---|---|---|---|
| `mcp-builder` | MCP tool contracts and evaluation / MCP 契约及评测 | [anthropics/skills](https://github.com/anthropics/skills) | [SKILL.md](https://github.com/anthropics/skills/blob/main/skills/mcp-builder/SKILL.md) |
| `openapi-spec-generation` | OpenAPI contract review / OpenAPI 契约评审 | [wshobson/agents](https://github.com/wshobson/agents) | [SKILL.md](https://github.com/wshobson/agents/blob/main/plugins/documentation-generation/skills/openapi-spec-generation/SKILL.md) |
| `tool-design` | Tool ambiguity review / 工具歧义审查 | [muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) | [SKILL.md](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/main/skills/tool-design/SKILL.md) |

Check selected skills once per session/revision: host registry/loader, then configured project/user skill roots. Resolve symlinks; loader absence alone does not mean uninstalled. Read selected local definitions and needed references; resolve helpers from the loaded skill, not sibling-plugin assumptions.
每会话/版本检查所选技能：注册表/加载器后查配置根目录，软链去重；未列出不等于未安装；先读定义及所需参考，脚本相对所加载技能，不假定兄弟插件路径。

Record `available`, `missing`, or `installed-but-unusable` with the actual limitation. File presence does not prove working dependencies. Before collaboration show selected missing/unusable items as `skill | status | original source | unavailable checks`, then continue feasible work without claiming a companion ran. Available skills need no reinstall.
区分可用、缺失、安装但不可用及具体原因，文件存在不证明依赖有效。协作前按固定四列提示缺失/不可用项，继续可做工作，不冒称已调用；可用无需重装。

Example: `<skill> | missing | <repository and definition links above> | <affected subtask>`. Explain that installation is optional and has not occurred; an explicit setup request requires review of an immutable source revision, required files, installer version and destination before providing a concrete local-checkout command. Never auto-install or update global copies.
提示示例同上，说明安装可选且尚未进行；明确配置请求先审固定版本、文件、安装器及目标，才给本地检出实际命令；不自动安装或更新全局。
