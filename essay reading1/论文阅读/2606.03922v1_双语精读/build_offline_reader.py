"""Build the self-contained reading companion from paper.md and its source map."""

import base64
import html
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAPER = (ROOT / "paper.md").read_text(encoding="utf-8-sig")
SOURCE = json.loads((ROOT / "source_map.json").read_text(encoding="utf-8-sig"))
BLOCKS = {b["id"]: b for b in SOURCE["blocks"]}
FIGURES = {f["id"]: f for f in SOURCE["figures"]}
EQUATIONS = {e["label"]: e for e in SOURCE["numbered_equations"]}
PRINTED = SOURCE["paper"]["printed_page_labels"]
FRAGMENTS = []
RENDERED_BLOCKS = []
RENDERED_FIGURES = []
ESC = html.escape


def page_label(pages):
    pdf = "–".join(str(p) for p in dict.fromkeys((pages[0], pages[-1])))
    printed = "–".join(PRINTED[str(p)] for p in dict.fromkeys((pages[0], pages[-1])))
    return f"PDF p.{pdf}" + (f" · 印刷 p.{printed}" if pdf != printed else "")


def embedded_image(path):
    asset = (ROOT / path).resolve()
    assert asset.is_relative_to(ROOT / "assets")
    return "data:image/png;base64," + base64.b64encode(asset.read_bytes()).decode("ascii")


def fragment(markdown, references=True):
    if not markdown.strip():
        return ""
    if references:
        def citation(m):
            return r"\[" + re.sub(
                r"\d+", lambda n: f"[{n[0]}](#R{int(n[0]):03d})", m[1]
            ) + r"\]"
        # Keep math and existing links intact while creating reference jumps.
        protected = re.split(r"(\$\$[\s\S]*?\$\$|\$[^$\n]*\$|\[[^\]\n]+\]\([^)]+\))", markdown)
        for i in range(0, len(protected), 2):
            protected[i] = re.sub(r"\[(\d+(?:\s*[,–-]\s*\d+)*)\]", citation, protected[i])
        markdown = "".join(protected)
    FRAGMENTS.append(markdown.strip())
    return f"@@fragment-{len(FRAGMENTS)-1}@@"


def tag_anchors(aliases):
    return "".join(f'<span class="anchor" id="{ESC(alias)}"></span>' for alias in aliases)


def pair(zh, en, page, label=False):
    return f'''<div class="pair reading-position" data-page="{ESC(page)}">
      <div class="language zh" lang="zh-CN">{'<span class="language-label">中文译文</span>' if label else ''}{fragment(zh)}</div>
      <div class="language en" lang="en">{'<span class="language-label">英文原文</span>' if label else ''}{fragment(en)}</div>
    </div>'''


def interpretation(markdown, heading="解读"):
    return f'''<aside class="interpretation"><h4>{heading}</h4>{fragment(markdown)}</aside>'''


def split_interpretation(chunk):
    text, marker, note = chunk.partition("\n> **解读 · ")
    if marker:
        note = "\n".join(re.sub(r"^> ?", "", line) for line in note.splitlines()[1:]).strip()
    return text.rstrip(), note


def extract_block(chunk, ids):
    key = ids[0]
    block = BLOCKS[key]
    page = page_label(block["pages"])
    text, note = split_interpretation(chunk)
    en, zh = re.search(r"(?s)\*\*Original:\*\*\s+(.*?)\n\n\*\*中文:\*\*\s+(.*)", text).groups()
    en, zh = en.strip(), zh.strip()
    assert en == block["original"].strip(), key
    zh_for_match = re.sub(r'\n\n<a id="EQ-[^"]+"></a>', "", zh)
    zh_for_match = re.sub(r'\n\n\[核对原图\]\([^)]+\) · PDF p\.\d+', "", zh_for_match)
    assert zh_for_match.strip() == block["translation"].strip(), key
    RENDERED_BLOCKS.append(key)
    if key.startswith("R"):
        n = int(key[1:])
        return f'''<article class="reference reading-position" id="{key}" data-page="{page}">
          <span class="reference-number">{n:02d}</span><div class="reference-body">
          <div class="reference-source">{page} <a href="#{key}">{key}</a></div>
          <div class="en-only" lang="en">{fragment(re.sub(r"^\[\d+\]\s*", "", en), references=False)}</div>
          <div class="reference-title zh-only" lang="zh-CN">{fragment(re.sub(r"^\[\d+\]\s*", "", zh), references=False)}</div>
          </div></article>'''
    note_html = interpretation(note) if note else ""
    en_split = re.split(r"(\$\$\n[^\n]*\\tag\{[A-Z]\d+\}[^\n]*\n\$\$)", en)
    if len(en_split) == 1:
        content = pair(zh, en, page, label=True)
    else:
        before_en, formula, after_en = en_split
        label = re.search(r"\\tag\{([^}]+)\}", formula)[1]
        before_zh, after_zh = zh_for_match.split(formula)
        eq = EQUATIONS[label]
        assert eq["block_id"] == key
        eq_page = page_label([eq["page"]])
        content = pair(before_zh, before_en, page, label=True)
        content += f'''<div class="equation reading-position" id="EQ-{label}" data-page="{eq_page}">
          <div class="equation-head"><a href="#EQ-{label}">式 ({label})</a><span>{eq_page}</span></div>
          <div class="formula-scroll" tabindex="0" aria-label="公式 ({label})">{fragment(formula)}</div>
          <button type="button" class="source-button" data-crop="{label}">核对原图</button>
        </div>'''
        content += pair(after_zh, after_en, page)
    return f'''<article class="unit" id="{key}">
      {tag_anchors(ids[1:])}<div class="locator"><span>{page}</span><a href="#{key}" aria-label="段落 {key}">{key}</a></div>
      {content}{note_html}</article>'''


def extract_figure(chunk, ids):
    chunk, following_note = split_interpretation(chunk)
    key, caption_id = ids
    figure = FIGURES[key]
    caption = BLOCKS[caption_id]
    assert figure["caption_id"] == caption_id
    en, zh, note = re.search(
        r"(?s)\*\*Original caption:\*\*\s+(.*?)\n\n\*\*中文图注:\*\*\s+(.*?)\n\n\*\*读图\*\*\s+(.*)", chunk
    ).groups()
    assert en.strip() == caption["original"].strip() and zh.strip() == caption["translation"].strip()
    path = re.search(r"!\[[^\]]+\]\(([^)]+)\)", chunk)[1]
    assert path == figure["asset"]
    title = re.search(r"(?m)^### (.*)", chunk)[1]
    page = page_label([figure["page"]])
    img = embedded_image(path)
    RENDERED_BLOCKS.append(caption_id)
    RENDERED_FIGURES.append(key)
    return f'''<figure class="paper-figure reading-position" id="{key}" data-page="{page}">
      {tag_anchors([caption_id])}
      <div class="locator"><span>{page} · {caption_id}</span><a href="#{key}">{key}</a></div>
      <h3>{ESC(title)}</h3>
      <button class="figure-zoom" type="button" data-zoom aria-label="放大图 {int(key[1:])}">
        <img src="{img}" alt="{ESC(title)}"><span>点击放大</span>
      </button>
      <figcaption>{pair(zh, en, page, label=True)}{interpretation(note, '读图')}</figcaption>
    </figure>''' + (interpretation(following_note) if following_note else "")


def build_body():
    start = PAPER.index("## 标题与作者")
    markdown = PAPER[start:]
    token = re.compile(r'(?m)^(?:<a id="[SFR]\d{3}"></a>(?:\n<a id="[SFC]\d{3}"></a>)*|#{2,3} (?!图 \d+).*)$')
    matches = list(token.finditer(markdown))
    sections = []
    body = []
    for index, match in enumerate(matches):
        chunk = markdown[match.start():matches[index+1].start() if index+1 < len(matches) else len(markdown)].strip()
        ids = re.findall(r'<a id="([SFRC]\d{3})"></a>', match[0])
        if ids:
            body.append(extract_figure(chunk, ids) if ids[0].startswith("F") else extract_block(chunk, ids))
        else:
            line, _, remainder = chunk.partition("\n")
            heading = re.sub(r"^#+ ", "", line)
            zh, separator, en = heading.partition(" · ")
            key = f"chapter-{len(sections)+1}"
            sections.append((key, zh))
            level = "h2" if line.startswith("## ") else "h3"
            next_block = next((re.search(r'id="([SR]\d{3})"', m[0])
                               for m in matches[index+1:] if re.search(r'id="[SR]\d{3}"', m[0])), None)
            page = page_label(BLOCKS[next_block[1]]["pages"]) if next_block else page_label([SOURCE["paper"]["pages"]])
            heading_html = f'<{level} class="chapter-zh-title">{ESC(zh)}</{level}>'
            if separator:
                heading_html += f'<{level} class="chapter-en-title" lang="en">{ESC(en)}</{level}><p lang="en">{ESC(en)}</p>'
            else:
                heading_html = f'<{level}>{ESC(zh)}</{level}>'
            body.append(f'<header class="chapter reading-position" id="{key}" data-page="{page}">{heading_html}</header>')
            if remainder.strip():
                body.append(f'<div class="wide-content">{fragment(remainder)}</div>')
    assert RENDERED_BLOCKS == [b["id"] for b in SOURCE["blocks"]]
    assert RENDERED_FIGURES == list(FIGURES)
    return "\n".join(body), sections


def compile_fragments(page):
    delimiter = '<hr data-reader-fragment="boundary" />'
    result = subprocess.run(
        ["pandoc", "--from=markdown+tex_math_dollars", "--to=html5", "--mathml", "--fail-if-warnings"],
        input=("\n\n" + delimiter + "\n\n").join(FRAGMENTS),
        encoding="utf-8", capture_output=True, check=True,
    ).stdout
    parts = re.split(r'<hr data-reader-fragment="boundary"\s*/?>', result)
    assert len(parts) == len(FRAGMENTS), (len(parts), len(FRAGMENTS))
    return re.sub(r"@@fragment-(\d+)@@", lambda m: parts[int(m[1])].strip(), page)


def build():
    body, sections = build_body()
    toc = "".join(f'<li><a href="#{key}">{ESC(title)}</a></li>' for key, title in sections)
    pages = {}
    for block in SOURCE["blocks"]:
        if block["type"] == "caption":
            continue
        for page in block["pages"]:
            pages.setdefault(page, block["id"])
    assert set(pages) == set(range(1, SOURCE["paper"]["pages"] + 1))
    page_links = "".join(
        f'<a href="#{pages[i]}" data-pdf-page="{i}" aria-label="{ESC(page_label([i]))}">{i}</a>'
        for i in sorted(pages)
    )
    crops = {k: {"src": embedded_image(e["asset"]), "title": f"式 ({k}) 原文裁图 · {page_label([e['page']])}"}
             for k, e in EQUATIONS.items()}
    title = PAPER.splitlines()[0].removeprefix("# ")
    author = re.search(r"(?m)^\*\*作者\*\*　(.*)$", PAPER)[1].strip()
    en_title = SOURCE["paper"]["title"]
    layout = (ROOT / "reader_template.html").read_text(encoding="utf-8-sig")
    fields = {"title": ESC(title), "en_title": ESC(en_title), "authors": ESC(author),
              "body": body, "toc": toc, "pages": page_links,
              "crops": json.dumps(crops, ensure_ascii=False).replace("<", r"\u003c")}
    page = re.sub(r"@@([a-z_]+)@@", lambda m: fields[m[1]], layout)
    page = compile_fragments(page)
    actual = re.findall(r'\bid="([^"]+)"', page)
    assert len(actual) == len(set(actual)), "Duplicate anchors"
    missing = set(re.findall(r'href="#([^"]+)"', page)) - set(actual)
    assert not missing, missing
    (ROOT / "reader.html").write_text(page, encoding="utf-8")
    print(f"Built offline reader: {len(RENDERED_BLOCKS)} bilingual blocks, {len(FIGURES)} figures, {len(EQUATIONS)} equation crops.")


if __name__ == "__main__":
    build()
