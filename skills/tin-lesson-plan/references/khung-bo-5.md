# Bộ 5 tài liệu một buổi Tin học

Chuẩn V2 của kho giáo trình Tin học trung tâm: mỗi bài (một buổi 90 phút, ~10 HS) có **đúng 5 tài liệu**,
đánh số cố định, tên cố định. Không thêm file, không bớt file, không đổi tên — thầy mở thư mục bài là biết
ngay cầm gì đi dạy, phát gì cho học sinh.

## 1. Năm tài liệu

| File | Ai dùng | Nội dung | Dựng bằng | Khung chi tiết |
|---|---|---|---|---|
| `1_GIAO_AN.docx` | Giáo viên | I. Mục tiêu · II. Tiến trình 90' · III. Demo từng bước; 3–4 trang | JSON → `../howls-core/scripts/build_docx.py` | `khung-giao-an-v2.md` |
| `2_SLIDE.pptx` | Chiếu trước lớp | 12 slide 16:9, elegant minimal, 1 màu accent theo phần mềm | script `b<n>_slide.py` dùng `scripts/howls_pptx.py` | `phong-cach-slide.md` |
| `3_SAN_PHAM.zip` | GV + HS | Đáp án mẫu + template trống + `README.txt` | script `b<n>_sanpham.py` dùng `scripts/sb3.py`, `scripts/zip_product.py` | `san-pham-zip.md` |
| `4_DE_LUYEN.docx` | HS làm tại lớp / về nhà | A. 16 câu trắc nghiệm × 0,25 đ + B. 3 bài thực hành × 2 đ | JSON → `build_docx.py` | `khung-de-phieu.md` |
| `5_PHIEU_BT.docx` | HS luyện tay | 10 bài thực hành dễ → khó, bám đúng kỹ năng buổi học | JSON → `build_docx.py` | `khung-de-phieu.md` |

`4_` và `5_` dùng `"answers": "inline"` — đáp án dồn cuối file sau ngắt trang. Đây là **ngoại lệ có chủ ý** so
với mặc định `separate` của package: bộ 5 phải có đúng 5 tên file, thêm `_DAP_AN.docx` là thành 7. Thầy in
riêng trang đề cho HS. Đừng "sửa cho đồng bộ" với `math-*`.

## 2. Cây thư mục

```
<stt>_<Chu_de>/                         5_Scratch, 6_Python, 3_Excel…
└── <1_Nhap_mon|2_Trung_binh|3_Nang_cao>/
    └── <stt>_<Chuong>/                 1_San_khau_chuyen_dong_su_kien
        ├── _build/                     nguồn: JSON + script, KHÔNG phát cho ai
        │   ├── b1_giaoan.json  b1_deluyen.json  b1_phieubt.json
        │   ├── b1_slide.py     b1_sanpham.py
        │   └── b2_… b3_…                (mỗi bài một bộ, số bài = số thứ tự bài trong chương)
        ├── _assets/                     ảnh, âm thanh, dữ liệu dùng chung cả chương
        └── <stt>_<Ten_bai>/             1_Kham_pha_san_khau_Scratch
            ├── 1_GIAO_AN.docx   2_SLIDE.pptx   3_SAN_PHAM.zip
            ├── 4_DE_LUYEN.docx  5_PHIEU_BT.docx
```

- `_build/` và `_assets/` đặt ở **cấp chương**, không đặt trong từng thư mục bài: cả chương dùng chung ảnh,
  nền sân khấu, file dữ liệu; script bài 3 hay phải mở lại sản phẩm bài 2.
- Tên thư mục: **ASCII không dấu**, nối bằng `_`, không ngoặc vuông, không khoảng trắng. `Kham_pha_san_khau_Scratch`,
  không phải `Khám phá sân khấu (Scratch)`.
- Chỉ tạo thư mục khi có nội dung thật.

## 3. Quy ước tên file nguồn trong `_build/`

| Loại | Tên | Ghi chú |
|---|---|---|
| Giáo án | `b<n>_giaoan.json` | `n` = số thứ tự bài trong chương |
| Đề luyện | `b<n>_deluyen.json` | |
| Phiếu bài tập | `b<n>_phieubt.json` | |
| Slide | `b<n>_slide.py` | ghi thẳng `2_SLIDE.pptx` vào thư mục bài |
| Sản phẩm | `b<n>_sanpham.py` | sinh .sb3/.py/.xlsx rồi gói `3_SAN_PHAM.zip` |

**Artifact sinh bằng script/JSON.** Không sửa tay `.docx`, `.pptx`, `.zip` — sửa nguồn trong `_build/` rồi
build lại. Sửa tay là lần build sau mất sạch. Làm lại sau góp ý của thầy ⇒ copy bản cũ vào `_build/v1/` trước.

## 4. Mẫu đoạn đầu script `_build`

Script trong `_build/` cần import thư viện của skill (`howls_pptx`, `scratch_blocks`, `sb3`, `fetch_assets`,
`zip_product`). Thư mục skill nằm ngoài dự án nên script **nhận đường dẫn tuyệt đối tới `skills/tin-lesson-plan/scripts`**
— agent điền lúc soạn, ghi thành một hằng ngay đầu file để thầy đổi được khi chuyển máy:

```python
# -*- coding: utf-8 -*-
"""Build 2_SLIDE.pptx — Scratch 1.1 Bài 1: Khám phá sân khấu Scratch."""
import sys
from pathlib import Path

SKILL = Path("/Users/…/howls-teacher-skills/skills/tin-lesson-plan/scripts")  # sửa khi chuyển máy
sys.path.insert(0, str(SKILL))

from howls_pptx import Deck

BASE = Path(__file__).parent                 # …/<chuong>/_build
OUT  = BASE.parent / "1_Kham_pha_san_khau_Scratch" / "2_SLIDE.pptx"
ASSETS = BASE.parent / "_assets"
```

Một cách duy nhất, không đoán mò: không dò `parents[n]`, không đặt biến môi trường riêng. Script nào gọi
Python con thì dùng `sys.executable`, không gọi `python3` (máy thầy có nhiều bản Python).

## 5. Cấu trúc một chương

- **3–6 bài**, mỗi bài một buổi 90 phút.
- **Bài cuối chương luôn là Project tổng hợp**: HS ghép các kỹ năng đã học thành một sản phẩm trọn vẹn
  (tiết mục biểu diễn, game nhỏ, bảng tính hoàn chỉnh), không dạy kỹ năng mới.
- Mỗi bài đúng **3 kiến thức chính**. Nhiều hơn là tách bài.
- Bài nào cũng nối cầu: buổi trước → buổi này → buổi sau → xa hơn (chương/cấp sau).

## 6. Tên file học sinh nộp

```
B<n>_<TenBai>_<HoTen>.<ext>        B1_MeoDiNgang_NguyenAn.sb3
                                   B3_QuanLyDiem_TranBinh.xlsx
                                   B2_DoanSo_LeChi.py
```

- `<n>` số bài, `<TenBai>` viết liền kiểu CamelCase không dấu, `<HoTen>` không dấu, không khoảng trắng.
- Quy ước này nêu **ngay trong bảng mục tiêu của giáo án** (dòng "Lưu tệp … vào đúng thư mục") và nhắc lại ở
  bước cuối phần III, ở slide BTVN và ở `README.txt` trong `3_SAN_PHAM.zip`. HS học chậm cần thấy nhiều lần.
- Không để HS đặt "project 1", "bai tap", "New Microsoft Excel Worksheet".
