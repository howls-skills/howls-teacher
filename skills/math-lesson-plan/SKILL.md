---
name: math-lesson-plan
description: 'Soạn giáo án chuyên đề hoặc giáo án theo bài SGK môn Toán tiếng Việt lớp 1–12 cho lớp dạy thêm. Mặc định xuất hai file: giáo án lý thuyết xúc tích 2–4 trang (kiến thức cần nhớ + từng Dạng: nhận dạng · các bước giải · 1 ví dụ mẫu · lỗi thường gặp) và phiếu bài tập riêng chia đúng theo các Dạng của giáo án (trắc nghiệm trước, dạng mở rộng sang trang mới, dạng nâng cao cuối); chỉ gộp bài tập vào giáo án 3 phần (Lý thuyết – Hệ thống bài tập – Đáp án) khi người dùng yêu cầu; kèm tuỳ chọn phân hóa thành 3 phiếu dưới/đạt/trên chuẩn. Dùng skill này khi người dùng nói "giáo án", "giáo án và bài tập", "giáo án + phiếu", "soạn bài 4", "giáo án Bài 4 lớp 6", "tài liệu dạy bài X (SGK)", "làm lại giáo án theo bài SGK", "soạn bài dạy", "chuyên đề", "bài giảng", "ôn tập hè", "ôn thi vào 10 / tốt nghiệp theo chuyên đề", "kèm học sinh yếu/giỏi", "phân hóa", "chia 3 mức", hoặc cần tài liệu vừa có lý thuyết vừa có bài tập cho một buổi / một bài Toán. Không dùng khi chỉ cần phiếu bài tập hay đề kiểm tra (math-worksheet) hoặc chỉ giải/chấm bài (math-solver-grader).'
---

# math-lesson-plan — giáo án Toán + phiếu bài tập

Đọc `../howls-core/SKILL.md` trước (quy trình 6 bước có approval, signature, schema, nguồn). Giáo án ở đây là **tài liệu nội dung cho buổi dạy thêm**: thầy cầm đi dạy, học sinh cầm về học — không phải giáo án hành chính. Không timeline theo phút, không mục tiêu kiểu khung năng lực. Chi tiết: `references/khung-giao-an.md`.

## Hai chế độ

**A. GA lý thuyết + Phiếu bài tập — MẶC ĐỊNH**, kể cả khi người dùng chỉ nói "giáo án" hoặc "giáo án và bài tập". Hai file:

- **Giáo án**: `doc_type: lesson_plan`, `sections: []` (build_docx tự bỏ Phần II/III) ⇒ chỉ còn PHẦN I, **2–4 trang**. `notes` ≤ 5 ý lớn (lead in đậm), ý con là dòng riêng `"  - …"` (gạch đầu dòng cấp 2). **Mỗi dòng một ý: một công thức, một tính chất hoặc một câu — không gộp nhiều ý trong một dòng bằng `;` `,`** (khó đọc, người dùng đã yêu cầu). Mỗi Dạng (`theory[]`, level 3): Nhận dạng 1 câu · `**Các bước giải:**` là dòng lead, mỗi bước một dòng `"  - (k) …"` (2–3 bước) · **đúng 1** ví dụ mẫu, lời giải tối thiểu · `**Lỗi thường gặp:**` 1 dòng + `**Mẹo:**` 1 dòng · dòng cuối `*Luyện tập: Phiếu bài tập – Dạng n.*`.
- **Phiếu**: `doc_type: worksheet`, soạn theo `../math-worksheet`, bố cục cố định — section `Trắc nghiệm` (`kind: mcq`, 8–10 câu) → `Dạng 1…n` **trùng số, trùng tên với giáo án** → dạng mở rộng đặt `page_break_before: true` → dạng nâng cao gắn nhãn `Dạng n*.` xếp cuối, có `hint`. `problems_title: "B. BÀI TẬP"`; `notes` 3–4 ý lớn tóm lý thuyết (ý con `"  - …"`, mỗi dòng một ý); `Bài` đánh số liên tục; ~20–26 bài.
- **Đáp án phiếu**: dạng thuần tính toán chỉ ghi **đáp số từng ý**; dạng tìm x ghi đủ các bước nhưng **không có dòng "Thử lại"** (Thử lại chỉ nằm ở ví dụ mẫu trong giáo án). Giữ phần đáp án ≤ ~1,5 lần độ dài phần đề.

**B. GA đầy đủ 3 phần** — chỉ khi người dùng nói "giáo án đầy đủ", "có bài tập trong giáo án", "gộp một file", "ôn tập hè". Một file 6–10 trang:

```
PHẦN I. LÝ THUYẾT VÀ CÁC DẠNG TOÁN ĐIỂN HÌNH  → `notes` + `theory[]` (mỗi dạng level 3, đủ 4 mục)
PHẦN II. HỆ THỐNG BÀI TẬP                      → `sections[]`: A. Trắc nghiệm 8–10 câu · B. Tự luận
  CẤP 1 – KHỞI ĐỘNG / CẤP 2 – VẬN DỤNG / CẤP 3 – VẬN DỤNG CAO (4–6 bài/cấp) · C. Bài tập về nhà 5 bài
PHẦN III. ĐÁP ÁN – HƯỚNG DẪN GIẢI              → tự sinh từ `answer`/`solution`, sau ngắt trang
```

## Quy trình

1. **Explore**: lớp, bài/chuyên đề, bối cảnh (theo bài SGK KNTT? ôn hè? ôn thi vào 10?), nguồn. Đọc **bài trong SGK** (PDF của dự án) và tài liệu thầy đưa bằng `../howls-core/scripts/extract_text.py` (nay khôi phục được công thức MathType). Nguồn nhiều hoặc dài ⇒ ghi bản trích vào `_build/nguon_<chu_de>.md` cạnh file JSON (công thức đã khôi phục, lỗi phát hiện ở nguồn, quy ước `source_ref`) để các subagent soạn thảo dùng chung. Chốt số dạng **3–6** theo `../math-knowledge/references/chuong-trinh/<cap>.md` và `dang-toan/INDEX.md` (tên dạng chuẩn, các bước, lỗi hay gặp).
2. **Draft giáo án (lý thuyết)** vào `notes` + `theory[]` theo chế độ A (hoặc khung 3 phần nếu chế độ B). Lý thuyết lấy theo SGK; tài liệu tham khảo chỉ bổ sung sau khi đối chiếu. Ví dụ mẫu đúng văn phong `../math-knowledge/references/loi-giai/<cap>.md`.
3. **Draft phiếu** theo `../math-worksheet` (trắc nghiệm: `../math-mcq`; tự luận: `../math-essay`). **Mọi dạng của giáo án phải có bài trong phiếu và mọi bài trong phiếu phải thuộc một dạng của giáo án.** Bài từ nguồn giữ nguyên văn + `source_ref`; bài mới có ngữ cảnh cụ thể; mọi bài có tính toán có `check`.
4. **Check**: `python ../math-solver-grader/scripts/math_verify.py check-json <file>.json` cho **cả hai** JSON, toàn PASS; rà `../howls-core/references/rubric-tu-cham.csv`.
5. **Approval**: trình trong chat một bảng dạng ↔ bài phiếu (số · nguồn · mức · đáp số) kèm dàn ý giáo án; chờ OK trừ khi được bảo làm luôn.
6. **Artifact → verify**: dựng cả hai file — `build_docx.py` ra `GA_<Chu_de>_L<lop>.docx` và `Phieu_BT_<Chu_de>_L<lop>.docx` — rồi `check_docx.py`, `../howls-core/scripts/export_pdf.sh` để ra PDF và **soát PDF**: số trang, dạng mở rộng bắt đầu trang mới, không có trang trống nửa chừng. Làm lại sau góp ý ⇒ copy JSON cũ vào `_build/v1/` trước.

## Phân hóa 3 mức (khi người dùng yêu cầu)

Đọc `references/phan-hoa.md`. Từ cùng giáo án, xuất thêm 3 `worksheet` `PHIEU_duoi_chuan / dat_chuan / tren_chuan.docx` — **cùng bài, cùng số liệu**, khác hỗ trợ (sơ đồ vẽ sẵn, câu lời giải cho sẵn, chia nhỏ câu hỏi ↔ câu hỏi ngược, bớt dữ kiện, hai cách giải). Hỗ trợ giảm dần bài 1 → bài 3, không lộ đáp án. Kèm bảng cho thầy: dấu hiệu nhận biết từng mức + câu hỏi gợi mở. Không chừa dòng làm bài trừ khi thầy yêu cầu.

## Việc liên quan

- Chỉ cần phiếu luyện cho chuyên đề đã có giáo án → `../math-worksheet`.
- Người dùng đưa giáo án cũ (.docx) để "làm lại theo chuẩn": trích bằng `../howls-core/scripts/extract_text.py`, giữ nguyên lý thuyết và bài tập của họ (ghi `source_ref`), mặc định sắp lại theo **chế độ A** (lý thuyết vào giáo án, bài tập sang phiếu riêng); chỉ giữ khung 3 phần khi thầy muốn một file.
