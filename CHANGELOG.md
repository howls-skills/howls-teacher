# Changelog

Format theo [Keep a Changelog](https://keepachangelog.com), version theo [Semantic Versioning](https://semver.org).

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
