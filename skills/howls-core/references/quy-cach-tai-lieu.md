# Quy cách tài liệu in (.docx)

Mọi tài liệu phát cho học sinh đều đi qua máy in đen trắng của lớp học thêm và được phụ huynh xem – nên quy cách nhất quán quan trọng hơn đẹp: nhìn vào là biết "tài liệu của thầy".

## Bảng form chuẩn (S-1…S-18)

Nguyên tắc: **vỏ thống nhất, ruột theo môn.** Không đụng nội dung sư phạm. Đây là nguồn chuẩn duy nhất cho form tài liệu của cả hai môn Toán và Tin; các skill môn và schema chỉ trỏ tới bảng này.

| # | Yếu tố | Chuẩn v3 | Quyết định |
|---|---|---|---|
| S-1 | Trang & chữ docx | A4, lề Narrow 1,27 cm, Times New Roman 12, giãn 1,25, không nền (giữ) | Q-1 |
| S-2 | Header docx | Tên giáo viên nghiêng xám 10pt căn phải mọi trang (giữ) | Q-1 |
| S-3 | Footer docx | Số trang căn phải (+ `footer_text`) (giữ) | Q-1 |
| S-4 | Tiêu đề | Một dòng đậm căn giữa; dấu phân cách `–`; keyword ngăn bằng `·`; **cấm `—`** trong tiêu đề | Q-6 |
| S-5 | Dòng môn | **Không có.** Engine không in `subject_line`; JSON cũ có khoá này vẫn dựng, khoá bị bỏ qua + cảnh báo stderr | Q-7 |
| S-6 | Dòng kết | Phiếu/giáo án `--- Hết ---`; đề `--------- HẾT ---------`, cả hai môn | (D-9) |
| S-7 | Màu nhấn docx | Navy `1F3A5F` cho tiêu đề mục và nhãn Bài/Câu (giữ) | Q-1 |
| S-8 | Signature slide | Tên GV lấy từ config chỉ ở **cover**; footer slide giữ nguyên = tên bài + `n/N` | Q-10 |
| S-9 | Signature README | `README.txt` trong zip có một dòng tên GV, tự bỏ dấu (ASCII) | Q-5 |
| S-10 | Nguồn cấu hình | Mọi artifact đọc signature từ `load_config()`; bỏ lặp logic `header_text or teacher` | v1 giữ |
| S-11 | Kiểm tự động | Script kiểm docx/pptx/README phủ S-2, S-4, S-6, S-8, S-9, S-12 | v1 giữ + Q-6 |
| S-12 | Font slide | Cấu hình qua config, mặc định **Montserrat**; khối code giữ Courier New | Q-4 |
| S-13 | Dòng họ tên | `Họ và tên … Trường …` **mặc định có** ở mọi tài liệu phát cho HS (phiếu, đề, đề cương, giáo án lý thuyết phát cho HS, cả hai môn). Không có ở file đáp án và giáo án kịch bản GV (Tin). Đặt `student_line: false` vẫn tắt được | Q-11 |
| S-14 | Đầu giáo án | Hai môn cùng dạng 1 dòng `GIÁO ÁN CHUYÊN ĐỀ – <tên>` + `subtitle` tuỳ chọn; không dùng 4 dòng `title_lines` (khoá cũ bị bỏ qua + cảnh báo stderr) | Q-8 |
| S-15 | Đáp án | Hai môn cùng tách file `<tên>_DAP_AN.docx` (mặc định `separate`); bộ Tin thành 7 file | Q-3 |
| S-16 | Tên file Tin | Giữ `1_GIAO_AN.docx`…; thêm `4_DE_LUYEN_DAP_AN.docx`, `5_PHIEU_BT_DAP_AN.docx` | Q-9 |
| S-17 | Brand/Zalo | `brand` và `contact` chỉ in khi `show_brand: true` (giữ); Zalo trên mọi tài liệu qua `footer_text` | Q-2 |
| S-18 | Không thêm nhận diện mới | Không logo, không khẩu hiệu, không khung viền mới | Q-1 |

## Trang và chữ

- Khổ A4, lề Narrow 1,27 cm (config `margin_cm`), font Times New Roman 14 pt (config `font`, `font_size`), giãn dòng 1,25.
- **Không highlight, không màu nền** ô/đoạn – in đen trắng thành mảng xám bẩn. Nhấn mạnh bằng **đậm**, *nghiêng*, màu chữ xanh navy cho tiêu đề, viền bảng mảnh.
- Header căn phải: signature giáo viên (config `header_text`, mặc định = `teacher`). Footer căn phải: số trang; thêm `footer_text` nếu muốn dòng liên hệ. Header và footer cách mép giấy **0,7 cm**.
- Watermark: config `watermark` có giá trị ⇒ chữ xám mờ xoay chéo giữa mọi trang docx; rỗng ⇒ không in. Slide không có watermark.
- Bài phép tính nhiều dòng: viết mỗi phép tính thành một phần tử `parts`, không gộp vào `text`. Từ 3 ý trở lên và ý ngắn ⇒ script tự xếp 2–3 cột, đọc theo hàng; ý dài giữ một cột. File đáp án giữ một cột.
- Tất cả do `scripts/howls_docx.py::base_doc(cfg)` lo – không tự tạo `Document()` trần.

## Khối tiêu đề

Mặc định **một tiêu đề in đậm căn giữa** (`title`, ví dụ `BÀI TOÁN TỔNG – TỈ`), dòng phụ `subtitle` nếu có. Dấu phân cách trong tiêu đề bắt buộc dùng gạch ngắn `–` (en-dash, U+2013), keyword ngăn bằng chấm giữa `·`; **cấm dùng `—`** (em-dash, U+2014) trong tiêu đề (`title`, `subtitle`).

- Signature giáo viên đã có ở header mọi trang. Chỉ khi `show_brand: true` mới in bảng 2 cột brand | tiêu đề.
- **Dòng họ tên (`student_line`):** Mặc định **có** trên mọi tài liệu phát cho học sinh (`worksheet`, `exam`, đề cương, giáo án lý thuyết phát cho HS cả hai môn). Cụ thể, phiếu bài tập và giáo án lý thuyết in `Họ và tên: .................... Trường: ....................`; đề kiểm tra in thêm ô `Điểm: ..........`. Không in trên file đáp án (`_DAP_AN.docx`) và giáo án kịch bản giảng dạy của giáo viên (chủ động đặt `"student_line": false`). Giá trị `student_line: false` hoặc `true` đặt tay trong JSON sẽ ghi đè mặc định.
- **Đề kiểm tra:** Tiêu đề → mã đề (nếu nhiều mã, ví dụ `ĐỀ LẺ (Mã đề 01)`) → thời gian làm bài, đều căn giữa. **Không có dòng môn:** engine không in `subject_line`; khoá này trong JSON cũ bị bỏ qua và cảnh báo qua stderr.
- **Giáo án:** Tiêu đề đầu trang hai môn cùng dạng một dòng `GIÁO ÁN CHUYÊN ĐỀ – <TÊN BÀI>` kèm `subtitle` tuỳ chọn; không dùng 4 dòng `title_lines` (JSON cũ có khoá này vẫn dựng, khoá bị bỏ qua + cảnh báo stderr, chuyển nội dung vào `subtitle` hoặc Mục I).

## Bố cục theo loại

| Loại | Thứ tự các khối |
|---|---|
| Phiếu bài tập (`worksheet`) | Tiêu đề căn giữa (không dòng phụ đề, không mục tóm tắt lý thuyết) → Họ tên/Trường → **A. Trắc nghiệm** → **B. Tự luận** (các Dạng là mục con; khoá section `part`) — phiếu chỉ tự luận thì các Dạng là mục chính → `--- Hết ---`. Đáp án ở **file riêng** `<tên>_DAP_AN.docx` (mặc định); `answers: "inline"` ⇒ *ngắt trang* → **ĐÁP ÁN – HƯỚNG DẪN GIẢI** ở cuối phiếu (hoặc theo `answers_title`) |
| Đề kiểm tra (`exam`) | Tiêu đề (+ mã đề nếu nhiều mã) + thời gian → Họ tên/Điểm → dòng hướng dẫn → Phần I trắc nghiệm, Phần II tự luận → `--------- HẾT ---------`. Đáp án ở **file riêng** `_DAP_AN.docx`: bảng đáp án từng mã, thang điểm, phân bố nội dung, hướng dẫn giải |
| Giáo án chuyên đề (`lesson_plan`) | Tiêu đề `GIÁO ÁN CHUYÊN ĐỀ – <tên>` (+ `subtitle` tuỳ chọn) → (Dòng Họ tên/Trường nếu là bài phát HS; kịch bản GV tắt) → (Mục tiêu trong khung, tuỳ chọn) → **PHẦN I. LÝ THUYẾT VÀ CÁC DẠNG TOÁN** → **PHẦN II. HỆ THỐNG BÀI TẬP** → `--- Hết ---`. Đáp án ở **file riêng** `<tên>_DAP_AN.docx` (mặc định khi có bài tập); `answers: "inline"` ⇒ *ngắt trang* → **PHẦN III. ĐÁP ÁN – HƯỚNG DẪN GIẢI** |

### Mặc định `answers: separate` (nguồn chuẩn duy nhất)

Đáp án mặc định luôn tách thành file riêng `<tên>_DAP_AN.docx` cho cả hai môn Toán và Tin (bộ Tin học sinh ra `4_DE_LUYEN_DAP_AN.docx` và `5_PHIEU_BT_DAP_AN.docx`). Quy cách này giúp in trực tiếp tài liệu đề/phiếu cho học sinh mà không phải cắt tay hoặc lo lộ đáp án. Tuỳ chọn `answers: "inline"` chỉ dùng khi chủ động muốn in đáp án ở cuối cùng một file sau dấu ngắt trang. File đáp án có tiêu đề mặc định là `ĐÁP ÁN – <title>` (hoặc theo `answers_title` khi được khai báo trong JSON). Trong đáp án, bài lấy từ nguồn in `(nguồn: <tài liệu> – Bài N)` từ `source_ref`; bài tự soạn trong tài liệu có trộn mẫu in `(bài bổ sung)`.

### Quy tắc "mỗi dòng một ý" (nguồn chuẩn duy nhất)

Mỗi ý kiến thức lý thuyết, tóm tắt hoặc quy tắc phải được trình bày trọn vẹn trên đúng một dòng hoặc một gạch đầu dòng (`  - ` thụt lề): **mỗi dòng một ý** (một công thức / một câu), không gộp nhiều ý bằng `;` `,`. Trình bày cô đọng, rõ ràng, không viết đoạn văn dài dòng ghép nối nhiều ý với nhau, giúp học sinh dễ đọc, dễ ghi nhớ và tra cứu khi làm bài.

### Dòng kết thúc tài liệu

- Phiếu bài tập và giáo án chuyên đề: `--- Hết ---` (cả hai môn Toán và Tin).
- Đề kiểm tra: `--------- HẾT ---------` (cả hai môn Toán và Tin).
- File đáp án riêng (`_DAP_AN.docx`): không in dòng kết thúc.

## Đánh số và nhãn

- Tự luận: `Bài 1.`, `Bài 2.` … ; trắc nghiệm / đúng-sai: `Câu 1.`, `Câu 2.` … – dấu chấm, in đậm, màu navy.
- Số chạy liên tục qua các phần cùng loại (giáo án: Bài 1–20 xuyên CẤP 1/2/3). Muốn đánh lại từ 1: `numbering: "restart"` ở phần đó.
- Ý nhỏ: `a)`, `b)`, `c)` thụt vào. Trắc nghiệm 4 phương án: phương án ngắn (≤ 14 ký tự **hiển thị** – phân số `{41/4}` chỉ tính 2, không tính 6 – VD số, ký hiệu) xếp **4 trên một dòng** A B C D; phương án dài xếp 2×2 (hàng 1: A B, hàng 2: C D); script tự hoán vị phương án để đáp án đúng rải đều A/B/C/D (`balance_mcq` mặc định bật, kể cả câu mẫu).
- Nhãn mức độ `[NB]` chỉ hiện khi `show_levels: true` (bản giáo viên); bản in cho học sinh tắt.
- Chỗ trống làm bài: `space` mặc định 0 (học sinh làm vào vở); chỉ đặt khi thầy yêu cầu chừa chỗ.

## Ký hiệu trong văn bản

| | Viết |
|---|---|
| Thập phân / hàng nghìn | `3,5` · `12.000` (hoặc `12 000` trong phép tính) |
| Nhân / chia | `×` · `:` (tiểu học, lớp 6); `·` và phân số (lớp 7+) |
| Phân số, hỗn số | `{1/4}` ⇒ phân số **xếp tầng** trong Word (chữ số thẳng, cỡ theo chữ xung quanh); hỗn số viết liền `10{1/4}`; trong `**đậm**` vẫn đúng. `3/4` không ngoặc nhọn giữ nguyên một dòng (tỉ số trong câu). `\{` `\}` để in ngoặc nhọn thật. Trường `check` **không** dùng cú pháp này: viết `10 + 1/4` hoặc `Rational(41,4)` |
| Trừ | dấu `−` (U+2212), không dùng gạch nối `-` |
| Đơn vị | `km/giờ` (tiểu học), `km/h` (THCS); `cm²`, `m³`; `25.000 đồng` |
| Luỹ thừa, căn, góc | `2³`, `x²`, `√2`, `45°`, `∠ABC`, `ΔABC` |
| Tập hợp, so sánh | `∈ ∉ ⊂ ≤ ≥ ≠` |

## Đặt tên file

### Quy tắc tên file ASCII không dấu (nguồn chuẩn duy nhất)

Mọi file sinh ra và tài liệu lưu trữ bắt buộc đặt tên bằng chữ cái tiếng Anh, chữ số, gạch dưới `_` hoặc gạch nối `-`, không dùng ký tự có dấu tiếng Việt, không chứa khoảng trắng hay ký tự đặc biệt, nhằm tránh lỗi mã hoá trên các hệ điều hành, web, git và phần mềm zip.

- **Môn Toán:** `<Loai>_<Chu_de>_<Lop>[_<ngay>].docx` (ví dụ `Phieu_BT_Tong_ti_L4.docx`, `De_KT_15p_Toan6_Bai1-3_DE_01.docx`, `GA_Chuyen_dong_deu_L5.docx`). Đề nhiều mã dùng hậu tố `_DE_01`, `_DE_02`; file đáp án thêm hậu tố `_DAP_AN`.
- **Môn Tin học (bộ 7 file):** `1_GIAO_AN.docx`, `2_SLIDE.pptx`, `3_SAN_PHAM.zip`, `4_DE_LUYEN.docx`, `4_DE_LUYEN_DAP_AN.docx`, `5_PHIEU_BT.docx`, `5_PHIEU_BT_DAP_AN.docx`.
- JSON nguồn để cạnh file docx cùng tên để sửa lại được.

## Kiểm tra sau khi dựng

Script kiểm tra tự động gồm 3 công cụ:
- **Tài liệu .docx (Toán & Tin):** `python scripts/check_docx.py out.docx --json _build/out.json` – fail nếu có highlight/nền màu, thiếu header signature, thiếu số trang, số bài không khớp JSON, thiếu phần đáp án, hoặc chứa ký tự `—` (U+2014) trong khối tiêu đề / các trường `title`/`subtitle`.
- **Slide trình chiếu .pptx (Tin):** `python ../it-lesson-plan/scripts/check_pptx.py out.pptx [--slide-font <font>]` – kiểm tra font theo cấu hình (mặc định Montserrat, code Courier New) và cover slide có tên giáo viên.
- **Gói sản phẩm .zip (Tin):** `python ../it-lesson-plan/scripts/check_zip.py out.zip` – kiểm tra zip phẳng, `README.txt` chuẩn ASCII và có dòng `Giao vien: <tên bỏ dấu>` ở đầu.

Tạo tài liệu chỉ ra .docx, không kèm PDF. Không xuất PDF để verify; luôn nhắc người dùng mở bằng Word thật để soát bố cục: số trang từng phần, phần `page_break_before` bắt đầu trang mới, không có trang trống nửa chừng, ký hiệu ℕ − × hiển thị đúng, tràn lề, font tiếng Việt. `scripts/export_pdf.sh out.docx` (macOS có Microsoft Word) chỉ chạy khi người dùng yêu cầu bản PDF để in.
