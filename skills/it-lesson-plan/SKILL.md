---
name: it-lesson-plan
description: 'Soạn trọn bộ 7 file tài liệu cho một buổi dạy Tin học 90 phút ở trung tâm (~10 học sinh): 1_GIAO_AN.docx (mục tiêu · tiến trình 90 phút · demo từng bước), 2_SLIDE.pptx (6–9 slide cô đọng, elegant minimal), 3_SAN_PHAM.zip (đáp án mẫu + template trống + README), 4_DE_LUYEN.docx (16 câu trắc nghiệm + 3 bài thực hành), 4_DE_LUYEN_DAP_AN.docx, 5_PHIEU_BT.docx (10 bài dễ → khó) và 5_PHIEU_BT_DAP_AN.docx. Dùng skill này khi người dùng nói "giáo án tin học", "soạn bài Scratch", "soạn bài Python", "soạn bài Excel", "soạn bài PowerPoint", "soạn bài Word", "bài dạy lập trình", "slide bài giảng tin", "đề luyện tin học", "phiếu bài tập tin", "file .sb3 mẫu", "template cho học sinh", "bộ 5 tài liệu", "bộ 7 file tài liệu", "bộ tài liệu tin học", "project cuối chương", hoặc cần tài liệu cho một buổi học tin học ở trung tâm. Không dùng cho môn Toán (math-lesson-plan / math-worksheet).'
---

# it-lesson-plan — bộ tài liệu một buổi Tin học (7 file)

Đọc `../howls-core/SKILL.md` trước (quy trình 6 bước có approval, signature, schema, verify; bảng form chuẩn S-1…S-18 tại `../howls-core/references/quy-cach-tai-lieu.md`). Skill này thêm:
khung riêng của môn Tin, engine dựng slide và sản phẩm, và chuẩn **bộ 7 file tài liệu** cho mỗi buổi học. Chi tiết: `references/khung-bo-5.md`.

## Bộ tài liệu (7 file)

| File | Dựng bằng | Khung |
|---|---|---|
| `1_GIAO_AN.docx` | `b<n>_giaoan.json` → `../howls-core/scripts/build_docx.py` | `references/khung-giao-an-v2.md` |
| `2_SLIDE.pptx` | script `b<n>_slide.py`, import `scripts/howls_pptx.py` (class `Deck`), `scripts/scratch_blocks.py` (vẽ khối Scratch) | `references/phong-cach-slide.md` |
| `3_SAN_PHAM.zip` | script `b<n>_sanpham.py`, import `scripts/sb3.py`, `scripts/fetch_assets.py`, `scripts/zip_product.py` (`pack(tgt_dir, files, readme)`) | `references/san-pham-zip.md` |
| `4_DE_LUYEN.docx` | `b<n>_deluyen.json` → `build_docx.py` | `references/khung-de-phieu.md` |
| `4_DE_LUYEN_DAP_AN.docx` | sinh kèm khi dựng đề luyện (`answers: separate` mặc định) | `references/khung-de-phieu.md` |
| `5_PHIEU_BT.docx` | `b<n>_phieubt.json` → `build_docx.py` | `references/khung-de-phieu.md` |
| `5_PHIEU_BT_DAP_AN.docx` | sinh kèm khi dựng phiếu bài tập (`answers: separate` mặc định) | `references/khung-de-phieu.md` |

Đề luyện (`4_`) và phiếu bài tập (`5_`) mặc định tách file đáp án (`answers: "separate"`), sinh ra `4_DE_LUYEN_DAP_AN.docx` và `5_PHIEU_BT_DAP_AN.docx` theo chuẩn thống nhất của package (`../howls-core/references/quy-cach-tai-lieu.md §Mặc định answers: separate`). File đề và phiếu phát cho học sinh không chứa đáp án.

## Quy trình

1. **Explore.** Chốt chủ đề / cấp / chương / số bài. Khung chương trình **không nằm trong skill** — đọc
   `0_Design/<chu_de>/<cap>.<chuong>_<Ten>.md` và `0_Design/KHUNG_TONG.md` của dự án để lấy: Sản phẩm buổi ·
   Kỹ năng · Kiến thức trọng tâm · SGK. Đọc thêm design của **bài trước và bài sau** để viết box
   NỐI CẦU, và bài SGK tham chiếu bằng `../howls-core/scripts/extract_text.py`. Chọn màu accent theo phần mềm
   (`accent_for()` / dict `ACCENT` trong `scripts/howls_pptx.py`). Không có file design ⇒ hỏi thầy đúng một câu
   "Ba kiến thức chính của buổi này là gì?" rồi đề xuất sản phẩm buổi.
2. **Draft.** Trong `<chuong>/_build/`: 3 file JSON `b<n>_giaoan.json`, `b<n>_deluyen.json`, `b<n>_phieubt.json`
   và 2 script `b<n>_slide.py`, `b<n>_sanpham.py`. Soạn theo thứ tự giáo án → sản phẩm → slide → đề → phiếu:
   sản phẩm mẫu chốt được thì đề và phiếu mới bám đúng thao tác thật.
3. **Check.** Chạy `b<n>_sanpham.py` — script tự `assert` (file mở lại được, đủ khối/sheet/hàm). Đếm: đề luyện
   đúng **16 câu** trắc nghiệm + 3 bài thực hành, phiếu đúng **10 bài**. Đối chiếu chéo: **mọi khối lệnh, hàm,
   menu xuất hiện ở đề và phiếu đều đã dạy ở phần III giáo án** — chưa dạy thì bỏ câu hoặc thêm bước demo. Rà
   `references/rubric-tu-cham-tin.csv`.
4. **Approval.** Trình trong chat, chờ OK: tên bài · sản phẩm buổi · 3 kiến thức chính (mỗi cái 1 ví dụ tối giản) ·
   danh sách slide · timeline rút gọn (KIẾN THỨC → DEMO → THỰC HÀNH → TỔNG KẾT) · bảng 16 câu trắc nghiệm (số · nội dung ngắn · đáp án) · danh sách 10 bài phiếu.
   Chưa duyệt mà vẫn dựng file (thầy bảo "làm luôn") ⇒ ghi rõ trong báo cáo.
5. **Artifact.** `BAI=<đường dẫn thư mục bài>`, `B=<chuong>/_build`:
   ```bash
   python ../howls-core/scripts/build_docx.py $B/b1_giaoan.json  $BAI/1_GIAO_AN.docx
   python ../howls-core/scripts/build_docx.py $B/b1_deluyen.json $BAI/4_DE_LUYEN.docx   # tự sinh kèm 4_DE_LUYEN_DAP_AN.docx
   python ../howls-core/scripts/build_docx.py $B/b1_phieubt.json $BAI/5_PHIEU_BT.docx   # tự sinh kèm 5_PHIEU_BT_DAP_AN.docx
   python $B/b1_slide.py          # → $BAI/2_SLIDE.pptx
   python $B/b1_sanpham.py        # → $BAI/3_SAN_PHAM.zip
   ```
6. **Verify.** Gọi các script kiểm tra tự động:
   - `python ../howls-core/scripts/check_docx.py` cho cả 5 file docx (`1_GIAO_AN.docx`, `4_DE_LUYEN.docx`,
     `4_DE_LUYEN_DAP_AN.docx`, `5_PHIEU_BT.docx`, `5_PHIEU_BT_DAP_AN.docx` kèm cờ `--json` tương ứng).
   - `python scripts/check_pptx.py $BAI/2_SLIDE.pptx` (6–9 slide, 16:9, font theo config `slide_font` mặc định Montserrat, footer `n/<tổng thực>`, cover slide có tên GV).
   - `python scripts/check_zip.py $BAI/3_SAN_PHAM.zip` (kiểm tra zip phẳng, `README.txt` chuẩn ASCII và có dòng `Giao vien: <tên bỏ dấu>`).
   - Không xuất PDF để verify (quy tắc: xem `../howls-core/references/quy-cach-tai-lieu.md §Kiểm tra sau khi dựng`). Báo cáo xong luôn nhắc thầy **mở Word / PowerPoint / Scratch / Excel thật** để soát `1_GIAO_AN.docx` **3–4 trang**, bảng không tràn lề, không trang trống nửa chừng, thẩm mỹ và font tiếng Việt — script không thay được mắt người.

## Thư mục đầu ra

```
<chu_de>/<cap>/<chuong>/
├── _build/      b1_giaoan.json b1_deluyen.json b1_phieubt.json b1_slide.py b1_sanpham.py
├── _assets/     ảnh, âm thanh, dữ liệu dùng chung cả chương
└── <stt>_<Ten_bai>/
    1_GIAO_AN.docx · 2_SLIDE.pptx · 3_SAN_PHAM.zip
    4_DE_LUYEN.docx · 4_DE_LUYEN_DAP_AN.docx
    5_PHIEU_BT.docx · 5_PHIEU_BT_DAP_AN.docx
```

Artifact sinh bằng script/JSON — sửa nguồn trong `_build/` rồi build lại, **không sửa tay** .docx/.pptx/.zip.

## Nguyên tắc dạy học

- **Slide cô đọng + demo trực tiếp**: slide là thẻ kiến thức — mỗi khái niệm một slide, định nghĩa/cú pháp + 1 ví
  dụ tối giản, chiếu nhanh ~10–15'. Phần lớn thời gian còn lại GV demo trực tiếp trên phần mềm (bước thao tác chi
  tiết ở mục III giáo án), rồi HS thực hành ≥ 25'. Không hook/khởi động, không ẩn dụ đời sống, không kể chuyện.
- **Nối cầu**: mỗi bài nối buổi trước → buổi này → buổi sau → xa hơn; viết thành box trong phần I.
- **Đúng 3 kiến thức chính mỗi bài**; nhiều hơn là tách bài. **Bài cuối chương luôn là Project** tổng hợp,
  không dạy kỹ năng mới.
- **Tên file HS nộp** `B<n>_<TenBai>_<HoTen>.<ext>` nêu ngay trong bảng mục tiêu, nhắc lại ở đề bài thực hành,
  slide cover / DEMO và README trong zip.

## Ghi chú kỹ thuật

- Script của skill cần **Python ≥ 3.10** (`python-docx`, `python-pptx`, `openpyxl`). Trên macOS `/usr/bin/python3`
  thường là 3.9 — dùng bản Python có đủ thư viện, kiểm tra trước bằng `python -V`.
- Script `_build` gọi Python con (ví dụ chạy thử file `.py` sản phẩm) thì dùng `sys.executable`, không gọi
  `python3` cố định.
- Đoạn đầu chuẩn của script `_build` (cách `sys.path.insert` tới `scripts/` của skill): `references/khung-bo-5.md` §4.

## Tài liệu tham chiếu

| File | Đọc khi |
|---|---|
| `references/khung-bo-5.md` | Bắt đầu một bài mới — chuẩn 7 file, cây thư mục, quy ước tên, mẫu đầu script |
| `references/khung-giao-an-v2.md` | Soạn `b<n>_giaoan.json` — khung I/II/III, ánh xạ JSON, checklist |
| `references/khung-de-phieu.md` | Soạn `b<n>_deluyen.json` và `b<n>_phieubt.json` |
| `references/phong-cach-slide.md` | Viết `b<n>_slide.py` — 6–9 slide cô đọng, màu accent theo phần mềm |
| `references/san-pham-zip.md` | Viết `b<n>_sanpham.py` — đáp án mẫu, template trống, README |
| `references/scratch-assets.md` | Bài Scratch — md5ext nhân vật/nền/âm thanh hay dùng, tải bằng `fetch_assets.py`, giấy phép |
| `references/rubric-tu-cham-tin.csv` | Bước 3, trước khi trình duyệt |
| `assets/samples/giao_an_scratch.json` | JSON giáo án đầy đủ (Scratch 1.1 Bài 1) |
| `assets/samples/de_luyen_scratch.json` · `phieu_bt_scratch.json` | JSON đề luyện và phiếu đầy đủ |
| `assets/samples/b1_slide_mau.py` · `b1_sanpham_mau.py` | Script slide và sản phẩm chạy được, copy về sửa |

## Việc liên quan

- Đổi tên giáo viên / Zalo / chân trang in trên tài liệu → `../howls-signature`.
- Giáo án và phiếu bài tập môn Toán → `../math-lesson-plan`.
