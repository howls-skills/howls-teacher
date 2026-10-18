#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm tra 2_SLIDE.pptx đã dựng có đúng chuẩn slide Tin học không.

Dùng: python check_pptx.py file.pptx [--slides N] [--slide-font Calibri] [--config path.json]

Kiểm tra:
  - số slide: đúng N nếu truyền `--slides N`, không truyền thì trong khoảng 6–9
  - khổ 16:9
  - mọi run có đặt font đều thuộc {font slide theo config, Courier New} (run không đặt
    font tường minh thì bỏ qua — do theme quyết định). `--slide-font` để kiểm file dựng
    bằng font khác mà không phải đổi config, ví dụ slide bản 2.x dùng Calibri
  - cover (slide 1) có tên giáo viên khi config đã cấu hình (chưa cấu hình ⇒ SKIP)
  - mọi slide trừ cover (slide 1) có footer dạng "n/<tổng thực>"
  - không slide nào trống (không có shape)
Thoát 0 nếu OK, 1 nếu có lỗi. In từng dòng OK/FAIL/SKIP.
"""
import sys
from pathlib import Path

from pptx import Presentation

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "howls-core" / "scripts"))
from howls_pptx import CODE_FONT  # noqa: E402
from config import load_config, signature_text, slide_font  # noqa: E402
from checks import Reporter  # noqa: E402

MIN_SLIDES, MAX_SLIDES = 6, 9  # slide = thẻ kiến thức cô đọng, GV demo trực tiếp


def slide_text(s):
    """Gom toàn bộ chữ trong slide thành một chuỗi."""
    out = []
    for sp in s.shapes:
        if sp.has_text_frame:
            out.append(sp.text_frame.text)
    return "\n".join(out)


def bad_fonts(s, fonts_ok):
    """Tên font lạ (khác font slide / Courier New) có trong slide."""
    names = set()
    for sp in s.shapes:
        if not sp.has_text_frame:
            continue
        for p in sp.text_frame.paragraphs:
            for r in p.runs:
                if r.font.name and r.font.name not in fonts_ok:
                    names.add(r.font.name)
    return sorted(names)


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__); return 2
    opt = {argv[i]: argv[i + 1] for i, a in enumerate(argv) if a.startswith("--") and i + 1 < len(argv)}
    want = int(opt["--slides"]) if "--slides" in opt else None
    cfg = load_config(opt.get("--config"))
    font = opt.get("--slide-font") or slide_font(cfg)
    fonts_ok = {font, CODE_FONT}
    prs = Presentation(str(Path(args[0])))
    slides = list(prs.slides)
    r = Reporter()
    report = r.check

    if want is None:
        report(MIN_SLIDES <= len(slides) <= MAX_SLIDES,
               f"số slide = {len(slides)} (cần {MIN_SLIDES}–{MAX_SLIDES})")
    else:
        report(len(slides) == want, f"số slide = {len(slides)} (cần {want})")
    report(prs.slide_width * 9 == prs.slide_height * 16,
           f"khổ 16:9 ({prs.slide_width}x{prs.slide_height} EMU)")

    fonts = sorted({f for s in slides for f in bad_fonts(s, fonts_ok)})
    report(not fonts, f"font lạ: {', '.join(fonts)} (cần {' / '.join(sorted(fonts_ok))})" if fonts
           else f"font chỉ dùng {' / '.join(sorted(fonts_ok))}")

    teacher = signature_text(cfg)
    if teacher:
        report(bool(slides) and teacher in slide_text(slides[0]),
               f"cover (slide 1) có tên giáo viên '{teacher}'")
    else:
        r.skip("tên giáo viên trên cover (chưa cấu hình giáo viên)")

    no_footer = [i for i, s in enumerate(slides, 1)
                 if i > 1 and f"{i}/{len(slides)}" not in slide_text(s)]
    report(not no_footer, f"footer n/{len(slides)} thiếu ở slide {no_footer}" if no_footer
           else f"mọi slide (trừ cover) có footer n/{len(slides)}")

    empty = [i for i, s in enumerate(slides, 1) if not slide_text(s).strip()]
    report(not empty, f"slide trống: {empty}" if empty else "không slide nào trống")

    return r.finish()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
