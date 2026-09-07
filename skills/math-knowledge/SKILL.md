---
name: math-knowledge
description: Kho kiến thức Toán tiếng Việt dùng chung cho các skill soạn tài liệu — bản đồ chương trình GDPT 2018 theo cấp (tiểu học lớp 1–5, THCS 6–9, THPT 10–12, đại học đại cương), bảng tra dạng toán theo mạch (số học – đại số, hình học, giải tích, thống kê – xác suất) với các bước giải, công thức, lỗi thường gặp, cách trình bày lời giải đúng chuẩn từng cấp, và ngân hàng ngữ cảnh Việt Nam. Đọc skill này bất cứ khi nào cần biết học sinh lớp X đã học gì / chưa học gì, tên dạng toán chuẩn theo SGK, cách giải một dạng, cách trình bày lời giải (Bài giải / Đáp số, Vậy…, chứng minh có căn cứ, bảng biến thiên), số liệu thực tế cho bài lời văn — kể cả khi người dùng chỉ hỏi "lớp 7 học gì", "đề này có vượt chương trình không", "dạng này giải thế nào". Các skill math-mcq, math-essay, math-worksheet, math-lesson-plan, math-solver-grader đều tra ở đây.
---

# math-knowledge — kiến thức Toán dùng chung

Skill này không tạo tài liệu; nó là nơi tra cứu để các skill khác **không vượt lớp, gọi đúng tên dạng, giải đúng cách, trình bày đúng chuẩn**. Mọi nội dung lấy theo SGK Kết nối tri thức (GDPT 2018); ba bộ sách khác nhau chút thứ tự chương nhưng nội dung theo lớp giống nhau. Khi nguồn khác mâu thuẫn với SGK ⇒ theo SGK.

## Chọn file theo câu hỏi

| Cần biết | Đọc |
|---|---|
| Lớp X đã học gì / chưa học gì; dạng trọng tâm dạy thêm; bẫy vượt lớp | `references/chuong-trinh/tieu-hoc.md` (1–5) · `thcs.md` (6–9) · `thpt.md` (10–12) · `dai-hoc.md` |
| Dạng toán này giải thế nào, công thức, lỗi hay gặp, ví dụ mẫu | `references/dang-toan/INDEX.md` → `so-hoc-dai-so.md` · `hinh-hoc.md` · `giai-tich.md` · `thong-ke-xac-suat.md` |
| Viết lời giải mẫu đúng văn phong cấp học | `references/loi-giai/tieu-hoc.md` · `thcs.md` · `thpt.md` · `dai-hoc.md` |
| Tên, địa danh, giá cả, vận tốc, kích thước thật cho bài lời văn | `references/ngu-canh.md` |

Cách đọc tiết kiệm: mở đúng file cấp/mạch, tìm mục lớp hoặc mã dạng (D5.2, T12.3…) trong `INDEX.md`, không đọc cả kho.

## Ba lỗi phổ biến mà kho này ngăn

1. **Vượt lớp**: phương trình/ẩn x ở tiểu học; số âm trước lớp 6; tổng–tỉ ở lớp 4 (thuộc lớp 5); dấu hiệu chia hết ở lớp 4 (thuộc lớp 6); quy tắc chuyển vế gọi tên ở lớp 6 (lớp 7); Pythagore học kì I lớp 8 (tập 2); số phức (không còn trong chương trình 2018).
2. **Sai tên dạng / thuật ngữ**: "Tìm hai số khi biết tổng và tỉ số của hai số đó" (không phải "bài toán tỉ lệ"); "hệ thức lượng trong tam giác vuông"; "tứ phân vị"; "biến cố độc lập".
3. **Sai văn phong**: tiểu học phải có câu lời giải + phép tính + đơn vị trong ngoặc + `Đáp số:`; THCS kết bằng `Vậy …`; THPT có điều kiện xác định, ⇔, họ nghiệm `k ∈ ℤ`; chứng minh hình có căn cứ trong ngoặc.

## Cập nhật kho

Thêm dạng mới vào đúng file mạch + một dòng trong `INDEX.md` (mã dạng: D<lớp>.<n> tiểu học/THCS; A/H/G/T<lớp>.<n> = đại số / hình học / giải tích / thống kê–xác suất THPT; U.<n> đại học — quy ước trong INDEX.md). Mỗi dạng đủ 6 mục: tên chuẩn · nhận dạng · các bước · công thức nhanh · ví dụ có lời giải (số đã kiểm bằng sympy) · 2 lỗi thường gặp. Bản gốc trước khi tách nằm ở `_archive/` (chỉ để đối chiếu, không tra).
