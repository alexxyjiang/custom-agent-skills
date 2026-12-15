# Framework and protocol adapters / 框架与协议适配

## Local Spring AI / 本地工具
Load canonical input schema into ToolDefinition when creating a callback. Method-backed callbacks may
still execute existing methods. Preserve ToolContext injection outside schema arguments. Wrap invocation
with mature JSON Schema validation and validate the final serialized converter output. Verify builder
APIs against the installed Spring AI version; @Tool alone is not proof of outputSchema enforcement.
注册时使用规范输入 schema，方法执行复用原实现；ToolContext 独立注入；成熟校验器验证参数及最终输出；
核查实际版本，@Tool 不代表输出已校验。

Code-first exception: if Kotlin DTOs/annotations are the approved source, export their schemas through
one pinned generator and derive all protocol projections from those exports. CI detects drift.
受控 code-first 例外：DTO/注解作为批准来源，固定生成器导出并派生所有协议，CI 检查漂移。

## MCP
Expose metadata with name/description/inputSchema/outputSchema. Server must return structuredContent
that satisfies outputSchema and can additionally serialize text for older clients. Keep protocol errors
separate from execution failures; define any typed error result in the output contract. Tool annotations
are hints, not authorization. Native MCP is separate from local Spring AI tool callbacks.
MCP 元数据含输入输出；结构化结果符合契约，兼容文本；分清协议/执行错误，annotations 非权限；本地 callback 非 MCP 服务。

## HTTP OpenAPI
Use OAS 3.1 for new 2020-12 contracts. Reuse schemas for body/result; explicit mapping handles GET query
parameters, POST body, IDs, errors and security. Server injects principal and request context. Do not
invent HTTP paths for library-only tools; propose them and label them as adapter design.
新 2020-12 使用 OAS 3.1；显式映射 query/body/错误/认证，服务端注入身份；纯 library 路径仅作设计，不虚构已存在。

## Provider adaptation / 模型提供商
Strict tool-input modes and JSON Schema dialect subsets vary. Nullable optional inputs may require a
provider projection with required nullable fields. Keep omission semantics through tested conversion;
additionalProperties=false and strict modes constrain shapes, not workflow correctness.
严格模式/子集不同；可选字段可能需可空必需投影，保留缺失语义；严格结构不保证流程正确。
