# Flow Examples / 流程图按需示例

Migrated from architect QUICK-MODE.md. These illustrate authoring, not facts about a target repository; replace stages with inspected evidence and follow the shared baseline. The caller owns diagram timing/count, domain semantics and placement.
迁自架构 Quick；示例展示编写方式，不代表目标仓库事实。阶段替换为已检查证据，并应用共享基线；时机/数量、业务语义及位置由调用方负责。

## Request flow / 请求流程

```mermaid
%%{init: {"fontFamily": "Iosevka Aile, Noto Sans CJK SC, sans-serif", "themeVariables": {"fontFamily": "Iosevka Aile, Noto Sans CJK SC, sans-serif"}, "flowchart": {"htmlLabels": true, "curve": "rounded"}}}%%
flowchart TD
    Input["Input / 输入"] --> Entry["Entry point / 入口"]
    Entry --> Validate["Normalize and validate / 标准化与校验"]
    Validate --> Process["Service, workflow or worker / 服务、工作流或工作进程"]
    Process --> Output["Output model or storage / 输出模型或存储"]
```

## Pipeline / 流水线

```mermaid
%%{init: {"fontFamily": "Iosevka Aile, Noto Sans CJK SC, sans-serif", "themeVariables": {"fontFamily": "Iosevka Aile, Noto Sans CJK SC, sans-serif"}, "flowchart": {"htmlLabels": true, "curve": "rounded"}}}%%
flowchart TD
    Events["Activity Parquet / 行为 Parquet"] --> Clean["Normalize; drop invalid events / 标准化并丢弃无效事件"]
    Catalog["Item vectors / 商品向量"] --> Join["Join by item_id / 按 item_id 关联"]
    Clean --> Join
    Join --> Cache["Prepared cache + manifest / 准备缓存及清单"]
    Cache --> Replay["Partition/sort by user; replay / 按用户分区排序并回放"]
    Previous["Optional previous checkpoint / 可选前序检查点"] --> Replay
    Replay --> States["User states + checkpoint / 用户状态及检查点"]
    States --> Summary["Validate counts; completion summary / 校验计数并写完成汇总"]
```

Represent applicable decisions with diamonds and labeled outcomes. Preserve optional/required input distinctions and result-changing error/drop branches. Use evidence-backed values supplied by the caller for loop/threshold labels. A plain-text arrow chain may supplement a diagram or provide an explicitly requested fallback; report it as text, not rendered Mermaid.
适用的决策用菱形及结果标签，保留可选/必需输入区别和改变结果的错误/丢弃分支；循环/阈值标签使用调用方提供的有依据数值。纯文本箭头链可补充或按明确要求替代图表，如实标为文字而非已渲染 Mermaid。
