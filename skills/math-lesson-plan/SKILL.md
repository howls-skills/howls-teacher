---
name: math-lesson-plan
description: Soạn giáo án chuyên đề môn Toán tiếng Việt lớp 1–12 cho lớp dạy thêm / ôn tập theo khung 3 phần — I. Lý thuyết và các dạng toán điển hình (nhận dạng, các bước, ví dụ mẫu, lỗi thường gặp) · II. Hệ thống bài tập (trắc nghiệm + tự luận 3 cấp Khởi động / Vận dụng / Vận dụng cao + bài về nhà) · III. Đáp án — xuất .docx có signature giáo viên; kèm tuỳ chọn phân hóa thành 3 phiếu học sinh dưới/đạt/trên chuẩn. Dùng skill này khi người dùng nói "giáo án", "soạn bài dạy", "chuyên đề", "bài giảng", "tài liệu dạy chủ đề X", "ôn tập hè", "ôn thi vào 10 / tốt nghiệp theo chuyên đề", "kèm học sinh yếu/giỏi", "phân hóa", "chia 3 mức", hoặc cần tài liệu vừa có lý thuyết vừa có bài tập cho một buổi/chuyên đề Toán. Không dùng khi chỉ cần phiếu bài tập hay đề kiểm tra (math-worksheet) hoặc chỉ giải/chấm bài (math-solver-grader).
---

# math-lesson-plan — giáo án chuyên đề Toán

Đọc `../calcifer-core/SKILL.md` trước (quy trình 6 bước có approval, signature, schema, nguồn). Giáo án ở đây là **tài liệu nội dung cho buổi dạy thêm**: thầy cầm đi dạy, học sinh cầm về học — không phải giáo án hành chính. Vì thế chỉ 3 phần, không timeline theo phút, không mục tiêu kiểu khung năng lực. Tiêu đề in một dòng căn giữa `GIÁO ÁN CHUYÊN ĐỀ – <TÊN>`.

## Khung 3 phần (chi tiết: `references/khung-giao-an.md`)

```
PHẦN I. LÝ THUYẾT VÀ CÁC DẠNG TOÁN ĐIỂN HÌNH
  1. Kiến thức cần nhớ                          → JSON `notes`
  2. Phân loại các dạng toán và ví dụ minh họa  → JSON `theory[]`, mỗi dạng level 3
     Dạng 1 … Dạng n: Nhận dạng · Các bước giải · Ví dụ mẫu (lời giải đầy đủ) · Lỗi thường gặp & mẹo
PHẦN II. HỆ THỐNG BÀI TẬP                       → JSON `sections[]`
  A. Trắc nghiệm (8–10 câu)         B. Tự luận: CẤP 1 – KHỞI ĐỘNG / CẤP 2 – VẬN DỤNG / CẤP 3 – VẬN DỤNG CAO (4–6 bài/cấp)
  C. Bài tập về nhà (5 bài)         (Bài đánh số liên tục 1 → hết; `space` 0)
PHẦN III. ĐÁP ÁN – HƯỚNG DẪN GIẢI               → tự sinh từ `answer`/`solution`, sau ngắt trang
```

## Quy trình

1. **Explore**: lớp, chuyên đề, bối cảnh (ôn hè lớp 5 lên 6? theo bài SGK KNTT? ôn thi vào 10 / tốt nghiệp?), số dạng (3–5), nguồn (SGK, giáo án cũ, tài liệu tham khảo — trích và phân loại theo `../calcifer-core/references/nguyen-tac-ra-de.md` mục 1). Tra `../math-knowledge/references/chuong-trinh/<cap>.md` và `dang-toan/INDEX.md` → file mạch tương ứng: tên dạng chuẩn, các bước, công thức, lỗi hay gặp.
2. **Draft PHẦN I** vào `theory[]`: mỗi dạng đủ 4 mục. "Lỗi thường gặp" theo bộ ba *học sinh làm gì → vì sao → thầy xử lý / mẹo*. Ví dụ mẫu có ngữ cảnh cụ thể, lời giải đầy đủ đúng văn phong (`math-knowledge/references/loi-giai/<cap>.md`). Lý thuyết lấy theo SGK; tài liệu tham khảo chỉ bổ sung sau khi đối chiếu.
3. **Draft PHẦN II** vào `sections[]`: trắc nghiệm theo `../math-mcq`, tự luận theo `../math-essay`; phủ đủ mọi dạng ở phần I (ghi trong `intro` của cấp: "Dạng 1: Bài 1–3; Dạng 2: Bài 4–6"). Bài từ nguồn giữ nguyên văn + `source_ref`; bài mới có ngữ cảnh cụ thể; mọi bài có tính toán có `check`. Tổng ~20 bài + 8–10 câu là vừa 6–10 trang; 4 dạng × 3 cấp dễ phình 15 trang.
4. **Check**: `python ../math-solver-grader/scripts/math_verify.py check-json ga.json` toàn PASS; rà rubric (nhóm G).
5. **Approval**: trình dàn ý (danh sách dạng + bảng bài: số · cấp · dạng · nguồn · đáp số) trong chat, chờ OK trừ khi được bảo làm luôn.
6. **Artifact → verify**: `python ../calcifer-core/scripts/build_docx.py ga.json GA_<Chu_de>_L<lop>.docx` rồi `check_docx.py`; báo cáo.

## Phân hóa 3 mức (khi người dùng yêu cầu)

Đọc `references/phan-hoa.md`. Từ cùng giáo án, xuất thêm 3 `worksheet` `PHIEU_duoi_chuan / dat_chuan / tren_chuan.docx` — **cùng bài, cùng số liệu**, khác hỗ trợ (sơ đồ vẽ sẵn, câu lời giải cho sẵn, chia nhỏ câu hỏi ↔ câu hỏi ngược, bớt dữ kiện, hai cách giải). Hỗ trợ giảm dần bài 1 → bài 3, không lộ đáp án. Kèm bảng cho thầy: dấu hiệu nhận biết từng mức + câu hỏi gợi mở. Không chừa dòng làm bài trừ khi thầy yêu cầu.

## Việc liên quan

- Chỉ cần phiếu luyện cho chuyên đề đã có giáo án → `../math-worksheet`.
- Người dùng đưa giáo án cũ (.docx) để "làm lại theo chuẩn": trích bằng `../calcifer-core/scripts/extract_text.py`, giữ nguyên lý thuyết và bài tập của họ (ghi `source_ref`), chỉ sắp lại vào khung 3 phần và bổ sung mục thiếu.
