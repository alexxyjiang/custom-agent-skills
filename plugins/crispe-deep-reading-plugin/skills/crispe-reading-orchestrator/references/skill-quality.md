# Skill structure and bilingual review / 技能结构与双语审阅

## Structural gate / 结构门槛
Every suite skill uses exactly one substantive section in this order: `[Context]`, `[Role]`, `[Instruction]`, `[Specification]`, `[Performance]`, `[Example]`. Optional language/trust/behavior or completion subsections may remain; they must not replace, duplicate or reorder the six sections. Both languages must express actual content in each section, not just a translated heading. Check directory/name, semantic version/metadata consistency, full YAML parsing, discoverable links, and local references separately. The repository's `check_skill_quality.py` screens structural and pairing risks; regular contract tests still protect runtime/schema behavior.
每技能恰有一组实质六段，顺序如上；可保留语言/信任/行为或完成小节，不可代替、重复或乱序六段。每段两种语言都有实质内容，不只翻译标题；另查目录名、语义版本及 metadata 一致、完整 YAML、发现链接和本地引用。质量脚本筛结构和配对风险，常规契约测试仍保护运行/schema。

## Bilingual semantic gate / 双语含义门槛
Compare the two languages by obligations, not sentence count: role ownership, inputs/outputs, coverage, permissions/approval, prohibition, mandatory versus optional actions, fallback/exception boundaries, dependencies/concurrency, quantities/units, metrics and examples. Equivalent compression is acceptable only if no action, condition or scope is lost. Numbers may use Chinese words, list numbering may differ and quoted identifiers remain literal; each flagged difference needs a specific explanation, not a blanket waiver. A harmless paraphrase does not require literal translation. A mistranslated obligation must be corrected and re-reviewed.
按义务比较，不按句数：职责、输入输出、覆盖、权限/授权、否定、必须/可选、回退/例外、依赖并发、数量单位、指标和示例。压缩不丢动作/条件/范围才可接受。数字可用汉字、列表编号可不同、标识原样保留；疑点逐项解释，不整批豁免。无害改写不求逐字，义务错译须纠正再审。

Use actual reviewers for complex multi-file review, within the source-pool limits. Reports must list inspected files/sections, material differences and corrections; do not claim independent semantic review if one agent only generated translations. Semantic reviewers inspect all prose including preamble/examples and any new first-read rules, not just sections containing a keyword. Human acceptance and formal equivalence remain distinct from agent review.
多文件复杂审阅使用实际评论 Agent 并守来源池限，报告列实读文件/段、实质差异及纠正；单 Agent 只产翻译不称独立审阅。读全部正文含前言/示例及新首读规则，不只查关键词。人工验收、形式等价与 Agent 审阅分开。

## Fingerprinted review record / 指纹化审阅记录
Run `scripts/check_skill_quality.py <skills-root> --output <screen.json>`. Structural errors block completion; numerical/polarity/unpaired risks require review, not automatic translation rewrites. A private or repository `bilingual-review.json` records per skill whole-file SHA256, reviewer identity, notes and each six-section SHA256/verdict/reason; each current risk hash also needs a specific disposition. `--review <ledger> --require-reviewed` rejects missing or stale review, even when both languages are present. Keep the report's `semantic_certification: false`: the checker establishes that a review record matches these bytes, not that all meaning is mechanically proven identical. Revisions invalidate affected fingerprints and require renewed review; do not merely regenerate hashes and declare success.
先运行筛查；结构错误阻断，数字/否定/缺配对需审阅，不自动改译。审阅 JSON 逐技能记整文件哈希、评论身份、说明和六段哈希/结论/理由，当前各疑点哈希另有具体处理。require-reviewed 拒绝缺失/过期，即使双语都存在。保持 semantic_certification 为 false：仅证明审阅记录匹配字节，不是机械证明所有含义等价。修订失效相关指纹须重审，不能只重算哈希称通过。

Minimal review schema / 最小审阅格式：
```json
{"skills":{"skill-name":{"sha256":"actual-file-hash","reviewer":"actual-review-run-id","notes":"Actual coverage and residual limits","sections":{"Context":{"sha256":"actual-section-hash","verdict":"aligned","reason":"Compared role scope and input conditions"}},"risk_review":{"actual-risk-hash":"Specific reviewed explanation"}}}}
```
The snippet omits other sections for brevity; all six are required by the checker. A reviewer may leave a finding unresolved; keep status pending instead of signing aligned. A ledger is evidence of a reported review, not proof the agent ID was real; compare with real task receipts.
示意为简洁省略其余段，检查器实际要求全六段。未决则保留 pending，不签 aligned。台账只记录审阅声明，不证明 Agent 身份真实，需核任务回执。
