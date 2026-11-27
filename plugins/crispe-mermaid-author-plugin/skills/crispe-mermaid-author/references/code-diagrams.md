# Code Diagrams / 代码图按需规范

## Class-level calls / 类级调用

Use `(full.package) ClassName :: methodName`; allow line breaks between package/class/method and separate multiple methods with a line break plus `/`. Underline class, interface and method names with `<u>…</u>` where the renderer supports HTML. Omit `::` when a data/type node has no method. Functional/script projects use real modules/functions, not invented classes.
格式为 `(完整包名) 类名 :: 方法名`，包/类/方法可分行，多方法换行加 `/`；支持 HTML 时类/接口/方法用下划线。数据/类型无方法则省略 `::`；函数式/脚本使用真实模块/函数，不虚构类。

Verify packages/types/methods against inspected source definitions, imports or verified dependencies. Distinguish repository implementation, external interface, host code and teaching examples. Properties, callbacks, fields and methods retain their actual nature. A class may be split by responsibility; explicitly state that this does not add components or execution stages. Proposed names are marked tentative/new.
从源码定义、import 或已核实依赖确认包/类型/方法；区分仓库实现、外部接口、宿主和教学例。属性/callback/字段/方法如实标识；类按职责拆节点须说明不是新增组件/阶段。拟议名称标为暂名/新增。

For question-specific overlays, derive exclusive/shared/other categories from the current task, color by responsibility and use a short legend. Do not borrow unrelated project classifications. Short annotations may use `<b><i>…</i></b>`; quote and semantically break long edge labels where supported.
问题叠加图从当前任务定义专属/共享/其他分类，按职责着色并用短图例，不照搬其他项目；支持时短标注加粗斜体，长连线标签加引号并语义折行。

## Change overlay / 修改状态叠加

Use [colors.md](./colors.md) as the single palette source. Existing/added/modified/removed/untouched-external states map to royalblue/seagreen/goldenrod/tomato/ivory. Apply status by responsibility, not the entire file. Planned changes to an external library are modified and include ownership; removed logic does not imply deleting its class. Auxiliary plum/azure are not new semantic states.
色表为唯一配色来源；现存/新增/修改/删除/未改外部分别 royalblue/seagreen/goldenrod/tomato/ivory。按职责而非整文件标状态；外库计划修改用修改色并注明归属，删除逻辑不代表删类。辅助 plum/azure 不增加语义状态。

The caller decides whether compact/detailed views are required and supplies evidence and mappings. Keep legends short; detailed policy lives here, not repeated in generated prose.
调用方决定是否需要简/详图并提供证据与对应关系；图例简短，详细规则不重复塞入产物。

## Teaching example / 教学示例

The following is illustrative and does not claim these modules exist in a target repository.
下例仅示意，不声明目标仓库存在这些模块。

```mermaid
%%{init: {"fontFamily": "Iosevka Aile, Noto Sans CJK SC, sans-serif", "theme": "base", "themeVariables": {"fontFamily": "Iosevka Aile, Noto Sans CJK SC, sans-serif", "edgeLabelBackground": "plum", "clusterBkg": "azure"}, "flowchart": {"htmlLabels": true, "curve": "rounded"}}}%%
flowchart TD
    Entry["Existing entry<br/>现有入口"] --> Change["Modified orchestration<br/>修改编排"]
    Change --> New["New adapter<br/>新增适配层"]
    New --> External["Untouched dependency<br/>未改外部依赖"]
    Old["Removed logic<br/>删除逻辑"] -.-> Change
    classDef existing fill:royalblue,stroke:royalblue,color:white;
    classDef added fill:seagreen,stroke:seagreen,color:white;
    classDef modified fill:goldenrod,stroke:goldenrod,color:black;
    classDef removed fill:tomato,stroke:tomato,color:black;
    classDef external fill:ivory,stroke:gray,color:black;
    class Entry existing;
    class Change modified;
    class New added;
    class Old removed;
    class External external;
```

**Class-label teaching fragment / 类标签教学片段:**

```mermaid
%%{init: {"fontFamily": "Iosevka Aile, Noto Sans CJK SC, sans-serif", "themeVariables": {"fontFamily": "Iosevka Aile, Noto Sans CJK SC, sans-serif"}, "flowchart": {"htmlLabels": true, "curve": "rounded"}}}%%
flowchart LR
    Parse["(example.input)<br/><u>Parser</u><br/>:: <u>parse</u>"] --> Store["(example.storage)<br/><u>Store</u><br/>:: <u>save</u>"]
```

Replace illustrative identifiers with verified target identifiers before using this as a repository diagram.
用作仓库图前将教学标识替换为已核实目标标识。
