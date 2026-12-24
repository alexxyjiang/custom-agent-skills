# Presentation navigation / 演示导航

## Layout / 布局
Use the supplied GPU presentation screenshots as visual reference: light horizontal toolbars, quiet borders, compact buttons, theme-matched pressed states and generous content space. Keep local fonts and original evidence intact. Reveal owns stage scaling; both bars remain clickable within its 1600×900 stage.
采用用户 GPU 演示截图风格：浅色横向工具栏、轻边框、紧凑按钮、主题选中态及内容留白；保留本地字体与原证据。Reveal 管理1600×900画布等比缩放，上下栏均可真实点击。

Top left: linked deck title returning to the collection and current chapter/source. Top right, in order: elapsed clock → Autoplay → duration selector → autoplay countdown → Theme → Language (only for multilingual output). Both clocks begin with ⏱️; clocks and selector have localized accessible names but no visible labels or shortcuts. Elapsed uses theme ink; countdown uses FireBrick. Duration options remain 5s / 15s / 30s / 1min. The countdown is hidden when autoplay is off; hold reasons appear in the bottom status region.
顶部左侧为返回集合的演示标题与当前章节/来源。右侧依序：经过时间→自动播放→时长列表→自动播放倒计时→主题→语言（仅多语言生成）。两个时钟以⏱️开头；时钟/列表有本地化无障碍名称，无可见标签/快捷键。经过时间用主题文字色，倒计时用FireBrick；时长保留5s/15s/30s/1min。自动播放关闭隐藏倒计时，等待原因显示在底部状态区。

Bottom controls, left to right: Overview → Prev → current/total numbers followed by a progress bar → Next → Laser → PDF → Fullscreen. Preserve padded numbers, without spaces around /, e.g. 008/105. The linked deck title supplies collection return; the existing overview dialog retains its summary, source outline and page links. Keep source locators in the content footer and the current-page marker in the slide header. No new Notes/Snow/grid control.
底部依序：总览→上一页→当前/总页数字及其后进度条→下一页→激光笔→PDF→全屏。页码补零且斜线无空格，如008/105。演示标题返回集合，原目录弹窗保留简介/来源大纲/页链接。来源定位留内容页脚，页面页码保留slide页眉。不新增备注/飘雪/网格控件。

## Labels and keyboard / 文案与键盘
| zh-CN | en-US | Keys / 快捷键 |
| --- | --- | --- |
| 自动播放 / 暂停播放 | Autoplay / Pause | A |
| 主题 | Theme | T |
| 语言 | Language | L |
| 总览 | Overview | O |
| 上一页 | Prev | P / ← |
| 下一页 | Next | Space / N / → |
| 激光笔 | Laser | S |
| PDF | PDF | D |
| 全屏 | Fullscreen | F |

Buttons never append parenthesized shortcuts. A localized bottom legend shows the key groups in parentheses; omit Language/L for single-locale output. Preserve Home/End and Reveal code-fragment navigation. Ignore global shortcuts in dialogs, editable fields, code panels and modifier combinations; native Space activation of focused buttons/links remains intact. Use one keyboard owner, with no conflicting Reveal shortcuts.
按钮不追加括号快捷键；底部本地化说明用括号列键组，单语言省略语言/L。保留Home/End及Reveal代码fragment导航；弹窗、编辑区域、代码区和修饰键组合不响应全局快捷键，焦点按钮/链接的原生Space激活保留。键盘单主控，不与Reveal重复响应。

## Tools and clocks / 工具与时钟
Elapsed is initially paused at 00:00; any page click after paperSlidesReady starts or resumes counting from the retained total; no auto-start during loading and no reset on slides, playback, theme or fullscreen changes. Time is page-local and ends on reload/navigation. Autoplay starts its separate countdown only when enabled; retain the existing single playback timer, hold/recovery and final-page stop behavior. PDF print mode hides all controls and clocks.
经过时间初始暂停于00:00；paperSlidesReady后点击页面任意位置开始或恢复累计计时；加载中不启动，切页/播放/主题/全屏不重置。时间属于当前页面，刷新/导航重新开始。自动播放仅开启时启动独立倒计时，保留原单播放计时器、等待恢复及末页停止。PDF打印隐藏全部控件时钟。

Theme toggles blue/yellow without resetting reading state. Blue theme laser uses Gold #ffd700; yellow theme laser uses RoyalBlue #4169e1. Default off; one pointer-following solid dot with same-color soft halo and a MidnightBlue outline, pointer-events:none. Hide outside the stage, in dialogs, during print and for touch input. Fullscreen uses the native API; button/F share the handler and fullscreenchange reconciles Escape/browser exits. Report failures in the page language.
主题蓝黄切换不重置阅读状态。蓝主题激光用Gold #ffd700，黄主题用RoyalBlue #4169e1；默认关闭，单实心光点、同色柔光、MidnightBlue描边，不拦点击。画布外、弹窗、打印及触屏隐藏。全屏使用原生API，按钮/F共用处理，fullscreenchange同步Escape/浏览器退出，失败状态使用页面语言。

## Locale gate / 语言门槛
UI_LABELS is the sole generated navigation/runtime dictionary. scripts/navigation_locale.py rejects missing controls, mismatched labels or a runtime dictionary differing from the declared page locale; verify_site.py runs this gate before layout checks. Also test interactive Pause/wait/theme/fullscreen accessibility labels. Locale directories and html lang match project language; language links target the sibling locale and retain the active slide. Localize navigation and accessibility names, not source quotations, programming-language names or evidence identifiers. Root multilingual chooser is a deliberate bilingual entry.
UI_LABELS为生成导航及运行文案的唯一字典；scripts/navigation_locale.py拒绝缺控件、错标签或与页面语言不一致的运行字典，verify_site.py在布局检查前执行。另测交互暂停/等待/主题/全屏无障碍文案。语言目录及html lang与项目language一致，语言链接跳兄弟语言并保留当前页。翻译导航及无障碍名称，不强制翻译原文、程序语言或证据标识；根多语言选择页明确为双语入口。

All top/bottom action buttons and action links use the same 112×40 stage-pixel size. Clocks, duration selectors and progress regions retain their display-specific dimensions.
顶部/底部操作按钮及操作链接统一112×40画布像素；时钟、时长选择器和进度区域保留各自显示尺寸。

Click the elapsed time itself to alternate counting/paused; resume from the retained total. While paused, clicking anywhere else resumes counting; while running, other clicks keep it running. P/N always change pages; arrow keys also work with a toolbar button/link focused, while Space retains native button activation.
点击正向计时数字，交替计时／暂停；继续时保留累计时间。暂停时点击页面其他任意位置恢复计时，计时中其他点击保持计时。P/N直接翻页；工具栏按钮/链接有焦点时方向键仍有效，Space保留原生按钮激活。

Keep the laser at 61.8% opacity with a restrained 10px blur/3px halo without noticeably obscuring underlying text.
激光笔采用61.8%不透明度及克制的10px模糊/3px柔光，避免明显遮盖文字。

Keep the full deck title and chapter/source visible in a widened two-line identity region; never use ellipsis or clipping. Verify the longest active heading with every top-right tool visible.
标题与章节/来源采用加宽的两行区域完整显示，不使用省略号或裁切；顶部右侧控件全部显示时检查最长页眉。

Laser tracking writes pointer coordinates directly to a compositor transform, without easing, per-move layout reads or an additional animation loop; use raw pointer updates when supported. Inside slide content, enabled laser and native cursor are mutually exclusive. Title/header, bottom navigation and outer letterbox always retain normal cursors and hide the laser; disabling restores native cursors. Refresh immediately on toggle and dialog changes.
激光笔将指针坐标直接写入合成层变换，不用缓动、不逐次读取布局、不增加动画循环；支持时使用原始指针更新。页面内容区启用后激光笔与原生光标二选一；标题/页眉、底部导航及外围始终正常显示鼠标且隐藏激光笔，关闭后恢复原生光标。开关及弹窗变化立即更新。
