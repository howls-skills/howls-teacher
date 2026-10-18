# 3_SAN_PHAM.zip — gói sản phẩm của bài

Gói thứ ba trong bộ 7 file tài liệu — một file zip phẳng gồm **đáp án mẫu** (sản phẩm hoàn chỉnh, GV
chạy ở phần DEMO trực tiếp và cuối buổi làm mục tiêu), **template trống** (cùng khung, thiếu đúng phần
HS phải làm, phát vào máy HS trước giờ thực hành) và **README.txt** (hướng dẫn mở, lưu, nghiệm thu;
ASCII không dấu để Notepad máy nào cũng đọc được).

Mỗi bài agent viết `_build/b<n>_sanpham.py` — import thư viện của skill, tự assert rồi ghi
`3_SAN_PHAM.zip` vào thư mục bài. Không sửa tay file trong zip, sửa script rồi build lại.

## Quy ước tên

| Vai trò | Tên trong zip |
|---|---|
| Đáp án mẫu | `DAP_AN_<Ten>.<ext>` |
| Template trống | `TEMPLATE_<Ten>.<ext>` |
| Dữ liệu nguồn kèm theo (nếu có) | `SO_LIEU_<Ten>.<ext>` |
| Hướng dẫn | `README.txt` |

`<Ten>` là ASCII không dấu, nối bằng `_` (ví dụ `Meo_di_ngang`, `Bang_diem_lop`). Không dùng hậu tố
`_Mau` / `_Trong` (di sản V1 ở `3_Excel`). Tên file HS nộp ghi trong README:
`B<n>_<TenBai>_<HoTen>.<ext>` — ví dụ `B1_MeoDiNgang_NguyenAn.sb3`. Bài Python thường **không có
TEMPLATE** (HS tự gõ từ dòng đầu), gói `DAP_AN_bai<n>.py` + `README.txt` là đủ.

## Dựng file theo định dạng

| Định dạng | Công cụ | Lưu ý |
|---|---|---|
| `.sb3` | `scripts/sb3.py` | Asset phải có sẵn trong `<chuong>/_assets/`, tải bằng `scripts/fetch_assets.py` |
| `.py` | viết chuỗi nguồn ngay trong script | `compile()` rồi chạy thử bằng `sys.executable` |
| `.xlsx` | `openpyxl` | DAP_AN có công thức thật, TEMPLATE để trống ô công thức |
| `.pptx` (sản phẩm HS) | `python-pptx` layout mặc định | **Không** dùng `Deck` của `howls_pptx.py` |

### .sb3 — DSL của `sb3.py`

Sinh file Scratch 3 thật, không cần mở Scratch GUI. `Project.save()` tự lo id / parent / next /
shadow menu; chỉ cần khai báo khối dạng cây. Asset xem `scratch-assets.md`.

```python
p = sb.Project(ASSETS)                    # ASSETS = thư mục <md5>.<ext>
p.stage.costume_("backdrop1", WHITE_BG)   # phông nền cho sân khấu
cat = p.sprite("Mèo", x=-200, y=0)        # thêm nhân vật, props = thuộc tính sprite
cat.costume_("costume1", CAT1)            # trang phục
cat.sound_("Meow", MEOW)                  # âm thanh (.wav, đọc rate/sampleCount từ file)
cat.declare_var("Điểm", 0, monitor=True)  # biến, monitor=True hiện thanh trên sân khấu
cat.script(sb.when_flag(), sb.go_to(-200, 0), sb.glide(2, 200, 0), sb.say("meo", 1))
p.save(path)                              # zip .sb3, kiểm md5 mọi asset
```

Nhóm khối có sẵn (thêm opcode vào `sb3.py` khi chương sau cần):

| Nhóm | Hàm |
|---|---|
| Sự kiện (hat) | `when_flag` `when_key` `when_clicked` `when_receive` `when_backdrop` `when_clone` · `broadcast` `broadcast_wait` |
| Chuyển động | `move` `go_to` `glide` `turn` `point` `point_towards` `goto_target` `bounce` `rotation_style` `change_x/y` `set_x/y` `x_pos` `y_pos` |
| Ngoại hình | `costume` `next_costume` `backdrop` `next_backdrop` `say` `think` `show` `hide` `set_size` `change_size` `set_effect` `change_effect` `clear_effects` `go_to_front` `go_layers` |
| Âm thanh | `play` `play_done` `stop_sounds` `set_volume` `change_volume` |
| Điều khiển | `wait` `repeat` `forever` `repeat_until` `if_` `if_else` `wait_until` `stop` `create_clone` `delete_clone` |
| Cảm biến | `touching` `touching_color` `distance_to` `key_pressed` `mouse_x` `mouse_y` |
| Biến, phép toán | `var` `set_var` `change_var` `show_var` `hide_var` · `op_add/sub/mul/div/mod/round` `op_random` `op_join` `op_lt/eq/gt/and/or/not` |
| Bút | `pen_clear` `pen_down` `pen_up` `set_pen_size` `set_pen_color` (tự bật extension `pen`) |

Khối C nhận thân làm tham số: `repeat(4, move(100), turn(90))`, `if_else(cond, [a, b], [c])`. Điều
kiện và reporter lồng tự nhiên: `if_(op_and(touching("Hero"), op_lt(var("cham"), 1)), ...)`.

### .py — bài Python

Viết chuỗi nguồn trong script, `compile(src, name, "exec")` để bắt lỗi cú pháp mà không sinh
`__pycache__`. Bài không cần `input()` thì chạy thử thật bằng `subprocess.run([sys.executable, ...])`
và assert dòng kết quả có trong `stdout`; bài có `input()` thì truyền sẵn stdin
(`input="8\n7\n9\n"`) — không bao giờ gọi chuỗi `"python3"`, luôn dùng `sys.executable`.

### .xlsx — bài Excel

`openpyxl` **không tính giá trị công thức**, chỉ lưu chuỗi. Chỉ assert được ô có đúng công thức
(`ws["D2"].value == "=SUM(B2:C2)"`), không assert được kết quả — báo cáo cuối luôn nhắc thầy mở Excel
thật xem số ra đúng chưa. DAP_AN có công thức thật `=SUM(...)`; TEMPLATE giữ dữ liệu và tiêu đề,
ô công thức để `None`.

### .pptx — sản phẩm HS làm

Layout mặc định của `python-pptx` (`slide_layouts[0]` Title Slide, `[1]` Title and Content, `[5]`
Title Only) vì HS phải thấy đúng giao diện PowerPoint thật và tập chọn layout. `Deck` của
`scripts/howls_pptx.py` chỉ dành cho `2_SLIDE.pptx` của GV.

## Nguyên tắc TEMPLATE

1. Để trống **đúng** phần kỹ năng của buổi, giữ nguyên phần buổi trước đã học (nhân vật, phông nền,
   tiêu đề, dữ liệu) để HS không mất thời gian dựng lại.
2. Không lộ đáp án: không để công thức, không để chuỗi khối hoàn chỉnh; gợi ý viết trong ngoặc
   `(Gõ tên chủ đề — ví dụ: …)` hoặc để trong Notes.
3. Mở/chạy được ngay: .sb3 phải có ít nhất khối hat, .xlsx mở không báo hỏng, .pptx đủ slide.

## Khung README.txt (ASCII không dấu)

```
Giao vien: <Ten giao vien bo dau>

SAN PHAM MAU - <CHU DE> <cap>.<chuong> / BAI <n>: <Ten bai>
===========================================================

1) DAP_AN_<Ten>.<ext>   - lam duoc gi, dung de lam gi
2) TEMPLATE_<Ten>.<ext> - thieu phan nao, phat luc nao
3) README.txt - file nay.

CACH MO FILE          (web / phan mem desktop, tung buoc menu)
CACH LUU BAI CUA HS   (menu luu + quy uoc ten B<n>_<TenBai>_<HoTen>.<ext>)
CAC KHOI / DONG CODE TRONG DAP_AN   (liet ke theo thu tu, kem nhom lenh)
TIEU CHI NGHIEM THU   (5 y, dat 4/5 la hoan thanh)
NGUON ASSET           (chi bai Scratch - xem scratch-assets.md)
```

`pack()` tự động chèn dòng `Giao vien: <Ten giao vien bo dau>` ở đầu `README.txt` từ config signature (chuẩn S-9); script bài không cần tự gõ dòng này.

## Assert bắt buộc trong script

| Kiểm | Cách |
|---|---|
| README ASCII, zip phẳng, `namelist()` khớp | `pack()` tự assert cả ba |
| Không để lại file tạm | `pack()` ghi bằng `writestr`; file trung gian đặt trong `tempfile.TemporaryDirectory()` |
| `.sb3` mở được, asset đủ | mọi `md5ext` trong `project.json` phải có trong `namelist()` của .sb3 |
| `.sb3` đúng thiết kế | đếm khối `topLevel`, kiểm `opcode` của hat (TEMPLATE thường đúng 1 hat) |
| `.py` không lỗi cú pháp | `compile(src, name, "exec")` |
| `.py` chạy ra kết quả | `subprocess.run([sys.executable, ...])`, assert `stdout`, assert không có `Traceback` |
| `.xlsx` có công thức | `load_workbook(...)["Sheet"]["D2"].value == "=SUM(B2:C2)"` |
| `.pptx` đủ slide | `len(prs.slides) == n` |

## Đoạn đầu script chuẩn

```python
# -*- coding: utf-8 -*-
"""Build 3_SAN_PHAM.zip — <Chu de> <cap>.<chuong> Bai <n>: <Ten bai>."""
import sys, tempfile
from pathlib import Path

BASE = Path(__file__).parent                  # <chuong>/_build
sys.path.insert(0, "<duong_dan_skill>/it-lesson-plan/scripts")
import sb3 as sb                              # chỉ bài Scratch
from fetch_assets import fetch                # chỉ bài Scratch
from zip_product import pack

TGT = BASE.parent / "<stt>_<Ten_bai>"         # thư mục bài
ASSETS = BASE.parent / "_assets"              # chỉ bài Scratch
```

Mẫu đầy đủ chạy được: `assets/samples/b1_sanpham_mau.py`.
