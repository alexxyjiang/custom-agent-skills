# Reproducible validation / 可复现验证

## Runtime and automated tests / 环境与自动测试

Run from the actual skill directory after installing dependencies and Chromium:
安装依赖和 Chromium 后，在 skill 实际目录执行：

```sh
npm test
sh -n scripts/webpdf.sh
bash -n scripts/webpdf.sh
zsh -n scripts/webpdf.sh
sh scripts/webpdf.sh --help
bash scripts/webpdf.sh --help
zsh scripts/webpdf.sh --help
```

Integration tests require Poppler (`pdftotext`, `pdfinfo`), use temporary directories,
and remove their generated files. Tests cover CLI validation, author-vs-UA colors,
page/user/default color priority, Unicode text, code indentation, references,
original-image selection, responsive candidates, fallback, intrinsic-size preservation,
centering and a real multi-page tall-image PDF.
集成测试需要 Poppler（`pdftotext`、`pdfinfo`），使用临时目录并清理生成文件。
覆盖 CLI 校验、作者/浏览器颜色区分、网页/用户/默认配色优先级、Unicode 文本、代码缩进、
参考文献、原图选择、响应式候选、回退、原尺寸保留、居中及实际高图跨页 PDF。

## Representative live pages / 代表性在线页面

- `https://www.langchain.com/blog/the-anatomy-of-an-agent-harness`
- `https://zh.wikipedia.org/wiki/%E5%AE%89%E6%81%AF%E6%97%A5`
- `https://alexxyjiang.github.io/posts/rescuing-your-frozen-vim/`

Export to a user-selected output directory outside installed skills. Record the date,
runtime, URLs, image sources/fallbacks, section checks, actual fonts, PDF embedding,
page counts and which pages were visually inspected. Online content and pagination can
change; previous observations are not acceptance evidence for a new run.
导出到安装目录之外、用户指定的输出目录。记录日期、运行环境、URL、图片来源/回退、章节检查、
实际字体、PDF 嵌入、页数和已视觉检查页面。在线内容及分页可能变化，历史观察不作为新运行的验收证据。

Keep assertions and fixture sources in `tests/`; do not commit generated PDFs, images,
HTML reviews, reports or `node_modules`. If using `evals/evals.json` for agent-level
evaluations, store generated results in an external temporary workspace.
测试断言与样例源文件保留在 `tests/`；不提交生成的 PDF、图片、HTML 评审、报告或 `node_modules`。
使用 `evals/evals.json` 做 agent 层评估时，结果存入外部临时工作区。
