#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm tra 2_SLIDE.pptx đã dựng có đúng chuẩn slide Tin học không.

Dùng: python check_pptx.py file.pptx [--slides 12]

Kiểm tra:
  - đúng số slide (mặc định 12)
  - khổ 16:9
  - mọi run có đặt font đều thuộc {Calibri, Courier New} (run không đặt font
    tường minh thì bỏ qua — do theme quyết định)
  - mọi slide trừ cover (slide 1) có footer dạng "n/tổng"
  - không slide nào trống (không có shape)
Thoát 0 nếu OK, 1 nếu có lỗi. In từng dòng OK/LỖI.
"""
import sys
from pathlib import Path

from pptx import Presentation

sys.path.insert(0, str(Path(__file__).parent))
from howls_pptx import FONT, CODE_FONT  # noqa: E402

FONTS_OK = {FONT, CODE_FONT}


def slide_text(s):
    """Gom toàn bộ chữ trong slide thành một chuỗi."""
    out = []
    for sp in s.shapes:
        if sp.has_text_frame:
            out.append(sp.text_frame.text)
    return "\n".join(out)


def bad_fonts(s):
    """Tên font lạ (khác Calibri / Courier New) có trong slide."""
    names = set()
    for sp in s.shapes:
        if not sp.has_text_frame:
            continue
        for p in sp.text_frame.paragraphs:
            for r in p.runs:
                if r.font.name and r.font.name not in FONTS_OK:
                    names.add(r.font.name)
    return sorted(names)


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__); return 2
    opt = {argv[i]: argv[i + 1] for i, a in enumerate(argv) if a.startswith("--") and i + 1 < len(argv)}
    want = int(opt.get("--slides", 12))
    prs = Presentation(str(Path(args[0])))
    slides = list(prs.slides)
    fails = 0

    def report(ok, msg):
        nonlocal fails
        print(("OK   " if ok else "LỖI  ") + msg)
        if not ok:
            fails += 1

    report(len(slides) == want, f"số slide = {len(slides)} (cần {want})")
    report(prs.slide_width * 9 == prs.slide_height * 16,
           f"khổ 16:9 ({prs.slide_width}x{prs.slide_height} EMU)")

    fonts = sorted({f for s in slides for f in bad_fonts(s)})
    report(not fonts, f"font lạ: {', '.join(fonts)}" if fonts
           else f"font chỉ dùng {' / '.join(sorted(FONTS_OK))}")

    no_footer = [i for i, s in enumerate(slides, 1)
                 if i > 1 and f"{i}/{len(slides)}" not in slide_text(s)]
    report(not no_footer, f"footer n/{len(slides)} thiếu ở slide {no_footer}" if no_footer
           else f"mọi slide (trừ cover) có footer n/{len(slides)}")

    empty = [i for i, s in enumerate(slides, 1) if not slide_text(s).strip()]
    report(not empty, f"slide trống: {empty}" if empty else "không slide nào trống")

    print("KẾT QUẢ:", "OK" if fails == 0 else "CÓ LỖI")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
