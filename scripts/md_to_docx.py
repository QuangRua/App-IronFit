"""Chuyen bao cao Markdown sang Word: Times New Roman 13, gian dong 1.3,
3 cap tieu de, khong in nghieng, chi tieu de in dam."""
import re, sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC, DST = sys.argv[1], sys.argv[2]
FONT, SIZE, SPACING = "Times New Roman", 13, 1.3


def set_font(style_or_run, bold=False):
    f = style_or_run.font
    f.name = FONT
    f.size = Pt(SIZE)
    f.bold = bold
    f.italic = False
    f.color.rgb = RGBColor(0, 0, 0)
    el = style_or_run.element if hasattr(style_or_run, "element") else style_or_run._element
    rpr = el.get_or_add_rPr() if hasattr(el, "get_or_add_rPr") else el.rPr
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for a in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(a), FONT)
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rfonts.get(qn(a)) is not None:
            del rfonts.attrib[qn(a)]


doc = Document()
sec = doc.sections[0]
sec.page_height, sec.page_width = Cm(29.7), Cm(21)
sec.left_margin, sec.right_margin = Cm(3), Cm(2)
sec.top_margin, sec.bottom_margin = Cm(2), Cm(2)

for name in ("Normal", "Heading 1", "Heading 2", "Heading 3"):
    st = doc.styles[name]
    set_font(st, bold=name != "Normal")
    pf = st.paragraph_format
    pf.line_spacing = SPACING
    pf.space_before = Pt(6) if name != "Normal" else Pt(0)
    pf.space_after = Pt(6) if name != "Normal" else Pt(6)
    pf.keep_with_next = name != "Normal"
doc.styles["Heading 1"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

# so trang o chan trang
p = sec.footer.paragraphs[0]
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run()
set_font(r)
for t, txt in (("begin", None), (None, "PAGE"), ("end", None)):
    if t:
        e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), t)
    else:
        e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = txt
    r._r.append(e)


def clean(s):
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\1", s)
    s = s.replace("`", "").replace("\u2014", ",").replace(" \u2013 ", ", ")
    s = re.sub(r"\[([^\]]+)\]\((?:https?|file)[^)]*\)", r"\1", s)
    return s.strip()


def para(text, align=None, style=None, indent=None, first=None, bold=False):
    p = doc.add_paragraph(style=style)
    if align is not None:
        p.alignment = align
    else:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.line_spacing = SPACING
    if indent is not None:
        pf.left_indent = Cm(indent)
    if first is not None:
        pf.first_line_indent = Cm(first)
    run = p.add_run(text)
    set_font(run, bold=bold)
    return p


def page_break():
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def add_table(rows):
    ncol = max(len(r) for r in rows)
    t = doc.add_table(rows=len(rows), cols=ncol)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(rows):
        for j in range(ncol):
            cell = t.cell(i, j)
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = SPACING
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = p.add_run(clean(row[j]) if j < len(row) else "")
            set_font(run, bold=(i == 0))
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


lines = open(SRC, encoding="utf-8").read().splitlines()
# tach trang bia
toc_idx = next(i for i, l in enumerate(lines) if l.startswith("## MỤC LỤC"))
cover = [l for l in lines[:toc_idx] if l.strip() and l.strip() != "---"]
for l in cover:
    if l.startswith("|"):
        continue
for l in cover[:2]:
    para(clean(l), WD_ALIGN_PARAGRAPH.CENTER, bold=True)
body_cover = cover[2:]
tbl, i = [], 0
for l in body_cover:
    if l.startswith("|"):
        if not re.match(r"^\|[\s\-:|]+\|$", l.strip()):
            tbl.append([c.strip() for c in l.strip().strip("|").split("|")])
        continue
    if tbl:
        add_table(tbl); tbl = []
    t = clean(l.lstrip("# "))
    big = l.startswith("#")
    para(t, WD_ALIGN_PARAGRAPH.CENTER, bold=big or t.startswith("Tên đề tài"))
if tbl:
    add_table(tbl)
page_break()

i = toc_idx
in_code, code_lang, table, in_math = False, "", [], False
first_chapter = True
while i < len(lines):
    l = lines[i]
    i += 1
    if l.strip().startswith("```"):
        if not in_code:
            in_code, code_lang = True, l.strip()[3:]
            if code_lang == "mermaid":
                para("[Chèn hình sơ đồ tại đây]", WD_ALIGN_PARAGRAPH.CENTER)
        else:
            in_code = False
        continue
    if in_code:
        if code_lang != "mermaid" and l.strip():
            para(l.rstrip(), WD_ALIGN_PARAGRAPH.LEFT, indent=1)
        continue
    if l.strip() == "$$":
        in_math = not in_math
        continue
    if in_math:
        continue
    if l.startswith("|"):
        if not re.match(r"^\|[\s\-:|]+\|$", l.strip()):
            table.append([c.strip() for c in l.strip().strip("|").split("|")])
        continue
    if table:
        add_table(table); table = []
    if not l.strip() or l.strip() == "---":
        continue
    if l.startswith("# "):
        txt = clean(l[2:])
        if txt.startswith("CHƯƠNG") and not first_chapter:
            page_break()
        if txt.startswith("CHƯƠNG"):
            first_chapter = False
        doc.add_heading(txt, level=1)
        continue
    if l.startswith("## "):
        txt = clean(l[3:])
        if txt in ("MỤC LỤC", "TÀI LIỆU THAM KHẢO"):
            p = doc.add_heading(txt, level=1)
        else:
            doc.add_heading(txt, level=2)
        continue
    if l.startswith("### "):
        doc.add_heading(clean(l[4:]), level=3)
        continue
    if l.startswith("> "):
        para(clean(l[2:]).replace("Ghi chú:", "Ghi chú:"), indent=0.5)
        continue
    m = re.match(r"^(\s*)[-*] (.*)", l)
    if m:
        nested = len(m.group(1)) >= 2
        mark = "+" if nested else "-"
        para(f"{mark} {clean(m.group(2))}", indent=1.5 if nested else 0.75, first=-0.5)
        continue
    m = re.match(r"^(\d+)\. (.*)", l)
    if m:
        para(f"{m.group(1)}. {clean(m.group(2))}", indent=0.75, first=-0.6)
        continue
    # dong ghi chu chen anh o dang *( ... )*
    para(clean(l), first=0.75 if len(l) > 60 else None)

if table:
    add_table(table)
doc.save(DST)
print("saved", DST)
