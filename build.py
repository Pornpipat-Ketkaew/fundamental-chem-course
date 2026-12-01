#!/usr/bin/env python3
"""Build the course site.

Each chapter body lives in src/chXX.html (plain HTML with <h2 id=...> sections).
This script wraps every body in the shared page shell (top bar + sidebar),
numbers the examples, and writes the finished pages to the repository root,
so GitHub Pages can serve them straight from the main branch.

    python3 build.py
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src"

CHAPTERS = [
    ("ch10", "10", "จลนศาสตร์เคมี", "Chemical Kinetics", "อัตราการเกิดปฏิกิริยา กฎอัตรา อันดับปฏิกิริยา ครึ่งชีวิต และสมการอาร์เรเนียส"),
    ("ch11", "11", "อุณหเคมี", "Thermochemistry", "พลังงาน กฎข้อที่ 1 เอนทาลปี กฎของเฮสส์ เอนโทรปี และพลังงานอิสระกิบส์"),
    ("ch12", "12", "กรดและเบส", "Acids and Bases", "ทฤษฎีกรด–เบส pH กรด–เบสแก่และอ่อน Ka, Kb และคู่กรด–เบสคอนจูเกต"),
    ("ch13", "13", "เคมีนิวเคลียร์", "Nuclear Chemistry", "การสลายกัมมันตรังสี การดุลสมการนิวเคลียร์ เสถียรภาพนิวเคลียส พลังงานยึดเหนี่ยว ครึ่งชีวิต"),
    ("ch14", "14", "เคมีอินทรีย์เบื้องต้น", "Intro to Organic Chemistry", "โครงสร้างลิวอิส ไอโซเมอร์ R/S การเรียกชื่อ IUPAC ปฏิกิริยาสำคัญ และหมู่ฟังก์ชัน"),
]

HEAD = """<!DOCTYPE html>
<html lang="th">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700&family=IBM+Plex+Sans:wght@400;600;700&family=IBM+Plex+Sans+Thai:wght@400;600;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/vendor/katex/katex.min.css">
<link rel="stylesheet" href="assets/style.css">
<script>try{{var t=localStorage.getItem('chem-theme');if(t)document.documentElement.setAttribute('data-theme',t);}}catch(e){{}}</script>
</head>
<body>
<header class="topbar">
  <button class="iconbtn menu-btn" id="menuBtn" aria-label="เปิดเมนู">☰</button>
  <a class="brand" href="index.html"><span class="brand-mark" aria-hidden="true"><i></i><i></i><i></i><i></i></span>เคมีพื้นฐาน <small>Fundamental Chemistry</small></a>
  <span class="spacer"></span>
  <input class="search" id="search" type="search" placeholder="ค้นหาหัวข้อ เช่น pH, half-life, R/S" aria-label="ค้นหาหัวข้อ">
  <button class="iconbtn" id="solBtn" title="เปิด/ปิดเฉลยทั้งหมดในหน้านี้">เฉลยทั้งหมด</button>
  <button class="iconbtn" id="themeBtn" title="สลับโหมดสว่าง/มืด" aria-label="สลับธีม">☾ ธีม</button>
</header>
<div class="app">
<nav class="side" id="side" aria-label="สารบัญ">
{nav}
</nav>
<main class="main" id="main">
<div class="page">
"""

FOOT = """
</div>
</main>
</div>
<script src="assets/vendor/katex/katex.min.js"></script>
<script src="assets/vendor/katex/contrib/mhchem.min.js"></script>
<script src="assets/vendor/katex/contrib/auto-render.min.js"></script>
<script src="assets/vendor/smiles-drawer.min.js"></script>
<script src="assets/app.js"></script>
</body>
</html>
"""

H2_RE = re.compile(r'<h2 id="([^"]+)">(.*?)</h2>', re.S)
TAG_RE = re.compile(r"<[^>]+>")


def sections(body):
    return [(i, html.unescape(TAG_RE.sub("", t).strip())) for i, t in H2_RE.findall(body)]


def nav_html(current, secs):
    out = ['<a class="home-link" href="index.html"%s>🏠 หน้าแรก / วิธีใช้</a>' % (' aria-current="page"' if current == "index" else "")]
    out.append('<h4>บทเรียน</h4>')
    for slug, num, th, en, _ in CHAPTERS:
        cur = ' aria-current="page"' if slug == current else ""
        out.append(f'<a class="ch" href="{slug}.html"{cur}><span class="num">{num}</span><span>{th}<span class="en-sub">{en}</span></span></a>')
        if slug == current:
            out.append('<div class="toc">')
            for sid, title in secs:
                out.append(f'<a href="#{sid}" data-sec="{sid}">{html.escape(title)}</a>')
            out.append('</div>')
    out.append('<h4>อื่น ๆ</h4>')
    out.append('<a class="ch" href="formulas.html"%s><span class="num">Σ</span><span>สรุปสูตรทุกบท<span class="en-sub">Formula sheet</span></span></a>' % (' aria-current="page"' if current == "formulas" else ""))
    return "\n".join(out)


def number_examples(body):
    n = 0

    def rep(m):
        nonlocal n
        n += 1
        return f'<div class="example" id="ex-{n}"><div class="ex-head"><span class="ex-tag">ตัวอย่างที่ {n}</span>'

    return re.sub(r'<div class="example"><div class="ex-head">', rep, body), n


def page(slug, title, desc, body):
    secs = sections(body)
    return HEAD.format(title=html.escape(title), desc=html.escape(desc), nav=nav_html(slug, secs)) + body + FOOT


def chapter_nav(i):
    prev_l = next_l = ""
    if i > 0:
        s, n, th, en, _ = CHAPTERS[i - 1]
        prev_l = f'<a class="pn prev" href="{s}.html"><small>← บทก่อนหน้า</small>บทที่ {n} {th}</a>'
    if i < len(CHAPTERS) - 1:
        s, n, th, en, _ = CHAPTERS[i + 1]
        next_l = f'<a class="pn next" href="{s}.html"><small>บทถัดไป →</small>บทที่ {n} {th}</a>'
    else:
        next_l = '<a class="pn next" href="formulas.html"><small>ต่อไป →</small>สรุปสูตรทุกบท</a>'
    return f'<nav class="pager">{prev_l}{next_l}</nav>'


def main():
    counts = {}
    for i, (slug, num, th, en, blurb) in enumerate(CHAPTERS):
        body = (SRC / f"{slug}.html").read_text(encoding="utf-8")
        body, n = number_examples(body)
        counts[slug] = (n, len(sections(body)))
        head = (f'<header class="ch-hero"><div class="kicker">บทที่ {num} · {en}</div>'
                f'<h1>{th}</h1><p class="lede">{blurb}</p>'
                f'<div class="stats"><span class="stat"><b>{len(sections(body))}</b>หัวข้อ</span>'
                f'<span class="stat"><b>{n}</b>ตัวอย่างพร้อมวิธีทำ</span></div></header>')
        full = head + body + chapter_nav(i)
        (ROOT / f"{slug}.html").write_text(page(slug, f"บทที่ {num} {th} ({en}) · เคมีพื้นฐาน", blurb, full), encoding="utf-8")

    # home page
    cards = []
    for slug, num, th, en, blurb in CHAPTERS:
        n, s = counts[slug]
        cards.append(f'<a class="card" href="{slug}.html"><span class="card-num">{num}</span>'
                     f'<span class="t">{th}</span><span class="en-sub">{en}</span>'
                     f'<span class="d">{blurb}</span><span class="meta">{s} หัวข้อ · {n} ตัวอย่าง</span></a>')
    home = (SRC / "index.html").read_text(encoding="utf-8").replace("{{CARDS}}", "\n".join(cards))
    total = sum(c[0] for c in counts.values())
    home = home.replace("{{TOTAL}}", str(total))
    (ROOT / "index.html").write_text(page("index", "เคมีพื้นฐาน · คอร์สเรียนบทที่ 10–14", "คอร์สเคมีพื้นฐานภาษาไทย บทที่ 10–14 พร้อมตัวอย่างโจทย์และวิธีทำ", home), encoding="utf-8")

    fbody = (SRC / "formulas.html").read_text(encoding="utf-8")
    (ROOT / "formulas.html").write_text(page("formulas", "สรุปสูตรทุกบท · เคมีพื้นฐาน", "สรุปสูตรสำคัญบทที่ 10–14", fbody), encoding="utf-8")
    print("built:", ", ".join(f"{k}={v[0]} examples" for k, v in counts.items()), f"total={total}")


if __name__ == "__main__":
    main()
