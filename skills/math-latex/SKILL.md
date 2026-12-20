---
name: math-latex
description: Soạn phiếu bài tập, BTVN, đề kiểm tra Toán tiếng Việt (lớp 1–12, đại cương) với đầu ra LaTeX — file .tex và PDF biên dịch bằng XeLaTeX — thay cho .docx. Dùng khi thầy nói rõ muốn LaTeX/TeX — "soạn đề bằng LaTeX", "ra file .tex", "phiếu này làm LaTeX", "PDF bằng LaTeX", "để đưa lên Overleaf" — kể cả khi muốn chuyển một phiếu/đề đã soạn (JSON trong _build/) sang .tex. Quy trình soạn giống math-worksheet (explore → JSON → check-json → duyệt), chỉ khác bước dựng file; đáp án tách file _DAP_AN.tex, đề nhiều mã ra mỗi mã một file. Không nói gì về LaTeX thì dùng math-worksheet (.docx); chỉ nói "xuất PDF" thì dùng export_pdf.sh của howls-core. Chưa hỗ trợ giáo án (math-lesson-plan).
---

# math-latex — soạn tài liệu Toán với đầu ra LaTeX

Skill này chỉ dùng khi thầy muốn đầu ra là LaTeX. Đầu ra mặc định của bộ vẫn là .docx. Nội dung soạn theo đúng quy trình và quy cách của `../howls-core/SKILL.md` và `../math-worksheet/SKILL.md`; chỉ bước dựng file và bước kiểm file khác.

## Quy trình

1. **Explore, draft, check, approval:** làm như `../math-worksheet/SKILL.md`. Chốt khung tài liệu, soạn JSON trong `_build/` (trắc nghiệm theo `../math-mcq`, tự luận theo `../math-essay`), chạy `../math-solver-grader/scripts/math_verify.py check-json`, trình bản nháp và chờ thầy duyệt. Chỉ hỗ trợ `doc_type` là `worksheet` và `exam`.
2. **Artifact: dựng .tex và PDF** (không dựng .docx, trừ khi thầy muốn cả hai):
   ```bash
   python scripts/build_tex.py _build/phieu.json phieu.tex --pdf      # [--answers separate|inline|none] [--config path] [--no-header]
   python scripts/compile_tex.py phieu.tex --preview                   # biên dịch lại một file .tex, kèm ảnh xem trước
   ```
   `build_tex.py` dùng chung logic với `build_docx.py`: đánh số, cân bằng đáp án A/B/C/D, mã đề, `variants`, tách `_DAP_AN`. `--pdf` gọi `compile_tex.py` cho từng file .tex vừa ghi.
3. **Verify: kiểm file.**
   - Exit 0 nghĩa là PDF sạch và đã chép cạnh file .tex.
   - Exit 1 nghĩa là có lỗi. Script in lỗi đầu tiên kèm dòng `% id: Bài 3 (sections[1].problems[2])` để biết bài nào trong JSON gây lỗi.
   - Exit 2 nghĩa là thiếu `latexmk` (cài TinyTeX) hoặc tài liệu là giáo án.
   - Chạy `--preview` rồi Read các ảnh PNG trong `_build/tex/preview/`. Cần kiểm dấu tiếng Việt, phân số xếp tầng, căn, hệ phương trình, phương án trắc nghiệm, header tên giáo viên và số trang.
4. **Báo thầy** đường dẫn .tex và .pdf (kể cả `_DAP_AN` và từng mã đề), số bài (nguồn hay mới), kết quả check-json và những gì chưa duyệt. Giữ JSON trong `_build/` để sửa lại được.

**Đã có JSON** (phiếu/đề đã soạn ra .docx trước đó) mà thầy muốn bản LaTeX: bỏ qua bước 1, chạy bước 2–4 trên JSON đó, không soạn lại nội dung.

## Sửa lỗi biên dịch

- Chỉ sửa **lỗi đầu tiên**, các lỗi sau thường là hệ quả của nó. Sửa ở **JSON** (nội dung) hoặc `build_tex.py` (cách chuyển), không sửa tay file .tex vì lần dựng sau sẽ ghi đè.
- `Missing character` nghĩa là font thiếu ký tự đó. Script tính đây là lỗi dù XeLaTeX chỉ cảnh báo. Thay ký tự bằng ký hiệu chuẩn trong `quy-cach-tai-lieu.md` (VD `−` thay cho ký tự lạ).
- Không xoá bài để cho qua lỗi, không bật `-shell-escape`, không sửa file `.sty`, không tự cài package. Thiếu package thì báo thầy tên package.
- Biên dịch thành công chưa chứng minh toán đúng. Tính đúng sai đã được `check-json` kiểm từ trước.

## Quy ước chuyển markup

| JSON | LaTeX |
|---|---|
| `**đậm**` · `*nghiêng*` | `\textbf{}` · `\textit{}` |
| `{tử/mẫu}`, hỗn số `10{1/4}` | `$\dfrac{tử}{mẫu}$` |
| `√{…}` · `∛{…}` | `$\sqrt{…}$` · `$\sqrt[3]{…}$` |
| Dòng `⎧ … ⎨ … ⎩ …` | `cases` |
| Ký hiệu Unicode `∈ ⇒ ℝ ≤ ∠` … | Bọc `$…$`, `unicode-math` hiển thị |
| `# $ % & _ { } ~ ^ \\` trong chữ | Escape tự động |

Font chữ lấy từ config `font` (mặc định Times New Roman, thiếu thì dùng TeX Gyre Termes), font toán TeX Gyre Termes Math, biên dịch bằng XeLaTeX.
