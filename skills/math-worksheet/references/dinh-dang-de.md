# Định dạng đề và cấu trúc đề kiểm tra

## Bốn mức độ nhận thức (theo ma trận đề của Bộ GD&ĐT)

| Mức | Tên | Học sinh cần làm gì | Ví dụ (lớp 5, tỉ số %) |
|---|---|---|---|
| 1 | Nhận biết (NB) | Nhớ công thức, nhận ra dạng | Tính 25% của 200. |
| 2 | Thông hiểu (TH) | Áp dụng trực tiếp 1 bước, có đổi đơn vị | Lớp có 40 học sinh, 18 bạn nữ. Tính tỉ số phần trăm của số học sinh nữ so với cả lớp. |
| 3 | Vận dụng (VD) | 2–3 bước, kết hợp dạng | Giá vốn 80.000 đồng, bán lãi 15% giá vốn, sau đó giảm 10% giá bán. Giá cuối là bao nhiêu? |
| 4 | Vận dụng cao (VDC) | Suy luận ngược, nhiều bước, dữ kiện gián tiếp | Sau khi giảm 20% rồi tăng 20%, giá một món hàng là 96.000 đồng. Giá ban đầu là bao nhiêu? |

Phiếu bài tập: tỉ lệ cần đạt là **70–80% bài cơ bản** (cùng độ khó bài tập SGK), xếp dễ → khó trong mỗi Dạng — xem `../../howls-core/references/nguyen-tac-ra-de.md` §5. Đề kiểm tra định kỳ: theo tỉ lệ điểm 4 – 3 – 2 – 1 (trên thang 10).

## Các dạng câu hỏi

**Trắc nghiệm 4 lựa chọn (A, B, C, D)**
- Chỉ một đáp án đúng. Ba phương án nhiễu phải tương ứng với lỗi thật: quên đổi đơn vị, dùng sai công thức, tính sai dấu, làm tròn sai.
- Không dùng "Tất cả các đáp án trên" / "Không có đáp án nào".
- Đáp án đúng phân bố đều ở A/B/C/D trong cả đề.
- Ghi: `Câu 1. Đề bài ...` rồi dòng `A. ...   B. ...   C. ...   D. ...`

**Tự luận**: `Bài 1. (2 điểm)` — ghi rõ điểm; bài nhiều ý dùng a), b), c).

**Đố vui / thử thách**: bài cuối phiếu, có dòng *Gợi ý:* để học sinh không bỏ cuộc.

Hai dạng của cấu trúc đề mới (lớp 6–9) — **Đúng/Sai 4 ý** và **Trả lời ngắn** — xem hai mục dưới.

## Đúng / Sai 4 ý (cấu trúc đề mới, lớp 6–9)

Một tình huống/dữ kiện chung, sau đó 4 ý a) b) c) d), mỗi ý học sinh ghi Đ hoặc S. Đây là dạng đo được nhiều mức độ trong một câu nên rất hợp với đề THCS.

Quy tắc soạn:
- **Một ngữ cảnh, bốn phát biểu** — 4 ý phải cùng nói về dữ kiện đã cho, không được là 4 bài rời nhau.
- Leo mức độ trong 4 ý: a) NB (đọc số liệu, nhớ công thức) → b) TH (một phép tính) → c) VD (hai bước) → d) VD/VDC (suy luận ngược hoặc kết luận tổng quát).
- Trộn Đ/S: không để cả 4 ý cùng đúng hoặc cùng sai; tỉ lệ hợp lý là 2Đ–2S hoặc 3Đ–1S.
- Mỗi ý sai phải sai vì **một lỗi cụ thể** (đổi sai đơn vị, dùng nhầm công thức, quên điều kiện), không sai vì diễn đạt mơ hồ.
- Không dùng "luôn luôn", "không bao giờ" trừ khi chính đó là điểm kiểm tra.
- Không xáo thứ tự 4 ý khi tạo nhiều mã đề (a→b→c→d là dây leo mức độ). Trong JSON: dùng `kind: "truefalse"` và `statements` (đúng 4 ý).

Ví dụ (lớp 8 — hàm số bậc nhất):

```
Câu 3. Cho hàm số y = 2x − 3.
  a) Hàm số đã cho là hàm số bậc nhất.                      [Đ]
  b) Đồ thị hàm số cắt trục tung tại điểm có tung độ −3.    [Đ]
  c) Điểm A(1; 1) thuộc đồ thị hàm số.                      [S]  (2 · 1 − 3 = −1 ≠ 1)
  d) Hàm số nghịch biến trên ℝ.                             [S]  (a = 2 > 0 nên đồng biến)
```

Ở đây 2Đ – 2S; ý c) bẫy học sinh thay nhầm x với y, ý d) bẫy học sinh nhớ sai dấu của hệ số a.

Thang điểm (chuẩn của Bộ, dùng khi đề có riêng phần Đúng/Sai): đúng 1 ý = 0,1 đ; 2 ý = 0,25 đ; 3 ý = 0,5 đ; cả 4 ý = 1,0 đ — thang này phạt nặng việc đoán mò. Ở lớp dạy thêm có thể dùng thang đơn giản 0,25 đ/ý; chọn thang nào thì **ghi rõ trong file đáp án**.

## Trả lời ngắn

Học sinh viết **kết quả cuối cùng**, không cần trình bày lời giải. Dùng thay cho trắc nghiệm khi muốn chặn việc thử đáp án ngược.

- Đáp án phải là **một giá trị duy nhất, viết được gọn**: một số, một phân số tối giản, một số thập phân đã nêu rõ cách làm tròn, hoặc một đơn vị đo.
- Nêu rõ trong đề dạng câu trả lời cần có: "(làm tròn đến chữ số thập phân thứ hai)", "(kết quả là phân số tối giản)", "(không cần ghi đơn vị)".
- Tránh đáp án là biểu thức chữ (x = 2a + 1) vì học sinh viết nhiều kiểu tương đương → khó chấm máy.
- Đề thi mới thường quy ước đáp án là **số nguyên hoặc số thập phân không quá 4 chữ số** để tô vào ô. Nếu ra đề theo kiểu này, chọn số liệu sao cho kết quả là số nguyên.
- Định dạng in: `Câu 12. ... Trả lời: ..........` — trong JSON dùng `kind: "fill"`.

Ví dụ (lớp 6): `Câu 12. Tìm ƯCLN(24; 36). Trả lời: ..........` → **12**.

Ví dụ (lớp 9): `Câu 14. Phương trình x² − 5x + 6 = 0 có hai nghiệm x₁, x₂. Tính x₁² + x₂². Trả lời: ..........` → **13** (vì x₁ + x₂ = 5; x₁x₂ = 6; 5² − 2·6 = 13).

## Ba loại đề kiểm tra (thầy quy định)

| Loại | Phạm vi kiến thức | Cấu trúc | Mức độ | Bắt buộc |
|---|---|---|---|---|
| **15 phút** | Các bài **vừa học** (1–3 bài) | Chỉ trắc nghiệm: 10 câu × 1đ hoặc 15 câu × 2/3đ | NB – TH (không VD/VDC) | 2 mã đề |
| **45 phút** (1 tiết) | **1–2 chương gần đây** | TN 16 câu × 0,25 = 4đ + Tự luận 6đ (3–4 bài) | NB 40% – TH 30% – VD 20% – VDC 10% | Câu **chặn điểm 10** (bài cuối 0,5–1đ, VDC); tự luận có dòng chấm; 2 mã |
| **Định kỳ** (giữa kì / cuối kì) | Cả kì (cuối kì) hoặc nửa đầu kì (giữa kì); dạng bài phổ biến của các chuyên đề + bổ sung kiến thức kì này | Theo format hiện hành của trường/Sở: lớp 6–9 thường TN 12 câu × 0,25 = 3đ + TL 7đ, 90 phút; THPT theo cấu trúc đề tốt nghiệp 2025 (TN + Đ/S + trả lời ngắn) | 4–3–2–1 | Câu chặn điểm 10; tự luận có dòng chấm; 2 mã |

Quy tắc chung cho mọi đề kiểm tra:
- **Không ghi tên chương, tên bài, phạm vi kiến thức** trên đề (chỉ ghi trong file đáp án qua bảng phân bố nội dung). Đầu đề chỉ có: tên đề · Môn – Lớp – ĐỀ LẺ (Mã đề 01) · thời gian · dòng Họ tên/Lớp/Điểm. `subtitle` không được in ở `exam`.
- **Nguồn theo 3 bậc** (chi tiết: `../../howls-core/references/nguyen-tac-ra-de.md` §1): ① tài liệu thầy đưa (đề mẫu, đề năm trước, phiếu cũ) — giữ nguyên văn, `source: "mau"` + `source_ref` từng câu; ② bài SGK — giữ dạng, cách hỏi, ngữ cảnh, **chỉ thay số liệu**, `source: "moi"` + `source_ref … (đã thay số)`; ③ tự soạn, **phải có preview được thầy duyệt** trước khi dựng file. Hết bậc trên mới xuống bậc dưới.
- **Trắc nghiệm** mở đầu bằng dòng (script tự sinh từ `points_each`): *Chọn chữ cái đứng trước câu trả lời đúng nhất (16 câu × 0,25 điểm = 4 điểm).*
- **Tự luận** ghi điểm ngay ở nhãn: `Bài 1 (2đ): …`, kèm **dòng chấm** để học sinh làm (script tự sinh theo điểm: ≤1đ 4 dòng, 2đ 6 dòng, ≥3đ 8 dòng; đặt `space` để chỉnh). Bài cuối là câu chặn điểm 10.
- **Mã đề**: mặc định 2 mã `["01","02"]` = ĐỀ LẺ / ĐỀ CHẴN; nhiều hơn khi thầy yêu cầu. Cùng bộ câu, độ khó tương đương (script chỉ xáo thứ tự câu trắc nghiệm và phương án; tự luận giữ nguyên thứ tự).
- Kết thúc: `--------- HẾT ---------`. Đáp án luôn file riêng `_DAP_AN.docx`.

Thời gian mặc định theo lớp: lớp 1–3: 35–40 phút; lớp 4–5: 40 phút; lớp 6–9: 45/90 phút; THPT: 45/90 phút.

```
ĐỀ KIỂM TRA 45 PHÚT
Môn: Toán – Lớp 8 – ĐỀ LẺ (Mã đề 01)
Thời gian làm bài: 45 phút (không kể thời gian giao đề)
Họ và tên: ……………………   Trường: ……………   Điểm: ……

PHẦN I. TRẮC NGHIỆM (4 điểm)
Chọn chữ cái đứng trước câu trả lời đúng nhất (16 câu × 0,25 điểm = 4 điểm).
Câu 1. …
PHẦN II. TỰ LUẬN (6 điểm)
Bài 1 (2đ): …
……………………………………………………………………
Bài 4 (0,5đ): … (câu chặn điểm 10)
--------- HẾT ---------
```

## Đề nhiều mã (chẵn / lẻ)

Dùng khi lớp ngồi sát nhau. Nguyên tắc: **cùng một ma trận, cùng bộ câu hỏi — chỉ đổi thứ tự.** Không được đổi độ khó giữa các mã, nếu không học sinh sẽ so bì.

Cách làm trong JSON: giữ nguyên một danh sách `problems`, khai báo `"exam_codes": ["01", "02"]` (hoặc `["chan", "le"]`). Script sinh mỗi mã một file `_DE_01.docx`, `_DE_02.docx` với thứ tự câu và thứ tự phương án A/B/C/D được xáo theo mã, và **một file `_DAP_AN.docx` gộp**.

Cần khoá không cho xáo ở những chỗ sau:
| Trường hợp | Cách khoá |
|---|---|
| Phương án có quan hệ thứ tự ("Cả A và B", "A hoặc C") | `"fixed_options": true` — hoặc tốt hơn: viết lại đề để bỏ hẳn |
| Phương án là dãy số | **Không khoá** — thứ tự tăng dần không phải yêu cầu của đề; xáo được thì hai mã mới thật sự khác nhau và đáp án mới cân bằng được. Chỉ khoá khi ≤ 1–2 câu/đề thật sự cần |
| Câu dẫn nhập cho câu sau ("Dựa vào bảng ở Câu 5…") | Gộp thành một câu, hoặc đặt `"shuffle": false` cho cả phần |
| 4 ý của câu Đúng/Sai | Luôn giữ nguyên thứ tự (không xáo) |
| Phần tự luận | Script mặc định KHÔNG xáo tự luận (giữ thứ tự tăng dần độ khó, câu chặn điểm 10 ở cuối) |

**File đáp án gộp** phải có đủ 3 mục, theo thứ tự:

**1. Bảng đáp án từng mã** — cột đầu là số câu, mỗi mã một cột:

| Câu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mã 01 | B | A | C | D | B | C | A | D | B | A | C | B | D | A | C |
| Mã 02 | D | C | A | B | A | D | B | C | A | C | B | D | C | A | B |

**2. Thang điểm** — nêu rõ điểm mỗi câu và tổng:

| Kiểu đề | Thang điểm | Ghi trong `scoring` |
|---|---|---|
| 15 phút, 15 câu trắc nghiệm | mỗi câu 2/3 điểm (15 × 2/3 = 10) | `"mỗi câu đúng được 2/3 điểm (15 câu × 2/3 = 10 điểm)."` |
| 15 phút, 10 câu trắc nghiệm | mỗi câu 1 điểm (10 × 1 = 10) | `"mỗi câu đúng được 1 điểm (10 câu × 1 = 10 điểm)."` |
| 45 phút, 16 TN + 3–4 tự luận | TN 4 điểm (16 × 0,25), TL 6 điểm, bài cuối chặn điểm 10 | ghi rõ điểm từng bài tự luận |
| Định kỳ lớp 6–9, 12 TN + tự luận | TN 3 điểm (12 × 0,25), TL 7 điểm | ghi rõ điểm từng bài |
| Có phần Đúng/Sai | ghi rõ thang 0,1 – 0,25 – 0,5 – 1,0 hay 0,25 đ/ý | — |

Đề 15 câu × 2/3 điểm: khi cộng điểm cho học sinh, nhân số câu đúng với 2/3 rồi làm tròn đến 0,25 (VD 11 câu đúng ≈ 7,33 → 7,25). Nếu thầy không muốn số lẻ thì chọn 10 hoặc 20 câu.

**3. Bảng phân bố nội dung** — dựng từ khoá `unit` và `level` của từng câu, để đối chiếu với ma trận:

| Bài / Nội dung | NB | TH | VD | Tổng câu | Điểm |
|---|---|---|---|---|---|
| Bài 1. Tập hợp | 2 | 2 | 1 | 5 | 10/3 |
| Bài 2. Cách ghi số tự nhiên | 2 | 2 | 1 | 5 | 10/3 |
| Bài 3. Thứ tự trong tập hợp số tự nhiên | 2 | 2 | 1 | 5 | 10/3 |
| **Tổng** | **6** | **6** | **3** | **15** | **10** |

Kiểm tra trước khi xuất: tổng số câu bằng số câu thật của đề; tổng điểm đúng bằng 10; số câu mỗi mức khớp tỉ lệ đã định (ở đây 40% NB – 40% TH – 20% VD).

## Cấu trúc phiếu bài tập (dạy thêm)

```
PHIẾU BÀI TẬP – [CHỦ ĐỀ]        ← chỉ một dòng tiêu đề, không dòng phụ đề "Toán 6 – … – Bài N"
Họ và tên: .................     ← không có mục tóm tắt lý thuyết
A. Trắc nghiệm                  ← khi phiếu có trắc nghiệm (section `part`)
   Câu 1. ... → Câu n.          ← dễ → khó
B. Tự luận
   Dạng 1. ...                  ← mục con; trong dạng: cơ bản trước, nâng cao sau
      Bài 1. ...
   ...
   Dạng n*. Nâng cao ...        ← cuối phiếu
```

Phiếu chỉ có tự luận ⇒ không cần mục A/B, các Dạng là mục chính. Cơ bản chiếm 70–80% tổng số câu/bài.

Đáp án – hướng dẫn giải ra **file riêng** `<tên>_DAP_AN.docx` (`"answers": "separate"`), dành cho giáo viên/phụ huynh; chỉ in chung một file (sau ngắt trang) khi thầy nói rõ muốn vậy.

## Thang chấm mặc định (tự luận, thang 10)

- Mỗi bài tự luận chia điểm theo bước; sai kết quả nhưng đúng phương pháp được 50–70% điểm bài.
- Lỗi bị trừ: thiếu đơn vị (−0,25), thiếu lời giải ở tiểu học (−0,25/bài), thiếu "Đáp số" (−0,25), sai phép tính giữa chừng dẫn tới sai kết quả (chỉ chấm tới bước sai).
- Trắc nghiệm: chia đều điểm phần cho số câu.
