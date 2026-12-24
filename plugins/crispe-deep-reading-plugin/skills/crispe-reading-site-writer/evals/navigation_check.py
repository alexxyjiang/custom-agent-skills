#!/usr/bin/env python3
"""Exercise approved navigation, locale rejection, clocks and themes in real Chrome."""
import importlib.util
import json
import tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parents[1]
def load(name, path):
    spec=importlib.util.spec_from_file_location(name,path); module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module
builder=load("builder",ROOT/"scripts/build_site.py")
validator=load("navigation",ROOT/"scripts/navigation_locale.py")
fixtures=json.loads((ROOT/"evals/contract-fixtures.json").read_text())
with tempfile.TemporaryDirectory() as tmp:
    site=Path(tmp)
    output=builder.render_site([(fixtures[locale],ROOT/"evals") for locale in ["zh-CN","en-US"]])
    for name,document in output.items():
        target=site/name;target.parent.mkdir(parents=True,exist_ok=True);target.write_text(document)
    single=builder.render_site([(fixtures["en-US"],ROOT/"evals")])["en-US/react.html"]
    assert 'data-ui="language"' not in single
    assert 'Language (L)' not in single
    try: validator.validate_navigation(output["en-US/react.html"].replace('>Autoplay</button>','>自动播放</button>'),"en-US")
    except ValueError: pass
    else: raise AssertionError("mixed-language navigation was accepted")
    checks=[]
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",headless=True)
        for locale in ["zh-CN","en-US"]:
            for width,height in [(1600,900),(390,844)]:
                page=browser.new_page(viewport={"width":width,"height":height})
                errors=[];page.on("pageerror",lambda error:errors.append(str(error)))
                page.goto((site/locale/"react.html").as_uri());page.wait_for_function("window.paperSlidesReady===true")
                validator.validate_navigation(page.content(),locale)
                page.clock.install();page.clock.run_for(2100)
                assert page.locator("#elapsed").inner_text()=="⏱️ 00:00"
                assert page.locator("#top-bar .presentation-tools > *").evaluate_all("es=>es.map(e=>e.id || e.dataset.ui)")==["elapsed","autoplay","playback-speed","countdown","theme","language"]
                assert page.locator(".reading-controls > *").evaluate_all("es=>es.map(e=>e.id || e.className)")==["contents","prev","page-progress","next","laser","pdf-export","fullscreen"]
                assert not page.locator("#top-bar button,#bottom-bar button").evaluate_all("es=>es.some(e=>/[()]/.test(e.textContent))")
                page.locator("#theme").click();page.clock.run_for(2100)
                assert page.locator("#elapsed").inner_text()=="⏱️ 00:02"
                page.locator("#elapsed").click();paused=page.locator("#elapsed").inner_text()
                page.clock.run_for(2100);assert page.locator("#elapsed").inner_text()==paused
                page.locator("#theme").click();page.clock.run_for(1100)
                assert page.locator("#elapsed").inner_text()!=paused
                page.locator("#theme").click()
                page.locator("#elapsed").click();paused=page.locator("#elapsed").inner_text()
                page.clock.run_for(1100);assert page.locator("#elapsed").inner_text()==paused
                page.locator("#elapsed").click();page.clock.run_for(1100)
                assert page.locator("#elapsed").inner_text()!=paused
                assert page.locator("body").get_attribute("data-theme")=="yellow"
                assert page.locator("#theme").get_attribute("aria-label")==builder.UI_LABELS[locale]["theme"]+": "+builder.UI_LABELS[locale]["yellow"]
                page.locator("#theme").blur();page.keyboard.press("t")
                assert page.locator("body").get_attribute("data-theme")=="blue"
                page.keyboard.press("s");box=page.locator("#deck-stage").bounding_box();page.mouse.move(box["x"]+box["width"]*.5,box["y"]+box["height"]*.5)
                assert page.locator("#laser-dot").is_visible()
                assert page.evaluate("()=>getComputedStyle(document.elementFromPoint(innerWidth/2, innerHeight/2)).cursor") == "none"
                page.mouse.move(box["x"]+box["width"]*.55,box["y"]+box["height"]*.55)
                dot=page.locator("#laser-dot").bounding_box()
                assert abs(dot["x"]+dot["width"]/2-(box["x"]+box["width"]*.55))<.1
                top=page.locator("#top-bar").bounding_box();page.mouse.move(top["x"]+10,top["y"]+10)
                assert page.locator("#laser-dot").is_hidden()
                page.mouse.move(box["x"]+box["width"]*.5,box["y"]+box["height"]*.5)
                assert page.locator("#laser-dot").evaluate("e=>getComputedStyle(e).backgroundColor")=="rgb(255, 215, 0)"
                page.keyboard.press("t")
                assert page.locator("#laser-dot").evaluate("e=>getComputedStyle(e).backgroundColor")=="rgb(65, 105, 225)"
                page.keyboard.press("s");assert page.locator("#laser-dot").is_hidden()
                page.keyboard.press("o");assert page.locator("#toc").evaluate("e=>e.open")
                page.keyboard.press("Escape");page.locator("#contents").blur()
                page.keyboard.press("n");page.wait_for_timeout(50);assert page.locator(".slide.active").get_attribute("id")=="slide-math", page.evaluate("({current,open:toc.open,focus:document.activeElement.tagName,errors:window.paperSlidesReady})")
                page.locator("#next").focus();page.keyboard.press("ArrowLeft");assert page.locator(".slide.active").get_attribute("id")=="slide-cover"
                page.keyboard.press("n")
                page.keyboard.press("p");assert page.locator(".slide.active").get_attribute("id")=="slide-cover"
                page.keyboard.press("ArrowRight");assert page.locator(".slide.active").get_attribute("id")=="slide-math"
                page.keyboard.press("ArrowLeft");page.keyboard.press("Space");assert page.locator(".slide.active").get_attribute("id")=="slide-math"
                page.keyboard.press("Home")
                page.locator("#playback-speed").select_option("5000");page.locator("#playback-speed").blur();page.keyboard.press("a")
                assert page.locator("#countdown").is_visible()
                assert page.locator("#autoplay").inner_text()==builder.UI_LABELS[locale]["pause"]
                page.clock.run_for(2100);assert page.locator("#countdown").inner_text()=="⏱️ 00:03"
                page.keyboard.press("a");assert page.locator("#countdown").is_hidden()
                assert page.locator("#elapsed").inner_text()!="⏱️ 00:00"
                # Isolate native API state while exercising the actual shared button/F handler.
                page.evaluate("""() => {window.fs=null;Object.defineProperty(document,'fullscreenElement',{get:()=>window.fs});document.documentElement.requestFullscreen=async()=>{window.fs=document.documentElement;document.dispatchEvent(new Event('fullscreenchange'))};document.exitFullscreen=async()=>{window.fs=null;document.dispatchEvent(new Event('fullscreenchange'))}}""")
                page.keyboard.press("f");assert page.locator("#fullscreen").get_attribute("aria-pressed")=="true"
                page.locator("#fullscreen").click();assert page.locator("#fullscreen").get_attribute("aria-pressed")=="false"
                # Check both bars and every visible child fit the scaled stage.
                assert page.evaluate("""() => ['top-bar','bottom-bar'].every(id=>{const bar=document.getElementById(id),r=bar.getBoundingClientRect();return [...bar.querySelectorAll('*')].filter(e=>e.getBoundingClientRect().width && getComputedStyle(e).visibility!=='hidden').every(e=>{const b=e.getBoundingClientRect();return b.left>=r.left-1 && b.right<=r.right+1 && b.top>=r.top-1 && b.bottom<=r.bottom+1})})"""),"toolbar overflow"
                # D reaches the printable deck; bars/laser are excluded from PDF.
                page.locator("#fullscreen").blur();page.keyboard.press("d");page.wait_for_function("window.paperSlidesReady===true && window.paperSlidesPrintReady===true")
                assert "print-pdf" in page.url
                assert page.locator("#top-bar").is_hidden() and page.locator("#bottom-bar").is_hidden()
                page.goto((site/locale/"react.html").as_uri());page.wait_for_function("window.paperSlidesReady===true")
                page.keyboard.press("l");page.wait_for_function("window.paperSlidesReady===true")
                assert page.locator("html").get_attribute("lang")!=(locale)
                assert not errors,errors
                checks.append(f"{locale} {width}x{height}");page.close()
        browser.close()
print(json.dumps({"status":"passed","checks":checks},ensure_ascii=False))
