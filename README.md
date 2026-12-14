# custom-agent-skills

My custom agent skills, published two ways from one source of truth:

- as a **Claude Code plugin marketplace** (`plugins/`), and
- as a plain **[`npx skills`](https://vercel.com/docs/agent-resources/skills)** skill repo (`skills/`).

Each skill is authored once inside its plugin under `plugins/<plugin-name>/skills/<skill-name>/SKILL.md`.
The top-level `skills/` directory is a set of symlinks into those same files, so both
install paths always stay in sync -- there's nothing to keep manually updated.

```
.
├── .claude-plugin/
│   └── marketplace.json          # Claude Code marketplace manifest
├── plugins/
│   └── <plugin-name>/
│       ├── .claude-plugin/
│       │   └── plugin.json
│       └── skills/
│           └── <skill-name>/
│               └── SKILL.md      # source of truth
└── skills/
    └── <skill-name> -> ../plugins/<plugin-name>/skills/<skill-name>  # symlink
```

## Install via Claude Code plugin

```
/plugin marketplace add alexxyjiang/custom-agent-skills
/plugin install <plugin-name>@custom-agent-skills
```

See `.claude-plugin/marketplace.json` for the list of available plugins.

## Install via `npx skills`

```bash
# install a specific skill
npx skills add alexxyjiang/custom-agent-skills --skill <skill-name>

# install all skills
npx skills add alexxyjiang/custom-agent-skills --skill '*'

# target a specific agent (claude-code, cursor, codex, etc.)
npx skills add alexxyjiang/custom-agent-skills --skill <skill-name> -a claude-code
```

See `skills/` for the list of available skill names.

## Deep-reading entry / 深度阅读入口

`crispe-deep-reading-plugin` (3.0.0) covers papers, documents and mixed sources. `crispe-reading-router` selects a direct analyst for simple single sources or one general `crispe-reading-orchestrator` for collections/complex tasks. Existing C0–C3 payloads and v1 bundles remain compatible. The plugin was renamed from `crispe-deep-paper-reading-plugin`; role names are below. Installed copies are not automatically migrated. The five-route flow was accepted with a mixed-source dual-pool amendment; role handoffs, efficiency targets and validation are included in 3.0.0.
`crispe-deep-reading-plugin`（3.0.0）覆盖论文、文档及混合。router 为简单单来源选择直接分析师，为集合/复杂任务选择唯一通用编排。C0–C3 载荷和 v1 保持兼容；插件原名为 `crispe-deep-paper-reading-plugin`，职责名如下，安装副本不自动迁移。五动线已按混合双池修订获准，3.0.0 纳入角色交接、提效目标和验证。

| Current skill / 当前技能 | Responsibility / 职责 | Former name / 原名 |
|---|---|---|
| `crispe-reading-router` | Pre-C0 entry and material routing / C0 前入口与材料路线 | `crispe-deep-reading` |
| `crispe-reading-orchestrator` | One lead for complex paper/document/mixed C0–C3 / 复杂论文/文档/混合的统一编排 | `crispe-deep-paper-reading` |
| `crispe-paper-analyst` | Individual full-paper appraisal / 单篇论文全文评估 | unchanged / 不变 |
| `crispe-document-analyst` | Non-paper source-native appraisal / 非论文来源原生评估 | new / 新增 |
| `crispe-evidence-linker` | Cross-source typed evidence and navigation / 跨来源证据关系及导航 | `crispe-paper-cross-link` |
| `crispe-perspective-reviewer` | Reasoned perspective review / 指定视角说理评论 | unchanged / 不变 |
| `crispe-reading-site-writer` | Reading website and HTML deck authoring / 阅读站点与演示写作 | `crispe-slides-writer` |
| `crispe-reading-pdf-exporter` | Verified reading-deck PDF export / 已验阅读演示 PDF 导出 | `crispe-slides-to-pdf` |

```text
/plugin install crispe-deep-reading-plugin@custom-agent-skills
npx skills add alexxyjiang/custom-agent-skills --skill crispe-reading-router
```

Five-route walkthrough: [单篇论文／论文集合／简单文档／复杂文档／复杂混合](plugins/crispe-deep-reading-plugin/skills/crispe-reading-router/references/scenarios.md).

3.0.0 working handoffs and role completion: [handoffs-and-efficiency.md](plugins/crispe-deep-reading-plugin/skills/crispe-reading-orchestrator/references/handoffs-and-efficiency.md). Pure analysis ≤5 workers; mixed paper/document pools each ≤5,total ≤10; reviewers reuse existing identities. Measured cache-specific efficiency and limits: [efficiency-results.md](plugins/crispe-deep-reading-plugin/skills/crispe-reading-site-writer/evals/efficiency-results.md).
3.0.0 交接和逐角色验收见上述契约；纯分析≤5，混合双池各≤5共≤10、评论复用；提效实测及不可外推的范围见记录。
