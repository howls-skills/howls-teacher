---
name: latex-export
description: Xuất phiếu bài tập hoặc đề kiểm tra Toán đã soạn (JSON trong _build/) ra file LaTeX .tex và PDF biên dịch bằng XeLaTeX, chỉ khi thầy yêu cầu rõ — "xuất LaTeX", "cho file .tex", "PDF bằng LaTeX", "đưa lên Overleaf", "bản TeX của đề này". Dùng lại đúng JSON đã duyệt và qua check-json nên số bài, đáp án và hoán vị A/B/C/D trùng bản .docx; đáp án tách file _DAP_AN.tex, đề nhiều mã ra mỗi mã một file. Không dùng mặc định: tài liệu dạy học luôn ra .docx (howls-core). Thầy chỉ nói "xuất PDF" mà không nhắc LaTeX/TeX thì dùng export_pdf.sh của howls-core (qua Word). Không soạn nội dung (math-worksheet), không hỗ trợ giáo án (lesson_plan).
---

# latex-export — xuất .tex và PDF bằng LaTeX khi thầy yêu cầu

Skill này chỉ chạy khi thầy nói rõ cần LaTeX/TeX. Sản phẩm mặc định của bộ vẫn là .docx theo `../howls-core/SKILL.md`. Skill không soạn lại nội dung: đầu vào là file JSON trong `_build/` đã được thầy duyệt và đã qua `math_verify.py check-json`.

## Quy trình

1. **Tìm JSON nguồn.** Dùng `_build/<tên>.json` cạnh file .docx thầy nhắc tới. Chưa có tài liệu thì soạn theo `../math-worksheet` (đủ các bước explore → approval) rồi mới xuất.
2. **Dựng và biên dịch:**
   ```bash
   python scripts/build_tex.py _build/phieu.json phieu.tex --pdf      # [--answers separate|inline|none] [--config path] [--no-header]
   python scripts/compile_tex.py phieu.tex --preview                   # biên dịch lại một file .tex, kèm ảnh xem trước
   ```
   `build_tex.py` dùng chung logic với `build_docx.py`: đánh số, cân bằng đáp án A/B/C/D, mã đề, `variants`, tách `_DAP_AN`. `--pdf` gọi `compile_tex.py` cho từng file .tex vừa ghi.
3. **Đọc kết quả biên dịch.** Exit 0 nghĩa là PDF sạch và đã chép cạnh file .tex. Exit 1 nghĩa là có lỗi: script in lỗi đầu tiên kèm dòng `% id: Bài 3 (sections[1].problems[2])` để biết bài nào trong JSON gây lỗi. Exit 2 nghĩa là thiếu `latexmk` (cài TinyTeX) hoặc tài liệu là giáo án.
4. **Soát bằng mắt.** Chạy `--preview` rồi Read các ảnh PNG trong `_build/tex/preview/`. Cần kiểm dấu tiếng Việt, phân số xếp tầng, căn, hệ phương trình, phương án trắc nghiệm, header tên giáo viên và số trang.
5. **Báo thầy** đường dẫn .tex và .pdf (kể cả `_DAP_AN` và từng mã đề), kèm những gì chưa soát.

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
