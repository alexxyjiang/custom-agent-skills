# CLI 使用 / Usage

```sh
sh /path/to/crispe-webpage-to-pdf-printer/scripts/webpdf.sh --setup
sh /path/to/crispe-webpage-to-pdf-printer/scripts/webpdf.sh URL -o article.pdf
```

The shell launcher resolves resources relative to its own path, so it works from any
working directory and from paths containing spaces. Do not source the launcher.
入口按自身路径定位资源，支持任意工作目录和含空格路径；不要用 source 加载。

| Option | 用途 / Purpose |
|---|---|
| `--selector 'article'` | 手动正文容器 / explicit container |
| `--css reader-custom.css` | 用户 CSS 配色为第二优先级 / second-priority user colors |
| `--ready 'article'` | 等待可见内容 / wait for visible content |
| `--wait 3` | 额外等待秒数 / extra seconds |
| `--timeout 60` | 导航和资源超时 / timeout seconds |
| `--paper Letter` | A4 或 Letter / paper format |
| `--html article.html` | 含内嵌图片的离线正文 HTML / offline image-embedded reader |
| `--report article.json` | 正文、配色、图片、字体诊断 / diagnostics |
| `--compare` | 本机已安装 Trafilatura 时对照提取 / optional installed extractor comparison |

The CLI is independent of AI agents. `--setup` requires npm network access and downloads
Chromium. `package-lock.json` records resolved versions. To reproduce an existing install
use `npm ci` in the skill directory, then install Chromium using Playwright's CLI.
脚本不依赖 AI 客户端；`--setup` 需要 npm 网络并下载 Chromium。锁文件记录已解析版本；
复现时在 skill 目录执行 `npm ci`，再用 Playwright CLI 安装 Chromium。

## Extractor choice / 提取器选择

Readability returns article HTML, so it is the initial default for reader PDFs.
Trafilatura is an alternative Python extractor with text/structured outputs, but a generic
text benchmark is not proof of superior PDF fidelity. `--compare` reports extraction
output when it is already installed; it does not install Python packages or select a
winner automatically. Wikipedia's explicit container preserves reference sections.
Readability 直接输出正文 HTML，作为阅读 PDF 的初始默认。Trafilatura 是提供文本/结构化输出
的 Python 替代，但通用文本评测不能证明 PDF 保真更优。`--compare` 仅在本机已安装时输出
对照，不自动安装 Python 包或判定优胜。维基百科使用明确正文容器保留参考文献章节。

## Fonts / 字体

Install the requested font families through your usual OS font manager. Reports list
availability checks and actual Chromium platform fonts. PDF font checks with `pdffonts`
are the definitive embedding check. No fonts are downloaded silently.
通过系统字体管理安装指定字体；报告列出可用性和 Chromium 实际平台字体，
`pdffonts` 是 PDF 字体嵌入的直接检查。不静默下载字体。

## Images / 图片

Choose linked originals, original-image metadata, Wikimedia originals, then largest
responsive candidates before the displayed source. Each candidate must load and decode;
failures fall back and are recorded. Source bytes are embedded in reader HTML without
re-encoding; Chromium controls subsequent image encoding inside the PDF.
优先图片链接和元数据中的原图、维基原图、最大响应式图；下载和解码失败再回退，保留诊断。
阅读 HTML 直接嵌入源文件字节、不重新编码；PDF 内的后续图片编码由 Chromium 控制。

Geometry is based on the printable area (A4 minus 14mm left/right and 15mm top/bottom),
at 96 CSS px/in. Images already 50–100% page width and <=100% page height stay at
intrinsic size. Otherwise resize proportionally only as needed. Center every image.
When a tall aspect ratio cannot meet both requirements, width wins: split the original
image into contiguous clipped views on consecutive pages. Captions follow the last slice.
The slices omit no image content; reader HTML retains the source image resolution.
尺寸按可打印区域（扣除页边距），使用 96 CSS px/in。原宽度 50–100%、高度不超过
一页时保持原尺寸；否则按比例调整并居中。高图冲突优先半页宽，连续裁片跨页，图注
置于末片之后；分段不丢失图片内容，阅读 HTML 保留源图分辨率。

## Color handling / 配色

Author foreground colors (including inherited colors) are carried into extracted nodes.
Non-inherited backgrounds/borders are preserved on their originating nodes. The nearest
nontransparent article-ancestor background becomes the reader paper background. A source
author declaration outranks user CSS even if user CSS uses `!important`.
网页文字继承色转移至正文节点；背景/边框在原节点保留，最近的正文祖先不透明背景作为
阅读页底色。用户 important 也不覆盖已有网页配色。

This prioritizes author styling by design: many websites explicitly specify black on white,
so the blue default palette may not appear. Only missing colors use user/default styling.
Many websites place promotion inside their article body; review the HTML or use a selector
when exact cleanup matters.
按设计优先网页样式：网页主动指定黑字白底时保留，因此可能不出现默认蓝色主题；
只有缺失的配色才由用户 CSS/默认值补充。网站可能将推广嵌入正文；需精确清理时检查
阅读 HTML 或使用正文选择器。

## QR codes / 二维码

QR images are decoded (jsQR), their error-correction level is read from the format
information, and they are regenerated (`qrcode`) at the mapped level `L→M, M→M, Q→Q, H→H`.
Colors come from the resolved reader theme (heading color on paper background), so author
colors win over defaults. The decoded text is printed centered below (after the whole paragraph if the QR shares one with other text). An image that cannot be decoded is treated as an ordinary image; one that decodes
but has no readable level stays as-is with a warning; `assets.qr` in the report lists text, version, detected and rendered levels, colors.
A page that only has text such as "(二维码自动识别)" and no image gives nothing to decode, and
the level cannot be detected; no QR is invented. Scan the PDF with a real reader to confirm.
对二维码图片解码（jsQR），从格式信息读取纠错级别，并按 `L→M, M→M, Q→Q, H→H` 用 `qrcode`
重新生成；颜色取自最终阅读主题（标题色 + 阅读底色），网页作者配色优先。解码文字居中印在下方（二维码与其他文字同段时，印在整段之后）；
无法解码的图片按普通图片处理；能解码但读不出级别的原样保留并警告。页面只有“（二维码自动识别）”文字、没有图片时无可解码内容，也无法检测
级别，不会凭空生成二维码。请用真实扫码工具确认 PDF 中的二维码可识别。

## Saved pages and Zhihu / 本地保存页与知乎

Sites such as Zhihu may answer automated browsers with HTTP 403; give a locally saved HTML
(`file://`) instead. File inputs print no source line.
知乎等站点可能对自动化浏览器返回 HTTP 403，可改用本地保存的 HTML（`file://`）；文件输入不显示来源行。
