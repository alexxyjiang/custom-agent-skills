# Discovery worked example / Discovery 接口样例

## Evidence and status / 证据及状态
Based on inspected buyer-discovery-agent local Spring AI methods getCurrentDateTime and searchListings
on 2026-12-14. This package defines PROPOSED canonical contracts; it does not migrate the application,
start MCP servers, change tool names or establish runtime output validation.
基于该日检查的本地 Spring AI 方法；本包为拟议规范契约，不代表应用迁移、MCP 服务或输出校验已完成。

## getCurrentDateTime
`assets/date-time.contract.json` is the only sample authority: description, input/output and examples.
Optional timeZone accepts a string or null, matching the nullable method; ToolContext is absent.
Client timezone precedes the tool argument, then explicit UTC fallback. Current time is read by the
server clock, never accepted as a model argument. The sample closes input/output objects as a contract
migration choice; actual annotated callbacks have not been proven to reject unknown fields.
日期样例为唯一来源，可选/可空时区符合方法；无 ToolContext；客户端时区优先，UTC 明确回退；当前时间由时钟生成；
关闭对象是迁移设计，不能声称当前注解已拒绝额外字段。

Output is the direct CurrentDateTimeResult, not an AgentX element envelope. The shopping HTTP wrapper
returns {type: currentDateTimeContext, content: result}; the OpenAPI projection models this separately.
MCP outputSchema describes the direct result; structuredContent must equal that result after validation.
输出为直接结果；shopping HTTP 的 element 包装独立映射；MCP 结构化结果使用同一直接结果契约。

Result semantics: currentInstant/localDateTime/timeZone are one snapshot; festivals span [-5,+45]
civil days, sorted by actual date. daysUntil is signed, no timing field. productKeywords are <=10 unique
lowercase words in alphabetical order, common knowledge rather than live trends. Region/calendar and
estimated markers survive adapters. UTC is not inferred physical location. Gregorian/calendar
calculations cover 2000-2099; published regional corrections cover 2026-2027.
结果语义保留时间快照、窗口、日期差、关键词、地区与预测；时区非实体位置；支持年份和公告校正分开。

The synthetic example is a structural fixture with placeholder timezone counts, not a real tool response.
Validate timestamp/offset/chronology/keywords separately from JSON shape. Updating optional output
fields should leave FTL unchanged unless model interpretation changes.
合成示例仅结构测试，计数为占位；另测语义不变量；可选字段通常不改 FTL。

## searchListings
`assets/search-listings.subset.contract.json` is a bounded DESIGN example for category/price histograms
and basic listing filters; do not deploy it as the complete schema. Current production method also accepts
categoryIds, shipping flags, sold/sort controls, offsets, native sortOrder, aspects, fitment,
authenticity, exact condition IDs and relaxation. Use the actual registered definitions and installed
native enums to migrate these, not guessed field lists or copied stale examples.
搜索样例是有界设计子集，生产还有类别、物流、排序、属性、车型、认证、condition IDs 和放宽等；迁移须核查真实注册枚举。

maxResults=0 requires histograms. Positive maxResults yields listing candidates; histogram selectors
request statistics, not filters. ToolContext interaction is runtime-only and required for actual search.
Code enforces histogram feature flag/quota, filter compatibility and groupKey provenance. Full native
responses/candidates stay internal; model-facing result is DiscoverySearchSummaryElement with content.
零数量须 histogram，选择器非过滤；运行时 context 必须；配额/过滤/来源由代码；模型仅见摘要封装。

An explicit holiday gift price check can use festival keywords for at most two histogram calls before
questions, retaining new-only and under-$100 filters. Schema validity does not guarantee this sequence;
use runtime state gates for a hard requirement and real model trajectory tests for selection behavior.
节日关键词可支撑首轮两次分布查询并保留新品/预算；流程强制由状态门禁，模型选择须轨迹评测。

## Minimal FTL / 最小提示词
```text
Use a supplied current-turn date snapshot; call getCurrentDateTime only when it is absent and needed.
For explicit live price checks, inspect grounded category/price distributions before recommending.
Preserve all buyer filters. Report unavailable data rather than inventing it.
```
Do not duplicate parameter schemas or output field catalogs in the prompt. If a new field changes the
meaning of estimates/source precedence, amend only the relevant semantic rule.
不复制完整参数与字段；仅在预测/来源语义变化时修改相应规则。

## Validation evidence / 验证层级
The skill package can prove schema/example/export consistency. Application-level callback validation,
HTTP/MCP round trips and live search are separate future checks; do not report them as passed merely
because export_contract.py succeeds.
本包仅证明 schema/示例/导出一致；实际 callback、协议和搜索须另行验证，不由导出成功推断。
