#!/usr/bin/env python3
"""
Build a static, GitBook-styled website from a GitBook Git Sync repository.

Derived from GitOpenBook (https://github.com/alvin-mampuai/gitopenbook), MIT.
Kept from it: SUMMARY.md navigation, slug maps, sitemap fallback, redirects,
llms.txt, the asset size limit. The Markdown pipeline and theme are new.
"""

from __future__ import annotations

import argparse
import fnmatch
import http.server
import json
import posixpath
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from functools import partial
from html import escape
from pathlib import Path
from urllib.parse import parse_qs, quote, unquote, urlparse

try:
    import yaml
    from bs4 import BeautifulSoup, NavigableString
    from markdown_it import MarkdownIt
    from pygments import highlight
    from pygments.formatters import HtmlFormatter
    from pygments.lexer import RegexLexer
    from pygments.lexers import get_lexer_by_name
    from pygments.token import Comment, Keyword, Name, Number, Punctuation, String, Text
    from pygments.util import ClassNotFound
except ImportError as exc:
    raise SystemExit(f"Missing dependency ({exc.name}). Run: pip install -r requirements.txt") from exc

THEME_DIR = Path(__file__).resolve().parent / "theme"
IGNORE_FILE = ".siteignore"
CONFIG_FILE = "site.yml"
BLOCK_TAGS = {"hint", "tabs", "tab", "code", "content-ref", "stepper", "step",
              "embed", "openapi", "swagger", "file", "columns", "column"}
VIDEO_EXTS = (".mp4", ".webm", ".ogv", ".mov", ".m4v")

DEFAULT_CONFIG = {
    "name": "Docs",
    "description": "Documentation generated from Markdown.",
    "logo": None,            # path relative to the docs repo, or a URL
    "logo_dark": None,
    "favicon": None,
    "header_links": [],      # [{title: Discord, href: discord.md}]
    "default_theme": "system",
    "colors": {"accent_light": "#ff7b19", "accent_dark": "#ff7b19"},
    "pagination": False,
    "last_updated": False,   # from git history; needs a full clone
    "table_search_min_rows": 8,
}


class Report:
    """Collects problems so they are printed once, at the end of the build."""

    def __init__(self):
        self.warnings: list[str] = []

    def warn(self, message: str):
        if message not in self.warnings:
            self.warnings.append(message)


# --------------------------------------------------------------------------
# Paths, slugs, ignore rules
# --------------------------------------------------------------------------

def slugify(text: str) -> str:
    text = re.sub(r"[^\w\s-]", "", text.lower().strip())
    return re.sub(r"[-\s]+", "-", text).strip("-")


def normalize_repo_path(path: str) -> str:
    path = (path or "").replace("\\", "/").strip()
    while path.startswith("./"):
        path = path[2:]
    return path.lstrip("/")


def md_path_to_default_html_path(md_rel: str) -> str:
    p = Path(normalize_repo_path(md_rel))
    if p.name.lower() == "readme.md":
        parent = p.parent.as_posix()
        return "index.html" if parent in ("", ".") else f"{parent}.html"
    return p.with_suffix(".html").as_posix()


def slug_path_to_html_path(slug_path: str) -> str:
    parsed = urlparse((slug_path or "").strip())
    path = parsed.path if (parsed.scheme or parsed.netloc) else slug_path
    path = unquote(path or "").replace("\\", "/").strip("/")
    if not path:
        return "index.html"
    if path.endswith(".html"):
        return path
    if path.endswith("/index"):
        path = path.removesuffix("/index")
    return f"{path}.html"


def public_url_path(html_path: str) -> str:
    path = html_path.replace("\\", "/").lstrip("/")
    if path == "index.html":
        return ""
    return path.removesuffix("/index.html").removesuffix(".html")


class IgnoreRules:
    """
    .siteignore, one rule per line:
        path        do not build it at all
        hide: path  build it, but leave it out of the sidebar and search
        !path       undo an earlier rule
    A trailing slash means a directory. * and ? are wildcards.
    """

    def __init__(self, text: str = ""):
        self.rules: list[tuple[str, str]] = []
        for raw in text.splitlines():
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            mode = "exclude"
            if line.lower().startswith("hide:"):
                mode, line = "hide", line[5:].strip()
            elif line.startswith("!"):
                mode, line = "keep", line[1:].strip()
            if line:
                self.rules.append((mode, normalize_repo_path(line)))
        self.used: set[str] = set()

    def status(self, path: str) -> str | None:
        result = None
        parts = path.split("/")
        parents = ["/".join(parts[:i]) for i in range(1, len(parts))]
        for mode, pattern in self.rules:
            if pattern.endswith("/"):
                hit = any(fnmatch.fnmatchcase(d, pattern.rstrip("/")) for d in parents)
            else:
                hit = fnmatch.fnmatchcase(path, pattern) or any(
                    fnmatch.fnmatchcase(d, pattern) for d in parents)
            if hit:
                self.used.add(pattern)
                result = None if mode == "keep" else mode
        return result


def parse_front_matter(text: str, source: str, report: Report) -> tuple[dict, str]:
    match = re.match(r"\ufeff?---\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|$)", text, re.S)
    if not match:
        return {}, text
    try:
        data = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError as exc:
        report.warn(f"{source}: invalid front matter ({exc.__class__.__name__})")
        data = {}
    return (data if isinstance(data, dict) else {}), text[match.end():]


def unescape_md(text: str) -> str:
    return re.sub(r"\\([!-/:-@\[-`{-~])", r"\1", text)


def parse_summary(text: str) -> list[dict]:
    items, section, group = [], None, 0
    for line in text.splitlines():
        heading = re.match(r"^#{1,3}\s+(.+)", line)
        if heading and not re.search(r"\]\(", line):
            title = unescape_md(heading.group(1).strip())
            if slugify(title) not in {"summary", "table-of-contents"}:
                section, group = title, group + 1
            continue
        if re.match(r"^\s*(\*\s*\*\s*\*|---+|___+)\s*$", line):
            section, group = None, group + 1
            continue
        nav = re.match(r"^(\s*)[*+-]\s+\[((?:\\.|[^\]\\])+)\]\((<[^>]+>|[^)\s]+)[^)]*\)", line)
        if nav:
            target = nav.group(3).strip("<>")
            if urlparse(target).scheme:
                continue
            items.append({
                "title": unescape_md(nav.group(2).strip()),
                "path": normalize_repo_path(unquote(target)),
                "indent": len(nav.group(1).expandtabs(4)),
                "section": section,
                "group": group,
            })
    return items


def load_slug_map(path: Path, items: list[dict], report: Report):
    if not path.is_file():
        return None, None
    raw = json.loads(path.read_text(encoding="utf-8"))
    mapping = {normalize_repo_path(k): slug_path_to_html_path(v)
               for k, v in raw.items() if not str(k).startswith("__")}
    if len(set(mapping.values())) != len(mapping):
        report.warn("slug map ignored: duplicate slugs")
        return None, None
    prefix = str(raw.get("README.md") or "").strip("/") or None
    return mapping, prefix


def load_sitemap_paths(path: Path, expected: int, report: Report):
    if not path.is_file():
        return None
    nodes = [n for n in ET.parse(path).getroot().iter() if n.tag.split("}")[-1] == "loc"]
    paths = [slug_path_to_html_path(n.text.strip()) for n in nodes if n.text]
    if len(paths) != expected or len(set(paths)) != len(paths):
        report.warn(f"slug sitemap ignored: need {expected} unique URLs, found {len(paths)}")
        return None
    return paths


# --------------------------------------------------------------------------
# Markdown + GitBook block syntax
# --------------------------------------------------------------------------

TAG_RE = re.compile(r"^\{%\s*([A-Za-z][\w-]*)(.*?)%\}\s*$")


def tag_attrs(text: str) -> dict[str, str]:
    return {k: v for k, _, v in re.findall(r"""([\w-]+)=(["'])(.*?)\2""", text)}


def gitbook_block_rule(state, start: int, end: int, silent: bool) -> bool:
    """markdown-it block rule for {% name %} ... {% endname %}, nestable."""
    if state.sCount[start] - state.blkIndent >= 4:
        return False

    def line_at(n):
        return state.src[state.bMarks[n] + state.tShift[n]:state.eMarks[n]]

    match = TAG_RE.match(line_at(start))
    if not match:
        return False
    name = match.group(1).lower()
    if name.removeprefix("end") not in BLOCK_TAGS:
        return False
    if silent:
        return True
    if name.startswith("end"):          # stray closing tag
        state.line = start + 1
        return True

    depth, close, fence = 0, None, None
    for n in range(start + 1, end):
        line = line_at(n)
        marker = re.match(r"(`{3,}|~{3,})(.*)$", line)
        if fence:
            if marker and marker.group(1)[0] == fence[0] and len(marker.group(1)) >= len(fence) \
                    and not marker.group(2).strip():
                fence = None
            continue
        if marker:
            fence = marker.group(1)
            continue
        inner = TAG_RE.match(line)
        if not inner:
            continue
        other = inner.group(1).lower()
        if other == name:
            if name in ("embed", "file"):   # these may be self-closing
                break
            depth += 1
        elif other == "end" + name:
            if depth == 0:
                close = n
                break
            depth -= 1

    attrs = tag_attrs(match.group(2))
    token = state.push("gitbook_open", "div", 1)
    token.meta = {"name": name, "attrs": attrs}
    token.map = [start, (close or start) + 1]
    if close is not None:
        old_max, old_parent = state.lineMax, state.parentType
        state.lineMax, state.parentType = close, "gitbook"
        state.md.block.tokenize(state, start + 1, close)
        state.lineMax, state.parentType = old_max, old_parent
    elif name not in ("embed", "file"):
        state.env.setdefault("unclosed", []).append(name)
    state.push("gitbook_close", "div", -1)
    state.line = (close if close is not None else start) + 1
    return True


def render_gitbook_open(self, tokens, idx, options, env):
    meta = tokens[idx].meta
    data = "".join(f' data-gb-{escape(k.lower())}="{escape(v, quote=True)}"'
                   for k, v in meta["attrs"].items())
    return f'<div data-gb="{escape(meta["name"])}"{data}>\n'


class GitBookIniLexer(RegexLexer):
    """Unreal-style INI: highlights every Key= including those inside structs."""

    name = "GitBook INI"
    tokens = {"root": [
        (r"^\s*[;#].*$", Comment),
        (r"^\s*\[[^\]\n]*\]", Keyword),
        (r'"(?:\\.|[^"\\\n])*"', String),
        (r"[+\-.!]?[A-Za-z_][\w.\[\]]*(?=\s*=)", Name.Attribute),
        (r"-?\b\d+(?:\.\d+)?\b", Number),
        (r"[=(),|]", Punctuation),
        (r"\s+", Text),
        (r"[^\s\"=(),|]+", Text),
        (r".", Text),
    ]}


def highlight_code(code: str, lang: str, _attrs=None) -> str:
    lexer = None
    if lang.lower() in ("ini", "cfg", "conf"):
        lexer = GitBookIniLexer()
    elif lang:
        try:
            lexer = get_lexer_by_name(lang)
        except ClassNotFound:
            pass
    body = (highlight(code, lexer, HtmlFormatter(nowrap=True)) if lexer else escape(code)).rstrip("\n")
    return f'<pre class="code" data-lang="{escape(lang)}"><code>{body}</code></pre>\n'


def make_markdown() -> MarkdownIt:
    md = MarkdownIt("commonmark", {"html": True, "highlight": highlight_code})
    md.enable(["table", "strikethrough"])
    md.block.ruler.before("fence", "gitbook", gitbook_block_rule,
                          {"alt": ["paragraph", "reference", "blockquote", "list"]})
    md.add_render_rule("gitbook_open", render_gitbook_open)
    md.add_render_rule("gitbook_close", lambda *a: "</div>\n")
    return md


# --------------------------------------------------------------------------
# Site model
# --------------------------------------------------------------------------

class Site:
    def __init__(self, inp: Path, config: dict, base_url: str, max_asset_mib: float, report: Report):
        self.inp = inp
        self.config = config
        self.report = report
        self.base_url = base_url.rstrip("/")
        # "https://user.github.io/wiki" -> every internal link starts with "/wiki"
        self.base_path = urlparse(base_url).path.rstrip("/")
        self.max_bytes = int(max_asset_mib * 1024 * 1024)
        self.icons = json.loads((THEME_DIR / "icons.json").read_text(encoding="utf-8"))
        self.assets: dict[str, str] = {}      # repo path -> output path
        self.pages: dict[str, dict] = {}      # repo path -> page
        self.excluded: set[str] = set()
        self.md = make_markdown()

    def href(self, html_path: str) -> str:
        clean = public_url_path(html_path)
        return quote(f"{self.base_path}/{clean}" if clean else f"{self.base_path}/")

    def absolute(self, html_path: str) -> str:
        clean = public_url_path(html_path)
        return f"{self.base_url}/{quote(clean)}"

    def icon(self, name: str | None, cls: str = "icon") -> str:
        if not name:
            return ""
        svg = self.icons.get(name)
        if svg is None:
            self.report.warn(f"no icon mapping for '{name}' (add it in tools/export_icons.mjs)")
            svg = self.icons["ui:file"]
        return f'<span class="{cls}">{svg}</span>'

    def asset_url(self, repo_path: str) -> str | None:
        source = (self.inp / repo_path).resolve()
        if not source.is_relative_to(self.inp) or not source.is_file() \
                or ".git" in Path(repo_path).parts:
            return None
        if self.max_bytes and source.stat().st_size > self.max_bytes:
            self.report.warn(f"asset over the size limit, not copied: {repo_path}")
            return None
        if repo_path.startswith(".gitbook/assets/"):
            target = "_assets/" + repo_path.removeprefix(".gitbook/assets/")
        else:  # static hosts may skip dot-directories
            target = "_files/" + "/".join(p.lstrip(".") for p in repo_path.split("/"))
        self.assets[repo_path] = target
        return quote(f"{self.base_path}/{target}")

    def resolve(self, url: str, source: str):
        """Resolve a link written in `source`. Returns (url, target page or None)."""
        url = (url or "").strip()
        parsed = urlparse(url)
        if not url or parsed.scheme or parsed.netloc:
            return url, None
        if not parsed.path:
            return url, None
        raw = unquote(parsed.path)
        base = "" if raw.startswith("/") else posixpath.dirname(source)
        path = posixpath.normpath(posixpath.join(base, raw.lstrip("/")))
        path = "" if path == "." else path
        candidates = [path]
        if raw.endswith("/") or not path or (self.inp / path).is_dir():
            candidates = [posixpath.join(path, "README.md")]
        elif not Path(path).suffix:
            candidates.append(path + ".md")
        suffix = ("?" + parsed.query if parsed.query else "") + \
                 ("#" + parsed.fragment if parsed.fragment else "")
        for candidate in candidates:
            if candidate in self.pages:
                page = self.pages[candidate]
                return self.href(page["html_path"]) + suffix, page
        if any(c in self.excluded for c in candidates):
            self.report.warn(f"{source}: links to an excluded page: {url}")
            return None, None
        asset = self.asset_url(path)
        if asset and not path.endswith(".md"):
            return asset + suffix, None
        self.report.warn(f"{source}: broken link: {url}")
        return None, None


# --------------------------------------------------------------------------
# HTML transforms (GitBook blocks -> theme markup)
# --------------------------------------------------------------------------

def fragment(html: str):
    return BeautifulSoup(html, "html.parser")


def append_html(tag, html: str):
    for child in list(fragment(html).contents):
        tag.append(child)


def youtube_embed(url: str) -> str | None:
    parsed = urlparse(url)
    host = parsed.netloc.lower().removeprefix("www.")
    path, query = parsed.path.strip("/"), parse_qs(parsed.query)
    video = None
    if host == "youtu.be":
        video = path.split("/")[0]
    elif host in ("youtube.com", "m.youtube.com", "youtube-nocookie.com"):
        if path == "watch":
            video = (query.get("v") or [None])[0]
        elif path.startswith(("shorts/", "embed/")):
            video = path.split("/")[1]
    if not video or not re.fullmatch(r"[\w-]+", video):
        return None
    start = (query.get("start") or query.get("t") or [""])[0].rstrip("s")
    return f"https://www.youtube-nocookie.com/embed/{video}" + (f"?start={start}" if start.isdigit() else "")


def link_card(site: Site, url: str, title: str, subtitle: str = "", icon: str = "ui:external") -> str:
    attrs = ' target="_blank" rel="noopener"' if urlparse(url).scheme else ""
    sub = f'<span class="ref-sub">{escape(subtitle)}</span>' if subtitle else ""
    return (f'<a class="content-ref" href="{escape(url, quote=True)}"{attrs}>{site.icon(icon)}'
            f'<span class="ref-text"><span class="ref-title">{escape(title)}</span>{sub}</span>'
            f'{site.icon("ui:chevron", "icon ref-arrow")}</a>')


def transform_links(site: Site, soup, source: str, skip_cards: bool = True):
    """Rewrite author-written links and media. Runs before blocks generate their own."""
    for tag in soup.find_all(["a", "img", "video", "source"]):
        if skip_cards and tag.find_parent("table", attrs={"data-view": "cards"}):
            continue
        for attr in ("href", "src", "poster"):
            if not tag.get(attr):
                continue
            url, page = site.resolve(tag[attr], source)
            if url is None:
                del tag[attr]
                tag["class"] = "broken"
                continue
            tag[attr] = url
            if tag.name == "a" and tag.get("title") == "mention":
                del tag["title"]
                tag["class"] = "mention"
                if page:
                    tag.clear()
                    append_html(tag, site.icon(page["icon"] or "ui:file") + escape(page["title"]))
            elif tag.name == "a" and urlparse(url).scheme in ("http", "https"):
                tag["target"], tag["rel"] = "_blank", "noopener"
        if tag.name == "img":
            if "gitbook-drawing" in tag.get("class", []) and not tag.get("src"):
                tag.decompose()
                continue
            tag["loading"] = "lazy"


def transform_cards(site: Site, soup, source: str):
    for table in soup.find_all("table", attrs={"data-view": "cards"}):
        heads = table.select("thead th")
        grid = soup.new_tag("div")
        grid["class"] = ["cards"] + (["cards-large"] if table.get("data-card-size") == "large" else [])
        for row in table.select("tbody tr"):
            cells = row.find_all("td", recursive=False)
            cover = target = None
            body = []
            for head, cell in zip(heads, cells):
                link = cell.find("a", href=True)
                if head.has_attr("data-card-cover"):
                    cover = site.resolve(link["href"], source)[0] if link else None
                elif head.has_attr("data-card-target"):
                    target = site.resolve(link["href"], source)[0] if link else None
                elif not head.has_attr("data-hidden") and (cell.get_text(strip=True) or cell.find("img")):
                    transform_links(site, cell, source, skip_cards=False)
                    body.append(cell.decode_contents())
            card = soup.new_tag("a" if target else "div")
            card["class"] = "card"
            if target:
                card["href"] = target
            html = f'<img class="card-cover" src="{escape(cover, quote=True)}" alt="" loading="lazy">' if cover else ""
            parts = "".join(f'<div class="card-cell">{p}</div>' for p in body)
            if target:  # a card link cannot contain other links
                parts = re.sub(r"<a\b[^>]*>|</a>", "", parts)
            append_html(card, html + f'<div class="card-body">{parts}</div>')
            grid.append(card)
        table.replace_with(grid)


def transform_blocks(site: Site, soup, source: str):
    # Reverse document order: children are converted before their parents.
    for number, block in reversed(list(enumerate(soup.find_all("div", attrs={"data-gb": True}), 1))):
        name = block["data-gb"]
        attr = {k[8:]: v for k, v in block.attrs.items() if k.startswith("data-gb-")}
        block.attrs = {}
        if name == "hint":
            style = attr.get("style", "info")
            style = style if style in ("info", "warning", "danger", "success") else "info"
            body = soup.new_tag("div", attrs={"class": "hint-body"})
            for child in list(block.contents):
                body.append(child.extract())
            block["class"] = ["hint", f"hint-{style}"]
            append_html(block, site.icon(f"ui:{style}", "icon hint-icon"))
            block.append(body)
        elif name == "tabs":
            panels = block.find_all("div", class_="tab-panel", recursive=False)
            block["class"] = "tabs"
            bar = soup.new_tag("div", attrs={"class": "tab-bar", "role": "tablist"})
            for i, panel in enumerate(panels):
                pid = f"tab-{number}-{i}"
                title = panel.attrs.pop("data-title", f"Tab {i + 1}")
                button = soup.new_tag("button", attrs={
                    "type": "button", "role": "tab", "id": f"{pid}-button", "aria-controls": pid,
                    "aria-selected": "true" if i == 0 else "false", "tabindex": "0" if i == 0 else "-1"})
                button.string = title
                bar.append(button)
                panel["id"], panel["role"], panel["aria-labelledby"] = pid, "tabpanel", f"{pid}-button"
                if i:
                    panel["hidden"] = ""
            block.insert(0, bar)
        elif name == "tab":
            block["class"], block["data-title"] = "tab-panel", attr.get("title", "Tab")
        elif name == "code":
            block["class"] = ["code-block"] + (["code-wrap"] if attr.get("overflow") == "wrap" else [])
            if attr.get("title"):
                title = soup.new_tag("div", attrs={"class": "code-title"})
                title.string = attr["title"]
                block.insert(0, title)
        elif name == "content-ref":
            url, page = site.resolve(attr.get("url", ""), source)
            if url is None:
                block.decompose()
                continue
            title = page["title"] if page else block.get_text(strip=True) or url
            block.replace_with(fragment(link_card(
                site, url, title, icon=(page["icon"] or "ui:file") if page else "ui:external")))
        elif name == "stepper":
            block["class"] = "stepper"
        elif name == "step":
            block["class"] = "step"
        elif name in ("columns", "column"):
            block["class"] = name
        elif name == "embed":
            url = attr.get("url", "")
            caption = block.decode_contents().strip()
            video = youtube_embed(url)
            local = None if urlparse(url).scheme else site.resolve(url, source)[0]
            if urlparse(url).scheme not in ("", "http", "https"):
                block.decompose()
                continue
            if video:
                media = (f'<iframe src="{escape(video)}" title="Embedded video" loading="lazy" allowfullscreen '
                         'allow="accelerometer; encrypted-media; picture-in-picture; fullscreen"></iframe>')
            elif urlparse(url).path.lower().endswith(VIDEO_EXTS):
                media = f'<video src="{escape(local or url)}" controls playsinline preload="metadata"></video>'
            else:  # many sites refuse to be framed, so show a link card
                media = link_card(site, local or url, urlparse(url).netloc.removeprefix("www.") or url, url)
            block["class"] = "embed"
            block.clear()
            append_html(block, media + (f'<div class="caption">{caption}</div>' if caption else ""))
        elif name in ("openapi", "swagger"):
            url = attr.get("src", "")
            if urlparse(url).scheme not in ("http", "https"):
                url = site.resolve(url, source)[0] or ""
            title = f'{attr.get("method", "").upper()} {attr.get("path", "")}'.strip() or "API specification"
            block.replace_with(fragment(link_card(site, url, title, "OpenAPI specification", "ui:file")))
            site.report.warn(f"{source}: OpenAPI block shown as a link to the specification")
        elif name == "file":
            url = site.resolve(attr.get("src", ""), source)[0]
            if url:
                block.replace_with(fragment(link_card(
                    site, url, unquote(posixpath.basename(attr["src"])), icon="ui:file")))


def transform_tables(site: Site, soup):
    for table in soup.find_all("table"):
        heads = table.select("thead th")
        hidden = [i for i, th in enumerate(heads) if th.has_attr("data-hidden")]
        for row in table.find_all("tr"):
            cells = row.find_all(["th", "td"], recursive=False)
            for i in reversed(hidden):
                if i < len(cells):
                    cells[i].decompose()
        thead = table.find("thead")
        if thead and not thead.get_text(strip=True) and not thead.find("img"):
            thead.decompose()
        wrapper = table.wrap(soup.new_tag("div", attrs={"class": "table-block"}))
        table.wrap(soup.new_tag("div", attrs={"class": "table-scroll"}))
        minimum = site.config["table_search_min_rows"]
        if minimum and len(table.select("tbody tr")) >= minimum:
            wrapper.insert(0, fragment(
                f'<label class="table-search">{site.icon("ui:search")}'
                '<input type="search" placeholder="Search" aria-label="Search table"></label>'))


def transform_figures(soup):
    for div in soup.find_all("div"):
        children = [c for c in div.children if not (isinstance(c, NavigableString) and not c.strip())]
        if set(div.attrs) <= {"align"} and len(children) > 1 and all(getattr(c, "name", "") == "figure" for c in children):
            div["class"] = "figure-row"
    for caption in soup.find_all("figcaption"):
        if not caption.get_text(strip=True):
            caption.decompose()


def transform_headings(soup, title: str):
    """Assign GitBook-style anchors. Returns (page title, table of contents)."""
    first = next((c for c in soup.contents if getattr(c, "name", None)), None)
    if first is not None and first.name == "h1":
        title = first.get_text(" ", strip=True) or title
        first.decompose()
    toc, seen = [], {}
    for h in soup.find_all(re.compile(r"^h[1-6]$")):
        if h.find_parent(class_="card"):
            continue
        explicit = None
        for a in h.find_all("a"):
            if a.get("id") and not a.get_text(strip=True):
                explicit = a["id"]
                a.decompose()
        text = re.sub(r"\s+", " ", h.get_text()).strip()
        if not text:
            h.decompose()
            continue
        base = explicit or slugify(text) or "section"
        count = seen.get(base, 0)
        seen[base] = count + 1
        h["id"] = f"{base}-{count}" if count else base
        anchor = soup.new_tag("a", attrs={"class": "anchor", "href": f"#{h['id']}",
                                          "aria-label": f"Link to {text}"})
        anchor.string = "#"
        h.append(anchor)
        level = int(h.name[1])
        if level <= 3 and not h.find_parent(class_="hint"):
            toc.append({"id": h["id"], "text": text, "level": 3 if level == 3 else 2})
    return title, toc


def render_content(site: Site, page: dict):
    env: dict = {}
    html = site.md.render(page["body"], env)
    for name in env.get("unclosed", []):
        site.report.warn(f"{page['path']}: {{% {name} %}} has no closing tag")
    soup = fragment(html)
    # {% tabs %} etc. must be known blocks; report anything else left as text.
    for text in soup.find_all(string=re.compile(r"\{%.*?%\}")):
        if not text.find_parent(["pre", "code"]):
            site.report.warn(f"{page['path']}: unsupported tag: {text.strip()[:60]}")
    transform_links(site, soup, page["path"])
    transform_cards(site, soup, page["path"])
    transform_blocks(site, soup, page["path"])
    transform_figures(soup)
    transform_tables(site, soup)
    title, toc = transform_headings(soup, page["title"])
    return title, str(soup), toc


# --------------------------------------------------------------------------
# Page template
# --------------------------------------------------------------------------

def nav_html(site: Site, tree: list[dict], current: dict) -> str:
    open_paths = {a["path"] for a in current["ancestors"]} | {current["path"]}

    def items(nodes):
        out = []
        for node in nodes:
            page, kids = node["page"], node["children"]
            active = page["path"] == current["path"]
            state = ' aria-current="page"' if active else ""
            link = (f'<a class="nav-link" href="{site.href(page["html_path"])}"'
                    f'{state}>{site.icon(page["icon"])}'
                    f'<span>{escape(page["nav_title"])}</span></a>')
            if not kids:
                out.append(f'<li><div class="nav-row">{link}</div></li>')
                continue
            expanded = page["path"] in open_paths
            out.append(
                f'<li class="nav-parent{" open" if expanded else ""}" data-key="{escape(page["path"])}">'
                f'<div class="nav-row">{link}<button type="button" class="nav-toggle" '
                f'aria-expanded="{"true" if expanded else "false"}" '
                f'aria-label="Toggle {escape(page["nav_title"])}">{site.icon("ui:chevron")}</button></div>'
                f'<ul>{items(kids)}</ul></li>')
        return "".join(out)

    groups: list[list[dict]] = []
    for node in tree:
        if not groups or groups[-1][0]["page"]["group"] != node["page"]["group"]:
            groups.append([])
        groups[-1].append(node)
    out = []
    for group in groups:
        section = group[0]["page"]["section"]
        title = f'<div class="nav-title">{escape(section)}</div>' if section else ""
        out.append(f'<div class="nav-group">{title}<ul>{items(group)}</ul></div>')
    return "".join(out)


def theme_css(config: dict) -> str:
    colors = config["colors"]
    for value in colors.values():
        if not re.fullmatch(r"#[0-9a-fA-F]{3,8}|[a-z]+", str(value)):
            raise SystemExit(f"{CONFIG_FILE}: invalid colour {value!r}")
    return (f":root{{--accent:{colors['accent_light']}}}"
            f":root[data-theme=dark]{{--accent:{colors['accent_dark']}}}")


def config_url(site: Site, value: str | None) -> str | None:
    return site.resolve(value, "README.md")[0] if value else None


def render_page(site: Site, page: dict, nav: str, prev_page, next_page) -> str:
    config, meta = site.config, page["meta"]
    layout = meta.get("layout") or {}

    def visible(key):
        return (layout.get(key) or {}).get("visible", True)

    logo = config_url(site, config["logo"])
    logo_dark = config_url(site, config["logo_dark"])
    logo_html = ""
    if logo:
        logo_html = f'<img class="logo{" logo-light" if logo_dark else ""}" src="{escape(logo)}" alt="">'
        if logo_dark:
            logo_html += f'<img class="logo logo-dark" src="{escape(logo_dark)}" alt="">'
    links = "".join(
        f'<a href="{escape(config_url(site, link["href"]) or "#")}">{escape(link["title"])}</a>'
        for link in config["header_links"])
    favicon = config_url(site, config["favicon"] or config["logo"])

    crumbs = []
    if page["section"]:
        crumbs.append(f'<span>{escape(page["section"])}</span>')
    for a in page["ancestors"]:
        crumbs.append(f'<a href="{site.href(a["html_path"])}">{site.icon(a["icon"])}{escape(a["nav_title"])}</a>')
    sep = site.icon("ui:chevron", "icon crumb-sep")
    crumbs_html = f'<nav class="breadcrumbs" aria-label="Breadcrumb">{sep.join(crumbs)}</nav>' if crumbs else ""

    cover_html = ""
    cover = meta.get("cover")
    if cover and visible("cover"):
        url = site.resolve(str(cover).strip(), page["path"])[0]
        if url:
            cover_html = (f'<div class="cover"><img src="{escape(url)}" alt="" '
                          f'data-cover-y="{float(meta.get("coverY") or 0)}"></div>')

    header = crumbs_html
    if visible("title"):
        icon = site.icon(page["icon"], "icon title-icon")
        header += f'<div class="title-row">{icon}<h1>{escape(page["title"])}</h1></div>'
    if meta.get("description") and visible("description"):
        header += f'<p class="description">{escape(str(meta["description"]).strip())}</p>'

    toc = ""
    if page["toc"] and visible("outline"):
        rows = "".join(f'<li class="level-{t["level"]}"><a href="#{escape(t["id"])}">{escape(t["text"])}</a></li>'
                       for t in page["toc"])
        toc = (f'<div class="toc-title">{site.icon("ui:toc")}On this page</div><ul>{rows}</ul>')

    footer = ""
    if page.get("updated"):
        footer += (f'<p class="updated">Last updated <time datetime="{page["updated"]}">'
                   f'{page["updated"][:10]}</time></p>')
    if config["pagination"] and visible("pagination"):
        buttons = ""
        for other, label, cls in ((prev_page, "Previous", "prev"), (next_page, "Next", "next")):
            if other:
                buttons += (f'<a class="{cls}" href="{site.href(other["html_path"])}"><small>{label}</small>'
                            f'<span>{escape(other["nav_title"])}</span></a>')
        footer += f'<nav class="pagination">{buttons}</nav>'

    description = str(meta.get("description") or page["plain"][:155]).strip()
    full_title = page["title"] if page["title"] == config["name"] else f'{page["title"]} | {config["name"]}'
    base = site.base_path
    theme_buttons = "".join(
        f'<button type="button" data-set-theme="{key}" aria-label="{label} theme" title="{label}">'
        f'{site.icon("ui:" + icon)}</button>'
        for key, icon, label in (("light", "sun", "Light"), ("system", "monitor", "System"), ("dark", "moon", "Dark")))

    return f"""<!DOCTYPE html>
<html lang="en" data-default-theme="{escape(config["default_theme"])}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(full_title)}</title>
<meta name="description" content="{escape(description)}">
{'<meta name="robots" content="noindex">' if page["hidden"] and page["html_path"] != "index.html" else ""}
<link rel="canonical" href="{escape(site.absolute(page["html_path"]))}">
<meta property="og:title" content="{escape(full_title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{escape(site.absolute(page["html_path"]))}">
{f'<link rel="icon" href="{escape(favicon)}">' if favicon else ""}
<script>(function(){{var d=document.documentElement,t;try{{t=localStorage.getItem('theme')}}catch(e){{}}
t=t||d.dataset.defaultTheme;d.dataset.choice=t;
d.dataset.theme=t==='system'?(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light'):t}})()</script>
<link rel="stylesheet" href="{base}/_theme/style.css">
<style>{theme_css(config)}</style>
</head>
<body data-base="{escape(base)}" class="{'has-cover' if cover_html else 'no-cover'}">
<header class="topbar"><div class="wrap">
<button type="button" class="menu-button" aria-label="Menu">{site.icon("ui:menu")}</button>
<a class="brand" href="{site.href("index.html") if site.has_index else site.href(site.home)}">{logo_html}<span>{escape(config["name"])}</span></a>
<nav class="header-links">{links}</nav>
<button type="button" class="search-button">{site.icon("ui:search")}<span>Search...</span><kbd>Ctrl</kbd><kbd>K</kbd></button>
</div></header>
<div class="wrap layout">
<aside class="sidebar"><nav class="sidebar-scroll" aria-label="Pages">{nav}</nav></aside>
<div class="page">
{cover_html}
<div class="columns-layout">
<main><header class="page-header">{header}</header>
<article>{page["html"]}</article>
<footer>{footer}</footer></main>
<aside class="toc" aria-label="On this page">{toc}</aside>
</div></div></div>
<div class="theme-switch" role="group" aria-label="Theme">{theme_buttons}</div>
<dialog class="search-dialog" aria-label="Search">
<label>{site.icon("ui:search")}<input type="search" placeholder="Search..." autocomplete="off" aria-label="Search"></label>
<div class="search-results"></div></dialog>
<template id="icon-copy">{site.icon("ui:copy")}</template><template id="icon-check">{site.icon("ui:check")}</template>
<script src="{base}/_theme/app.js" defer></script>
</body>
</html>
"""


# --------------------------------------------------------------------------
# Build
# --------------------------------------------------------------------------

def git_dates(inp: Path, paths: list[str], report: Report) -> dict[str, str]:
    def git(*args):
        return subprocess.run(["git", "-C", str(inp), *args], capture_output=True, text=True, check=True).stdout.strip()
    try:
        if git("rev-parse", "--is-shallow-repository") == "true":
            report.warn("shallow clone: 'Last updated' omitted (use fetch-depth: 0)")
            return {}
        return {p: d for p in paths if (d := git("log", "-1", "--format=%cI", "--", p))}
    except (OSError, subprocess.CalledProcessError):
        return {}


def load_config(path: Path, overrides: dict) -> dict:
    config = json.loads(json.dumps(DEFAULT_CONFIG))
    if path.is_file():
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        unknown = set(data) - set(config)
        if unknown:
            raise SystemExit(f"{path.name}: unknown keys: {', '.join(sorted(unknown))}")
        config["colors"].update(data.pop("colors", {}) or {})
        config.update({k: v for k, v in data.items() if v is not None})
    config.update({k: v for k, v in overrides.items() if v})
    return config


def build(args) -> Report:
    report = Report()
    inp, out = Path(args.input).resolve(), Path(args.output).resolve()
    if out == inp or inp.is_relative_to(out):
        raise SystemExit("The output directory must not contain the input directory.")
    marker = out / ".gitbook-build"
    if out.exists() and any(out.iterdir()) and not marker.exists():
        raise SystemExit(f"{out} is not empty and was not created by this script; refusing to delete it.")

    def from_input(value):
        p = Path(value)
        return p if p.is_absolute() else inp / p

    config = load_config(from_input(args.config), {"name": args.site_name, "description": args.site_description})
    site = Site(inp, config, args.base_url, args.max_asset_mib, report)

    summary = inp / "SUMMARY.md"
    if not summary.is_file():
        raise SystemExit(f"Missing {summary}")
    items = parse_summary(summary.read_text(encoding="utf-8"))
    if not any(i["path"] == "README.md" for i in items) and (inp / "README.md").is_file():
        items.insert(0, {"title": config["name"], "path": "README.md", "indent": 0, "section": None, "group": 0})

    ignore_path = from_input(args.ignore_file)
    if args.ignore_file != IGNORE_FILE and not ignore_path.is_file():
        raise SystemExit(f"Ignore file not found: {ignore_path}")
    ignore = IgnoreRules(ignore_path.read_text(encoding="utf-8") if ignore_path.is_file() else "")

    slug_map, prefix = load_slug_map(from_input(args.slug_map), items, report) if args.slug_map else (None, None)
    sitemap_paths = None
    if slug_map is None and args.slug_sitemap:
        sitemap_paths = load_sitemap_paths(from_input(args.slug_sitemap), len(items), report)

    # Collect pages and the navigation tree.
    tree: list[dict] = []
    stack: list[tuple[int, dict, list]] = []   # (indent, page, children)
    used_urls: dict[str, str] = {}
    for index, item in enumerate(items):
        while stack and stack[-1][0] >= item["indent"]:
            stack.pop()
        path = item["path"]
        file = (inp / path).resolve()
        if path in site.pages:
            continue
        if not file.is_relative_to(inp) or not file.is_file():
            report.warn(f"SUMMARY.md: missing file {path}")
            continue
        status = ignore.status(path)
        if status == "exclude":
            site.excluded.add(path)
            continue
        meta, body = parse_front_matter(file.read_text(encoding="utf-8"), path, report)
        default = md_path_to_default_html_path(path)
        if slug_map and path in slug_map:
            html_path = slug_map[path]
        elif sitemap_paths:
            html_path = sitemap_paths[index]
        elif prefix:
            html_path = slug_path_to_html_path(f"{prefix}/{public_url_path(default)}")
        else:
            html_path = default
        if html_path in used_urls or html_path.startswith("_") or ".." in html_path.split("/"):
            raise SystemExit(f"Unusable or duplicate URL {html_path!r} for {path}")
        used_urls[html_path] = path
        parent = stack[-1][1] if stack else None
        hidden = bool(meta.get("hidden")) or status == "hide" or bool(parent and parent["hidden"])
        icon = meta.get("icon")
        page = {
            "path": path, "html_path": html_path, "meta": meta, "body": body,
            "nav_title": item["title"], "title": item["title"], "icon": str(icon) if icon else None,
            "hidden": hidden, "section": item["section"], "group": item["group"],
            "ancestors": [s[1] for s in stack],
        }
        h1 = re.search(r"^#\s+(.+?)\s*#*$", body, re.M)
        if h1:
            page["title"] = unescape_md(re.sub(r"<[^>]+>|[*`]", "", h1.group(1))).strip() or item["title"]
        site.pages[path] = page
        children: list = []
        if not hidden:
            (stack[-1][2] if stack else tree).append({"page": page, "children": children})
        stack.append((item["indent"], page, children))

    if not site.pages:
        raise SystemExit("No pages to build.")
    for _, pattern in ignore.rules:
        if pattern not in ignore.used:
            report.warn(f"{ignore_path.name}: rule matched no page: {pattern}")
    pages = list(site.pages.values())
    site.home = (site.pages.get("README.md") or pages[0])["html_path"]
    site.has_index = any(p["html_path"] == "index.html" for p in pages)

    dates = git_dates(inp, [p["path"] for p in pages], report) if config["last_updated"] else {}
    for page in pages:
        page["updated"] = dates.get(page["path"])
        page["title"], page["html"], page["toc"] = render_content(site, page)
        page["plain"] = re.sub(r"\s+", " ", " ".join(
            t for t in fragment(page["html"]).find_all(string=True) if t.strip() and t.strip() != "#")).strip()

    # Check in-site anchors.
    by_href = {site.href(p["html_path"]): p for p in pages}
    ids = {p["path"]: {t["id"] for t in fragment(p["html"]).find_all(id=True)} for p in pages}
    for page in pages:
        for a in fragment(page["html"]).find_all("a", href=True):
            url, _, frag = a["href"].partition("#")
            target = by_href.get(url) if url else page
            if frag and target and unquote(frag) not in ids[target["path"]]:
                report.warn(f"{page['path']}: no anchor #{frag} in {target['path']}")

    listed = [p for p in pages if not p["hidden"] or p["html_path"] == site.home]

    rendered = {}
    for page in pages:
        pos = next((i for i, p in enumerate(listed) if p is page), None)
        prev_page = listed[pos - 1] if pos else None
        next_page = listed[pos + 1] if pos is not None and pos + 1 < len(listed) else None
        rendered[page["html_path"]] = render_page(site, page, nav_html(site, tree, page), prev_page, next_page)

    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    marker.write_text("Generated by build.py; this directory is replaced on each build.\n")

    def write(rel, text):
        target = out / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")

    for rel, html in rendered.items():
        write(rel, html)
    shutil.copytree(THEME_DIR, out / "_theme", ignore=shutil.ignore_patterns("icons.json"))
    for source, target in site.assets.items():
        (out / target).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(inp / source, out / target)

    write("_theme/search.json", json.dumps([{
        "title": p["title"],
        "path": " › ".join(filter(None, [p["section"], *[a["nav_title"] for a in p["ancestors"]]])),
        "url": site.href(p["html_path"]),
        "headings": [[t["text"], t["id"]] for t in p["toc"]],
        "text": p["plain"],
    } for p in listed], ensure_ascii=False))

    if not site.has_index:
        target = site.href(site.home)
        write("index.html", f'<!DOCTYPE html><meta charset="utf-8"><meta http-equiv="refresh" '
                            f'content="0; url={target}"><a href="{target}">{escape(config["name"])}</a>\n')
    write("404.html", f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="robots" content="noindex">'
                      f'<meta name="viewport" content="width=device-width,initial-scale=1">'
                      f'<title>Page not found</title><link rel="stylesheet" href="{site.base_path}/_theme/style.css">'
                      f'<body class="not-found"><h1>Page not found</h1><p><a href="{site.href(site.home)}">'
                      f'Go to {escape(config["name"])}</a></p>\n')
    write(".nojekyll", "")

    urlset = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for page in listed:
        node = ET.SubElement(urlset, "url")
        ET.SubElement(node, "loc").text = site.absolute(page["html_path"])
        lastmod = page["updated"] or datetime.now(timezone.utc).isoformat()
        ET.SubElement(node, "lastmod").text = lastmod[:10]
    ET.indent(urlset)
    ET.ElementTree(urlset).write(out / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {site.base_url}/sitemap.xml\n")

    llms = [f"# {config['name']}", "", str(config["description"]).strip(), ""]
    full = [f"# {config['name']} - Full Documentation", ""]
    section = None
    for page in listed:
        if page["section"] != section:
            section = page["section"]
            llms += ["", f"## {section}"] if section else [""]
        llms.append(f"- [{page['title']}]({site.absolute(page['html_path'])})")
        full += ["---", f"## {page['title']}", f"URL: {site.absolute(page['html_path'])}", "", page["body"], ""]
    write("llms.txt", "\n".join(llms) + "\n")
    write("llms-full.txt", "\n".join(full) + "\n")

    # Cloudflare Pages / Netlify redirects from file-derived URLs to mapped slugs.
    redirects = []
    for page in pages:
        old = public_url_path(md_path_to_default_html_path(page["path"]))
        new = public_url_path(page["html_path"])
        if old != new:
            redirects.append(f"{site.base_path}/{quote(old)} {site.base_path}/{quote(new)} 301")
    if redirects:
        write("_redirects", "\n".join(redirects) + "\n")

    hidden = sum(p["hidden"] for p in pages)
    print(f"Built {len(pages)} pages ({hidden} hidden, {len(site.excluded)} excluded), "
          f"{len(site.assets)} assets -> {out}")
    for warning in report.warnings:
        print(f"  WARNING {warning}")
    return report


def serve(directory: Path, base_path: str, port: int):
    """Local preview with GitHub Pages-like clean URLs."""

    class Handler(http.server.SimpleHTTPRequestHandler):
        def translate_path(self, path):
            clean = path.split("?")[0].split("#")[0]
            if base_path and (clean == base_path or clean.startswith(base_path + "/")):
                clean = clean[len(base_path):] or "/"
            local = Path(super().translate_path(clean))
            page = local.with_name(local.name + ".html")
            if not local.is_file() and page.is_file() and local != directory:
                return str(page)
            return str(local)

    server = http.server.ThreadingHTTPServer(("127.0.0.1", port), partial(Handler, directory=str(directory)))
    print(f"Preview: http://127.0.0.1:{port}{base_path}/  (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


def main():
    parser = argparse.ArgumentParser(description="Build a static site from a GitBook repository",
                                     formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    parser.add_argument("--input", default=".", help="docs repository")
    parser.add_argument("--output", default="dist")
    parser.add_argument("--base-url", default="http://127.0.0.1:8000",
                        help="public URL; its path becomes the link prefix (GitHub project pages)")
    parser.add_argument("--site-name", help="overrides 'name' in site.yml")
    parser.add_argument("--site-description")
    parser.add_argument("--config", default=CONFIG_FILE, help="relative to --input")
    parser.add_argument("--ignore-file", default=IGNORE_FILE, help="relative to --input")
    parser.add_argument("--slug-map", default="slug-map.json", help="empty string disables")
    parser.add_argument("--slug-sitemap", default="sitemap-pages.xml", help="empty string disables")
    parser.add_argument("--max-asset-mib", type=float, default=25, help="0 disables the limit")
    parser.add_argument("--strict", action="store_true", help="exit with an error if there are warnings")
    parser.add_argument("--serve", type=int, nargs="?", const=8000, metavar="PORT", help="preview after building")
    args = parser.parse_args()
    report = build(args)
    if args.serve:
        serve(Path(args.output).resolve(), urlparse(args.base_url).path.rstrip("/"), args.serve)
    if args.strict and report.warnings:
        sys.exit(1)


if __name__ == "__main__":
    main()
