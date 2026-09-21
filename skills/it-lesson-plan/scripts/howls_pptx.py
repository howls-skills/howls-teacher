# -*- coding: utf-8 -*-
"""Helper pptx dùng chung cho slide Tin học — style elegant minimal.

Slide 16:9, một font duy nhất lấy từ config (`slide_font`, mặc định Montserrat),
nền sáng; cover + tổng kết nền charcoal có thanh accent dọc trái. 1 màu accent
duy nhất theo chủ đề (bảng ACCENT bên dưới), cảnh báo lỗi dùng xám trung tính
BAD — không đỏ.

Máy chiếu chưa cài font đó thì PowerPoint tự thay font khác (không nhúng font) —
đổi `slide_font` trong config nếu muốn font có sẵn trên máy dạy.

Dùng: deck = Deck(accent="C43E1C", accent2="E8703A", title="Bài 1 – ...")
      deck.teacher  → tên GV lấy từ config howls-core (chưa cấu hình: rỗng)
      dot_join("90 phút", "10 học sinh", deck.teacher)  → nối bằng " · ", bỏ phần rỗng

Self-check: python howls_pptx.py --selfcheck
"""
import sys
from pathlib import Path

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def _load_config():
    """Config của howls-core; lỗi/chưa cài => dict rỗng (slide vẫn dựng được)."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "howls-core" / "scripts"))
        from config import load_config
        return load_config()
    except Exception:
        return {}


_CFG = _load_config()

try:
    from config import signature_text, slide_font, warn_unconfigured
except ImportError:  # thiếu howls-core: dùng mặc định, không làm hỏng script bài
    def signature_text(cfg):
        return ""

    def slide_font(cfg):
        return "Montserrat"

    def warn_unconfigured(where):
        pass

FONT = slide_font(_CFG)     # font slide theo config, mặc định Montserrat
CODE_FONT = "Courier New"   # ngoại lệ font duy nhất — chỉ cho khối code

# Palette trung tính dùng chung — accent truyền theo chủ đề khi tạo Deck
INK    = "2B2B2B"   # chữ chính trên nền sáng
WHITE  = "FFFFFF"
LIGHT  = "F4F1EF"   # nền card sáng (hơi ấm)
MUTE   = "6B6461"   # chữ phụ trên nền sáng
LINE   = "E2DCD8"   # viền/đường kẻ mảnh
BAD    = "9A9A9A"   # xám trung tính — thanh cảnh báo lỗi
DARKBG = "262322"   # charcoal ấm — nền cover/tổng kết
DKCARD = "3A3431"   # card trên nền tối
DKLINE = "4A423E"   # viền card trên nền tối
DKMUTE = "B8B0AB"   # chữ phụ trên nền tối
DKTEXT = "ECE7E3"   # chữ nội dung trên nền tối

# Accent nhận diện phần mềm theo chủ đề: tên thư mục -> (accent, accent2|None)
ACCENT = {
    "1_Nen_tang":    ("0078D4", None),
    "2_Word":        ("2B579A", None),
    "3_Excel":       ("217346", None),
    "4_PowerPoint":  ("C43E1C", "E8703A"),
    "5_Scratch":     ("FF8C1A", None),
    "6_Python":      ("3776AB", "FFD43B"),
    "7_Web":         ("E44D26", None),
    "8_Kiem_tra":    ("DA251D", None),
}


def accent_for(path_or_name):
    """Tìm accent theo tên thư mục chủ đề xuất hiện trong đường dẫn.

    9_Tin_hoc_tre / 10_MOS không có accent riêng — dùng accent của phần mềm
    đang luyện, gọi accent_for("5_Scratch") hoặc truyền màu thẳng vào Deck.
    """
    parts = str(path_or_name).replace("\\", "/").split("/")
    for key in ACCENT:
        if key in parts or key == str(path_or_name):
            return ACCENT[key]
    raise KeyError(f"Không tìm thấy chủ đề trong {path_or_name!r} — chọn một trong {list(ACCENT)}")


def _load_teacher():
    """Tên GV in trên slide (cover), lấy từ config của howls-core. Chưa cấu hình => rỗng + cảnh báo."""
    name = signature_text(_CFG)
    if not name:
        warn_unconfigured("slide")
    return name


def dot_join(*parts):
    """Nối các phần bằng ' · ', bỏ phần rỗng — dòng chân cover không còn '·' treo khi chưa cấu hình."""
    return " · ".join(str(p).strip() for p in parts if p and str(p).strip())


def C(hexv):
    return RGBColor.from_string(hexv)


class Deck:
    def __init__(self, accent, accent2=None, title="", total=12):
        self.accent = accent
        self.accent2 = accent2 or accent
        self.title = title
        self.total = total
        self.teacher = _load_teacher()
        self.prs = Presentation()
        self.prs.slide_width = Emu(12192000)
        self.prs.slide_height = Emu(6858000)
        self._blank = self.prs.slide_layouts[6]

    def save(self, path):
        self.prs.save(str(path))

    def slide(self, bg=WHITE):
        s = self.prs.slides.add_slide(self._blank)
        s.background.fill.solid()
        s.background.fill.fore_color.rgb = C(bg)
        return s

    def rect(self, s, x, y, w, h, fill=None, line=None,
             shape=MSO_SHAPE.RECTANGLE, line_w=1.0):
        sp = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
        if fill is None:
            sp.fill.background()
        else:
            sp.fill.solid()
            sp.fill.fore_color.rgb = C(fill)
        if line is None:
            sp.line.fill.background()
        else:
            sp.line.color.rgb = C(line)
            sp.line.width = Pt(line_w)
        sp.shadow.inherit = False
        return sp

    def text(self, s, x, y, w, h, runs, size=18, bold=False, color=INK,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=1.0):
        tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = anchor
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        if isinstance(runs, str):
            runs = [(runs, size, bold, color)]
        for i, (txt_, sz, bd, col) in enumerate(runs):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = align
            if line_spacing != 1.0:
                p.line_spacing = line_spacing
            r = p.add_run()
            r.text = txt_
            r.font.name = FONT
            r.font.size = Pt(sz)
            r.font.bold = bd
            r.font.color.rgb = C(col)
        return tb

    def title_block(self, s, eyebrow, title, dark=False):
        tcol = WHITE if dark else INK
        if eyebrow:
            self.text(s, 0.6, 0.4, 12.1, 0.4, eyebrow, size=14, bold=True, color=self.accent)
            self.text(s, 0.6, 0.75, 12.1, 0.65, title, size=28, bold=True, color=tcol)
        else:
            self.text(s, 0.6, 0.5, 12.1, 0.7, title, size=28, bold=True, color=tcol)
        self.rect(s, 0.62, 1.35, 1.1, 0.06, fill=self.accent)

    def footer(self, s, page, dark=False):
        col = DKMUTE if dark else MUTE
        self.rect(s, 0.6, 7.05, 12.13, 0.01, fill=DKLINE if dark else LINE)
        self.text(s, 0.6, 7.12, 9.5, 0.3, self.title, size=10, color=col,
                  anchor=MSO_ANCHOR.MIDDLE)
        self.text(s, 11.4, 7.12, 1.33, 0.3, f"{page}/{self.total}", size=10, color=col,
                  align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)

    def bullet_list(self, s, x, y, w, items, size=17, color=INK, gap=0.5, marker=None):
        yy = y
        for item in items:
            self.rect(s, x, yy + 0.09, 0.1, 0.1, fill=marker or self.accent,
                      shape=MSO_SHAPE.OVAL)
            self.text(s, x + 0.3, yy, w - 0.3, gap, item, size=size, color=color,
                      line_spacing=1.05)
            yy += gap

    def card(self, s, x, y, w, h, fill=LIGHT, line=LINE):
        return self.rect(s, x, y, w, h, fill=fill, line=line,
                         shape=MSO_SHAPE.ROUNDED_RECTANGLE, line_w=1.0)

    def cover(self, s):
        """Thanh accent dọc trái cho slide nền tối (cover/tổng kết)."""
        self.rect(s, 0, 0, 0.18, 7.5, fill=self.accent)

    def code_card(self, s, x, y, w, lines, size=15, title=None, h=None,
                  fill=LIGHT, line=None, font=CODE_FONT):
        """Khối code monospace — ngoại lệ font duy nhất ngoài font slide, chỉ dùng
        cho code. Giữ nguyên khoảng trắng thụt lề để canh cột."""
        line = line or self.accent
        head = 0.5 if title else 0.0
        h = h or (head + 0.32 * len(lines) + 0.5)
        self.rect(s, x, y, w, h, fill=fill, line=line, line_w=1.25,
                  shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        self.rect(s, x, y, 0.09, h, fill=self.accent)
        if title:
            self.text(s, x + 0.35, y + 0.14, w - 0.6, 0.35, title, size=12,
                      bold=True, color=self.accent)
        tb = s.shapes.add_textbox(Inches(x + 0.35), Inches(y + head + 0.12),
                                  Inches(w - 0.6), Inches(h - head - 0.2))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        for i, ln in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.line_spacing = 1.08
            r = p.add_run()
            r.text = ln if ln else " "
            r.font.name = font
            r.font.size = Pt(size)
            r.font.color.rgb = C(INK)
        return tb

    def num_dot(self, s, x, y, n, d=0.5, size=18):
        """Số trong oval accent — dùng cho danh sách tổng kết."""
        self.rect(s, x, y, d, d, fill=self.accent, shape=MSO_SHAPE.OVAL)
        self.text(s, x, y, d, d, str(n), size=size, bold=True, color=WHITE,
                  align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)


if __name__ == "__main__":
    if "--selfcheck" not in sys.argv:
        print(__doc__)
        sys.exit(2)
    import tempfile

    acc, acc2 = accent_for("/kho/6_Python/1_Nhap_mon/1_Bai")
    d = Deck(acc, acc2, title="self-check", total=3)
    s = d.slide(DARKBG); d.cover(s)
    d.text(s, 1.0, 1.85, 11.2, 1.5, "Self-check", size=48, bold=True, color=WHITE)
    d.text(s, 1.0, 6.9, 11.0, 0.35, dot_join("90 phút", d.teacher), size=12, color=DKMUTE)
    s = d.slide()
    d.title_block(s, "KHÁI NIỆM", "Card · bullet · code · số thứ tự")
    d.card(s, 0.6, 1.95, 5.7, 2.0)
    d.bullet_list(s, 0.95, 2.2, 5.1, ["Ý một", "Ý hai"], size=16, gap=0.6)
    d.code_card(s, 6.6, 1.95, 5.7, ["x = 1", "print(x)"], title="bai.py")
    d.num_dot(s, 0.95, 4.3, 1)
    d.footer(s, 2)
    s = d.slide(DARKBG); d.cover(s)
    d.text(s, 1.0, 1.4, 11.0, 0.8, "Tổng kết", size=32, bold=True, color=WHITE)
    d.footer(s, 3, dark=True)

    out = Path(tempfile.mkdtemp()) / "selfcheck.pptx"
    d.save(out)
    assert out.is_file() and out.stat().st_size > 0, out
    assert len(d.prs.slides._sldIdLst) == 3
    assert d.prs.slide_width * 9 == d.prs.slide_height * 16, "không phải 16:9"
    print("SELFCHECK OK:", out, "| slides:", len(d.prs.slides._sldIdLst),
          "| font:", FONT, "| teacher:", repr(d.teacher))
