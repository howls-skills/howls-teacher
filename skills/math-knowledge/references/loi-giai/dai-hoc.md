# Cách trình bày lời giải — bậc đại học

Dùng khi soạn lời giải / chứng minh bậc đại học năm 1–2 (giải tích, đại số tuyến tính, toán rời rạc) hoặc cho giáo viên ôn học sinh giỏi. Khác phổ thông ở chỗ: cái được chấm là **lập luận**, không phải đáp số — mỗi bước phải có căn cứ, và phải kiểm điều kiện áp dụng định lí trước khi dùng định lí.

**Không dùng file này khi:** người hỏi là học sinh phổ thông — văn phong ε–δ, ∀∃, phản chứng không phù hợp; xem `loi-giai/tieu-hoc.md`, `thcs.md`, `thpt.md`.

**Mục lục:** [1. Chứng minh trực tiếp](#1-chứng-minh-trực-tiếp) · [2. Chứng minh phản chứng](#2-chứng-minh-phản-chứng) · [3. Quy nạp toán học](#3-quy-nạp-toán-học) · [4. Lượng từ và phủ định](#4-lượng-từ-và-phủ-định) · [5. Chứng minh ε–δ và ε–N](#5-chứng-minh-εδ-và-εn) · [6. Ma trận, định thức, hệ phương trình](#6-ma-trận-định-thức-hệ-phương-trình) · [7. Mức chi tiết: được phép bỏ qua vs phải viết ra](#7-mức-chi-tiết-được-phép-bỏ-qua-vs-phải-viết-ra) · [Ký hiệu](#ký-hiệu)

---

## 1. Chứng minh trực tiếp

```
Mệnh đề. Với mọi n ∈ ℤ, nếu n lẻ thì n² lẻ.
Giả thiết: n ∈ ℤ, n lẻ.          Phải chứng minh: n² lẻ.
Chứng minh.
  Vì n lẻ nên ∃k ∈ ℤ: n = 2k + 1           (định nghĩa số lẻ)
  ⇒ n² = 4k² + 4k + 1 = 2(2k² + 2k) + 1    (khai triển)
  Đặt m = 2k² + 2k ∈ ℤ ⇒ n² = 2m + 1
  ⇒ n² lẻ                                  (định nghĩa số lẻ)          ∎
```

- Viết ra thật ba khối **Giả thiết / Phải chứng minh / Chứng minh** — đây là chỗ sinh viên hay lấy luôn kết luận làm giả thiết; người chấm đọc theo trục "từ đâu ra", một bước không căn cứ là một lỗ hổng dù đáp số đúng.
- Một `⇒` = một bước, căn cứ trong ngoặc: định nghĩa, định lí có tên, hoặc kết quả vừa chứng minh (cmt). Đối tượng mới phải được giới thiệu trước khi dùng ("Đặt m = …", "∃k ∈ ℤ sao cho …"). Kết bằng `∎` (hoặc `□`, `(đpcm)`).

## 2. Chứng minh phản chứng

Khung: `Giả sử ngược lại rằng [phủ định kết luận] ⇒ … ⇒ mâu thuẫn với [gt / sự thật đã biết] ⇒ điều giả sử sai ⇒ đpcm`

```
Mệnh đề. √2 là số vô tỉ.
Chứng minh (phản chứng).
  Giả sử ngược lại rằng √2 ∈ ℚ ⇒ √2 = p/q, p, q ∈ ℤ, q ≠ 0, ƯCLN(p, q) = 1   (phân số tối giản)
  ⇒ p² = 2q²                     (bình phương hai vế)
  ⇒ p² chẵn ⇒ p chẵn             (n² chẵn ⇒ n chẵn, cmt ở mục 1)
  Đặt p = 2m ⇒ 4m² = 2q² ⇒ q² = 2m² ⇒ q chẵn
  ⇒ p ⋮ 2 và q ⋮ 2, mâu thuẫn với ƯCLN(p, q) = 1
  ⇒ điều giả sử sai ⇒ √2 ∉ ℚ                                                 ∎
```

Hai điều bắt buộc: viết đúng **phủ định** của kết luận (bảng mục 4), và chỉ đích danh mâu thuẫn với cái gì — "vô lí" trơ trọi không phải căn cứ.

## 3. Quy nạp toán học

Bốn khối, thiếu khối nào mất điểm khối đó: **cơ sở quy nạp** (kiểm P(n₀) bằng số cụ thể, không nói "hiển nhiên") → **giả thiết quy nạp** ("giả sử đúng với n = k ≥ n₀, tức là …", viết hẳn công thức ra) → **bước quy nạp** (chứng minh P(k) ⇒ P(k+1), chỉ rõ chỗ *dùng* giả thiết quy nạp) → **kết luận** ("theo nguyên lí quy nạp toán học, mệnh đề đúng ∀n ≥ n₀").

```
Chứng minh: 1 + 2 + … + n = n(n+1)/2, ∀n ∈ ℕ*.
Cơ sở: n = 1: VT = 1; VP = 1 · 2 / 2 = 1 ⇒ đúng.
Giả thiết quy nạp: giả sử đúng với n = k (k ≥ 1), tức 1 + 2 + … + k = k(k+1)/2.
Bước quy nạp: với n = k + 1,
  1 + 2 + … + k + (k+1) = k(k+1)/2 + (k+1)     (theo giả thiết quy nạp)
                        = (k+1)(k+2)/2         (đặt nhân tử chung k+1) — đúng là công thức tại n = k + 1
Kết luận: theo nguyên lí quy nạp toán học, đẳng thức đúng ∀n ∈ ℕ*.            ∎
Thử số: n = 10 ⇒ VT = 55; VP = 10 · 11 / 2 = 55 ✔
Biến thể: ∑k² = n(n+1)(2n+1)/6 → n = 5: 55 = 5 · 6 · 11 / 6 ✔ | quy nạp mạnh: "giả sử đúng với mọi m ≤ k"
```

## 4. Lượng từ và phủ định

| Ký hiệu / mệnh đề | Đọc, cách chứng minh | Phủ định |
|---|---|---|
| ∀x ∈ X, P(x) | với mọi — một phản ví dụ là đủ để bác bỏ | ∃x, ¬P(x) |
| ∃x ∈ X, P(x) | tồn tại — phải **chỉ ra** một x cụ thể (hoặc dùng định lí tồn tại) | ∀x, ¬P(x) |
| ∃!x ∈ X, P(x) | tồn tại duy nhất — chứng minh 2 phần: tồn tại **và** duy nhất | không tồn tại, hoặc tồn tại x₁ ≠ x₂ cùng thoả |
| P ⇒ Q ; P và Q | nếu … thì ; và | P và ¬Q ; ¬P hoặc ¬Q |
| ∀ε > 0, ∃δ > 0, ∀x: A ⇒ B | định nghĩa kiểu ε–δ | ∃ε > 0, ∀δ > 0, ∃x: A và ¬B |

Quy tắc máy móc: **đảo mọi lượng từ, phủ định phần kết**. Không được đổi thứ tự lượng từ — "∀x ∃y" khác hẳn "∃y ∀x".

## 5. Chứng minh ε–δ và ε–N

`lim(x→a) f(x) = L ⇔ ∀ε > 0, ∃δ > 0 sao cho ∀x: 0 < |x − a| < δ ⇒ |f(x) − L| < ε`
Trình tự: (1) nháp — chặn |f(x) − L| theo |x − a|; (2) **tuyên bố chọn δ**; (3) chứng minh xuôi từ δ ra ε.

```
Chứng minh lim(x→1) x² = 1.
Phân tích (nháp): |x² − 1| = |x − 1|·|x + 1|. Nếu |x − 1| < 1 thì 0 < x < 2 ⇒ |x + 1| < 3
  ⇒ |x² − 1| < 3|x − 1|; muốn nhỏ hơn ε cần |x − 1| < ε/3.
Chứng minh. Cho ε > 0 tuỳ ý. Chọn δ = min{1, ε/3} > 0.
  ∀x: 0 < |x − 1| < δ ⇒ |x − 1| < 1 ⇒ |x + 1| < 3
  ⇒ |x² − 1| = |x − 1|·|x + 1| < 3 · (ε/3) = ε.       Vậy lim(x→1) x² = 1.    ∎
Thử số: ε = 0,01 ⇒ δ = 0,00333…; khi |x − 1| < δ thì |x² − 1| < 0,00668 < 0,01 ✔

Dãy số: lim(n→∞) uₙ = L ⇔ ∀ε > 0, ∃N ∈ ℕ sao cho ∀n ≥ N: |uₙ − L| < ε.
Chứng minh lim (2n+1)/(n+1) = 2.
|uₙ − 2| = |(2n + 1 − 2n − 2)/(n + 1)| = 1/(n + 1).
Cho ε > 0. Chọn N = ⌈1/ε⌉. ∀n ≥ N: n + 1 > 1/ε ⇒ |uₙ − 2| = 1/(n + 1) < ε.    ∎
Thử số: ε = 0,01 ⇒ N = 100; n = 100 cho |u₁₀₀ − 2| = 1/101 ≈ 0,0099 < 0,01 ✔
```

Ba lỗi phải tránh: δ (hoặc N) phụ thuộc x (hoặc n); quên khẳng định δ > 0; bỏ `min{1, …}` khi phép chặn thô cần giới hạn miền trước.

## 6. Ma trận, định thức, hệ phương trình

Ma trận viết trong ngoặc vuông; hàng ký hiệu d₁, d₂, …, cột c₁, c₂, … **Ghi phép biến đổi sơ cấp ngay trên mũi tên**: `d₂ → d₂ − 2d₁`, `d₁ ↔ d₃`, `d₂ → (1/5)d₂`. Ảnh hưởng tới định thức: đổi chỗ hai hàng ⇒ det đổi dấu; nhân hàng với c ≠ 0 ⇒ det nhân c; cộng bội hàng này vào hàng khác ⇒ det **không đổi** (phép duy nhất an toàn khi tính det).

```
Tính định thức bằng cách đưa về tam giác trên:
D = | 1  3  2 |     d₂ → d₂ − 2d₁    | 1  3  2 |     d₃ → d₃ − (4/5)d₂   | 1  3  2 |
    | 2  1 −1 |  ───────────────►    | 0 −5 −5 |  ──────────────────►    | 0 −5 −5 |
    | 1 −1  1 |     d₃ → d₃ − d₁     | 0 −4 −1 |                         | 0  0  3 |
Cộng bội hàng không làm đổi định thức ⇒ D = 1 · (−5) · 3 = −15.
Kiểm chéo (phải nói rõ khai triển theo hàng/cột nào — chọn hàng/cột nhiều số 0 nhất); theo cột 1:
D = 1·(1·1 − (−1)(−1)) − 2·(3·1 − 2·(−1)) + 1·(3·(−1) − 2·1) = 0 − 10 − 5 = −15 ✔
Giải hệ bằng Gauss:  x + 3y + 2z = 13 ;  2x + y − z = 1 ;  x − y + z = 2
[A|b] = | 1  3  2 | 13 |  d₂ → d₂ − 2d₁  | 1  3  2 | 13 |  d₂ → (−1/5)d₂  | 1 3 2 | 13 |
        | 2  1 −1 |  1 | ──────────────► | 0 −5 −5 |−25 | ───────────────►| 0 1 1 |  5 |
        | 1 −1  1 |  2 |  d₃ → d₃ − d₁   | 0 −4 −1 |−11 |  d₃ → d₃ + 4d₂  | 0 0 3 |  9 |
r(A) = r(A|b) = 3 = số ẩn ⇒ hệ có nghiệm duy nhất          (định lí Kronecker–Capelli)
Thế ngược: 3z = 9 ⇒ z = 3; y = 5 − z = 2; x = 13 − 3y − 2z = 1.
Vậy hệ có nghiệm duy nhất (x; y; z) = (1; 2; 3).
Thử lại: 1 + 6 + 6 = 13 ✔ ; 2 + 2 − 3 = 1 ✔ ; 1 − 2 + 3 = 2 ✔
Ví dụ 2×2: det [3  2 ; 1  4] = 3 · 4 − 2 · 1 = 10 ≠ 0 ⇒ ma trận khả nghịch.
```
Kết luận theo hạng: r(A) = r(A|b) = số ẩn ⇒ nghiệm duy nhất; r(A) = r(A|b) < số ẩn ⇒ vô số nghiệm (nêu số tham số tự do = số ẩn − r); r(A) < r(A|b) ⇒ vô nghiệm.

## 7. Mức chi tiết: được phép bỏ qua vs phải viết ra

| Được phép bỏ qua | Phải viết ra |
|---|---|
| Biến đổi đại số thuần tuý (khai triển, rút gọn, quy đồng) | Tên định lí dùng ở mỗi bước then chốt |
| Số học trung gian, kiểm lại phép nhân ma trận | **Kiểm điều kiện áp dụng** định lí (liên tục, khả vi, đóng, bị chặn…) |
| Đạo hàm / nguyên hàm cơ bản trong bảng | Miền xác định, mẫu ≠ 0, điều kiện dưới căn |
| Lặp lại lập luận đã làm y hệt ("chứng minh tương tự") | Tính hội tụ **trước khi** hoán đổi lim ↔ ∑, lim ↔ ∫, đạo hàm dưới dấu tích phân |
| Hình minh hoạ, các bước quá quen ở phổ thông | det ≠ 0 trước khi viết A⁻¹; sự tồn tại của đối tượng trước khi đặt tên ("gọi x₀ là nghiệm…") |

Không bao giờ được dùng làm căn cứ: "dễ thấy", "hiển nhiên", "theo trực giác", "nhìn hình thấy ngay". Thay bằng: "theo định lí giá trị trung gian (f liên tục trên [a; b])", "vì dãy tăng và bị chặn trên (định lí hội tụ đơn điệu)".

## Ký hiệu

| Việc | Viết |
|---|---|
| Tập số; kết thúc chứng minh | ℕ, ℕ*, ℤ, ℚ, ℝ, ℂ, ℝⁿ ; ∎ hoặc □ hoặc (đpcm) |
| Thập phân; suy ra / tương đương | 0,25 (dấu phẩy) ; ⇒ , ⇔ (không dùng ⇒ thay cho "=") |
| Thuộc, chia hết, đồng dư; chuẩn, trị tuyệt đối | ∈ , ⋮ , a ≡ b (mod m) ; ‖x‖ , \|x\| |
| Ma trận, hạng, vết, chuyển vị; tổng, tích phân | A = [aᵢⱼ], r(A), tr(A), Aᵀ ; ∑(k=1..n) aₖ , ∫(a..b) f(x) dx |
| Viết tắt hợp lệ | gt (giả thiết), đpcm, cmt (chứng minh trên), đ/l (định lí), ĐKXĐ |
