# Dạng toán Hình học (lớp 3 → lớp 12)

**Dùng khi nào:** mở file này khi chuyên đề nói về hình phẳng, hình khối, chu vi – diện tích – thể tích,
chứng minh hình, vectơ hoặc tọa độ (Oxy, Oxyz). Số học – đại số ở `so-hoc-dai-so.md`;
đạo hàm – tích phân ở `giai-tich.md`; thống kê – xác suất ở `thong-ke-xac-suat.md`. Tra nhanh mã dạng ở `INDEX.md`.

Mỗi dạng là một bộ khung sẵn: **tên chuẩn → nhận dạng → các bước → công thức nhanh → ví dụ có lời giải đúng văn phong → 2 lỗi thường gặp.**

Quy ước: mọi số trong ví dụ đã được kiểm bằng máy. Khi soạn bài mới, **đổi số phải kiểm lại** trước khi ghi vào JSON.
Không dùng kiến thức vượt lớp — đối chiếu `math-worksheet/references/chuong-trinh.md`.
Văn phong: tiểu học = *lời giải + phép tính (đơn vị) + Đáp số*, không đặt ẩn.
THCS = chứng minh có căn cứ (mỗi bước ghi rõ "vì … nên …"). THPT = dùng vectơ / tọa độ, nêu đủ điều kiện.
**Mọi bài hình đều bắt đầu bằng hình vẽ có ghi dữ kiện.**

---

# TIỂU HỌC – LỚP 3

## D3.4. Chu vi hình chữ nhật, hình vuông (lớp 3)
- **Nhận dạng:** cho chiều dài – chiều rộng (hoặc cạnh), hỏi chu vi; hoặc cho chu vi, hỏi một cạnh.
- **Các bước:** (1) Đưa hai kích thước về **cùng đơn vị**. (2) Thay công thức. (3) Bài ngược: chu vi : 2 = nửa chu vi rồi trừ.
- **Công thức nhanh:** P(chữ nhật) = (a + b) × 2; P(vuông) = a × 4.
- **Ví dụ.** Một hình chữ nhật có chiều dài 15 cm, chiều rộng 9 cm. Tính chu vi.
  ```
  Chu vi hình chữ nhật là:
        (15 + 9) × 2 = 48 (cm)
                        Đáp số: 48 cm.
  ```
- **Lỗi 1:** quên nhân 2 (chỉ tính nửa chu vi).
- **Lỗi 2:** cộng dài + rộng khi khác đơn vị (1 dm và 9 cm).

---

# TIỂU HỌC – LỚP 5

## D5.8. Diện tích hình tam giác và hình thang
- **Nhận dạng:** cho đáy và chiều cao; hoặc cho diện tích, tìm đáy/chiều cao.
- **Các bước:** (1) Đưa các số đo về **cùng đơn vị**. (2) Thay công thức. (3) Bài ngược: nhân 2 rồi chia.
- **Công thức nhanh:** S(tam giác) = a × h : 2 · S(hình thang) = (a + b) × h : 2 · h = S × 2 : a.
- **Ví dụ.** Một hình thang có đáy lớn 14 cm, đáy bé 10 cm, chiều cao 6 cm. Tính diện tích. Một tam giác có đáy 12,5 cm, chiều cao 8 cm. Tính diện tích.
  ```
  Diện tích hình thang là:
        (14 + 10) × 6 : 2 = 72 (cm²)
  Diện tích hình tam giác là:
        12,5 × 8 : 2 = 50 (cm²)
                        Đáp số: 72 cm²;  50 cm².
  ```
- **Lỗi 1:** quên chia 2.
- **Lỗi 2:** ghi đơn vị cm thay cho cm².

## D5.9. Chu vi và diện tích hình tròn
- **Nhận dạng:** cho bán kính hoặc đường kính; bánh xe quay, kim đồng hồ.
- **Các bước:** (1) Từ đường kính suy bán kính (d : 2) hoặc ngược lại. (2) Thay công thức, lấy π ≈ 3,14. (3) Bài bánh xe: quãng đường = chu vi × số vòng.
- **Công thức nhanh:** C = d × 3,14 = r × 2 × 3,14; S = r × r × 3,14.
- **Ví dụ.** Một hình tròn có bán kính 4 cm. Tính chu vi và diện tích hình tròn đó.
  ```
  Chu vi hình tròn là:
        4 × 2 × 3,14 = 25,12 (cm)
  Diện tích hình tròn là:
        4 × 4 × 3,14 = 50,24 (cm²)
                        Đáp số: Chu vi 25,12 cm; diện tích 50,24 cm².
  ```
- **Lỗi 1:** dùng **đường kính** vào công thức diện tích (d × d × 3,14).
- **Lỗi 2:** lẫn công thức chu vi và diện tích vì cả hai đều "nhân 3,14".

## D5.10. Hình hộp chữ nhật, hình lập phương – diện tích và thể tích
- **Nhận dạng:** bể nước, thùng, viên gạch; hỏi "quét sơn / dán giấy" (diện tích) hay "chứa được bao nhiêu" (thể tích).
- **Các bước:** (1) Đồng bộ đơn vị. (2) Quét bốn mặt bên → S xung quanh; thêm hai đáy → S toàn phần; chứa nước → V. (3) Bài bể nước: 1 dm³ = 1 lít.
- **Công thức nhanh:** S xq = (a + b) × 2 × h · S tp = S xq + a × b × 2 · V = a × b × h · Lập phương: S xq = a × a × 4, V = a × a × a.
- **Ví dụ.** Một hình hộp chữ nhật có chiều dài 8 cm, chiều rộng 5 cm, chiều cao 4 cm. Tính diện tích xung quanh và thể tích.
  ```
  Chu vi mặt đáy là:
        (8 + 5) × 2 = 26 (cm)
  Diện tích xung quanh là:
        26 × 4 = 104 (cm²)
  Thể tích hình hộp chữ nhật là:
        8 × 5 × 4 = 160 (cm³)
                        Đáp số: 104 cm²;  160 cm³.
  ```
- **Lỗi 1:** tính S toàn phần khi đề chỉ hỏi quét sơn **bốn mặt xung quanh** (hoặc ngược lại, quên nắp).
- **Lỗi 2:** trộn đơn vị (chiều cao tính bằng dm, đáy bằng cm).

---

# THCS – LỚP 7

> Lớp 7 là nơi bắt đầu **chứng minh hình có căn cứ**. **Chưa có:** định lí Pythagore, tứ giác đặc biệt, tam giác đồng dạng.

## D7.3. Hai tam giác bằng nhau (c.c.c, c.g.c, g.c.g)
- **Nhận dạng:** đề cho các cặp cạnh/góc bằng nhau, yêu cầu chứng minh đoạn thẳng bằng nhau hoặc góc bằng nhau.
- **Các bước:** (1) Vẽ hình, ghi GT – KL. (2) Chọn hai tam giác chứa yếu tố cần chứng minh. (3) Liệt kê **đúng ba** yếu tố, mỗi yếu tố kèm căn cứ trong ngoặc. (4) Kết luận trường hợp bằng nhau. (5) Suy ra yếu tố cần chứng minh, ghi "(hai cạnh tương ứng)".
- **Ví dụ.** Cho ΔABC có AB = AC, AD là tia phân giác của góc BAC (D ∈ BC). Chứng minh DB = DC.
  ```
  Xét ΔABD và ΔACD có:
    AB = AC                       (gt)
    ∠BAD = ∠CAD                   (AD là tia phân giác của ∠BAC)
    AD là cạnh chung
  ⇒ ΔABD = ΔACD (c.g.c)
  ⇒ DB = DC (hai cạnh tương ứng).   (đpcm)
  ```
- **Lỗi 1:** ghép "c.c.g" — dùng góc **không xen giữa** hai cạnh mà vẫn kết luận bằng nhau.
- **Lỗi 2:** viết tên hai tam giác không tương ứng đỉnh (ΔABD = ΔADC), làm sai hết các cặp suy ra.

---

# THCS – LỚP 8

## D8.5. Định lí Thalès và tam giác đồng dạng
- **Nhận dạng:** có đường thẳng **song song** cắt hai cạnh của tam giác; hoặc hai tam giác có hai góc bằng nhau (tính chiều cao cột điện, bóng nắng).
- **Các bước:** (1) Chỉ rõ cặp đường thẳng song song hoặc cặp góc bằng nhau. (2) Viết tỉ lệ thức **đúng thứ tự đỉnh tương ứng**. (3) Thay số, dùng tích chéo. (4) Kết luận có đơn vị.
- **Công thức nhanh:** DE ∥ BC ⇒ AD/DB = AE/EC = AD/AB = AE/AC; ΔABC ∽ ΔA′B′C′ ⇒ tỉ số các cạnh tương ứng = k, tỉ số diện tích = k².
- **Ví dụ.** Cho ΔABC, D ∈ AB, E ∈ AC, DE ∥ BC. Biết AD = 4 cm, DB = 6 cm, AE = 6 cm. Tính EC.
  ```
  Xét ΔABC có DE ∥ BC (gt), theo định lí Thalès ta có:
    AD/DB = AE/EC
  ⇒ 4/6 = 6/EC
  ⇒ EC = 6 · 6 : 4 = 9 (cm)
  Vậy EC = 9 cm.
  ```
- **Lỗi 1:** lập tỉ lệ thức lệch (AD/AB = AE/EC — trộn cạnh toàn phần với cạnh thành phần).
- **Lỗi 2:** dùng tỉ số cạnh k để tính tỉ số **diện tích** (phải là k²).

---

# THCS – LỚP 9

## D9.4. Hệ thức lượng trong tam giác vuông
- **Nhận dạng:** tam giác vuông có **đường cao ứng với cạnh huyền**; đề cho hai trong các đoạn AB, AC, BC, AH, BH, CH.
- **Các bước:** (1) Vẽ hình, đặt tên đúng: ΔABC vuông tại A, AH ⊥ BC. (2) Dùng Pythagore tìm cạnh huyền nếu chưa có. (3) Chọn hệ thức chứa đúng hai đại lượng đã biết. (4) Kiểm chéo bằng một hệ thức khác.
- **Công thức nhanh:** AB² = BH · BC · AC² = CH · BC · AH² = BH · CH · AH · BC = AB · AC · 1/AH² = 1/AB² + 1/AC².
- **Ví dụ.** ΔABC vuông tại A, AB = 6 cm, AC = 8 cm, đường cao AH. Tính BC, AH, BH, CH.
  ```
  Áp dụng định lí Pythagore trong ΔABC vuông tại A:
    BC² = AB² + AC² = 6² + 8² = 100 ⇒ BC = 10 (cm)
  Vì AH · BC = AB · AC nên:
    AH = 6 · 8 : 10 = 4,8 (cm)
  Vì AB² = BH · BC nên:
    BH = 6² : 10 = 3,6 (cm)
    CH = BC − BH = 10 − 3,6 = 6,4 (cm)
  Vậy BC = 10 cm; AH = 4,8 cm; BH = 3,6 cm; CH = 6,4 cm.
  (Kiểm: AH² = 4,8² = 23,04 = 3,6 · 6,4 ✔)
  ```
- **Lỗi 1:** dùng AB² = BH · CH (đúng là AH² = BH · CH).
- **Lỗi 2:** lấy hình chiếu của cạnh này ghép với cạnh kia (AB² = CH · BC).

## D9.5. Đường tròn – tiếp tuyến và góc nội tiếp
- **Nhận dạng:** có tiếp tuyến (⊥ bán kính tại tiếp điểm); có góc chắn cung; tứ giác nội tiếp.
- **Các bước:** (1) Vẽ hình chính xác, đánh dấu góc vuông tại tiếp điểm. (2) Tiếp tuyến → tam giác vuông → Pythagore. (3) Góc nội tiếp = nửa góc ở tâm cùng chắn một cung; góc nội tiếp chắn nửa đường tròn = 90°. (4) Tứ giác nội tiếp: tổng hai góc đối bằng 180°.
- **Công thức nhanh:** AB tiếp tuyến tại B ⇒ AB² = OA² − R² · Hai tiếp tuyến từ A: AB = AC, AO là phân giác ∠BAC.
- **Ví dụ.** Cho đường tròn (O; 5 cm) và điểm A với OA = 13 cm. Kẻ tiếp tuyến AB (B là tiếp điểm). Tính AB.
  ```
  Vì AB là tiếp tuyến của (O) tại B nên OB ⊥ AB, suy ra ΔOAB vuông tại B.
  Áp dụng định lí Pythagore trong ΔOAB vuông tại B:
    AB² = OA² − OB² = 13² − 5² = 169 − 25 = 144
  ⇒ AB = 12 (cm)
  Vậy AB = 12 cm.
  ```
- **Lỗi 1:** coi OA là cạnh góc vuông (cộng thay vì trừ: AB² = 169 + 25).
- **Lỗi 2:** dùng góc nội tiếp = góc ở tâm cùng chắn một cung (thiếu hệ số 1/2).

---

# THPT – LỚP 10 (Vectơ, hệ thức lượng, tọa độ Oxy)

> Lớp 10 chuyển từ "chứng minh hình thuần túy" sang **công cụ vectơ và tọa độ**. Mọi bài Oxy nên vẽ hình phác trước khi tính.

## H10.1. Vectơ – các phép toán và phân tích một vectơ theo hai vectơ
- **Nhận dạng:** đề dùng kí hiệu vectơ (AB→, u→); yêu cầu "chứng minh đẳng thức vectơ", "phân tích AM→ theo AB→ và AC→", "tìm điểm M thoả hệ thức vectơ".
- **Các bước:** (1) Chọn **một gốc chung** (thường là đỉnh có mặt trong kết quả cần tìm). (2) Dùng **quy tắc ba điểm** để chèn gốc đó vào mọi vectơ. (3) Thay các dữ kiện dạng BM→ = k·MC→ hoặc M là trung điểm. (4) Rút gọn, nhóm theo hai vectơ cơ sở, kết luận.
- **Công thức nhanh:** Ba điểm: AB→ + BC→ = AC→ · Hiệu: MB→ − MA→ = AB→ · Hình bình hành ABCD: AB→ + AD→ = AC→ · M trung điểm BC ⇒ AB→ + AC→ = 2AM→ · G trọng tâm ΔABC ⇒ GA→ + GB→ + GC→ = 0→ và OA→ + OB→ + OC→ = 3OG→.
- **Ví dụ.** Cho ΔABC và điểm M trên cạnh BC sao cho BM→ = 2MC→. Phân tích AM→ theo AB→ và AC→.
  ```
  Từ BM→ = 2MC→ ⇒ BM→ = (2/3)BC→   (vì BM + MC = BC nên BM = 2/3 BC)
  Chèn gốc A theo quy tắc ba điểm:
    AM→ = AB→ + BM→
        = AB→ + (2/3)BC→
        = AB→ + (2/3)(AC→ − AB→)
        = AB→ − (2/3)AB→ + (2/3)AC→
        = (1/3)AB→ + (2/3)AC→
  Vậy AM→ = (1/3)AB→ + (2/3)AC→.
  (Kiểm bằng tọa độ: A(0;0), B(4;0), C(1;3) ⇒ M(2;2); (1/3)AB→ + (2/3)AC→ = (2;2) ✔)
  ```
- **Lỗi 1:** từ BM→ = 2MC→ suy ra BM→ = 2BC→ hoặc BM→ = (1/2)BC→ — không tách đúng tỉ lệ trên đoạn.
- **Lỗi 2:** viết BC→ = AB→ − AC→ (đúng là AC→ − AB→) — nhớ sai chiều của hiệu hai vectơ.

## H10.2. Tích vô hướng của hai vectơ
- **Nhận dạng:** đề hỏi u→ · v→, góc giữa hai vectơ, độ dài vectơ, hoặc "tìm m để hai vectơ vuông góc".
- **Các bước:** (1) Viết tọa độ hai vectơ (hoặc dữ kiện độ dài và góc). (2) Tính tích vô hướng theo công thức tọa độ. (3) Tính hai độ dài. (4) Thay vào công thức cos, rút gọn về dạng căn thức tối giản, suy ra góc.
- **Công thức nhanh:** u→ = (x₁; y₁), v→ = (x₂; y₂) ⇒ u→·v→ = x₁x₂ + y₁y₂ · |u→| = √(x₁² + y₁²) · cos(u→, v→) = (u→·v→)/(|u→|·|v→|) · u→ ⊥ v→ ⇔ u→·v→ = 0 · u→·v→ = |u→||v→|cos(u→,v→).
- **Ví dụ.** Cho a→ = (3; −1), b→ = (2; 4). a) Tính a→·b→ và cos(a→, b→). b) Tìm m để a→ ⊥ c→ với c→ = (m; 4).
  ```
  a) a→·b→ = 3 · 2 + (−1) · 4 = 6 − 4 = 2
     |a→| = √(3² + (−1)²) = √10
     |b→| = √(2² + 4²) = √20 = 2√5
     cos(a→, b→) = 2/(√10 · 2√5) = 2/(2√50) = 1/(5√2) = √2/10 ≈ 0,1414
     Vậy a→·b→ = 2 và cos(a→, b→) = √2/10.

  b) a→ ⊥ c→ ⇔ a→·c→ = 0 ⇔ 3m + (−1)·4 = 0 ⇔ 3m = 4 ⇔ m = 4/3
     Vậy m = 4/3.
  ```
- **Lỗi 1:** tính a→·b→ = (3·2; −1·4) = (6; −4) — tích vô hướng là một **số**, không phải vectơ.
- **Lỗi 2:** quên bình phương khi tính độ dài: viết |a→| = 3 + (−1) = 2.

## H10.3. Hệ thức lượng trong tam giác (định lí sin, cosin, diện tích)
- **Nhận dạng:** tam giác **bất kì** (không vuông), cho hai cạnh và góc xen giữa, hoặc ba cạnh, hoặc một cạnh và hai góc; hỏi cạnh còn lại, góc, diện tích, bán kính R, r.
- **Các bước:** (1) Vẽ hình, ghi rõ dữ kiện lên hình (cạnh a đối diện góc A). (2) Chọn định lí: biết 2 cạnh + góc xen giữa hoặc 3 cạnh → **cosin**; biết cạnh đối diện góc đã cho → **sin**. (3) Thay số, tính. (4) Tính tiếp diện tích và các bán kính nếu đề hỏi; làm tròn theo yêu cầu.
- **Công thức nhanh:** a² = b² + c² − 2bc·cos A · cos A = (b² + c² − a²)/(2bc) · a/sin A = b/sin B = c/sin C = 2R · S = (1/2)bc·sin A = abc/(4R) = p·r = √(p(p−a)(p−b)(p−c)) với p = (a+b+c)/2.
- **Ví dụ.** Cho ΔABC có b = 8, c = 5, góc A = 60°. Tính a, diện tích S, bán kính đường tròn ngoại tiếp R và nội tiếp r.
  ```
  Theo định lí cosin:
    a² = b² + c² − 2bc·cos A = 8² + 5² − 2 · 8 · 5 · cos60°
       = 64 + 25 − 80 · (1/2) = 89 − 40 = 49
    ⇒ a = 7
  Diện tích:
    S = (1/2)·b·c·sin A = (1/2) · 8 · 5 · sin60° = 20 · (√3/2) = 10√3 ≈ 17,32
  Bán kính ngoại tiếp (định lí sin):
    R = a/(2 sin A) = 7/(2 · √3/2) = 7/√3 = 7√3/3 ≈ 4,04
  Nửa chu vi:  p = (7 + 8 + 5)/2 = 10
  Bán kính nội tiếp:  r = S/p = 10√3/10 = √3 ≈ 1,73
  Vậy a = 7; S = 10√3; R = 7√3/3; r = √3.
  ```
- **Lỗi 1:** dùng định lí Pythagore a² = b² + c² cho tam giác không vuông — bỏ mất số hạng −2bc·cos A.
- **Lỗi 2:** ghép sai cặp cạnh – góc trong định lí sin (dùng a/sin B thay vì a/sin A).

## H10.4. Phương trình đường thẳng trong mặt phẳng Oxy
- **Nhận dạng:** cho hai điểm, hoặc một điểm và phương (song song / vuông góc với một đường cho trước); hỏi phương trình đường thẳng, khoảng cách từ điểm đến đường thẳng, giao điểm.
- **Các bước:** (1) Tìm **một điểm** thuộc đường thẳng. (2) Tìm **vectơ chỉ phương u→** hoặc **vectơ pháp tuyến n→** (đổi qua lại: u→ = (a; b) ⇒ n→ = (−b; a)). (3) Viết phương trình tổng quát a(x − x₀) + b(y − y₀) = 0 rồi rút gọn. (4) Thử lại bằng cách thay tọa độ điểm đã cho.
- **Công thức nhanh:** Tổng quát: ax + by + c = 0 có n→ = (a; b), u→ = (−b; a) · Tham số: x = x₀ + at, y = y₀ + bt · Qua A, B: u→ = AB→ · d(M₀; Δ) = |ax₀ + by₀ + c|/√(a² + b²) · Δ₁ ∥ Δ₂ ⇔ n→ cùng phương; Δ₁ ⊥ Δ₂ ⇔ n₁→·n₂→ = 0.
- **Ví dụ.** Cho A(1; 2), B(3; −4). a) Viết phương trình tổng quát của đường thẳng AB. b) Tính khoảng cách từ M(2; 3) đến AB.
  ```
  a) Vectơ chỉ phương: AB→ = (3 − 1; −4 − 2) = (2; −6), rút gọn u→ = (1; −3).
     Vectơ pháp tuyến: n→ = (3; 1).
     Đường thẳng AB đi qua A(1; 2) và có n→ = (3; 1):
       3(x − 1) + 1(y − 2) = 0 ⇔ 3x + y − 5 = 0
     Thử lại với B(3; −4): 3 · 3 + (−4) − 5 = 9 − 4 − 5 = 0 ✔
     Vậy AB: 3x + y − 5 = 0.

  b) d(M; AB) = |3 · 2 + 3 − 5| / √(3² + 1²) = |4|/√10 = 4/√10 = 2√10/5 ≈ 1,26
     Vậy khoảng cách bằng 2√10/5.
  ```
- **Lỗi 1:** lấy thẳng AB→ = (2; −6) làm **pháp tuyến** (thực ra đó là chỉ phương) ⇒ viết sai phương trình.
- **Lỗi 2:** quên dấu giá trị tuyệt đối ở tử hoặc quên căn ở mẫu trong công thức khoảng cách.

## H10.5. Phương trình đường tròn trong Oxy
- **Nhận dạng:** có cụm "đường tròn tâm …, bán kính …", hoặc phương trình dạng x² + y² − 2ax − 2by + c = 0; hỏi tâm, bán kính, tiếp tuyến, vị trí tương đối.
- **Các bước:** (1) Đưa về dạng chuẩn bằng cách nhóm và thêm bớt bình phương, hoặc đọc trực tiếp a, b, c. (2) Tính tâm I(a; b) và R = √(a² + b² − c), **kiểm điều kiện a² + b² − c > 0**. (3) Tiếp tuyến tại điểm A ∈ (C): nhận IA→ làm pháp tuyến. (4) Tiếp tuyến từ điểm ngoài / tiếp xúc đường thẳng: dùng điều kiện d(I; Δ) = R.
- **Công thức nhanh:** (x − a)² + (y − b)² = R² · x² + y² − 2ax − 2by + c = 0 ⇒ I(a; b), R = √(a² + b² − c) · Tiếp tuyến tại A(x₀; y₀) ∈ (C): (x₀ − a)(x − x₀) + (y₀ − b)(y − y₀) = 0 · Δ tiếp xúc (C) ⇔ d(I; Δ) = R.
- **Ví dụ.** Cho (C): x² + y² − 4x + 2y − 4 = 0. a) Tìm tâm và bán kính. b) Viết phương trình tiếp tuyến của (C) tại A(2; 2).
  ```
  a) So sánh với x² + y² − 2ax − 2by + c = 0:
       −2a = −4 ⇒ a = 2;   −2b = 2 ⇒ b = −1;   c = −4
     R = √(a² + b² − c) = √(4 + 1 + 4) = √9 = 3 > 0
     Vậy (C) có tâm I(2; −1), bán kính R = 3.

  b) Kiểm A(2; 2) ∈ (C):  2² + 2² − 4·2 + 2·2 − 4 = 4 + 4 − 8 + 4 − 4 = 0 ✔
     Tiếp tuyến tại A nhận IA→ = (2 − 2; 2 − (−1)) = (0; 3) làm vectơ pháp tuyến.
     Phương trình:  0(x − 2) + 3(y − 2) = 0 ⇔ y − 2 = 0 ⇔ y = 2
     Vậy tiếp tuyến tại A là y = 2.
  ```
- **Lỗi 1:** lấy tâm I(−2; 1) vì đọc thẳng hệ số trong phương trình mà quên dấu trừ trong −2a, −2b.
- **Lỗi 2:** tính R = a² + b² − c mà quên lấy căn, hoặc không kiểm a² + b² − c > 0 nên vẫn "tìm được" tâm cho một phương trình không phải đường tròn.

## H10.6. Elip
- **Nhận dạng:** phương trình dạng x²/a² + y²/b² = 1 (a > b > 0); đề nói "quỹ đạo elip", "tổng khoảng cách tới hai tiêu điểm không đổi".
- **Các bước:** (1) Đưa phương trình về dạng chính tắc (chia hai vế cho hằng số ở vế phải). (2) Đọc a² và b², suy ra a, b với **a là mẫu của x²** trong dạng chính tắc a > b. (3) Tính c = √(a² − b²). (4) Kết luận tiêu điểm F₁(−c; 0), F₂(c; 0), độ dài trục lớn 2a, trục nhỏ 2b, tâm sai e = c/a.
- **Công thức nhanh:** (E): x²/a² + y²/b² = 1 (a > b > 0) · c² = a² − b² · F₁(−c; 0), F₂(c; 0) · Trục lớn 2a, trục bé 2b, tiêu cự 2c · MF₁ + MF₂ = 2a với mọi M ∈ (E) · e = c/a < 1.
- **Ví dụ.** Cho (E): x²/25 + y²/9 = 1. a) Tìm a, b, c, tiêu điểm, độ dài hai trục, tâm sai. b) Tìm tung độ các điểm trên (E) có hoành độ x = 3.
  ```
  a) a² = 25 ⇒ a = 5;  b² = 9 ⇒ b = 3  (a = 5 > b = 3, đúng dạng chính tắc)
     c = √(a² − b²) = √(25 − 9) = √16 = 4
     Tiêu điểm: F₁(−4; 0), F₂(4; 0);  tiêu cự F₁F₂ = 2c = 8
     Độ dài trục lớn 2a = 10; độ dài trục bé 2b = 6
     Tâm sai e = c/a = 4/5 = 0,8

  b) Thay x = 3:  9/25 + y²/9 = 1 ⇔ y²/9 = 16/25 ⇔ y² = 144/25 ⇒ y = ±12/5
     Vậy hai điểm là (3; 12/5) và (3; −12/5).
     (Kiểm: MF₁ + MF₂ = 2a = 10 với M(3; 12/5) ✔)
  ```
- **Lỗi 1:** dùng c² = a² + b² (công thức của hypebol) thay vì c² = a² − b².
- **Lỗi 2:** với (E): x²/9 + y²/25 = 1 vẫn lấy a = 3 — quên rằng a là số **lớn hơn**, khi đó tiêu điểm nằm trên trục Oy.

---

# THPT – LỚP 11 (Quan hệ song song, vuông góc, khoảng cách và góc trong không gian)

> Bài hình không gian tổng hợp luôn bắt đầu bằng **hình vẽ đúng** và một câu chỉ rõ giả thiết vuông góc gốc (thường là SA ⊥ đáy).

## H11.1. Quan hệ song song trong không gian
- **Nhận dạng:** "tìm giao tuyến của hai mặt phẳng", "chứng minh đường thẳng song song mặt phẳng", "tìm thiết diện".
- **Các bước:** (1) Tìm giao tuyến: chỉ ra **hai điểm chung** của hai mặt phẳng, nối lại. (2) Chứng minh d ∥ (P): tìm trong (P) một đường thẳng d′ với d ∥ d′ và d ⊄ (P). (3) Nếu hai mặt phẳng chứa hai đường song song thì giao tuyến của chúng song song với hai đường đó. (4) Thiết diện: dựng lần lượt giao tuyến với từng mặt của hình chóp.
- **Công thức nhanh:** d ∥ (P) ⇔ {d ⊄ (P); d ∥ d′ ⊂ (P)} · (P) ∥ (Q) ⇔ (P) chứa hai đường cắt nhau cùng song song (Q) · Định lí giao tuyến: a ∥ b, a ⊂ (P), b ⊂ (Q), (P) ∩ (Q) = c ⇒ c ∥ a ∥ b · Đường trung bình: M, N trung điểm SA, SB ⇒ MN ∥ AB.
- **Ví dụ.** Cho hình chóp S.ABCD có đáy ABCD là hình bình hành tâm O. Gọi M, N lần lượt là trung điểm của SA, SB. a) Tìm giao tuyến của (SAC) và (SBD). b) Chứng minh MN ∥ (ABCD).
  ```
  a) • S là điểm chung thứ nhất: S ∈ (SAC) và S ∈ (SBD).
     • Gọi O = AC ∩ BD. Vì O ∈ AC ⊂ (SAC) và O ∈ BD ⊂ (SBD)
       nên O là điểm chung thứ hai.
     Hai mặt phẳng phân biệt có hai điểm chung S và O nên
       (SAC) ∩ (SBD) = SO.

  b) Xét ΔSAB có M, N lần lượt là trung điểm của SA, SB
     ⇒ MN là đường trung bình của ΔSAB ⇒ MN ∥ AB.
     Mà AB ⊂ (ABCD) và MN ⊄ (ABCD).
     Vậy MN ∥ (ABCD).
  ```
- **Lỗi 1:** kết luận MN ∥ (ABCD) mà **quên nêu MN ⊄ (ABCD)** — thiếu một điều kiện của định lí.
- **Lỗi 2:** tìm giao tuyến bằng cách "nhìn hình đoán" thay vì chỉ ra đủ hai điểm chung có căn cứ.

## H11.2. Quan hệ vuông góc trong không gian
- **Nhận dạng:** "chứng minh đường thẳng vuông góc mặt phẳng", "chứng minh hai mặt phẳng vuông góc"; hình chóp có cạnh bên vuông góc với đáy.
- **Các bước:** (1) Muốn d ⊥ (P): tìm trong (P) **hai đường thẳng cắt nhau** cùng vuông góc với d. (2) Khai thác giả thiết gốc SA ⊥ (ABCD) ⇒ SA vuông góc với **mọi** đường trong đáy. (3) Tìm đường thứ hai từ tính chất của đáy (hình vuông có AB ⊥ BC, hai đường chéo vuông góc…). (4) Kết luận, rồi suy ra hệ quả: d ⊥ (P), d ⊂ (Q) ⇒ (Q) ⊥ (P).
- **Công thức nhanh:** d ⊥ a, d ⊥ b, a ∩ b = I, a, b ⊂ (P) ⇒ d ⊥ (P) · d ⊥ (P) ⇒ d vuông góc mọi đường trong (P) · (Q) ⊥ (P) ⇔ (Q) chứa một đường ⊥ (P) · Ba đường vuông góc: a ⊥ b′ (hình chiếu của b) ⇒ a ⊥ b.
- **Ví dụ.** Cho hình chóp S.ABCD có đáy ABCD là hình vuông, SA ⊥ (ABCD). Chứng minh: a) BC ⊥ (SAB); b) BD ⊥ (SAC).
  ```
  a) • SA ⊥ (ABCD) mà BC ⊂ (ABCD) ⇒ SA ⊥ BC.
     • ABCD là hình vuông ⇒ BC ⊥ AB.
     • SA và AB là hai đường thẳng cắt nhau tại A, cùng nằm trong (SAB).
     Vậy BC ⊥ (SAB).
     Hệ quả: BC ⊂ (SBC) nên (SBC) ⊥ (SAB).

  b) • SA ⊥ (ABCD) mà BD ⊂ (ABCD) ⇒ SA ⊥ BD.
     • ABCD là hình vuông ⇒ hai đường chéo vuông góc: BD ⊥ AC.
     • SA và AC cắt nhau tại A, cùng nằm trong (SAC).
     Vậy BD ⊥ (SAC).
  ```
- **Lỗi 1:** chỉ chứng minh d vuông góc với **một** đường của mặt phẳng rồi kết luận d ⊥ (P).
- **Lỗi 2:** dùng hai đường thẳng **song song** (chứ không cắt nhau) trong (P) làm căn cứ.

## H11.3. Khoảng cách trong không gian
- **Nhận dạng:** "tính khoảng cách từ điểm A đến mặt phẳng (SBD)", "khoảng cách giữa hai đường thẳng chéo nhau", "độ dài đường cao hình chóp".
- **Các bước:** (1) Dựng hoặc chỉ ra **chân đường vuông góc** hạ từ điểm xuống mặt phẳng. (2) Nếu khó dựng, dùng **công thức thể tích**: d(A; (P)) = 3V/S_(P). (3) Với đỉnh tam diện vuông tại A (AB, AD, AS đôi một vuông góc), dùng hệ thức 1/d² = 1/AB² + 1/AD² + 1/AS². (4) Với hai đường chéo nhau: đưa về khoảng cách từ điểm đến mặt phẳng chứa đường kia và song song đường này.
- **Công thức nhanh:** d(A; (P)) = 3V_(chóp)/S_(đáy là (P)) · Tam diện vuông tại A: 1/d(A;(BCD))² = 1/AB² + 1/AC² + 1/AD² · d(a; b) chéo nhau = d(a; (P)) với b ⊂ (P), a ∥ (P) · A′ ∥ A qua (P) ⇒ d(A′;(P)) = d(A;(P)).
- **Ví dụ.** Cho hình chóp S.ABCD có đáy là hình vuông cạnh a, SA ⊥ (ABCD), SA = a. Tính d(A; (SBD)).
  ```
  Ba tia AB, AD, AS đôi một vuông góc (ABCD hình vuông nên AB ⊥ AD;
  SA ⊥ (ABCD) nên SA ⊥ AB và SA ⊥ AD).
  Vậy A là đỉnh của một tam diện vuông, áp dụng hệ thức:
    1/d² = 1/AB² + 1/AD² + 1/AS² = 1/a² + 1/a² + 1/a² = 3/a²
    ⇒ d² = a²/3 ⇒ d = a/√3 = a√3/3
  Vậy d(A; (SBD)) = a√3/3 ≈ 0,577a.
  (Kiểm bằng tọa độ A(0;0;0), B(a;0;0), D(0;a;0), S(0;0;a): mặt phẳng
   (SBD) là x + y + z = a, d(A) = a/√3 = a√3/3 ✔)
  ```
- **Lỗi 1:** nhầm khoảng cách từ A đến mặt phẳng với khoảng cách từ A đến một **đường thẳng** nằm trong mặt phẳng đó (luôn lớn hơn hoặc bằng).
- **Lỗi 2:** dùng hệ thức 1/d² = 1/AB² + 1/AD² + 1/AS² cho đỉnh **không** phải tam diện vuông.

## H11.4. Góc trong không gian (đường thẳng – mặt phẳng, hai mặt phẳng)
- **Nhận dạng:** "tính góc giữa SC và mặt đáy", "tính góc giữa hai mặt phẳng (SBC) và (ABC)", "góc nhị diện".
- **Các bước:** (1) Góc giữa đường thẳng và mặt phẳng: xác định **hình chiếu** của đường thẳng lên mặt phẳng; góc cần tìm là góc giữa đường thẳng và hình chiếu đó. (2) Tìm tam giác vuông chứa góc đó, tính tan (hoặc sin, cos). (3) Góc giữa hai mặt phẳng: tìm giao tuyến c, rồi tìm trong mỗi mặt một đường **vuông góc với c tại cùng một điểm**. (4) Kết luận số đo (làm tròn đến phút nếu không phải góc đặc biệt).
- **Công thức nhanh:** SA ⊥ (P), A ∈ (P) ⇒ hình chiếu của SM lên (P) là AM, góc (SM; (P)) = ∠SMA · tan∠SMA = SA/AM · Nếu a ⊥ (Q) thì mọi mặt phẳng chứa a đều ⊥ (Q) · Góc giữa hai mặt phẳng ∈ [0°; 90°].
- **Ví dụ.** Cho hình chóp S.ABC có đáy ABC vuông tại B, AB = a, BC = a√3, SA ⊥ (ABC), SA = a. a) Tính góc giữa SC và (ABC). b) Tính góc giữa (SBC) và (ABC).
  ```
  a) SA ⊥ (ABC) nên hình chiếu của S lên (ABC) là A
     ⇒ hình chiếu của SC lên (ABC) là AC ⇒ góc(SC; (ABC)) = ∠SCA.
     ΔABC vuông tại B:  AC = √(AB² + BC²) = √(a² + 3a²) = √(4a²) = 2a
     ΔSAC vuông tại A:  tan∠SCA = SA/AC = a/(2a) = 1/2
     ⇒ ∠SCA ≈ 26°34′.
     Vậy góc giữa SC và (ABC) xấp xỉ 26°34′.

  b) (SBC) ∩ (ABC) = BC.
     • BC ⊥ AB (ΔABC vuông tại B)
     • BC ⊥ SA (vì SA ⊥ (ABC))
     ⇒ BC ⊥ (SAB) ⇒ BC ⊥ SB.
     Vậy AB ⊂ (ABC) và SB ⊂ (SBC) cùng vuông góc BC tại B
     ⇒ góc giữa (SBC) và (ABC) là ∠SBA.
     ΔSAB vuông tại A:  tan∠SBA = SA/AB = a/a = 1 ⇒ ∠SBA = 45°.
     Vậy góc giữa (SBC) và (ABC) bằng 45°.
  ```
- **Lỗi 1:** lấy góc ∠SCB hoặc ∠ASC làm góc giữa SC và mặt đáy — không xác định đúng hình chiếu.
- **Lỗi 2:** khi tìm góc giữa hai mặt phẳng, lấy hai đường **không cùng vuông góc với giao tuyến** (hoặc vuông góc tại hai điểm khác nhau).

---

# THPT – LỚP 12 (Phương pháp tọa độ trong không gian Oxyz)

## H12.1. Vectơ và tọa độ trong không gian Oxyz
- **Nhận dạng:** cho tọa độ điểm/vectơ trong không gian; hỏi độ dài, trung điểm, trọng tâm, tích vô hướng, tích có hướng, điều kiện đồng phẳng.
- **Các bước:** (1) Viết tọa độ vectơ theo quy tắc "ngọn trừ gốc". (2) Áp công thức tương ứng. (3) Với tích có hướng, dùng sơ đồ định thức 2 × 2 theo từng cặp tọa độ, **chú ý dấu trừ ở thành phần thứ hai**. (4) Kết luận, kèm đơn vị / kí hiệu vectơ đầy đủ.
- **Công thức nhanh:** AB→ = (x_B − x_A; y_B − y_A; z_B − z_A) · |u→| = √(x² + y² + z²) · u→·v→ = x₁x₂ + y₁y₂ + z₁z₂ · [u→, v→] = (y₁z₂ − z₁y₂; z₁x₂ − x₁z₂; x₁y₂ − y₁x₂) · Trung điểm M = ((x_A+x_B)/2; …) · Trọng tâm G = ((x_A+x_B+x_C)/3; …) · u→, v→, w→ đồng phẳng ⇔ [u→,v→]·w→ = 0.
- **Ví dụ.** Cho A(1; 2; −1), B(3; 0; 3), u→ = (1; 2; −1), v→ = (2; 0; 3). a) Tính AB→, |AB→| và trung điểm M của AB. b) Tính [u→, v→].
  ```
  a) AB→ = (3 − 1; 0 − 2; 3 − (−1)) = (2; −2; 4)
     |AB→| = √(2² + (−2)² + 4²) = √(4 + 4 + 16) = √24 = 2√6 ≈ 4,90
     Trung điểm:  M((1+3)/2; (2+0)/2; (−1+3)/2) = M(2; 1; 1)

  b) [u→, v→] = ( 2·3 − (−1)·0 ;  (−1)·2 − 1·3 ;  1·0 − 2·2 )
               = ( 6 ; −5 ; −4 )
     Kiểm vuông góc: [u→,v→]·u→ = 6 − 10 + 4 = 0 ✔
     Vậy [u→, v→] = (6; −5; −4).
  ```
- **Lỗi 1:** viết AB→ = (x_A − x_B; …) — trừ ngược chiều nên đổi dấu cả ba tọa độ.
- **Lỗi 2:** quên **dấu trừ** ở thành phần thứ hai của tích có hướng.

## H12.2. Phương trình mặt phẳng
- **Nhận dạng:** "viết phương trình mặt phẳng đi qua …", "mặt phẳng trung trực", "mặt phẳng song song / vuông góc với …".
- **Các bước:** (1) Tìm **một điểm** thuộc mặt phẳng. (2) Tìm **vectơ pháp tuyến n→**: từ đường thẳng vuông góc (lấy VTCP), từ mặt phẳng song song (lấy VTPT của nó), hoặc từ hai vectơ trong mặt phẳng bằng **tích có hướng**. (3) Viết A(x − x₀) + B(y − y₀) + C(z − z₀) = 0 rồi rút gọn. (4) Thay lại tọa độ các điểm đã cho để kiểm.
- **Công thức nhanh:** (P): Ax + By + Cz + D = 0 có n→ = (A; B; C) · Qua A, B, C: n→ = [AB→, AC→] · Mặt chắn: x/a + y/b + z/c = 1 · (P) ∥ (Q) ⇒ cùng n→, khác D · (P) ⊥ d ⇒ n_P→ = u_d→.
- **Ví dụ.** a) Viết phương trình mặt phẳng (P) qua A(1; 2; −1) và vuông góc với đường thẳng d có VTCP u→ = (2; −1; 3). b) Viết phương trình mặt phẳng qua A(1; 0; 0), B(0; 2; 0), C(0; 0; 3).
  ```
  a) (P) ⊥ d ⇒ n_P→ = u_d→ = (2; −1; 3).
     (P) qua A(1; 2; −1):
       2(x − 1) − 1(y − 2) + 3(z + 1) = 0
       2x − 2 − y + 2 + 3z + 3 = 0
       2x − y + 3z + 3 = 0
     Thử lại A: 2 · 1 − 2 + 3 · (−1) + 3 = 2 − 2 − 3 + 3 = 0 ✔
     Vậy (P): 2x − y + 3z + 3 = 0.

  b) Ba điểm nằm trên ba trục nên dùng phương trình mặt chắn:
       x/1 + y/2 + z/3 = 1
     Nhân hai vế với 6:  6x + 3y + 2z = 6 ⇔ 6x + 3y + 2z − 6 = 0
     Thử lại: A(1;0;0) → 6 − 6 = 0 ✔; B(0;2;0) → 6 − 6 = 0 ✔; C(0;0;3) → 6 − 6 = 0 ✔
     Vậy mặt phẳng cần tìm là 6x + 3y + 2z − 6 = 0.
  ```
- **Lỗi 1:** lấy tọa độ điểm A làm vectơ pháp tuyến (điểm và vectơ pháp tuyến là hai thứ khác nhau).
- **Lỗi 2:** dùng phương trình mặt chắn khi mặt phẳng **đi qua gốc tọa độ** (khi đó không tồn tại dạng mặt chắn).

## H12.3. Phương trình đường thẳng trong không gian
- **Nhận dạng:** "viết phương trình tham số / chính tắc của đường thẳng", "đường thẳng qua hai điểm", "đường thẳng vuông góc mặt phẳng", "tìm giao điểm của đường thẳng và mặt phẳng".
- **Các bước:** (1) Tìm **một điểm** M₀ thuộc đường thẳng. (2) Tìm **vectơ chỉ phương u→**: qua hai điểm thì u→ = AB→; vuông góc (P) thì u→ = n_P→; giao tuyến hai mặt phẳng thì u→ = [n₁→, n₂→]. (3) Viết dạng tham số rồi chuyển sang chính tắc (chỉ khi cả ba tọa độ của u→ khác 0). (4) Tìm giao điểm với (P): thay x, y, z tham số vào phương trình (P), giải ra t, thay ngược lại.
- **Công thức nhanh:** Tham số: x = x₀ + at, y = y₀ + bt, z = z₀ + ct · Chính tắc: (x − x₀)/a = (y − y₀)/b = (z − z₀)/c (abc ≠ 0) · d ⊥ (P) ⇒ u_d→ = n_P→ · d ∥ (P) ⇔ u_d→·n_P→ = 0 và M₀ ∉ (P).
- **Ví dụ.** a) Viết phương trình tham số và chính tắc của đường thẳng d qua A(1; −2; 3) với u→ = (2; 1; −1). b) Tìm giao điểm của d với mặt phẳng (P): x + y + z − 4 = 0.
  ```
  a) Tham số:  x = 1 + 2t;  y = −2 + t;  z = 3 − t   (t ∈ ℝ)
     Chính tắc: (x − 1)/2 = (y + 2)/1 = (z − 3)/(−1)

  b) Thay tọa độ tham số vào (P):
       (1 + 2t) + (−2 + t) + (3 − t) − 4 = 0
       1 + 2t − 2 + t + 3 − t − 4 = 0
       2t − 2 = 0  ⇒  t = 1
     Thay t = 1:  x = 3;  y = −1;  z = 2
     Thử lại: 3 + (−1) + 2 − 4 = 0 ✔
     Vậy giao điểm là M(3; −1; 2).
  ```
- **Lỗi 1:** viết chính tắc là (x − 1)/2 = (y − 2)/1 = (z − 3)/(−1) — sai dấu ở tọa độ y₀ = −2 (phải là y + 2).
- **Lỗi 2:** chuyển sang dạng chính tắc khi một thành phần của u→ bằng 0 (khi đó phải giữ dạng tham số hoặc viết riêng phương trình đó).

## H12.4. Phương trình mặt cầu
- **Nhận dạng:** phương trình có đủ x², y², z² với hệ số bằng nhau; hoặc đề nói "mặt cầu tâm …, bán kính …", "mặt cầu tiếp xúc mặt phẳng", "mặt cầu qua bốn điểm".
- **Các bước:** (1) Đưa về dạng x² + y² + z² − 2ax − 2by − 2cz + d = 0. (2) Đọc tâm I(a; b; c) và tính R = √(a² + b² + c² − d), **kiểm a² + b² + c² − d > 0**. (3) Mặt cầu tiếp xúc mặt phẳng (P) ⇒ R = d(I; (P)). (4) Viết dạng chuẩn (x − a)² + (y − b)² + (z − c)² = R².
- **Công thức nhanh:** (S): (x − a)² + (y − b)² + (z − c)² = R², tâm I(a; b; c) · Dạng khai triển: R = √(a² + b² + c² − d) · (S) tiếp xúc (P) ⇔ d(I;(P)) = R · (S) cắt (P) theo đường tròn bán kính r = √(R² − d(I;(P))²).
- **Ví dụ.** a) Tìm tâm và bán kính của (S): x² + y² + z² − 2x + 4y − 6z − 2 = 0. b) Viết phương trình mặt cầu tâm I(1; −2; 3) tiếp xúc mặt phẳng (P): 2x − y + 2z + 1 = 0.
  ```
  a) −2a = −2 ⇒ a = 1;  −2b = 4 ⇒ b = −2;  −2c = −6 ⇒ c = 3;  d = −2
     R = √(a² + b² + c² − d) = √(1 + 4 + 9 + 2) = √16 = 4 > 0
     Vậy (S) có tâm I(1; −2; 3), bán kính R = 4.

  b) Mặt cầu tiếp xúc (P) nên R = d(I; (P)):
       d(I; (P)) = |2·1 − (−2) + 2·3 + 1| / √(2² + (−1)² + 2²)
                 = |2 + 2 + 6 + 1| / √9 = 11/3
     Vậy (S): (x − 1)² + (y + 2)² + (z − 3)² = (11/3)² = 121/9.
  ```
- **Lỗi 1:** đọc tâm I(−1; 2; −3) vì lấy thẳng hệ số mà quên dấu trừ trong −2a, −2b, −2c.
- **Lỗi 2:** viết vế phải của dạng chuẩn là R thay vì **R²**.

## H12.5. Khoảng cách và góc trong Oxyz
- **Nhận dạng:** "tính khoảng cách từ điểm đến mặt phẳng / đường thẳng", "tính góc giữa hai đường thẳng / hai mặt phẳng / đường thẳng và mặt phẳng".
- **Các bước:** (1) Xác định đúng đối tượng: điểm → lấy tọa độ; mặt phẳng → lấy n→; đường thẳng → lấy M₀ và u→. (2) Chọn đúng công thức (chú ý: góc giữa **đường thẳng và mặt phẳng** dùng **sin**, các trường hợp còn lại dùng **cos**). (3) Luôn lấy **giá trị tuyệt đối** ở tử để kết quả không âm. (4) Kết luận số đo góc trong [0°; 90°].
- **Công thức nhanh:** d(M₀;(P)) = |Ax₀ + By₀ + Cz₀ + D|/√(A²+B²+C²) · d(M; Δ) = |[MM₀→, u→]| / |u→| · cos(d₁,d₂) = |u₁→·u₂→|/(|u₁→||u₂→|) · cos((P),(Q)) = |n₁→·n₂→|/(|n₁→||n₂→|) · **sin**(d,(P)) = |u→·n→|/(|u→||n→|).
- **Ví dụ.** a) Tính d(M; (P)) với M(1; 2; −1), (P): x + 2y − 2z + 3 = 0. b) Tính góc giữa hai đường thẳng có VTCP u₁→ = (1; 1; 0), u₂→ = (0; 1; 1). c) Tính góc giữa (P): x + y + z − 1 = 0 và (Q): x − y = 0.
  ```
  a) d(M; (P)) = |1 + 2·2 − 2·(−1) + 3| / √(1² + 2² + (−2)²)
               = |1 + 4 + 2 + 3| / √9 = 10/3 ≈ 3,33

  b) cos(d₁, d₂) = |u₁→·u₂→| / (|u₁→| · |u₂→|)
     u₁→·u₂→ = 1·0 + 1·1 + 0·1 = 1
     |u₁→| = √(1 + 1 + 0) = √2;  |u₂→| = √(0 + 1 + 1) = √2
     cos = |1|/(√2 · √2) = 1/2  ⇒  góc = 60°

  c) n_P→ = (1; 1; 1);  n_Q→ = (1; −1; 0)
     n_P→·n_Q→ = 1 − 1 + 0 = 0
     cos((P),(Q)) = 0 ⇒ góc = 90°, tức (P) ⊥ (Q).
  ```
- **Lỗi 1:** dùng **cos** cho góc giữa đường thẳng và mặt phẳng (công thức đúng cho ra **sin** của góc đó).
- **Lỗi 2:** bỏ dấu giá trị tuyệt đối, được cos âm rồi kết luận góc tù (góc giữa hai đường thẳng / hai mặt phẳng luôn ≤ 90°).

---

## Ghi chú khi dùng bảng này

1. Một chuyên đề hình = 3–6 dạng liền mạch (VD "Đường tròn lớp 9" = D9.5 tách nhỏ thành 4–5 dạng con).
2. Không bê nguyên văn ví dụ ở đây vào giáo án — đổi bối cảnh và **đổi số**, rồi kiểm lại bằng máy.
3. Với hình học không gian và tọa độ, luôn viết một dòng **"Chọn hệ trục / dựng hình chiếu"** trước khi tính; đó là bước học sinh hay bỏ.
4. Mục "lỗi thường gặp" ở đây mới là *học sinh làm gì*. Khi viết vào giáo án phải đủ bộ ba **làm gì – vì sao – xử lý/mẹo** (xem `khung-giao-an.md`).

Đã kiểm 15 ví dụ bằng sympy (15 dạng THPT mới H10.1–H12.5; 8 dạng tiểu học – THCS giữ nguyên từ `_dang-toan-goc.md`).
