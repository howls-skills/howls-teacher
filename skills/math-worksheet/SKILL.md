---
name: math-worksheet
description: Lắp ráp và xuất phiếu bài tập, bài tập về nhà, đề kiểm tra (15 phút, giữa kì, cuối kì, khảo sát, nhiều mã đề), đề cương ôn tập môn Toán tiếng Việt lớp 1–12 theo Chương trình GDPT 2018 thành file .docx đúng quy cách lớp học thêm với signature giáo viên — dùng math-mcq cho phần trắc nghiệm, math-essay cho phần tự luận, math-knowledge cho chương trình, math-solver-grader để kiểm chứng đáp án. Dùng skill này bất cứ khi nào người dùng nhắc bài tập toán, đề toán, phiếu bài tập, đề kiểm tra, ôn tập, dạy thêm, gia sư, "học sinh lớp X", "ra đề", "soạn bài tập", "tạo đề chẵn lẻ", "in cho học sinh", hoặc các chủ đề toán phổ thông Việt Nam (tổng–tỉ, hiệu–tỉ, chuyển động đều, tỉ số phần trăm, phân số, tìm x, số nguyên, hằng đẳng thức, phương trình, hệ phương trình, hình học, đạo hàm, tích phân, xác suất…) — kể cả khi không nói rõ chữ "bài tập" hay "file". Có đề mẫu / SGK kèm theo thì càng phải dùng skill này để giữ nguyên nội dung mẫu. Không dùng cho giáo án (math-lesson-plan) hay chỉ giải/chấm một bài (math-solver-grader).
---

# math-worksheet — phiếu bài tập & đề kiểm tra Toán

Đọc `../calcifer-core/SKILL.md` trước (quy trình 6 bước explore → draft → check → approval → artifact → verify, signature, schema, nguồn). Skill này là **người lắp ráp**: chốt khung tài liệu, gọi `../math-mcq` và `../math-essay` để soạn từng câu/bài, `../math-solver-grader` để kiểm chứng, rồi dựng file.

## Chốt khung (explore)

| Yếu tố | Mặc định |
|---|---|
| Cấp / lớp | Suy từ chủ đề; tra `../math-knowledge/references/chuong-trinh/<cap>.md` |
| Loại | "phiếu / bài tập / BTVN / đề cương" → `worksheet`; "đề kiểm tra / khảo sát / thi" → `exam` |
| Dạng câu | Phiếu: tự luận (thêm trắc nghiệm nếu người dùng nói). Đề kiểm tra theo `references/dinh-dang-de.md` mục "Ba loại đề": **15'** chỉ TN NB–TH bài vừa học; **45'** TN 16×0,25 + TL 6đ, 1–2 chương gần, có câu chặn điểm 10; **định kỳ** theo format hiện hành cả kì/nửa kì; THPT theo đề tốt nghiệp 2025 |
| Số bài | Phiếu 10 bài, 4 NB – 3 TH – 2 VD – 1 VDC, tăng dần, bài cuối có `hint` |
| Đáp án | Phiếu: inline sau ngắt trang; đề: file riêng `_DAP_AN.docx` |
| Mã đề | Đề kiểm tra: mặc định 2 mã 01 (lẻ) / 02 (chẵn), nhiều hơn nếu được yêu cầu — cùng bộ câu, độ khó tương đương, chỉ xáo TN |
| Đầu trang | Phiếu: một tiêu đề căn giữa (`title`), không brand, không họ tên, không chừa dòng. Đề kiểm tra: tên đề · Môn – Lớp – ĐỀ LẺ (Mã đề 01) · thời gian · Họ tên/Điểm; **không ghi tên chương/bài/phạm vi**; tự luận `Bài 1 (2đ):` + dòng chấm; TN có dòng "Chọn chữ cái … (N câu × p điểm = X điểm)" — script tự lo khi có `points`/`points_each` |
| Nguồn | **Ưu tiên tài liệu tham khảo** thầy đưa (đề mẫu, SGK, đề năm trước): trích, giữ nguyên văn, `source_ref` từng bài; chỉ tự soạn khi thiếu — bài tự soạn **bắt buộc trình preview để thầy duyệt** (bỏ qua chỉ khi thầy nói rõ làm luôn) |

Chỉ hỏi khi thiếu thứ không đoán được; gộp thành một câu.

## Soạn (draft)

- Trắc nghiệm ⇒ theo `../math-mcq/SKILL.md` (nhiễu = lỗi thật, `solution` giải thích, script tự cân bằng A/B/C/D).
- Tự luận ⇒ theo `../math-essay/SKILL.md` (tính trước ra đề sau, ngữ cảnh cụ thể, lời giải đúng văn phong cấp: `../math-knowledge/references/loi-giai/`).
- Mỗi chủ đề một `section` (đề cương nhiều chủ đề); `numbering: "restart"` nếu muốn đánh số lại từng phần.
- Ký hiệu Việt: `3,5`; `12.000 đồng`; `×`, `:`; `km/giờ` (tiểu học) / `km/h` (THCS+); dấu trừ `−`.

## Kiểm chứng (check) → trình duyệt (approval)

```bash
python ../math-solver-grader/scripts/math_verify.py check-json phieu.json
```

FAIL ⇒ giải lại bài đó, sửa đề hoặc lời giải, không sửa `check`. Rà `../calcifer-core/references/rubric-tu-cham.csv`. Rồi trình bản nháp trong chat: cấu trúc + bảng bài (số · nguồn · mức · đáp số) + điểm cần thầy quyết; chờ OK trừ khi được bảo làm luôn.

## Dựng file (artifact → verify)

```bash
python ../calcifer-core/scripts/build_docx.py phieu.json Phieu_BT_<chu_de>_L<lop>.docx
python ../calcifer-core/scripts/check_docx.py Phieu_BT_<chu_de>_L<lop>.docx --json phieu.json
```

Đề nhiều mã: `exam_codes` ⇒ `_DE_01`, `_DE_02`, `_DAP_AN` (bảng đáp án từng mã, `scoring`, phân bố nội dung từ `unit`). Báo cáo: file, số bài nguồn/mới, kết quả verify, đã duyệt hay chưa; nhắc mở Word thật.

## Việc liên quan

- Phiếu → 3 mức phân hóa: `../math-lesson-plan/references/phan-hoa.md`.
- Giải / chấm một bài: `../math-solver-grader`. Giáo án: `../math-lesson-plan`.
