"""Validate generated navigation against its declared page locale (stdlib only)."""
import json
from html.parser import HTMLParser


class NavigationParser(HTMLParser):
    def __init__(self):
        super().__init__(); self.locale = None; self.labels = {}; self.controls = {}; self.current = None; self.dictionary = False; self.raw = ""; self.attributes = {}; self.legend = ""; self.in_legend = False
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html": self.locale = attrs.get("lang")
        if attrs.get("id"): self.attributes[attrs["id"]] = attrs
        if attrs.get("id") == "key-help": self.in_legend = True
        if attrs.get("id") == "ui-labels": self.dictionary = True
        if attrs.get("data-ui"):
            self.current = attrs["data-ui"]; self.controls[self.current] = ""
    def handle_data(self, data):
        if self.in_legend: self.legend += data
        if self.dictionary: self.raw += data
        elif self.current: self.controls[self.current] += data
    def handle_endtag(self, tag):
        if tag == "small": self.in_legend = False
        if tag == "script" and self.dictionary: self.dictionary = False
        if tag in {"button", "a"}: self.current = None


def validate_navigation(document, locale):
    parser = NavigationParser(); parser.feed(document)
    if parser.locale != locale: raise ValueError("Navigation/page locale mismatch")
    from pathlib import Path
    import importlib.util
    spec = importlib.util.spec_from_file_location("navigation_builder", Path(__file__).with_name("build_site.py"))
    builder = importlib.util.module_from_spec(spec); spec.loader.exec_module(builder)
    expected = builder.UI_LABELS[locale]
    if json.loads(parser.raw) != expected: raise ValueError("Navigation runtime dictionary does not match page locale")
    required = {"autoplay", "overview", "prev", "next", "laser", "theme", "pdf", "fullscreen"}
    if not required <= parser.controls.keys(): raise ValueError("Missing navigation controls")
    for name, label in parser.controls.items():
        if label.strip() != expected[name]: raise ValueError(f"Navigation language mismatch: {name}")
    for element, name in [("elapsed","elapsed"),("countdown","countdown"),("playback-speed","speed"),("progress","progress"),("bottom-bar","navigation")]:
        if parser.attributes.get(element, {}).get("aria-label") != expected[name]: raise ValueError(f"Navigation accessibility language mismatch: {element}")
    if parser.legend != builder.keyboard_help(locale, "language" in parser.controls): raise ValueError("Keyboard legend/page language mismatch")
