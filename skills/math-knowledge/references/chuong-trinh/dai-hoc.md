# Toán đại cương bậc đại học

Dùng khi người dùng hỏi bài mức đại học: Giải tích 1, Giải tích 2, Đại số tuyến tính, Xác suất thống kê, Toán rời rạc — ôn thi giữa kỳ/cuối kỳ học phần đại cương. **Không dùng cho phổ thông** (lớp 1–12 xem file chương trình khác).
> Đây là mức **định hướng**, không phải khung bắt buộc: mỗi trường có đề cương riêng (tên học phần, số tín chỉ, thứ tự chương, độ sâu). Người dùng nói rõ đề cương thì bám theo họ.

Quy ước: dùng Unicode toán (ℝ ℕ ℤ ℚ ∈ ⊂ ∀ ∃ ⇒ ⇔ √ ∫ ∑ ∂ ∇ α β ε δ λ σ π ∞), không LaTeX. Số thập phân dấu phẩy (3,75); phân số trong câu 3/4; khoảng tin cậy viết (48,04; 51,96) — dấu **;** ngăn hai đầu mút vì dấu phẩy đã dùng cho thập phân.

**Không dùng file này khi:** người hỏi là học sinh phổ thông (lớp 1–12) — kể cả bài khó, phải giải trong phạm vi kiến thức của lớp đó, xem `chuong-trinh/tieu-hoc.md`, `thcs.md`, `thpt.md`.

**Mục lục:** [1. Giải tích 1 (hàm một biến)](#1-giải-tích-1-hàm-một-biến) · [2. Giải tích 2 (hàm nhiều biến)](#2-giải-tích-2-hàm-nhiều-biến) · [3. Đại số tuyến tính](#3-đại-số-tuyến-tính) · [4. Xác suất thống kê](#4-xác-suất-thống-kê) · [5. Toán rời rạc](#5-toán-rời-rạc)

---

## 1. Giải tích 1 (hàm một biến)

- **Giới hạn – liên tục:** giới hạn dãy/hàm, một phía, VCB–VCL tương đương, gián đoạn loại 1/loại 2.
- **Đạo hàm:** quy tắc, hàm hợp, hàm ẩn, tham số, vi phân dy = f′(x)dx, đạo hàm cấp cao.
- **Ứng dụng:** Rolle, Lagrange, L'Hôpital, khai triển Taylor–Maclaurin, khảo sát hàm, cực trị, tiệm cận.
- **Tích phân:** đổi biến, từng phần, phân thức hữu tỉ, tích phân suy rộng loại 1 & 2.
- **Chuỗi:** so sánh, d'Alembert, Cauchy, Leibniz, bán kính hội tụ R, chuỗi lũy thừa.
- **PTVP** (một số trường): tách biến, tuyến tính cấp 1, cấp 2 hệ số hằng.

Ký hiệu: lim(x→a), f′(x), f⁽ⁿ⁾(x), dy, ∫f(x)dx, ∫ₐᵇ, Σ(n=1→∞), R, o(x), O(x).

| Dạng thi hay gặp | Ví dụ (đã kiểm bằng sympy) |
|---|---|
| Giới hạn vô định 0/0 bằng L'Hôpital hoặc Taylor | lim(x→0) (sin x − x)/x³ = −1/6 |
| Vô định 1^∞ đưa về e | lim(x→∞) (1 + 1/x)ˣ = e |
| Khai triển Maclaurin đến cấp n | ln(1+x) = x − x²/2 + x³/3 − x⁴/4 + o(x⁴) |
| Tích phân từng phần | ∫₀¹ x·eˣ dx = 1 |
| Tích phân suy rộng: hội tụ hay phân kỳ | ∫₁^∞ dx/x² = 1 (hội tụ) |
| Xét hội tụ chuỗi | Σ 1/n² hội tụ (= π²/6); Σ n/(n²+1) phân kỳ (so sánh Σ 1/n) |
| PTVP tuyến tính cấp 1 | y′ + 2y = eˣ ⇒ y = C·e^(−2x) + eˣ/3 |
| PTVP cấp 2 hệ số hằng | y″ − 3y′ + 2y = 0 ⇒ y = C₁eˣ + C₂e^(2x) |

**Mức chặt chẽ:** khối kỹ thuật/kinh tế chỉ cần tính đúng và nêu tên định lý đã dùng ("theo L'Hôpital"), không chứng minh lại. Khối Toán/Sư phạm Toán cần định nghĩa ε–δ, ε–N, chứng minh liên tục/khả vi từ định nghĩa và kiểm đủ giả thiết trước khi áp dụng định lý.

## 2. Giải tích 2 (hàm nhiều biến)

- **Hàm nhiều biến:** miền xác định, giới hạn kép, liên tục, đạo hàm riêng, vi phân toàn phần.
- **Ứng dụng đạo hàm:** gradient, đạo hàm theo hướng, mặt phẳng tiếp diện, cực trị tự do (ma trận Hess), cực trị có điều kiện (Lagrange).
- **Tích phân bội:** kép, đổi thứ tự lấy tích phân, tọa độ cực; bội ba, tọa độ trụ và cầu.
- **Tích phân đường & mặt:** loại 1/loại 2, Green, Stokes, Gauss–Ostrogradski. **Chuỗi Fourier** (một số trường): khai triển trên [−π; π], hệ số aₙ, bₙ.

Ký hiệu: ∂f/∂x, f′ₓ, ∇f, ∂²f/∂x∂y, ∬_D f dxdy, ∭_V, ∮_C, div F, rot F, Jacobi J = ∂(x,y)/∂(u,v), λ (nhân tử Lagrange).

| Dạng thi hay gặp | Ví dụ (đã kiểm) |
|---|---|
| Gradient / đạo hàm theo hướng tại một điểm | f = x²y + y³ ⇒ ∇f(1;2) = (4; 13) |
| Cực trị tự do bằng ma trận Hess | f = x³ + y³ − 3xy: (0;0) điểm yên ngựa (det H = −9 < 0); (1;1) cực tiểu, f = −1 |
| Cực trị có điều kiện bằng nhân tử Lagrange | cực trị f = xy với ràng buộc x + y = 10 |
| Tích phân kép trên miền chữ nhật | ∬ xy dxdy, 0 ≤ x ≤ 1, 0 ≤ y ≤ 2, bằng 1 |
| Đổi sang tọa độ cực (nhớ nhân r) | ∬ e^(−x²−y²) dxdy trên x²+y² ≤ 1 = π(1 − e⁻¹) |
| Đổi thứ tự lấy tích phân | ∫₀¹∫ₓ¹ f dy dx viết lại thành ∫₀¹∫₀^y f dx dy |
| Dùng Green đổi tích phân đường thành tích phân kép | ∮_C (P dx + Q dy) = ∬_D (∂Q/∂x − ∂P/∂y) dxdy |

**Mức chặt chẽ:** đa số trường chỉ yêu cầu vẽ đúng miền D, đặt đúng cận, tính đúng — sai cận là mất phần lớn điểm. Khối Toán cần kiểm giả thiết Green/Stokes (miền đơn liên, đường kín, định hướng dương) và chứng minh giới hạn kép không tồn tại bằng hai hướng tiếp cận.

## 3. Đại số tuyến tính

- **Ma trận & định thức:** phép toán, Aᵀ, định thức cấp 2–4, khai triển Laplace, ma trận nghịch đảo.
- **Hệ phương trình tuyến tính:** Gauss, Gauss–Jordan, Cramer, Kronecker–Capelli, nghiệm tổng quát có tham số.
- **Không gian vector & ánh xạ tuyến tính:** độc lập/phụ thuộc tuyến tính, cơ sở, số chiều, hạng, không gian con, Ker và Im, ma trận của ánh xạ, đổi cơ sở.
- **Trị riêng – vector riêng:** đa thức đặc trưng, chéo hóa, chéo hóa trực giao, dạng toàn phương, luật quán tính Sylvester.

Ký hiệu: Aᵀ, A⁻¹, det(A) hoặc |A|, rank(A), tr(A), I (đơn vị), dim V, Ker f, Im f, λ, P⁻¹AP = D, ⟨u, v⟩, ‖u‖.

| Dạng thi hay gặp | Ví dụ (đã kiểm) |
|---|---|
| Định thức & hạng ma trận 3×3, 4×4 | A = [[2,1,1],[1,2,1],[1,1,2]]: det A = 4, rank A = 3 |
| Ma trận nghịch đảo 2×2 / 3×3 | B = [[1,2],[3,4]] ⇒ B⁻¹ = [[−2, 1],[3/2, −1/2]] |
| Giải hệ bằng Gauss hoặc Cramer | 2x+y−z=1; x−y+2z=5; 3x+2y+z=10 ⇒ (x;y;z) = (1;2;3), det = −10 |
| Biện luận hệ theo tham số m | so rank(A) với rank(A\|b) và số ẩn n |
| Kiểm tra hệ vector độc lập tuyến tính | C = [[1,2,3],[2,4,6],[1,1,1]] có rank = 2 nên 3 dòng phụ thuộc tuyến tính |
| Chéo hóa ma trận 3×3 | A ở trên: λ³ − 6λ² + 9λ − 4 = 0 ⇒ λ = 1 (bội 2), λ = 4; D = diag(1;1;4), P có cột (−1;−1;1), (1;0;1), (0;1;1) |
| Đưa dạng toàn phương về chính tắc | Lagrange (bổ sung bình phương) hoặc chéo hóa trực giao |

**Mức chặt chẽ:** phải ghi rõ từng phép biến đổi sơ cấp (d₂ → d₂ − 2d₁). Khối Toán cần chứng minh không gian con (đóng với cộng và nhân vô hướng), chứng minh cơ sở, và giải thích vì sao ma trận chéo hóa được — đủ n vector riêng độc lập tuyến tính.

## 4. Xác suất thống kê

- **Xác suất:** biến cố, xác suất có điều kiện, công thức nhân, xác suất đầy đủ, Bayes, độc lập.
- **Biến ngẫu nhiên:** rời rạc & liên tục, bảng phân phối, mật độ f(x), hàm phân phối F(x), kỳ vọng, phương sai, mốt, trung vị.
- **Phân phối:** nhị thức B(n;p), Poisson P(λ), đều, mũ, chuẩn N(μ;σ²), Student t, khi bình phương χ².
- **Vector ngẫu nhiên:** phân phối đồng thời, cov(X,Y), hệ số tương quan ρ.
- **Thống kê suy diễn:** x̄, s², ước lượng điểm & khoảng, kiểm định H₀/H₁, hồi quy tuyến tính đơn.

Ký hiệu: P(A), P(A|B), P(A∩B), Ā, E(X), Var(X) hoặc D(X), σ(X), X ~ N(μ; σ²), X ~ B(n; p), f(x), F(x), x̄, s², ρ(X,Y), α, z_(α/2), Φ(z).

| Dạng thi hay gặp | Ví dụ (đã kiểm) |
|---|---|
| Xác suất đầy đủ + Bayes | nhà máy A làm 60% (1% lỗi), B làm 40% (2% lỗi): P(lỗi) = 0,014; P(A\|lỗi) = 3/7 ≈ 0,4286 |
| Lập bảng phân phối, tính E(X), Var(X) | X ~ B(5; 0,2): E(X) = 1; Var(X) = 0,8; P(X = 2) = 0,2048 |
| Tìm hằng số c của hàm mật độ rồi tính E(X) | từ điều kiện ∫f(x)dx = 1 trên miền xác định |
| Tính xác suất phân phối chuẩn qua Φ(z) | X ~ N(70; 5²): P(X > 75) ≈ 0,1587; P(65 < X < 75) ≈ 0,6827 |
| Tìm phân phối của hàm biến ngẫu nhiên Y = g(X) | qua F_Y(y) = P(g(X) ≤ y) rồi đạo hàm |
| Khoảng tin cậy cho trung bình | n = 36, x̄ = 50, σ = 6, độ tin cậy 95% ⇒ 50 ± 1,96·1 = (48,04; 51,96) |
| Kiểm định giả thuyết về trung bình / tỉ lệ | so z_qs với z_(α/2), kết luận bác bỏ hay chưa bác bỏ H₀ |
| Poisson xấp xỉ nhị thức khi n lớn, p nhỏ | P(2): P(X = 0) = e⁻² ≈ 0,1353 |

**Mức chặt chẽ:** phải gọi tên biến cố / biến ngẫu nhiên rõ ràng trước khi tính — đây là chỗ mất điểm nhiều nhất — và kết luận bằng câu tiếng Việt có đơn vị. Khối kỹ thuật/kinh tế chỉ cần dùng đúng công thức và tra bảng; khối Toán cần chứng minh tính chất kỳ vọng, dùng hàm đặc trưng, phát biểu đúng luật số lớn và định lý giới hạn trung tâm.

## 5. Toán rời rạc

- **Logic & tập hợp:** mệnh đề, bảng chân trị, tương đương logic, vị từ, lượng từ, quan hệ, ánh xạ.
- **Tổ hợp:** quy tắc cộng/nhân, chỉnh hợp, tổ hợp, hoán vị, nhị thức Newton, bao hàm–loại trừ, chuồng bồ câu.
- **Hệ thức truy hồi:** truy hồi tuyến tính hệ số hằng, phương trình đặc trưng, hàm sinh.
- **Số học:** chia hết, Euclid, số nguyên tố, đồng dư, Fermat nhỏ, hàm Euler φ(n).
- **Đồ thị:** bậc đỉnh, đường đi, chu trình, Euler, Hamilton, cây khung nhỏ nhất (Kruskal, Prim), Dijkstra, tô màu.
- **Đại số Boole:** dạng chuẩn tắc, bản đồ Karnaugh, mạch logic.

Ký hiệu: ¬p, p ∧ q, p ∨ q, p ⇒ q, p ⇔ q, |A| (lực lượng), A × B, ⊕ (XOR), Aⁿₖ, Cⁿₖ hoặc C(n,k), n!, a ≡ b (mod n), gcd(a,b), φ(n), G = (V, E), deg(v), Kₙ, O(n), O(n log n), O(2ⁿ).

| Dạng thi hay gặp | Ví dụ (đã kiểm) |
|---|---|
| Bảng chân trị, chứng minh hai mệnh đề tương đương | ¬(p ∧ q) ⇔ ¬p ∨ ¬q (De Morgan) |
| Đếm bằng tổ hợp / bao hàm–loại trừ | chọn 3 trong 10 sinh viên: C(10,3) = 120 |
| Chứng minh bằng quy nạp toán học | 1² + 2² + … + n² = n(n+1)(2n+1)/6 |
| Nguyên lý chuồng bồ câu | chọn 5 số bất kỳ trong {1,…,8} luôn có 2 số tổng bằng 9 (4 "chuồng": {1,8},{2,7},{3,6},{4,5}) |
| Giải hệ thức truy hồi | aₙ = 2aₙ₋₁ + 1, a₁ = 1 ⇒ aₙ = 2ⁿ − 1 (a₅ = 31) |
| Euclid, đồng dư, lũy thừa mod | gcd(1071, 462) = 21; 3x ≡ 1 (mod 7) ⇒ x ≡ 5; 7¹⁰⁰ ≡ 9 (mod 13) |
| Hàm Euler / Fermat nhỏ | φ(360) = 96 |
| Đồ thị: bậc, Euler, cây khung, đường đi ngắn nhất | K₅ có C(5,2) = 10 cạnh; có chu trình Euler ⇔ liên thông và mọi đỉnh bậc chẵn |
| Đánh giá độ phức tạp thuật toán | vòng lặp lồng 2 lớp là O(n²); tìm kiếm nhị phân là O(log n) |

**Mức chặt chẽ:** quy nạp phải đủ 3 bước (cơ sở n = 1 → giả thiết n = k → chứng minh n = k+1), thiếu bước cơ sở là mất điểm. Bài đếm phải nói rõ có phân biệt thứ tự hay không (chỉnh hợp hay tổ hợp). Bài đồ thị nên vẽ hình kèm bảng kề. Khối Công nghệ thông tin nhấn mạnh thuật toán và độ phức tạp hơn chứng minh hình thức.
