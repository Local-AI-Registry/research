"""Copy the main site's menu and footer links into scripts/site_menu.json.

The header and footer on /research are built here, not by the main site, so they
used to drift whenever the homepage menu changed. This runs before every publish
(hourly) and reads the links straight from the live homepage. If the homepage
can't be read, or its menu looks wrong, the saved copy in this repo is used and
the run shows a warning.
"""
import json, os, sys, time, urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

HOME = "https://localairegistry.com/"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site_menu.json")


class MenuParser(HTMLParser):
    """Collects the links in <nav aria-label="Main"> and the titled link groups in the footer's .fcols grid."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.nav, self.columns = [], []
        self.in_nav = False
        self.depth = 0      # div depth inside .fcols, 0 when outside
        self.tag = self.href = None
        self.text = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "nav" and a.get("aria-label") == "Main": self.in_nav = True
        if tag == "div":
            if self.depth:
                self.depth += 1
                if self.depth == 2: self.columns.append([])
            elif "fcols" in (a.get("class") or "").split(): self.depth = 1
        if (self.in_nav and tag == "a") or (self.depth >= 2 and tag in ("a", "b")):
            self.tag, self.href, self.text = tag, a.get("href") or "", ""

    def handle_data(self, data):
        if self.tag: self.text += data

    def handle_endtag(self, tag):
        if tag == self.tag:
            label = " ".join(self.text.split())
            if tag == "b": self.columns[-1].append({"title": label, "links": []})
            else:
                link = [label, urljoin(HOME, self.href)]
                if self.in_nav: self.nav.append(link)
                elif self.columns[-1]: self.columns[-1][-1]["links"].append(link)
            self.tag = None
        if tag == "nav": self.in_nav = False
        if tag == "div" and self.depth: self.depth -= 1


def parse(page):
    p = MenuParser(); p.feed(page)
    return {"nav": p.nav, "footer": p.columns}


def problem(menu):
    """Why this menu can't be trusted, or None if it looks right."""
    foot = [l for col in menu["footer"] for g in col for l in g["links"]]
    if not 4 <= len(menu["nav"]) <= 9: return f"{len(menu['nav'])} menu links found, expected 4 to 9"
    if HOME + "research" not in [u for _, u in menu["nav"]]: return "no Research link in the menu"
    if not 3 <= len(menu["footer"]) <= 6 or len(foot) < 15: return f"{len(menu['footer'])} footer columns with {len(foot)} links found"
    for label, url in menu["nav"] + foot:
        if not label or len(label) > 40 or "\u2014" in label: return f"unexpected link text {label!r}"
        if urlparse(url).scheme != "https" or not urlparse(url).netloc: return f"unexpected link address {url!r}"
    return None


def fetch():
    req = urllib.request.Request(HOME, headers={"User-Agent": "LocalAIRegistry-ResearchBuild/1.0", "Cache-Control": "no-cache"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=20) as r: return r.read().decode("utf-8")
        except Exception as e:
            if attempt == 2: raise
            time.sleep(3)


if __name__ == "__main__":
    try:
        # A file path can be passed instead, for testing.
        menu = parse(open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else fetch())
        why = problem(menu)
    except Exception as e:
        why = str(e)
    if why:
        print(f"::warning title=Homepage menu not copied::Using the saved menu. Reason: {why}")
    else:
        with open(OUT, "w", encoding="utf-8") as f: f.write(json.dumps(menu, indent=1, ensure_ascii=False) + "\n")
        print(f"Menu copied from {HOME}: {len(menu['nav'])} menu links, {sum(len(g['links']) for c in menu['footer'] for g in c)} footer links")
