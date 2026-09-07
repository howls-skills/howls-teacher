# Dạng toán Giải tích (THPT – Đại học)

Mở file này khi chuyên đề cần soạn thuộc mảng **giới hạn – liên tục – đạo hàm (lớp 11)**, **ứng dụng đạo hàm và khảo sát hàm số (lớp 12)**, **nguyên hàm – tích phân (lớp 12)**.
Nếu đề bài chỉ nói về dãy số – cấp số, lượng giác, tổ hợp – xác suất, hình học hay đại số THCS thì **không** dùng file này, mở file dạng toán tương ứng.
Ba dạng cuối (U.1 – U.3) là giải tích đại học, chỉ lấy khi dạy lớp chuyên / ôn thi đại học.

Quy ước: mọi số trong ví dụ đã được kiểm bằng sympy. Khi soạn bài mới, **đổi số phải kiểm lại** trước khi ghi. Ký hiệu viết thẳng (∫, lim, Δ, √, ⇔), không dùng LaTeX; phân số viết dạng a/b.

---

# GIỚI HẠN – LIÊN TỤC – ĐẠO HÀM (lớp 11)

## G11.1. Giới hạn của dãy số
- **Nhận dạng:** có ký hiệu lim với n → +∞; biểu thức là **phân thức theo n** hoặc chứa aⁿ, √n. Đề hay viết "Tính lim uₙ".
- **Các bước:** (1) Xác định **bậc cao nhất** của tử và của mẫu. (2) Chia cả tử và mẫu cho nⁿ bậc cao nhất **của mẫu**. (3) Thay các giới hạn cơ bản 1/n → 0, 1/n² → 0. (4) Kết luận, ghi rõ giới hạn là số hữu hạn hay ±∞.
- **Công thức nhanh:** lim 1/nᵏ = 0 (k > 0) · lim qⁿ = 0 khi |q| < 1 · bậc tử = bậc mẫu ⇒ lim = tỉ số hệ số bậc cao nhất · bậc tử < bậc mẫu ⇒ lim = 0 · bậc tử > bậc mẫu ⇒ lim = ±∞.
- **Ví dụ.** a) Tính lim (3n² − 2n + 1)/(2n² + n). b) Tính lim (2n + 1)/(n² + 3).
  ```
  a) Bậc cao nhất của mẫu là n². Chia cả tử và mẫu cho n²:
       (3n² − 2n + 1)/(2n² + n) = (3 − 2/n + 1/n²)/(2 + 1/n)
     Khi n → +∞ thì 1/n → 0 và 1/n² → 0, nên
       lim (3n² − 2n + 1)/(2n² + n) = (3 − 0 + 0)/(2 + 0) = 3/2
     Vậy giới hạn bằng 3/2.

  b) Bậc cao nhất của mẫu là n². Chia cả tử và mẫu cho n²:
       (2n + 1)/(n² + 3) = (2/n + 1/n²)/(1 + 3/n²)
     Khi n → +∞:
       lim (2n + 1)/(n² + 3) = (0 + 0)/(1 + 0) = 0
     Vậy giới hạn bằng 0.
  ```
- **Lỗi 1:** chia cho bậc cao nhất **của tử** thay vì của mẫu, dẫn tới mẫu ra 0 rồi kết luận sai là +∞.
- **Lỗi 2:** viết "lim = ∞/∞" như một kết quả. ∞/∞ là **dạng vô định**, phải khử rồi mới kết luận.

## G11.2. Giới hạn của hàm số và các dạng vô định (0/0, ∞/∞, ∞ − ∞)
- **Nhận dạng:** lim với x → a hoặc x → ±∞. Thay trực tiếp x = a ra 0/0, ∞/∞ hoặc ∞ − ∞ ⇒ **dạng vô định**, phải biến đổi.
- **Các bước:** (1) **Thay x = a trước** để biết có vô định hay không. (2) Dạng 0/0: phân tích thành nhân tử rồi rút gọn (hoặc nhân liên hợp nếu có căn). (3) Dạng ∞/∞: chia cho lũy thừa cao nhất của mẫu. (4) Dạng ∞ − ∞: nhân liên hợp để đưa về phân thức. (5) Thay giá trị và kết luận.
- **Công thức nhanh:** (a² − b²) = (a − b)(a + b) · liên hợp của √A − B là √A + B · (x³ − a³) = (x − a)(x² + ax + a²) · với x → +∞ thì √(x²) = x, với x → −∞ thì √(x²) = −x.
- **Ví dụ.** a) Tính lim khi x → 2 của (x² − 4)/(x − 2). b) Tính lim khi x → +∞ của (√(x² + 3x) − x).
  ```
  a) Thay x = 2: tử = 0, mẫu = 0 ⇒ dạng vô định 0/0.
     Phân tích tử thành nhân tử:
       (x² − 4)/(x − 2) = (x − 2)(x + 2)/(x − 2) = x + 2   (với x ≠ 2)
     Do đó lim khi x → 2 của (x² − 4)/(x − 2) = 2 + 2 = 4.
     Vậy giới hạn bằng 4.

  b) Khi x → +∞: √(x² + 3x) → +∞ và x → +∞ ⇒ dạng vô định ∞ − ∞.
     Nhân và chia cho liên hợp √(x² + 3x) + x:
       √(x² + 3x) − x = (x² + 3x − x²)/(√(x² + 3x) + x) = 3x/(√(x² + 3x) + x)
     Chia cả tử và mẫu cho x (x > 0 nên √(x²) = x):
       = 3/(√(1 + 3/x) + 1)
     Khi x → +∞ thì 3/x → 0, nên giới hạn = 3/(√1 + 1) = 3/2.
     Vậy giới hạn bằng 3/2.
  ```
- **Lỗi 1:** rút gọn (x − 2) mà **quên điều kiện x ≠ 2**; trong giới hạn điều đó hợp lệ vì x chỉ tiến tới 2 chứ không bằng 2, nhưng học sinh viết "= x + 2 với mọi x" là sai bản chất.
- **Lỗi 2:** khi x → −∞ vẫn viết √(x²) = x. Đúng là √(x²) = |x| = −x, làm sai dấu toàn bài.

## G11.3. Hàm số liên tục – xét tính liên tục và tìm tham số
- **Nhận dạng:** hàm cho bằng **nhiều công thức theo khoảng** (hàm ghép), đề hỏi "xét tính liên tục tại x₀" hoặc "tìm m để hàm số liên tục tại x₀ / trên ℝ".
- **Các bước:** (1) Tính f(x₀) theo công thức áp dụng đúng tại x₀. (2) Tính giới hạn trái lim khi x → x₀⁻. (3) Tính giới hạn phải lim khi x → x₀⁺. (4) So sánh: hàm liên tục tại x₀ ⇔ ba giá trị bằng nhau. (5) Nếu có tham số thì cho ba giá trị bằng nhau rồi giải ra m.
- **Công thức nhanh:** f liên tục tại x₀ ⇔ lim khi x → x₀ của f(x) = f(x₀) · nếu hàm ghép chỉ đổi công thức tại x₀ thì phải xét cả hai phía · đa thức, phân thức hữu tỉ, căn, lượng giác liên tục trên tập xác định của chúng.
- **Ví dụ.** Cho f(x) = (x² − 9)/(x − 3) khi x ≠ 3 và f(3) = m. Tìm m để hàm số liên tục tại x₀ = 3.
  ```
  Với x ≠ 3:
    f(x) = (x² − 9)/(x − 3) = (x − 3)(x + 3)/(x − 3) = x + 3
  Giới hạn khi x → 3:
    lim f(x) = lim (x + 3) = 3 + 3 = 6
  Giá trị của hàm tại x₀ = 3:
    f(3) = m
  Hàm số liên tục tại x₀ = 3 ⇔ lim f(x) = f(3) ⇔ 6 = m
  Vậy m = 6.
  ```
- **Lỗi 1:** chỉ tính giới hạn mà **quên tính f(x₀)**, rồi kết luận liên tục vì "giới hạn tồn tại".
- **Lỗi 2:** với hàm ghép hai công thức khác nhau hai bên x₀, chỉ xét **một phía** rồi kết luận.

## G11.4. Đạo hàm – định nghĩa, quy tắc và ý nghĩa (vận tốc tức thời)
- **Nhận dạng:** đề yêu cầu "tính đạo hàm bằng định nghĩa", "tính y′", hoặc cho phương trình chuyển động s(t) và hỏi **vận tốc tức thời / gia tốc** tại thời điểm t₀.
- **Các bước:** (1) Nếu bài yêu cầu định nghĩa: lập tỉ số [f(x₀ + h) − f(x₀)]/h rồi cho h → 0. (2) Nếu tính thường: nhận dạng phép toán (tổng, tích, thương, hợp) rồi áp quy tắc. (3) Với bài chuyển động: v(t) = s′(t), a(t) = v′(t). (4) Thay t₀ và **ghi kèm đơn vị** (m/s, m/s²).
- **Công thức nhanh:** (xⁿ)′ = n·xⁿ⁻¹ · (√x)′ = 1/(2√x) · (u·v)′ = u′v + uv′ · (u/v)′ = (u′v − uv′)/v² · (uⁿ)′ = n·uⁿ⁻¹·u′ · (sin x)′ = cos x · (eˣ)′ = eˣ · v(t) = s′(t) · a(t) = s″(t).
- **Ví dụ.** a) Dùng định nghĩa tính đạo hàm của f(x) = x² tại x₀ = 3. b) Một vật chuyển động có s(t) = t³ − 3t² + 2 (s tính bằng mét, t bằng giây). Tính vận tốc tức thời tại t = 3 s.
  ```
  a) Với số gia h ≠ 0:
       [f(3 + h) − f(3)]/h = [(3 + h)² − 3²]/h = (9 + 6h + h² − 9)/h = (6h + h²)/h = 6 + h
     Cho h → 0:
       f′(3) = lim (6 + h) = 6
     Vậy f′(3) = 6.

  b) Vận tốc tức thời là đạo hàm của quãng đường theo thời gian:
       v(t) = s′(t) = 3t² − 6t  (m/s)
     Thay t = 3:
       v(3) = 3 · 3² − 6 · 3 = 27 − 18 = 9 (m/s)
     Vậy vận tốc tức thời tại t = 3 s là 9 m/s.
  ```
- **Lỗi 1:** dùng quy tắc thương (u/v)′ nhưng viết tử là u′v + uv′ (nhớ nhầm sang quy tắc tích); tử của thương phải là **u′v − uv′**.
- **Lỗi 2:** trả lời vận tốc mà lấy s(3) thay vì s′(3), tức nhầm **quãng đường** với **vận tốc**; hoặc quên đơn vị m/s.

## G11.5. Phương trình tiếp tuyến của đồ thị hàm số
- **Nhận dạng:** đề có cụm "viết phương trình tiếp tuyến của đồ thị (C)" kèm một trong ba dữ kiện: **tại điểm có hoành độ x₀**, **tại điểm M(x₀; y₀) thuộc (C)**, hoặc **biết hệ số góc k**.
- **Các bước:** (1) Tính y′. (2) Nếu biết x₀: tính y₀ = f(x₀) và k = f′(x₀). (3) Nếu biết hệ số góc k: giải f′(x₀) = k để tìm x₀ rồi tính y₀. (4) Thay vào công thức tiếp tuyến. (5) Rút gọn về dạng y = ax + b.
- **Công thức nhanh:** y = f′(x₀)·(x − x₀) + y₀ · hệ số góc k = f′(x₀) · tiếp tuyến song song với y = ax + b ⇒ k = a · tiếp tuyến vuông góc với y = ax + b ⇒ k = −1/a.
- **Ví dụ.** Cho hàm số y = x³ − 3x + 1 có đồ thị (C). Viết phương trình tiếp tuyến của (C) tại điểm có hoành độ x₀ = 2.
  ```
  Tung độ tiếp điểm:
    y₀ = 2³ − 3 · 2 + 1 = 8 − 6 + 1 = 3
  Đạo hàm:
    y′ = 3x² − 3
  Hệ số góc của tiếp tuyến:
    k = y′(2) = 3 · 2² − 3 = 12 − 3 = 9
  Phương trình tiếp tuyến:
    y = 9(x − 2) + 3 = 9x − 18 + 3
    y = 9x − 15
  Vậy tiếp tuyến cần tìm là y = 9x − 15.
  ```
- **Lỗi 1:** thay nhầm — lấy **y₀ = f′(x₀)** và **k = f(x₀)**, tức đảo vai trò tung độ và hệ số góc.
- **Lỗi 2:** viết y = f′(x₀)·(x − x₀) mà **quên cộng y₀**, làm tiếp tuyến đi qua gốc tọa độ.

---

# ỨNG DỤNG ĐẠO HÀM – KHẢO SÁT HÀM SỐ (lớp 12)

## G12.1. Tính đơn điệu của hàm số (kể cả bài có tham số)
- **Nhận dạng:** "xét sự đồng biến, nghịch biến", "tìm khoảng đơn điệu", hoặc "tìm m để hàm số **đồng biến trên ℝ**".
- **Các bước:** (1) Tìm tập xác định. (2) Tính y′. (3) Giải y′ = 0. (4) Lập bảng xét dấu y′. (5) Kết luận: y′ > 0 ⇒ đồng biến, y′ < 0 ⇒ nghịch biến, ghi theo **khoảng**. (6) Bài tham số: chuyển về điều kiện y′ ≥ 0 với mọi x (hoặc y′ ≤ 0) rồi xét dấu Δ.
- **Công thức nhanh:** y′ > 0 trên K ⇒ hàm đồng biến trên K · tam thức ax² + bx + c ≥ 0 với mọi x ⇔ a > 0 và Δ ≤ 0 · với y = ax³ + bx² + cx + d (a ≠ 0) thì y′ = 3ax² + 2bx + c.
- **Ví dụ.** a) Xét tính đơn điệu của y = x³ − 3x² + 2. b) Tìm m để hàm số y = x³ − 3x² + mx đồng biến trên ℝ.
  ```
  a) Tập xác định: D = ℝ
     y′ = 3x² − 6x = 3x(x − 2)
     y′ = 0 ⇔ x = 0 hoặc x = 2
     Xét dấu: y′ > 0 khi x < 0 hoặc x > 2; y′ < 0 khi 0 < x < 2.
     Vậy hàm số đồng biến trên (−∞; 0) và (2; +∞), nghịch biến trên (0; 2).

  b) Tập xác định: D = ℝ
     y′ = 3x² − 6x + m
     Hàm số đồng biến trên ℝ ⇔ y′ ≥ 0 với mọi x ∈ ℝ
     Vì a = 3 > 0 nên điều kiện là Δ′ ≤ 0:
       Δ′ = (−3)² − 3 · m = 9 − 3m
       9 − 3m ≤ 0 ⇔ m ≥ 3
     Vậy m ≥ 3.
  ```
- **Lỗi 1:** kết luận "đồng biến trên (−∞; 0) ∪ (2; +∞)". Phải viết **"và"** hoặc liệt kê hai khoảng, không dùng dấu hợp.
- **Lỗi 2:** bài tham số dùng điều kiện y′ > 0 với mọi x (Δ < 0) mà bỏ mất trường hợp dấu bằng; điều kiện đúng là **y′ ≥ 0 ⇔ Δ ≤ 0**.

## G12.2. Cực trị của hàm số
- **Nhận dạng:** "tìm điểm cực đại, cực tiểu", "tìm giá trị cực trị", "hàm số có bao nhiêu điểm cực trị".
- **Các bước:** (1) Tìm tập xác định. (2) Tính y′ và giải y′ = 0. (3) Lập bảng xét dấu y′. (4) Điểm mà y′ **đổi dấu từ + sang −** là cực đại; **từ − sang +** là cực tiểu. (5) Tính giá trị cực trị y(x₀). (6) Kết luận đủ cả điểm và giá trị.
- **Công thức nhanh:** y′(x₀) = 0 và y″(x₀) < 0 ⇒ x₀ là điểm cực đại · y′(x₀) = 0 và y″(x₀) > 0 ⇒ x₀ là điểm cực tiểu · hàm bậc ba có 2 cực trị ⇔ y′ = 0 có 2 nghiệm phân biệt ⇔ Δ > 0.
- **Ví dụ.** Tìm cực trị của hàm số y = x³ − 3x² − 9x + 5.
  ```
  Tập xác định: D = ℝ
  y′ = 3x² − 6x − 9 = 3(x² − 2x − 3) = 3(x + 1)(x − 3)
  y′ = 0 ⇔ x = −1 hoặc x = 3
  Xét dấu y′: y′ > 0 khi x < −1; y′ < 0 khi −1 < x < 3; y′ > 0 khi x > 3.
  Tại x = −1 đạo hàm đổi dấu từ + sang − ⇒ điểm cực đại:
    y(−1) = (−1)³ − 3 · (−1)² − 9 · (−1) + 5 = −1 − 3 + 9 + 5 = 10
  Tại x = 3 đạo hàm đổi dấu từ − sang + ⇒ điểm cực tiểu:
    y(3) = 3³ − 3 · 3² − 9 · 3 + 5 = 27 − 27 − 27 + 5 = −22
  Vậy hàm số đạt cực đại tại x = −1 với y_CĐ = 10 và đạt cực tiểu tại x = 3 với y_CT = −22.
  ```
- **Lỗi 1:** kết luận ngay "y′ = 0 ⇒ là điểm cực trị" mà **không xét dấu**; ví dụ y = x³ có y′(0) = 0 nhưng x = 0 không là cực trị.
- **Lỗi 2:** nhầm **điểm cực trị** (giá trị x₀) với **giá trị cực trị** (giá trị y). Đề hỏi "giá trị cực đại" mà trả lời x = −1 là sai.

## G12.3. Giá trị lớn nhất – giá trị nhỏ nhất trên một đoạn
- **Nhận dạng:** "tìm GTLN, GTNN của hàm số **trên đoạn [a; b]**"; luôn có đoạn đóng kèm theo.
- **Các bước:** (1) Kiểm tra hàm xác định và liên tục trên [a; b]. (2) Tính y′, giải y′ = 0. (3) **Loại các nghiệm nằm ngoài [a; b]**. (4) Tính giá trị hàm tại các nghiệm còn lại và tại **hai đầu mút a, b**. (5) So sánh các số vừa tính, chọn số lớn nhất và nhỏ nhất.
- **Công thức nhanh:** max y trên [a;b] = giá trị lớn nhất trong {f(a), f(b), f(xᵢ)} với xᵢ là nghiệm của y′ = 0 thuộc [a;b] · trên đoạn đóng, hàm liên tục **luôn** có GTLN và GTNN · trên khoảng mở phải lập bảng biến thiên, không chỉ so sánh giá trị.
- **Ví dụ.** Tìm giá trị lớn nhất và giá trị nhỏ nhất của y = x³ − 3x + 2 trên đoạn [0; 2].
  ```
  Hàm số liên tục trên đoạn [0; 2].
  y′ = 3x² − 3
  y′ = 0 ⇔ x² = 1 ⇔ x = 1 hoặc x = −1
  Nghiệm x = −1 ∉ [0; 2] nên loại; giữ lại x = 1.
  Tính giá trị tại x = 1 và tại hai đầu mút:
    y(0) = 0 − 0 + 2 = 2
    y(1) = 1 − 3 + 2 = 0
    y(2) = 8 − 6 + 2 = 4
  So sánh: 0 < 2 < 4
  Vậy max y = 4 tại x = 2 và min y = 0 tại x = 1 (trên đoạn [0; 2]).
  ```
- **Lỗi 1:** **quên tính giá trị tại hai đầu mút** a và b, chỉ so sánh các điểm cực trị bên trong.
- **Lỗi 2:** giữ lại nghiệm của y′ = 0 nằm **ngoài** đoạn (ở đây là x = −1) rồi lấy giá trị đó làm GTNN.

## G12.4. Bài toán tối ưu thực tế (dùng GTLN – GTNN)
- **Nhận dạng:** bài có ngữ cảnh đời sống (làm hộp, rào vườn, cắt tôn, chi phí, lợi nhuận) và hỏi "**lớn nhất / nhỏ nhất / tiết kiệm nhất**".
- **Các bước:** (1) **Đặt ẩn x** cho đại lượng thay đổi, nêu **điều kiện của x** (thường 0 < x < a). (2) Lập hàm mục tiêu theo x (thể tích, diện tích, chi phí). (3) Tính đạo hàm, giải bằng 0. (4) Lập bảng biến thiên trên khoảng điều kiện. (5) Kết luận **kèm đơn vị** và trả lời đúng câu hỏi thực tế.
- **Công thức nhanh:** hộp không nắp từ tấm vuông cạnh a, cắt 4 góc cạnh x: V = x(a − 2x)² · hình chữ nhật chu vi p: S lớn nhất khi là hình vuông · hình chữ nhật diện tích S: chu vi nhỏ nhất khi là hình vuông · V hộp chữ nhật = dài · rộng · cao.
- **Ví dụ.** Bác Sáu có một tấm tôn hình vuông cạnh 12 dm. Bác cắt bỏ ở bốn góc bốn hình vuông bằng nhau cạnh x (dm) rồi gấp lên thành một cái thùng không nắp. Tìm x để thùng có thể tích lớn nhất.
  ```
  Đặt cạnh hình vuông cắt đi là x (dm), điều kiện 0 < x < 6.
  Đáy thùng là hình vuông cạnh (12 − 2x), chiều cao thùng là x.
  Thể tích thùng:
    V(x) = x(12 − 2x)²   (dm³)
  Đạo hàm:
    V′(x) = (12 − 2x)² + x · 2(12 − 2x) · (−2) = (12 − 2x)[(12 − 2x) − 4x]
          = (12 − 2x)(12 − 6x)
  V′(x) = 0 ⇔ x = 6 (loại vì x < 6) hoặc x = 2
  Xét dấu trên (0; 6): V′ > 0 khi 0 < x < 2; V′ < 0 khi 2 < x < 6.
  Do đó V đạt lớn nhất tại x = 2:
    V(2) = 2 · (12 − 2 · 2)² = 2 · 8² = 2 · 64 = 128 (dm³)
  Vậy bác Sáu cắt bốn hình vuông cạnh 2 dm; thùng có thể tích lớn nhất là 128 dm³.
  ```
- **Lỗi 1:** **quên đặt điều kiện cho ẩn** (0 < x < 6), rồi nhận nghiệm x = 6 làm đáp số dù khi đó đáy thùng bằng 0.
- **Lỗi 2:** trả lời giá trị lớn nhất của hàm (128) khi đề hỏi **cạnh cắt x**, hoặc ngược lại; và quên đơn vị dm³.

## G12.5. Tiệm cận đứng – tiệm cận ngang
- **Nhận dạng:** hàm **phân thức** y = P(x)/Q(x), đề hỏi "tìm tiệm cận", "đồ thị có bao nhiêu đường tiệm cận".
- **Các bước:** (1) Tìm tập xác định (giải Q(x) = 0). (2) Với mỗi nghiệm x₀ của mẫu, tính giới hạn một phía; nếu ra ±∞ thì x = x₀ là **tiệm cận đứng**. (3) Tính giới hạn khi x → +∞ và x → −∞; nếu ra số hữu hạn L thì y = L là **tiệm cận ngang**. (4) Kết luận đủ cả hai loại.
- **Công thức nhanh:** với y = (ax + b)/(cx + d), c ≠ 0: tiệm cận đứng x = −d/c, tiệm cận ngang y = a/c · bậc tử < bậc mẫu ⇒ tiệm cận ngang y = 0 · bậc tử > bậc mẫu ⇒ **không có** tiệm cận ngang · nếu x₀ là nghiệm chung của tử và mẫu thì phải rút gọn trước, có thể mất tiệm cận đứng.
- **Ví dụ.** Tìm các đường tiệm cận của đồ thị hàm số y = (2x − 1)/(x + 3).
  ```
  Tập xác định: D = ℝ \ {−3}
  Tiệm cận đứng: xét x → −3
    Khi x → −3⁻ thì (x + 3) → 0⁻ và (2x − 1) → −7, nên y → +∞
    Khi x → −3⁺ thì (x + 3) → 0⁺ và (2x − 1) → −7, nên y → −∞
    Vậy đường thẳng x = −3 là tiệm cận đứng.
  Tiệm cận ngang: chia cả tử và mẫu cho x
    y = (2 − 1/x)/(1 + 3/x)
    Khi x → +∞ và khi x → −∞ đều có y → (2 − 0)/(1 + 0) = 2
    Vậy đường thẳng y = 2 là tiệm cận ngang.
  Kết luận: đồ thị có tiệm cận đứng x = −3 và tiệm cận ngang y = 2.
  ```
- **Lỗi 1:** viết tiệm cận đứng là **x = 3** (đổi dấu sai): mẫu x + 3 = 0 cho x = −3.
- **Lỗi 2:** ghi tiệm cận dưới dạng một **số** ("tiệm cận ngang là 2"); phải viết thành **phương trình đường thẳng** y = 2.

## G12.6. Khảo sát và vẽ đồ thị hàm số
- **Nhận dạng:** "khảo sát sự biến thiên và vẽ đồ thị hàm số"; luôn phải có **bảng biến thiên** đầy đủ.
- **Các bước:** (1) Tập xác định. (2) Tính y′, giải y′ = 0. (3) Tính giới hạn tại ±∞ (và tại tiệm cận nếu có). (4) **Lập bảng biến thiên** (dòng x, dòng y′, dòng y). (5) Nêu khoảng đơn điệu và cực trị đọc từ bảng. (6) Lấy thêm vài điểm (giao với Oy, Ox) rồi vẽ đồ thị.
- **Công thức nhanh:** bảng biến thiên gồm đúng 3 dòng: x – y′ – y · mũi tên ↗ khi y′ > 0, ↘ khi y′ < 0 · hàm bậc ba a > 0: hai đầu là −∞ và +∞ · giao Oy: cho x = 0 · điểm uốn của bậc ba: y″ = 0.
- **Ví dụ.** Khảo sát sự biến thiên và vẽ đồ thị hàm số y = x³ − 3x + 1.
  ```
  1) Tập xác định: D = ℝ
  2) y′ = 3x² − 3 = 3(x − 1)(x + 1)
     y′ = 0 ⇔ x = −1 hoặc x = 1
     y(−1) = (−1)³ − 3(−1) + 1 = −1 + 3 + 1 = 3
     y(1)  = 1³ − 3 · 1 + 1 = 1 − 3 + 1 = −1
  3) Giới hạn: lim khi x → −∞ của y = −∞;  lim khi x → +∞ của y = +∞
  4) Bảng biến thiên:

  x     −∞        −1         1        +∞
  y′        +      0    −     0    +
  y     −∞  ↗     3   ↘      −1  ↗   +∞

  5) Hàm số đồng biến trên (−∞; −1) và (1; +∞), nghịch biến trên (−1; 1).
     Cực đại tại x = −1, y_CĐ = 3.  Cực tiểu tại x = 1, y_CT = −1.
  6) Điểm phụ: giao với Oy tại (0; 1); y″ = 6x = 0 ⇒ điểm uốn (0; 1).
     Đồ thị là đường cong bậc ba nhận điểm uốn (0; 1) làm tâm đối xứng.
  ```
- **Lỗi 1:** trong bảng biến thiên ghi **giá trị y′** ở dòng y′ thay vì ghi **dấu** (+ / −) và số 0 tại nghiệm.
- **Lỗi 2:** dòng y ở hai đầu bảng ghi giá trị hàm thay vì **giới hạn** −∞ và +∞; hoặc vẽ mũi tên ngược chiều với dấu của y′.

## G12.7. Tương giao của hai đồ thị – biện luận số nghiệm
- **Nhận dạng:** "tìm giao điểm của (C) và d", "tìm m để phương trình có **3 nghiệm phân biệt**", "biện luận theo m số nghiệm".
- **Các bước:** (1) Lập **phương trình hoành độ giao điểm** f(x) = g(x). (2) Nếu giải trực tiếp được thì giải rồi thay tìm tung độ. (3) Nếu có tham số: cô lập m về dạng f(x) = m. (4) Lập bảng biến thiên của f(x). (5) **Số nghiệm = số giao điểm của đường thẳng nằm ngang y = m với đồ thị**; đọc từ bảng biến thiên và chia đủ các trường hợp.
- **Công thức nhanh:** số nghiệm của f(x) = m = số điểm chung của đồ thị y = f(x) với đường y = m · với hàm bậc ba có y_CĐ > y_CT: m > y_CĐ hoặc m < y_CT ⇒ 1 nghiệm; m = y_CĐ hoặc m = y_CT ⇒ 2 nghiệm; y_CT < m < y_CĐ ⇒ 3 nghiệm.
- **Ví dụ.** Biện luận theo m số nghiệm của phương trình x³ − 3x + 1 = m.
  ```
  Xét hàm số y = x³ − 3x + 1 (đã khảo sát ở G12.6) với bảng biến thiên:

  x     −∞        −1         1        +∞
  y′        +      0    −     0    +
  y     −∞  ↗     3   ↘      −1  ↗   +∞

  Số nghiệm của phương trình bằng số giao điểm của đồ thị (C) với đường thẳng y = m.
  Dựa vào bảng biến thiên:
    • m > 3 hoặc m < −1  : phương trình có 1 nghiệm.
    • m = 3 hoặc m = −1  : phương trình có 2 nghiệm.
    • −1 < m < 3         : phương trình có 3 nghiệm phân biệt.
  Vậy phương trình có 3 nghiệm phân biệt khi và chỉ khi −1 < m < 3.
  ```
- **Lỗi 1:** thiếu **trường hợp biên** m = y_CĐ và m = y_CT (khi đó có đúng 2 nghiệm), chỉ chia hai trường hợp lớn hơn / nhỏ hơn.
- **Lỗi 2:** viết điều kiện là −1 ≤ m ≤ 3 cho **3 nghiệm phân biệt**; tại hai đầu chỉ có 2 nghiệm nên phải là bất đẳng thức ngặt.

---

# NGUYÊN HÀM – TÍCH PHÂN (lớp 12)

## G12.8. Nguyên hàm – bảng nguyên hàm cơ bản
- **Nhận dạng:** có ký hiệu ∫ ... dx **không có cận**; đề hỏi "tìm nguyên hàm F(x)", hoặc "tìm F(x) biết F′(x) = f(x) và F(x₀) = k".
- **Các bước:** (1) Tách tích phân của tổng thành tổng các tích phân, đưa hệ số ra ngoài. (2) Áp bảng nguyên hàm cho từng hạng tử. (3) **Cộng hằng số C** vào kết quả cuối. (4) Nếu có điều kiện F(x₀) = k thì thay vào để tìm C. (5) Kiểm bằng cách đạo hàm ngược lại.
- **Công thức nhanh:** ∫xⁿdx = xⁿ⁺¹/(n + 1) + C (n ≠ −1) · ∫dx/x = ln|x| + C · ∫eˣdx = eˣ + C · ∫cos x dx = sin x + C · ∫sin x dx = −cos x + C · ∫(ax + b)ⁿdx = (ax + b)ⁿ⁺¹/[a(n + 1)] + C.
- **Ví dụ.** a) Tìm ∫(3x² − 4x + 5)dx. b) Tìm ∫(2x + 1)⁵dx.
  ```
  a) Tách thành tổng các nguyên hàm:
       ∫(3x² − 4x + 5)dx = 3 · x³/3 − 4 · x²/2 + 5x + C
                          = x³ − 2x² + 5x + C
     Thử lại: (x³ − 2x² + 5x + C)′ = 3x² − 4x + 5. Đúng.

  b) Dạng (ax + b)ⁿ với a = 2, n = 5:
       ∫(2x + 1)⁵dx = (2x + 1)⁶/(2 · 6) + C = (2x + 1)⁶/12 + C
     Thử lại: [(2x + 1)⁶/12]′ = 6(2x + 1)⁵ · 2/12 = (2x + 1)⁵. Đúng.
  ```
- **Lỗi 1:** **quên hằng số C**; nguyên hàm không có C là thiếu, khác hẳn tích phân xác định.
- **Lỗi 2:** với ∫(2x + 1)⁵dx chỉ viết (2x + 1)⁶/6, **quên chia cho hệ số a = 2** của biến trong ngoặc.

## G12.9. Tích phân đổi biến số
- **Nhận dạng:** dưới dấu tích phân có một biểu thức u(x) **và đạo hàm u′(x) của nó** (chênh nhau một hằng số): dạng x·(x² + 1)ⁿ, (ln x)/x, eˣ·(eˣ + 1)ⁿ, hoặc có căn √(x² + a).
- **Các bước:** (1) Chọn u = biểu thức bên trong (thường là biểu thức trong ngoặc, dưới căn, ở mũ). (2) Tính du = u′(x)dx. (3) **Đổi cận**: x = a ⇒ u = u(a); x = b ⇒ u = u(b). (4) Viết lại tích phân hoàn toàn theo u. (5) Tính rồi thay cận mới, **không đổi ngược về x**.
- **Công thức nhanh:** đặt u = u(x) ⇒ du = u′(x)dx · ∫ từ a đến b của f(u(x))·u′(x)dx = ∫ từ u(a) đến u(b) của f(u)du · ∫ từ a đến b của uⁿdu = (uⁿ⁺¹/(n+1)) tính từ a đến b.
- **Ví dụ.** Tính I = ∫ từ 0 đến 1 của 2x(x² + 1)³dx.
  ```
  Đặt u = x² + 1 ⇒ du = 2x dx
  Đổi cận:  x = 0 ⇒ u = 0² + 1 = 1
            x = 1 ⇒ u = 1² + 1 = 2
  Khi đó:
    I = ∫ từ 1 đến 2 của u³du
      = (u⁴/4) tính từ 1 đến 2
      = 2⁴/4 − 1⁴/4
      = 16/4 − 1/4 = 15/4
  Vậy I = 15/4.
  ```
- **Lỗi 1:** đổi biến nhưng **quên đổi cận**, vẫn lấy cận 0 và 1 cho biến u.
- **Lỗi 2:** đổi biến mà **quên thay dx theo du** (thiếu hoặc thừa hệ số), ví dụ viết I = ∫u³dx.

## G12.10. Tích phân từng phần
- **Nhận dạng:** dưới dấu tích phân là **tích của hai loại hàm khác nhau**: đa thức × mũ, đa thức × lượng giác, đa thức × ln, hoặc có ln x đứng một mình.
- **Các bước:** (1) Chọn u theo thứ tự ưu tiên **"Logarit – Đa thức – Lượng giác – Mũ"** (chữ nào đứng trước thì chọn làm u). (2) Phần còn lại kèm dx là dv. (3) Tính du = u′dx và v = ∫dv. (4) Thay vào công thức. (5) Tính nốt tích phân còn lại, thay cận, kết luận.
- **Công thức nhanh:** ∫ từ a đến b của u dv = (uv) tính từ a đến b − ∫ từ a đến b của v du · gặp ln x thì **luôn** chọn u = ln x · gặp đa thức × eˣ thì chọn u = đa thức, dv = eˣdx.
- **Ví dụ.** Tính I = ∫ từ 0 đến 1 của x·eˣdx.
  ```
  Đặt u = x        ⇒ du = dx
       dv = eˣdx   ⇒ v = eˣ
  Áp dụng công thức tích phân từng phần:
    I = (x·eˣ) tính từ 0 đến 1 − ∫ từ 0 đến 1 của eˣdx
      = (1 · e¹ − 0 · e⁰) − (eˣ) tính từ 0 đến 1
      = e − (e¹ − e⁰)
      = e − e + 1
      = 1
  Vậy I = 1.
  ```
- **Lỗi 1:** **quên dấu trừ** trước tích phân thứ hai, viết I = uv + ∫v du.
- **Lỗi 2:** chọn ngược u và dv (ở đây chọn u = eˣ, dv = x dx) làm tích phân mới **phức tạp hơn** tích phân ban đầu.

## G12.11. Ứng dụng tích phân: diện tích hình phẳng
- **Nhận dạng:** "tính diện tích hình phẳng giới hạn bởi ...", cho hai đường y = f(x), y = g(x) hoặc một đường với trục Ox.
- **Các bước:** (1) Lập **phương trình hoành độ giao điểm** f(x) = g(x) để tìm cận a, b. (2) Xét trên (a; b) xem đường nào **nằm trên** (thử một giá trị x giữa hai cận). (3) Viết S = ∫ từ a đến b của (đường trên − đường dưới)dx. (4) Tính tích phân. (5) Kết luận, **diện tích luôn dương**.
- **Công thức nhanh:** S = ∫ từ a đến b của |f(x) − g(x)|dx · nếu f(x) ≥ g(x) trên [a; b] thì S = ∫ từ a đến b của (f(x) − g(x))dx · diện tích giữa đồ thị và Ox: S = ∫ từ a đến b của |f(x)|dx.
- **Ví dụ.** Tính diện tích hình phẳng giới hạn bởi parabol y = x² và đường thẳng y = x + 2.
  ```
  Phương trình hoành độ giao điểm:
    x² = x + 2 ⇔ x² − x − 2 = 0 ⇔ x = −1 hoặc x = 2
  Trên khoảng (−1; 2), thử x = 0: đường thẳng cho y = 2, parabol cho y = 0
  ⇒ đường thẳng nằm trên parabol.
  Diện tích:
    S = ∫ từ −1 đến 2 của (x + 2 − x²)dx
      = (x²/2 + 2x − x³/3) tính từ −1 đến 2
      = (2 + 4 − 8/3) − (1/2 − 2 + 1/3)
      = 10/3 − (−7/6)
      = 20/6 + 7/6 = 27/6 = 9/2
  Vậy S = 9/2 (đơn vị diện tích).
  ```
- **Lỗi 1:** lấy **hiệu ngược** (parabol − đường thẳng) ra kết quả âm rồi vẫn ghi S = −9/2.
- **Lỗi 2:** **quên tìm cận** bằng phương trình hoành độ giao điểm, tự lấy cận 0 và 2 theo cảm tính.

## G12.12. Ứng dụng tích phân: thể tích khối tròn xoay
- **Nhận dạng:** "quay hình phẳng quanh trục Ox (hoặc Oy)", "tính thể tích khối tròn xoay tạo thành".
- **Các bước:** (1) Xác định hình phẳng và **cận a, b** (giao điểm hoặc đề cho sẵn). (2) Xác định trục quay. (3) Viết công thức thể tích với **bình phương** hàm số. (4) Tính tích phân bên trong trước. (5) Nhân π và kết luận, đơn vị là **đơn vị thể tích**.
- **Công thức nhanh:** quay quanh Ox: V = π·∫ từ a đến b của [f(x)]²dx · quay quanh Oy (hàm x = g(y)): V = π·∫ từ c đến d của [g(y)]²dy · giữa hai đường f ≥ g ≥ 0 quay quanh Ox: V = π·∫ từ a đến b của ([f(x)]² − [g(x)]²)dx.
- **Ví dụ.** Cho hình phẳng giới hạn bởi đường y = √x, trục Ox và hai đường thẳng x = 0, x = 4. Tính thể tích khối tròn xoay tạo thành khi quay hình đó quanh trục Ox.
  ```
  Cận tích phân: a = 0, b = 4.
  Áp dụng công thức thể tích khi quay quanh Ox:
    V = π · ∫ từ 0 đến 4 của (√x)²dx
      = π · ∫ từ 0 đến 4 của x dx
      = π · (x²/2) tính từ 0 đến 4
      = π · (4²/2 − 0)
      = π · 8
      = 8π
  Vậy V = 8π (đơn vị thể tích).
  ```
- **Lỗi 1:** **quên bình phương** hàm số, viết V = π·∫√x dx.
- **Lỗi 2:** **quên nhân π**, hoặc nhầm công thức thể tích với công thức diện tích hình phẳng.

## G12.13. Ứng dụng tích phân: quãng đường từ vận tốc
- **Nhận dạng:** cho **hàm vận tốc v(t)** (hoặc gia tốc a(t)) và hỏi **quãng đường** đi được trong khoảng thời gian từ t₁ đến t₂.
- **Các bước:** (1) Xác định rõ hàm đã cho là vận tốc hay gia tốc. (2) Nếu cho gia tốc thì lấy nguyên hàm để ra v(t), dùng điều kiện đầu tìm hằng số C. (3) Xác định hai cận thời gian t₁, t₂. (4) Tính s = ∫ từ t₁ đến t₂ của v(t)dt. (5) Kết luận **kèm đơn vị mét**.
- **Công thức nhanh:** s = ∫ từ t₁ đến t₂ của v(t)dt · v(t) = ∫a(t)dt · nếu v(t) đổi dấu trên đoạn thì quãng đường thực đi là ∫|v(t)|dt · v(t) = s′(t), a(t) = v′(t).
- **Ví dụ.** Một xe máy khởi hành từ thị trấn Cẩm Giàng chuyển động với vận tốc v(t) = 3t² + 2t (m/s), t tính bằng giây. Tính quãng đường xe đi được trong 3 giây đầu tiên.
  ```
  Vận tốc v(t) = 3t² + 2t ≥ 0 với mọi t ∈ [0; 3] nên xe đi theo một chiều.
  Quãng đường đi được từ t = 0 đến t = 3:
    s = ∫ từ 0 đến 3 của (3t² + 2t)dt
      = (t³ + t²) tính từ 0 đến 3
      = (3³ + 3²) − (0 + 0)
      = 27 + 9
      = 36 (m)
  Vậy trong 3 giây đầu xe đi được 36 m.
  ```
- **Lỗi 1:** thay thẳng t = 3 vào v(t) rồi trả lời 33 m; đó là **vận tốc** tại giây thứ 3, không phải quãng đường.
- **Lỗi 2:** khi v(t) đổi dấu trên đoạn vẫn tính ∫v(t)dt; phải tách đoạn và lấy **|v(t)|** mới ra quãng đường thực đi.

---

# SƠ LƯỢC GIẢI TÍCH ĐẠI HỌC

> **Vượt chương trình phổ thông – chỉ dùng khi dạy nâng cao / ôn thi ĐH.** Không đưa ba dạng dưới đây vào giáo án đại trà lớp 11, 12.

## U.1. Chuỗi số – hội tụ và phân kỳ (tiêu chuẩn d'Alembert, Cauchy, so sánh)
- **Nhận dạng:** có tổng vô hạn Σ uₙ với n chạy từ 1 đến ∞; đề hỏi "**xét sự hội tụ**" của chuỗi.
- **Các bước:** (1) Kiểm tra **điều kiện cần**: nếu lim uₙ ≠ 0 thì chuỗi phân kỳ, dừng luôn. (2) Nếu uₙ có giai thừa hoặc lũy thừa aⁿ ⇒ dùng **d'Alembert** (tỉ số). (3) Nếu uₙ có dạng (…)ⁿ ⇒ dùng **Cauchy** (căn bậc n). (4) Nếu uₙ là phân thức theo n ⇒ **so sánh** với chuỗi 1/nᵅ. (5) Kết luận hội tụ hay phân kỳ.
- **Công thức nhanh:** d'Alembert: L = lim (uₙ₊₁/uₙ), L < 1 hội tụ, L > 1 phân kỳ, L = 1 chưa kết luận · Cauchy: L = lim (uₙ)^(1/n), kết luận tương tự · chuỗi 1/nᵅ hội tụ ⇔ α > 1 · chuỗi Σqⁿ hội tụ ⇔ |q| < 1 · điều kiện cần: chuỗi hội tụ ⇒ lim uₙ = 0.
- **Ví dụ.** a) Xét sự hội tụ của chuỗi Σ n/2ⁿ (n từ 1 đến ∞). b) Xét sự hội tụ của chuỗi Σ 1/n (n từ 1 đến ∞).
  ```
  a) uₙ = n/2ⁿ. Có lũy thừa 2ⁿ ⇒ dùng tiêu chuẩn d'Alembert:
       uₙ₊₁/uₙ = [(n + 1)/2ⁿ⁺¹] : [n/2ⁿ] = (n + 1)/(2n)
       L = lim (n + 1)/(2n) = 1/2
     Vì L = 1/2 < 1 nên chuỗi hội tụ.
     (Tổng của chuỗi này bằng 2.)

  b) uₙ = 1/n, đây là chuỗi 1/nᵅ với α = 1.
     Điều kiện hội tụ của chuỗi 1/nᵅ là α > 1, mà ở đây α = 1.
     Vậy chuỗi Σ 1/n phân kỳ (chuỗi điều hòa).
  ```
- **Lỗi 1:** thấy lim uₙ = 0 rồi kết luận ngay chuỗi hội tụ. Đó chỉ là **điều kiện cần**, chuỗi 1/n có lim uₙ = 0 nhưng vẫn phân kỳ.
- **Lỗi 2:** khi d'Alembert cho L = 1 vẫn kết luận hội tụ; L = 1 là **trường hợp chưa kết luận được**, phải đổi sang tiêu chuẩn so sánh.

## U.2. Tích phân suy rộng
- **Nhận dạng:** tích phân có **cận vô hạn** (∫ từ a đến +∞) hoặc hàm dưới dấu tích phân **không bị chặn** tại một đầu cận (mẫu triệt tiêu).
- **Các bước:** (1) Nhận ra loại suy rộng (cận vô hạn hay hàm không bị chặn). (2) Thay cận vô hạn bằng **b hữu hạn**, viết tích phân dưới dạng giới hạn. (3) Tính tích phân thường theo b. (4) Cho b → +∞ (hoặc b → cận suy biến) và tính giới hạn. (5) Giới hạn hữu hạn ⇒ **hội tụ** và bằng giá trị đó; giới hạn vô hạn hoặc không tồn tại ⇒ **phân kỳ**.
- **Công thức nhanh:** ∫ từ 1 đến +∞ của dx/xᵅ hội tụ ⇔ α > 1, khi đó bằng 1/(α − 1) · ∫ từ 0 đến 1 của dx/xᵅ hội tụ ⇔ α < 1 · ∫ từ a đến +∞ của f(x)dx = lim khi b → +∞ của ∫ từ a đến b của f(x)dx.
- **Ví dụ.** a) Tính ∫ từ 1 đến +∞ của dx/x². b) Xét sự hội tụ của ∫ từ 1 đến +∞ của dx/x.
  ```
  a) Đây là tích phân suy rộng cận vô hạn. Xét cận hữu hạn b > 1:
       ∫ từ 1 đến b của dx/x² = (−1/x) tính từ 1 đến b = −1/b + 1
     Cho b → +∞ thì 1/b → 0:
       lim (1 − 1/b) = 1
     Giới hạn hữu hạn nên tích phân hội tụ và bằng 1.
     (Kiểm lại bằng công thức: α = 2 > 1 ⇒ giá trị 1/(2 − 1) = 1. Đúng.)

  b) Với b > 1:
       ∫ từ 1 đến b của dx/x = (ln|x|) tính từ 1 đến b = ln b − ln 1 = ln b
     Cho b → +∞ thì ln b → +∞.
     Giới hạn vô hạn nên tích phân phân kỳ.
  ```
- **Lỗi 1:** thay thẳng cận +∞ vào nguyên hàm (viết "−1/∞ + 1") thay vì **lập giới hạn** cho cận b → +∞.
- **Lỗi 2:** nhầm hai điều kiện: ∫ từ 1 đến +∞ của dx/xᵅ hội tụ khi **α > 1**, còn ∫ từ 0 đến 1 của dx/xᵅ hội tụ khi **α < 1**; đảo hai điều kiện là sai hoàn toàn.

## U.3. Đạo hàm riêng và vi phân toàn phần
- **Nhận dạng:** hàm **hai biến trở lên** z = f(x; y); đề hỏi ∂f/∂x, ∂f/∂y, hoặc "tính vi phân toàn phần df".
- **Các bước:** (1) Tính ∂f/∂x: coi **y là hằng số**, đạo hàm theo x như bình thường. (2) Tính ∂f/∂y: coi **x là hằng số**, đạo hàm theo y. (3) Thay tọa độ điểm đã cho vào hai đạo hàm riêng. (4) Viết vi phân toàn phần df = (∂f/∂x)dx + (∂f/∂y)dy. (5) Nếu cần, dùng df để tính gần đúng Δf.
- **Công thức nhanh:** df = (∂f/∂x)dx + (∂f/∂y)dy · ∂(xⁿ)/∂x = n·xⁿ⁻¹ (coi y là hằng) · đạo hàm riêng cấp hai: ∂²f/∂x∂y = ∂²f/∂y∂x nếu chúng liên tục (định lí Schwarz) · f(x₀ + Δx; y₀ + Δy) ≈ f(x₀; y₀) + df.
- **Ví dụ.** Cho f(x; y) = x³ + 2xy² − y³. Tính các đạo hàm riêng tại điểm M(1; 2) và viết vi phân toàn phần tại đó.
  ```
  Đạo hàm riêng theo x (coi y là hằng số):
    ∂f/∂x = 3x² + 2y²
  Đạo hàm riêng theo y (coi x là hằng số):
    ∂f/∂y = 4xy − 3y²
  Thay x = 1; y = 2:
    ∂f/∂x (1; 2) = 3 · 1² + 2 · 2² = 3 + 8 = 11
    ∂f/∂y (1; 2) = 4 · 1 · 2 − 3 · 2² = 8 − 12 = −4
  Vi phân toàn phần tại M(1; 2):
    df = 11dx − 4dy
  Vậy ∂f/∂x (1; 2) = 11; ∂f/∂y (1; 2) = −4 và df = 11dx − 4dy.
  ```
- **Lỗi 1:** khi lấy ∂f/∂x vẫn đạo hàm cả phần chứa y (viết ∂(2xy²)/∂x = 2y² + 4xy); phải coi y là **hằng số**, kết quả đúng là 2y².
- **Lỗi 2:** viết vi phân toàn phần thành df = (∂f/∂x)·(∂f/∂y) hoặc quên một trong hai số hạng; công thức đúng là **tổng** của hai tích với dx và dy.

---

Đã kiểm 28 ví dụ bằng sympy.
