# -*- coding: utf-8 -*-
"""Thư viện python-docx dùng chung cho mọi tài liệu dạy học của bộ skill.

Ràng buộc in ấn: A4, lề Narrow, Times New Roman, KHÔNG highlight / KHÔNG màu nền
(in đen trắng vẫn rõ) — chỉ tô màu qua màu chữ và viền bảng.

API chính (giữ tương thích với Tin_hoc/_lib/common_docx.py):
  base_doc(cfg)              -> Document đã set trang, header signature, footer số trang
  para / run / bullet / heading / boxed / table / page_break / mcq
  title_block(doc, cfg, left, right)   -> khối tiêu đề 2 cột (brand | tên đề)
  problem(doc, label, text, parts, space, hint)
  solution_lines(doc, lines)           -> dòng "Đáp số:" tự căn phải
Text hỗ trợ **đậm**, *nghiêng* và phân số xếp tầng {tử/mẫu} (markup nhẹ), xử lý trong rich().
"""
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement, parse_xml

sys.path.insert(0, str(Path(__file__).parent))
from config import DEFAULTS, signature_text         # noqa: E402

INK   = RGBColor(0x22, 0x2B, 0x35)
NAVY  = RGBColor(0x1F, 0x3A, 0x5F)
BLUE  = RGBColor(0x2E, 0x6F, 0xB0)
GREY  = RGBColor(0x55, 0x5F, 0x6B)
GREY2 = RGBColor(0x70, 0x70, 0x70)
GREEN = RGBColor(0x2E, 0x7D, 0x46)
RED   = RGBColor(0xC0, 0x39, 0x2B)
LINE  = "BFC7D1"

_STATE = {"font": "Times New Roman", "size": DEFAULTS["font_size"]}


def FONT():
    return _STATE["font"]


def BODY():
    return _STATE["size"]


# ---------- run / paragraph ----------

def style_run(r, size=None, bold=False, italic=False, color=INK, font=None):
    font = font or FONT()
    r.font.name = font
    r.font.size = Pt(size or BODY())
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color
    rpr = r._element.get_or_add_rPr()
    rfonts = rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts = OxmlElement('w:rFonts')
        rpr.append(rfonts)
    for k in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        rfonts.set(qn(k), font)
    return r


def run(p, text, size=None, bold=False, italic=False, color=INK, font=None):
    return style_run(p.add_run(text), size, bold, italic, color, font)


_MARK = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*)")
# Hệ phương trình viết nhiều dòng: "…⎧ pt1\n  ⎨ pt2\n  ⎩ pt3[\tphần sau]"
_SYS = re.compile(r"⎧([^\n]*)((?:\n[ \t]*⎨[^\n]*)*)\n[ \t]*⎩([^\n\t]*)(\t[^\n]*)?")


def _sys_rows(m):
    mids = [ln.strip()[1:] for ln in m.group(2).split("\n") if ln.strip()]
    return [r.strip() for r in [m.group(1), *mids, m.group(3)]]


# `\*` `\{` `\}` -> chỗ giữ tạm (không đụng markup), khôi phục khi đã tách xong
_ESC = {"\\" + c: chr(i) for i, c in enumerate("*{}")}


def _esc(s):
    for k, v in _ESC.items():
        s = s.replace(k, v)
    return s


def _unesc(s):
    for k, v in _ESC.items():
        s = s.replace(v, k[1])
    return s


def text_width(s):
    """Độ rộng hiển thị ước lượng: phân số {tử/mẫu} xếp tầng chỉ chiếm max(len tử, len mẫu),
    không phải toàn bộ ký tự thô. Dùng để chọn bố cục phương án trắc nghiệm."""
    s = _SYS.sub(lambda m: max(_sys_rows(m), key=len) + (m.group(4) or ""), s)
    def w(t):
        return sum(len(x[1]) if x[0] == "t" else max(w(x[1]), w(x[2])) if x[0] == "f" else w(x[2]) + 1
                   for x in _parse(t))
    return w(s)


def _math_rpr(size, bold, color):
    """w:rPr cho run trong công thức: font/cỡ/đậm/màu lấy theo ngữ cảnh đoạn văn."""
    rpr = OxmlElement('w:rPr')
    rf = OxmlElement('w:rFonts')
    for k in ('w:ascii', 'w:hAnsi', 'w:cs'):
        rf.set(qn(k), FONT())
    rpr.append(rf)
    if bold:
        rpr.append(OxmlElement('w:b'))
    c = OxmlElement('w:color'); c.set(qn('w:val'), str(color)); rpr.append(c)
    sz = OxmlElement('w:sz'); sz.set(qn('w:val'), str(int(round((size or BODY()) * 2)))); rpr.append(sz)
    return rpr


def _mrun(txt, size, bold, color, nor=False):
    """m:r chữ thẳng (m:sty 'p') trong công thức; nor=True => chữ thường theo font tài liệu
    (m:nor), không đổi sang Cambria Math."""
    r = OxmlElement('m:r')
    mpr = OxmlElement('m:rPr')
    sty = OxmlElement('m:sty'); sty.set(qn('m:val'), 'p'); mpr.append(sty)
    if nor:
        mpr.append(OxmlElement('m:nor'))
    r.append(mpr); r.append(_math_rpr(size, bold, color))
    t = OxmlElement('m:t'); t.text = txt
    t.set(qn('xml:space'), 'preserve'); r.append(t)
    return r


def _match(s, i):
    """Vị trí ngoặc } đóng ứng với { tại s[i]; -1 nếu không cân."""
    depth = 0
    for j in range(i, len(s)):
        depth += {"{": 1, "}": -1}.get(s[j], 0)
        if depth == 0:
            return j
    return -1


def _top_slash(s):
    depth = 0
    for j, c in enumerate(s):
        depth += {"{": 1, "}": -1}.get(c, 0)
        if c == "/" and depth == 0:
            return j
    return -1


def _parse(s):
    """Tách text đã _esc thành mảnh: ('t', chữ) | ('f', tử, mẫu) cho {tử/mẫu} |
    ('r', bậc, biểu thức) cho √{…} / ∛{…}. Lồng nhau được ({√{3}/2}, √{{1/2}})."""
    out, buf, i = [], "", 0
    while i < len(s):
        rad = s[i] in "√∛" and s[i + 1:i + 2] == "{"
        k = i + 1 if rad else i
        j = _match(s, k) if s[k] == "{" else -1
        inner = s[k + 1:j] if j > 0 else ""
        if rad and j > 0:
            out.append(("t", buf)); buf = ""
            out.append(("r", "3" if s[i] == "∛" else "", inner))
            i = j + 1
        elif not rad and j > 0 and _top_slash(inner) > 0:
            q = _top_slash(inner)
            out.append(("t", buf)); buf = ""
            out.append(("f", inner[:q].strip(), inner[q + 1:].strip()))
            i = j + 1
        else:
            buf += s[i]; i += 1
    out.append(("t", buf))
    return [x for x in out if x != ("t", "")]


def _has_math(s):
    return any(x[0] != "t" for x in _parse(s))


def _math_into(e, s, size, bold, color):
    """Thêm các phần tử OMML của text s (đã _esc) vào phần tử e. Chữ dùng font tài liệu (m:nor);
    ở chế độ m:nor Word đổi − thành gạch nối ngắn => in dấu trừ bằng gạch ngang –."""
    for x in _parse(s):
        if x[0] == "t":
            e.append(_mrun(_unesc(x[1]).replace("−", "–"), size, bold, color, nor=True))
        elif x[0] == "f":
            f = OxmlElement('m:f')
            fpr = OxmlElement('m:fPr')
            ctrl = OxmlElement('m:ctrlPr'); ctrl.append(_math_rpr(size, bold, color))
            fpr.append(ctrl); f.append(fpr)
            for tag, part in (('m:num', x[1]), ('m:den', x[2])):
                el = OxmlElement(tag); _math_into(el, part, size, bold, color); f.append(el)
            e.append(f)
        else:
            r = OxmlElement('m:rad')
            rpr = OxmlElement('m:radPr')
            if not x[1]:
                h = OxmlElement('m:degHide'); h.set(qn('m:val'), '1'); rpr.append(h)
            ctrl = OxmlElement('m:ctrlPr'); ctrl.append(_math_rpr(size, bold, color)); rpr.append(ctrl)
            r.append(rpr)
            deg = OxmlElement('m:deg')
            if x[1]:
                deg.append(_mrun(x[1], size, bold, color, nor=True))
            body = OxmlElement('m:e'); _math_into(body, x[2], size, bold, color)
            r.append(deg); r.append(body)
            e.append(r)


def omath_frac(p, num, den, size=None, bold=False, color=INK):
    """Chèn phân số xếp tầng (OMML m:f) vào cuối paragraph p."""
    om = OxmlElement('m:oMath')
    _math_into(om, _esc("{%s/%s}" % (num, den)), size, bold, color)
    p._p.append(om)
    return om


def omath_system(p, rows, size=None, bold=False, color=INK):
    """Chèn hệ phương trình: ngoặc nhọn trái (m:d begChr '{', endChr rỗng) bao m:eqArr,
    mỗi hàng một m:e (phân số, căn trong hàng vẫn dựng được). rows là text đã _esc."""
    om = OxmlElement('m:oMath')
    d = OxmlElement('m:d')
    dpr = OxmlElement('m:dPr')
    for tag, val in (('m:begChr', '{'), ('m:endChr', '')):
        e = OxmlElement(tag); e.set(qn('m:val'), val); dpr.append(e)
    ctrl = OxmlElement('m:ctrlPr'); ctrl.append(_math_rpr(size, bold, color)); dpr.append(ctrl)
    d.append(dpr)
    de = OxmlElement('m:e')
    arr = OxmlElement('m:eqArr')
    for row in rows:
        e = OxmlElement('m:e')
        e.append(_mrun("&", size, bold, color))   # điểm canh ở đầu hàng => các hàng thẳng lề trái
        _math_into(e, row, size, bold, color)
        arr.append(e)
    de.append(arr); d.append(de); om.append(d)
    p._p.append(om)
    return om


def _plain(p, text, size, bold, italic, color):
    """Mảnh text đã tách **đậm**/*nghiêng*: {tử/mẫu}, √{…}, ∛{…} thành công thức, còn lại là run thường."""
    for x in _parse(text):
        if x[0] == "t":
            run(p, _unesc(x[1]), size, bold, italic, color)
        else:
            om = OxmlElement('m:oMath')
            _math_into(om, "{%s/%s}" % x[1:] if x[0] == "f" else ("∛{%s}" if x[1] else "√{%s}") % x[2],
                       size, bold, color)
            p._p.append(om)


def rich(p, text, size=None, bold=False, italic=False, color=INK):
    r"""Thêm text có markup **đậm** / *nghiêng* / phân số {tử/mẫu} vào paragraph p.
    Viết `\*` để in dấu * thật (ℕ\*, x\*y), `\{` `\}` để in ngoặc nhọn thật;
    *nghiêng* chỉ được nhận khi dấu * không dính chữ/số ở phía ngoài (3*4*5 giữ nguyên).
    Phân số: {1/4} xếp tầng, hỗn số viết liền 10{1/4}; "3/4" không ngoặc giữ nguyên như cũ.
    Căn: √{2x + 1}, căn bậc ba ∛{a}; lồng được {√{3}/2}, √{{1/2}}.
    Hệ phương trình: dòng chứa "⎧ pt1", (các dòng "⎨ pt"), dòng "⎩ ptn" => ngoặc nhọn OMML;
    chữ sau tab ở dòng ⎩ in sau hệ (vd "\t(*)")."""
    text = _esc(text)
    last = 0
    for m in _SYS.finditer(text):
        _marks(p, text[last:m.start()], size, bold, italic, color)
        omath_system(p, _sys_rows(m), size, bold, color)
        if m.group(4):
            _marks(p, m.group(4), size, bold, italic, color)
        last = m.end()
    _marks(p, text[last:], size, bold, italic, color)
    return p


def _marks(p, text, size, bold, italic, color):
    """Tách **đậm** / *nghiêng* trong text đã _esc."""
    last = 0
    for m in _MARK.finditer(text):
        tok = m.group(0)
        inner = tok[2:-2] if tok.startswith("**") else tok[1:-1]
        if not tok.startswith("**"):
            before = text[m.start() - 1] if m.start() > 0 else " "
            after = text[m.end()] if m.end() < len(text) else " "
            if before.isalnum() or after.isalnum() or inner.startswith(" ") or inner.endswith(" "):
                continue
        if m.start() > last:
            _plain(p, text[last:m.start()], size, bold, italic, color)
        if tok.startswith("**"):
            _plain(p, inner, size, True, italic, color)
        else:
            _plain(p, inner, size, bold, True, color)
        last = m.end()
    if last < len(text):
        _plain(p, text[last:], size, bold, italic, color)


def para(doc, text="", size=None, bold=False, italic=False, color=INK,
         align=None, space_after=6, space_before=0, indent=None, keep_next=False):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    pf = p.paragraph_format
    pf.space_after = Pt(space_after)
    pf.space_before = Pt(space_before)
    pf.line_spacing = 1.25
    pf.keep_with_next = keep_next
    if indent is not None:
        pf.left_indent = Inches(indent)
    if text:
        rich(p, text, size, bold, italic, color)
    return p


def bullet(doc, text, size=None, color=INK, bold_lead=None, level=1):
    p = doc.add_paragraph(style="List Bullet" if level == 1 else "List Bullet 2")
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.25
    if bold_lead:
        run(p, bold_lead, size, True, False, color)
    rich(p, text, size, False, False, color)
    return p


def heading(doc, text, level=1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14 if level == 1 else 8)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    size = BODY() + {1: 3, 2: 1, 3: 0.5}.get(level, 0)
    if _has_math(_esc(text)):   # tên Dạng có căn/phân số => dựng công thức (không xử lý **/*)
        _plain(p, _esc(text), size, True, level == 3, NAVY)
    else:
        style_run(p.add_run(text), size, True, level == 3, NAVY)
    if level == 1:
        pPr = p._p.get_or_add_pPr()
        pbdr = OxmlElement('w:pBdr')
        bottom = OxmlElement('w:bottom')
        bottom.set(qn('w:val'), 'single'); bottom.set(qn('w:sz'), '6')
        bottom.set(qn('w:space'), '4'); bottom.set(qn('w:color'), '2E6FB0')
        pbdr.append(bottom); pPr.append(pbdr)
    return p


def page_break(doc):
    p = doc.add_paragraph()
    p.add_run().add_break(WD_BREAK.PAGE)
    return p


def figure(doc, path, width_cm=6, base_dir=None):
    """Chèn ảnh (PNG/JPG/SVG-raster) căn giữa. `path` tương đối `base_dir` (thư mục file JSON)
    nếu không tồn tại tương đối cwd. Bỏ qua âm thầm (chỉ cảnh báo stderr) nếu không tìm thấy file,
    để lỗi hình không chặn build cả tài liệu."""
    p = Path(path)
    if not p.is_absolute() and not p.exists() and base_dir:
        p = Path(base_dir) / path
    if not p.exists():
        print(f"[build] CẢNH BÁO: không tìm thấy hình '{path}' — bỏ qua.", file=sys.stderr)
        return
    para_ = doc.add_paragraph()
    para_.alignment = WD_ALIGN_PARAGRAPH.CENTER
    para_.add_run().add_picture(str(p), width=Cm(width_cm))


# ---------- table helpers ----------

def set_cell_border(cell, color=LINE, sz=4):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement('w:tcBorders')
    for edge in ('top', 'left', 'bottom', 'right'):
        el = OxmlElement(f'w:{edge}')
        el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), str(sz))
        el.set(qn('w:space'), '0'); el.set(qn('w:color'), color)
        borders.append(el)
    tcPr.append(borders)


def _no_borders(t):
    tblPr = t._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement(f'w:{edge}')
        e.set(qn('w:val'), 'none'); e.set(qn('w:sz'), '0')
        e.set(qn('w:space'), '0'); e.set(qn('w:color'), 'auto')
        borders.append(e)
    tblPr.append(borders)


def boxed(doc, title, lines, accent=BLUE):
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = t.cell(0, 0)
    set_cell_border(cell, color="2E6FB0", sz=8)
    cell.paragraphs[0].clear()
    p0 = cell.paragraphs[0]
    p0.paragraph_format.space_after = Pt(4)
    style_run(p0.add_run(title), BODY(), True, False, accent)
    for ln in lines:
        p = cell.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.2
        rich(p, ln, BODY() - 0.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def table(doc, headers, rows, widths=None, header_size=None, body_size=None):
    header_size = header_size or BODY() - 0.5
    body_size = body_size or BODY() - 1
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = True
    hdr = t.rows[0].cells
    for i, h in enumerate(headers):
        set_cell_border(hdr[i])
        hdr[i].paragraphs[0].clear()
        p = hdr[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(2)
        style_run(p.add_run(str(h)), header_size, True, False, NAVY)
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            set_cell_border(cells[i])
            cells[i].paragraphs[0].clear()
            parts = val if isinstance(val, list) else [val]
            for j, part in enumerate(parts):
                p = cells[i].paragraphs[0] if j == 0 else cells[i].add_paragraph()
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.15
                rich(p, str(part), body_size, bold=(i == 0 and len(headers) > 2))
    if widths:
        for i, w in enumerate(widths):
            for r in t.rows:
                r.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


# ---------- document ----------

def _add_page_field(p):
    fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), 'PAGE')
    r = OxmlElement('w:r'); rpr = OxmlElement('w:rPr')
    rf = OxmlElement('w:rFonts')
    rf.set(qn('w:ascii'), FONT()); rf.set(qn('w:hAnsi'), FONT()); rpr.append(rf)
    sz = OxmlElement('w:sz'); sz.set(qn('w:val'), '20'); rpr.append(sz)
    r.append(rpr); t = OxmlElement('w:t'); t.text = '1'; r.append(t)
    fld.append(r); p._p.append(fld)


_WATERMARK = """<w:r xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
 xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office"><w:pict>
<v:shapetype id="_x0000_t136" coordsize="21600,21600" o:spt="136" adj="10800" path="m@7,l@8,m@5,21600l@6,21600e">
<v:formulas><v:f eqn="sum #0 0 10800"/><v:f eqn="prod #0 2 1"/><v:f eqn="sum 21600 0 @1"/><v:f eqn="sum 0 0 @2"/>
<v:f eqn="sum 21600 0 @3"/><v:f eqn="if @0 @3 0"/><v:f eqn="if @0 21600 @1"/><v:f eqn="if @0 0 @2"/>
<v:f eqn="if @0 @4 21600"/><v:f eqn="mid @5 @6"/><v:f eqn="mid @8 @5"/><v:f eqn="mid @7 @8"/><v:f eqn="mid @6 @7"/>
<v:f eqn="sum @6 0 @5"/></v:formulas>
<v:path textpathok="t" o:connecttype="custom" o:connectlocs="@9,0;@10,10800;@11,21600;@12,10800" o:connectangles="270,180,90,0"/>
<v:textpath on="t" fitshape="t"/><v:handles><v:h position="#0,bottomRight" xrange="6629,14971"/></v:handles>
<o:lock v:ext="edit" text="t" shapetype="t"/></v:shapetype>
<v:shape id="PowerPlusWaterMarkObject1" o:spid="_x0000_s2049" type="#_x0000_t136" o:allowincell="f" fillcolor="silver" stroked="f"
 style="position:absolute;margin-left:0;margin-top:0;width:440pt;height:110pt;rotation:315;z-index:-251658752;mso-position-horizontal:center;mso-position-horizontal-relative:margin;mso-position-vertical:center;mso-position-vertical-relative:margin">
<v:fill opacity=".5"/><v:textpath style="font-family:&quot;{font}&quot;;font-size:1pt" string="{text}"/></v:shape>
</w:pict></w:r>"""


def _add_watermark(section, text):
    """Chữ chìm WordArt chuẩn của Word: nằm trong header nên hiện mọi trang, không tạo word/media/."""
    q = {'"': '&quot;'}
    run_xml = _WATERMARK.format(font=escape(FONT(), q), text=escape(text, q))
    section.header.paragraphs[0]._p.append(parse_xml(run_xml))


def base_doc(cfg: dict | None = None, header: bool = True):
    """A4, lề Narrow, Times New Roman; header = signature từ cfg, footer = số trang, watermark nếu có."""
    cfg = cfg or {}
    _STATE["font"] = cfg.get("font") or "Times New Roman"
    _STATE["size"] = float(cfg.get("font_size") or DEFAULTS["font_size"])
    margin = float(cfg.get("margin_cm") or 1.27)
    doc = Document()
    st = doc.styles['Normal']
    st.font.name = FONT(); st.font.size = Pt(BODY()); st.font.color.rgb = INK
    rpr = st._element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts'); rpr.append(rf)
    for k in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
        rf.set(qn(k), FONT())
    for s in doc.sections:
        s.page_width = Cm(21.0); s.page_height = Cm(29.7)
        s.top_margin = s.bottom_margin = Cm(margin)
        s.left_margin = s.right_margin = Cm(margin)
        s.header_distance = s.footer_distance = Cm(0.7)
        if header:
            htxt = signature_text(cfg)   # config.py là nơi duy nhất quyết định header_text/teacher
            hp = s.header.paragraphs[0]; hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            if htxt:
                style_run(hp.add_run(htxt), 10, False, True, GREY2)
            fp = s.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            ftxt = cfg.get("footer_text") or ""
            if ftxt:
                style_run(fp.add_run(ftxt + "   "), 10, False, True, GREY2)
            _add_page_field(fp)
        if cfg.get("watermark"):
            _add_watermark(s, cfg["watermark"])
    return doc


def title_block(doc, left_lines, right_lines, right_align=WD_ALIGN_PARAGRAPH.CENTER):
    """Khối tiêu đề 2 cột không viền: trái = brand/lớp, phải = tên đề/mã đề/thời gian.
    Dòng đầu mỗi cột in đậm."""
    t = doc.add_table(rows=1, cols=2)
    _no_borders(t)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for cell, lines, align, w in ((t.rows[0].cells[0], left_lines, WD_ALIGN_PARAGRAPH.LEFT, 2.9),
                                  (t.rows[0].cells[1], right_lines, right_align, 4.3)):
        cell.width = Inches(w)
        cell.paragraphs[0].clear()
        for i, ln in enumerate(lines):
            p = cell.paragraphs[0] if i == 0 else cell.add_paragraph()
            p.alignment = align
            p.paragraph_format.space_after = Pt(1)
            rich(p, ln, BODY() + (0.5 if i == 0 else 0), bold=(i == 0))
    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    return t


def student_line(doc, with_score=False):
    txt = "Họ và tên: " + "." * 50 + "   Trường: " + "." * 50
    if with_score:
        txt = "Họ và tên: " + "." * 38 + "   Trường: " + "." * 32 + "   Điểm: .........."
    return para(doc, txt, space_after=8, space_before=2)


DOTS = "." * 118


def dotted_lines(doc, n):
    """n dòng chấm '…………' kín chiều ngang để học sinh làm bài (đề kiểm tra)."""
    for _ in range(int(n or 0)):
        para(doc, DOTS, space_after=0, color=GREY2, size=BODY() - 1)


PARTS_COL_MAX = {3: 24, 2: 38}   # ý dài nhất <= ngần này ký tự ở cỡ 12 => xếp được từng ấy cột


def _parts_cols(parts):
    """Số cột cho các ý nhỏ: phép tính ngắn xếp 2–3 cột, ý dài giữ một cột. 4 ý dùng 2 cột để không lẻ ô."""
    if len(parts) < 3:
        return 1
    w = max(text_width(x) for x in parts) * BODY() / 12
    if w <= PARTS_COL_MAX[3] and len(parts) != 4:
        return 3
    return 2 if w <= PARTS_COL_MAX[2] else 1


def _parts_grid(doc, parts, cols):
    """Bảng không viền, đọc theo hàng: a) b) c) rồi d) e) f)."""
    t = doc.add_table(rows=-(-len(parts) // cols), cols=cols)
    _no_borders(t)
    for i, part in enumerate(parts):
        c = t.cell(i // cols, i % cols)
        c.width = Inches(7.2 / cols)
        p = c.paragraphs[0]
        pf = p.paragraph_format
        pf.space_after = Pt(2); pf.line_spacing = 1.25; pf.left_indent = Inches(0.3)
        rich(p, part)


def problem(doc, label, text, parts=None, space=0, hint=None, level_tag=None, points=None,
            points_style="điểm", lines="blank", figure_path=None, figure_width=6, base_dir=None):
    """Nhãn + đề bài. points_style: 'điểm' -> 'Bài 1. (2 điểm) ...' (phiếu);
    'đ' -> 'Bài 1 (2đ): ...' (đề kiểm tra). lines: 'blank' = dòng trống, 'dots' = dòng chấm.
    figure_path (nếu có) in NGAY SAU đề/gợi ý, TRƯỚC dòng trống/dòng chấm làm bài — hình minh hoạ
    phải nằm trên chỗ học sinh viết, không phía dưới."""
    # keep_next chỉ khi còn ý/gợi ý/dòng làm bài theo sau; bài một đoạn liên tiếp mà đều keep_next
    # sẽ tạo chuỗi 'giữ cùng trang' đẩy cả phần sang trang mới, để trống nửa trang.
    p = para(doc, space_after=3, space_before=5, keep_next=bool(parts or hint or space))
    if points is not None and points_style == "đ":
        pts = f"{points}".replace(".", ",")
        run(p, f"{label.rstrip('.')} ({pts}đ): ", bold=True, color=NAVY)
    else:
        run(p, f"{label} ", bold=True, color=NAVY)
        if points is not None:
            run(p, f"({points} điểm) ".replace(".", ","), bold=True)
    if level_tag:
        run(p, f"[{level_tag}] ", italic=True, color=GREY2, size=BODY() - 1)
    rich(p, text)
    cols = _parts_cols(parts or [])
    if cols > 1:
        _parts_grid(doc, parts, cols)
    else:
        for part in parts or []:
            para(doc, part, space_after=2, indent=0.3)
    if hint:
        para(doc, f"*Gợi ý: {hint}*", space_after=2, indent=0.3, color=GREY)
    if figure_path:
        figure(doc, figure_path, figure_width, base_dir)
    if lines == "dots":
        dotted_lines(doc, space)
    else:
        for _ in range(int(space or 0)):
            para(doc, "", space_after=0)
    return p


def _opt_par(cell, first, letter, text):
    p = cell.paragraphs[0] if first else cell.add_paragraph()
    pf = p.paragraph_format
    pf.space_after = Pt(1); pf.line_spacing = 1.25; pf.left_indent = Inches(0.3)
    run(p, f"{letter}. ", bold=True); rich(p, text)


MCQ_INLINE_MAX = 14   # phương án dài nhất <= ngần này ký tự (độ rộng hiển thị, ở cỡ 12) => xếp 4 phương án một dòng


def mcq(doc, label, q, opts, level_tag=None, points=None, figure_path=None, figure_width=6, base_dir=None):
    """Câu trắc nghiệm 4 phương án: ngắn => 1 dòng (bảng 1x4); dài => A C trái, B D phải (bảng 2x2).
    figure_path in NGAY SAU đề, TRƯỚC bảng phương án."""
    p = para(doc, space_after=2, space_before=4, keep_next=True)
    run(p, f"{label} ", bold=True, color=NAVY)
    if points is not None:
        run(p, f"({points} điểm) ", bold=True)
    if level_tag:
        run(p, f"[{level_tag}] ", italic=True, color=GREY2, size=BODY() - 1)
    rich(p, q)
    if figure_path:
        figure(doc, figure_path, figure_width, base_dir)
    if len(opts) != 4:
        for i, o in enumerate(opts):
            para(doc, f"**{chr(65 + i)}.** {o}", space_after=1, indent=0.3)
        return p
    if max(text_width(o) for o in opts) <= MCQ_INLINE_MAX * 12 / BODY():
        # Phương án ngắn (số, ký hiệu): 4 phương án trên cùng một dòng, bảng 1x4
        t = doc.add_table(rows=1, cols=4)
        _no_borders(t)
        for c, L, o in zip(t.rows[0].cells, "ABCD", opts):
            c.width = Inches(1.8)
            _opt_par(c, True, L, o)
        return p
    t = doc.add_table(rows=1, cols=2)
    _no_borders(t)
    left, right = t.rows[0].cells
    for c in (left, right):
        c.width = Inches(3.6)
    _opt_par(left, True, "A", opts[0]); _opt_par(left, False, "C", opts[2])
    _opt_par(right, True, "B", opts[1]); _opt_par(right, False, "D", opts[3])
    return p


def solution_lines(doc, lines, indent=0.3):
    """Lời giải: mỗi phần tử một dòng. Dòng bắt đầu 'Đáp số' căn phải; dòng bắt đầu
    bằng 2 khoảng trắng thụt thêm (phép tính)."""
    if isinstance(lines, str):
        lines = [lines]
    merged = []   # hệ tách ⎧ … ⎩ thành nhiều phần tử => gộp thành một dòng cho rich()
    for ln in lines:
        if merged and "⎧" in merged[-1] and "⎩" not in merged[-1] and ln.strip()[:1] in ("⎨", "⎩"):
            merged[-1] += "\n" + ln.strip()
        else:
            merged.append(ln)
    for ln in merged:
        if ln.strip().startswith("Đáp số"):
            para(doc, ln.strip(), align=WD_ALIGN_PARAGRAPH.RIGHT, space_after=4, bold=False)
        elif ln.startswith("  "):
            para(doc, ln.strip(), space_after=1, indent=indent + 0.4)
        else:
            para(doc, ln, space_after=1, indent=indent)


def code_block(doc, lines, font="Courier New", size=None, indent=0.3):
    """Khối code: mỗi phần tử một dòng, font đơn cách, giữ nguyên khoảng trắng thụt lề, không tô nền."""
    if isinstance(lines, str):
        lines = lines.split("\n")
    size = size or BODY() - 1
    for i, ln in enumerate(lines):
        p = para(doc, space_after=6 if i == len(lines) - 1 else 0, indent=indent)
        p.paragraph_format.line_spacing = 1.0
        run(p, ln, size=size, font=font)
