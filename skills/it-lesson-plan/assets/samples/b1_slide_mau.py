# -*- coding: utf-8 -*-
"""Script mẫu dựng 2_SLIDE.pptx — Scratch 1.1 Bài 1: Khám phá sân khấu Scratch.

Khung chuẩn 8 slide: Cover · Kiến thức 1–3 · Demo · Lỗi hay gặp · BTVN · Tổng kết.
Slide = thẻ kiến thức cô đọng; bước demo chi tiết nằm ở mục III giáo án.
Chép file này vào `_build/b<n>_slide.py` của bài rồi thay nội dung. Chạy: python b1_slide_mau.py [đường/dẫn/2_SLIDE.pptx]
"""
from pathlib import Path
import sys

BASE = Path(__file__).parent
sys.path.insert(0, str(BASE.parents[1] / "scripts"))

from pptx.enum.text import MSO_ANCHOR
from howls_pptx import (Deck, accent_for, dot_join, INK, WHITE, BAD, DARKBG,
                        DKCARD, DKLINE, DKMUTE, DKTEXT)
from scratch_blocks import draw_script

ACCENT, ACCENT2 = accent_for("5_Scratch")
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else BASE / "2_SLIDE.pptx"

d = Deck(ACCENT, ACCENT2, title="Bài 1 — Khám phá sân khấu Scratch", total=8)

# ── 1 COVER ──
s = d.slide(DARKBG); d.cover(s)
d.text(s, 1.0, 1.3, 11.0, 0.5, "SCRATCH 1.1 · SÂN KHẤU, CHUYỂN ĐỘNG & SỰ KIỆN — BÀI 1",
       size=18, bold=True, color=ACCENT)
d.text(s, 1.0, 1.85, 11.2, 1.5, "Khám phá sân khấu Scratch", size=48, bold=True, color=WHITE)
d.text(s, 1.0, 2.95, 11.0, 0.6, "Ba vùng màn hình · Kéo–ghép khối · Cờ xanh · Lưu .sb3",
       size=20, color=DKMUTE)
d.card(s, 1.0, 4.05, 10.8, 1.55, fill=DKCARD, line=DKLINE)
d.text(s, 1.3, 4.25, 10.2, 0.4, "Cuối buổi em sẽ có", size=16, bold=True, color=ACCENT)
d.text(s, 1.3, 4.65, 10.0, 0.85,
       "Chương trình đầu tay: bấm cờ xanh, mèo đi ngang sân khấu rồi kêu “meo” — "
       "lưu thành tệp B1_MeoDiNgang_<tên em>.sb3 mở lại được.",
       size=18, color=WHITE, line_spacing=1.15)
# dot_join bỏ phần rỗng: chưa cấu hình tên giáo viên thì không còn dấu "·" treo cuối dòng
d.text(s, 1.0, 6.9, 11.0, 0.35, dot_join("90 phút", "10 học sinh", d.teacher), size=12, color=DKMUTE)

# ── 2 KIẾN THỨC 1 — ba vùng màn hình ──
s = d.slide()
d.title_block(s, "KIẾN THỨC 1", "Ba vùng màn hình Scratch")
zones = [("SÂN KHẤU", "Khung trên trái — nơi nhân vật hiện ra"),
         ("DANH SÁCH NHÂN VẬT", "Dải ô dưới sân khấu — chọn nhân vật để lắp lệnh"),
         ("VÙNG LẮP LỆNH", "Khoảng trống bên phải — kéo khối vào ghép")]
y = 2.0
for i, (lab, role) in enumerate(zones, 1):
    d.card(s, 0.6, y, 11.7, 1.2)
    d.num_dot(s, 0.95, y + 0.35, i, d=0.5, size=17)
    d.text(s, 1.7, y + 0.2, 4.0, 0.8, lab, size=17, bold=True, color=ACCENT,
           anchor=MSO_ANCHOR.MIDDLE)
    d.text(s, 5.9, y + 0.2, 6.1, 0.8, role, size=16, color=INK, anchor=MSO_ANCHOR.MIDDLE)
    y += 1.45
d.footer(s, 2)

# ── 3 KIẾN THỨC 2 — kéo, ghép khối thành cụm ──
s = d.slide()
d.title_block(s, "KIẾN THỨC 2", "Kéo khối và ghép thành cụm")
d.bullet_list(s, 0.6, 2.0, 6.0, [
    "Kéo: giữ khối, thả vào vùng lắp lệnh",
    "Ghép: thả sát đáy khối trên khi thấy bóng mờ",
    "Cụm chạy từ trên xuống, đúng thứ tự",
], size=16, gap=0.8)
draw_script(d, s, 7.0, 2.0, [
    ("khi bấm cờ xanh", "events", 0),
    ("đi tới x: (-200) y: (0)", "motion", 0),
    ("lướt (2) giây tới x: (200) y: (0)", "motion", 0),
    ("nói [meo] trong (1) giây", "looks", 0),
], w=5.3)
d.footer(s, 3)

# ── 4 KIẾN THỨC 3 — chạy, dừng, lưu ──
s = d.slide()
d.title_block(s, "KIẾN THỨC 3", "Chạy, dừng và lưu tệp .sb3")
items = [("CỜ XANH", "Chạy mọi cụm bắt đầu bằng “khi bấm cờ xanh”"),
         ("NÚT ĐỎ", "Dừng ngay mọi cụm đang chạy"),
         ("LƯU", "Tệp → Lưu vào máy tính → B1_MeoDiNgang_<tên em>.sb3")]
y = 2.0
for lab, body in items:
    d.card(s, 0.6, y, 11.7, 1.2)
    d.text(s, 0.9, y + 0.2, 2.6, 0.8, lab, size=17, bold=True, color=ACCENT,
           anchor=MSO_ANCHOR.MIDDLE)
    d.text(s, 3.6, y + 0.2, 8.4, 0.8, body, size=16, color=INK, anchor=MSO_ANCHOR.MIDDLE)
    y += 1.45
d.footer(s, 4)

# ── 5 DEMO — tên sản phẩm + 3–4 bước chính, GV làm trực tiếp trên Scratch ──
s = d.slide()
d.title_block(s, "DEMO", "Mèo đi ngang và kêu “meo”")
steps = ["Mở Scratch, chỉ ba vùng màn hình",
         "Lắp cụm cờ xanh → đi tới → lướt → nói",
         "Cờ xanh chạy, nút đỏ dừng",
         "Lưu B1_MeoDiNgang_<tên em>.sb3"]
y = 2.1
for i, t in enumerate(steps, 1):
    d.num_dot(s, 0.6, y, i, d=0.5, size=16)
    d.text(s, 1.35, y, 10.9, 0.55, t, size=18, color=INK, anchor=MSO_ANCHOR.MIDDLE)
    y += 0.9
d.footer(s, 5)

# ── 6 LỖI HAY GẶP (≤ 3) ──
s = d.slide()
d.title_block(s, "LỖI HAY GẶP", "Ba lỗi hay gặp")
errs = [("Bấm cờ xanh mà mèo không chạy", "Gắn cụm dưới khối “khi bấm cờ xanh”"),
        ("Hai khối không dính vào nhau", "Thả sát đáy khối trên khi thấy bóng mờ"),
        ("Lắp lệnh mà nhân vật khác chạy", "Chọn đúng mèo trong danh sách nhân vật")]
y = 2.0
for err, fix in errs:
    d.card(s, 0.6, y, 11.7, 1.2)
    d.rect(s, 0.6, y, 0.08, 1.2, fill=BAD)
    d.text(s, 0.95, y + 0.15, 11.0, 0.45, err, size=17, bold=True, color=INK)
    d.text(s, 0.95, y + 0.65, 11.0, 0.45, fix, size=15, color=ACCENT)
    y += 1.45
d.footer(s, 6)

# ── 7 BTVN ──
s = d.slide()
d.title_block(s, "BÀI TẬP VỀ NHÀ", "Khoe chú mèo biết đi")
hw = [("Bắt buộc", "Mở lại tệp .sb3, bấm cờ xanh cho người thân xem."),
      ("Nâng cao", "Thêm khối “bắt đầu âm thanh Meow” để mèo kêu thành tiếng.")]
y = 2.0
for lab, body in hw:
    d.card(s, 0.6, y, 11.7, 1.25)
    d.text(s, 0.9, y + 0.25, 2.4, 0.75, lab, size=18, bold=True, color=ACCENT,
           anchor=MSO_ANCHOR.MIDDLE)
    d.text(s, 3.5, y + 0.25, 8.5, 0.75, body, size=16, color=INK, anchor=MSO_ANCHOR.MIDDLE)
    y += 1.5
d.footer(s, 7)

# ── 8 TỔNG KẾT (≤ 3 ý + buổi sau) ──
s = d.slide(DARKBG); d.cover(s)
d.text(s, 1.0, 0.9, 11.0, 0.6, "TỔNG KẾT", size=18, bold=True, color=ACCENT)
d.text(s, 1.0, 1.4, 11.0, 0.8, "Ba điều cần nhớ", size=32, bold=True, color=WHITE)
recap = ["Ba vùng: sân khấu · nhân vật · vùng lắp lệnh",
         "Cụm khối chạy từ trên xuống, đúng thứ tự",
         "Cờ xanh chạy, nút đỏ dừng, lưu .sb3"]
y = 2.6
for i, item in enumerate(recap, 1):
    d.num_dot(s, 1.0, y, i)
    d.text(s, 1.7, y + 0.03, 9.8, 0.5, item, size=18, color=DKTEXT, anchor=MSO_ANCHOR.MIDDLE)
    y += 0.8
d.card(s, 1.0, 5.6, 10.8, 0.95, fill=DKCARD, line=DKLINE)
d.text(s, 1.3, 5.77, 10.2, 0.6, "Buổi sau — Bài 2: Toạ độ & chuyển động chính xác",
       size=16, bold=True, color=ACCENT, anchor=MSO_ANCHOR.MIDDLE)
d.footer(s, 8, dark=True)

d.save(OUT)
print("SAVED", OUT, "slides", len(d.prs.slides._sldIdLst))
