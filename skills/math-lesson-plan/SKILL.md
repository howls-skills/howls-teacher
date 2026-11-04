---
name: math-lesson-plan
description: 'Soạn giáo án chuyên đề hoặc giáo án theo bài SGK môn Toán tiếng Việt lớp 1–12 cho lớp dạy thêm. Mặc định xuất ba file: giáo án lý thuyết xúc tích 3–5 trang (kiến thức cần nhớ + từng Dạng: nhận dạng · các bước giải · 1 ví dụ mẫu · lỗi thường gặp), phiếu bài tập riêng chia đúng theo các Dạng của giáo án (trắc nghiệm trước, dạng mở rộng sang trang mới, dạng nâng cao cuối) và file đáp án riêng — đáp án luôn tách ra file _DAP_AN.docx; chỉ gộp bài tập vào giáo án hai phần (Lý thuyết – Hệ thống bài tập) khi người dùng yêu cầu; kèm tuỳ chọn phân hóa thành 3 phiếu dưới/đạt/trên chuẩn. Dùng skill này khi người dùng nói "giáo án", "giáo án và bài tập", "giáo án + phiếu", "soạn bài 4", "giáo án Bài 4 lớp 6", "tài liệu dạy bài X (SGK)", "làm lại giáo án theo bài SGK", "soạn bài dạy", "chuyên đề", "bài giảng", "ôn tập hè", "ôn thi vào 10 / tốt nghiệp theo chuyên đề", "kèm học sinh yếu/giỏi", "phân hóa", "chia 3 mức", hoặc cần tài liệu vừa có lý thuyết vừa có bài tập cho một buổi / một bài Toán. Không dùng khi chỉ cần phiếu bài tập hay đề kiểm tra (math-worksheet) hoặc chỉ giải/chấm bài (math-solver-grader).'
---

# math-lesson-plan — giáo án Toán + phiếu bài tập

Đọc `../howls-core/SKILL.md` trước (quy trình 6 bước có approval, signature, schema, nguồn; bảng form chuẩn S-1…S-18 tại `../howls-core/references/quy-cach-tai-lieu.md`). Giáo án ở đây là **tài liệu nội dung cho buổi dạy thêm**: thầy cầm đi dạy, học sinh cầm về học — không phải giáo án hành chính. Không timeline theo phút, không mục tiêu kiểu khung năng lực. Chi tiết: `references/khung-giao-an.md`.

## Hai chế độ

**A. GA lý thuyết + Phiếu bài tập — MẶC ĐỊNH**, kể cả khi người dùng chỉ nói "giáo án" hoặc "giáo án và bài tập". Ba file: `GA_<Chu_de>_L<lop>.docx` (chỉ lý thuyết) · `Phieu_BT_<Chu_de>_L<lop>.docx` (chỉ đề) · `Phieu_BT_<Chu_de>_L<lop>_DAP_AN.docx` (build_docx tự sinh từ `"answers": "separate"`).

- **Giáo án**: `doc_type: lesson_plan`, `sections: []` (build_docx tự bỏ phần bài tập) ⇒ chỉ còn PHẦN I, **3–5 trang**, không có file đáp án. `notes` ≤ 5 ý lớn (lead in đậm), ý con là dòng riêng `"  - …"` (gạch đầu dòng cấp 2), tuân theo quy tắc **mỗi dòng một ý** (`../howls-core/references/quy-cach-tai-lieu.md §Quy tắc "mỗi dòng một ý"`). Mỗi Dạng (`theory[]`, level 3): Nhận dạng 1 câu · `**Các bước giải:**` là dòng lead, mỗi bước một dòng `"  - (k) …"` (2–3 bước) · **đúng 1** ví dụ mẫu, lời giải tối thiểu · `**Lỗi thường gặp:**` 1 dòng + `**Mẹo:**` 1 dòng · cuối Dạng khối `**Gợi ý phiếu bài tập:**` (Trên lớp / Bài tập về nhà / khá, giỏi — số bài có thật bên phiếu); cuối `theory` mục tổng hợp "Gợi ý sử dụng phiếu bài tập", mỗi Câu/Bài đúng một lần (`references/khung-giao-an.md` §1.5).
- **Phiếu**: `doc_type: worksheet`, `"answers": "separate"`, soạn theo `../math-worksheet`, bố cục cố định — **A. Trắc nghiệm** (`kind: mcq`, `part` = title, 8–10 câu) → **B. Tự luận** (mọi Dạng mang `"part": "B. Tự luận"`): `Dạng 1…n` **trùng số, trùng tên với giáo án** → dạng mở rộng đặt `page_break_before: true` → dạng nâng cao gắn nhãn `Dạng n*.` xếp cuối, có `hint`. **Không** `notes` (tóm tắt lý thuyết), **không** `subtitle`, không `problems_title`. **70–80% bài cơ bản**, mỗi Dạng xếp dễ → khó (`../howls-core/references/nguyen-tac-ra-de.md` §5); `Bài` đánh số liên tục; ~20–26 bài (thêm bài khi cần đạt tỉ lệ).
- **Đáp án phiếu**: nằm ở **file riêng** `…_DAP_AN.docx` (không in trong phiếu phát cho học sinh). Dạng thuần tính toán chỉ ghi **đáp số từng ý**; dạng tìm x ghi đủ các bước nhưng **không có dòng "Thử lại"** (Thử lại chỉ nằm ở ví dụ mẫu trong giáo án). Giữ file đáp án ≤ ~1,5 lần độ dài phần đề.

**B. GA đầy đủ (lý thuyết + bài tập một file)** — chỉ khi người dùng nói "giáo án đầy đủ", "có bài tập trong giáo án", "gộp một file", "ôn tập hè". `"answers": "separate"` ⇒ `GA_<Chu_de>_L<lop>.docx` **4–7 trang** + `GA_<Chu_de>_L<lop>_DAP_AN.docx`:

```
PHẦN I. LÝ THUYẾT VÀ CÁC DẠNG TOÁN ĐIỂN HÌNH  → `notes` + `theory[]` (mỗi dạng level 3, đủ 4 mục)
PHẦN II. HỆ THỐNG BÀI TẬP                      → `sections[]`: A. Trắc nghiệm 8–10 câu · B. Tự luận
  CẤP 1 – KHỞI ĐỘNG / CẤP 2 – VẬN DỤNG / CẤP 3 – VẬN DỤNG CAO (4–6 bài/cấp) · C. Bài tập về nhà 5 bài
(đáp án – hướng dẫn giải tự sinh từ `answer`/`solution` sang file `…_DAP_AN.docx`, không nằm trong file GA)
```

## Quy trình

1. **Explore**: lớp, bài/chuyên đề, bối cảnh (theo bài SGK KNTT? ôn hè? ôn thi vào 10?), nguồn. Đọc **bài trong SGK** (PDF của dự án) và tài liệu thầy đưa bằng `../howls-core/scripts/extract_text.py` (nay khôi phục được công thức MathType). Liệt kê luôn **các bài tập của bài SGK** (số trang, số bài) để dùng cho bậc 2 ở bước 3. Nguồn nhiều hoặc dài ⇒ ghi bản trích vào `_build/nguon_<chu_de>.md` (cùng thư mục với JSON; công thức đã khôi phục, lỗi phát hiện ở nguồn, quy ước `source_ref`) để các subagent soạn thảo dùng chung. Chốt số dạng **3–6** theo `../math-knowledge/references/chuong-trinh/<cap>.md` và `dang-toan/INDEX.md` (tên dạng chuẩn, các bước, lỗi hay gặp).
2. **Draft giáo án (lý thuyết)** vào `notes` + `theory[]` theo chế độ A (hoặc khung Phần I + II nếu chế độ B). Lý thuyết lấy theo SGK; tài liệu tham khảo chỉ bổ sung sau khi đối chiếu. Ví dụ mẫu đúng văn phong `../math-knowledge/references/loi-giai/<cap>.md`.
3. **Draft phiếu** theo `../math-worksheet` (trắc nghiệm: `../math-mcq`; tự luận: `../math-essay`). **Mọi dạng của giáo án phải có bài trong phiếu và mọi bài trong phiếu phải thuộc một dạng của giáo án.** **Thứ tự nguồn theo từng Dạng, dùng hết bậc trên mới xuống bậc dưới**: (1) bài trong tài liệu thầy đưa — giữ nguyên văn, `source: "mau"` + `source_ref`; (2) bài trong SGK — giữ dạng, cách hỏi, ngữ cảnh, **chỉ thay số liệu** cho đáp số đẹp, `source: "moi"` + `source_ref: "SGK … – tr. N – Bài X (đã thay số)"`; (3) tự soạn, ngữ cảnh cụ thể. Quy tắc đầy đủ: `../howls-core/references/nguyen-tac-ra-de.md` §1. Mọi bài có tính toán có `check`.
4. **Check**: `python ../math-solver-grader/scripts/math_verify.py check-json _build/<file>.json` cho **cả hai** JSON (`_build/GA_<Chu_de>_L<lop>.json`, `_build/Phieu_BT_<Chu_de>_L<lop>.json` — JSON luôn nằm trong `_build/` cạnh docx), toàn PASS; rà `../howls-core/references/rubric-tu-cham.csv`.
5. **Approval**: trình trong chat một bảng dạng ↔ bài phiếu (số · nguồn · mức · đáp số) kèm dàn ý giáo án; cột **nguồn ghi rõ bậc**: `TL` (tài liệu thầy đưa) / `SGK-đổi số` / `mới`. Chờ OK trừ khi được bảo làm luôn.
6. **Artifact → verify**: dựng file — `build_docx.py` ra `GA_<Chu_de>_L<lop>.docx`, `Phieu_BT_<Chu_de>_L<lop>.docx` và `Phieu_BT_<Chu_de>_L<lop>_DAP_AN.docx` (chế độ B: `GA_<Chu_de>_L<lop>.docx` + `GA_<Chu_de>_L<lop>_DAP_AN.docx`) — rồi `check_docx.py` cho **từng file, kể cả file đáp án**. Chỉ ra .docx, không xuất PDF, kể cả để verify (quy tắc: xem `../howls-core/references/quy-cach-tai-lieu.md §Kiểm tra sau khi dựng`); nhắc thầy mở Word thật **soát cả đề lẫn đáp án**: số trang, dạng mở rộng bắt đầu trang mới, không có trang trống nửa chừng, đáp án đánh số khớp đề. Làm lại sau góp ý ⇒ copy JSON cũ vào `_build/v1/` trước. Chỉnh giáo án/phiếu **đã chốt** (vd thêm bài cho đủ 70–80% cơ bản) ⇒ bản `_v2`, giữ nguyên file cũ — quy trình ở `../math-worksheet/SKILL.md` § Chỉnh sửa phiếu đã có.

## Phân hóa 3 mức (khi người dùng yêu cầu)

Đọc `references/phan-hoa.md`. Từ cùng giáo án, xuất thêm 3 `worksheet` `PHIEU_duoi_chuan / dat_chuan / tren_chuan.docx` — **cùng bài, cùng số liệu**, khác hỗ trợ (sơ đồ vẽ sẵn, câu lời giải cho sẵn, chia nhỏ câu hỏi ↔ câu hỏi ngược, bớt dữ kiện, hai cách giải). Hỗ trợ giảm dần bài 1 → bài 3, không lộ đáp án. Kèm bảng cho thầy: dấu hiệu nhận biết từng mức + câu hỏi gợi mở. Không chừa dòng làm bài trừ khi thầy yêu cầu.

## Việc liên quan

- Chỉ cần phiếu luyện cho chuyên đề đã có giáo án → `../math-worksheet`.
- Người dùng đưa giáo án cũ (.docx) để "làm lại theo chuẩn": trích bằng `../howls-core/scripts/extract_text.py`, giữ nguyên lý thuyết và bài tập của họ — bài của họ là **bậc 1**, giữ nguyên văn + `source_ref`; thiếu bài mới bổ sung theo bậc 2 (SGK thay số) rồi bậc 3. Mặc định sắp lại theo **chế độ A** (lý thuyết vào giáo án, bài tập sang phiếu riêng, đáp án ra file `…_DAP_AN.docx`); chỉ gộp một file khi thầy muốn (chế độ B).
