---
name: howls-core
description: Lõi dùng chung của bộ skill soạn tài liệu dạy học tiếng Việt (mọi môn, mọi cấp) — quy trình explore → draft → check → approval → artifact → verify, cấu hình signature giáo viên, quy cách .docx in ấn, schema JSON, script dựng/kiểm tra tài liệu, nguyên tắc dùng nguồn (tin SGK, kiểm tra tài liệu tham khảo), bám đề mẫu, ngữ cảnh cụ thể, rubric tự chấm. Dùng skill này bất cứ khi nào cần tạo tài liệu dạy học dạng .docx (phiếu bài tập, đề kiểm tra, giáo án, đề cương, bài tập về nhà) cho lớp học thêm hoặc trường học Việt Nam, khi người dùng nhắc "soạn", "ra đề", "làm phiếu", "in cho học sinh", "giữ nguyên đề mẫu", "theo SGK", "ký tên trên tài liệu", hoặc khi một skill môn học (math-*) yêu cầu đọc lõi này. Không dùng để soạn tài liệu tiếng Anh theo chuẩn nước ngoài.
---

# howls-core — lõi soạn tài liệu dạy học

Skill này không biết gì về môn học. Nó lo phần mọi tài liệu đều cần: **quy trình** (có bước duyệt), **nguồn** (tin gì, kiểm gì), **ai ký** (signature), **trông thế nào** (quy cách .docx), **nội dung nằm ở đâu** (schema JSON), **có đúng không** (verify + rubric). Skill môn (ví dụ `../math-worksheet`) thêm kiến thức, cách giải và văn phong của môn đó.

## 0. Signature — đọc config trước khi làm gì khác

```bash
python scripts/config.py          # in config hiệu lực; exit 1 nếu chưa có tên giáo viên
python scripts/config.py --set teacher="GV Nguyễn Văn A"   # ghi ./howls.config.json (scope project); --global => ~/.config/howls/config.json
```

Thứ tự tìm: `$HOWLS_CONFIG` → `howls.config.json` ở thư mục hiện tại hoặc cha (scope project, mặc định) → `~/.config/howls/config.json` (scope user). Trường: `teacher` (header mọi trang), `brand`, `contact`, `header_text`, `footer_text`, `watermark`, `font`, `font_size`, `margin_cm`, `answers_default`. Chưa có ⇒ hỏi người dùng đúng **một câu** trong chat ("Tên giáo viên in trên header?") rồi chạy `python scripts/config.py --set teacher="…"` (ghi `./howls.config.json`, không bắt người dùng mở terminal). Người dùng muốn đặt/đổi/xoá bất kỳ trường nào (tên, lớp, Zalo, chân trang, font, lề, scope global) ⇒ làm theo `../howls-signature/SKILL.md`. Không hardcode tên vào JSON hay script.

Mặc định chỉ in `teacher` ở header; `brand` chỉ xuất hiện khi JSON đặt `show_brand: true` (thầy không muốn tên lớp trên phiếu thường).

## 1. Quy trình 6 bước

```
explore → draft → check answers → approval → artifact → verify
```

1. **Explore — hiểu yêu cầu và nguồn.** Chốt: loại tài liệu (`worksheet` / `exam` / `lesson_plan`), cấp/lớp, chủ đề, số bài, dạng câu (trắc nghiệm / tự luận / cả hai), có đề mẫu hay tài liệu tham khảo không (file, ảnh, thư mục, SGK PDF). Đọc reference môn để biết học sinh đã học gì. Có nguồn ⇒ trích bằng `scripts/extract_text.py` (tự khôi phục công thức MathType/WMF trong .docx cũ; stderr báo số công thức giải mã được), phân loại nguồn theo `references/nguyen-tac-ra-de.md` mục 1 (**SGK = chuẩn tuyệt đối**, tài liệu tham khảo phải kiểm lại). Nguồn lớn hoặc nhiều file ⇒ ghi bản trích đã sạch vào `_build/nguon_<chu_de>.md` (cùng thư mục với JSON; công thức đã khôi phục, lỗi phát hiện trong nguồn, quy ước `source_ref`) để mọi agent soạn dùng chung. Chỉ hỏi khi thiếu thứ không đoán được; gộp thành một câu hỏi.
2. **Draft — soạn JSON** theo `references/schema.md`, lưu trong `_build/` cạnh nơi đặt docx (tạo nếu chưa có) — không để JSON lẫn với file phát cho thầy. Nguồn bài tập theo 3 bậc (`references/nguyen-tac-ra-de.md` §1): tài liệu thầy đưa giữ nguyên văn + `source_ref` → bài SGK giữ dạng, chỉ thay số liệu → tự soạn có ngữ cảnh cụ thể. Mọi bài có tính toán có `check`.
3. **Check answers** — chạy script kiểm chứng của môn (Toán: `../math-solver-grader/scripts/math_verify.py check-json`). FAIL ⇒ sửa đề/lời giải, không sửa `check`. Rồi tự chấm `references/rubric-tu-cham.csv`.
4. **Approval — trình bản nháp, chờ duyệt.** Trước khi dựng file, đưa trong chat một bản tóm tắt: cấu trúc tài liệu, danh sách bài (số thứ tự · nguồn · mức độ · đáp số ngắn), điểm cần thầy quyết (bài mẫu có lỗi, giả định đã chọn). Chờ người dùng "OK" hoặc sửa. Bỏ qua bước này chỉ khi người dùng đã nói "làm luôn / không cần hỏi" hoặc đang chạy tự động không có người trả lời — khi đó ghi rõ trong báo cáo là chưa duyệt. Lý do: sửa JSON sau khi duyệt rẻ hơn nhiều lần dựng lại file; thầy muốn nhìn danh sách bài trước khi có file.
5. **Artifact — dựng file.**
   ```bash
   python scripts/build_docx.py _build/out.json out.docx   # [--answers separate|inline|none] [--config path]
   ```
   Mặc định `separate`: đáp án ra file `<tên>_DAP_AN.docx` riêng; `inline` chỉ khi thầy muốn đáp án chung file.
6. **Verify — kiểm file và báo cáo.** `python scripts/check_docx.py out.docx --json _build/out.json`. Sản phẩm chỉ là .docx (kèm `_DAP_AN.docx`) — không xuất PDF, kể cả để verify (quy tắc: xem `references/quy-cach-tai-lieu.md §Kiểm tra sau khi dựng`); luôn nhắc thầy mở Word thật để soát. Thầy muốn đầu ra LaTeX (.tex + PDF) thay cho .docx ⇒ bước 5–6 làm theo `../math-latex/SKILL.md`. Báo: đường dẫn docx, số bài (nguồn / mới), kết quả check-json, những gì chưa duyệt. Giữ JSON trong `_build/` để sửa lại được; sửa lại vòng sau ⇒ copy JSON cũ vào `_build/v1/` trước.

Ít bài (≤ 5) hoặc người dùng chỉ hỏi nhanh ⇒ trả lời trong chat, không cần file.

## 2. Tài liệu tham chiếu (đọc khi cần)

| File | Đọc khi |
|---|---|
| `references/schema.md` | Trước khi viết JSON — khoá, loại phần, `source_ref`, `check`, ví dụ tối thiểu |
| `references/nguyen-tac-ra-de.md` | Có nguồn/đề mẫu; soạn bài mới; chọn độ khó; phân hóa 3 mức |
| `references/quy-cach-tai-lieu.md` | Bảng form chuẩn S-1…S-18, bố cục từng loại, đánh số, ký hiệu, đặt tên file |
| `references/rubric-tu-cham.csv` | Bước 3, trước khi trình duyệt |
| `assets/samples/*.json` | Xem JSON hoàn chỉnh của phiếu / đề / giáo án |

## 3. Script

| Script | Việc |
|---|---|
| `scripts/config.py` | Đọc / ghi config signature (`--set k=v`, `--global`); cách dùng trong chat: `../howls-signature` |
| `scripts/build_docx.py in.json out.docx` | JSON → .docx. Tự cân bằng đáp án A/B/C/D; `exam` có `exam_codes` ⇒ mỗi mã một file + `_DAP_AN.docx` gộp; nội dung riêng mỗi mã qua `variants` |
| `scripts/check_docx.py out.docx --json in.json` | Không highlight/nền màu, header đúng, số trang, số bài khớp, có đáp án |
| `scripts/extract_text.py file` | Trích text đề mẫu / SGK docx, pdf, txt (ảnh: dùng Read); .docx có công thức MathType (OLE + ảnh WMF) được giải mã thành text qua `wmf_text.py` |
| `scripts/wmf_text.py a.wmf` | Giải mã riêng một ảnh WMF MathType (debug) |
| `scripts/export_pdf.sh out.docx [out.pdf]` | Chỉ chạy khi thầy yêu cầu rõ bản PDF — không thuộc bước dựng file hay verify. Xuất PDF bằng Microsoft Word qua AppleScript (macOS), không quit Word; exit 2 nếu không có Word |
| `scripts/howls_docx.py` | Thư viện python-docx khi cần bố cục đặc biệt — import và dùng `base_doc(cfg)` để giữ signature và quy cách |

Phụ thuộc: `python-docx`, `sympy`, `pypdf`; cài bằng `install.sh` ở gốc repo.

## 4. Bộ skill và cách mở rộng

```
howls-core        lõi (file này)
math-knowledge       kiến thức Toán: chương trình + dạng toán + cách trình bày lời giải, chia theo cấp và mạch
math-mcq             kỹ thuật soạn câu trắc nghiệm      math-essay        kỹ thuật soạn bài tự luận
math-worksheet       lắp ráp phiếu / đề kiểm tra        math-lesson-plan  giáo án chuyên đề + phân hóa
math-solver-grader   giải, kiểm chứng (math_verify.py), chấm, chẩn đoán lỗi
it-lesson-plan       Tin học: bộ 7 file tài liệu mỗi buổi (giáo án · slide · sản phẩm · đề luyện + đáp án · phiếu + đáp án)
math-latex           phiếu / đề kiểm tra với đầu ra .tex + PDF (XeLaTeX), chỉ khi thầy yêu cầu LaTeX
```

Môn khác: tạo `skills/<mon>-knowledge/` (chương trình, cách trình bày) và `skills/<mon>-<viec>/SKILL.md` mở đầu bằng "Đọc `../howls-core/SKILL.md`"; nếu cần kiểm chứng máy thì thêm `scripts/<mon>_verify.py` với subcommand `check-json` cùng giao diện (PASS/FAIL theo nhãn bài, exit 1 khi FAIL). Schema JSON và build_docx dùng chung.
