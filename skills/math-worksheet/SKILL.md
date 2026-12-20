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
| Số bài | Phiếu: **70–80% bài cơ bản** (cùng độ khó bài tập SGK của bài đó), còn lại nâng cao; mỗi Dạng xếp dễ → khó (CB trước NC, NB → TH → VD → VDC) — `../howls-core/references/nguyen-tac-ra-de.md` §5. Phiếu lẻ không nói số bài ⇒ ~10 bài; bài cuối có `hint` |
| Đáp án | File riêng `_DAP_AN.docx` cho cả phiếu lẫn đề (`"answers": "separate"`); chỉ để `inline` khi thầy nói rõ muốn đáp án chung file |
| Mã đề | Đề kiểm tra: mặc định 2 mã 01 (lẻ) / 02 (chẵn), nhiều hơn nếu được yêu cầu — cùng bộ câu, độ khó tương đương, chỉ xáo TN |
| Đầu trang | Theo form chuẩn S-1…S-18 (`../howls-core/references/quy-cach-tai-lieu.md`). Phiếu: một tiêu đề căn giữa (`title`), dòng họ tên (`student_line` mặc định có); **không** dòng phụ đề kiểu "Toán 6 – Kết nối tri thức – Bài 9" (không đặt `subtitle`), **không** tóm tắt lý thuyết (không đặt `notes`, `problems_title`). Phiếu có cả trắc nghiệm và tự luận ⇒ hai mục `A. Trắc nghiệm` / `B. Tự luận` bằng khoá section `part`, các Dạng là mục con (`../howls-core/references/schema.md` § `part`). Đề kiểm tra: tiêu đề · mã đề (nếu nhiều mã: `ĐỀ LẺ (Mã đề 01)`) · thời gian · Họ tên/Điểm (không có dòng môn); **không ghi tên chương/bài/phạm vi**; tự luận `Bài 1 (2đ):` + dòng chấm; TN có dòng "Chọn chữ cái … (N câu × p điểm = X điểm)" — script tự lo khi có `points`/`points_each` |
| Nguồn | **3 bậc, hết bậc trên mới xuống bậc dưới** (chi tiết: `../howls-core/references/nguyen-tac-ra-de.md` §1): ① tài liệu thầy đưa (đề mẫu, phiếu cũ, tài liệu tham khảo) — giữ nguyên văn, `source: "mau"` + `source_ref`; ② bài SGK — giữ dạng, cách hỏi, ngữ cảnh, **chỉ thay số liệu**, `source: "moi"` + `source_ref: "SGK … – tr. N – Bài X (đã thay số)"`; ③ tự soạn — ngữ cảnh cụ thể, **bắt buộc trình preview để thầy duyệt** (bỏ qua chỉ khi thầy nói rõ làm luôn). Thầy bảo giữ nguyên bài SGK ⇒ coi là bậc ① |

Chỉ hỏi khi thiếu thứ không đoán được; gộp thành một câu. Thầy muốn đầu ra LaTeX (.tex + PDF) thay cho .docx ⇒ soạn như skill này, dựng file theo `../math-latex/SKILL.md`.

## Soạn (draft)

- Trắc nghiệm ⇒ theo `../math-mcq/SKILL.md` (nhiễu = lỗi thật, `solution` giải thích, script tự cân bằng A/B/C/D).
- Tự luận ⇒ theo `../math-essay/SKILL.md` (tính trước ra đề sau, ngữ cảnh cụ thể, lời giải đúng văn phong cấp: `../math-knowledge/references/loi-giai/`).
- Mỗi chủ đề một `section` (đề cương nhiều chủ đề); `numbering: "restart"` nếu muốn đánh số lại từng phần.
- Ký hiệu Việt: `3,5`; `12.000 đồng`; `×`, `:`; `km/giờ` (tiểu học) / `km/h` (THCS+); dấu trừ `−`. Phân số xếp tầng viết `{1/4}`, hỗn số `10{1/4}` (`../howls-core/references/schema.md` § Phân số xếp tầng); `3/4` không ngoặc vẫn in một dòng.

## Kiểm chứng (check) → trình duyệt (approval)

```bash
python ../math-solver-grader/scripts/math_verify.py check-json _build/phieu.json
```

FAIL ⇒ giải lại bài đó, sửa đề hoặc lời giải, không sửa `check`. Rà `../howls-core/references/rubric-tu-cham.csv`. Rồi trình bản nháp trong chat: cấu trúc + bảng bài (số · nguồn `TL`/`SGK-đổi số`/`mới` · mức · đáp số) + điểm cần thầy quyết; chờ OK trừ khi được bảo làm luôn.

## Dựng file (artifact → verify)

```bash
python ../howls-core/scripts/build_docx.py _build/phieu.json Phieu_BT_<chu_de>_L<lop>.docx
python ../howls-core/scripts/check_docx.py Phieu_BT_<chu_de>_L<lop>.docx --json _build/phieu.json
python ../howls-core/scripts/check_docx.py Phieu_BT_<chu_de>_L<lop>_DAP_AN.docx --json _build/phieu.json
```

Đề nhiều mã: `exam_codes` ⇒ `_DE_01`, `_DE_02`, `_DAP_AN` (bảng đáp án, phân bố nội dung, hướng dẫn giải từng mã, `scoring`). **Mã 02 phải khác mã 01 thật sự** — viết `variants["02"].sections` cùng ma trận (số câu, `unit`, `level`, `points`, dạng; tự luận giữ thứ tự độ khó) nhưng đổi số liệu và câu chữ/ngữ cảnh từng câu (VD hỏi "đúng" ↔ "sai", đổi tình huống); không câu nào trùng `text` với mã 01; mỗi câu có `check` riêng. Báo cáo: các file (kể cả `_DAP_AN.docx`), số bài theo bậc nguồn (tài liệu / SGK đổi số / tự soạn), kết quả verify, đã duyệt hay chưa; nhắc mở Word thật.

## Chỉnh sửa phiếu đã có (bản v2)

Thầy muốn chỉnh một phiếu đã soạn xong (đã phát / đã in) — vd chưa đạt 70–80% bài cơ bản:

1. **Giữ nguyên file cũ** (JSON, .docx). Tạo bản mới cùng thư mục, thêm hậu tố `_v2` (`_build/Phieu_BT_<chu_de>_L<lop>_v2.json` → `.docx`, `_DAP_AN.docx`; không xuất PDF); giáo án đi kèm cần đổi theo ⇒ `_build/GA_<chu_de>_L<lop>_v2.json`.
2. **Soát lại phân loại** CB/NC từng bài của phiếu cũ theo `../howls-core/references/nguyen-tac-ra-de.md` §5.1 (đối chiếu bài SGK cụ thể) trước khi thêm — phân loại sai làm thêm thừa bài.
3. **Giữ mọi bài cũ**, nội dung không đổi; chỉ **thêm** bài (không bớt) cho đến khi CB đạt 70–80%. Nguồn bài thêm theo `nguyen-tac-ra-de.md` §1 (tài liệu thầy → SGK đổi số → tự soạn), không trùng bài đã có và không trùng ví dụ mẫu trong giáo án.
4. Chèn bài mới đúng vị trí dễ → khó trong Dạng (`nguyen-tac-ra-de.md` §5.2); thứ tự tương đối của bài cũ chỉ đổi khi cần để bài CB đứng trước bài NC.
5. Áp bố cục phiếu hiện hành (không `notes`, không `subtitle`, `part` A/B), build + `check_docx` + `math_verify.py check-json`; báo cáo %CB cũ → sau soát → v2 và danh sách bài thêm (nguồn, bậc, bài SGK tương ứng).

Vòng sửa ngay trong lần soạn (thầy góp ý trước khi chốt) vẫn ghi đè và copy JSON cũ vào `_build/v1/`.

## Việc liên quan

- Phiếu → 3 mức phân hóa: `../math-lesson-plan/references/phan-hoa.md`.
- Giải / chấm một bài: `../math-solver-grader`. Giáo án: `../math-lesson-plan`.
