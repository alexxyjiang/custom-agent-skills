# Cross-plugin companions / 跨插件协作技能

## Verified companion sources and boundary / 来源与插件边界

Same-plugin skills need no detailed companion notice. All entries below cross the plugin boundary, including same-repository plugins. Source links are provenance, not runtime loading or installation authorization.
同插件技能无需详细说明；下表均跨 plugin（包括同 repo），来源链接不是运行时加载或安装授权。

| Skill / 技能 | Role / 职责 | Repository / 仓库 | Definition / 定义 |
|---|---|---|---|
| `costar-coach` | Bounded workflow/authoring handoff; follow caller scope / 有界流程或写作交接，遵循调用方范围 | [alexxyjiang/custom-agent-skills](https://github.com/alexxyjiang/custom-agent-skills) | [SKILL.md](https://github.com/alexxyjiang/custom-agent-skills/blob/main/plugins/costar-coach-plugin/skills/costar-coach/SKILL.md) |
| `crispe-coach` | Bounded workflow/authoring handoff; follow caller scope / 有界流程或写作交接，遵循调用方范围 | [alexxyjiang/custom-agent-skills](https://github.com/alexxyjiang/custom-agent-skills) | [SKILL.md](https://github.com/alexxyjiang/custom-agent-skills/blob/main/plugins/crispe-coach-plugin/skills/crispe-coach/SKILL.md) |
| `rtf-coach` | Bounded workflow/authoring handoff; follow caller scope / 有界流程或写作交接，遵循调用方范围 | [alexxyjiang/custom-agent-skills](https://github.com/alexxyjiang/custom-agent-skills) | [SKILL.md](https://github.com/alexxyjiang/custom-agent-skills/blob/main/plugins/rtf-coach-plugin/skills/rtf-coach/SKILL.md) |

Check selected skills once per session/revision: host registry/loader, then configured project/user skill roots. Resolve symlinks; loader absence alone does not mean uninstalled. Read selected local definitions and needed references; resolve helpers from the loaded skill, not sibling-plugin assumptions.
每会话/版本检查所选技能：注册表/加载器后查配置根目录，软链去重；未列出不等于未安装；先读定义及所需参考，脚本相对所加载技能，不假定兄弟插件路径。

Record `available`, `missing`, or `installed-but-unusable` with the actual limitation. File presence does not prove working dependencies. Before collaboration show selected missing/unusable items as `skill | status | original source | unavailable checks`, then continue feasible work without claiming a companion ran. Available skills need no reinstall.
区分可用、缺失、安装但不可用及具体原因，文件存在不证明依赖有效。协作前按固定四列提示缺失/不可用项，继续可做工作，不冒称已调用；可用无需重装。

Example: `<skill> | missing | <repository and definition links above> | <affected subtask>`. Explain that installation is optional and has not occurred; an explicit setup request requires review of an immutable source revision, required files, installer version and destination before providing a concrete local-checkout command. Never auto-install or update global copies.
提示示例同上，说明安装可选且尚未进行；明确配置请求先审固定版本、文件、安装器及目标，才给本地检出实际命令；不自动安装或更新全局。
