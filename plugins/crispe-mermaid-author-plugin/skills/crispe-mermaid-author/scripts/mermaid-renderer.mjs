// Shared Mermaid runtime; caller owns the document/browser lifecycle.
// 共享 Mermaid 运行时，调用方负责文档与浏览器生命周期。
import path from "node:path";
import { createRequire } from "node:module";
const font = "Iosevka Aile, Noto Sans CJK SC, sans-serif";
export const diagramCss = `.diagram{overflow:auto;margin:1rem 0;border:1px solid gray}.diagram svg{display:block;max-width:100%;height:auto;margin:auto}.diagram details{font-size:.8rem}.diagram-wide{max-width:none!important}@media print{.diagram svg{max-width:100%!important}}`;

export async function prepareMermaid(page, {runtime}) {
  const req=createRequire(path.join(path.resolve(runtime),"package.json"));
  const {build}=req("esbuild");
  const bundle=await build({entryPoints:[req.resolve("mermaid")],bundle:true,platform:"browser",format:"iife",globalName:"PlanMermaid",write:false,minify:true});
  await page.addScriptTag({content:bundle.outputFiles[0].text});
  return {mermaidVersion:req("mermaid/package.json").version};
}

export async function renderMermaid(page) {
  return await page.evaluate(async ({font}) => {
    await document.fonts.load(`16px "Iosevka Aile"`);
    await document.fonts.load(`16px "Noto Sans CJK SC"`);
    await document.fonts.ready;
    const m=PlanMermaid.default;
    m.initialize({startOnLoad:false,securityLevel:"strict",fontFamily:font,theme:"base",themeVariables:{fontFamily:font,edgeLabelBackground:"plum",clusterBkg:"azure"},flowchart:{htmlLabels:true,curve:"rounded",useMaxWidth:true}});
    const diagrams=[];
    const sources=[...document.querySelectorAll("code.language-mermaid")];
    for(let i=0;i<sources.length;i++) {
      const text=sources[i].textContent;
      // Config belongs to the trusted renderer, not source directives.
      // 配置由可信渲染端控制，不执行源图中的 init 指令。
      const clean=text.replace(/%%\{[\s\S]*?\}%%/g, "");
      await m.parse(clean);
      const {svg}=await m.render(`sharedMermaidDiagram${i}`, clean);
      const section=document.createElement("section");section.className="diagram";section.innerHTML=svg;
      sources[i].parentElement.replaceWith(section);
      const el=section.querySelector("svg"),vb=el.viewBox.baseVal;
      el.setAttribute("width",String(vb.width));el.setAttribute("height",String(vb.height));
      const nodes=el.querySelectorAll(".node").length;
      const scroll=document.createElement("details");const summary=document.createElement("summary");summary.textContent="Original-size view / 原尺寸查看";scroll.append(summary);
      const original=el.cloneNode(true);original.classList.add("diagram-wide");original.style.width=`${vb.width}px`;original.style.height=`${vb.height}px`;
      // Avoid duplicate SVG IDs in the optional original-size view.
      // 原尺寸副本改写 ID，避免重复 SVG 引用。
      const idMap=new Map([...original.querySelectorAll("[id]")].map(n=>[n.id,n.id+"Original"]));
      idMap.set(original.id,original.id+"Original");
      for(const node of [original,...original.querySelectorAll("*")]) {
        if(node.id)node.id=idMap.get(node.id);
        for(const attr of [...node.attributes]) {
          let value=attr.value.replace(/url\(#([^)]+)\)/g,(match,id)=>idMap.has(id)?`url(#${idMap.get(id)})`:match);
          if((attr.name==="href"||attr.name==="xlink:href")&&value.startsWith("#")&&idMap.has(value.slice(1)))value="#"+idMap.get(value.slice(1));
          if(attr.name!=="id")node.setAttribute(attr.name,value);
        }
      }
      for(const style of original.querySelectorAll("style")) {
        let css=style.textContent;
        for(const [id,replacement] of idMap) {
          const escaped=id.replace(/[.*+?^${}()|[\]\\]/g,"\\$&");
          css=css.replace(new RegExp(`#${escaped}(?![a-zA-Z0-9_-])`,"g"),"#"+replacement);
        }
        style.textContent=css;
      }
      scroll.append(original);section.append(scroll);
      diagrams.push({index:i+1,nodes,width:vb.width,height:vb.height});
    }
    document.querySelectorAll("script").forEach(node=>node.remove());
    return {diagrams, effectiveConfig:{fontFamily:font,theme:"base",htmlLabels:true,curve:"rounded",edgeLabelBackground:"plum",clusterBkg:"azure"},fontWaitCompleted:true};
  }, {font});
}

export async function verifyDiagramGeometry(page) {
  return await page.evaluate(()=>{
    const charts=[...document.querySelectorAll("section.diagram > svg")];
    const overflow=[];
    for(const svg of charts) for(const node of svg.querySelectorAll(".node")) {
      const label=node.querySelector(".label"),shape=node.querySelector("rect,polygon,circle,path");
      if(!label||!shape)continue;
      const a=label.getBoundingClientRect(),b=shape.getBoundingClientRect();
      if(a.left<b.left-2||a.right>b.right+2||a.top<b.top-2||a.bottom>b.bottom+2)overflow.push(node.id);
    }
    const edgeOverflow=[];
    for(const svg of charts) {
      const box=svg.getBoundingClientRect();
      for(const label of svg.querySelectorAll(".edgeLabel")) {
        const r=label.getBoundingClientRect();
        if(r.width&&(r.left<box.left-2||r.right>box.right+2||r.top<box.top-2||r.bottom>box.bottom+2))edgeOverflow.push(label.textContent);
      }
    }
    const allIds=[...document.querySelectorAll("section.diagram [id]")].map(node=>node.id);
    const duplicateIds=allIds.filter((id,index)=>allIds.indexOf(id)!==index);
    return {duplicateIds,edgeOverflow,diagrams:charts.length,scripts:document.scripts.length,visible:charts.every(svg=>svg.getBoundingClientRect().height>0),overflow};
  });
}

export function assertDiagramGeometry(report, expectedCount) {
  if(!report.visible || report.diagrams!==expectedCount || report.overflow.length || report.edgeOverflow.length || report.duplicateIds.length) {
    throw new Error("Diagram geometry failed / 图表几何检查失败: "+JSON.stringify(report));
  }
}
