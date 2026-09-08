# Cách trình bày lời giải — THPT (lớp 10–12)

Dùng file này khi viết lời giải mẫu, đáp án đề ôn hoặc bài chữa cho học sinh **lớp 10–12**, kể cả đề luyện thi tốt nghiệp THPT theo cấu trúc 2025.
Khác THCS ở ba điểm: (1) bắt buộc nêu **điều kiện xác định** trước khi biến đổi, (2) dùng **⇔** cho biến đổi tương đương và **⇒** cho suy ra một chiều (phải thử lại), (3) có ba dạng trả lời riêng: trắc nghiệm 4 phương án, đúng/sai 4 ý, trả lời ngắn.
Lớp 1–5 xem `loi-giai/tieu-hoc.md`; lớp 6–9 xem `loi-giai/thcs.md`; đại học xem `loi-giai/dai-hoc.md`.

**Không dùng file này khi:** học sinh dưới lớp 10; hoặc khi cần biết *nội dung nào đã học ở lớp nào* (→ `chuong-trinh/thpt.md`).

---
**Mục lục:** [1. Điều kiện xác định — viết trước, kết luận sau](#1-điều-kiện-xác-định-viết-trước-kết-luận-sau) · [2. Biến đổi tương đương ⇔ và suy ra ⇒](#2-biến-đổi-tương-đương-và-suy-ra-) · [3. Bảng biến thiên dạng text](#3-bảng-biến-thiên-dạng-text) · [4. Lượng giác — họ nghiệm phải có k ∈ ℤ](#4-lượng-giác-họ-nghiệm-phải-có-k-ℤ) · [5. Tích phân — ghi rõ phương pháp trước khi tính](#5-tích-phân-ghi-rõ-phương-pháp-trước-khi-tính) · [6. Xác suất — không gian mẫu và biến cố viết thành dòng riêng](#6-xác-suất-không-gian-mẫu-và-biến-cố-viết-thành-dòng-riêng) · [7. Hình Oxyz — viết vectơ, viết phương trình](#7-hình-oxyz-viết-vectơ-viết-phương-trình) · [8. Ba dạng trả lời của đề tốt nghiệp THPT](#8-ba-dạng-trả-lời-của-đề-tốt-nghiệp-thpt) · [9. Kết luận đúng chuẩn (THPT)](#9-kết-luận-đúng-chuẩn-thpt) · [10. Ký hiệu THPT (bổ sung cho bảng ký hiệu chung)](#10-ký-hiệu-thpt-bổ-sung-cho-bảng-ký-hiệu-chung)


## 1. Điều kiện xác định — viết trước, kết luận sau

Quy tắc: **ĐKXĐ đứng ngay dưới đề, trước dòng biến đổi đầu tiên**; đối chiếu ĐKXĐ ở dòng gần cuối, rồi mới viết tập nghiệm.

| Biểu thức | Điều kiện |
|---|---|
| √A | A ≥ 0 |
| 1/A, A ở mẫu | A ≠ 0 |
| logₐ A | A > 0 (và 0 < a ≠ 1) |
| tan x | x ≠ π/2 + kπ |
| cot x | x ≠ kπ |
| A^α với α không nguyên | A > 0 |

```
Giải phương trình: log₂x + log₂(x − 2) = 3

ĐKXĐ: x > 0 và x − 2 > 0 ⇔ x > 2.
Với x > 2, phương trình ⇔ log₂[x(x − 2)] = 3
                        ⇔ x(x − 2) = 2³ = 8
                        ⇔ x² − 2x − 8 = 0
                        ⇔ x = 4 hoặc x = −2
Đối chiếu ĐKXĐ: x = 4 (nhận), x = −2 (loại vì không thoả x > 2).
Vậy tập nghiệm của phương trình là S = {4}.
```

Vì sao bắt buộc: barem cho 0,25 điểm riêng cho dòng ĐKXĐ và 0,25 cho dòng đối chiếu. Bỏ ĐKXĐ mà vẫn ra đúng đáp số thì vẫn mất 0,5 điểm.

---

## 2. Biến đổi tương đương ⇔ và suy ra ⇒

- **⇔** dùng khi hai vế cùng tập nghiệm: cộng/trừ cùng một biểu thức, nhân/chia cho số khác 0, bình phương hai vế **khi đã biết cả hai vế không âm**.
- **⇒** dùng khi phép biến đổi có thể sinh nghiệm ngoại lai: bình phương hai vế mà chưa khống chế dấu, nhân chéo khi mẫu chưa xét dấu. Sau `⇒` **bắt buộc có bước thử lại**.

```
Giải phương trình: √(x + 3) = x − 3

ĐKXĐ: x + 3 ≥ 0 ⇔ x ≥ −3.
Vế trái ≥ 0 nên cần x − 3 ≥ 0 ⇔ x ≥ 3. Kết hợp: x ≥ 3.
Với x ≥ 3, hai vế đều không âm nên bình phương là phép biến đổi tương đương:
  √(x + 3) = x − 3 ⇔ x + 3 = (x − 3)²
                   ⇔ x + 3 = x² − 6x + 9
                   ⇔ x² − 7x + 6 = 0
                   ⇔ x = 1 hoặc x = 6
Đối chiếu điều kiện x ≥ 3: x = 1 (loại), x = 6 (nhận).
Thử lại: √(6 + 3) = 3 = 6 − 3 ✔
Vậy tập nghiệm của phương trình là S = {6}.
```

Mẹo trình bày: dòng "Vế trái ≥ 0 nên cần x − 3 ≥ 0" là chỗ hay bị bỏ; chính nó biến `⇒` thành `⇔` và giúp học sinh hiểu vì sao x = 1 bị loại (chứ không phải "loại vì cô bảo thế").

---

## 3. Bảng biến thiên dạng text

Dùng khung ba dòng: `x` — `y′` — `y`. Đầu và cuối là biên miền xác định (−∞, +∞ hoặc đầu mút đoạn); tiệm cận đứng cũng là một cột. Mũi tên: `↗` đồng biến, `↘` nghịch biến.

```
Khảo sát sự biến thiên của hàm số y = x³ − 3x + 2.

TXĐ: D = ℝ.
y′ = 3x² − 3; y′ = 0 ⇔ x = −1 hoặc x = 1.
y(−1) = 4; y(1) = 0.
Giới hạn: lim(x→−∞) y = −∞; lim(x→+∞) y = +∞.

Bảng biến thiên:
  x    | −∞        −1         1        +∞
  y′   |      +     0    −    0    +
  y    | −∞  ↗     4    ↘    0    ↗  +∞

Hàm số đồng biến trên (−∞; −1) và (1; +∞); nghịch biến trên (−1; 1).
Hàm số đạt cực đại tại x = −1, y(CĐ) = 4; đạt cực tiểu tại x = 1, y(CT) = 0.
```

Quy tắc: **kết luận đồng biến/nghịch biến viết trên KHOẢNG mở**, không viết đoạn `[−1; 1]`. Cực trị phải ghi đủ hai thứ: *tại x = …* và *giá trị y(CĐ) = …*.

**GTLN – GTNN trên đoạn** thì không cần bảng biến thiên, chỉ cần so sánh giá trị:

```
Tìm GTLN, GTNN của y = x³ − 3x + 2 trên đoạn [0; 2].

y′ = 3x² − 3 = 0 ⇔ x = 1 (nhận, thuộc [0; 2]) hoặc x = −1 (loại, không thuộc [0; 2]).
y(0) = 2;  y(1) = 0;  y(2) = 4.
Vậy max y = 4 tại x = 2;  min y = 0 tại x = 1.
     [0;2]                  [0;2]
```

**Tiệm cận** — viết đủ căn cứ giới hạn:
```
y = (2x + 1)/(x − 1).  TXĐ: D = ℝ \ {1}.
lim(x→1⁺) y = +∞ ⇒ đường thẳng x = 1 là tiệm cận đứng.
lim(x→±∞) y = 2  ⇒ đường thẳng y = 2 là tiệm cận ngang.
```

---

## 4. Lượng giác — họ nghiệm phải có k ∈ ℤ

Thiếu `k ∈ ℤ` là mất 0,25 điểm. Viết `k2π` (không viết `2kπ` lẫn lộn trong cùng một bài).

| Phương trình | Họ nghiệm |
|---|---|
| sin u = sin v | u = v + k2π hoặc u = π − v + k2π (k ∈ ℤ) |
| cos u = cos v | u = ±v + k2π (k ∈ ℤ) |
| tan u = tan v | u = v + kπ (k ∈ ℤ) |
| cot u = cot v | u = v + kπ (k ∈ ℤ) |

```
Giải phương trình: 2sin x − 1 = 0

2sin x − 1 = 0 ⇔ sin x = 1/2 ⇔ sin x = sin(π/6)
              ⇔ x = π/6 + k2π  hoặc  x = 5π/6 + k2π   (k ∈ ℤ)
Vậy phương trình có các nghiệm x = π/6 + k2π và x = 5π/6 + k2π (k ∈ ℤ).
```

Nếu đề giới hạn khoảng ("tìm nghiệm thuộc [0; 2π]") thì phải có thêm bước **chặn k**:
`0 ≤ π/6 + k2π ≤ 2π ⇔ −1/12 ≤ k ≤ 11/12 ⇒ k = 0 ⇒ x = π/6.`

---

## 5. Tích phân — ghi rõ phương pháp trước khi tính

**Đổi biến**: bắt buộc 3 dòng — đặt u, tính du, **đổi cận**.

```
Tính I = ∫₀¹ 2x(x² + 1)³ dx.

Đặt u = x² + 1 ⇒ du = 2x dx.
Đổi cận: x = 0 ⇒ u = 1;  x = 1 ⇒ u = 2.
I = ∫₁² u³ du = u⁴/4 |₁² = 2⁴/4 − 1⁴/4 = 4 − 1/4 = 15/4.
Vậy I = 15/4.
```

**Từng phần**: ghi rõ u và dv, rồi áp công thức ∫u dv = uv − ∫v du.

```
Tính I = ∫₀¹ x·eˣ dx.

Đặt u = x  ⇒ du = dx
    dv = eˣ dx ⇒ v = eˣ
I = x·eˣ |₀¹ − ∫₀¹ eˣ dx = (1·e − 0) − (eˣ |₀¹) = e − (e − 1) = 1.
Vậy I = 1.
```

Quy tắc chọn u khi từng phần (ưu tiên từ trái sang): **lôgarit → đa thức → lượng giác/mũ**.
Diện tích hình phẳng: `S = ∫ₐᵇ |f(x) − g(x)| dx` — phải **xét dấu / tìm giao điểm** để bỏ dấu giá trị tuyệt đối rồi mới tính. Thể tích tròn xoay quanh Ox: `V = π∫ₐᵇ f²(x) dx`.

---

## 6. Xác suất — không gian mẫu và biến cố viết thành dòng riêng

Khuôn mẫu bắt buộc: gọi tên biến cố → tính n(Ω) → tính n(A) → `P(A) = n(A)/n(Ω)`.

```
Một hộp có 5 viên bi đỏ và 3 viên bi xanh. Lấy ngẫu nhiên đồng thời 2 viên.
Tính xác suất để lấy được 2 viên bi đỏ.

Số phần tử của không gian mẫu: n(Ω) = C(8,2) = 28.
Gọi A là biến cố "lấy được 2 viên bi đỏ".
Số kết quả thuận lợi cho A: n(A) = C(5,2) = 10.
Vậy P(A) = n(A)/n(Ω) = 10/28 = 5/14 ≈ 0,357.
```

Lưu ý: lấy **đồng thời** hoặc "không kể thứ tự" ⇒ tổ hợp C; lấy **lần lượt có thứ tự** ⇒ chỉnh hợp A.

**Xác suất có điều kiện – Bayes (lớp 12)** — viết rõ từng xác suất đã biết trước khi thay số:

```
Một loại bệnh có tỉ lệ mắc trong dân số là 1%. Xét nghiệm cho kết quả dương tính với
95% người mắc bệnh và với 2% người không mắc bệnh. Một người xét nghiệm cho kết quả
dương tính. Tính xác suất người đó thực sự mắc bệnh.

Gọi B là biến cố "người đó mắc bệnh", D là biến cố "xét nghiệm dương tính".
Ta có: P(B) = 0,01;  P(B̄) = 0,99;  P(D|B) = 0,95;  P(D|B̄) = 0,02.
Theo công thức xác suất toàn phần:
  P(D) = P(B)·P(D|B) + P(B̄)·P(D|B̄) = 0,01·0,95 + 0,99·0,02 = 0,0095 + 0,0198 = 0,0293.
Theo công thức Bayes:
  P(B|D) = P(B)·P(D|B) / P(D) = 0,0095 / 0,0293 = 95/293 ≈ 0,3242.
Vậy xác suất người đó thực sự mắc bệnh xấp xỉ 0,3242 (khoảng 32,42%).
```

Vì sao viết P(D) ra dòng riêng: đây là bước duy nhất chấm điểm được ở bài Bayes; học sinh hay thay thẳng vào công thức dài rồi bấm máy sai mẫu số.

---

## 7. Hình Oxyz — viết vectơ, viết phương trình

Quy ước ký hiệu: vectơ ghi có mũi tên hoặc gạch dưới trong văn bản thuần: `AB→ = (1; −2; −4)`; toạ độ điểm dùng **dấu chấm phẩy**: `A(1; 2; 3)`. Tích vô hướng `a→·b→`, tích có hướng `[a→, b→]`.

| Đối tượng | Dạng phương trình |
|---|---|
| Mặt phẳng qua M(x₀;y₀;z₀), VTPT n→ = (A;B;C) | A(x − x₀) + B(y − y₀) + C(z − z₀) = 0 |
| Đường thẳng qua M, VTCP u→ = (a;b;c) | Tham số: x = x₀ + at, y = y₀ + bt, z = z₀ + ct |
| Mặt cầu tâm I(a;b;c), bán kính R | (x − a)² + (y − b)² + (z − c)² = R² |
| Khoảng cách từ M đến (P): Ax+By+Cz+D = 0 | d = \|Ax₀+By₀+Cz₀+D\| / √(A²+B²+C²) |

```
Trong không gian Oxyz, cho A(1; 2; 3) và B(2; 0; −1).
Viết phương trình mặt phẳng (P) đi qua A và vuông góc với đường thẳng AB.

Ta có: AB→ = (2 − 1; 0 − 2; −1 − 3) = (1; −2; −4).
Vì (P) ⊥ AB nên (P) nhận AB→ = (1; −2; −4) làm vectơ pháp tuyến.
Phương trình mặt phẳng (P) đi qua A(1; 2; 3):
  1(x − 1) − 2(y − 2) − 4(z − 3) = 0
  ⇔ x − 2y − 4z + 15 = 0
Vậy (P): x − 2y − 4z + 15 = 0.
```

Luôn có dòng "nhận … làm vectơ pháp tuyến / vectơ chỉ phương" — đó là căn cứ, không được nhảy thẳng từ toạ độ sang phương trình.

---

## 8. Ba dạng trả lời của đề tốt nghiệp THPT

### 8.1. Trắc nghiệm 4 phương án
Phần đáp án ghi: chữ cái + 1–2 dòng vì sao đúng + **vì sao phương án nhiễu sai** (để giáo viên chữa bài).
> Chọn **B**. Vì y′ = 3x² − 3 đổi dấu từ + sang − tại x = −1 nên đó là điểm cực đại.
> Phương án A là lỗi nhầm điểm cực đại với **giá trị** cực đại; phương án C là lỗi giải y′ = 0 sai dấu.

### 8.2. Đúng/Sai 4 ý — lập luận TỪNG ý, không gộp
Mỗi ý một dòng: `a) Đúng — vì …` / `b) Sai — vì …` kèm số liệu cụ thể. Không viết "a) Đ, b) S, c) Đ, d) S" trống trơn.

```
Cho hàm số y = x³ − 3x + 2.
a) Hàm số có tập xác định D = ℝ.                          → Đúng. Hàm đa thức xác định với mọi x ∈ ℝ.
b) Hàm số đồng biến trên khoảng (−1; 1).                  → Sai. Trên (−1; 1) thì y′ = 3x² − 3 < 0
                                                             nên hàm số nghịch biến.
c) Hàm số đạt cực đại tại x = −1.                          → Đúng. y′ đổi dấu từ + sang − qua x = −1.
d) Giá trị lớn nhất của hàm số trên [0; 2] bằng 4.         → Đúng. y(0) = 2; y(1) = 0; y(2) = 4 ⇒ max = 4.
```

Vì sao phải viết vì sao ở cả ý Đúng: thang điểm phần II tính theo **số ý đúng trong cùng một câu**, học sinh cần biết ý nào mình đoán mò.

### 8.3. Trả lời ngắn — làm tròn đúng yêu cầu, ghi đơn vị
- Đọc kỹ đề: "làm tròn đến hàng phần trăm" = 2 chữ số sau dấu phẩy; "làm tròn đến hàng phần mười" = 1 chữ số.
- Trong bài làm dùng **dấu phẩy** thập phân (3,74); khi tô vào phiếu trả lời thì theo mẫu phiếu.
- Đáp số phải là **số**, không kèm chữ; nhưng trong phần lời giải vẫn viết đủ đơn vị.

```
Tính độ dài đoạn AB với A(1; 2; 3), B(2; 0; −1) (làm tròn đến hàng phần trăm).

AB→ = (1; −2; −4)
AB = √(1² + (−2)² + (−4)²) = √(1 + 4 + 16) = √21 ≈ 4,58
Vậy AB ≈ 4,58.
```

Lỗi hay gặp: làm tròn ở **bước trung gian** rồi mới tính tiếp ⇒ sai chữ số cuối. Quy tắc: giữ nguyên căn/phân số suốt bài, chỉ làm tròn ở **dòng đáp số cuối cùng**.

---

## 9. Kết luận đúng chuẩn (THPT)

| Dạng bài | Câu kết bắt buộc | Ví dụ |
|---|---|---|
| Phương trình (đại số, mũ, lôgarit) | `Vậy tập nghiệm của phương trình là S = {…}` | S = {4} |
| Bất phương trình | `Vậy tập nghiệm của bất phương trình là S = (…; …)` | S = (2; +∞) |
| Phương trình lượng giác | họ nghiệm + `(k ∈ ℤ)` | x = π/6 + k2π (k ∈ ℤ) |
| Hệ phương trình / hệ bất phương trình | `Vậy … có nghiệm (x; y) = (…; …)` | (x; y) = (3; 1) |
| Xét tính đơn điệu | khoảng mở, dùng "và" cho hai khoảng rời | đồng biến trên (−∞; −1) và (1; +∞) |
| Cực trị | *tại x = …* và *y(CĐ) = …* | đạt cực đại tại x = −1, y(CĐ) = 4 |
| GTLN – GTNN trên đoạn | `max y = … tại x = …` kèm ghi rõ đoạn | max[0;2] y = 4 tại x = 2 |
| Tiệm cận | gọi là "đường thẳng", ghi rõ đứng/ngang | Đường thẳng y = 2 là tiệm cận ngang |
| Tích phân | `Vậy I = …` (giữ dạng chính xác, không làm tròn nếu đề không yêu cầu) | Vậy I = 15/4. |
| Diện tích – thể tích | `Vậy S = … (đvdt)` / `Vậy V = … (đvtt)` hoặc đơn vị đề cho | Vậy V = 8π/3 (đvtt). |
| Xác suất | `Vậy P(A) = …` — phân số tối giản, có thể kèm số thập phân xấp xỉ | P(A) = 5/14 ≈ 0,357 |
| Oxyz – viết phương trình | `Vậy (P): … = 0` / `Vậy (S): … = R²` | Vậy (P): x − 2y − 4z + 15 = 0. |
| Hình học – chứng minh | kết thúc bằng `(đpcm)` | ⇒ SA ⊥ (ABCD) (đpcm) |
| Trắc nghiệm 4 phương án | chữ cái + vì sao đúng + vì sao nhiễu sai | Chọn **B**. Vì … |
| Đúng/Sai 4 ý | mỗi ý một dòng `Đúng/Sai — vì …` | b) Sai. Vì y′ < 0 trên (−1; 1). |
| Trả lời ngắn | chỉ một số, làm tròn đúng yêu cầu đề | 4,58 |

Ba lỗi kết luận hay gặp khi máy sinh lời giải THPT:
1. Quên `(k ∈ ℤ)` ở phương trình lượng giác.
2. Viết đơn điệu trên **đoạn đóng** `[−1; 1]` thay vì khoảng mở `(−1; 1)`.
3. Làm tròn ở bước trung gian rồi kết luận sai chữ số cuối ở phần trả lời ngắn.

---

## 10. Ký hiệu THPT (bổ sung cho bảng ký hiệu chung)

| Việc | Viết |
|---|---|
| Tập số | ℕ, ℕ*, ℤ, ℚ, ℝ; ℝ \ {1} |
| Khoảng – đoạn | (a; b) khoảng; [a; b] đoạn; [a; b) nửa khoảng — **luôn dùng dấu chấm phẩy** |
| Toạ độ điểm / vectơ | A(1; 2; 3); AB→ = (1; −2; −4) |
| Vectơ trong văn bản thuần | `AB→`, `u→`, `n→` (hoặc gạch chân nếu môi trường hỗ trợ) |
| Đạo hàm | y′, y″, f′(x); đạo hàm cấp n: f⁽ⁿ⁾(x) |
| Giới hạn | lim(x→a) f(x); lim(x→1⁺), lim(x→1⁻); lim(x→+∞) |
| Tích phân | ∫ₐᵇ f(x) dx; nguyên hàm ∫f(x) dx = F(x) + C |
| Lôgarit | log₂x, lnx, log x (cơ số 10) |
| Lượng giác | sin x, cos x, tan x, cot x; góc theo rad: π/6, k2π |
| Tổ hợp – chỉnh hợp | C(n,k) hoặc Cₙᵏ; A(n,k) hoặc Aₙᵏ; n! |
| Xác suất | P(A), P(A\|B), P(A ∪ B), P(A ∩ B), Ω, A̅ (biến cố đối) |
| Thống kê | x̄ (trung bình), s² (phương sai), s (độ lệch chuẩn), Q₁, Q₂, Q₃, Mₑ, Mₒ |
| Vuông góc – song song | ⊥, //; mặt phẳng (P), (ABCD); đường thẳng d, Δ |
| Xấp xỉ | ≈ (dùng đúng một lần, ở dòng đáp số) |
