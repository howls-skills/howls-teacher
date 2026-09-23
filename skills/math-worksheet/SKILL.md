---
name: math-worksheet
description: 'Dùng khi soạn hoặc chỉnh sửa phiếu bài tập, BTVN, đề kiểm tra (15 phút, giữa kì, cuối kì, khảo sát, nhiều mã đề), đề cương ôn tập Toán tiếng Việt lớp 1–12 (GDPT 2018) ra file .docx chuẩn lớp học thêm, có signature giáo viên. Gồm cả việc chỉnh sửa/mở rộng phiếu-đề đã có: thêm bài tương tự bài X, đổi ngữ cảnh giữ số liệu, làm lại đề chẵn lẻ hoặc chuyển file .docx mới từ ảnh chụp/ảnh đề cũ mà không đổi số liệu, thêm mã đề mới. Dùng cho mọi yêu cầu ra đề, soạn bài tập, ôn tập, dạy thêm, gia sư, "học sinh lớp X", "tạo đề chẵn lẻ", "in cho học sinh" — kể cả không nói rõ "bài tập"/"file", kể cả khi chỉ đưa ảnh/đề mẫu/SGK và yêu cầu giữ nguyên nội dung rồi xuất lại. Nội bộ gọi math-mcq (trắc nghiệm), math-essay (tự luận), math-knowledge (chương trình), math-solver-grader (kiểm chứng đáp án). KHÔNG dùng cho giáo án (math-lesson-plan) hay giải/chấm một bài lẻ không cần xuất file (math-solver-grader).'
---

# math-worksheet — phiếu bài tập & đề kiểm tra Toán

Đọc `../howls-core/SKILL.md` trước (quy trình 6 bước explore → draft → check → approval → artifact → verify, signature, schema, nguồn; bảng form chuẩn S-1…S-18 tại `../howls-core/references/quy-cach-tai-lieu.md`). Skill này là **người lắp ráp**: chốt khung tài liệu, gọi `../math-mcq` và `../math-essay` để soạn từng câu/bài, `../math-solver-grader` để kiểm chứng, rồi dựng file.

## Chốt khung (explore)

| Yếu tố | Mặc định |
|---|---|
| Cấp / lớp | Suy từ chủ đề; tra `../math-knowledge/references/chuong-trinh/<cap>.md` |
| Loại | "phiếu / bài tập / BTVN / đề cương" → `worksheet`; "đề kiểm tra / khảo sát / thi" → `exam` |
| Dạng câu | Phiếu: tự luận (thêm trắc nghiệm nếu người dùng nói). Đề kiểm tra theo `references/dinh-dang-de.md` mục "Ba loại đề": **15'** chỉ TN NB–TH bài vừa học; **45'** TN 16×0,25 + TL 6đ, 1–2 chương gần, có câu chặn điểm 10; **định kỳ** theo format hiện hành cả kì/nửa kì; THPT theo đề tốt nghiệp 2025 |
| Số bài | Phiếu 10 bài, 4 NB – 3 TH – 2 VD – 1 VDC, tăng dần, bài cuối có `hint` |
| Đáp án | File riêng `_DAP_AN.docx` cho cả phiếu lẫn đề (`"answers": "separate"`); chỉ để `inline` khi thầy nói rõ muốn đáp án chung file |
| Mã đề | Đề kiểm tra: mặc định 2 mã 01 (lẻ) / 02 (chẵn), nhiều hơn nếu được yêu cầu — cùng bộ câu, độ khó tương đương, chỉ xáo TN |
| Đầu trang | Theo form chuẩn S-1…S-18 (`../howls-core/references/quy-cach-tai-lieu.md`). Phiếu: một tiêu đề căn giữa (`title`), dòng họ tên (`student_line` mặc định có). Đề kiểm tra: tiêu đề · mã đề (nếu nhiều mã: `ĐỀ LẺ (Mã đề 01)`) · thời gian · Họ tên/Điểm (không có dòng môn); **không ghi tên chương/bài/phạm vi**; tự luận `Bài 1 (2đ):` + dòng chấm; TN có dòng "Chọn chữ cái … (N câu × p điểm = X điểm)" — script tự lo khi có `points`/`points_each` |
| Nguồn | **3 bậc, hết bậc trên mới xuống bậc dưới** (chi tiết: `../howls-core/references/nguyen-tac-ra-de.md` §1): ① tài liệu thầy đưa (đề mẫu, phiếu cũ, tài liệu tham khảo) — giữ nguyên văn, `source: "mau"` + `source_ref`; ② bài SGK — giữ dạng, cách hỏi, ngữ cảnh, **chỉ thay số liệu**, `source: "moi"` + `source_ref: "SGK … – tr. N – Bài X (đã thay số)"`; ③ tự soạn — ngữ cảnh cụ thể, **bắt buộc trình preview để thầy duyệt** (bỏ qua chỉ khi thầy nói rõ làm luôn). Thầy bảo giữ nguyên bài SGK ⇒ coi là bậc ① |

Chỉ hỏi khi thiếu thứ không đoán được; gộp thành một câu.

## Soạn (draft)

- Trắc nghiệm ⇒ theo `../math-mcq/SKILL.md` (nhiễu = lỗi thật, `solution` giải thích, script tự cân bằng A/B/C/D).
- Tự luận ⇒ theo `../math-essay/SKILL.md` (tính trước ra đề sau, ngữ cảnh cụ thể, lời giải đúng văn phong cấp: `../math-knowledge/references/loi-giai/`).
- Mỗi chủ đề một `section` (đề cương nhiều chủ đề); `numbering: "restart"` nếu muốn đánh số lại từng phần.
- Ký hiệu Việt: `3,5`; `12.000 đồng`; `×`, `:`; `km/giờ` (tiểu học) / `km/h` (THCS+); dấu trừ `−`. Phân số xếp tầng viết `{1/4}`, hỗn số `10{1/4}` (`../howls-core/references/schema.md` § Phân số xếp tầng); `3/4` không ngoặc vẫn in một dòng.

## Kiểm chứng (check) → trình duyệt (approval)

```bash
python ../math-solver-grader/scripts/math_verify.py check-json phieu.json
```

FAIL ⇒ giải lại bài đó, sửa đề hoặc lời giải, không sửa `check`. Rà `../howls-core/references/rubric-tu-cham.csv`. Rồi trình bản nháp trong chat: cấu trúc + bảng bài (số · nguồn `TL`/`SGK-đổi số`/`mới` · mức · đáp số) + điểm cần thầy quyết; chờ OK trừ khi được bảo làm luôn.

## Dựng file (artifact → verify)

```bash
python ../howls-core/scripts/build_docx.py phieu.json Phieu_BT_<chu_de>_L<lop>.docx
python ../howls-core/scripts/check_docx.py Phieu_BT_<chu_de>_L<lop>.docx --json phieu.json
python ../howls-core/scripts/check_docx.py Phieu_BT_<chu_de>_L<lop>_DAP_AN.docx --json phieu.json
```

Đề nhiều mã: `exam_codes` ⇒ `_DE_01`, `_DE_02`, `_DAP_AN` (bảng đáp án, phân bố nội dung, hướng dẫn giải từng mã, `scoring`). **Mã 02 phải khác mã 01 thật sự** — viết `variants["02"].sections` cùng ma trận (số câu, `unit`, `level`, `points`, dạng; tự luận giữ thứ tự độ khó) nhưng đổi số liệu và câu chữ/ngữ cảnh từng câu (VD hỏi "đúng" ↔ "sai", đổi tình huống); không câu nào trùng `text` với mã 01; mỗi câu có `check` riêng. Báo cáo: các file (kể cả `_DAP_AN.docx`), số bài theo bậc nguồn (tài liệu / SGK đổi số / tự soạn), kết quả verify, đã duyệt hay chưa; nhắc mở Word thật.

## Việc liên quan

- Phiếu → 3 mức phân hóa: `../math-lesson-plan/references/phan-hoa.md`.
- Giải / chấm một bài: `../math-solver-grader`. Giáo án: `../math-lesson-plan`.
