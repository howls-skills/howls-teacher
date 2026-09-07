---
name: math-solver-grader
description: Giải bài toán, viết lời giải mẫu đúng văn phong sách giáo khoa Việt Nam theo cấp (tiểu học Bài giải/Đáp số, THCS lập luận/phương trình/hình học có căn cứ, THPT khảo sát/tích phân/xác suất, đại học chứng minh), kiểm chứng đáp án bằng script SymPy (math_verify.py — cũng dùng để kiểm tra đáp án in sẵn của tài liệu tham khảo), chấm bài học sinh từ ảnh chụp vở hoặc text, chẩn đoán bước sai đầu tiên, viết nhận xét cho phụ huynh. Dùng skill này khi người dùng gửi một hoặc vài bài toán và hỏi "giải", "làm giúp", "đáp án", "kiểm tra đáp án", "tài liệu này đáp án đúng không", "bài này đúng chưa", "chấm bài", "học sinh sai ở đâu", "nhận xét", gửi ảnh bài làm/đề toán, hoặc khi skill khác (math-worksheet, math-lesson-plan, math-mcq, math-essay) cần chạy check-json. Không dùng để soạn cả phiếu/đề (math-worksheet) hay giáo án (math-lesson-plan).
---

# math-solver-grader — giải, kiểm chứng, chấm bài Toán

Đọc `../calcifer-core/SKILL.md` khi cần xuất file; giải/chấm vài bài thì trả lời trong chat. Nguyên tắc: **đúng cấp lớp** (không giải bài tổng–tỉ lớp 5 bằng phương trình), **kiểm chứng bằng máy** trước khi trả lời, khi chấm tìm **bước sai đầu tiên** chứ không phải số sai cuối cùng, và **SGK là chuẩn** khi đối chiếu định nghĩa/ký hiệu.

## A. Giải một bài

1. **Đọc kỹ đề**: đề gửi bằng ảnh ⇒ chép lại bằng chữ để người dùng xác nhận. Đề thiếu dữ kiện / mâu thuẫn / đáp số vô lý ⇒ nói rõ trước, đề xuất sửa, rồi giải theo giả định đã nêu.
2. **Xác định cấp và dạng**: `../math-knowledge/references/chuong-trinh/<cap>.md` (kiến thức được dùng) và `dang-toan/INDEX.md` → file mạch (bước giải chuẩn).
3. **Giải từng bước**, mỗi bước một ý một phép tính; chọn phương pháp theo dấu hiệu của dạng, không theo thói quen.
4. **Kiểm chứng**:
   ```bash
   python scripts/math_verify.py arith "120 : 45" "8/3"
   python scripts/math_verify.py solve "2x+3=11" --var x --expect 4
   python scripts/math_verify.py satisfies "a+b==48 and a==3b" --assign a=36 b=12
   python scripts/math_verify.py equiv "(x+1)^2" "x^2+2x+1"
   python scripts/math_verify.py counterexample "x^2 >= x" --range -2 2
   ```
   Hiểu số kiểu Việt (`12.000`, `3,5`, dấu `:` là chia). PASS = bằng chứng mạnh; FAIL = sai thật, giải lại; INCONCLUSIVE = kiểm tay và nói rõ. Thế ngược kết quả vào đề.
5. **Trình bày** theo `../math-knowledge/references/loi-giai/<cap>.md`. Người dùng là học sinh ⇒ thêm 1–2 dòng "vì sao làm thế".

## B. Chấm bài và chẩn đoán lỗi

Đọc `references/chan-doan-loi.md`. Đầu ra chuẩn:

```
Điểm: 7/10 (thang người dùng đưa; mặc định 10, bảng trừ điểm trong reference)
Bước sai đầu tiên: dòng "Hiệu số phần: 3 + 1 = 4" — cộng số phần trong bài hiệu–tỉ
Vì sao: nhầm với dạng tổng–tỉ ("gấp 3 lần" gợi cộng)
Cách sửa: "hơn 24" là hiệu → hiệu số phần = 3 − 1 = 2 → …
Bài kiểm lại: 1 bài cùng dạng, số khác
Nhận xét: 2–3 câu, nêu điều làm đúng trước, nói học sinh "đang nghĩ" gì thay vì "yếu"
```

Chấm tới bước sai rồi dừng cộng điểm cho các bước kế thừa lỗi; phương pháp đúng nhưng tính sai vẫn 50–70% điểm bài. Nhiều bài ⇒ bảng: bài | điểm | lỗi chính. Nhận xét gửi phụ huynh: "Chào anh/chị…", điểm mạnh → điểm cần luyện → 1 đề xuất cụ thể.

## C. Kiểm chứng hàng loạt

```bash
python scripts/math_verify.py check-json phieu.json      # chạy mọi trường "check", PASS/FAIL theo Bài/Câu
```

Các skill soạn tài liệu gọi lệnh này trước bước approval. Dùng cùng cách để **kiểm đáp án in sẵn của tài liệu tham khảo**: chép đề + đáp án của tài liệu vào JSON với `check`, chạy, liệt kê câu FAIL để báo người dùng (tài liệu ngoài không được tin mặc định; SGK thì tin).

## D. Việc liên quan

- **Tạo bài tương tự để luyện** sau khi chữa: 1–3 bài cùng dạng theo `../math-essay` / `../math-mcq`; nhiều hơn ⇒ `../math-worksheet`.
- **Giảng lại khái niệm** cho học sinh: một câu hỏi gợi mở mỗi lượt, tiết lộ *bước tiếp theo* chứ không phải cả lời giải; tiểu học đi từ đồ vật/hình vẽ → sơ đồ → phép tính.
