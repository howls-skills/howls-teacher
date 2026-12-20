# howls-teacher-skills

Bộ skill cho Claude Code (và mọi agent hỗ trợ [Agent Skills](https://agentskills.io)) để **soạn giáo án, phiếu bài tập, đề kiểm tra môn Toán tiếng Việt lớp 1–12 (và đại cương)** cho lớp học thêm: đúng chương trình GDPT 2018, đúng văn phong "Bài giải / Đáp số", đáp án được kiểm chứng bằng SymPy, xuất `.docx` in được ngay với signature của giáo viên. Từ 1.4.0 có thêm skill **Tin học** `it-lesson-plan`: soạn trọn bộ 7 file tài liệu cho một buổi dạy 90 phút (giáo án, slide `.pptx`, gói sản phẩm mẫu `.zip`, đề luyện + đáp án riêng, phiếu bài tập + đáp án riêng).

## Các skill

| Skill | Việc |
|---|---|
| `howls-core` | Lõi mọi môn: quy trình explore → draft → check → approval → artifact → verify, config signature, bảng form chuẩn S-1…S-18 (`skills/howls-core/references/quy-cach-tai-lieu.md`), quy cách `.docx`, schema JSON, script dựng/kiểm tra, nguyên tắc nguồn (tin SGK, kiểm tài liệu tham khảo), bám đề mẫu, ngữ cảnh cụ thể, rubric |
| `howls-signature` | Đặt/đổi chữ ký giáo viên bằng chat (tên trên header docx, cover slide pptx, README zip, tên lớp, Zalo, chân trang, font docx, font slide `slide_font` mặc định Montserrat, lề; project hoặc global) — không cần chạy lệnh |
| `math-knowledge` | Kho kiến thức Toán: chương trình theo cấp (tiểu học · THCS · THPT · đại học), dạng toán theo mạch (số học–đại số · hình học · giải tích · thống kê–xác suất), cách trình bày lời giải từng cấp, ngân hàng ngữ cảnh |
| `math-mcq` | Kỹ thuật soạn câu trắc nghiệm (4 phương án, đúng/sai, trả lời ngắn; nhiễu = lỗi thật; cân bằng A/B/C/D) |
| `math-essay` | Kỹ thuật soạn bài tự luận (tính trước ra đề sau, ngữ cảnh, leo thang độ khó, lời giải mẫu) |
| `math-worksheet` | Lắp ráp phiếu bài tập, BTVN, đề kiểm tra (nhiều mã đề), đề cương |
| `math-lesson-plan` | Giáo án lý thuyết xúc tích + phiếu bài tập riêng theo từng Dạng (hoặc giáo án đầy đủ Lý thuyết · Bài tập 3 cấp khi yêu cầu), đáp án file riêng, phân hóa 3 mức |
| `math-solver-grader` | Giải bài đúng cấp, `math_verify.py` kiểm chứng đáp án (kể cả đáp án in sẵn của tài liệu tham khảo), chấm bài từ ảnh, chẩn đoán bước sai đầu tiên, nhận xét phụ huynh |
| `math-latex` | Chỉ khi bạn muốn LaTeX: soạn phiếu bài tập hoặc đề kiểm tra theo cùng quy trình như `math-worksheet` nhưng đầu ra là `.tex` và PDF (XeLaTeX) thay cho `.docx`; chuyển được cả phiếu/đề đã soạn sang LaTeX. Đáp án file riêng, mỗi mã đề một file. Cần TinyTeX (`latexmk`, `xelatex`); không có thì các skill khác vẫn chạy bình thường |
| `it-lesson-plan` | Tin học (Scratch, Python, Excel, PowerPoint, Word…): bộ 7 file tài liệu mỗi buổi 90 phút — giáo án 3–4 trang (1 dòng tiêu đề; Mục tiêu + Nối cầu · Tiến trình · Demo từng bước), slide 12 trang (font `slide_font`, mặc định Montserrat), gói sản phẩm `.zip` (đáp án mẫu + template trống + README có tên GV), đề luyện 16 trắc nghiệm + 3 bài thực hành + đáp án riêng (`4_DE_LUYEN.docx`, `4_DE_LUYEN_DAP_AN.docx`), phiếu 10 bài dễ → khó + đáp án riêng (`5_PHIEU_BT.docx`, `5_PHIEU_BT_DAP_AN.docx`); đọc khung chương trình từ `0_Design/` của dự án |

Điểm khác các skill soạn bài chung chung:
- **Thứ tự nguồn bài tập**: bài trong tài liệu bạn đưa (giữ nguyên văn) → bài SGK nhưng **thay số** → tự soạn; bài thêm được đánh dấu "(bài bổ sung)" trong đáp án.
- **Đáp án luôn ở file riêng** `_DAP_AN.docx` (phiếu bài tập, đề kiểm tra / đề luyện theo chuẩn S-15 trong `skills/howls-core/references/quy-cach-tai-lieu.md`) — in đề cho học sinh không phải cắt tay. Cả Toán và Tin đều mặc định tách file (bộ Tin chuẩn 7 file gồm 2 file đáp án riêng `4_DE_LUYEN_DAP_AN.docx` và `5_PHIEU_BT_DAP_AN.docx`); muốn chung file thì nói rõ hoặc đặt `answers_default: "inline"`.
- **Bài tự soạn có ngữ cảnh cụ thể** (tên, địa danh, giá cả, vận tốc thật) — không "một người đi từ A đến B".
- **Không vượt lớp**: bản đồ chương trình từng lớp ghi rõ "đã học / chưa học".
- **Đáp án kiểm chứng bằng máy** trước khi dựng file; sai thì sửa đề chứ không sửa đáp án.
- **Signature của bạn** (tên GV trên header docx, cover slide pptx, README trong zip) cấu hình một lần; tài liệu tuân thủ bảng form chuẩn thống nhất S-1…S-18 (`skills/howls-core/references/quy-cach-tai-lieu.md`), chỉ có một tiêu đề căn giữa, không rườm rà.
- **Có bước duyệt**: Claude trình danh sách bài + đáp số trong chat, bạn OK rồi mới dựng file.
- **Tin SGK, kiểm tài liệu khác**: bài lấy từ nguồn ghi rõ `(nguồn: … – Bài N)` trong đáp án, bài SGK thay số ghi thêm `(đã thay số)`; tài liệu tham khảo được giải lại trước khi dùng.

## Cài đặt

Yêu cầu: Python ≥ 3.10; Node ≥ 18 nếu muốn cài qua `npx`. Hỗ trợ 5 agent:

| Agent | Slug | Project dir | Global dir (`-g`) |
|---|---|---|---|
| Claude Code (mặc định) | `claude-code` | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `codex` | `.agents/skills/` | `~/.codex/skills/` |
| Hermes | `hermes-agent` | `.hermes/skills/` | `~/.hermes/skills/` |
| OpenClaw | `openclaw` | `skills/` | `~/.openclaw/skills/` |
| Antigravity | `antigravity` | `.agents/skills/` | `~/.gemini/antigravity/skills/` |

```bash
git clone https://github.com/howls-skills/howls-teacher.git
cd <thư-mục-dự-án-của-bạn>      # nơi đặt tài liệu (VD: ~/Documents/Toan)
bash ../howls-teacher/install.sh                              # hỏi agent (mặc định claude), cài deps, hỏi signature → ./howls.config.json
bash ../howls-teacher/install.sh --agent codex --agent claude  # cài nhiều agent cùng lúc, không hỏi
bash ../howls-teacher/install.sh -g                            # hoặc cài user-level: ~/.claude/skills + ~/.config/howls/config.json
```

Không hỏi tương tác:

```bash
bash install.sh --teacher "GV Nguyễn Văn A" --brand "LỚP TOÁN THẦY A" --contact "Zalo 09xx xxx xxx"
```

Cách khác — cài trực tiếp bằng `npx skills` cho một agent (chỉ chép skill, không cài deps/signature):

```bash
npx skills add https://github.com/howls-skills/howls-teacher.git -a codex   # tương tác: bấm space trên header nhóm "Howls Teacher" để chọn cả bộ; đổi -a theo bảng trên (-g: user-level)
npx skills add https://github.com/howls-skills/howls-teacher.git -a codex -s howls-core howls-signature math-knowledge math-mcq math-essay math-worksheet math-lesson-plan math-solver-grader it-lesson-plan math-latex   # không tương tác
bash howls-teacher/install.sh --no-npx                                # rồi cài deps + signature
```

Lưu ý: `openclaw` cài vào `skills/` ở scope project — đừng chạy lệnh này ngay trong thư mục repo (trùng `skills/` nguồn), chạy từ thư mục dự án của bạn.

```bash
# Dạng Claude Code plugin (marketplace howls-skills ở repo riêng)
claude plugin marketplace add https://github.com/howls-skills/howls-skills-marketplace.git
claude plugin install howls-teacher@howls-skills
```

Signature mặc định theo dự án: `./howls.config.json` (xem `skills/howls-core/assets/config.example.json`); user-level: `~/.config/howls/config.json` (fallback), dùng chung cho mọi agent. Đổi bất cứ lúc nào bằng cách nói với Claude ("ký tên GV Trần Thị B, thêm Zalo 09xx", "dùng tên này cho mọi dự án") — skill `howls-signature` tự ghi config; hoặc `bash install.sh --reconfigure`.

## Dùng

Trong Claude Code, nói tự nhiên:

- "Soạn phiếu 10 bài tổng – tỉ lớp 5, có đáp án, in được."
- "Từ file `BT Tổng tỉ.docx` này, giữ nguyên các bài, bổ sung cho đủ 12 bài, xuất docx."
- "Ra đề kiểm tra 15 phút Toán 6 bài 1–3, 15 câu trắc nghiệm, 2 mã đề chẵn lẻ, đáp án file riêng."
- "Soạn giáo án chuyên đề Chuyển động đều lớp 5 ôn hè, kèm 3 phiếu phân hóa."
- "Chấm bài này (ảnh), chỉ ra em sai ở đâu và viết nhận xét gửi phụ huynh."
- "Từ giờ ký tên GV Trần Thị B, thêm Zalo 0912 345 678 lên tài liệu."
- "Soạn đề kiểm tra 45 phút Toán 8 bằng LaTeX, cho cả file .tex và PDF."

Claude sẽ: explore (đọc chương trình, trích nguồn) → draft JSON → `math_verify.py check-json` + rubric → trình bản nháp chờ bạn duyệt → `build_docx.py` → `check_docx.py` → trả file `.docx` + JSON nguồn để sửa lại.

## Cấu trúc

```
skills/
  howls-core/        SKILL.md · references/{schema,quy-cach-tai-lieu,nguyen-tac-ra-de}.md, rubric-tu-cham.csv
  howls-signature/   SKILL.md (đặt/đổi chữ ký bằng chat, gọi howls-core/scripts/config.py)
                        scripts/{config,checks,howls_docx,build_docx,check_docx,extract_text}.py · assets/samples/*.json
  math-knowledge/       SKILL.md · references/chuong-trinh/{tieu-hoc,thcs,thpt,dai-hoc}.md
                        references/dang-toan/{INDEX,so-hoc-dai-so,hinh-hoc,giai-tich,thong-ke-xac-suat}.md
                        references/loi-giai/{tieu-hoc,thcs,thpt,dai-hoc}.md · references/ngu-canh.md
  math-mcq/             SKILL.md · references/trac-nghiem.md
  math-essay/           SKILL.md · references/tu-luan.md
  math-worksheet/       SKILL.md · references/dinh-dang-de.md
  math-lesson-plan/     SKILL.md · references/{khung-giao-an,phan-hoa}.md
  math-solver-grader/   SKILL.md · references/chan-doan-loi.md · scripts/math_verify.py
  math-latex/           SKILL.md · scripts/{build_tex,compile_tex}.py
  it-lesson-plan/      SKILL.md · references/{khung-bo-5,khung-giao-an-v2,khung-de-phieu,phong-cach-slide,san-pham-zip,scratch-assets}.md · rubric-tu-cham-tin.csv
                        scripts/{howls_pptx,scratch_blocks,check_pptx,check_zip,sb3,fetch_assets,zip_product}.py · assets/samples/
tests/                  run_tests.sh (dựng lại toàn bộ sample + kiểm) · lint.sh (cú pháp, JSON, bất biến tài liệu, version)
                        qa/ runner.py + test_ac*.py — bộ kiểm 51 tiêu chí nghiệm thu
evals/                  test prompt + inspect_outputs.py cho skill-creator
```

Mở rộng sang môn khác: thêm `skills/<mon>-knowledge/` + `skills/<mon>-<viec>/` dùng lại `howls-core` (schema, build, config); xem mục 4 trong `skills/howls-core/SKILL.md`.

## Nguồn tham khảo

- [anthropics/k12-teacher-skills](https://github.com/anthropics/k12-teacher-skills) — ý tưởng rubric tự chấm, mô tả lỗi thường gặp theo bộ ba, phân hóa 3 mức cùng ngữ cảnh.
- [googlarz/math-skill](https://github.com/googlarz/math-skill) — ý tưởng quy trình giải → kiểm chứng bằng SymPy, chẩn đoán bước sai đầu tiên (script ở đây viết lại độc lập).

MIT License.
