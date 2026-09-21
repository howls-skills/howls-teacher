---
name: math-mcq
description: Soạn câu hỏi trắc nghiệm Toán tiếng Việt đúng chuẩn đề Việt Nam (lớp 1–12 và đại học đại cương) — trắc nghiệm 4 phương án một đáp án, đúng/sai 4 ý, trả lời ngắn; phương án nhiễu là lỗi thật của học sinh; cân bằng đáp án A/B/C/D; lấy câu từ tài liệu/đề mẫu giữ nguyên nội dung, câu SGK thì giữ dạng và chỉ thay số; lời giải ghi vì sao nhiễu sai. Dùng skill này khi người dùng nhắc "trắc nghiệm", "câu hỏi 4 đáp án", "đúng sai", "trả lời ngắn", "ma trận đề", "phương án nhiễu", "ngân hàng câu hỏi", "câu hỏi kiểm tra nhanh", hoặc khi math-worksheet / math-lesson-plan cần phần trắc nghiệm. Không dùng cho bài tự luận (math-essay) hay để lắp cả tài liệu (math-worksheet).
---

# math-mcq — soạn câu trắc nghiệm Toán

Đọc `../howls-core/SKILL.md` (quy trình, schema, nguồn) và tra `../math-knowledge` (chương trình lớp, dạng toán, ngữ cảnh) trước. Skill này chỉ lo **chất lượng từng câu trắc nghiệm**; ghép câu thành đề/phiếu là việc của `../math-worksheet`.

## Điều gì làm một câu trắc nghiệm Toán tốt

- **Stem** một ý, đủ dữ kiện, đúng cấp lớp (tra `math-knowledge/references/chuong-trinh/`), có ngữ cảnh cụ thể nếu là bài lời văn.
- **Đáp án đúng** đã tính trước, đẹp theo cấp, có `check`.
- **Ba phương án nhiễu = ba lỗi có tên** (quên đổi đơn vị, cộng thay trừ số phần, sai dấu chuyển vế, quên điều kiện, dùng công thức dạng khác…). Trong `solution` ghi vì sao từng nhiễu sai — thầy dùng để chữa bài. Nhiễu cùng loại, cùng đơn vị, độ dài tương đương; số thì xếp tăng dần; không "tất cả/không có đáp án trên".
- **Phân bố A/B/C/D**: không phải lo khi viết — `build_docx.py` tự hoán vị phương án để rải đều (kể cả câu mẫu), trừ câu `fixed_options: true` (ví dụ phương án "Cả A và B").
- **Phân số trong phương án** viết `{1/4}`, hỗn số `10{1/4}` ⇒ in xếp tầng (`../howls-core/references/schema.md` § Phân số xếp tầng); script đo độ rộng hiển thị nên 4 phương án phân số vẫn xếp một dòng. Riêng `check` vẫn viết `1/4`.
- **Nguồn theo 3 bậc** (chi tiết: `../howls-core/references/nguyen-tac-ra-de.md` §1): ① câu từ tài liệu/đề mẫu thầy đưa — giữ nguyên stem và 4 phương án, `source: "mau"` + `source_ref`; ② câu SGK — giữ dạng, cách hỏi, ngữ cảnh, **chỉ thay số**, rồi **dựng lại 4 phương án** (nhiễu = lỗi thật theo số mới), `source: "moi"` + `source_ref … (đã thay số)`; ③ tự soạn. Bậc nào cũng tự giải lại và `check`; câu mẫu có 2 đáp án đúng hoặc không có đáp án ⇒ báo ở bước approval, không tự sửa.

Chi tiết kỹ thuật (bảng lỗi → nhiễu theo dạng, ba định dạng theo cấp, ma trận mức độ, ví dụ JSON): `references/trac-nghiem.md`.

## Ba định dạng và khi nào dùng

| Định dạng | JSON `kind` | Cấp |
|---|---|---|
| 4 phương án, 1 đúng | `mcq` (`options` 4 chuỗi, `answer` chữ cái) | mọi cấp |
| Đúng / Sai 4 ý (một ngữ cảnh, ý leo mức) | `truefalse` (`statements` 4 ý, mỗi ý `answer` true/false) | lớp 6 trở lên; đề tốt nghiệp THPT 2025 |
| Trả lời ngắn (một giá trị số, quy ước làm tròn) | `fill` (`text` có chỗ chấm, `answer`) | lớp 6 trở lên; THPT |

## Quy trình cho một lô câu

1. Chốt ma trận: số câu × mức (NB/TH/VD/VDC) × đơn vị kiến thức (`unit`) — mặc định `references/trac-nghiem.md` mục ma trận.
2. Với mỗi câu: chọn dạng (tra `dang-toan/INDEX.md`) → tính đáp án → viết stem → sinh 3 nhiễu từ 3 lỗi → viết `solution` (đáp án + vì sao nhiễu sai) → `check`.
3. `python ../math-solver-grader/scripts/math_verify.py check-json <file>` toàn PASS.
4. Trả về JSON `sections[{kind, problems}]` cho skill gọi, hoặc trình bản nháp (bảng: số · mức · unit · stem rút gọn · đáp án) nếu làm việc trực tiếp với người dùng.

## Việc liên quan

- Kiểm tra một đề trắc nghiệm có sẵn (câu nào 2 đáp án đúng, nhiễu yếu, lệch chương trình): giải từng câu bằng `../math-solver-grader`, đối chiếu chương trình, báo cáo dạng bảng.
- Đổi câu tự luận thành trắc nghiệm: lấy đáp số làm đáp án, ba lỗi thường gặp của dạng đó (trong `dang-toan/`) làm nhiễu.
