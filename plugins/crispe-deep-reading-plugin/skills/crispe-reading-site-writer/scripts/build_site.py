#!/usr/bin/env python3
"""Validate research handoffs and render offline paper-reading sites. Stdlib only."""
import argparse
import base64
import html
import json
import mimetypes
from pathlib import Path
import re
from urllib.parse import urlparse

SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
ROOT = Path(__file__).resolve().parents[1]
LOCALES = {"zh-CN": "中文", "en-US": "English"}
UI_LABELS = {
    "zh-CN": {"autoplay":"自动播放", "pause":"暂停播放", "overview":"总览", "prev":"上一页", "next":"下一页", "laser":"激光笔", "theme":"主题", "language":"语言", "pdf":"PDF", "fullscreen":"全屏", "exit_fullscreen":"退出全屏", "speed":"每页时长", "elapsed":"经过时间", "countdown":"自动播放倒计时", "tools":"演示工具", "navigation":"阅读导航", "progress":"阅读进度", "blue":"蓝色主题", "yellow":"黄色主题", "waiting_tab":"等待返回页面", "waiting_dialog":"等待关闭弹窗", "waiting_details":"等待收起详情", "fullscreen_error":"无法切换全屏，请使用浏览器全屏功能", "keys":"快捷键", "close":"关闭", "home":"阅读首页"},
    "en-US": {"autoplay":"Autoplay", "pause":"Pause", "overview":"Overview", "prev":"Prev", "next":"Next", "laser":"Laser", "theme":"Theme", "language":"Language", "pdf":"PDF", "fullscreen":"Fullscreen", "exit_fullscreen":"Exit fullscreen", "speed":"Time per slide", "elapsed":"Elapsed time", "countdown":"Autoplay countdown", "tools":"Presentation tools", "navigation":"Reading navigation", "progress":"Reading progress", "blue":"Blue theme", "yellow":"Yellow theme", "waiting_tab":"Waiting for visible tab", "waiting_dialog":"Waiting for dialog", "waiting_details":"Waiting for details", "fullscreen_error":"Unable to switch fullscreen; use browser fullscreen", "keys":"Keys", "close":"Close", "home":"Reading home"},
}


def deck_language_link(alternate, paper_id, locale):
    if not alternate:
        return ""
    target = str(Path(alternate).parent / f"{paper_id}.html")
    destination_locale = Path(alternate).parent.name
    require(destination_locale in LOCALES, "Unknown alternate locale")
    return f'<a class="language-switch" data-ui="language" href="{text(target)}" hreflang="{destination_locale}">{UI_LABELS[locale]["language"]}</a>'


def keyboard_help(locale, multilingual):
    labels = UI_LABELS[locale]
    keys = [("overview","O"),("prev","P / ←"),("next","Space / N / →"),("laser","S"),("pdf","D"),("fullscreen","F"),("autoplay","A"),("theme","T")]
    if multilingual: keys.append(("language","L"))
    return labels["keys"] + ": " + " · ".join(f'{labels[name]} ({key})' for name,key in keys)

SKILL_URL = "https://github.com/alexxyjiang/custom-agent-skills/tree/master/plugins/crispe-deep-reading-plugin"

def require(condition, message):
    if not condition:
        raise ValueError(message)

def text(value):
    return html.escape(str(value), quote=True)

def url(value):
    parsed = urlparse(value)
    require(parsed.scheme in {"http", "https"} and bool(parsed.netloc), f"Expected HTTP(S) URL: {value}")
    return text(value)

def keyed(items, label):
    require(isinstance(items, list), f"{label} must be a list")
    result = {}
    for item in items:
        key = item.get("id", "")
        require(isinstance(key, str) and SLUG.fullmatch(key), f"Invalid {label} id: {key}")
        require(key not in result, f"Duplicate {label} id: {key}")
        result[key] = item
    return result

def collection_tagline(data):
    """One context-aware strapline; separators are presentation, not input prose."""
    if data.get("content_kind", "papers") == "papers":
        return "READ・THINK・PRESENTATION"
    return "・".join(data["tagline_terms"])

def slide_figures(slide):
    return slide.get("figures", [slide["figure"]] if slide.get("figure") else [])


def visual_labels(value):
    """Explicit figure/table locators are a deterministic omission signal."""
    return {(kind.lower().replace("fig.", "figure"), number) for kind, number in re.findall(r"\b(Figure|Fig\.|Table)\s*(\d+)\b", str(value), re.I)}


def canonical_archive_ref(paper):
    if paper.get("archive_id"):
        return paper["archive_id"].strip()
    u = paper.get("source_url", "")
    m = re.search(r"arxiv\.org/(?:abs|pdf|html)/([0-9]{4}\.[0-9]{4,5}(?:v[0-9]+)?|[a-z-]+/[0-9]{7}(?:v[0-9]+)?)", u, re.I)
    if m:
        return f"arXiv:{m.group(1)}"
    patterns = [
        (r"openreview\.net/(?:forum|pdf)\?id=([^&#]+)", "OpenReview"),
        (r"aclanthology\.org/([^/?#]+?)(?:\.pdf)?/?$", "ACL"),
        (r"proceedings\.mlr\.press/([^?#]+?)(?:\.html|\.pdf)?$", "PMLR"),
        (r"proceedings\.neurips\.cc/paper_files/paper/([0-9]{4})/[^?#]*/([^/?#]+?)(?:-Paper|-Abstract)?\.(?:html|pdf)$", "NeurIPS"),
        (r"ojs\.aaai\.org/index\.php/AAAI/article/view/([0-9]+)", "AAAI"),
        (r"openaccess\.thecvf\.com/content/([^/?#]+)/[^?#]*/([^/?#]+?)\.(?:html|pdf)$", "CVF"),
        (r"dl\.acm\.org/doi/(?:abs/|pdf/)?(10\.[^?#]+)", "DOI"),
        (r"ieeexplore\.ieee\.org/document/([0-9]+)", "IEEE"),
        (r"usenix\.org/conference/([^/?#]+)/presentation/([^/?#]+)", "USENIX"),
        (r"doi\.org/(10\.[^?#]+)", "DOI"),
        (r"biorxiv\.org/content/(10\.[^?#v]+(?:v[0-9]+)?)", "bioRxiv"),
        (r"medrxiv\.org/content/(10\.[^?#v]+(?:v[0-9]+)?)", "medRxiv"),
        (r"pubmed\.ncbi\.nlm\.nih\.gov/([0-9]+)", "PMID"),
        (r"pmc\.ncbi\.nlm\.nih\.gov/articles/(PMC[0-9]+)", "PMC"),
        (r"zenodo\.org/(?:records?|doi)/([^/?#]+)", "Zenodo"),
        (r"papers\.ssrn\.com/sol3/papers\.cfm\?abstract_id=([0-9]+)", "SSRN"),
        (r"hal\.science/(hal-[0-9]+(?:v[0-9]+)?)", "HAL"),
        (r"osf\.io/(?:preprints/[^/]+/)?([a-z0-9]+)", "OSF"),
        (r"semanticscholar\.org/paper/(?:[^/]+/)?([0-9a-f]{40})", "S2"),
    ]
    for pat, prefix in patterns:
        hit = re.search(pat, u, re.I)
        if hit:
            val = "/".join(g for g in hit.groups() if g)
            return val if prefix == "PMC" else f"{prefix}:{val}"
    return paper.get("archive_source") or paper.get("publication_source") or paper["id"]


def paper_code_sort_key(code):
    m = re.fullmatch(r"([A-Z])([1-9][0-9]*)", code)
    if not m:
        return (99, code, 0)
    letter, num = m.group(1), int(m.group(2))
    order = 0 if letter == "A" else (1 if letter == "L" else 2 + ord(letter) - ord("B"))
    return (order, letter, num)


def canonical_footnote_key(term):
    t = term.strip().lower()
    return re.sub(r"@(?:\d+|[a-z])$", "@k", t)


def slide_reading_text(slide):
    return "\n".join([
        slide.get("title", ""),
        slide.get("lead", ""),
        *[c.get("title", "") + "\n" + c.get("text", "") for c in slide.get("cards", [])],
        *[n.get("title", "") + "\n" + n.get("text", "") for n in slide.get("figure_notes", [])],
        *[f.get("caption", "") for f in slide_figures(slide)],
        slide.get("takeaway", ""),
    ])


def footnote_reading_pos(term, reading_text):
    low = reading_text.lower()
    t = term.strip().lower()
    idx = low.find(t)
    if idx != -1:
        return idx
    norm_low = re.sub(r"@(?:\d+|[a-z])(?![a-z0-9_])", "@k", low)
    idx = norm_low.find(canonical_footnote_key(t))
    return idx if idx != -1 else 10**9


def validate_visuals(paper):
    slides=keyed(paper["slides"], "slide")
    claims=keyed(paper["claims"], "claim")
    inventory=keyed(paper.get("visuals", []), "visual")
    grouped_assets=[(slide,figure) for slide in slides.values() if "figures" in slide for figure in slide_figures(slide)]
    for grouped_slide,figure in grouped_assets:
        require(sum(other.get("src")==figure.get("src") and other.get("source_url")==figure.get("source_url") for candidate in slides.values() for other in slide_figures(candidate))==1, "Grouped original must have one unique occurrence; link to its existing target")
    for visual in inventory.values():
        require(visual.get("kind") in {"figure", "table"}, "Visual kind must be figure/table")
        require(bool(visual.get("locator")) and bool(visual.get("reason")), "Visual needs locator and relevance reason")
        require(visual.get("status") in {"ready", "missing"}, "Visual status must be ready/missing")
        require(isinstance(visual.get("claim_ids"), list) and all(c in claims for c in visual["claim_ids"]), "Unknown visual claim")
        target=slides.get(visual.get("slide_id"))
        require(visual["status"]=="ready" and target is not None and bool(slide_figures(target)), "Required original visual missing; handoff is pending")
        require(bool(visual_labels(visual["locator"]) & set().union(*(visual_labels(f["locator"]) for f in slide_figures(target)))), "Visual target locator mismatch")
    for slide in slides.values():
        refs=slide.get("visual_refs", [])
        require(isinstance(refs,list) and all(v in inventory for v in refs), "Unknown slide visual_refs")
        if slide["appendix"]:continue
        labels=set().union(*(visual_labels(claims[c]["locator"]) for c in slide["claim_ids"])) if slide["claim_ids"] else set()
        labels |= visual_labels(" ".join([slide.get("lead", ""), *[c.get("text", "") for c in slide.get("cards", [])]]))
        for label in labels:
            targets=[s for s in slides.values() if slide_figures(s) and any(label in visual_labels(f["locator"]) for f in slide_figures(s))]
            require(any(not t["appendix"] and t.get("figure_role")=="key" for t in targets), f"{paper['id']}/{slide['id']}: main argument references {label}; embed the original as a key narrative figure/table")
            require(any(t is slide or any(link["paper_id"]==paper["id"] and link["slide_id"]==t["id"] for link in slide["links"]) for t in targets if not t["appendix"] and t.get("figure_role")=="key"), "Referenced main visual needs an explicit target link")
        for vid in refs:
            visual=inventory[vid];target=slides[visual["slide_id"]]
            require(not target["appendix"] and target.get("figure_role")=="key", "Main visual dependency must target a key narrative slide")
            require(target is slide or any(link["paper_id"]==paper["id"] and link["slide_id"]==target["id"] for link in slide["links"]), "Main slide needs an explicit link to its shared visual target")


def validate(data, base):
    require(data.get("schema_version") == 1, "schema_version must equal 1")
    require(data.get("language") in LOCALES, "language must be zh-CN or en-US")
    require(bool(data.get("title")), "Missing collection title")
    if "collection_label" in data:
        require(isinstance(data["collection_label"], str) and bool(data["collection_label"].strip()), "collection_label must be nonempty text")
    require(data.get("content_kind", "papers") in {"papers", "study"}, "content_kind must be papers or study")
    if "tagline_terms" in data or data.get("content_kind") == "study":
        terms = data.get("tagline_terms")
        require(isinstance(terms, list) and 2 <= len(terms) <= 3, "tagline_terms needs two or three phrase groups")
        require(all(isinstance(term, str) and term.strip() == term and bool(term) and not re.search(r"[・·×,\n\r<>]", term) for term in terms), "Use nonempty plain phrase groups without embedded separators")
        require(data.get("content_kind", "papers") != "papers" or terms == ["READ", "THINK", "PRESENTATION"], "Paper tagline is fixed")
    scope = data.get("scope", {})
    for field in ["question", "approved_full_text", "max_metadata_records", "max_full_text", "stop_conditions", "search_log", "exclusions"]:
        require(field in scope, f"Missing scope.{field}")
    require(isinstance(scope["approved_full_text"], list), "approved_full_text must be a list")
    for budget in ["max_metadata_records", "max_full_text"]:
        require(type(scope[budget]) is int and scope[budget] >= 0, f"Invalid scope.{budget}")
    require(len(scope["approved_full_text"]) <= scope["max_full_text"], "Approved full-text set exceeds budget")
    papers = keyed(data.get("papers", []), "paper")
    require(bool(papers), "At least one paper is required")
    require(set(scope["approved_full_text"]) <= set(papers), "Unknown approved paper id")
    require("index" not in papers, "Paper id index conflicts with collection index.html")
    if len(papers) > 5:
        topics = {p.get("topic", "").strip() for p in papers.values() if p.get("topic", "").strip()}
        require(len(topics) <= 5, f"Collection has {len(topics)} topic groups; compress into <=5 groups")
    for pid, paper in papers.items():
        for field in ["title", "source_url", "version", "topic", "summary", "score", "read_coverage", "claims", "examples", "slides"]:
            require(field in paper, f"{pid}: missing {field}")
        url(paper["source_url"])
        for source_field in ["publication_source", "archive_source"]:
            if source_field in paper:
                require(isinstance(paper[source_field], str) and bool(paper[source_field].strip()), f"{pid}: {source_field} must be a nonempty verified source label")
        if "arxiv.org/" in paper["source_url"]:
            require(re.search(r"v[1-9][0-9]*(?:$|[?#])", paper["source_url"]) is not None, f"{pid}: pin arXiv version")
        if "report_path" in paper:
            report = (base / paper["report_path"]).resolve()
            require(not Path(paper["report_path"]).is_absolute() and report.is_relative_to(base.resolve()) and report.is_file(), f"{pid}: report path missing or outside bundle")
        cov = paper["read_coverage"]
        require(cov.get("status") in {"full-text", "partial", "metadata-only"}, f"{pid}: invalid read coverage")
        require(isinstance(cov.get("read"), list) and isinstance(cov.get("unread"), list), f"{pid}: read/unread lists required")
        require(not (cov["status"] == "full-text" and cov["unread"]), f"{pid}: unread material cannot be full-text")
        require(cov["status"] == "metadata-only" or pid in scope["approved_full_text"], f"{pid}: full-text reading not approved")
        claims = keyed(paper["claims"], f"{pid} claim")
        score = paper["score"]
        require(isinstance(score, dict) and type(score.get("value")) is int and 1 <= score["value"] <= 4, f"{pid}: score.value must be an integer from 1 to 4; no deferred scores")
        require(isinstance(score.get("rationale"), str) and bool(score["rationale"].strip()), f"{pid}: score requires a rationale")
        require(isinstance(score.get("claim_ids"), list) and bool(score["claim_ids"]) and all(c in claims for c in score["claim_ids"]), f"{pid}: score requires existing evidence claim_ids")
        require(cov["status"] != "metadata-only", f"{pid}: analyze the paper before assigning a collection score")
        if "paper_code" in paper:
            require(isinstance(paper["paper_code"], str) and bool(re.fullmatch(r"[A-Z][1-9][0-9]*", paper["paper_code"])), f"{pid}: paper_code must match [A-Z][1-9][0-9]*")
            if paper["paper_code"].startswith("L"):
                require(score["value"] == 4, f"{pid}: L-group paper_code requires 4/4 score")
        if "short_title" in paper:
            require(isinstance(paper["short_title"], str) and bool(paper["short_title"].strip()), f"{pid}: short_title must be nonempty")
        if "archive_id" in paper:
            require(isinstance(paper["archive_id"], str) and bool(paper["archive_id"].strip()), f"{pid}: archive_id must be nonempty")
        examples = keyed(paper["examples"], f"{pid} example")
        slides = keyed(paper["slides"], f"{pid} slide")
        require(bool(slides), f"{pid}: no slides")
        aliases=set()
        for entry in slides.values():
            require(isinstance(entry.get("aliases",[]),list), "Slide aliases must be a list")
            for alias in entry.get("aliases",[]):
                require(isinstance(alias,str) and SLUG.fullmatch(alias) and alias not in slides and alias not in aliases, "Invalid or duplicate slide alias")
                aliases.add(alias)
        if "source_outline" in paper:
            outline = paper["source_outline"]
            require(isinstance(outline, dict) and bool(outline.get("label")) and bool(outline.get("items")), "source_outline needs label and items")
            outline_ids = set()
            for item in outline["items"]:
                require(isinstance(item.get("id"), str) and item["id"] not in outline_ids, "Duplicate/invalid source outline id")
                outline_ids.add(item["id"])
                require(bool(item.get("title")) and bool(item.get("locator")), "Source outline item needs title and locator")
                require(bool(item.get("slide_ids")) and all(sid in slides for sid in item["slide_ids"]), "Source outline needs existing slide targets")
                require(item.get("coverage") in {"dedicated", "merged", "deferred"}, "Invalid source outline coverage")
                require(item["coverage"] != "merged" or bool(item.get("note")), "Merged source outline needs a visible explanation")
        for claim in claims.values():
            require(claim.get("kind") in {"paper-claim", "external-evidence", "analyst-inference"}, "Invalid claim kind")
            require(bool(claim.get("text")) and bool(claim.get("locator")) and "limits" in claim, "Claim needs text, locator and limits")
            url(claim.get("url", ""))
        for example in examples.values():
            require(example.get("kind") in {"teaching", "original", "reproduction"}, "Invalid example kind")
            require(example.get("execution") in {"passed", "not-run", "failed"}, "Invalid execution status")
            for field in ["code", "source_locator", "language", "run_command", "expected_output", "actual_output", "limitations", "steps"]:
                require(field in example, f"Missing example.{field}")
            require(bool(example["code"]), "Empty example code")
            require(example["execution"] != "passed" or bool(example["actual_output"]), "Passed example requires actual output")
            for step in example["steps"]:
                require(bool(step.get("explanation")) and "state" in step and bool(step.get("lines")), "Step needs lines, explanation and state")
                require(all(type(n) is int and 1 <= n <= len(example["code"].splitlines()) for n in step["lines"]), "Code line mapping out of range")
        seen_deck_fn_keys = set()
        for slide in slides.values():
            require(bool(slide.get("title")), "Missing slide title")
            for field in ["chapter", "lead", "cards", "claim_ids", "links"]:
                require(field in slide, f"Missing slide.{field}")
            require(isinstance(slide.get("appendix"), bool), "Slide requires appendix boolean")
            for cid in slide.get("claim_ids", []):
                require(cid in claims, f"Unknown claim: {pid}/{cid}")
            if "example_id" in slide:
                require(slide["example_id"] in examples, f"Unknown example: {pid}/{slide['example_id']}")
            if "text_scroll_reason" in slide:
                require(isinstance(slide["text_scroll_reason"],str) and bool(slide["text_scroll_reason"].strip()), "Text scrolling exception requires a reason")
            slide_text = " ".join([
                slide.get("title", ""),
                slide.get("lead", ""),
                *[c.get("title", "") + " " + c.get("text", "") for c in slide.get("cards", [])],
                *[n.get("title", "") + " " + n.get("text", "") for n in slide.get("figure_notes", [])],
                *[f.get("caption", "") for f in slide_figures(slide)],
                slide.get("takeaway", ""),
            ])
            slide_text_norm = re.sub(r"@(?:\d+|[a-z])(?![a-z0-9_])", "@k", slide_text.lower())
            if "footnotes" in slide:
                require(isinstance(slide["footnotes"], list), "slide.footnotes must be a list")
                for fn in slide["footnotes"]:
                    require(isinstance(fn, dict) and isinstance(fn.get("term"), str) and bool(fn["term"].strip()) and isinstance(fn.get("note"), str) and bool(fn["note"].strip()), "Each footnote needs nonempty term and note")
                    term_key = canonical_footnote_key(fn["term"])
                    require(term_key not in seen_deck_fn_keys, f"{pid}/{slide['id']}: duplicate footnote across same deck (or specialized @N instance): {fn['term']}")
                    seen_deck_fn_keys.add(term_key)
                    require(fn["term"].strip().lower() in slide_text.lower() or term_key in slide_text_norm, f"{pid}/{slide['id']}: footnote term must appear on the slide: {fn['term']}")
                    sentences = [seg for seg in re.split(r"[。！？!?]+|\.\s+", fn["note"].strip()) if seg.strip()]
                    require(len(sentences) <= 1, f"{pid}/{slide['id']}: same-slide footnote must be a single concise sentence: {fn['term']}")
            uncommon_tokens = set(re.findall(r"\b(?:Union|pass|Maj|Best-of|Recall|Hit)@[a-zA-Z0-9]+\b", slide_text))
            if uncommon_tokens:
                missing_terms = sorted(t for t in uncommon_tokens if canonical_footnote_key(t) not in seen_deck_fn_keys)
                require(not missing_terms, f"{pid}/{slide['id']}: uncommon notation requires first-occurrence footnote in deck: {', '.join(missing_terms)}")
            for card in slide.get("cards", []):
                require(card.get("tone", "indigo") in {"indigo", "emerald", "amber", "rose"}, "Invalid card tone")
            if "figure_role" in slide:
                require(slide["figure_role"] in {"key", "reference"}, "figure_role must be key or reference")
            if "figure_layout" in slide:
                require(slide["figure_layout"] in {"auto", "left", "right", "top", "bottom", "full"}, "Invalid figure_layout")
            if "figure_notes" in slide:
                require(isinstance(slide["figure_notes"], list), "figure_notes must be a card array")
                for note in slide["figure_notes"]:
                    require(isinstance(note, dict) and isinstance(note.get("title"), str) and isinstance(note.get("text"), str), "Figure note needs title and text")
                    require(note.get("tone", "indigo") in {"indigo", "emerald", "amber", "rose"}, "Invalid figure note tone")
            if "figures" in slide:
                require("figure" not in slide and isinstance(slide["figures"],list) and 1 <= len(slide["figures"]) <= 3, "Use figure or one-to-three figures, not both")
                require(isinstance(slide.get("figure_group_context"),str) and bool(slide["figure_group_context"].strip()), "Grouped originals require shared figure_group_context")
            for fig in slide_figures(slide):
                require(all(fig.get(k) for k in ["src", "alt", "caption", "source_url", "locator"]), "Incomplete figure provenance")
                asset = (base / fig["src"]).resolve()
                require(not Path(fig["src"]).is_absolute() and asset.is_relative_to(base.resolve()), "Figure must be a relative asset inside bundle")
                require(asset.is_file() and asset.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".gif"}, "Figure asset missing or unsupported (use raster)")
                url(fig["source_url"])
    for pid, paper in papers.items():
        validate_visuals(paper)
        for slide in paper["slides"]:
            for link in slide.get("links", []):
                target = papers.get(link.get("paper_id"))
                require(target is not None, "Unknown linked paper")
                require(link.get("slide_id") in keyed(target["slides"], "slide"), "Unknown linked slide")
    for relation in keyed(data.get("relations", []), "relation").values():
        require(relation.get("from") in papers and relation.get("to") in papers, "Relation endpoint missing")
        require(relation.get("type") in {"cites", "extends", "supports", "contradicts", "similar", "replicates"}, "Invalid relation type")
        require(relation.get("status") in {"verified", "provisional", "unresolved"}, "Invalid relation status")
        require(bool(relation.get("statement")), "Missing relation statement")
        evidence = relation.get("evidence", [])
        if relation["status"] == "verified":
            require(bool(evidence), "Verified relation requires evidence")
            if relation["type"] in {"cites", "extends", "supports", "contradicts", "similar", "replicates"}:
                require({e.get("paper_id") for e in evidence} >= {relation["from"], relation["to"]}, "Evidence relation needs both papers")
        for entry in evidence:
            require(entry.get("paper_id") in papers, "Unknown evidence paper")
            require(entry.get("claim_id") in keyed(papers[entry["paper_id"]]["claims"], "claim"), "Unknown evidence claim")
        comparison = relation.get("comparability", {})
        require(comparison.get("status") in {"comparable", "not-comparable", "not-assessed"} and bool(comparison.get("reason")), "Missing comparability judgment")
        nav = relation.get("navigation", {})
        for end, field in [("from", "from_slide"), ("to", "to_slide")]:
            require(nav.get(field) in keyed(papers[relation[end]]["slides"], "slide"), "Invalid relation navigation")
    coded_papers = [p for p in data["papers"] if "paper_code" in p]
    if coded_papers:
        require(len(coded_papers) == len(data["papers"]), "If paper_code is used, every paper in the collection must have a paper_code")
        code_groups = {}
        seen_codes = set()
        for p in coded_papers:
            code = p["paper_code"]
            require(code not in seen_codes, f"Duplicate paper_code: {code}")
            seen_codes.add(code)
            code_groups.setdefault(code[0], []).append(int(code[1:]))
        for letter, nums in code_groups.items():
            require(sorted(nums) == list(range(1, len(nums) + 1)), f"Paper code group {letter} must be numbered continuously from 1 without gaps: {sorted(nums)}")
    return papers

def highlighted_lines(source, language):
    """Escaped source scaffold; PrismJS tokenizes the full block in the browser."""
    return "".join(f'<span class="code-line" data-line="{i}">{text(line)}</span>' for i, line in enumerate(source.splitlines() or [""], 1))

def presentation_css():
    vendor = ROOT / "assets/vendor"
    css_path = vendor / "katex/dist/katex.min.css"
    css = css_path.read_text()
    def embed_font(match):
        relative = match[1].strip('\'"')
        if relative.endswith(".woff2"):
            encoded = base64.b64encode((css_path.parent / relative).read_bytes()).decode()
            return f"url(data:font/woff2;base64,{encoded}) format('woff2')"
        return ""
    # Keep only modern WOFF2 sources; no relative font request survives embedding.
    css = re.sub(r"url\(([^)]+)\)\s*format\([^)]+\),?", embed_font, css)
    prism = (vendor / "prismjs/themes/prism.css").read_text()
    return (vendor / "reveal.js/dist/reveal.css").read_text() + "\n" + css + "\n" + prism + "\n" + (ROOT / "assets/style.css").read_text()

def presentation_js():
    vendor = ROOT / "assets/vendor"
    paths = ["reveal.js/dist/reveal.js", "prismjs/components/prism-core.min.js", "prismjs/components/prism-clike.min.js", "prismjs/components/prism-javascript.min.js", "prismjs/components/prism-python.min.js", "prismjs/components/prism-json.min.js", "prismjs/components/prism-bash.min.js", "prismjs/components/prism-sql.min.js", "katex/dist/katex.min.js", "katex/dist/contrib/auto-render.min.js"]
    licenses = "\n".join("/* " + (vendor / package / "LICENSE").read_text().replace("*/", "* /") + " */" for package in ["katex", "prismjs", "reveal.js"])
    runtime = licenses + "\nwindow.Prism={manual:true};\n" + "\n;\n".join((vendor / path).read_text() for path in paths)
    runtime += "\n;\n" + (ROOT / "assets/code.js").read_text()
    # Inline scripts must never be terminated by library source text.
    return re.sub(r"</script", r"<\/script", runtime, flags=re.I)

def code_block(source, language, title, zh):
    language = language if re.fullmatch(r"[a-z0-9-]+", language) else "text"
    return (f'<div class="code-panel"><div class="code-toolbar"><span class="code-label">{text(title)}</span>'
            f'<span class="code-language">{text(language.upper())}</span><button class="copy-code" type="button">{"复制" if zh else "Copy"}</button>'
            f'<span class="copy-status" role="status"></span></div><pre tabindex="0" aria-label="{text(title)}"><code class="language-{language}">{highlighted_lines(source, language)}</code></pre></div>')

def render_example(ex, zh):
    steps = "".join(f'<button class="step" type="button" data-lines="{text(json.dumps(s["lines"]))}" aria-pressed="false"><strong>{i}. {text(s["explanation"])}</strong><span>{text(s["state"])}</span></button>' for i, s in enumerate(ex["steps"], 1))
    labels = {"teaching": "教学", "original": "原始", "reproduction": "复现", "passed": "已通过", "not-run": "未运行", "failed": "失败"} if zh else {}
    def parsed(value):
        try:
            return json.loads(value)
        except (ValueError, TypeError):
            return value
    record = json.dumps({"command": ex["run_command"], "expected": parsed(ex["expected_output"]), "actual": parsed(ex["actual_output"]), "execution": ex["execution"]}, ensure_ascii=False, indent=2)
    code = code_block(ex["code"], ex["language"], "教学函数" if zh else "Teaching function", zh)
    execution = code_block(record, "json", "运行记录" if zh else "Execution record", zh)
    return f'<div class="example">{code}<div class="steps"><p class="badge">{text(labels.get(ex["kind"], ex["kind"]))} · {text(labels.get(ex["execution"], ex["execution"]))}</p>{steps}<p>{text(ex["limitations"])}</p><small>{text(ex["source_locator"])}</small><details><summary>{"运行记录" if zh else "Execution record"}</summary>{execution}</details></div></div>'

def language_link(alternate, paper_id=None):
    if not alternate:
        return ""
    target = str(Path(alternate).parent / f"{paper_id}.html") if paper_id else alternate
    locale = Path(alternate).parent.name
    require(locale in LOCALES, "Unknown alternate locale")
    return f'<a class="language-switch" href="{text(target)}" hreflang="{locale}">{LOCALES[locale]}</a>'

def paper_source_key(value):
    """Normalize a paper identity without conflating every URL on the same host."""
    parsed = urlparse(value)
    host = (parsed.hostname or "").lower().removeprefix("www.")
    if host in {"arxiv.org", "export.arxiv.org"}:
        match = re.match(r"/(?:abs|pdf|html)/(.+?)(?:\.pdf)?$", parsed.path)
        if match:
            return "arxiv:" + re.sub(r"v[0-9]+$", "", match[1])
    if host in {"doi.org", "dx.doi.org"}:
        return "doi:" + parsed.path.strip("/").lower()
    return host + parsed.path.rstrip("/")

def format_locator(value):
    """Normalize presentation punctuation, never invent sections or page ranges."""
    value = re.sub(r"\bPDF\s+(?:p(?:age)?\.?\s*)?", "p.", value, flags=re.I)
    value = re.sub(r"\bp\.\s*", "p.", value)
    value = re.sub(r"\s*[,，]\s*", ", ", value)
    return value.strip()

REL_LABELS = {
    "zh-CN": {"cites": "引用脉络", "extends": "扩展自", "supports": "相互印证", "contradicts": "张力/反证", "similar": "平行对照", "replicates": "复现对照"},
    "en-US": {"cites": "Cites", "extends": "Extends", "supports": "Supports", "contradicts": "Tension", "similar": "Parallel", "replicates": "Replicates"},
}


def compact_link_label(label, max_chars=46):
    """Strip verification status tags from slide link copy and trim to fit."""
    cleaned = re.sub(r"[（(]\s*(?:已核实|暂定对照|暂定|未决|待核|verified|provisional|unresolved)\s*[）)]", "", str(label), flags=re.I)
    cleaned = re.sub(r"\s*·\s*(?:verified|provisional|unresolved|已核实|暂定对照|暂定|未决)\b", "", cleaned, flags=re.I)
    cleaned = re.sub(r"\s*→\s*", " → ", cleaned).strip()
    if len(cleaned) > max_chars:
        cleaned = cleaned[:max_chars - 1].rstrip(" ，,;；:：") + "…"
    return cleaned


def figure_link_label(link, data):
    label = link["label"]
    if label.startswith(("查看图表：", "View figure: ")):
        paper = next((p for p in data["papers"] if p["id"] == link["paper_id"]), None)
        target = next((s for s in paper["slides"] if s["id"] == link["slide_id"]), None) if paper else None
        if target and slide_figures(target):
            prefix = "查看图表：" if label.startswith("查看图表：") else "View figure: "
            return prefix + "; ".join(format_locator(f["locator"]) for f in slide_figures(target))
    return compact_link_label(label)

def render_reference(label, source, paper, limits=""):
    escaped = text(label)
    title = f' title="{text(limits)}"' if limits else ""
    if paper_source_key(source) == paper_source_key(paper["source_url"]):
        return f'<span class="citation-marker"{title}>{escaped}</span>'
    return f'<a class="reference-link" href="{url(source)}"{title}>{escaped}</a>'

def slide_source(paper):
    if paper.get("publication_source"):
        return paper["publication_source"].strip()
    if paper.get("archive_source"):
        return paper["archive_source"].strip()
    parsed = urlparse(paper["source_url"])
    host = (parsed.hostname or "").lower().removeprefix("www.")
    if host in {"arxiv.org", "export.arxiv.org"}:
        match = re.search(r"/(?:abs|pdf|html)/(.+?)(v[0-9]+)?(?:\.pdf)?$", parsed.path)
        if match:
            version = match[2] or paper["version"]
            return f"arXiv {match[1]} {version}"
    archive_names = {"biorxiv.org":"bioRxiv", "medrxiv.org":"medRxiv", "chemrxiv.org":"ChemRxiv", "osf.io":"OSF", "zenodo.org":"Zenodo", "preprints.org":"Preprints.org", "ssrn.com":"SSRN", "papers.ssrn.com":"SSRN", "eprints.iacr.org":"IACR ePrint"}
    archive = archive_names.get(host, host)
    # Preserve the recorded identity/version literally rather than infer metadata.
    return f"{archive} {paper['version']}".strip()

def organize_figure_appendix(data, base):
    """Keep key artwork in the narrative; collect reference artwork in the appendix."""
    import hashlib
    for paper in data["papers"]:
        slides = paper["slides"]
        used_ids = {slide["id"] for slide in slides}
        grouped = {}
        for slide in slides:
            if "figure" not in slide:
                continue
            figure = slide["figure"]
            digest = hashlib.sha256((base / figure["src"]).read_bytes()).hexdigest()
            grouped.setdefault((paper_source_key(figure["source_url"]), digest), []).append(slide)
        added = []
        for group in grouped.values():
            # Classification is an author/research decision, not inferred from pixels.
            key_slide = next((slide for slide in group if slide.get("figure_role") == "key"), None)
            if key_slide is not None:
                target = key_slide
                target["appendix"] = False
            else:
                target = next((slide for slide in group if slide["appendix"]), None)
                if target is None:
                    origin = group[0]
                    figure = origin["figure"]
                    sid = "appendix-" + origin["id"] + "-figure"
                    while sid in used_ids:
                        sid += "-original"
                    used_ids.add(sid)
                    target = {"id":sid, "title":figure["caption"], "chapter":"图表附录" if data["language"] == "zh-CN" else "Figure appendix", "lead":"", "cards":[], "claim_ids":list(origin["claim_ids"]), "links":[], "appendix":True, "takeaway":"点击图表可查看全分辨率" if data["language"] == "zh-CN" else "Select the figure to view full resolution", "figure":dict(figure), "figure_role":"reference", "figure_notes":origin.get("figure_notes", []), "figure_layout":origin.get("figure_layout", "auto")}
                    added.append(target)
            for origin in group:
                if origin is target:
                    continue
                origin.pop("figure")
                forward = {"paper_id":paper["id"], "slide_id":target["id"], "label":("查看图表：" if data["language"] == "zh-CN" else "View figure: ") + format_locator(target["figure"]["locator"])}
                backward = {"paper_id":paper["id"], "slide_id":origin["id"], "label":("返回：" if data["language"] == "zh-CN" else "Return: ") + origin["title"]}
                if forward not in origin["links"]:
                    origin["links"].append(forward)
                if backward not in target["links"]:
                    target["links"].append(backward)
        combined = slides + added
        paper["slides"] = [s for s in combined if not s["appendix"]] + [s for s in combined if s["appendix"]]

def render_paper(paper, data, base, alternate=None):
    zh = data["language"] == "zh-CN"
    claims = keyed(paper["claims"], "claim")
    examples = keyed(paper["examples"], "example")
    sections, toc = [], []
    for number, slide in enumerate(paper["slides"], 1):
        sid = slide["id"]
        toc.append(f'<a href="#slide-{sid}">{number:02} · {text(slide["title"])}</a>')
        cards = "".join(f'<article class="card {text(c.get("tone", "indigo"))}"><h3>{text(c["title"])}</h3><p>{text(c["text"])}</p></article>' for c in slide.get("cards", []))
        body = f'<div class="cards">{cards}</div>' if cards else ""
        if "example_id" in slide:
            body += render_example(examples[slide["example_id"]], zh)
        if slide_figures(slide):
            artworks=[]
            for fig in slide_figures(slide):
                asset = base / fig["src"]
                mime = mimetypes.guess_type(asset.name)[0]
                encoded = base64.b64encode(asset.read_bytes()).decode()
                # Render one semantic caption only; original text remains available as
                # provenance when a localized caption is supplied by the author.
                artwork = f'<figure class="paper-figure"><button class="zoom" type="button" aria-label="{text(fig["alt"])}"><img src="data:{mime};base64,{encoded}" alt="{text(fig["alt"])}"></button><figcaption><span class="figure-caption">{text(fig["caption"])}</span></figcaption></figure>'
                artworks.append(artwork)
            artwork = "".join(artworks)
            if "figures" in slide:artwork = '<div class="figure-gallery" style="--figure-count:'+str(len(artworks))+'">'+artwork+'</div>'
            notes = slide.get("figure_notes", slide.get("cards", []))
            note_cards = "".join(f'<article class="card {text(c.get("tone", "indigo"))}"><h3>{text(c["title"])}</h3><p>{text(c["text"])}</p></article>' for c in notes)
            preference = slide.get("figure_layout", "auto")
            body = f'<div class="figure-layout" data-preference="{text(preference)}" data-layout="full" data-has-notes="{str(bool(notes)).lower()}">{artwork}<div class="figure-notes"><div class="cards">{note_cards}</div></div></div>'
        reference_items = []
        for figure in slide_figures(slide):
            reference_items.append((format_locator(figure["locator"]), figure["source_url"], ""))
        for cid in slide.get("claim_ids", []):
            claim = claims[cid]
            locator = format_locator(claim["locator"])
            if not any(label == locator and paper_source_key(source) == paper_source_key(claim["url"]) for label, source, _ in reference_items):
                reference_items.append((locator, claim["url"], claim["kind"] + ": " + claim["limits"]))
        refs = "".join(render_reference(label, source, paper, limits) for label, source, limits in reference_items)
        links = list(slide.get("links", []))
        seen_targets = {(l["paper_id"], l["slide_id"]) for l in links}
        papers_by_id = {p["id"]: p for p in data["papers"]}
        rel_map = REL_LABELS[data["language"]]
        for rel in data.get("relations", []):
            if rel["from"] == paper["id"] and rel["navigation"]["from_slide"] == sid:
                target_key = (rel["to"], rel["navigation"]["to_slide"])
                if target_key not in seen_targets:
                    seen_targets.add(target_key)
                    target_title = papers_by_id[rel["to"]]["title"]
                    links.append({"paper_id": rel["to"], "slide_id": rel["navigation"]["to_slide"], "label": f'{rel_map.get(rel["type"], rel["type"])} → {target_title}'})
        nav_items = "".join(f'<a class="cross-link" href="{text(l["paper_id"])}.html#slide-{text(l["slide_id"])}">{text(figure_link_label(l, data))}</a>' for l in links)
        nav = f'<nav class="cross-links" aria-label="{"关联跳转" if zh else "Related slides"}">{nav_items}</nav>' if nav_items else ""
        reading_text = slide_reading_text(slide)
        ordered_fns = sorted(slide.get("footnotes", []), key=lambda fn: footnote_reading_pos(fn["term"], reading_text))
        fn_items = "".join(f'<span class="footnote-item"><strong>{text(fn["term"])}</strong>：{text(fn["note"])}</span>' if zh else f'<span class="footnote-item"><strong>{text(fn["term"])}</strong>: {text(fn["note"])}</span>' for fn in ordered_fns)
        footnotes_html = f'<aside class="slide-footnotes" aria-label="{"术语脚注" if zh else "Term footnotes"}">{fn_items}</aside>' if fn_items else ""
        tag = ("附录 · " if zh else "Appendix · ") if slide["appendix"] else ""
        heading = f'{tag}{slide.get("chapter", "")}・{slide_source(paper)}'
        scroll_exception = ' data-text-scroll-exception="true"' if slide.get("text_scroll_reason") else ""
        sections.append(f'<section class="slide"{scroll_exception} data-slide-heading="{text(heading)}" data-slide-aliases="{text(json.dumps(slide.get('aliases', [])))}" id="slide-{sid}" aria-label="{text(slide["title"])}"><header><span class="badge">{text(heading)}</span><span>{str(number).zfill(len(str(len(paper["slides"]))))} / {len(paper["slides"])}</span></header><h1>{text(slide["title"])}</h1><p class="lead">{text(slide.get("lead", ""))}</p><div class="slide-body">{body}{nav}</div>{footnotes_html}<p class="takeaway">{text(slide.get("takeaway", ""))}</p><footer>{refs}</footer></section>')
    template = (ROOT / "assets/deck.html").read_text()
    outline = paper.get("source_outline", {})
    outline_items = []
    for item in outline.get("items", []):
        targets = " / ".join(f'<a href="#slide-{text(sid)}">{text(item["title"])}</a>' for sid in item["slide_ids"])
        outline_items.append(f'<li data-source-id="{text(item["id"])}" data-coverage="{text(item["coverage"])}">{targets} {text(item.get("note", ""))}</li>')
    outline_html = f'<aside class="source-outline"><p>{text(outline["label"])}</p><ul>{"".join(outline_items)}</ul></aside>' if outline_items else ""
    labels = UI_LABELS[data["language"]]
    replacements = {"LANG": data["language"], "TITLE": text(paper["title"]), "SLIDES": "".join(sections), "TOC": "".join(toc), "OUTLINE": outline_html, "CSS": presentation_css(), "JS": (ROOT / "assets/deck.js").read_text(), "SUMMARY": text(paper["summary"]), "HOME": text(data.get("collection_label", labels["home"])), "CONTENTS": labels["overview"], "CLOSE": labels["close"], "PREV": labels["prev"], "NEXT": labels["next"], "PLAY": labels["autoplay"], "SPEED": labels["speed"], "IMAGEVIEW": "原图查看" if zh else "Original image viewer", "IMAGESIZE": "显示" if zh else "View", "IMAGEFIT": "完整适配" if zh else "Fit entire image", "LANGUAGE": deck_language_link(alternate, paper["id"], data["language"]), "UI": json.dumps(labels, ensure_ascii=True), "KEYS": text(keyboard_help(data["language"], bool(alternate)))}
    for name in ["theme", "laser", "fullscreen", "elapsed", "countdown", "tools", "navigation", "progress"]:
        replacements[name.upper()] = labels[name]
    replacements["JS"] = presentation_js() + "\n" + (ROOT / "assets/figure-layout.js").read_text() + "\n" + (ROOT / "assets/math-layout.js").read_text() + "\n" + replacements["JS"]
    # Single pass: inserted research text cannot turn into template directives.
    rendered = re.sub(r"@@([A-Z]+)@@", lambda m: replacements[m[1]], template)
    import importlib.util
    spec = importlib.util.spec_from_file_location("navigation_locale", ROOT / "scripts/navigation_locale.py")
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    validate_navigation = module.validate_navigation
    validate_navigation(rendered, data["language"])
    return rendered

def render_attribution(locales):
    messages = []
    for locale in LOCALES:
        if locale not in locales:
            continue
        link = f'<a href="{SKILL_URL}" target="_blank" rel="noopener noreferrer">crispe-deep-reading</a>'
        message = f'由 {link} 生成' if locale == "zh-CN" else f'Generated with {link}'
        messages.append(f'<p lang="{locale}">{message}</p>')
    return '<footer class="generator-credit">' + "".join(messages) + '</footer>'

def render_index(data, alternate=None):
    zh = data["language"] == "zh-CN"
    groups = {}
    for p in data["papers"]:
        groups.setdefault(p["topic"], []).append(p)
    sections, route_links = [], []
    for i, (topic, papers) in enumerate(groups.items(), 1):
        route_links.append(f'<a class="route-pill" href="#topic-{i}">{i:02} · {text(topic)} ({len(papers)})</a>')
        cards = "".join(f'<a class="paper-card" href="{text(p["id"])}.html"><span>{text(p["version"])}</span><h3>{text(p["title"])}</h3><strong class="paper-score" title="{text(p["score"]["rationale"])}">{"深读评分" if zh else "Reading score"} {p["score"]["value"]}/4</strong><p>{text(p["summary"])}</p><small>{text(p["read_coverage"]["status"])}</small></a>' for p in papers)
        sections.append(f'<section id="topic-{i}"><h2>{i:02} · {text(topic)}</h2><div class="paper-grid">{cards}</div></section>')
    route_nav = f'<nav class="route-nav" aria-label="{"主题分组" if zh else "Topic groups"}">{"".join(route_links)}</nav>' if len(groups) > 1 else ""
    concept_details = {k.strip().lower(): v for k, v in data.get("concepts", {}).items()} if isinstance(data.get("concepts"), dict) else {}
    term_records = {}
    for p in data["papers"]:
        is_bench = bool(p.get("benchmark"))
        for s in p["slides"]:
            for fn in s.get("footnotes", []):
                key = canonical_footnote_key(fn["term"])
                canonical_display = re.sub(r"@\d+$", "@k", fn["term"].strip())
                rec = term_records.setdefault(key, {"term": canonical_display, "note": fn["note"].strip(), "detail": fn.get("detail", "").strip(), "papers": set(), "benchmark": False, "refs": []})
                rec["papers"].add(p["id"])
                rec["benchmark"] = rec["benchmark"] or is_bench
                if fn.get("detail", "").strip() and not rec["detail"]:
                    rec["detail"] = fn["detail"].strip()
                if p["id"] not in {r[0] for r in rec["refs"]}:
                    rec["refs"].append((p["id"], s["id"], p["title"]))
    selected_concepts = [rec for key, rec in term_records.items() if len(rec["papers"]) >= 2 or rec["benchmark"]]
    selected_concepts.sort(key=lambda item: item["term"].lower())
    concept_cards = []
    for rec in selected_concepts:
        detail_text = concept_details.get(rec["term"].lower()) or rec["detail"] or rec["note"]
        source_links = " · ".join(f'<a href="{text(pid)}.html#slide-{text(sid)}">{text(ptitle)}</a>' for pid, sid, ptitle in rec["refs"])
        concept_cards.append(f'<article class="concept-card" data-term="{text(rec["term"])}"><h3>{text(rec["term"])}</h3><p>{text(detail_text)}</p><div class="concept-refs">{source_links}</div></article>')
    concepts_section = f'<section id="key-concepts"><h2>{"重要概念" if zh else "Key concepts"}</h2><div class="concept-grid">{"".join(concept_cards)}</div></section>' if concept_cards else ""
    relations = []
    for rel in data.get("relations", []):
        refs = []
        for evidence in rel["evidence"]:
            paper = next(p for p in data["papers"] if p["id"] == evidence["paper_id"])
            claim = next(c for c in paper["claims"] if c["id"] == evidence["claim_id"])
            refs.append(render_reference(f'{evidence["paper_id"]}: {claim["locator"]}', claim["url"], paper, claim["limits"]))
        relations.append(f'<article class="relation"><strong>{text(rel["from"])} → {text(rel["to"])} · {text(rel["type"])} · {text(rel["status"])}</strong><p>{text(rel["statement"])}</p><p>{text(rel["comparability"]["status"])}: {text(rel["comparability"]["reason"])}</p>{" · ".join(refs)}</article>')
    coded_list = [p for p in data["papers"] if p.get("paper_code")]
    paper_index_section = ""
    if coded_list:
        coded_list.sort(key=lambda p: paper_code_sort_key(p["paper_code"]))
        code_rows = []
        for p in coded_list:
            label = f'{p["paper_code"]}: {canonical_archive_ref(p)} - {p.get("short_title") or p["title"]}'
            code_rows.append(f'<li data-paper-code="{text(p["paper_code"])}"><a href="{text(p["id"])}.html">{text(label)}</a></li>')
        paper_index_section = f'<section id="paper-index"><h2>{"论文编号" if zh else "Paper index"}</h2><ul class="paper-code-list">{"".join(code_rows)}</ul></section>'
    css = presentation_css()
    scope = code_block(json.dumps(data["scope"], ensure_ascii=False, indent=2), "json", "阅读范围 · JSON" if zh else "Reading scope · JSON", zh)
    script = presentation_js()
    item_label = ("篇论文" if zh else "papers") if data.get("content_kind", "papers") == "papers" else ("个研究主题" if zh else "study topics")
    relation_label = ("论文关系与证据" if zh else "Connections and evidence") if data.get("content_kind", "papers") == "papers" else ("研究关联与证据" if zh else "Study connections and evidence")
    return f'<!doctype html><html lang="{data["language"]}"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{text(data["title"])}</title><style>{css}</style><body class="collection"><main>{language_link(alternate)}<p class="eyebrow">{text(collection_tagline(data))}</p><h1>{text(data["title"])}</h1><p class="intro">{text(data["scope"]["question"])}</p><p>{len(data["papers"])} {item_label} · {len(groups)} {"个主题分组" if zh else "topic groups"}</p>{route_nav}{"".join(sections)}{concepts_section}<section id="connections"><h2>{relation_label}</h2>{"".join(relations)}</section>{paper_index_section}<details><summary>{"阅读范围" if zh else "Reading scope"}</summary>{scope}</details>{render_attribution([data["language"]])}</main><script>{script}</script></body></html>'

def render_entry(locales, data=None):
    """Use exactly the generated languages, including the entry and credit."""
    available = [locale for locale in LOCALES if locale in locales]
    zh, en = "zh-CN" in available, "en-US" in available
    title = "论文精读 · Paper reading" if zh and en else "论文精读" if zh else "Paper reading"
    if data and data.get("content_kind") == "study":
        title = text(data["title"])
    tagline = collection_tagline(data or {})
    intro = "选择阅读语言 / Choose your reading language" if zh and en else "选择阅读语言" if zh else "Choose your reading language"
    links = "".join(f'<a class="locale-card" href="{locale}/index.html" hreflang="{locale}" lang="{locale}"><strong>{LOCALES[locale]}</strong><span>{locale}</span></a>' for locale in available)
    css = (ROOT / "assets/style.css").read_text()
    redirect = ""
    if len(available) == 1:
        target = json.dumps(available[0] + "/index.html")
        redirect = ('<script>(()=>{try{const target=new URL(' + target + ',location.href);'
                    'target.search=location.search;target.hash=location.hash;'
                    'location.replace(target.href);}catch(_){/* Keep the visible locale link usable. */}})();</script>')
    return f'<!doctype html><html lang="{available[0]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{css}</style></head><body class="collection"><main class="language-entry"><p class="eyebrow">{text(tagline)}</p><h1>{title}</h1><p class="intro">{intro}</p><nav class="locale-grid" aria-label="{intro}">{links}</nav>{render_attribution(available)}</main>{redirect}</body></html>'

def render_site(bundles):
    """Validate complete locale bundles first, then render the root and locale trees."""
    import copy
    bundles = [(copy.deepcopy(data), base) for data, base in bundles]
    for data, base in bundles:
        validate(data, base)  # Check local asset boundaries before reading bytes.
        organize_figure_appendix(data, base)
    rendered = {}
    paper_sets = []
    for data, base in bundles:
        papers = validate(data, base)
        locale = data["language"]
        require(locale not in paper_sets, f"Duplicate locale: {locale}")
        paper_sets.append(locale)
    for data, base in bundles:
        locale = data["language"]
        alternate = next((f"../{other}/index.html" for other in paper_sets if other != locale), None)
        for paper in data["papers"]:
            if alternate:
                other_data = next(d for d, _ in bundles if d["language"] != locale)
                other_paper = next((p for p in other_data["papers"] if p["id"] == paper["id"]), None)
                require(other_paper is not None, f"Translated paper missing: {paper['id']}")
                require({s["id"] for s in other_paper["slides"]} == {s["id"] for s in paper["slides"]}, f"Translated slide anchors differ: {paper['id']}")
            rendered[f"{locale}/{paper['id']}.html"] = render_paper(paper, data, base, alternate)
        rendered[f"{locale}/index.html"] = render_index(data, alternate)
    require(len({d.get("content_kind", "papers") for d, _ in bundles}) == 1, "Translated bundles must share content_kind")
    rendered["index.html"] = render_entry(paper_sets, bundles[0][0])
    return rendered

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle", type=Path)
    parser.add_argument("--translation", type=Path, action="append", default=[], help="Translated project bundle (currently zh-CN and en-US only)")
    parser.add_argument("--output", type=Path, help="Site root; language folders and entry index.html are generated automatically")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--html-slides", type=Path, help="Resolved external html-slides directory/SKILL.md when outside common skill roots")
    args = parser.parse_args()
    try:
        from resolve_html_slides import resolve
        dependency = resolve(args.html_slides) if not args.check else None
        bundles = [(json.loads(path.read_text()), path.parent) for path in [args.bundle, *args.translation]]
        rendered = render_site(bundles)
        if dependency:
            provenance = '<meta name="authoring-skill" content="html-slides"><meta name="authoring-skill-sha256" content="' + dependency["sha256"] + '">'
            rendered = {name: page.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + provenance, 1) for name, page in rendered.items()}
        if not args.check:
            require(args.output is not None, "Supply --output or --check")
            args.output.mkdir(parents=True, exist_ok=True)
            for name in rendered:
                destination = args.output / name
                require(not destination.is_symlink() and not destination.parent.is_symlink(), f"Refusing output symlink: {destination}")
            for name, content in rendered.items():
                destination = args.output / name
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_text(content)
        papers = sum(len(d["papers"]) for d, _ in bundles)
        slides = sum(len(p["slides"]) for d, _ in bundles for p in d["papers"])
        print(f"Validated {len(bundles)} locales, {papers} paper pages, {slides} slides; root language entry + {', '.join(d['language'] for d, _ in bundles)}")
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(1, f"Invalid bundle: {exc}\n")

if __name__ == "__main__":
    main()
