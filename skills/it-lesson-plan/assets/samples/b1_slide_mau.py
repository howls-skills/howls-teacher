# -*- coding: utf-8 -*-
"""Script mẫu dựng 2_SLIDE.pptx — Scratch 1.1 Bài 1: Khám phá sân khấu Scratch.

Đủ khung 12 slide chuẩn. Chép file này vào `_build/b<n>_slide.py` của bài rồi
thay nội dung. Chạy: python b1_slide_mau.py [đường/dẫn/2_SLIDE.pptx]
"""
from pathlib import Path
import sys

BASE = Path(__file__).parent
sys.path.insert(0, str(BASE.parents[1] / "scripts"))

from pptx.enum.text import MSO_ANCHOR
from howls_pptx import (Deck, accent_for, dot_join, INK, WHITE, MUTE, BAD, DARKBG,
                        DKCARD, DKLINE, DKMUTE, DKTEXT)
from scratch_blocks import draw_script

ACCENT, ACCENT2 = accent_for("5_Scratch")
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else BASE / "2_SLIDE.pptx"

d = Deck(ACCENT, ACCENT2, title="Bài 1 — Khám phá sân khấu Scratch", total=12)

# ── 1 COVER ──
s = d.slide(DARKBG); d.cover(s)
d.text(s, 1.0, 1.3, 11.0, 0.5, "SCRATCH 1.1 · SÂN KHẤU, CHUYỂN ĐỘNG & SỰ KIỆN — BÀI 1",
       size=18, bold=True, color=ACCENT)
d.text(s, 1.0, 1.85, 11.2, 1.5, "Khám phá sân khấu Scratch", size=48, bold=True, color=WHITE)
d.text(s, 1.0, 2.95, 11.0, 0.6, "Ra lệnh cho robot · Ba vùng màn hình · Kéo–ghép khối · Cờ xanh · Lưu .sb3",
       size=20, color=DKMUTE)
d.card(s, 1.0, 4.05, 10.8, 1.55, fill=DKCARD, line=DKLINE)
d.text(s, 1.3, 4.25, 10.2, 0.4, "Cuối buổi em sẽ có", size=16, bold=True, color=ACCENT)
d.text(s, 1.3, 4.65, 10.0, 0.85,
       "Chương trình đầu tay: bấm cờ xanh, mèo đi ngang sân khấu rồi kêu “meo” — "
       "lưu thành tệp B1_MeoDiNgang_<tên em>.sb3 mở lại được.",
       size=18, color=WHITE, line_spacing=1.15)
# dot_join bỏ phần rỗng: chưa cấu hình tên giáo viên thì không còn dấu "·" treo cuối dòng
d.text(s, 1.0, 6.9, 11.0, 0.35, dot_join("90 phút", "10 học sinh", d.teacher), size=12, color=DKMUTE)

# ── 2 HOOK ──
s = d.slide()
d.title_block(s, "KHỞI ĐỘNG", "Robot pha sữa — vì sao lại đổ ra bàn?")
d.card(s, 0.6, 1.95, 5.7, 4.5)
d.rect(s, 0.6, 1.95, 0.08, 4.5, fill=BAD)
d.text(s, 0.95, 2.2, 5.1, 0.35, "LỆNH THIẾU BƯỚC", size=14, bold=True, color=MUTE)
d.text(s, 0.95, 2.7, 5.1, 0.6, "“Đổ sữa!” — robot đổ thẳng ra bàn vì chưa ai bảo lấy cốc.",
       size=14, color=MUTE, line_spacing=1.2)
d.bullet_list(s, 0.95, 3.6, 5.1, ["Máy không tự đoán ý",
                                  "Thiếu bước → làm sai",
                                  "Lỗi ở người ra lệnh"],
              size=16, gap=0.6, marker=BAD)
d.card(s, 6.6, 1.95, 5.7, 4.5)
d.rect(s, 6.6, 1.95, 5.7, 0.1, fill=ACCENT)
d.text(s, 6.95, 2.2, 5.1, 0.35, "DÃY LỆNH ĐÚNG THỨ TỰ", size=14, bold=True, color=ACCENT)
d.bullet_list(s, 6.95, 2.85, 5.1, ["Lấy cốc", "Rót sữa vào cốc",
                                   "Khuấy đều", "Đưa cốc cho bạn"],
              size=16, gap=0.6)
d.text(s, 6.95, 5.6, 5.1, 0.6, "Máy chỉ làm ĐÚNG điều được bảo, theo ĐÚNG thứ tự.",
       size=15, bold=True, color=ACCENT, line_spacing=1.15)
d.footer(s, 2)

# ── 3 KHÁI NIỆM ──
s = d.slide()
d.title_block(s, "KHÁI NIỆM", "Vở kịch trên sân khấu · Khối ghép như LEGO")
d.card(s, 0.6, 1.95, 11.7, 1.35)
d.text(s, 0.9, 2.15, 11.1, 0.5, "Một chương trình Scratch = một VỞ KỊCH diễn trên sân khấu",
       size=20, bold=True, color=INK)
d.text(s, 0.9, 2.7, 11.1, 0.45,
       "Nhân vật (sprite) = diễn viên · sân khấu = nơi diễn · khối lệnh = lời thoại.",
       size=16, color=MUTE)
pairs = [("BA VÙNG MÀN HÌNH",
          "Sân khấu (trên trái) = nơi diễn · danh sách nhân vật (dưới) = dàn diễn viên · "
          "vùng lắp lệnh (phải) = chỗ ghép kịch bản."),
         ("KHỐI GHÉP NHƯ LEGO",
          "Khối chỉ cắn vào nhau ở chỗ KHỚP — không sợ gõ sai, sai thì tách ra ghép lại.")]
x = 0.6
for lab, body in pairs:
    d.card(s, x, 3.55, 5.75, 1.7)
    d.text(s, x + 0.3, 3.75, 5.15, 0.35, lab, size=15, bold=True, color=ACCENT)
    d.text(s, x + 0.3, 4.2, 5.15, 0.95, body, size=14, color=INK, line_spacing=1.15)
    x += 5.95
d.card(s, 0.6, 5.5, 11.7, 1.15)
d.rect(s, 0.6, 5.5, 0.08, 1.15, fill=ACCENT)
d.text(s, 0.95, 5.7, 11.1, 0.75,
       "Luật vàng: em không GÕ lệnh — em KÉO khối và GHÉP theo đúng thứ tự.",
       size=17, bold=True, color=INK, line_spacing=1.15)
d.footer(s, 3)

# ── 4 ĐỀ BÀI ──
s = d.slide()
d.title_block(s, "THỰC HÀNH", "Mèo đi ngang và kêu “meo”")
d.card(s, 0.6, 1.95, 11.7, 1.1)
d.text(s, 0.9, 2.15, 11.1, 0.7, "Bấm cờ xanh: mèo đi ngang sân khấu rồi kêu “meo”. Lưu .sb3.",
       size=19, bold=True, color=INK)
reqs = ["Chọn nhân vật Mèo trong danh sách nhân vật",
        "Kéo khối “khi bấm cờ xanh” làm đầu cụm",
        "Ghép “đi tới x: -200 y: 0” → mèo về mép trái",
        "Ghép “lướt 2 giây tới x: 200 y: 0” → đi mượt sang phải",
        "Ghép “nói [meo] trong 1 giây”",
        "Cờ xanh chạy · nút đỏ dừng · lưu B1_MeoDiNgang_<tên em>.sb3"]
y = 3.25
for i, t in enumerate(reqs, 1):
    d.num_dot(s, 0.6, y, i, d=0.45, size=16)
    d.text(s, 1.25, y, 11.0, 0.5, t, size=16, color=INK, anchor=MSO_ANCHOR.MIDDLE)
    y += 0.62
d.footer(s, 4)

# ── 5 DEMO 1 — ba vùng màn hình ──
s = d.slide()
d.title_block(s, "DEMO BƯỚC 1 / 4", "Ba vùng màn hình — gọi đúng tên")
zones = [("SÂN KHẤU", "Khung lớn góc trên bên trái, có chú mèo",
          "Nơi diễn — mọi thứ nhân vật làm hiện ở đây"),
         ("DANH SÁCH NHÂN VẬT", "Dải ô nhỏ ngay dưới sân khấu",
          "Dàn diễn viên — chọn nhân vật nào thì lắp lệnh cho nhân vật đó"),
         ("VÙNG LẮP LỆNH", "Khoảng trống rộng bên phải, hộp khối nhiều màu",
          "Chỗ kéo khối ra và ghép thành kịch bản")]
y = 1.95
for i, (lab, where, role) in enumerate(zones, 1):
    d.card(s, 0.6, y, 11.7, 1.45)
    d.num_dot(s, 0.95, y + 0.45, i, d=0.5, size=17)
    d.text(s, 1.7, y + 0.2, 3.9, 0.4, lab, size=16, bold=True, color=ACCENT)
    d.text(s, 1.7, y + 0.68, 3.9, 0.6, where, size=13, color=MUTE, line_spacing=1.1)
    d.text(s, 5.9, y + 0.35, 6.1, 0.8, role, size=15, color=INK,
           anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.15)
    y += 1.6
d.footer(s, 5)

# ── 6 DEMO 2 — kéo ghép khối ──
s = d.slide()
d.title_block(s, "DEMO BƯỚC 2 / 4", "Kéo · Ghép · Tách · Xoá khối")
ops = [("KÉO", "Bấm giữ khối trong hộp lệnh, kéo sang vùng lắp lệnh rồi thả"),
       ("GHÉP", "Kéo khối lại gần đáy khối trên đến khi thấy BÓNG MỜ rồi thả"),
       ("TÁCH", "Bấm giữ khối rồi kéo rời khỏi cụm — không mất khối nào"),
       ("XOÁ", "Kéo khối trả về hộp lệnh bên trái (hoặc chuột phải → Xoá khối)")]
y = 2.1
for lab, body in ops:
    d.text(s, 0.9, y, 2.4, 0.4, lab, size=16, bold=True, color=ACCENT)
    d.text(s, 3.4, y, 8.9, 0.4, body, size=15, color=INK)
    y += 0.62
d.card(s, 0.6, 4.9, 11.7, 0.85)
d.text(s, 0.9, 5.1, 11.1, 0.5,
       "Không sợ gõ sai: chữ trong khối chọn từ danh sách, em chỉ kéo và ghép.",
       size=15, color=MUTE)
d.footer(s, 6)

# ── 7 DEMO 3 — cụm khối thật (vẽ bằng draw_script) ──
s = d.slide()
d.title_block(s, "DEMO BƯỚC 3 / 4", "Lắp cụm mèo đi ngang và kêu “meo”")
draw_script(d, s, 0.7, 2.1, [
    ("khi bấm cờ xanh", "events", 0),
    ("đi tới x: (-200) y: (0)", "motion", 0),
    ("lướt (2) giây tới x: (200) y: (0)", "motion", 0),
    ("nói [meo] trong (1) giây", "looks", 0),
], w=5.3)
d.card(s, 6.7, 2.0, 5.6, 4.0)
d.text(s, 7.0, 2.2, 5.0, 0.4, "ĐỌC TỪ TRÊN XUỐNG", size=16, bold=True, color=ACCENT)
d.bullet_list(s, 7.0, 2.8, 5.0, [
    "Vàng = Sự kiện — công tắc khởi động",
    "Xanh dương = Chuyển động",
    "Tím = Ngoại hình — bong bóng thoại",
    "Ghép sát đáy khối trên, đúng thứ tự",
], size=15, gap=0.62)
d.text(s, 6.7, 5.4, 5.6, 0.5, "Muốn có tiếng: thêm khối “bắt đầu âm thanh Meow”.",
       size=14, color=MUTE, line_spacing=1.15)
d.footer(s, 7)

# ── 8 DEMO 4 — chạy, dừng, lưu ──
s = d.slide()
d.title_block(s, "DEMO BƯỚC 4 / 4", "Chạy, dừng và lưu .sb3")
d.card(s, 0.6, 1.95, 5.7, 2.4)
d.text(s, 0.9, 2.15, 5.1, 0.4, "CỜ XANH CHẠY · NÚT ĐỎ DỪNG", size=16, bold=True, color=ACCENT)
d.text(s, 0.9, 2.65, 5.1, 1.5,
       "Bấm LÁ CỜ XANH trên sân khấu để chạy cả cụm. Bấm NÚT ĐỎ kề bên để dừng ngay.",
       size=15, color=INK, line_spacing=1.2)
d.card(s, 6.6, 1.95, 5.7, 2.4)
d.text(s, 6.9, 2.15, 5.1, 0.4, "LƯU THÀNH TỆP .sb3", size=16, bold=True, color=ACCENT)
d.text(s, 6.9, 2.65, 5.1, 1.5,
       "Tệp → Lưu vào máy tính → đặt tên B1_MeoDiNgang_<tên em>.sb3 vào thư mục lớp.",
       size=15, color=INK, line_spacing=1.2)
d.bullet_list(s, 0.6, 4.6, 11.5, [
    "Cờ xanh = mở màn · nút đỏ = hạ màn dừng ngay",
    "Trên web scratch.mit.edu: Tệp → Tải xuống máy tính để có tệp .sb3",
    "Mở lại kiểm tra: Tệp → Tải từ máy tính → chọn tệp .sb3 vừa lưu",
], size=16, gap=0.6)
d.footer(s, 8)

# ── 9 LỖI THƯỜNG GẶP ──
s = d.slide()
d.title_block(s, "LƯU Ý", "Lỗi thường gặp")
errs = [("Bấm cờ xanh mà mèo không chạy", "Cụm chưa gắn dưới khối “khi bấm cờ xanh”"),
        ("Hai khối không dính vào nhau", "Kéo gần đáy khối trên, thấy bóng mờ rồi thả"),
        ("Lắp lệnh mà nhân vật khác chạy", "Bấm chọn đúng mèo trong danh sách nhân vật"),
        ("Không sửa được chữ trong khối “nói”", "Bấm vào ô chữ trong khối rồi gõ"),
        ("Mèo chạy lại xuất phát sai chỗ", "Đặt “đi tới x:-200 y:0” ngay đầu cụm"),
        ("Đóng Scratch mà quên lưu", "Tệp → Lưu vào máy tính trước khi đóng")]
for i, (err, fix) in enumerate(errs):
    col, row = i % 2, i // 2
    x = 0.6 + col * 6.0
    y = 2.1 + row * 1.45
    d.card(s, x, y, 5.6, 1.2)
    d.rect(s, x, y, 0.08, 1.2, fill=BAD)
    d.text(s, x + 0.3, y + 0.15, 5.1, 0.45, err, size=14, bold=True, color=INK,
           line_spacing=1.05)
    d.text(s, x + 0.3, y + 0.7, 5.1, 0.42, fix, size=13, color=ACCENT, line_spacing=1.05)
d.footer(s, 9)

# ── 10 NÂNG CAO ──
s = d.slide()
d.title_block(s, "KỸ THUẬT NÂNG CAO", "Thêm tiếng meo · Lưu trước khi thử")
d.card(s, 0.6, 2.0, 5.7, 3.9)
d.text(s, 0.9, 2.25, 5.1, 0.4, "THÊM TIẾNG “MEO” THẬT", size=17, bold=True, color=ACCENT)
d.text(s, 0.9, 2.8, 5.1, 2.6,
       "Sau khối “nói”, kéo thêm “bắt đầu âm thanh Meow” từ hộp Âm thanh (hồng). "
       "Mèo vừa hiện bong bóng thoại vừa kêu “meo”.",
       size=15, color=INK, line_spacing=1.25)
d.card(s, 6.6, 2.0, 5.7, 3.9)
d.text(s, 6.9, 2.25, 5.1, 0.4, "LƯU TRƯỚC KHI THỬ", size=17, bold=True, color=ACCENT)
d.text(s, 6.9, 2.8, 5.1, 2.6,
       "Lắp xong một cụm chạy ngon, lưu ngay tệp .sb3 rồi mới thử đổi. "
       "Hỏng thì mở lại bản đã lưu — không phải dựng lại từ đầu.",
       size=15, color=INK, line_spacing=1.25)
d.text(s, 0.6, 6.35, 11.7, 0.5,
       "HS nhanh: đổi số 2 giây thành 1 giây xem mèo đi nhanh hay chậm hơn.",
       size=15, color=MUTE)
d.footer(s, 10)

# ── 11 BTVN ──
s = d.slide()
d.title_block(s, "BÀI TẬP VỀ NHÀ", "Khoe chú mèo biết đi")
hw = [("Bắt buộc", "Mở lại tệp .sb3, bấm cờ xanh cho người thân xem mèo đi ngang và kêu."),
      ("Nâng cao", "Thêm khối “bắt đầu âm thanh Meow” để mèo kêu thành tiếng thật."),
      ("Nhớ", "Máy làm đúng thứ tự · ba vùng màn hình · khối ghép như LEGO · lưu .sb3.")]
y = 2.0
for lab, body in hw:
    d.card(s, 0.6, y, 11.7, 1.25)
    d.text(s, 0.9, y + 0.25, 2.4, 0.75, lab, size=18, bold=True, color=ACCENT,
           anchor=MSO_ANCHOR.MIDDLE)
    d.text(s, 3.5, y + 0.25, 8.5, 0.75, body, size=16, color=INK,
           anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.15)
    y += 1.5
d.footer(s, 11)

# ── 12 TỔNG KẾT ──
s = d.slide(DARKBG); d.cover(s)
d.text(s, 1.0, 0.9, 11.0, 0.6, "TỔNG KẾT", size=18, bold=True, color=ACCENT)
d.text(s, 1.0, 1.4, 11.0, 0.8, "5 điều em đã học hôm nay", size=32, bold=True, color=WHITE)
recap = ["Máy làm đúng điều được bảo, theo đúng thứ tự",
         "Ba vùng màn hình — sân khấu · danh sách nhân vật · vùng lắp lệnh",
         "Kéo · ghép · tách · xoá khối — khối ghép như LEGO",
         "Cờ xanh chạy, nút đỏ dừng",
         "Lưu tệp .sb3 tên B1_MeoDiNgang_<HoTen>, mở lại được"]
y = 2.4
for i, item in enumerate(recap, 1):
    d.num_dot(s, 1.0, y, i)
    d.text(s, 1.7, y + 0.03, 9.8, 0.5, item, size=17, color=DKTEXT, anchor=MSO_ANCHOR.MIDDLE)
    y += 0.68
d.card(s, 1.0, 5.85, 10.8, 0.95, fill=DKCARD, line=DKLINE)
d.text(s, 1.3, 6.02, 10.2, 0.6,
       "Buổi sau — Bài 2 “Toạ độ & chuyển động chính xác”: sân khấu là bản đồ có ô toạ độ.",
       size=16, bold=True, color=ACCENT, anchor=MSO_ANCHOR.MIDDLE)
d.footer(s, 12, dark=True)

d.save(OUT)
print("SAVED", OUT, "slides", len(d.prs.slides._sldIdLst))
