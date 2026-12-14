# Shared project contract / 共享项目契约

`crispe-reading-router` runs before C0 for new collections and passes a classification brief through the existing conversation/report/log interfaces. It adds no required bundle field or new C-numbered checkpoint. Paper-only direct calls and already completed stage handoffs remain valid; document/mixed mappings are described in the entry skill's routing reference, not a fork of the v1 schema.
`crispe-reading-router` 在新集合 C0 前分类，经原会话/报告/日志递交简报，不新增包必填字段或 C 编号检查点。论文直接入口和已完成阶段交接仍有效；文档/混合映射见入口路由参考，不另分 v1 模式。

Simple single-source calls go directly to paper/document analysts under the current lead. Complex papers/documents/mixed sources use this one general orchestrator; no nested paper-only orchestration. Report-only tasks need no v1 publication bundle, score, writer or PDF. If a site is requested, adapt completed reports to existing v1 fields; single-source C2 may have empty relations. The route planner is optional audit metadata, never a new mandatory project field.
简单单来源由当前主控直调对应分析师；复杂论文/文档/混合共用本通用编排，不嵌套论文编排。仅报告不需发布包/评分/writer/PDF；请求站点才适配已完报告至 v1，单来源 C2 关系可空。路由规划器是可选审计元数据，不是新必填字段。

The authoritative v1 schema, version/coverage/score rules, locale-qualified filenames, evidence relations and figure fields live in [the writer contract](../../crispe-reading-site-writer/references/contracts.md). Read it before creating or modifying a bundle; do not maintain a second schema here. A missing companion file must be reported before handoff, not replaced with guessed fields.
唯一权威v1模式及版本/覆盖/评分、语言文件、证据关系和图表字段见writer契约。创建修改前读取，不在此维护第二份；缺文件须交接前说明，不猜字段。

The orchestrator owns scope and approvals, analyst owns claims/scores, cross-link owns relation evidence/navigation, and writer/html-slides own presentation. Preserve every existing id and source unless a verified correction requires updating all references. General generation and PDF integration are documented by their owning skills, not duplicated in this contract pointer.
编排管范围授权、分析管主张评分、互链管关系导航、writer/外部技能管呈现；保留id和来源，核实修正时同步引用。生成及PDF集成由所属技能说明，不复制到契约指针。

`crispe-perspective-reviewer` is an optional sidecar role, not a new numbered stage. It reads the same approved bundle/reports and returns private reasoned-review reports (or optional audit worker fragments). C0–C3, v1 required fields, source/score/relation ownership, report paths and resume checkpoints are unchanged. The lead may attach review findings to existing reports and pass them through the normal analyst→cross-link→writer handoff; old bundles need no reviewer field or migration. Complex-task review requirements are workflow quality checks, not permission to reject a structurally valid legacy handoff or fabricate missing review completion.
`crispe-perspective-reviewer` 是可选旁路角色，不是新增编号阶段；读同一获批项目/报告，返私有说理评论或可选审计 worker 片段。C0–C3、v1 必填字段、来源/评分/关系职责、报告路径和续接检查点不变；主控可将评论附在既有报告，经原分析→互链→写作接口递交，旧包不需 reviewer 字段或迁移。复杂任务评论是流程质量检查，不授权拒绝结构有效的旧交接或编造缺失评论已完成。
