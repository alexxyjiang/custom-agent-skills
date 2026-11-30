// Render a bilingual plan to offline SVG HTML; never execute application code.
// 将双语计划渲染为离线 SVG HTML；不执行应用代码。
import fs from "node:fs/promises";
import path from "node:path";
import os from "node:os";
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";
import { createHash } from "node:crypto";

const args = process.argv.slice(2);
const input = args.shift();
let runtime, executablePath, mermaidSkill, force = false;
while (args.length) {
  const option = args.shift();
  if (option === "--runtime") runtime = args.shift();
  else if (option === "--browser") executablePath = args.shift();
  else if (option === "--mermaid-skill") mermaidSkill = args.shift();
  else if (option === "--force") force = true;
  else throw new Error(`Unknown option / 未知参数: ${option}`);
}
if (!input || !runtime || !mermaidSkill) throw new Error("Usage: RENDER-PLAN.mjs FEATURE_PLAN.md --runtime RUNTIME_DIR --mermaid-skill SKILL_DIR [--browser PATH] [--force]");
const source = path.resolve(input);
if (!/^[A-Z0-9]+(?:_[A-Z0-9]+)*_PLAN\.md$/.test(path.basename(source))) throw new Error("Expected FEATURE_PLAN.md / 文件名须为 FEATURE_PLAN.md");
const output = source.replace(/\.md$/, ".html");
try { await fs.access(output); if (!force) throw new Error("Existing HTML: inspect edits and use --force / 已有 HTML，核对后用 --force"); }
catch (error) { if (error.code !== "ENOENT") throw error; }
const req = createRequire(path.join(path.resolve(runtime), "package.json"));
const shared = await import(pathToFileURL(path.join(path.resolve(mermaidSkill), "scripts/mermaid-renderer.mjs")).href);
const { chromium } = req("playwright");
const { marked } = await import(pathToFileURL(req.resolve("marked")).href);
const sourceText = await fs.readFile(source, "utf8");
// Escape source HTML before insertion; trusted Mermaid creates SVG afterward.
// 插入前转义源 HTML，随后由可信 Mermaid 生成 SVG。
marked.use({renderer:{html(token){return token.text.replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;");}}});
const hash = createHash("sha256").update(sourceText).digest("hex");
const temporary = await fs.mkdtemp(path.join(os.tmpdir(), "code-plan-render-"));
let browser;
try {
  browser = await chromium.launch(executablePath ? {executablePath, headless:true} : {channel:"chrome", headless:true});
  const page = await browser.newPage({viewport:{width:1440,height:1100}});
  const errors = [];
  page.on("pageerror", error => errors.push(error.message));
  await page.route("**/*", route => {
    const protocol = new URL(route.request().url()).protocol;
    return ["http:","https:"].includes(protocol) ? route.abort() : route.continue();
  });
  const font = "Iosevka Aile, Noto Sans CJK SC, sans-serif";
  const css = `body{font-family:${font};max-width:1400px;margin:2rem auto;line-height:1.65;color:black;background:white}main{margin:0 1.5rem}table{border-collapse:collapse;display:block;overflow:auto}td,th{border:1px solid gray;padding:.5rem;text-align:left}th,pre{background:azure}pre{overflow:auto;padding:1rem}code{font-family:monospace}a{color:royalblue}${shared.diagramCss}`;
  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Implementation Plan / 修改计划</title><style>${css}</style></head><body><main>${marked.parse(sourceText)}</main></body></html>`;
  await page.setContent(html);
  // Remove executable content before loading the trusted renderer.
  // 加载可信渲染器前清除可执行源文档内容。
  await page.evaluate(() => {
    document.querySelectorAll("script,iframe,object,embed,link,base,meta[http-equiv]").forEach(node=>node.remove());
    for (const node of document.querySelectorAll("*")) {
      for (const attr of [...node.attributes]) {
        if (/^on/i.test(attr.name) || /^(javascript|vbscript):/i.test(attr.value.trim())) node.removeAttribute(attr.name);
      }
    }
    document.querySelectorAll("img,video,audio,source").forEach(node=>{
      const link=document.createElement("span");link.textContent=node.getAttribute("alt") || "External media omitted / 外部媒体省略";node.replaceWith(link);
    });
  });
  const renderer = await shared.prepareMermaid(page, {runtime});
  const result = await shared.renderMermaid(page);
  if(errors.length) throw new Error(errors.join("; "));
  const rendered=await page.content();
  const staged=path.join(temporary,"preview.html");await fs.writeFile(staged,rendered);
  await page.goto(pathToFileURL(staged).href);
  const geometry=await shared.verifyDiagramGeometry(page);
  shared.assertDiagramGeometry(geometry, result.diagrams.length);
  if(geometry.scripts || errors.length) throw new Error(JSON.stringify({geometry,errors}));
  await fs.writeFile(output,rendered,{flag:force?"w":"wx"});
  console.log(JSON.stringify({output,sourceSha256:hash,browser:browser.version(),...renderer,...result,geometry,validation:"Document checks plus external diagram report / 文档检查及外延图表报告"},null,2));
} finally {
  if(browser) await browser.close();
  await fs.rm(temporary,{recursive:true,force:true});
}
