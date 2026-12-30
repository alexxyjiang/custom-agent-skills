#!/usr/bin/env python3
"""Impact-scoped rendered checks with exact-input reuse; not scientific validation.
Use an existing Playwright environment. Cache/reports must be outside the site.
"""
import argparse
import hashlib
import importlib.util
import json
import platform
import subprocess
import time
from pathlib import Path

SKILL=Path(__file__).resolve().parents[1]
DEFAULT_CHROME=Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")


def digest(value):
    return hashlib.sha256(value).hexdigest()


def snapshot(site):
    return {str(p.relative_to(site)):digest(p.read_bytes()) for p in sorted(site.rglob("*")) if p.is_file()}


def signature(page):
    import re
    return digest("".join(re.findall(r"<(?:script|style)\b[^>]*>(.*?)</(?:script|style)>",page,re.S)).encode())


def load_module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site",type=Path,help="Locale collection directory")
    parser.add_argument("--level",choices=["content","layout","full"],default="layout")
    parser.add_argument("--deck",action="append",default=[],help="Relative deck filename; repeatable")
    parser.add_argument("--slide",action="append",default=[],help="Affected canonical slide id; content level only")
    parser.add_argument("--cache",type=Path,required=True)
    parser.add_argument("--chrome",type=Path,default=DEFAULT_CHROME)
    parser.add_argument("--fresh",action="store_true")
    parser.add_argument("--max-age",type=int,default=86400)
    args=parser.parse_args()
    site=args.site.resolve(strict=True);cache=args.cache.resolve()
    if not cache.parent.is_dir() or cache==site or site in cache.parents or args.cache.is_symlink() or args.cache.with_suffix(".report.json").is_symlink():parser.error("cache needs an existing parent outside site and cannot be a symlink")
    if args.level=="content" and (not args.deck or not args.slide):parser.error("content requires --deck and --slide; otherwise use layout")
    if args.slide and args.level!="content":parser.error("--slide is only for content checks")
    before=snapshot(site)
    documents={name:(site/name).read_text() for name in before if name.endswith(".html")}
    # Collections can also contain linear articles; only inspect actual generated decks.
    # 集合可含连续阅读文章；不要把普通文章误当需要 Reveal 就绪的演示。
    generated=sorted(name for name,doc in documents.items() if "/" not in name and 'id="deck-stage"' in doc and 'class="slide"' in doc)
    decks=args.deck or generated
    if args.level=="full":decks=generated
    if not decks:parser.error("no decks")
    for name in decks:
        if name not in before or Path(name).name!=name or not name.endswith(".html"):parser.error("deck must be an existing sibling HTML filename")
    previous={}
    if cache.is_file():
        try:previous=json.loads(cache.read_text())
        except (ValueError,OSError):pass
    if not isinstance(previous,dict):previous={}
    tools={str(p.relative_to(SKILL)):digest(p.read_bytes()) for folder in ["assets","scripts","evals"] for p in sorted((SKILL/folder).rglob("*")) if p.is_file() and p.suffix in {".py",".js",".css",".html",".json"}}
    environment={"platform":platform.platform(),"browser":subprocess.check_output([str(args.chrome),"--version"],text=True).strip()}
    from importlib.metadata import version
    environment["playwright"]=version("playwright")
    # Font installation changes invalidate environment-dependent rendering.
    environment["fonts"]={str(folder):[(str(p),p.stat().st_size,p.stat().st_mtime_ns) for p in sorted(folder.rglob("*")) if p.is_file()] for folder in [Path.home()/"Library/Fonts",Path("/Library/Fonts"),Path("/System/Library/Fonts")] if folder.is_dir()}
    environment["browser_path"]=str(args.chrome.resolve())
    environment["browser_stat"]=[args.chrome.stat().st_size,args.chrome.stat().st_mtime_ns]
    env_hash=digest(json.dumps(environment,sort_keys=True).encode())
    level=args.level
    runtime={name:signature(documents[name]) for name in before if name.endswith(".html") and name!="index.html" and "/" not in name}
    if level=="content" and (previous.get("tools")!=tools or previous.get("environment")!=env_hash or any(previous.get("runtime",{}).get(name)!=value for name,value in runtime.items())):
        level="layout";decks=generated
    views=[(1600,900),(390,844)] if level!="full" else [(3840,2160),(2560,1440),(1600,900),(390,844)]
    from playwright.sync_api import sync_playwright
    bounds=load_module("bounds",SKILL/"evals/browser_check.py").BOUNDS
    check_image_view=load_module("image_view",SKILL/"evals/image_view_check.py").check_image_view
    validate_navigation=load_module("navigation_locale",SKILL/"scripts/navigation_locale.py").validate_navigation
    entries=dict(previous.get("entries",{}));results=[];started=time.perf_counter()
    with sync_playwright() as pw:
        browser=None
        for name in decks:
            selected=args.slide if level=="content" else []
            key=digest(json.dumps({"deck":name,"site":str(site),"source":before,"tools":tools,"environment":env_hash,"level":level,"slides":selected,"views":views},sort_keys=True).encode())
            old=entries.get(key,{})
            if not args.fresh and old.get("status")=="passed" and 0<=time.time()-old.get("time",0)<=args.max_age:
                results.append(dict(old,reused=True));continue
            if browser is None:browser=pw.chromium.launch(executable_path=str(args.chrome),headless=True,chromium_sandbox=True)
            failures=[];states=0;ids=[]
            for width,height in views:
                context=browser.new_context(viewport={"width":width,"height":height},reduced_motion="reduce",service_workers="block")
                page=context.new_page();page.set_default_timeout(5000)
                errors=[];page.on("pageerror",lambda error:errors.append(str(error)))
                context.route("**/*",lambda route:route.abort() if route.request.url.startswith(("http:","https:")) else route.continue_())
                page.on("requestfailed",lambda request:errors.append("resource failed: "+request.url[:160]))
                try:
                    page.goto((site/name).as_uri(),wait_until="load");page.wait_for_function("window.paperSlidesReady===true")
                    all_ids=page.locator("section.slide").evaluate_all("es=>es.map(e=>e.id)")
                    ids=selected or all_ids
                    if any(sid not in all_ids for sid in ids):raise ValueError("Unknown requested slide id")
                    for sid in ids:
                        page.evaluate("id=>location.hash=id",sid)
                        page.wait_for_function("id=>document.querySelector('section.slide.active')?.id===id",arg=sid)
                        def check(state):
                            nonlocal states
                            states+=1
                            found=page.evaluate(bounds)["issues"]
                            if found:failures.append({"slide":sid,"viewport":[width,height],"state":state,"issues":found})
                        check("initial")
                        for button in page.locator("section.slide.active .step").all():button.click();check("step:"+button.inner_text()[:60])
                        for detail in page.locator("section.slide.active details").all():
                            detail.locator("summary").click();check("details-open");detail.locator("summary").click()
                        for zoom in page.locator("section.slide.active .zoom").all():
                            check_image_view(page, zoom);states+=1
                        for link in page.locator("section.slide.active a[href]").all():
                            from urllib.parse import urlsplit
                            target=urlsplit(link.get_attribute("href"))
                            if not target.scheme and target.path.endswith(".html"):
                                destination=(site/target.path).resolve()
                                if not destination.is_relative_to(site) or not destination.is_file():raise ValueError("Missing/out-of-scope link target")
                                if target.fragment and ('id="'+target.fragment+'"') not in documents.get(str(destination.relative_to(site)),""):raise ValueError("Missing canonical link anchor")
                        if page.locator("section.slide.active .figure-layout[data-layout-status=overflow],section.slide.active[data-math-layout-status=overflow]").count():raise ValueError("Layout no-fit status")
                        typo=page.evaluate("""() => {
                            const s=document.querySelector('section.slide.active');
                            const hdr=s.querySelector(':scope > header');
                            const dupHeader=Boolean(hdr && getComputedStyle(hdr).display!=='none');
                            const badLinks=[], small=[];
                            const roles={body:new Set(),link:new Set(),citation:new Set()};
                            for (const p of s.querySelectorAll('.card p, .lead, .takeaway')) if (p.textContent.trim()) { const sz=parseFloat(getComputedStyle(p).fontSize); roles.body.add(sz); }
                            for (const a of s.querySelectorAll('.cross-link')) {
                                const sz=parseFloat(getComputedStyle(a).fontSize); roles.link.add(sz);
                                if (sz < 16) small.push('link:'+sz);
                                if (/已核实|暂定对照|\\bverified\\b|\\bprovisional\\b/i.test(a.textContent)) badLinks.push(a.textContent.trim());
                            }
                            const f=s.querySelector(':scope > footer');
                            if (f && f.textContent.trim()) { const sz=parseFloat(getComputedStyle(f).fontSize); roles.citation.add(sz); if (sz < 16) small.push('citation:'+sz); }
                            const fn=s.querySelector(':scope > .slide-footnotes');
                            let fnMisplaced=false, fnOutOfOrder=false;
                            if (fn && fn.textContent.trim()) {
                                const sz=parseFloat(getComputedStyle(fn).fontSize); roles.citation.add(sz);
                                if (sz < 16) small.push('footnote:'+sz);
                                const tk=s.querySelector(':scope > .takeaway');
                                if (tk && tk.textContent.trim() && fn.getBoundingClientRect().bottom > tk.getBoundingClientRect().top + 1) fnMisplaced=true;
                                const terms=[...fn.querySelectorAll('strong')].map(e=>(e.textContent||'').replace(/[：:]+$/,'').trim().toLowerCase());
                                if (terms.length > 1) {
                                    const bodyText=[...s.querySelectorAll('h1,.lead,.card,figcaption,.takeaway')].map(e=>e.textContent||'').join(' ').toLowerCase();
                                    const normText=bodyText.replace(/@(?:[0-9]+|[a-z])(?![a-z0-9_])/g,'@k');
                                    const pos=terms.map(t=>{const i=bodyText.indexOf(t); return i!==-1 ? i : normText.indexOf(t.replace(/@(?:[0-9]+|[a-z])$/,'@k'));});
                                    for (let i=1;i<pos.length;i++) if (pos[i] < pos[i-1]) fnOutOfOrder=true;
                                }
                            }
                            return {dupHeader,badLinks,small,fnMisplaced,fnOutOfOrder,inconsistent:Object.values(roles).some(v=>v.size>1)};
                        }""")
                        if typo["dupHeader"]:failures.append({"slide":sid,"viewport":[width,height],"state":"chrome","issues":["visible duplicate in-slide header on screen"]})
                        if typo["badLinks"]:failures.append({"slide":sid,"viewport":[width,height],"state":"links","issues":typo["badLinks"]})
                        if typo["fnMisplaced"]:failures.append({"slide":sid,"viewport":[width,height],"state":"footnotes","issues":["footnotes must sit directly above takeaway without overlap"]})
                        if typo["fnOutOfOrder"]:failures.append({"slide":sid,"viewport":[width,height],"state":"footnotes","issues":["footnotes must follow top-to-bottom, left-to-right reading order of terms on the slide"]})
                        if typo["small"] or typo["inconsistent"]:failures.append({"slide":sid,"viewport":[width,height],"state":"typography","issues":{"below_12pt":typo["small"],"inconsistent_roles":typo["inconsistent"]}})
                    dup_deck_fns=page.evaluate("""() => {
                        const seen=new Set(), dups=[];
                        for (const el of document.querySelectorAll('.slide-footnotes strong')) {
                            const raw=(el.textContent||'').replace(/[：:]+$/,'').trim().toLowerCase();
                            const key=raw.replace(/@(?:[0-9]+|[a-z])$/,'@k');
                            if (seen.has(key)) dups.push(raw);
                            seen.add(key);
                        }
                        return dups;
                    }""")
                    if dup_deck_fns:failures.append({"viewport":[width,height],"state":"footnotes","issues":[f"duplicate footnotes across deck: {', '.join(dup_deck_fns)}"]})
                    if level!="content":
                        if (site/"index.html").is_file() and width>=1600:
                            idx_page=context.new_page()
                            idx_page.goto((site/"index.html").as_uri(),wait_until="load")
                            card_count=idx_page.locator(".paper-card").count()
                            group_count=idx_page.locator("section[id^='topic-']").count()
                            concept_terms=idx_page.locator("#key-concepts .concept-card").evaluate_all("es=>es.map(e=>e.getAttribute('data-term')||'')")
                            order_ok=idx_page.evaluate("""() => {
                                const kc=document.querySelector('#key-concepts');
                                const topics=[...document.querySelectorAll("section[id^='topic-']")];
                                const conn=document.querySelector('#connections');
                                const pi=document.querySelector('#paper-index');
                                const lastTopic=topics[topics.length-1];
                                const kcOk=!kc || ((!lastTopic || Boolean(lastTopic.compareDocumentPosition(kc) & Node.DOCUMENT_POSITION_FOLLOWING)) && (!conn || Boolean(kc.compareDocumentPosition(conn) & Node.DOCUMENT_POSITION_FOLLOWING)));
                                const piOk=!pi || !conn || Boolean(conn.compareDocumentPosition(pi) & Node.DOCUMENT_POSITION_FOLLOWING);
                                return kcOk && piOk;
                            }""")
                            paper_codes=idx_page.locator("#paper-index li[data-paper-code]").evaluate_all("es=>es.map(e=>e.getAttribute('data-paper-code')||'')")
                            idx_page.close()
                            if card_count>5 and group_count>5:raise ValueError(f"Index has {group_count} topic groups for {card_count} papers; compress to <=5")
                            if concept_terms and [t.lower() for t in concept_terms]!=sorted(t.lower() for t in concept_terms):raise ValueError("Key concepts section must be sorted alphabetically")
                            if paper_codes:
                                grp={}
                                for c in paper_codes:grp.setdefault(c[0],[]).append(int(c[1:]))
                                for k,v in grp.items():
                                    if sorted(v)!=list(range(1,len(v)+1)):raise ValueError(f"Paper index group {k} has non-continuous numbering: {v}")
                            if not order_ok:raise ValueError("Index sections out of order: expected topics -> key concepts -> connections -> paper index")
                        home=page.locator('#top-bar a[href="index.html"]')
                        assert home.inner_text().strip() and home.inner_text().strip()!="论文集合", "Use context-appropriate home navigation"
                        page.locator("#contents").click();assert page.locator("#toc").evaluate("e=>e.open")
                        for item in page.locator("#toc .source-outline li").all():
                            assert item.get_attribute("data-source-id") and item.locator("a").count(), "Source outline item lacks target"
                            for link in item.locator("a").all():
                                assert link.get_attribute("href")[1:] in all_ids, "Broken source outline target"
                        page.keyboard.press("Escape")
                        page.keyboard.press("Home")
                        if len(all_ids)>1:
                            page.locator("#next").click();assert page.locator("section.slide.active").get_attribute("id")==all_ids[1]
                            page.locator("#prev").click();assert page.locator("section.slide.active").get_attribute("id")==all_ids[0]
                    if errors:raise ValueError(str(errors))
                except Exception as exc:failures.append({"viewport":[width,height],"error":str(exc)})
                context.close()
            result={"deck":name,"level":level,"status":"failed" if failures else "passed","time":time.time(),"states":states,"slides":ids,"failures":failures,"reused":False}
            results.append(result)
            if not failures:entries[key]=result
        if browser:browser.close()
    stable=snapshot(site)==before
    passed=stable and all(r["status"]=="passed" for r in results)
    report={"status":"passed" if passed else "failed","requested_level":args.level,"effective_level":level,"seconds":round(time.perf_counter()-started,3),"reused":sum(r["reused"] for r in results),"executed":sum(not r["reused"] for r in results),"source_stable":stable,"protocols":["file"],"results":results}
    if passed:
        cache.write_text(json.dumps({"tools":tools,"environment":env_hash,"runtime":{name:signature(documents[name]) for name in before if name.endswith(".html")},"entries":entries},ensure_ascii=False,indent=2)+"\n")
    cache.with_suffix(".report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({k:v for k,v in report.items() if k!="results"},ensure_ascii=False))
    for row in results:
        if row["failures"]:print(json.dumps({"deck":row["deck"],"failures":row["failures"]},ensure_ascii=False)[:3000])
    return 0 if passed else 1

if __name__=="__main__":raise SystemExit(main())
