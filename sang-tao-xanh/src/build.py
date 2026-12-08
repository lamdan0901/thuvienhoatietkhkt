"""Build ../index.html: one self-contained page with every image inlined.

Run from anywhere:  python -I sang-tao-xanh/src/build.py
Sources: ../../ảnh inforgraphic (infographics), ../../mockup-assets/patterns (motifs).
"""
import base64
import io
import re
import sys
from html import escape
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from content import GROUPS, GUIDES, LINKS, MOTIFS, TAGS  # noqa: E402
from crops import CROPS  # noqa: E402

ROOT = HERE.parent.parent
INFO_DIR = ROOT / "ảnh inforgraphic"
PATTERN_DIR = ROOT / "mockup-assets" / "patterns"
OUT = HERE.parent / "index.html"


def webp_uri(img: Image.Image, quality: int) -> str:
    buf = io.BytesIO()
    img.convert("RGB").save(buf, "WEBP", quality=quality, method=6)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def build_assets():
    """Return (css custom properties, {key: infographic data uri})."""
    vars_, infographics = [], {}
    for key, (file, box) in CROPS.items():
        with Image.open(INFO_DIR / file) as im:
            vars_.append(f'  --c-{key}: url("{webp_uri(im.crop(box), 80)}");')
    for g in GUIDES:
        with Image.open(INFO_DIR / g["file"]) as im:
            infographics[g["key"]] = (webp_uri(im, 80), im.size)
    for code in MOTIFS:
        with Image.open(PATTERN_DIR / f"{code}.webp") as im:
            im.thumbnail((400, 400))
            vars_.append(f'  --m-{code.lower()}: url("{webp_uri(im, 72)}");')
    with Image.open(PATTERN_DIR / "lotus_divider.webp") as im:
        buf = io.BytesIO()
        im.save(buf, "WEBP", lossless=True)
        vars_.append('  --lotus: url("data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode("ascii") + '");')
    return "\n".join(vars_), infographics


def chips_html():
    return "\n".join(
        f'        <button type="button" class="chip" data-tag="{tid}" aria-pressed="false">{escape(label)}</button>'
        for tid, label in TAGS.items()
    )


def cards_html():
    out = []
    for g in GUIDES:
        tags = "".join(f'<li data-tag="{t}">{escape(TAGS[t])}</li>' for t in g["tags"])
        out.append(f"""        <li class="card" data-uses="{' '.join(g['tags'])}">
          <a class="card-link" href="#guide-{g['key']}">
            <div class="frame"><div class="shot" role="img" style="--img: var(--c-{g['key']})" aria-label="{escape(g['alt'])}"></div></div>
            <div class="card-body">
              <h3>{escape(g['title'])}</h3>
              <p class="sub">{escape(g['sub'])}</p>
              <ul class="tags" aria-label="Vật liệu chính">{tags}</ul>
              <p class="need" hidden></p>
              <span class="go">Mở hướng dẫn</span>
            </div>
          </a>
        </li>""")
    return "\n".join(out)


def guide_nav_html():
    back = '      <a class="back" href="#chon-san-pham">Chọn sản phẩm</a>'
    links = [f'      <a href="#guide-{g["key"]}">{escape(g["short"])}</a>' for g in GUIDES]
    return "\n".join([back, *links])


def guide_foot_html(i):
    if i + 1 < len(GUIDES):
        nxt = GUIDES[i + 1]
        onward = f'<a href="#guide-{nxt["key"]}">Hướng dẫn tiếp theo: {escape(nxt["title"])}</a>'
    else:
        onward = '<a href="#hoa-tiet">Tìm họa tiết trong thư viện</a>'
    return f'<nav class="guide-foot" aria-label="Sau hướng dẫn này"><a href="#chon-san-pham">Chọn sản phẩm khác</a>{onward}</nav>'


def guide_html(i, g):
    k = g["key"]
    motifs = "".join(
        f'<li><span class="motif" role="img" style="--img: var(--m-{c.lower()})" aria-label="{escape(MOTIFS[c])}"></span><b>{c}</b></li>'
        for c in g["motifs"]
    )
    materials = "".join(f"<li>{escape(m)}</li>" for m in g["materials"])
    note = f'<p class="note">{escape(g["safety"])}</p>'
    steps = "".join(f"<li><div><strong>{escape(t)}</strong><span>{escape(c)}</span></div></li>" for t, c in g["steps"])
    tips = ""
    if g["tips_title"]:
        items = "".join(f"<li>{escape(t)}</li>" for t in g["tips"])
        tips = f'<aside class="tips"><h4>{escape(g["tips_title"])}</h4><ul>{items}</ul>'
        if g["closing"]:
            tips += f'<p class="closing">{escape(g["closing"])}</p>'
        tips += "</aside>"
    return f"""      <article class="guide" id="guide-{k}" aria-labelledby="t-{k}">
        <div class="guide-visual">
          <div class="frame"><div class="shot" role="img" style="--img: var(--c-{k})" aria-label="{escape(g['alt'])}"></div></div>
          <p class="cap">Hình minh họa, không phải ảnh sản phẩm thật</p>
          <div>
            <p class="mini-title">Gợi ý họa tiết trong thư viện</p>
            <ul class="motif-row">{motifs}</ul>
          </div>
          <button type="button" class="btn solid" data-open="info-{k}">Xem infographic đầy đủ</button>
        </div>
        <div class="guide-text">
          <div class="guide-head">
            <h3 id="t-{k}">{escape(g['title'])}</h3>
            <p class="sub">{escape(g['sub'])}</p>
            <p class="script">{escape(g['tagline'])}</p>
          </div>
          <div class="block">
            <h4>Vật liệu cần chuẩn bị</h4>
            <ul class="pills">{materials}</ul>
            {note}
          </div>
          <div class="block">
            <h4>Các bước thực hiện</h4>
            <ol class="steps">{steps}</ol>
          </div>
          {tips}
          {guide_foot_html(i)}
        </div>
      </article>"""


def viewer_html(g, uri, size):
    k = g["key"]
    return f"""<dialog class="viewer" id="info-{k}" aria-labelledby="vt-{k}">
  <div class="viewer-bar">
    <h3 id="vt-{k}">Infographic: {escape(g['title'])}</h3>
    <div>
      <button type="button" class="btn solid" data-download>Tải về để in</button>
      <button type="button" class="btn line" data-close>Đóng</button>
    </div>
  </div>
  <img src="{uri}" width="{size[0]}" height="{size[1]}" data-filename="sang-tao-xanh-{k}.png" alt="Infographic hướng dẫn {escape(g['title'].lower())}. Các bước và vật liệu cũng có dạng chữ trong trang hướng dẫn." loading="lazy">
</dialog>"""


def groups_html():
    out = []
    for name, prefix, sample in GROUPS:
        out.append(f"""        <li class="group">
          <a href="{LINKS['library']}">
            <div class="frame"><div class="shot" role="img" style="--img: var(--m-{sample.lower()})" aria-label="{escape(MOTIFS[sample])}"></div></div>
            <h3>{escape(name)}</h3>
            <p>Mã {prefix}-001, {prefix}-002…</p>
          </a>
        </li>""")
    return "\n".join(out)


def main():
    asset_vars, infographics = build_assets()
    html = (HERE / "template.html").read_text(encoding="utf-8")
    parts = {
        "{{ASSET_VARS}}": asset_vars,
        "{{CHIPS}}": chips_html(),
        "{{CARDS}}": cards_html(),
        "{{GUIDE_NAV}}": guide_nav_html(),
        "{{GUIDES}}": "\n".join(guide_html(i, g) for i, g in enumerate(GUIDES)),
        "{{GROUPS}}": groups_html(),
        "{{VIEWERS}}": "\n".join(viewer_html(g, *infographics[g["key"]]) for g in GUIDES),
        "{{COUNT}}": str(len(GUIDES)),
        "{{LINK_HOME}}": LINKS["home"],
        "{{LINK_LIBRARY}}": LINKS["library"],
        "{{LINK_COMMUNITY}}": LINKS["community"],
    }
    for g in GUIDES:
        parts["{{ALT_%s}}" % g["key"]] = escape(g["alt"])
    for placeholder, value in parts.items():
        html = html.replace(placeholder, value)
    unreplaced = sorted(set(re.findall(r"\{\{[A-Za-z_]+\}\}", html)))
    if unreplaced:
        raise SystemExit("Unreplaced placeholders: " + ", ".join(unreplaced))
    OUT.write_text(html, encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size / 1024:.0f} KB)")


if __name__ == "__main__":
    main()
