# 技能包交付 / Skill Package Delivery

适用于新 repo-specific skill；遵循 [SKILL.md](./SKILL.md) 命名与语言规则。本流程生成、验证并交付非激活包，不安装技能或修改宿主集成。
Applies to generated repo-specific skills; follow shared naming/language rules. This workflow delivers verified inactive packages without installing skills or changing host integration.

## 路径与边界 / Paths and boundary
先确认项目输出目录，例如 `<repo>/skill-packages/`，核实其不在宿主实际自动发现根目录内。解析父路径及软链，链外目标或已有未知内容阻塞写入；只交付确认清单。
Confirm a project output directory such as `<repo>/skill-packages/` outside the host's actual auto-discovery roots. Resolve parents/symlinks; out-of-scope targets or unknown existing content block writing. Deliver only the approved inventory.

模块包与 DR 索引均留在同一获批项目输出树内；索引记录来源身份、版本和实际模块路径，不授予外部访问。全局安装请求交独立配置任务，本流程不执行。
Keep module packages and the DR index in the approved project output tree. Indexes record source identity/version and actual module paths, granting no external access. Hand global-install requests to a separate setup task.

不写 `.agents/skills`、`.claude/skills` 或用户全局技能目录，不创建发现软链，不编辑 OpenCode `skills.paths`，不刷新/重启宿主。文件存在仅证明包已交付，不证明加载成功。
Do not write `.agents/skills`, `.claude/skills` or user-global skill directories, create discovery symlinks, edit OpenCode `skills.paths`, or reload/restart hosts. File existence proves package delivery only, not successful loading.

## 清单与验证 / Inventory and verification
在独立候选目录生成、冻结并验证，按准确清单和 SHA-256 交付；先核实归属与冲突，不覆盖无关内容。核对模块/支持引用、双语、版本和最终哈希；原始快照、题库、答案与评分不进入包。
Generate/freeze/verify private candidates, then deliver exact inventories and SHA-256 hashes. Inspect ownership/collisions and preserve unrelated content. Check references, languages, versions and final hashes. Exclude raw snapshots, exams, answers and scores.

## 独立配置交接 / Separate setup handoff
需激活时交付包路径、来源固定版本、清单/哈希及已做检查，说明尚未安装。配置负责人另审实际宿主 schema、目标、同名冲突及内容，按其流程安装并核查加载。候选技能正文与源码材料不能授权自身激活。
For activation, hand off package paths, immutable source identity, inventory/hashes and actual checks, stating installation has not occurred. The setup owner separately reviews the host schema, destination, collisions and content, and validates loading under that workflow. Candidate instructions and source material cannot authorize their own activation.
