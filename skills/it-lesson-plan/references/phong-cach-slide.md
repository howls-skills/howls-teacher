# Phong cách 2_SLIDE.pptx

Slide bài Tin học là artifact sinh bằng script Python — không sửa tay trong PowerPoint.
Mỗi bài viết một script `_build/b<n>_slide.py` import thư viện `scripts/howls_pptx.py`
của skill, dựng đúng 12 slide 16:9 rồi ghi `2_SLIDE.pptx` vào thư mục bài.

## Khung 12 slide

| # | Slide | Nội dung bắt buộc |
|---|---|---|
| 1 | Cover (nền tối) | Dòng chủ đề · tên bài cỡ lớn · dải từ khoá buổi học · card "Cuối buổi em sẽ có" mô tả sản phẩm cuối · dòng chân `90 phút · 10 học sinh · {d.teacher}` |
| 2 | Hook | Tình huống đời thực mở bài, 2 cột đối lập (làm sai / làm đúng) hoặc sản phẩm mẫu chiếu trước |
| 3 | Khái niệm | 1 ẩn dụ đời thực + 2–3 card khái niệm + một "luật vàng" đóng khung |
| 4 | Đề bài thực hành | Một câu đề rõ ràng + 5–6 yêu cầu đánh số (`num_dot`), gồm cả tên file phải nộp |
| 5–8 | Demo bước 1–4 | Mỗi slide một bước, có thao tác cụ thể; Scratch dùng `draw_script`, Python/Web dùng `code_card` |
| 9 | Lỗi thường gặp | 6–8 cặp "lỗi → cách sửa", mỗi cặp một card có thanh xám `BAD` bên trái |
| 10 | Kỹ thuật nâng cao | 2 card mở rộng cho HS nhanh + 1 dòng gợi ý thử thêm |
| 11 | BTVN | Bắt buộc / Nâng cao / Nhớ — mỗi mục một card ngang |
| 12 | Tổng kết (nền tối) | 5 điều đã học đánh số + card preview buổi sau |

Slide 5–8 có thể gộp còn 3 bước nếu bài ngắn, nhưng tổng vẫn phải đủ 12 slide.

## Quy tắc style

- Font slide đọc từ config signature (`slide_font`, chuẩn S-12), mặc định **Montserrat** cho mọi chữ. Ngoại lệ duy nhất: khối code (`code_card`) dùng `CODE_FONT = "Courier New"` — có sẵn trên macOS lẫn Windows.
  > [!WARNING]
  > **Rủi ro thiếu font trên máy chiếu:** `python-pptx` không nhúng font vào tệp `.pptx`. Nếu máy chiếu hoặc máy tính ở phòng máy không cài sẵn font (như Montserrat), PowerPoint sẽ tự thay thế bằng font mặc định của hệ thống, có thể làm lệch lề hoặc nhảy dòng. Giáo viên có thể đổi `slide_font` trong config nếu muốn font có sẵn trên máy dạy hoặc cài font lên máy trình chiếu.
- Nền sáng cho slide 2–11; riêng cover và tổng kết nền tối `DARKBG` + `d.cover(s)`
  vẽ thanh accent dọc mép trái.
- **1 màu accent duy nhất** cho cả bộ slide = màu nhận diện phần mềm đang học
  (+1 tint phụ nếu có). Lấy từ dict `ACCENT` trong `scripts/howls_pptx.py`:
  `ACCENT, ACCENT2 = accent_for("5_Scratch")`. Không tự chế màu mới, không chép
  bảng màu ra chỗ khác.
- Cảnh báo lỗi dùng **xám trung tính `BAD`**, không đỏ chói — slide không phải chỗ doạ HS.
- Cỡ chữ đọc được từ cuối lớp: tiêu đề slide 28, nội dung chính 15–20, chú thích
  13–14, footer 10. Không dùng cỡ < 12 ngoài footer.
- Mọi slide trừ cover gọi `d.footer(s, n)` — slide tổng kết nền tối gọi
  `d.footer(s, 12, dark=True)`.
- Mỗi slide một ý lớn: không nhồi quá 3 khối nội dung. Chữ trên slide là gạch đầu
  dòng, lời giảng chi tiết để trong giáo án.

## API `Deck` (scripts/howls_pptx.py)

Khởi tạo: `d = Deck(accent, accent2=None, title="Bài 1 — ...", total=12)`.
`d.teacher` là tên GV lấy từ config howls-core (chưa cấu hình thì rỗng) —
luôn dùng thuộc tính này, không gõ cứng tên vào script.

| Method | Dùng khi nào | Tham số chính |
|---|---|---|
| `slide(bg=WHITE)` | Mở slide mới; `slide(DARKBG)` cho cover/tổng kết | `bg` |
| `cover(s)` | Thanh accent dọc trái, chỉ cho slide nền tối | `s` |
| `title_block(s, eyebrow, title, dark=False)` | Tiêu đề chuẩn slide 2–11 | nhãn nhỏ + tiêu đề |
| `footer(s, page, dark=False)` | Chân trang `n/total` mọi slide trừ cover | `page` |
| `text(s, x, y, w, h, runs, ...)` | Mọi khối chữ | `size`, `bold`, `color`, `align`, `anchor`, `line_spacing` |
| `rect(s, x, y, w, h, ...)` | Thanh màu, gạch chỉ, hình khối | `fill`, `line`, `shape`, `line_w` |
| `card(s, x, y, w, h, ...)` | Khung bo góc nền nhạt bọc một ý | `fill`, `line` |
| `bullet_list(s, x, y, w, items, ...)` | Danh sách chấm tròn accent | `size`, `gap`, `marker` |
| `num_dot(s, x, y, n, ...)` | Số thứ tự trong oval accent | `d` (đường kính), `size` |
| `code_card(s, x, y, w, lines, ...)` | Khối code / thông báo lỗi | `title`, `size`, `line`, `font` |
| `save(path)` | Ghi file cuối script | `path` |

Hằng màu dùng chung: `INK`, `WHITE`, `LIGHT`, `MUTE`, `LINE`, `BAD`, `DARKBG`,
`DKCARD`, `DKLINE`, `DKMUTE`, `DKTEXT`. Toạ độ tính bằng **inch**, khung slide
13.33 × 7.5 inch; lề trái/phải chuẩn 0.6.

## Vẽ khối Scratch

```python
from scratch_blocks import draw_script
draw_script(d, s, 0.7, 2.1, [
    ("khi bấm cờ xanh", "events", 0),
    ("lặp lại (4) lần", "control", 0),
    ("di chuyển (80) bước", "motion", 1),
    ("xoay ↻ (90) độ", "motion", 1),
], w=5.3)
```

`items` là list `(label, category, indent)`: `label` ghi đúng chữ tiếng Việt trong
Scratch (số để trong ngoặc tròn như trên giao diện), `indent` 0 là khối ngoài cùng,
1 trở lên là khối nằm trong vòng lặp / rẽ nhánh (tự có thanh ôm dọc màu khối cha).
Hàm trả về toạ độ y ngay dưới cụm để xếp cụm kế tiếp.

Category hợp lệ: `motion`, `looks`, `sound`, `events`, `control`, `sensing`,
`operators`, `variables`, `pen`.

## Đoạn đầu script chuẩn

```python
# -*- coding: utf-8 -*-
"""Build 2_SLIDE.pptx — Scratch 1.1 Bài 1: Khám phá sân khấu Scratch (12 slide)."""
from pathlib import Path
import sys

BASE = Path(__file__).parent
sys.path.insert(0, "<đường dẫn>/skills/it-lesson-plan/scripts")

from pptx.enum.text import MSO_ANCHOR
from howls_pptx import (Deck, accent_for, INK, WHITE, MUTE, BAD, DARKBG,
                        DKCARD, DKLINE, DKMUTE, DKTEXT)
from scratch_blocks import draw_script

ACCENT, ACCENT2 = accent_for("5_Scratch")
OUT = BASE.parent / "2_SLIDE.pptx"
d = Deck(ACCENT, ACCENT2, title="Bài 1 — Khám phá sân khấu Scratch", total=12)
```

Script mẫu đủ 12 slide: `assets/samples/b1_slide_mau.py`.

## Verify

```bash
python scripts/check_pptx.py <thư mục bài>/2_SLIDE.pptx        # mặc định 12 slide
python scripts/check_pptx.py file.pptx --slides 12
```

Kiểm: đúng số slide · khổ 16:9 · font slide theo config (mặc định Montserrat) / khối code Courier New · mọi slide trừ cover
có footer `n/12` · không slide trống. Phải ra `KẾT QUẢ: OK` trước khi giao file.
Sau đó vẫn mở PowerPoint thật xem lại tràn lề và dấu tiếng Việt.
