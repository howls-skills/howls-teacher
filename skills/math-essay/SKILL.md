---
name: math-essay
description: Soạn bài tập tự luận Toán tiếng Việt (lớp 1–12 và đại học đại cương) — bài tính toán, bài toán lời văn có ngữ cảnh cụ thể, bài chứng minh, bài thực tế/mô hình hóa; tính trước ra đề sau, leo thang độ khó NB→TH→VD→VDC, chia ý a) b) c) và điểm, lời giải mẫu đúng văn phong từng cấp (Bài giải / Đáp số, lập phương trình 5 bước, chứng minh có căn cứ, bảng biến thiên), kiểm chứng đáp án bằng script. Dùng skill này khi người dùng nhắc "bài tự luận", "bài toán có lời văn", "bài tập vận dụng", "bài chứng minh", "thêm bài tương tự", "bài khó hơn", "bài về nhà", "ra bài tập", hoặc khi math-worksheet / math-lesson-plan cần phần tự luận. Không dùng cho trắc nghiệm (math-mcq) hay để lắp cả tài liệu (math-worksheet).
---

# math-essay — soạn bài tự luận Toán

Đọc `../howls-core/SKILL.md` (quy trình, schema, nguồn, ngữ cảnh cụ thể) và tra `../math-knowledge` trước. Skill này lo **chất lượng từng bài tự luận và lời giải mẫu**; ghép thành phiếu/đề/giáo án là việc của `../math-worksheet` và `../math-lesson-plan`.

## Bốn kiểu bài và cấp dùng

| Kiểu | Đặc trưng | Cấp |
|---|---|---|
| Tính toán / biến đổi | tính giá trị, rút gọn, tìm x, giải PT | mọi cấp; không cần ngữ cảnh |
| Lời văn có ngữ cảnh | ai – ở đâu – để làm gì – số liệu thật (`math-knowledge/references/ngu-canh.md`) | tiểu học (1–3 bước, có Tóm tắt), THCS (lập PT), THPT (tối ưu, xác suất) |
| Chứng minh | hình học có căn cứ, đẳng thức/bất đẳng thức, quy nạp | THCS trở lên |
| Thực tế / mô hình hóa | dữ liệu đời sống, cần chọn mô hình, làm tròn theo yêu cầu | THPT, đại học |

## Cách viết một bài

1. **Xác định dạng** (tra `dang-toan/INDEX.md`) và mức (NB/TH/VD/VDC).
2. **Tính trước – ra đề sau**: chọn đáp số đẹp theo cấp (bảng trong `references/tu-luan.md`), dựng ngược dữ kiện, kiểm tra hợp lý thực tế.
3. **Viết đề**: đủ dữ kiện, không thừa, một cách hiểu; lời văn có ngữ cảnh cụ thể; ý nhỏ `parts` a) b) c) tăng dần và ý sau dùng kết quả ý trước; `points` nếu là đề kiểm tra; `hint` cho bài thử thách (gợi hướng, không lộ bước then chốt).
4. **Lời giải mẫu** đúng văn phong cấp: `math-knowledge/references/loi-giai/<cap>.md`. Trong JSON, `solution` là danh sách dòng; dòng phép tính bắt đầu bằng 2 khoảng trắng; kết `Đáp số:` (tiểu học) / `Vậy …` (THCS trở lên).
5. **`check`** cho mọi bài có tính toán: lời văn = dãy phép tính `"a == b"`; phương trình = `"pt ; x=nghiệm"`; chứng minh thuần thì ghi lý do không có `check` trong báo cáo.
6. **Nguồn theo 3 bậc**: bài từ tài liệu/đề mẫu thầy đưa — giữ nguyên văn, không đổi số liệu, `source: "mau"` + `source_ref`; thiếu thì lấy bài SGK — giữ dạng, cách hỏi, ngữ cảnh, **chỉ thay số liệu**, `source: "moi"` + `source_ref … (đã thay số)`; thiếu nữa mới tự soạn. Chi tiết: `../howls-core/references/nguyen-tac-ra-de.md` §1.

Chi tiết (bảng đáp số đẹp, ví dụ leo 4 mức, ví dụ JSON tiểu học / THCS / THPT): `references/tu-luan.md`.

## Leo thang độ khó trong một bộ bài

Từ một bài gốc: **thêm bước gián tiếp** (cho nửa chu vi thay vì tổng) → **ẩn dữ kiện** (cho trung bình cộng) → **đổi trạng thái** ("sau khi bán 30 kg thì…") → **ghép hai dạng** (tổng–tỉ rồi phần trăm). Mỗi bậc vẫn đáp số đẹp và vẫn trong chương trình lớp.

## Việc liên quan

- **Thêm bài tương tự**: giữ dạng + mức, đổi số liệu và ngữ cảnh, đáp số đẹp, vẫn `check`.
- **Đổi trắc nghiệm ↔ tự luận**: `../math-mcq`.
- **Giải/chấm bài học sinh gửi**: `../math-solver-grader`.
