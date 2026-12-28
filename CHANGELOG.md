# Changelog

Format theo [Keep a Changelog](https://keepachangelog.com), version theo [Semantic Versioning](https://semver.org).

## [6.0.1] - 2026-12-28

### Fixed

- `export_pdf.sh` không còn làm Word bật hộp thoại "Grant File Access" khi xuất PDF. Script chép `.docx` vào thư mục riêng của Word (`~/Library/Containers/com.microsoft.Word/Data/howls-tmp/`), mở bản sao rồi xoá bản sao sau khi xuất xong.

## [6.0.0] - 2026-12-21

### Changed

- **Skill `latex-export` đổi tên thành `math-latex`** và đổi vai trò: từ "xuất tài liệu có sẵn" thành skill soạn phiếu bài tập và đề kiểm tra với đầu ra LaTeX. Khi thầy muốn LaTeX, tài liệu được soạn theo đúng quy trình của `math-worksheet` (explore → JSON → check-json → duyệt), sau đó dựng `.tex` và PDF thay cho `.docx`.
- `math-latex` vẫn chuyển được phiếu hoặc đề đã soạn (JSON trong `_build/`) sang `.tex` mà không soạn lại nội dung.
- `howls-core` và `math-worksheet` chỉ sang `math-latex` ở bước dựng file khi thầy muốn đầu ra LaTeX. Đầu ra mặc định vẫn là `.docx`.
- Cài bằng `npx skills ... -s` cần đổi tên skill trong lệnh từ `latex-export` sang `math-latex`.

## [5.1.0] - 2026-12-20

### Added

- Skill `latex-export`: xuất phiếu bài tập và đề kiểm tra ra file `.tex` và PDF biên dịch bằng XeLaTeX. Skill chỉ chạy khi thầy yêu cầu rõ, sản phẩm mặc định vẫn là `.docx`.
- `build_tex.py` dựng file `.tex` từ chính JSON trong `_build/` nên số bài, đáp án và thứ tự phương án A/B/C/D trùng bản `.docx`. Đáp án tách file `_DAP_AN.tex`, đề nhiều mã ra mỗi mã một file.
- `compile_tex.py` biên dịch bằng `latexmk` vào thư mục build riêng, báo lỗi đầu tiên kèm vị trí bài trong JSON và coi ký tự thiếu trong font là lỗi. Tuỳ chọn `--preview` xuất ảnh PNG từng trang để soát.
- `tests/run_tests.sh` dựng và biên dịch các sample bằng LaTeX, kèm test âm. Bước này tự bỏ qua khi máy không có `latexmk`.

### Changed

- `howls-core`: bước kiểm file chỉ sang `latex-export` khi thầy cần bản LaTeX.

## [5.0.2] - 2026-12-16

### Removed

- `docs/HANDOFF.md`: ghi chú bàn giao nội bộ đã cũ, chứa đường dẫn máy cá nhân. Chữ ký giáo viên vẫn nằm trong file cấu hình `howls.config.json` của từng người như trước.

## [5.0.1] - 2026-11-13

### Changed

- Link cài đặt và link repo trỏ về GitHub (`github.com/howls-skills`, nguồn chuẩn); scm là bản dự phòng.
- `math-lesson-plan`: rút gọn `description` xuống ≤ 1024 ký tự, giữ nguyên câu kích hoạt và phần `Không dùng`.

## [5.0.0] - 2026-11-04

### Added
- Config `watermark`: chữ chìm xám xoay chéo giữa mọi trang docx, rỗng thì không in; `check_docx.py` kiểm khi có cấu hình. Slide không có watermark.
- Bài phép tính nhiều dòng: `parts` từ 3 ý và ý ngắn tự xếp 2–3 cột, đọc theo hàng; ý dài giữ một cột, file đáp án giữ một cột.

### Changed
- **Cỡ chữ mặc định 14** (trước đây 12). Cỡ heading tính theo cỡ thân bài; ngưỡng xếp 4 phương án trắc nghiệm một dòng co theo cỡ chữ.
- **Dòng thông tin học sinh in `Trường` thay cho `Lớp`**: `Họ và tên … Trường …`, đề kiểm tra thêm `Điểm`.
- Giáo án lý thuyết mục tiêu 3–5 trang (trước đây 2–4) vì cỡ chữ lớn hơn.

## [4.1.0] - 2026-10-18

### Added
- `howls_docx.py`: hệ phương trình viết nhiều dòng `⎧ … ⎨ … ⎩ …` dựng thành ngoặc nhọn công thức Word (OMML), độ rộng phương án trắc nghiệm tính theo hàng dài nhất; test `tests/qa/test_he_phuong_trinh.py`.

### Changed
- `it-lesson-plan`: chuẩn slide Tin học mới — **slide = thẻ kiến thức cô đọng, GV demo trực tiếp trên phần mềm**. Slide 6–9 trang: Cover · KIẾN THỨC 1..N (mỗi khái niệm một slide, định nghĩa/cú pháp + 1 ví dụ tối giản) · 1 slide DEMO (3–4 bước) · LỖI HAY GẶP (≤3) · BTVN · TỔNG KẾT (≤3 ý + buổi sau); footer `n/<tổng thực>`; ≤45 từ văn xuôi mỗi slide. Bỏ slide Hook/Khởi động, ẩn dụ đời sống, chuỗi DEMO BƯỚC 1/4…4/4, slide "Đề bài thực hành" (`phong-cach-slide.md`, `SKILL.md`, `khung-bo-5.md`).
- Giáo án Tin: tiến trình KIẾN THỨC (10–15') → DEMO trực tiếp → THỰC HÀNH (≥25') → TỔNG KẾT, cộng 90'; bỏ HOOK/UNPLUGGED/ẩn dụ, mục III giữ đủ bước thao tác (`khung-giao-an-v2.md`, sample `giao_an_scratch.json`).
- Rubric TH2, TH4, TH5, TH13 viết lại theo chuẩn mới; `san-pham-zip.md`: đáp án mẫu chạy ở phần DEMO thay cho HOOK.
- `check_pptx.py`: bỏ mặc định cứng 12 slide — không truyền `--slides` thì yêu cầu 6–9 slide; `--slides N` vẫn kiểm đúng N.
- Sample `b1_slide_mau.py` rút về khung 8 slide mới.
- Toán (`howls-core`, `math-worksheet`, `math-lesson-plan`): file JSON nguồn luôn lưu trong `_build/` cạnh docx (trước đây để cạnh docx); tạo tài liệu chỉ ra .docx, không xuất PDF — `export_pdf.sh` chỉ chạy khi thầy yêu cầu rõ bản PDF; bản `_v2` không còn tạo `.pdf`.

## [4.0.0] - 2026-10-02

### Added
- `build_docx.py`: khoá section `part` — phiếu có cả trắc nghiệm và tự luận in mục **A. Trắc nghiệm** / **B. Tự luận**, các Dạng thành mục con (cả đề lẫn file đáp án); JSON không có `part` dựng y như cũ.
- Giáo án chế độ A: khối **Gợi ý phiếu bài tập** (Trên lớp / Bài tập về nhà / khá, giỏi) cuối mỗi Dạng và mục tổng hợp "Gợi ý sử dụng phiếu bài tập", mỗi Câu/Bài đúng một lần (`khung-giao-an.md` §1.5).
- `math-worksheet`: quy trình **chỉnh sửa phiếu đã có** — tạo bản `_v2`, giữ nguyên file cũ, giữ mọi bài cũ, soát lại phân loại rồi chỉ thêm bài.

### Changed
- Phiếu bài tập: **70–80% bài cơ bản** (cùng độ khó bài tập SGK, phân loại bằng đối chiếu bài SGK cụ thể, không suy từ nhãn mức độ) thay cho mặc định 4 NB – 3 TH – 2 VD – 1 VDC (`nguyen-tac-ra-de.md` §5.1, rubric K2).
- Trong mỗi Dạng và phần trắc nghiệm xếp dễ → khó: bài cơ bản trước bài nâng cao, NB → TH → VD → VDC; bài bổ sung chèn đúng vị trí (§5.2).
- Phiếu bài tập Toán không còn mục tóm tắt lý thuyết (`notes`), dòng phụ đề (`subtitle`) và `problems_title`; sample `worksheet.json` theo bố cục mới.
- Bài bổ sung không được trùng bài đã có trong phiếu và ví dụ mẫu trong giáo án (§1).

### Fixed
- Tiêu đề section/part in `\*` thành `*` (trước đây lộ dấu gạch chéo, vd "Điền chữ số vào dấu \*").

## [3.0.1] - 2026-09-24

### Changed

- Chuyển sang repo riêng `howls-skills/howls-teacher` (giữ lịch sử, tag đổi thành `vX.Y.Z`). README cập nhật lệnh clone/cài; `install.sh --plugin` đăng ký marketplace remote `howls-skills/howls-skills` thay vì thư mục cha.
- `tests/lint.sh` chỉ còn kiểm version `package.json` = `plugin.json` (entry marketplace nằm ở repo khác); test AC-6.2 trỏ commit đã viết lại lịch sử.

## [3.0.0] - 2026-09-21

Đồng nhất form tài liệu giữa **Toán và Tin** và đưa chữ ký giáo viên lên mọi định dạng (docx, slide, zip).
Đây là bản **major**: tài liệu dựng lại từ JSON cũ sẽ khác bản 2.x ở những chỗ liệt kê trong mục Migration.

### Added
- **Bảng form chuẩn S-1…S-18** trong `skills/howls-core/references/quy-cach-tai-lieu.md` — nơi duy nhất định nghĩa "tài liệu của thầy trông thế nào"; các skill môn Toán và Tin chỉ trỏ tới.
- **Chữ ký trên slide và gói sản phẩm**: cover slide lấy tên giáo viên từ config; `README.txt` trong `3_SAN_PHAM.zip` tự có dòng `Giao vien: <tên bỏ dấu>` (đ/Đ → d/D, giữ README thuần ASCII). Đổi tên một lần bằng `howls-signature` là cả docx, slide và zip cùng đổi.
- **Khoá cấu hình `slide_font`** (mặc định `Montserrat`) cho slide Tin học; khối code vẫn dùng Courier New. Đổi bằng chat: "đổi font slide sang …".
- **`check_zip.py`** — kiểm `3_SAN_PHAM.zip`: zip phẳng, `README.txt` thuần ASCII và có dòng tên giáo viên.
- `check_pptx.py` thêm cờ `--slide-font <font>` để kiểm slide dựng bằng font khác mà không phải đổi config (ví dụ slide bản 2.x dùng Calibri).
- `check_docx.py` báo lỗi khi khối tiêu đề (hoặc `title`/`subtitle` trong JSON) chứa gạch dài `—`.
- **Dòng kết mặc định**: phiếu bài tập và giáo án tự có `--- Hết ---` như đề kiểm tra đã có; đặt `"footer_note": ""` để tắt.
- `answers_title` nay đổi được cả tiêu đề của **file đáp án riêng** `_DAP_AN.docx`, không chỉ đáp án in chung file.
- Bộ kiểm của package: `tests/run_tests.sh` (dựng lại toàn bộ sample, kiểm bằng chính script kiểm, kèm test âm) và `tests/lint.sh` (cú pháp, JSON, bất biến tài liệu, version đồng bộ). Cả hai tự dò Python có `python-docx`/`python-pptx`, ghi đè bằng `HOWLS_PY`.
- Bộ nghiệm thu `tests/qa/` — `runner.py` chạy toàn bộ 51 tiêu chí nghiệm thu của bản 3.0.0, kèm `check_visual_inspection.py` soi trực tiếp tài liệu dựng ra (tiêu đề giáo án, bộ Tin 7 file, dòng môn, font slide, README zip, đổi tên giáo viên).

### Changed
- **Dòng "Họ và tên … Lớp …" nay mặc định CÓ** trên mọi tài liệu phát cho học sinh — phiếu bài tập, đề kiểm tra, đề cương, giáo án lý thuyết, cả hai môn. File đáp án không bao giờ có dòng này.
- **Bộ tài liệu Tin học: 5 → 7 file.** Đề luyện và phiếu bài tập tách đáp án ra file riêng như môn Toán: thêm `4_DE_LUYEN_DAP_AN.docx` và `5_PHIEU_BT_DAP_AN.docx`. In đề cho học sinh không phải cắt tay.
- **Đầu giáo án hai môn cùng một dạng**: một dòng `GIÁO ÁN CHUYÊN ĐỀ – <TÊN BÀI>` + `subtitle` tuỳ chọn. Giáo án Tin không còn khối 4 dòng riêng.
- **Font slide đọc từ config** thay vì gán cứng Calibri; mặc định Montserrat. Máy chiếu chưa cài font thì PowerPoint tự thay (không nhúng font) — đổi `slide_font` sang font có sẵn nếu cần.
- **Dấu trong tiêu đề**: dùng `–` (gạch ngắn) và `·` (ngăn từ khoá); `—` (gạch dài) bị cấm trong tiêu đề và bị script kiểm báo lỗi. Dấu trừ trong nội dung toán vẫn là `−`.
- Tên giáo viên chỉ còn **một nguồn** (`scripts/config.py`); docx, slide, zip và các script kiểm đều đọc qua đó. `header_text` khác `teacher` thì mọi định dạng cùng dùng `header_text`.
- Ba script kiểm (`check_docx.py`, `check_pptx.py`, `check_zip.py`) in cùng một định dạng `OK` / `FAIL` / `SKIP` và cùng dòng `KẾT QUẢ: …`; trước đây slide in `LỖI`.
- Chưa cấu hình tên giáo viên: docx, slide và zip vẫn dựng được, mỗi lệnh in đúng một cảnh báo, không chèn chuỗi rỗng hay dấu `·` thừa.
- `install.sh` dựng thử thêm tài liệu Tin mẫu trong bước smoke và nhận `HOWLS_PY` để chạy bằng bản Python chỉ định.
- Tài liệu: mỗi quy tắc dùng chung giờ chỉ định nghĩa một chỗ (mặc định `answers: separate`, quy tắc "mỗi dòng một ý", quy tắc tên file ASCII, "không xuất PDF để verify"); nơi khác trỏ tới.

### Removed
- **Dòng môn dưới tiêu đề đề kiểm tra** (`Môn: Toán – Lớp 6`, `Tin học · Scratch 1.1 …`) — engine không in nữa; khoá `subject_line` trong JSON cũ bị bỏ qua kèm cảnh báo.
- **Khoá `title_lines`** của giáo án — bị bỏ qua kèm cảnh báo; nội dung chuyển sang `subtitle` và Mục I.
- Ngoại lệ "đáp án in chung file" của môn Tin. `answers: "inline"` vẫn dùng được khi thầy chủ động chọn.

### Migration — dựng lại tài liệu cũ sẽ khác chỗ nào

JSON của bản 2.x vẫn dựng được, **không lỗi, không phải sửa trước**. Bảy thay đổi thấy được:

1. **Bộ Tin từ 5 thành 7 file.** Bỏ `"answers": "inline"` khỏi JSON đề luyện và phiếu ⇒ tự sinh thêm `4_DE_LUYEN_DAP_AN.docx` và `5_PHIEU_BT_DAP_AN.docx`; file đề và phiếu không còn phần đáp án ở cuối.
2. **Font slide mặc định Montserrat.** Slide dựng lại đổi font; muốn giữ Calibri thì đặt `slide_font: "Calibri"`. Kiểm slide cũ bằng `check_pptx.py --slide-font Calibri`.
3. **`student_line` mặc định `true`.** Phiếu và giáo án lý thuyết nay có dòng họ tên. Giáo án Tin là kịch bản của thầy ⇒ **phải đặt `"student_line": false`** trong JSON giáo án; tài liệu nào không muốn dòng này cũng đặt như vậy.
4. **Không còn dòng môn.** Bỏ `subject_line` khỏi JSON; để lại thì bị bỏ qua và in cảnh báo `[build] Bỏ qua khoá 'subject_line'`.
5. **Đầu giáo án một dòng.** Bỏ `title_lines`; đưa tên bài vào `title` — **không** kèm tiền tố `GIÁO ÁN CHUYÊN ĐỀ` vì engine tự thêm — mã chuyên đề/số bài vào `subtitle`, thời lượng · sĩ số · SGK và từ khoá vào Mục I.
6. **Cấm `—` trong tiêu đề.** Đổi `—` trong `title`/`subtitle` thành `–` hoặc `·`; để nguyên thì `check_docx.py` báo `FAIL`.
7. **`README.txt` trong zip có thêm dòng tên giáo viên** ở đầu file, do `zip_product.pack()` tự chèn; script bài không cần gõ tay.

Ngoài ra: phiếu và giáo án dựng lại sẽ có thêm dòng `--- Hết ---` (đặt `"footer_note": ""` nếu không muốn), và file `_DAP_AN.docx` nay nhận `answers_title` nếu JSON có đặt.

## [2.0.0] - 2026-09-21

### Changed
- **BREAKING**: skill `tin-lesson-plan` đổi tên thành `it-lesson-plan` (thư mục `skills/it-lesson-plan/`, `name:` trong SKILL.md, entry marketplace). Ai đã cài bản cũ: xoá thư mục `tin-lesson-plan` rồi cài lại; lệnh `npx skills add … -s` dùng tên mới `it-lesson-plan`. Nội dung, script, schema JSON không đổi.

## [1.4.1] - 2026-09-21

### Changed
- Bước verify của `howls-core`, `math-lesson-plan`, `tin-lesson-plan` không còn xuất PDF: chỉ chạy `check_docx.py` / `check_pptx.py` rồi nhắc thầy mở Word thật soát số trang, ngắt trang, trang trống. `scripts/export_pdf.sh` vẫn còn, chỉ dùng khi thầy yêu cầu bản PDF để in.

## [1.4.0] - 2026-09-21

### Added
- **Phân số xếp tầng trong mọi text JSON**: viết `{1/4}` ⇒ Word in phân số có gạch ngang (OMML), chữ số thẳng, cỡ và màu theo chữ xung quanh; hỗn số viết liền `10{1/4}`; trong `**đậm**` vẫn đậm. `3/4` không ngoặc nhọn giữ nguyên một dòng như cũ, `\{` `\}` in ngoặc nhọn thật. Tử/mẫu không được chứa `{`, `}` hay dấu `/` thứ hai (không lồng phân số). Trường `check` không đổi — vẫn viết `10 + 1/4`.
- `howls_docx.py`: bố cục phương án trắc nghiệm đo theo **độ rộng hiển thị** (`text_width`) nên 4 phương án phân số `{41/4}` vẫn xếp một dòng thay vì bị đẩy thành 2×2.
- Skill mới **`tin-lesson-plan`** — soạn trọn bộ 5 tài liệu cho một buổi dạy Tin học 90 phút (Scratch, Python, Excel, PowerPoint, Word…): `1_GIAO_AN.docx` (Mục tiêu + Nối cầu · Tiến trình 90 phút · Demo từng bước), `2_SLIDE.pptx` (12 slide 16:9), `3_SAN_PHAM.zip` (đáp án mẫu + template trống + README), `4_DE_LUYEN.docx` (16 trắc nghiệm + 3 bài thực hành), `5_PHIEU_BT.docx` (10 bài dễ → khó). Khung chương trình đọc từ `0_Design/` của dự án; có rubric tự chấm riêng cho Tin học.
- Thư viện đi kèm skill: `howls_pptx.py` (dựng slide, tên giáo viên lấy từ signature), `scratch_blocks.py` (vẽ khối lệnh Scratch trên slide), `sb3.py` (sinh file `.sb3` không cần mở Scratch), `fetch_assets.py`, `zip_product.py`, `check_pptx.py`.
- `build_docx.py`: khoá `theory[].code` in khối code font đơn cách, giữ nguyên thụt lề, không tô nền; khoá `title_lines` thay khối tiêu đề mặc định của giáo án; khoá `answers_title` đổi tiêu đề phần đáp án cuối phiếu (VD "GỢI Ý CHẤM").
- Phụ thuộc mới: `python-pptx`, `openpyxl` (`install.sh` tự cài và dựng thử giáo án Tin học mẫu).

### Changed
- `build_docx.py`: giáo án đặt `"part1_title": ""` thì không in heading "PHẦN I…" (giáo án tự chia mục I/II/III trong `theory[]`). Giáo án Toán hiện có không đổi.

### Fixed
- `build_docx.py`: đề kiểm tra chỉ có một mã và không đặt `exam_code` (đầu đề không in mã) thì bảng đáp án cũng không còn ghi "Mã đề 01".
- `check_docx.py`: tìm phần đáp án cuối tài liệu theo `answers_title` của JSON, không báo thiếu đáp án khi phiếu đổi tiêu đề phần này.
- `check_docx.py`: đọc cả chữ trong công thức (`m:t`) và trả phân số về dạng `{tử/mẫu}` trước khi đếm bài / so khớp text; trước đây tử và mẫu bị thẻ XML tách thành hai từ rời.

## [1.3.0] - 2026-09-21

### Changed
- **Thứ tự ưu tiên nguồn bài tập** (giáo án, phiếu, trắc nghiệm, tự luận): bài trong tài liệu thầy đưa (giữ nguyên văn) → bài SGK nhưng **thay số liệu**, giữ dạng + cách hỏi + ngữ cảnh (`source: "moi"`, `source_ref` có hậu tố `(đã thay số)`) → tự soạn. Trước đây bài SGK được chép nguyên văn cùng bậc với tài liệu tham khảo. Thầy nói rõ "giữ nguyên bài SGK" thì vẫn giữ nguyên.
- **Đáp án mặc định ở file riêng** `<tên>_DAP_AN.docx` cho phiếu bài tập và giáo án (cả chế độ A lẫn chế độ B — giáo án đầy đủ chỉ còn Phần I + II); trước đây chỉ đề kiểm tra tách file. `answers_default` mặc định đổi từ `inline` sang `separate`. Muốn như cũ: nói "đáp án chung file", đặt `"answers": "inline"` trong JSON hoặc `answers_default: "inline"` trong `howls.config.json`.
- `build_docx.py`: tài liệu không có bài nào (giáo án chỉ lý thuyết) không sinh file đáp án rỗng.

### Fixed
- `check_docx.py` đọc `answers_default` trong config giống `build_docx.py`; trước đây config `separate` vẫn bị đòi phần ĐÁP ÁN ở cuối file.

## [1.2.1] - 2026-09-09

### Added
- `build_docx.py`: dòng bắt đầu `"  - "` trong `notes` và `theory[].lines` in thành gạch đầu dòng cấp 2 (style Word "List Bullet 2"); `howls_docx.bullet(level=2)`.

### Changed
- Quy tắc viết lý thuyết (giáo án + phiếu): **mỗi dòng một ý** — ý lớn có lead in đậm, ý con mỗi dòng một công thức/câu; `Các bước giải` mỗi bước một dòng; `Lỗi thường gặp` và `Mẹo` tách hai dòng. Không gộp nhiều ý bằng `;` `,` (giáo án Bài 5 lớp 6 bị chê khó đọc).

### Fixed
- `build_docx.py`: đoạn đáp án trắc nghiệm/đúng-sai (lời giải nằm trọn trong một đoạn) không còn đặt `keep_with_next`; trước đây cả khối 10 câu bị Word xích lại và đẩy sang trang mới, để trống gần một trang sau bảng đáp án.
- `scripts/export_pdf.sh`: chờ tối đa 90 s cho Word đăng ký tài liệu sau lệnh `open` (lần khởi động đầu Word chậm, `document <tên>` chưa tồn tại ⇒ lỗi `-1708 missing value doesn't understand the "save as" message`).

## [1.2.0] - 2026-09-09

### Added
- `math-lesson-plan` có hai chế độ; mặc định **A: giáo án chỉ lý thuyết xúc tích (2–4 trang) + phiếu bài tập riêng** xếp theo Dạng cùng số với giáo án, trắc nghiệm trước, dạng mở rộng ngắt trang mới, dạng nâng cao `Dạng n*.`; chế độ B là khung 3 phần cũ khi người dùng yêu cầu "giáo án đầy đủ". Mẫu `assets/samples/lesson_plan_ly_thuyet.json`.
- Khoá section `page_break_before` trong schema: ngắt trang trước một phần.
- `scripts/export_pdf.sh`: xuất PDF từ .docx bằng Microsoft Word qua AppleScript (macOS), không quit Word; bước verify đọc PDF để soát bố cục.
- `scripts/wmf_text.py` + `extract_text.py`: khôi phục công thức MathType (OLE + ảnh WMF) trong .docx cũ thành text; trước đây các công thức bị mất trắng.
- Quy ước `source_ref` `<Tên nguồn> – <mục> – <bài/ý>` và bản trích chung `_build/nguon_<chu_de>.md` khi nguồn lớn.

### Changed
- Header và footer cách mép giấy 0,7 cm (trước 0,3 cm).
- Description `math-lesson-plan` thêm trigger "giáo án và bài tập", "soạn bài N", "tài liệu dạy bài X"; câu "Tạo giáo án và bài tập cho toán lớp 6 Bài 4" trước đây không kích hoạt skill.
- Dòng `intro` của phần giữ cùng trang với bài đầu.

### Fixed
- Giáo án không có bài tập (`sections: []`) không in tiêu đề Phần II/III rỗng; `check_docx.py` không đòi phần ĐÁP ÁN khi tài liệu có 0 bài.
- Bài không có ý con không còn `keep_next` dây chuyền đẩy cả phần sang trang mới, để trống nửa trang.

## [1.1.0] - 2026-09-08

### Added
- Marketplace `howls-skills` ở root repo (`.claude-plugin/marketplace.json`, track git) khai báo 2 plugin `howls-claude-init` và `howls-teacher` với danh sách skill tường minh: `npx skills add <repo>.git` tìm thấy đủ 8 skill không cần `--full-depth`, màn hình chọn tương tác gom nhóm "Howls Teacher" để bấm một lần lấy cả bộ.
- `claude plugin marketplace add <url repo>` rồi `claude plugin install howls-teacher@howls-skills` dùng được với clone mới; `.claude-plugin/plugin.json` được track lại.

### Changed
- Lệnh cài plugin đổi thành `howls-teacher@howls-skills` (trước là `@howls-teacher-skills`); `install.sh --plugin` đăng ký marketplace root thay vì marketplace con (đã xoá).

### Fixed
- README và `install.sh` ghi đúng tên 8 skill để dùng với `-s`; `howls-teacher-skills` là tên package, không phải tên skill nên `--skill howls-teacher-skills` không cài được.

## [1.0.1] - 2026-09-08

### Fixed
- Frontmatter `math-worksheet/SKILL.md`: description chứa `: ` chưa quote nên YAML parse lỗi, `npx skills add` bỏ qua skill này. Đã bọc trong dấu nháy đơn.
- README: lệnh `npx skills add` phải dùng URL có hậu tố `.git` (server tự host không được CLI nhận là git source) và thêm `--full-depth` để tìm skill trong `howls-teacher-skills/skills/`.

## [1.0.0] - 2026-09-08

### Added
- Skill `howls-signature`: đặt, đổi, xoá, xem chữ ký giáo viên (tên trên header, tên lớp, Zalo, chân trang, font, lề) bằng chat, không cần chạy lệnh.
- `install.sh` cài được nhiều agent cùng lúc qua flag `--agent` lặp lại: `claude-code`, `codex`, `hermes-agent`, `openclaw`, `antigravity`.
- Eval đề 45 phút Toán 6 chương I–II; assertion bố cục trắc nghiệm 1 dòng và dòng họ tên; `inspect_outputs.py` đếm bảng 1×4 / 2×2.
- Trigger eval cho `math-worksheet` (20 câu, 3 lượt) kèm patch harness skill-creator để mỗi worker có project root riêng.

### Changed
- Đổi tên toàn bộ `calcifer` → `howls`: skill `howls-core`, module `howls_docx.py`, config `howls.config.json` / `~/.config/howls/config.json`, env `HOWLS_CONFIG`, plugin `howls-teacher`.
- Cài đặt và config mặc định scope project (`./.claude/skills`, `./howls.config.json`); `-g` mới cài user-level. Chạy `install.sh` trong thư mục repo chuyển sang dev mode symlink.
- Description `math-worksheet` viết lại theo kết quả trigger eval: recall 72% → 94%, precision 100%.
- Trắc nghiệm ngắn in 4 phương án trên 1 dòng; dòng họ tên dài hơn; signature rút còn 1 câu.
- Gộp vào monorepo `howls-skills` cùng `howls-claude-init`, giữ nguyên lịch sử git.

### Fixed
- `points_each` dạng phân số (ví dụ 2/3) in đúng.
- Cảnh báo lời giải trắc nghiệm nhắc chữ cái đáp án chỉ bắt chữ hoa A–D, không bắt nhầm chữ thường trong câu.

## [0.3.0] - 2026-09-08

- Bản đầu: 7 skill `calcifer-core`, `math-knowledge`, `math-mcq`, `math-essay`, `math-worksheet`, `math-lesson-plan`, `math-solver-grader`; `install.sh` / `install.js`; manifest plugin và marketplace; bộ eval 4 test; `docs/HANDOFF.md`.
