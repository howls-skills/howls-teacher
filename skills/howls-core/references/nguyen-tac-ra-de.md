# Nguyên tắc soạn nội dung (mọi môn)

## 1. Nguồn: tin gì, kiểm gì

Người dùng thường chỉ vào nguồn: SGK (PDF), phiếu năm trước, đề trường khác, tài liệu mua ngoài, ảnh chụp. Mỗi loại có độ tin cậy khác nhau và tài liệu tạo ra phải nói rõ lấy từ đâu.

| Nguồn | Độ tin | Cách dùng |
|---|---|---|
| **SGK hiện hành** (Kết nối tri thức, Chân trời, Cánh diều) và SGV | **Chuẩn tuyệt đối** về định nghĩa, thuật ngữ, ký hiệu, phạm vi kiến thức của lớp, cách trình bày | Khi tài liệu khác mâu thuẫn với SGK ⇒ theo SGK. Bài lấy từ SGK: giữ dạng và ngữ cảnh, **thay số liệu**; `source: "moi"`, `source_ref: "SGK Toán 5 KNTT tập 2, tr. 12, Bài 2 (đã thay số)"` |
| Đề/phiếu của chính thầy (năm trước, lớp khác) | Cao — nhưng vẫn giải lại | Giữ nguyên văn; `source_ref: "<tên file> – Bài N"`; đáp án cũ nếu có thì đối chiếu |
| Tài liệu tham khảo ngoài (sách bài tập, đề sưu tầm, tài liệu mua, web) | **Phải kiểm** | Trước khi đưa vào: giải lại + `check`; đối chiếu kiến thức có vượt lớp / lệch thuật ngữ SGK không; câu có 2 đáp án đúng, số liệu vô lý, đáp án in sẵn sai ⇒ **báo người dùng**, không chép theo và không sửa im lặng |
| Ảnh chụp đề / vở | Trung bình (OCR bằng mắt) | Chép lại đề bằng chữ, đưa người dùng xác nhận đọc đúng trước khi làm tiếp |

Quy trình explore nguồn: (1) `python scripts/extract_text.py <file>` cho docx/pdf/txt, ảnh đọc bằng Read; thư mục nhiều file ⇒ liệt kê và chọn theo yêu cầu; (2) tóm tắt nguồn có gì (số bài, dạng, mức, phần nào đọc không được); (3) đối chiếu với chương trình môn (reference `<mon>-knowledge`); (4) ghi lại mọi điểm nghi ngờ để nêu ở bước approval. Việc "phân tích – tổng hợp – xây dựng" từ nguồn nghĩa là: dạng toán, thuật ngữ, thứ tự và mức độ lấy theo nguồn; số liệu và ngữ cảnh mới chỉ khi được phép — trừ bài lấy từ SGK, luôn thay số (xem dưới).

### Thứ tự ưu tiên nguồn bài tập

Dùng hết bậc trên mới xuống bậc dưới, xét theo **từng Dạng / từng mức độ** (không phải cả tài liệu).

| Bậc | Nguồn | Cách dùng | JSON |
|---|---|---|---|
| 1 | Tài liệu thầy đưa (đề mẫu, phiếu cũ, sách tham khảo) | Giữ **nguyên văn** (tài liệu ngoài vẫn giải lại + `check`) | `source: "mau"` + `source_ref` |
| 2 | Bài trong SGK | Giữ dạng, cách hỏi, ngữ cảnh; **chỉ thay số liệu**, tính trước để đáp số đẹp, có `check` | `source: "moi"` + `source_ref: "SGK … – tr. N – Bài X (đã thay số)"` |
| 3 | Tự soạn | Ngữ cảnh cụ thể (mục 3); preview cho thầy duyệt trước khi dựng file | `source: "moi"` |

- Ngoại lệ: thầy nói rõ "giữ nguyên bài SGK" hoặc đưa chính trang SGK làm đề mẫu ⇒ coi như bậc 1 (lời thầy thắng).
- SGK vẫn là **chuẩn tuyệt đối về lý thuyết** (định nghĩa, ký hiệu, phạm vi) — thay số chỉ áp cho bài tập.
- Câu trắc nghiệm SGK thay số ⇒ dựng lại phương án nhiễu theo số mới (nhiễu = lỗi thật).
- Bảng approval ghi bậc nguồn của từng bài: `TL` / `SGK-đổi số` / `mới`.
- Bài bổ sung **không được trùng** bài đã có trong phiếu, cũng **không trùng ví dụ mẫu trong giáo án** đi kèm (học sinh đã được chữa) — đối chiếu cả hai trước khi chọn.

## 2. Bám đề mẫu khi người dùng đưa mẫu

Ba chế độ, chọn theo lời người dùng, mặc định là **giữ nguyên**:

| Người dùng nói | Chế độ | Làm gì |
|---|---|---|
| "giữ nguyên", "dùng đề này", "theo file", hoặc chỉ đưa file không nói gì | **giữ nguyên** | Chép **nguyên văn** từng bài (số liệu, thứ tự, cách hỏi), chỉ sửa lỗi chính tả rõ ràng. `source: "mau"` + `source_ref` |
| "bám sát", "tương tự", "cùng dạng" | **bám sát** | Giữ dạng, cấu trúc, mức độ; đổi số liệu và ngữ cảnh. `source: "moi"` (có thể ghi `source_ref` là bài gốc để thầy đối chiếu) |
| "tự ra", "soạn mới", không có mẫu | **tự do** | Soạn theo reference môn |

- Chỉ khi **mẫu ít hơn số cần** mới bổ sung: lấy bài SGK thay số (bậc 2) trước, hết mới tự soạn (bậc 3); bài thêm đặt **sau** các bài mẫu cùng mức, `source: "moi"` ⇒ đáp án in "(bài bổ sung)".
- Câu trắc nghiệm mẫu: giữ stem và nội dung phương án; script tự hoán vị vị trí phương án để đáp án rải đều A/B/C/D (thầy yêu cầu), trừ câu đặt `fixed_options`.
- Trong báo cáo ghi rõ: "Giữ nguyên N bài từ <nguồn>, bổ sung M bài mới (Bài x–y)".

## 3. Bài tự soạn phải có ngữ cảnh cụ thể

Bài "Một người đi từ A đến B…" đọc là biết máy sinh; học sinh không hình dung được, phụ huynh không tin. Bài có bối cảnh thật giúp học sinh dịch từ đời sống sang phép toán — chính là kỹ năng cần dạy.

Checklist cho **mỗi** bài lời văn tự soạn:
- [ ] **Ai**: nhân vật có tên Việt (bạn Minh, cô Hoa, bác Tư) hoặc chủ thể cụ thể (lớp 5B, xưởng bánh nhà bác Ba).
- [ ] **Ở đâu / khi nào**: địa danh hoặc tình huống nhận ra được (chợ Bến Thành, tuyến Hà Nội – Hải Phòng, dịp Tết).
- [ ] **Để làm gì**: mục đích tự nhiên của phép tính (đủ tiền không, kịp giờ tàu không, lát hết sân không).
- [ ] **Số liệu thật** trong khoảng hợp lý (Toán: `math-knowledge/references/ngu-canh.md`).
- [ ] Đáp số hợp thực tế (không 2,5 người; không ô tô 200 km/giờ; không vở giá 8.350 đồng).

Bài thuần kỹ năng (tính nhanh, tìm x, rút gọn) không cần ngữ cảnh — đừng gượng ép. Một phiếu 10 bài nên có ≥ 4 bài lời văn có ngữ cảnh.

- ✗ "Một hình chữ nhật có chiều dài 12 m, chiều rộng 8 m. Tính diện tích."
- ✓ "Sân bóng mini của trường Tiểu học Lê Lợi là hình chữ nhật dài 12 m, rộng 8 m. Nhà trường muốn trải cỏ nhân tạo toàn bộ sân. Hỏi cần bao nhiêu mét vuông cỏ?"

## 4. Tính trước, ra đề sau

Chọn đáp số đẹp phù hợp cấp học rồi dựng ngược đề. Tiểu học: số tự nhiên hoặc thập phân tròn; THCS: phân số tối giản, căn đơn giản; THPT: chấp nhận vô tỉ nếu đề yêu cầu làm tròn. Mỗi bài có tính toán phải có `check` để máy chạy — Claude nhẩm sai nhiều hơn tưởng, và một đáp số sai làm mất niềm tin vào cả tài liệu. `check` FAIL ⇒ sửa **đề hoặc lời giải**, không sửa `check`.

## 5. Độ khó và số lượng

### 5.1 Phiếu bài tập: 70–80% bài cơ bản

Mọi phiếu bài tập (phiếu lẻ, BTVN, phiếu kèm giáo án, phiếu luyện tập chương) có **70–80% bài cơ bản** trên tổng số câu/bài; phần còn lại là bài nâng cao. Đếm mỗi câu trắc nghiệm là 1, mỗi bài tự luận (kể cả có ý a, b, c) là 1.

| Loại | Khi nào | Ghi chú |
|---|---|---|
| **Cơ bản (CB)** | Có bài tập SGK **cùng dạng** của bài đó (hoặc của chương, với phiếu luyện tập chương) **và** số bước suy luận ≤ bài SGK đó **và** số liệu / biến đổi không phức tạp hơn rõ rệt. Câu TN nhận biết / thông hiểu trực tiếp định nghĩa, quy tắc; bài thực tế giống ngữ cảnh SGK chỉ đổi số | Ghi được bài SGK tương ứng cụ thể (vd "2.14 tr.37", "Vận dụng tr.36") |
| **Nâng cao (NC)** | Dạng không có trong bài tập SGK; thêm ≥ 1 bước suy luận so với bài SGK gần nhất; ghép kiến thức nhiều bài; tìm x / chứng minh / biện luận vượt SGK; số liệu lớn hoặc biến đổi dài bất thường; Dạng `n*.` (trừ khi giống hệt một bài SGK) | Nói được cụ thể vượt SGK ở đâu |

- Phân loại bằng cách **đọc từng bài và đối chiếu với bài tập SGK cụ thể** (`_build/nguon_*.md` hoặc trang SGK). **Không suy từ nhãn `level`**: bài TH vẫn có thể vượt SGK, bài VD vẫn có thể đúng mức SGK. Bài có nhiều ý xếp theo ý khó nhất.
- Thiếu CB ⇒ **thêm** bài CB theo thứ tự nguồn §1 (tài liệu thầy → SGK đổi số → tự soạn); thừa CB ⇒ thêm / nâng vài bài NC. Chỉnh phiếu đã có ⇒ quy trình bản v2 trong `math-worksheet/SKILL.md`.
- Mức NB/TH/VD/VDC vẫn ghi ở `level` cho từng bài, nhưng tỉ lệ cần đạt là tỉ lệ CB/NC ở trên.

### 5.2 Thứ tự trong mỗi phần

Trong **mỗi Dạng** (và phần trắc nghiệm) xếp **dễ → khó**: bài CB trước bài NC, trong mỗi nhóm NB → TH → VD → VDC; cùng mức giữ thứ tự gốc. Bài bổ sung **chèn đúng vị trí theo mức**, không nối vào cuối dạng. Bài cuối phiếu có `hint` nếu là bài khó.

### 5.3 Đề kiểm tra và quy tắc chung

- Đề kiểm tra: theo ma trận trong reference môn; tổng thời gian làm ≈ thời gian đề (NB 1–2 phút, TH 3, VD 5–7, VDC 8–10).
- Mỗi bài đủ dữ kiện, không thừa, một cách hiểu.
- Không chừa dòng trống làm bài (`space` = 0) trừ khi thầy yêu cầu — học sinh làm vào vở.

## 6. Phân hóa ba mức (khi được yêu cầu)

Cùng một bài toán, ba phiếu **Dưới chuẩn / Đạt chuẩn / Trên chuẩn**. Giữ nguyên câu chuyện và số liệu — chỉ khác *hỗ trợ*: mức dưới có sơ đồ vẽ sẵn, câu lời giải cho sẵn chỗ trống, chia nhỏ câu hỏi; mức trên thêm câu hỏi ngược, bớt dữ kiện trung gian, yêu cầu cách giải thứ hai. Hỗ trợ giảm dần bài 1 → 3 và không bao giờ lộ đáp án. Chi tiết Toán: `math-lesson-plan/references/phan-hoa.md`.

## 7. Ngôn ngữ

Tiếng Việt chuẩn sư phạm, thuật ngữ theo SGK, không dịch từ tiếng Anh. Đề bài gọi "bạn An", "em"; nhận xét cho phụ huynh: "Chào anh/chị…". Không emoji trong tài liệu in.
