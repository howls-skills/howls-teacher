# Quy cách tài liệu in (.docx)

Mọi tài liệu phát cho học sinh đều đi qua máy in đen trắng của lớp học thêm và được phụ huynh xem — nên quy cách nhất quán quan trọng hơn đẹp: nhìn vào là biết "tài liệu của thầy".

## Trang và chữ

- Khổ A4, lề Narrow 1,27 cm (config `margin_cm`), font Times New Roman 12 pt (config `font`, `font_size`), giãn dòng 1,25.
- **Không highlight, không màu nền** ô/đoạn — in đen trắng thành mảng xám bẩn. Nhấn mạnh bằng **đậm**, *nghiêng*, màu chữ xanh navy cho tiêu đề, viền bảng mảnh.
- Header căn phải: signature giáo viên (config `header_text`, mặc định = `teacher`). Footer căn phải: số trang; thêm `footer_text` nếu muốn dòng liên hệ. Header và footer cách mép giấy **0,7 cm**.
- Tất cả do `scripts/howls_docx.py::base_doc(cfg)` lo — không tự tạo `Document()` trần.

## Khối tiêu đề

Mặc định **một tiêu đề in đậm căn giữa** (`title`, ví dụ `BÀI TOÁN TỔNG – TỈ`), dòng phụ `subtitle` nếu có, không gì khác — thầy không muốn tên lớp hay dòng họ tên trên phiếu thường. Signature giáo viên đã có ở header mọi trang. `show_brand: true` mới in bảng 2 cột brand | tiêu đề. Dòng `Họ và tên … Lớp … Điểm …` chỉ có ở `exam` (mặc định) hoặc khi JSON đặt `student_line: true`. Đề kiểm tra: tiêu đề → `Môn: Toán – Lớp X – Mã đề 01` → thời gian, đều căn giữa.

## Bố cục theo loại

| Loại | Thứ tự các khối |
|---|---|
| Phiếu bài tập (`worksheet`) | Tiêu đề căn giữa → **A. KIẾN THỨC CẦN NHỚ** (3–6 ý lớn, ý con thụt lề `  - `, mỗi dòng một ý) → **B. BÀI TẬP** (các phần) → `--- Hết ---`. Đáp án ở **file riêng** `<tên>_DAP_AN.docx` (mặc định); `answers: "inline"` ⇒ *ngắt trang* → **ĐÁP ÁN – HƯỚNG DẪN GIẢI** ở cuối phiếu |
| Đề kiểm tra (`exam`) | Tiêu đề + mã đề + thời gian → Họ tên/Điểm → dòng hướng dẫn → Phần I trắc nghiệm, Phần II tự luận → `--------- HẾT ---------`. Đáp án **file riêng** `_DAP_AN.docx`: bảng đáp án từng mã, thang điểm, phân bố nội dung, hướng dẫn giải |
| Giáo án chuyên đề (`lesson_plan`) | Tiêu đề "GIÁO ÁN CHUYÊN ĐỀ" → (Mục tiêu trong khung, tuỳ chọn) → **PHẦN I. LÝ THUYẾT VÀ CÁC DẠNG TOÁN** → **PHẦN II. HỆ THỐNG BÀI TẬP**. Đáp án ở **file riêng** `<tên>_DAP_AN.docx` (mặc định); `answers: "inline"` ⇒ *ngắt trang* → **PHẦN III. ĐÁP ÁN – HƯỚNG DẪN GIẢI** |

Đáp án mặc định ở file riêng; để `inline` thì luôn nằm sau ngắt trang — để in phần đề cho học sinh mà không phải cắt tay. Trong đáp án, bài lấy từ nguồn in `(nguồn: <tài liệu> – Bài N)` từ `source_ref`; bài tự soạn trong tài liệu có trộn mẫu in `(bài bổ sung)`.

## Đánh số và nhãn

- Tự luận: `Bài 1.`, `Bài 2.` … ; trắc nghiệm / đúng-sai: `Câu 1.`, `Câu 2.` … — dấu chấm, in đậm, màu navy.
- Số chạy liên tục qua các phần cùng loại (giáo án: Bài 1–20 xuyên CẤP 1/2/3). Muốn đánh lại từ 1: `numbering: "restart"` ở phần đó.
- Ý nhỏ: `a)`, `b)`, `c)` thụt vào. Trắc nghiệm 4 phương án: phương án ngắn (≤ 14 ký tự **hiển thị** — phân số `{41/4}` chỉ tính 2, không tính 6 — VD số, ký hiệu) xếp **4 trên một dòng** A B C D; phương án dài xếp 2×2 (hàng 1: A B, hàng 2: C D); script tự hoán vị phương án để đáp án đúng rải đều A/B/C/D (`balance_mcq` mặc định bật, kể cả câu mẫu).
- Nhãn mức độ `[NB]` chỉ hiện khi `show_levels: true` (bản giáo viên); bản in cho học sinh tắt.
- Chỗ trống làm bài: `space` mặc định 0 (học sinh làm vào vở); chỉ đặt khi thầy yêu cầu chừa chỗ.

## Ký hiệu trong văn bản

| | Viết |
|---|---|
| Thập phân / hàng nghìn | `3,5` · `12.000` (hoặc `12 000` trong phép tính) |
| Nhân / chia | `×` · `:` (tiểu học, lớp 6); `·` và phân số (lớp 7+) |
| Phân số, hỗn số | `{1/4}` ⇒ phân số **xếp tầng** trong Word (chữ số thẳng, cỡ theo chữ xung quanh); hỗn số viết liền `10{1/4}`; trong `**đậm**` vẫn đúng. `3/4` không ngoặc nhọn giữ nguyên một dòng (tỉ số trong câu). `\{` `\}` để in ngoặc nhọn thật. Trường `check` **không** dùng cú pháp này — viết `10 + 1/4` hoặc `Rational(41,4)` |
| Trừ | dấu `−` (U+2212), không dùng gạch nối `-` |
| Đơn vị | `km/giờ` (tiểu học), `km/h` (THCS); `cm²`, `m³`; `25.000 đồng` |
| Luỹ thừa, căn, góc | `2³`, `x²`, `√2`, `45°`, `∠ABC`, `ΔABC` |
| Tập hợp, so sánh | `∈ ∉ ⊂ ≤ ≥ ≠` |

## Đặt tên file

`<Loai>_<Chu_de>_<Lop>[_<ngay>].docx`, ASCII không dấu: `Phieu_BT_Tong_ti_L4.docx`, `De_KT_15p_Toan6_Bai1-3_DE_01.docx`, `GA_Chuyen_dong_deu_L5.docx`. Đề nhiều mã: hậu tố `_DE_01`, `_DE_02`, đáp án `_DAP_AN`. JSON nguồn để cạnh file docx cùng tên để sửa lại được.

## Kiểm tra sau khi dựng

`python scripts/check_docx.py out.docx --json out.json` — fail nếu có highlight/nền màu, thiếu header signature, thiếu số trang, số bài không khớp JSON, thiếu phần đáp án. Không xuất PDF để verify; luôn nhắc người dùng mở bằng Word thật để soát bố cục: số trang từng phần, phần `page_break_before` bắt đầu trang mới, không có trang trống nửa chừng, ký hiệu ℕ − × hiển thị đúng, tràn lề, font tiếng Việt. `scripts/export_pdf.sh out.docx` (macOS có Microsoft Word) chỉ chạy khi người dùng yêu cầu bản PDF để in.
