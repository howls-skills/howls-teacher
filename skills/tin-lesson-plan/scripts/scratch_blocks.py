# -*- coding: utf-8 -*-
"""Vẽ khối Scratch màu trên slide pptx — dùng cho chủ đề 5_Scratch.

Chồng khối theo chiều dọc, mỗi khối = rounded-rect màu đúng nhóm lệnh Scratch,
chữ trắng Calibri. Khối lồng (trong vòng lặp / rẽ nhánh) thụt phải + có thanh
dọc màu khối cha ôm sang trái để HS nhìn ra cấu trúc C.

Dùng: from scratch_blocks import draw_script, CAT
      draw_script(d, s, x, y, [("khi bấm cờ xanh","events",0),
                               ("lặp lại 4 lần","control",0),
                               ("di chuyển 100 bước","motion",1),
                               ("xoay ↻ 90 độ","motion",1)])
`d` là Deck của howls_pptx (dùng d.rect / d.text).
"""
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR
from pptx.enum.text import PP_ALIGN

# Màu nhóm khối chuẩn Scratch 3
CAT = {
    "motion":    "4C97FF",
    "looks":     "9966FF",
    "sound":     "CF63CF",
    "events":    "FFBF00",
    "control":   "FFAB19",
    "sensing":   "5CB1D6",
    "operators": "59C059",
    "variables": "FF8C1A",
    "pen":       "0FBD8C",
}


def draw_script(d, s, x, y, items, w=3.6, unit=0.5, indent_w=0.34, size=12.5):
    """Vẽ 1 cụm khối. items: list (label, category, indent).

    Trả về y ngay dưới cụm (để xếp cụm kế tiếp). Thanh ôm dọc màu khối cha
    được suy ra: mọi khối indent k>0 nối vào khối gần nhất phía trên có indent k-1.
    """
    h = unit * 0.86                       # chiều cao thân khối
    parent_cat = {}                       # indent -> màu khối mở gần nhất
    yy = y
    for label, cat, ind in items:
        color = CAT[cat]
        if ind == 0:
            parent_cat = {0: color}
        else:
            parent_cat[ind] = color
        bx = x + ind * indent_w
        bw = w - ind * indent_w
        # thanh ôm dọc của khối cha (nối khối con vào cụm C)
        if ind > 0:
            pc = parent_cat.get(ind - 1, CAT["control"])
            d.rect(s, x + (ind - 1) * indent_w, yy - unit * 0.07,
                   0.11, h + unit * 0.14, fill=pc)
        d.rect(s, bx, yy, bw, h, fill=color,
               shape=MSO_SHAPE.ROUNDED_RECTANGLE)
        d.text(s, bx + 0.16, yy, bw - 0.28, h, label, size=size, bold=True,
               color="FFFFFF", align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)
        # khối này là "mở cụm" cho các khối con indent+1
        parent_cat[ind + 1] = color
        yy += unit
    return yy


if __name__ == "__main__":
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).parent))
    import tempfile
    from howls_pptx import Deck

    d = Deck("FF8C1A", title="self-check", total=1)
    s = d.slide()
    end = draw_script(d, s, 1.0, 1.5, [
        ("khi bấm cờ xanh", "events", 0),
        ("xóa tất cả", "pen", 0),
        ("bút xuống", "pen", 0),
        ("lặp lại 4 lần", "control", 0),
        ("di chuyển 100 bước", "motion", 1),
        ("xoay ↻ 90 độ", "motion", 1),
        ("nói [Xong!] trong 1 giây", "looks", 0),
    ])
    # 7 khối: mỗi khối >=2 shape (rect + text); 2 khối con thêm thanh ôm
    assert len(s.shapes) >= 7 * 2, len(s.shapes)
    assert end > 1.5
    out = Path(tempfile.mkdtemp()) / "blocks.pptx"
    d.save(out)
    print("scratch_blocks self-check OK:", out, "| shapes:", len(s.shapes))
