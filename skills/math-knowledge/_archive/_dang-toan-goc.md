# Bảng tra các dạng toán theo lớp

Dùng để viết **PHẦN I** của giáo án chuyên đề nhanh và đúng. Mỗi mục là bộ khung sẵn cho một Dạng:
tên chuẩn → nhận dạng → các bước → công thức nhanh → ví dụ có lời giải đúng văn phong → 2 lỗi thường gặp.

Quy ước: mọi số trong ví dụ đã được kiểm bằng máy. Khi soạn bài mới, **đổi số phải kiểm lại**
(`math_verify.py`) trước khi ghi vào JSON. Không dùng kiến thức vượt lớp — đối chiếu
`math-worksheet/references/chuong-trinh.md`.
Văn phong: tiểu học = *lời giải + phép tính (đơn vị) + Đáp số*, không đặt ẩn.
THCS = được đặt ẩn / lập luận có căn cứ.

---

# LỚP 2 – 3

## D2.1. Bài toán nhiều hơn – ít hơn (lớp 2)
- **Nhận dạng:** "nhiều hơn … con", "ít hơn … quyển", cho một đại lượng và phần chênh lệch.
- **Các bước:** (1) Xác định ai là đại lượng đã biết. (2) "Nhiều hơn" → cộng; "ít hơn" → trừ. (3) Viết lời giải + phép tính + đơn vị.
- **Công thức nhanh:** Số lớn = Số bé + phần hơn; Số bé = Số lớn − phần hơn.
- **Ví dụ.** Lan có 24 con tem, Hùng có nhiều hơn Lan 8 con tem. Hỏi Hùng có bao nhiêu con tem?
  ```
  Số con tem của Hùng là:
        24 + 8 = 32 (con tem)
                        Đáp số: 32 con tem.
  ```
- **Lỗi 1:** thấy chữ "nhiều hơn" trong câu *hỏi* ("Hùng nhiều hơn Lan bao nhiêu?") vẫn cộng. → Bắt gạch chân câu hỏi trước.
- **Lỗi 2:** quên đơn vị trong ngoặc sau kết quả.

## D3.1. Gấp một số lên nhiều lần – Giảm đi một số lần (lớp 3)
- **Nhận dạng:** "gấp … lần" → nhân; "giảm đi … lần" → chia.
- **Các bước:** (1) Tìm đại lượng gốc. (2) Nhân (gấp) hoặc chia (giảm). (3) Nếu hỏi "cả hai" thì cộng thêm một bước.
- **Ví dụ.** Mai gấp được 9 ngôi sao, Hoa gấp được gấp 4 lần Mai. Hỏi cả hai bạn gấp được bao nhiêu ngôi sao?
  ```
  Số ngôi sao Hoa gấp được là:
        9 × 4 = 36 (ngôi sao)
  Số ngôi sao cả hai bạn gấp được là:
        9 + 36 = 45 (ngôi sao)
                        Đáp số: 45 ngôi sao.
  ```
- **Lỗi 1:** trả lời 36 rồi dừng, quên câu hỏi "cả hai".
- **Lỗi 2:** nhầm "giảm đi 4 lần" (chia 4) với "giảm đi 4 đơn vị" (trừ 4).

## D3.2. So sánh số lớn gấp mấy lần số bé (lớp 3)
- **Nhận dạng:** "gấp mấy lần", "bằng một phần mấy" — kết quả là **số lần**, không có đơn vị.
- **Các bước:** (1) Lấy số lớn chia số bé. (2) Ghi "… lần".
- **Ví dụ.** Đàn gà có 45 con, đàn vịt có 9 con. Hỏi số gà gấp mấy lần số vịt?
  ```
  Số gà gấp số vịt số lần là:
        45 : 9 = 5 (lần)
                        Đáp số: 5 lần.
  ```
- **Lỗi 1:** ghi đơn vị "con" cho kết quả (45 : 9 = 5 con) — sai bản chất.
- **Lỗi 2:** chia ngược (9 : 45).

## D3.3. Chia có dư – bài toán thực tế (lớp 3)
- **Nhận dạng:** xếp bàn, xếp xe, đóng hộp; số bị chia không chia hết.
- **Các bước:** (1) Đặt phép chia. (2) Viết `a : b = q (dư r)`. (3) **Đọc lại câu hỏi**: cần "đủ chỗ" → cộng thêm 1; cần "được nhiều nhất" → giữ nguyên q.
- **Công thức nhanh:** a = b × q + r, với 0 ≤ r < b.
- **Ví dụ.** Lớp có 47 học sinh, mỗi bàn ngồi được 4 bạn. Hỏi cần ít nhất bao nhiêu cái bàn?
  ```
  Ta có:
        47 : 4 = 11 (dư 3)
  Xếp 11 bàn thì còn thừa 3 bạn, phải thêm 1 bàn nữa.
  Số bàn cần ít nhất là:
        11 + 1 = 12 (cái bàn)
                        Đáp số: 12 cái bàn.
  ```
- **Lỗi 1:** trả lời 11 bàn, bỏ rơi 3 bạn dư.
- **Lỗi 2:** số dư lớn hơn hoặc bằng số chia (chia chưa hết).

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

# LỚP 4

## D4.1. Tìm hai số khi biết Tổng và Hiệu
- **Nhận dạng:** cho **tổng** ("cả hai … được", "chu vi", "trung bình cộng") và **hiệu** ("hơn … là", "kém … là").
- **Các bước:** (1) Xác định tổng thật và hiệu thật. (2) Số lớn = (Tổng + Hiệu) : 2. (3) Số bé = Tổng − Số lớn. (4) Thử lại: cộng ra tổng, trừ ra hiệu.
- **Công thức nhanh:** Số lớn = (T + H) : 2; Số bé = (T − H) : 2.
- **Ví dụ.** Hai lớp trồng được 84 cây. Lớp 4A trồng nhiều hơn lớp 4B 12 cây. Hỏi mỗi lớp trồng bao nhiêu cây?
  ```
  Số cây lớp 4A trồng được là:
        (84 + 12) : 2 = 48 (cây)
  Số cây lớp 4B trồng được là:
        84 − 48 = 36 (cây)
                        Đáp số: Lớp 4A 48 cây; lớp 4B 36 cây.
  ```
- **Lỗi 1:** quên chia 2 sau khi cộng tổng với hiệu.
- **Lỗi 2:** với hình chữ nhật, lấy thẳng **chu vi** làm tổng (phải chia đôi trước).

## D4.2. Trung bình cộng
- **Nhận dạng:** "trung bình mỗi …", "trung bình cộng của … là".
- **Các bước:** (1) Tính tổng các số hạng. (2) Chia cho số số hạng. (3) Bài ngược: Tổng = TBC × số số hạng.
- **Công thức nhanh:** TBC = Tổng : n; Tổng = TBC × n.
- **Ví dụ.** Ba tổ trồng được lần lượt 24 cây, 30 cây, 27 cây. Hỏi trung bình mỗi tổ trồng được bao nhiêu cây?
  ```
  Tổng số cây ba tổ trồng được là:
        24 + 30 + 27 = 81 (cây)
  Trung bình mỗi tổ trồng được là:
        81 : 3 = 27 (cây)
                        Đáp số: 27 cây.
  ```
- **Lỗi 1:** chia sai số số hạng (đếm thiếu một tổ).
- **Lỗi 2:** bài ngược — biết TBC hai số là 105 nhưng quên nhân 2 để ra tổng 210.

## D4.3. Phân số – cộng, trừ, so sánh
- **Nhận dạng:** phần việc, phần bể nước, phần quãng đường; hai phân số khác mẫu.
- **Các bước:** (1) Rút gọn nếu được. (2) Quy đồng mẫu số. (3) Cộng/trừ tử, giữ mẫu. (4) Rút gọn kết quả.
- **Công thức nhanh:** a/b + c/d = (ad + cb)/(bd); so sánh cùng tử thì mẫu nhỏ hơn là phân số lớn hơn.
- **Ví dụ.** Vòi thứ nhất chảy được 2/5 bể, vòi thứ hai chảy được 1/3 bể. Hỏi cả hai vòi chảy được bao nhiêu phần bể?
  ```
  Số phần bể cả hai vòi chảy được là:
        2/5 + 1/3 = 6/15 + 5/15 = 11/15 (bể)
                        Đáp số: 11/15 bể.
  ```
- **Lỗi 1:** cộng tử với tử, mẫu với mẫu (2/5 + 1/3 = 3/8).
- **Lỗi 2:** quy đồng tử mà quên nhân tương ứng cho mẫu.

> **Không đưa vào lớp 4:** *tổng – tỉ, hiệu – tỉ* (lớp 5), *dấu hiệu chia hết* (lớp 6),
> *số thập phân* (lớp 5), *công thức diện tích hình bình hành / hình thoi* (lớp 6).
> Lớp 4 chỉ có tổng – hiệu. Xem D5.1, D5.2, D6.5.

---

# LỚP 5

## D5.1. Tìm hai số khi biết Tổng và Tỉ số
- **Nhận dạng:** cho **tổng** và **tỉ số** ("gấp … lần", "bằng a/b của", "cứ 2 nam thì có 3 nữ").
- **Các bước:** (1) Vẽ sơ đồ đoạn thẳng. (2) Tổng số phần = a + b. (3) Số bé = Tổng : tổng số phần × a. (4) Số lớn = Tổng − số bé. (5) Đáp số.
- **Công thức nhanh:** Số bé = T : (a + b) × a; Số lớn = T : (a + b) × b.
- **Ví dụ.** Tổng hai số là 42. Số bé bằng 2/5 số lớn. Tìm hai số.
  ```
  Tổng số phần bằng nhau là:
        2 + 5 = 7 (phần)
  Số bé là:
        42 : 7 × 2 = 12
  Số lớn là:
        42 − 12 = 30
                        Đáp số: Số bé 12; số lớn 30.
  ```
- **Lỗi 1:** nhầm sang Tổng – Hiệu. *Mẹo:* "hơn/kém" → Hiệu; "gấp / bằng một phần mấy" → Tỉ số.
- **Lỗi 2:** khi đề "thêm/bớt" mà quên tính lại **tổng mới** trước khi chia phần.

## D5.2. Tìm hai số khi biết Hiệu và Tỉ số
- **Nhận dạng:** cho **hiệu** ("hơn … là", "kém … là", hiệu tuổi) và **tỉ số**.
- **Các bước:** (1) Vẽ sơ đồ. (2) Hiệu số phần = b − a. (3) Số bé = Hiệu : hiệu số phần × a. (4) Số lớn = Số bé + Hiệu.
- **Công thức nhanh:** Số bé = H : (b − a) × a; Số lớn = Số bé + H.
- **Ví dụ.** Hiệu hai số là 36, số lớn gấp 4 lần số bé. Tìm hai số.
  ```
  Hiệu số phần bằng nhau là:
        4 − 1 = 3 (phần)
  Số bé là:
        36 : 3 × 1 = 12
  Số lớn là:
        12 + 36 = 48
                        Đáp số: Số bé 12; số lớn 48.
  ```
- **Lỗi 1:** **cộng** số phần thay vì trừ (phản xạ từ dạng tổng – tỉ).
- **Lỗi 2:** bài tuổi — quên rằng hiệu số tuổi **không đổi** theo thời gian, đi cộng thêm số năm vào hiệu.

## D5.3. Tỉ số phần trăm – ba bài toán cơ bản
- **Nhận dạng:** ba câu hỏi khác nhau — (a) "tính tỉ số phần trăm của A so với B", (b) "tính a% của B", (c) "biết a% của một số bằng c, tìm số đó".
- **Các bước:** (1) Đọc xem cái gì là **toàn bộ** (mẫu số, ứng 100%). (2) Chọn đúng một trong ba công thức. (3) Làm tròn theo yêu cầu đề.
- **Công thức nhanh:**
  | Bài toán | Công thức |
  |---|---|
  | Tỉ số % của A và B | A : B × 100 % |
  | Tìm a% của B | B : 100 × a |
  | Biết a% của số đó bằng c | c : a × 100 |
- **Ví dụ (cả ba).**
  ```
  a) Tỉ số phần trăm của 21 và 60 là:
        21 : 60 = 0,35 = 35%
  b) 15% của 240 là:
        240 : 100 × 15 = 36
  c) Tìm một số, biết 30% của nó bằng 42:
        42 : 30 × 100 = 140
                        Đáp số: a) 35%;  b) 36;  c) 140.
  ```
- **Lỗi 1:** chia ngược (60 : 21) — không xác định được đâu là "toàn bộ".
- **Lỗi 2:** lẫn bài (b) với bài (c): thấy chữ "của nó" là nhân luôn, ra 42 × 30 : 100.

## D5.4. Chuyển động đều – v, s, t và hai vật ngược chiều
> *Chuyển động đều ở lớp 5 là nội dung **nâng cao*** (SGK không có bài riêng): phải dạy ba công thức gốc
> và cách đổi đơn vị thời gian trước khi ra bài. D5.5, D5.6 cũng vậy.
- **Nhận dạng:** cho 2 trong 3 đại lượng; hoặc hai vật khởi hành từ hai đầu, đi **ngược chiều**, hỏi "gặp nhau lúc mấy giờ / sau bao lâu".
- **Các bước:** (1) **Đổi đơn vị đồng bộ** (phút → giờ) — viết thành dòng riêng. (2) Ngược chiều → cộng vận tốc. (3) t = khoảng cách : tổng vận tốc. (4) Cộng vào giờ khởi hành để ra thời điểm.
- **Công thức nhanh:** v = s : t; s = v × t; t = s : v; t(gặp nhau) = d : (v₁ + v₂).
- **Ví dụ.** Hai thành phố A và B cách nhau 180 km. Lúc 7 giờ, một ô tô đi từ A với vận tốc 50 km/giờ, cùng lúc một xe máy đi từ B về phía A với vận tốc 40 km/giờ. Hỏi hai xe gặp nhau lúc mấy giờ?
  ```
  Hai xe đi ngược chiều nên tổng vận tốc là:
        50 + 40 = 90 (km/giờ)
  Thời gian đi đến lúc gặp nhau là:
        180 : 90 = 2 (giờ)
  Hai xe gặp nhau lúc:
        7 giờ + 2 giờ = 9 giờ
                        Đáp số: 9 giờ.
  ```
- **Lỗi 1:** không đổi đơn vị (chia 105 cho "1,45" thay vì 1,75 giờ).
- **Lỗi 2:** lấy trung bình cộng hai vận tốc để tính vận tốc trung bình cả đi và về — phải lấy **tổng quãng đường : tổng thời gian**.

## D5.5. Chuyển động cùng chiều – đuổi kịp
- **Nhận dạng:** hai vật đi **cùng chiều**, một vật xuất phát trước hoặc ở phía trước một khoảng d; "sau bao lâu thì đuổi kịp".
- **Các bước:** (1) Tính khoảng cách ban đầu d (nếu lệch giờ: d = quãng đường vật đi trước đã chạy). (2) Hiệu vận tốc = v₁ − v₂. (3) t = d : hiệu vận tốc. (4) Đổi ra giờ – phút.
- **Công thức nhanh:** t(đuổi kịp) = d : (v₁ − v₂), với v₁ > v₂.
- **Ví dụ.** Một xe đạp đi với vận tốc 12 km/giờ. Cùng lúc, một xe máy đi với vận tốc 36 km/giờ từ điểm cách xe đạp 18 km phía sau, đuổi theo. Hỏi sau bao lâu xe máy đuổi kịp xe đạp?
  ```
  Hiệu vận tốc của hai xe là:
        36 − 12 = 24 (km/giờ)
  Thời gian xe máy đuổi kịp xe đạp là:
        18 : 24 = 0,75 (giờ)
  Đổi: 0,75 giờ = 45 phút
                        Đáp số: 45 phút.
  ```
- **Lỗi 1:** dùng **tổng** vận tốc cho bài đuổi kịp (và hiệu cho bài gặp nhau).
- **Lỗi 2:** bài lệch giờ — quên trừ quãng đường vật đi trước đã chạy được.

## D5.6. Chuyển động trên dòng nước (xuôi – ngược dòng)
- **Nhận dạng:** ca nô, thuyền, bè trên sông; có "vận tốc dòng nước".
- **Các bước:** (1) v xuôi = v thực + v dòng; v ngược = v thực − v dòng. (2) Dùng v tương ứng với chiều đi. (3) Bài ngược: v thực = (v xuôi + v ngược) : 2; v dòng = (v xuôi − v ngược) : 2.
- **Ví dụ.** Một ca nô có vận tốc thực 18 km/giờ, vận tốc dòng nước 2 km/giờ. Quãng sông AB dài 40 km. Tính thời gian ca nô đi xuôi dòng từ A đến B và thời gian đi ngược dòng từ B về A.
  ```
  Vận tốc ca nô khi xuôi dòng là:
        18 + 2 = 20 (km/giờ)
  Thời gian đi xuôi dòng là:
        40 : 20 = 2 (giờ)
  Vận tốc ca nô khi ngược dòng là:
        18 − 2 = 16 (km/giờ)
  Thời gian đi ngược dòng là:
        40 : 16 = 2,5 (giờ)
                        Đáp số: Xuôi dòng 2 giờ; ngược dòng 2,5 giờ.
  ```
- **Lỗi 1:** dùng vận tốc thực cho cả hai chiều.
- **Lỗi 2:** cộng vận tốc dòng vào chiều ngược (nhớ: xuôi thì nước đẩy → cộng).

## D5.7. Số thập phân – bốn phép tính trong bài toán thực tế
- **Nhận dạng:** giá tiền, khối lượng, số đo có dấu phẩy.
- **Các bước:** (1) Đặt tính thẳng dấu phẩy (cộng/trừ) hoặc đếm chữ số phần thập phân (nhân). (2) Chia cho số thập phân: nhân cả hai số với 10, 100… để số chia thành số tự nhiên. (3) Ghi đơn vị.
- **Ví dụ.** Mẹ mua 12,5 kg gạo, giá 18.000 đồng một ki-lô-gam. Hỏi mẹ phải trả bao nhiêu tiền?
  ```
  Số tiền mẹ phải trả là:
        12,5 × 18.000 = 225.000 (đồng)
                        Đáp số: 225.000 đồng.
  ```
- **Lỗi 1:** cộng/trừ mà không thẳng dấu phẩy (3,5 + 12 viết lệch cột).
- **Lỗi 2:** nhân xong đặt sai vị trí dấu phẩy (đếm thiếu chữ số phần thập phân).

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

# LỚP 6

## D6.1. ƯCLN – BCNN và bài toán thực tế
- **Nhận dạng:** **ƯCLN** khi "chia đều thành các phần bằng nhau, nhiều nhất". **BCNN** khi "cùng lúc quay lại", "ít nhất", số cần tìm chia hết cho nhiều số.
- **Các bước:** (1) Phân tích ra thừa số nguyên tố. (2) ƯCLN = tích các thừa số **chung**, số mũ **nhỏ nhất**; BCNN = tích các thừa số **chung và riêng**, số mũ **lớn nhất**. (3) Trả lời đúng câu hỏi (số phần, hay số bút mỗi phần).
- **Ví dụ.** Cô giáo có 48 bút và 60 quyển vở, muốn chia đều vào các phần quà. Hỏi chia được nhiều nhất bao nhiêu phần quà, mỗi phần có bao nhiêu bút và bao nhiêu vở?
  ```
  48 = 2⁴ · 3;  60 = 2² · 3 · 5 ⇒ ƯCLN(48; 60) = 2² · 3 = 12
  Vậy chia được nhiều nhất 12 phần quà.
  Mỗi phần có: 48 : 12 = 4 (bút) và 60 : 12 = 5 (quyển vở).
  Vậy chia được nhiều nhất 12 phần quà, mỗi phần 4 bút và 5 quyển vở.
  ```
- **Lỗi 1:** dùng BCNN cho bài "chia nhiều nhất" và ngược lại. *Mẹo:* "nhiều nhất / chia đều" → ƯCLN; "ít nhất / cùng lúc lặp lại" → BCNN.
- **Lỗi 2:** tìm được ƯCLN rồi dừng, quên câu hỏi phụ về mỗi phần.

## D6.2. Cộng, trừ số nguyên và quy tắc dấu ngoặc
- **Nhận dạng:** biểu thức có số âm, có dấu ngoặc đứng sau dấu trừ.
- **Các bước:** (1) Bỏ ngoặc: dấu "+" trước ngoặc giữ nguyên dấu bên trong, dấu "−" thì **đổi dấu tất cả**. (2) Nhóm số dương với nhau, số âm với nhau. (3) Tính.
- **Công thức nhanh:** a − (−b) = a + b; a − (b − c) = a − b + c.
- **Ví dụ.** Tính: (−15) + 27 − (−8).
  ```
  (−15) + 27 − (−8) = (−15) + 27 + 8
                    = 12 + 8
                    = 20
  Vậy giá trị của biểu thức là 20.
  ```
- **Lỗi 1:** bỏ ngoặc sau dấu trừ mà chỉ đổi dấu số hạng đầu.
- **Lỗi 2:** viết `-15 + 27` thành `-(15 + 27)`.

## D6.3. Tìm x với số nguyên (quan hệ thành phần phép tính + quy tắc dấu ngoặc)
> **Lưu ý cấp lớp:** ở lớp 6 học sinh tìm x bằng **quan hệ giữa các thành phần phép tính**
> ("số hạng chưa biết = tổng − số hạng đã biết") và **quy tắc dấu ngoặc**.
> *Quy tắc chuyển vế* được phát biểu chính thức ở **lớp 7** (KNTT 7 Bài 4) — với lớp 6 hãy diễn đạt là
> "chuyển sang vế kia và đổi dấu" kèm giải thích bằng phép trừ hai vế, đừng gọi tên định lí.
- **Nhận dạng:** "Tìm x, biết…" với x nằm trong biểu thức có cộng/trừ và nhân/chia, có thể có số âm.
- **Các bước:** (1) Xác định x đang đóng vai trò gì (số hạng, số bị trừ, thừa số…). (2) Đưa về dạng đơn giản hơn từng bước, mỗi dòng làm **một** việc. (3) Chia hai vế cho hệ số của x. (4) Kết luận "Vậy x = …" và **thử lại**.
- **Công thức nhanh:** số hạng chưa biết = tổng − số hạng đã biết · thừa số chưa biết = tích : thừa số đã biết · a − (−b) = a + b.
- **Ví dụ.** Tìm x, biết: 2x − 9 = 15.
  ```
  2x − 9 = 15
  2x = 15 + 9          (2x là số bị trừ: số bị trừ = hiệu + số trừ)
  2x = 24
  x = 24 : 2
  x = 12
  Vậy x = 12.   (Thử lại: 2 · 12 − 9 = 24 − 9 = 15 ✔)
  ```
- **Lỗi 1:** chuyển sang vế kia mà **không đổi dấu**.
- **Lỗi 2:** chia cả hai vế cho hệ số nhưng chỉ chia một vế.

## D6.4. Tìm giá trị phân số của một số và bài toán ngược
- **Nhận dạng:** "tìm m/n của a" (thuận) · "biết m/n của số đó bằng c, tìm số đó" (ngược).
- **Các bước:** (1) Xác định số nào là **toàn bộ**. (2) Thuận → **nhân**; ngược → **chia**. (3) Kiểm bằng cách thay ngược lại.
- **Công thức nhanh:** m/n của a = a · m/n; nếu m/n của x = c thì x = c : m/n = c · n/m.
- **Ví dụ.** a) Tìm 3/5 của 45. b) Tìm một số, biết 2/7 của nó bằng 14.
  ```
  a) 3/5 của 45 là:  45 · 3/5 = 27
  b) Số cần tìm là:  14 : 2/7 = 14 · 7/2 = 49
  Vậy a) 27;  b) 49.   (Thử lại: 49 · 2/7 = 14 ✔)
  ```
- **Lỗi 1:** bài ngược vẫn nhân (14 · 2/7 = 4).
- **Lỗi 2:** chia phân số mà quên đảo ngược phân số thứ hai.

## D6.5. Dấu hiệu chia hết cho 2, 3, 5, 9
- **Nhận dạng:** "tìm chữ số thích hợp", "viết số chia hết cho …".
- **Các bước:** (1) Áp dấu hiệu ràng buộc **chặt nhất** trước (thường là chia hết cho 5 hoặc 2 — chốt chữ số tận cùng). (2) Thử các khả năng còn lại với dấu hiệu tổng chữ số. (3) Kết luận.
- **Công thức nhanh:** chia hết 2 ↔ tận cùng 0;2;4;6;8 · chia hết 5 ↔ tận cùng 0;5 · chia hết 3 (hoặc 9) ↔ tổng các chữ số chia hết cho 3 (hoặc 9).
- **Ví dụ.** Tìm chữ số a để số 25a chia hết cho cả 3 và 5.
  ```
  Số chia hết cho 5 nên chữ số tận cùng là 0 hoặc 5, ta được 250 hoặc 255.
  Với 250: tổng các chữ số là 2 + 5 + 0 = 7, không chia hết cho 3.
  Với 255: tổng các chữ số là 2 + 5 + 5 = 12, chia hết cho 3.
  Vậy a = 5.
  ```
- **Lỗi 1:** dùng chữ số **tận cùng** để xét chia hết cho 3 hoặc 9.
- **Lỗi 2:** tìm được một đáp án rồi dừng, bỏ sót nghiệm còn lại.

---

# LỚP 7

> Lớp 7 mới là nơi **quy tắc chuyển vế** được gọi tên chính thức, và cũng là nơi bắt đầu
> chứng minh hình có căn cứ. **Chưa có:** hằng đẳng thức, phân tích nhân tử, định lí Pythagore, tứ giác đặc biệt.

## D7.1. Tỉ lệ thức và dãy tỉ số bằng nhau
- **Nhận dạng:** cho x/a = y/b kèm x + y (hoặc x − y); bài chia số phần thưởng, chia lãi, chia cây trồng theo tỉ lệ.
- **Các bước:** (1) Đặt các đại lượng thành dãy tỉ số bằng nhau. (2) Áp tính chất dãy tỉ số. (3) Tìm giá trị chung k. (4) Nhân ngược ra từng đại lượng, đối chiếu điều kiện.
- **Công thức nhanh:** a/b = c/d ⇔ ad = bc; x/a = y/b = (x + y)/(a + b) = (x − y)/(a − b).
- **Ví dụ.** Tìm hai số x, y biết x/3 = y/5 và x + y = 40.
  ```
  Áp dụng tính chất dãy tỉ số bằng nhau, ta có:
    x/3 = y/5 = (x + y)/(3 + 5) = 40/8 = 5
  Suy ra: x = 3 · 5 = 15;  y = 5 · 5 = 25.
  Vậy x = 15; y = 25.   (Thử lại: 15 + 25 = 40 và 15/3 = 25/5 = 5 ✔)
  ```
- **Lỗi 1:** cộng mẫu nhưng quên cộng tử (viết (x + y)/3).
- **Lỗi 2:** với đề cho x − y, vẫn dùng (a + b) ở mẫu.

## D7.2. Đại lượng tỉ lệ thuận – tỉ lệ nghịch
- **Nhận dạng:** **thuận** khi tăng cùng tăng (số mét vải ↔ số tiền); **nghịch** khi cái này tăng cái kia giảm với cùng khối lượng công việc (số công nhân ↔ số ngày, vận tốc ↔ thời gian).
- **Các bước:** (1) Xác định thuận hay nghịch bằng câu hỏi "tích hay thương của chúng không đổi?". (2) Thuận: y = kx (thương không đổi). Nghịch: xy = a (tích không đổi). (3) Tìm hằng số rồi thay số.
- **Ví dụ.** 12 công nhân làm xong một công việc trong 6 ngày. Hỏi 9 công nhân (năng suất như nhau) làm xong công việc đó trong bao nhiêu ngày?
  ```
  Số công nhân và số ngày là hai đại lượng tỉ lệ nghịch nên tích của chúng không đổi:
    12 · 6 = 9 · x  ⇒  x = 72 : 9 = 8
  Vậy 9 công nhân làm xong công việc trong 8 ngày.
  ```
- **Lỗi 1:** dùng quy tắc tam suất thuận cho bài nghịch (ra 4,5 ngày — ít người mà nhanh hơn, vô lí). *Mẹo:* thử nghiệm bằng lẽ thường trước khi tin đáp số.
- **Lỗi 2:** với chuyển động, quên rằng cùng quãng đường thì v₁ : v₂ = a : b ⇒ t₁ : t₂ = b : a.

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

# LỚP 8

## D8.1. Hằng đẳng thức đáng nhớ
- **Nhận dạng:** khai triển biểu thức bình phương/lập phương; tính nhanh 99², 101 · 99; rút gọn biểu thức.
- **Các bước:** (1) Nhận ra dạng A và B. (2) Viết công thức trước, thay sau. (3) Tính nhanh: đưa về số tròn ± số nhỏ.
- **Công thức nhanh:** (A ± B)² = A² ± 2AB + B² · A² − B² = (A − B)(A + B) · (A ± B)³ = A³ ± 3A²B + 3AB² ± B³ · A³ ± B³ = (A ± B)(A² ∓ AB + B²).
- **Ví dụ.** a) Khai triển (2x + 3)². b) Tính nhanh 99².
  ```
  a) (2x + 3)² = (2x)² + 2 · 2x · 3 + 3² = 4x² + 12x + 9
  b) 99² = (100 − 1)² = 100² − 2 · 100 · 1 + 1² = 10 000 − 200 + 1 = 9 801
  ```
- **Lỗi 1:** quên hạng tử giữa: (2x + 3)² = 4x² + 9.
- **Lỗi 2:** bình phương hệ số sai: viết (2x)² = 2x².

## D8.2. Phân tích đa thức thành nhân tử
- **Nhận dạng:** "phân tích thành nhân tử", "giải phương trình tích", "rút gọn phân thức".
- **Các bước:** (1) Đặt nhân tử chung trước tiên. (2) Nhận dạng hằng đẳng thức. (3) Nhóm hạng tử để lộ nhân tử chung hoặc hằng đẳng thức. (4) Phân tích **tiếp** cho tới khi không tách được nữa.
- **Ví dụ.** Phân tích thành nhân tử: a) x³ − 4x; b) x² − 6x + 9 − y².
  ```
  a) x³ − 4x = x(x² − 4) = x(x − 2)(x + 2)
  b) x² − 6x + 9 − y² = (x − 3)² − y² = (x − 3 − y)(x − 3 + y)
  ```
- **Lỗi 1:** dừng ở x(x² − 4), không phân tích tiếp hiệu hai bình phương.
- **Lỗi 2:** nhóm sai dấu: viết x² − 6x + 9 − y² = (x² − 6x) + (9 − y²) rồi bế tắc — cần nhóm ba hạng tử đầu.

## D8.3. Phương trình bậc nhất một ẩn
- **Nhận dạng:** phương trình đưa được về dạng ax + b = 0 sau khi bỏ ngoặc / quy đồng.
- **Các bước:** (1) Quy đồng, khử mẫu (nhân hai vế với BCNN các mẫu). (2) Bỏ ngoặc. (3) Chuyển vế, thu gọn. (4) Chia cho hệ số của x. (5) Kết luận tập nghiệm.
- **Ví dụ.** Giải phương trình: 3(x − 2) + 5 = 2x + 7.
  ```
  3(x − 2) + 5 = 2x + 7
  ⇔ 3x − 6 + 5 = 2x + 7
  ⇔ 3x − 1 = 2x + 7
  ⇔ 3x − 2x = 7 + 1
  ⇔ x = 8
  Vậy tập nghiệm của phương trình là S = {8}.   (Thử lại: 3 · 6 + 5 = 23 = 2 · 8 + 7 ✔)
  ```
- **Lỗi 1:** khử mẫu mà quên nhân cho hạng tử **không có mẫu**.
- **Lỗi 2:** nhân số âm vào ngoặc mà chỉ đổi dấu hạng tử đầu.

## D8.4. Giải bài toán bằng cách lập phương trình
- **Nhận dạng:** bài toán lời văn ở lớp 8–9 (chuyển động, năng suất, hình học, số học, phần trăm).
- **Các bước (5 bước bắt buộc):** (1) Gọi ẩn + **điều kiện + đơn vị**. (2) Biểu diễn các đại lượng còn lại qua ẩn (lập bảng nếu bài chuyển động/năng suất). (3) Lập phương trình từ dữ kiện còn lại. (4) Giải. (5) **Đối chiếu điều kiện** rồi kết luận. Thiếu bước là mất điểm.
- **Ví dụ.** Một mảnh vườn hình chữ nhật có chu vi 60 m, chiều dài hơn chiều rộng 6 m. Tính diện tích mảnh vườn.
  ```
  Gọi chiều rộng mảnh vườn là x (m, x > 0).
  Chiều dài mảnh vườn là x + 6 (m).
  Nửa chu vi mảnh vườn là 60 : 2 = 30 (m), nên ta có phương trình:
    x + (x + 6) = 30
  ⇔ 2x = 24 ⇔ x = 12
  x = 12 thoả mãn điều kiện.
  Chiều rộng là 12 m, chiều dài là 12 + 6 = 18 (m).
  Diện tích mảnh vườn là: 12 · 18 = 216 (m²).
  Vậy diện tích mảnh vườn là 216 m².
  ```
- **Lỗi 1:** dùng thẳng **chu vi** làm tổng hai cạnh (quên chia đôi).
- **Lỗi 2:** giải ra x rồi dừng, quên trả lời đúng câu hỏi (diện tích) và quên đối chiếu điều kiện.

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

# LỚP 9

## D9.1. Hệ hai phương trình bậc nhất hai ẩn
- **Nhận dạng:** hai điều kiện ràng buộc hai đại lượng chưa biết.
- **Các bước:** (1) Chọn phương pháp: **cộng đại số** khi hệ số của một ẩn đối nhau/bằng nhau; **thế** khi một ẩn có hệ số 1. (2) Ghi rõ phép biến đổi ("Cộng từng vế của (1) và (2)"). (3) Tìm một ẩn rồi thay ngược. (4) Kết luận nghiệm dạng cặp (x; y).
- **Ví dụ.** Giải hệ: 2x + y = 11 (1); x − y = 1 (2).
  ```
  Cộng từng vế của (1) và (2), ta được:
    3x = 12 ⇒ x = 4
  Thay x = 4 vào (2): 4 − y = 1 ⇒ y = 3
  Vậy hệ phương trình có nghiệm duy nhất (x; y) = (4; 3).
  (Thử lại: 2 · 4 + 3 = 11 ✔;  4 − 3 = 1 ✔)
  ```
- **Lỗi 1:** cộng vế trái nhưng quên cộng vế phải.
- **Lỗi 2:** tìm được x rồi kết luận luôn, quên tìm y hoặc viết nghiệm không theo cặp có thứ tự.

## D9.2. Căn bậc hai – rút gọn biểu thức chứa căn
- **Nhận dạng:** biểu thức có √, yêu cầu "rút gọn", "tính giá trị", "trục căn thức ở mẫu".
- **Các bước:** (1) Nêu điều kiện xác định (biểu thức dưới căn ≥ 0, mẫu ≠ 0). (2) Đưa thừa số chính phương ra ngoài dấu căn. (3) Cộng trừ các căn **đồng dạng**. (4) Trục căn thức bằng biểu thức liên hợp nếu cần.
- **Công thức nhanh:** √(a²b) = |a|√b · √a · √b = √(ab) · 1/√a = √a/a · 1/(√a − √b) = (√a + √b)/(a − b).
- **Ví dụ.** Rút gọn: √48 − √27 + √12.
  ```
  √48 − √27 + √12 = √(16 · 3) − √(9 · 3) + √(4 · 3)
                  = 4√3 − 3√3 + 2√3
                  = 3√3
  Vậy giá trị của biểu thức là 3√3.
  ```
- **Lỗi 1:** viết √a + √b = √(a + b).
- **Lỗi 2:** đưa ra ngoài căn mà quên dấu giá trị tuyệt đối khi biểu thức có thể âm: √(x²) = |x|, không phải x.

## D9.3. Phương trình bậc hai một ẩn và định lí Viète
- **Nhận dạng:** phương trình dạng ax² + bx + c = 0 (a ≠ 0); hoặc đề hỏi về **tổng/tích nghiệm** mà không cần giải.
- **Các bước:** (1) Xác định a, b, c. (2) Tính Δ = b² − 4ac và **kết luận dấu của Δ** thành một dòng riêng. (3) Thay công thức nghiệm. (4) Kết luận tập nghiệm. Bài chứa tham số: điều kiện có hai nghiệm là Δ > 0 (hoặc Δ ≥ 0), rồi dùng Viète.
- **Công thức nhanh:** x₁,₂ = (−b ± √Δ)/(2a) · S = x₁ + x₂ = −b/a · P = x₁x₂ = c/a · x₁² + x₂² = S² − 2P.
- **Ví dụ.** a) Giải x² − 5x + 6 = 0. b) Cho x² − 6x + m = 0. Tìm m để phương trình có hai nghiệm x₁, x₂ thoả mãn x₁² + x₂² = 20.
  ```
  a) a = 1; b = −5; c = 6
     Δ = (−5)² − 4 · 1 · 6 = 25 − 24 = 1 > 0
     Phương trình có hai nghiệm phân biệt:
       x₁ = (5 + 1) : 2 = 3;  x₂ = (5 − 1) : 2 = 2
     Vậy S = {2; 3}.   (Viète kiểm: 2 + 3 = 5 = −b/a ✔;  2 · 3 = 6 = c/a ✔)

  b) Theo Viète: x₁ + x₂ = 6;  x₁x₂ = m.
     x₁² + x₂² = (x₁ + x₂)² − 2x₁x₂ = 36 − 2m
     36 − 2m = 20 ⇒ m = 8
     Kiểm điều kiện: Δ′ = 9 − m = 9 − 8 = 1 > 0, phương trình có hai nghiệm phân biệt.
     Vậy m = 8.
  ```
- **Lỗi 1:** dùng Viète mà **quên kiểm điều kiện Δ ≥ 0**, nhận cả giá trị m làm phương trình vô nghiệm.
- **Lỗi 2:** nhớ nhầm x₁² + x₂² = S² + 2P (đúng là S² − 2P).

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

## Ghi chú khi dùng bảng này

1. Một chuyên đề = 3–6 dạng liền mạch, thường lấy trọn một nhóm (VD "Chuyển động đều lớp 5" = D5.4 + D5.5 + D5.6 tách nhỏ ra thành 4–5 dạng con).
2. Không bê nguyên văn ví dụ ở đây vào giáo án — đổi bối cảnh (tên học sinh, địa danh, đồ vật) và **đổi số**, rồi kiểm lại bằng máy.
3. Ví dụ mẫu trong giáo án nên **dễ hơn** bài Cấp 2, vì học sinh chép theo lần đầu. Bài khó để dành cho Cấp 3.
4. Mục "lỗi thường gặp" ở đây mới là *học sinh làm gì*. Khi viết vào giáo án phải đủ bộ ba **làm gì – vì sao – xử lý/mẹo** (xem `khung-giao-an.md`).
