# Approved Colors / 获准颜色

## Selection rules / 选择规则

Use the union of the predefined palette and the user-approved optional tables below. Write explicit Mermaid/CSS/config color values as lowercase web names, never hex, RGB or mixed-case spellings. HEX/RGB in this reference are lookup metadata only. No additional alias (such as grey), numeric variation or new named color is automatically approved.
使用预定义色表与下方用户获准备选表的并集。Mermaid/CSS/配置显式颜色写小写 web 名称，不写 HEX、RGB 或混合大小写。参考中的 HEX/RGB 仅查值；其他别名（如 grey）、数值变体和新名称不自动获准。

Optional means available when useful, not required in each diagram. Preserve the established change-state mapping unless the user explicitly confirms a different mapping. For generic architecture/group/edge styles choose by actual purpose and legibility; the optional tables add choices, not new semantic categories or a mandatory gradient. Any new color outside this union requires discussion and confirmation before use. If a color mapping is unclear, ask one focused question.
备选表示有用时可选，不要求每图使用。修改状态保留已有映射，用户明确确认其他映射时才调整。普通架构/分组/连线按目的和可读性选色；扩表不增加语义分类，不强制渐变。并集之外新色使用前须讨论确认，颜色映射不明一次问一个明确问题。

Inspect text/background/line contrast in the actual target view. Do not use color as the only way to communicate a semantic state: labels/legend preserve its meaning. Mermaid-generated default colors are renderer-owned until explicitly configured; disclose that distinction instead of claiming every generated CSS color was palette-audited.
在实际目标视图核对文字/背景/连线对比度；语义状态同时用标签/图例说明，不只靠色。未显式配置的 Mermaid 默认色属于渲染器，区分说明，不声称所有生成 CSS 色已审计。

List palettes in this order: predefined, blue, yellow, white, other available. Within each palette sort by lowercase web name alphabetically. Keep each color's lookup row only in its first palette; later palettes omit duplicates. Semantic role mappings may reference a color without duplicating its lookup row.
色表按预定义、蓝色、黄色、白色、其他可用顺序排列；各表内按小写 web 名称字母序排序。每个颜色查值行仅在首次出现的表保留，后表去重；语义角色映射可引用颜色，不重复查值行。

When adjusting colors, require a contrast ratio of at least **1.1459:1** for each foreground/background pair whose visual distinction matters: text against fill, lines/borders against their background, and adjacent fills intended to be distinguishable. This is a pairing constraint, not a requirement that every two palette colors contrast. Compute WCAG sRGB relative luminance: normalize each channel to c in [0,1]; linearize with c/12.92 when c <= 0.04045, otherwise ((c+0.055)/1.055)^2. L = 0.2126 R + 0.7152 G + 0.0722 B; ratio = (max(L1,L2)+0.05)/(min(L1,L2)+0.05). Compare the unrounded value to 1.1459. For transparency use the final composited colors on the actual background. If the background is unknown, resolve it before claiming a pass; choose another approved pairing for failures or discuss a required mapping change.
调色时，需要视觉区分的每组前景/背景对比度不得低于 **1.1459:1**，包括文字与填充、线条/边框与背景、需区分的相邻填充。这是配对约束，不要求色表任意两色均达标。按 WCAG sRGB 相对亮度计算：通道归一为 [0,1] 的 c；c <= 0.04045 时用 c/12.92，否则 ((c+0.055)/1.055)^2 线性化；L = 0.2126 R + 0.7152 G + 0.0722 B；比值 = (max(L1,L2)+0.05)/(min(L1,L2)+0.05)。用未四舍五入值比较 1.1459；有透明度时使用实际背景上的最终合成色。背景未知先查清再声称通过；不达标时换获准配对，必需映射的调整先讨论。

## Predefined palette / 预定义色表

| Web name / 网页名称 | HEX (lookup only / 仅查值) | RGB (lookup only / 仅查值) |
| --- | --- | --- |
| `azure` | `F0FFFF` | `240, 255, 255` |
| `black` | `000000` | `0, 0, 0` |
| `goldenrod` | `DAA520` | `218, 165, 32` |
| `gray` | `808080` | `128, 128, 128` |
| `ivory` | `FFFFF0` | `255, 255, 240` |
| `plum` | `DDA0DD` | `221, 160, 221` |
| `royalblue` | `4169E1` | `65, 105, 225` |
| `seagreen` | `2E8B57` | `46, 139, 87` |
| `tomato` | `FF6347` | `255, 99, 71` |
| `white` | `FFFFFF` | `255, 255, 255` |

### Semantic roles / 语义角色

| Role / 用途 | Fill / 填充 | Text / 文字 | Stroke / 描边 |
| --- | --- | --- | --- |
| Existing / 现存 | `royalblue` | `white` | `royalblue` |
| Added / 新增 | `seagreen` | `white` | `seagreen` |
| Modified / 修改 | `goldenrod` | `black` | `goldenrod` |
| Removed / 删除逻辑 | `tomato` | `black` | `tomato` |
| Untouched external / 未改外部 | `ivory` | `black` | `gray` |

Auxiliary edge-label background: plum. Pale groups/backgrounds: azure. These do not add change states. Existing gray strokes and white/black text are also approved. Keep legends short.
辅助连线标签背景 plum，浅色分组/背景 azure，不增加修改状态。原有 gray 描边和 white/black 文字同属获准颜色；图例简短。

## Blue palette / 蓝色色表

| Web name / 网页名称 | HEX (lookup only / 仅查值) | RGB (lookup only / 仅查值) |
| --- | --- | --- |
| `blue` | `0000FF` | `0, 0, 255` |
| `cornflowerblue` | `6495ED` | `100, 149, 237` |
| `darkblue` | `00008B` | `0, 0, 139` |
| `deepskyblue` | `00BFFF` | `0, 191, 255` |
| `dodgerblue` | `1E90FF` | `30, 144, 255` |
| `lightblue` | `ADD8E6` | `173, 216, 230` |
| `lightskyblue` | `87CEFA` | `135, 206, 250` |
| `lightsteelblue` | `B0C4DE` | `176, 196, 222` |
| `mediumblue` | `0000CD` | `0, 0, 205` |
| `midnightblue` | `191970` | `25, 25, 112` |
| `navy` | `000080` | `0, 0, 128` |
| `powderblue` | `B0E0E6` | `176, 224, 230` |
| `skyblue` | `87CEEB` | `135, 206, 235` |
| `steelblue` | `4682B4` | `70, 130, 180` |

## Yellow palette / 黄色色表

Yellow is an optional peer of blue, using the same selection, naming, contrast and semantic-preservation rules.
黄色是与蓝色同级的备选，遵循相同选择、命名、对比度及语义保留规则。

| Web name / 网页名称 | HEX (lookup only / 仅查值) | RGB (lookup only / 仅查值) |
| --- | --- | --- |
| `darkkhaki` | `BDB76B` | `189, 183, 107` |
| `gold` | `FFD700` | `255, 215, 0` |
| `khaki` | `F0E68C` | `240, 230, 140` |
| `lemonchiffon` | `FFFACD` | `255, 250, 205` |
| `lightgoldenrodyellow` | `FAFAD2` | `250, 250, 210` |
| `lightyellow` | `FFFFE0` | `255, 255, 224` |
| `moccasin` | `FFE4B5` | `255, 228, 181` |
| `palegoldenrod` | `EEE8AA` | `238, 232, 170` |
| `papayawhip` | `FFEFD5` | `255, 239, 213` |
| `peachpuff` | `FFDAB9` | `255, 218, 185` |
| `yellow` | `FFFF00` | `255, 255, 0` |

## White palette / 白色色表

| Web name / 网页名称 | HEX (lookup only / 仅查值) | RGB (lookup only / 仅查值) |
| --- | --- | --- |
| `aliceblue` | `F0F8FF` | `240, 248, 255` |
| `antiquewhite` | `FAEBD7` | `250, 235, 215` |
| `beige` | `F5F5DC` | `245, 245, 220` |
| `floralwhite` | `FFFAF0` | `255, 250, 240` |
| `ghostwhite` | `F8F8FF` | `248, 248, 255` |
| `honeydew` | `F0FFF0` | `240, 255, 240` |
| `lavenderblush` | `FFF0F5` | `255, 240, 245` |
| `linen` | `FAF0E6` | `250, 240, 230` |
| `mintcream` | `F5FFFA` | `245, 255, 250` |
| `mistyrose` | `FFE4E1` | `255, 228, 225` |
| `oldlace` | `FDF5E6` | `253, 245, 230` |
| `seashell` | `FFF5EE` | `255, 245, 238` |
| `snow` | `FFFAFA` | `255, 250, 250` |
| `whitesmoke` | `F5F5F5` | `245, 245, 245` |

## Other available palette / 其他可用色表

| Web name / 网页名称 | HEX (lookup only / 仅查值) | RGB (lookup only / 仅查值) |
| --- | --- | --- |
| `aquamarine` | `7FFFD4` | `127, 255, 212` |
| `crimson` | `DC143C` | `220, 20, 60` |
| `limegreen` | `32CD32` | `50, 205, 50` |
| `silver` | `C0C0C0` | `192, 192, 192` |
| `violet` | `EE82EE` | `238, 130, 238` |

All extensions are optional. The union now contains 54 unique names. These tables do not establish a universal background or replace original paper figure colors.
扩展全部为备选。并集现共 54 个唯一名称，不设统一背景，不替换论文原图色彩。
