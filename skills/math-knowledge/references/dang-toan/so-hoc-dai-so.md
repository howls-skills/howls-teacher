# Dạng toán Số học – Đại số (lớp 2 → lớp 11)

**Dùng khi nào:** mở file này khi cần viết PHẦN I của giáo án cho chuyên đề về số, phép tính, toán lời văn,
biểu thức – phương trình – bất phương trình, dãy số, mũ – lôgarit. Hình học ở `hinh-hoc.md`;
đạo hàm – tích phân ở `giai-tich.md`; thống kê – xác suất ở `thong-ke-xac-suat.md`. Tra nhanh mã dạng ở `INDEX.md`.

Mỗi dạng là một bộ khung sẵn: **tên chuẩn → nhận dạng → các bước → công thức nhanh → ví dụ có lời giải đúng văn phong → 2 lỗi thường gặp.**

Quy ước: mọi số trong ví dụ đã được kiểm bằng máy. Khi soạn bài mới, **đổi số phải kiểm lại**
(`math_verify.py`) trước khi ghi vào JSON. Không dùng kiến thức vượt lớp — đối chiếu
`math-worksheet/references/chuong-trinh.md`.
Văn phong: tiểu học = *lời giải + phép tính (đơn vị) + Đáp số*, không đặt ẩn.
THCS = được đặt ẩn / lập luận có căn cứ. THPT = viết tập nghiệm bằng kí hiệu tập hợp, nêu đủ điều kiện.

---

# TIỂU HỌC – LỚP 2 – 3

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

---

# TIỂU HỌC – LỚP 4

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

# TIỂU HỌC – LỚP 5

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

---

# THCS – LỚP 6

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

# THCS – LỚP 7

> Lớp 7 mới là nơi **quy tắc chuyển vế** được gọi tên chính thức. **Chưa có:** hằng đẳng thức, phân tích nhân tử.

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

---

# THCS – LỚP 8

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

---

# THCS – LỚP 9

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

---

# THPT – LỚP 10 (Đại số)

> Từ lớp 10, học sinh phải **viết tập nghiệm bằng kí hiệu tập hợp / khoảng** và luôn nêu **điều kiện xác định** trước khi biến đổi.

## A10.1. Mệnh đề và tập hợp
- **Nhận dạng:** đề có "mệnh đề đúng hay sai", "phủ định mệnh đề", kí hiệu ∀ / ∃; hoặc yêu cầu tìm A ∩ B, A ∪ B, A \ B, phần bù trên các khoảng, đoạn, nửa khoảng.
- **Các bước:** (1) Với mệnh đề: xác định lượng từ, xét tính đúng/sai, phủ định thì **đổi ∀ ↔ ∃ và phủ định kết luận**. (2) Với tập hợp: viết mỗi tập về dạng khoảng/đoạn. (3) Vẽ **trục số**, gạch bỏ phần không thuộc. (4) Đọc kết quả trên trục số, viết lại bằng kí hiệu khoảng.
- **Công thức nhanh:** Phủ định: ¬(∀x, P(x)) ⇔ ∃x, ¬P(x) · ¬(∃x, P(x)) ⇔ ∀x, ¬P(x) · ¬(a = b) ⇔ a ≠ b · ¬(a ≥ b) ⇔ a < b. Tập hợp: A \ B = {x | x ∈ A và x ∉ B} · C_ℝA = ℝ \ A.
- **Ví dụ.** a) Phủ định mệnh đề P: "∀x ∈ ℝ, x² + 1 > 0" và xét tính đúng sai. b) Cho A = [−2; 3), B = (1; 5]. Tìm A ∩ B, A ∪ B, A \ B, C_ℝA.
  ```
  a) P: "∀x ∈ ℝ, x² + 1 > 0". Vì x² ≥ 0 nên x² + 1 ≥ 1 > 0 với mọi x ⇒ P đúng.
     Phủ định:  P̄ : "∃x ∈ ℝ, x² + 1 ≤ 0"  ⇒ P̄ sai.

  b) Biểu diễn A = [−2; 3) và B = (1; 5] trên cùng một trục số:
       A ∩ B = (1; 3)          (phần chung của hai tập)
       A ∪ B = [−2; 5]         (gộp hai tập, chúng có phần chung nên nối liền)
       A \ B = [−2; 1]         (bỏ đi phần thuộc B; x = 1 ∉ B nên GIỮ lại 1)
       C_ℝA = (−∞; −2) ∪ [3; +∞)
     Vậy A ∩ B = (1; 3); A ∪ B = [−2; 5]; A \ B = [−2; 1]; C_ℝA = (−∞; −2) ∪ [3; +∞).
  ```
- **Lỗi 1:** phủ định "∀x, x² + 1 > 0" thành "∀x, x² + 1 ≤ 0" — quên đổi lượng từ ∀ thành ∃.
- **Lỗi 2:** nhầm đầu mút đóng/mở khi lấy hiệu: viết A \ B = [−2; 1) trong khi 1 ∉ B nên 1 vẫn thuộc A \ B.

## A10.2. Dấu của tam thức bậc hai – Bất phương trình bậc hai một ẩn
- **Nhận dạng:** "xét dấu f(x) = ax² + bx + c", "giải bất phương trình bậc hai", hoặc "tìm m để f(x) > 0 với mọi x".
- **Các bước:** (1) Tính Δ (hoặc Δ′) và tìm nghiệm của tam thức. (2) Lập **bảng xét dấu**: ngoài hai nghiệm cùng dấu với a, trong hai nghiệm trái dấu với a. (3) Đọc nghiệm bất phương trình theo dấu đề hỏi, chú ý dấu = ứng với đầu mút đóng. (4) Bài có tham số: dùng điều kiện a > 0 và Δ < 0 (luôn dương) hoặc a < 0 và Δ < 0 (luôn âm).
- **Công thức nhanh:** f(x) = ax² + bx + c (a ≠ 0). Δ < 0 ⇒ f(x) cùng dấu a với mọi x · Δ = 0 ⇒ f(x) cùng dấu a với mọi x ≠ −b/(2a) · Δ > 0 ⇒ "trong trái, ngoài cùng" (dấu so với a). f(x) > 0 ∀x ⇔ {a > 0; Δ < 0}.
- **Ví dụ.** a) Giải bất phương trình x² − 5x + 6 > 0. b) Tìm m để x² − 2mx + m + 2 > 0 với mọi x ∈ ℝ.
  ```
  a) Xét f(x) = x² − 5x + 6, có a = 1 > 0.
     Δ = (−5)² − 4 · 1 · 6 = 25 − 24 = 1 > 0 ⇒ f(x) có hai nghiệm x₁ = 2; x₂ = 3.
     Bảng xét dấu:
       x      −∞        2        3       +∞
       f(x)        +    0   −    0   +
     Do a = 1 > 0: f(x) > 0 khi x nằm NGOÀI khoảng hai nghiệm.
     Vậy tập nghiệm S = (−∞; 2) ∪ (3; +∞).
     (Kèm theo: x² − 5x + 6 ≤ 0 ⇔ x ∈ [2; 3].)

  b) f(x) = x² − 2mx + m + 2 có a = 1 > 0 (luôn thoả).
     f(x) > 0 ∀x ∈ ℝ ⇔ Δ′ < 0
     Δ′ = m² − (m + 2) = m² − m − 2
     m² − m − 2 < 0 ⇔ (m + 1)(m − 2) < 0 ⇔ −1 < m < 2
     Vậy m ∈ (−1; 2).
  ```
- **Lỗi 1:** quên xét dấu của a, cứ mặc định "trong khoảng hai nghiệm thì âm" kể cả khi a < 0.
- **Lỗi 2:** với bài tham số, chỉ viết Δ < 0 mà **quên điều kiện a > 0** (hoặc quên xét riêng trường hợp a = 0).

## A10.3. Phương trình chứa ẩn dưới dấu căn
- **Nhận dạng:** có √(biểu thức chứa x) trong phương trình.
- **Các bước:** (1) Đặt **điều kiện xác định**: biểu thức dưới căn ≥ 0. (2) Với dạng √A = B, thêm điều kiện **B ≥ 0** rồi bình phương hai vế: A = B². (3) Giải phương trình hệ quả. (4) **Thử lại / đối chiếu điều kiện**, loại nghiệm ngoại lai, kết luận.
- **Công thức nhanh:** √A = B ⇔ {B ≥ 0; A = B²} · √A = √B ⇔ {A ≥ 0; A = B} · Với √A ± √B = c: chuyển một căn sang vế kia rồi bình phương lần lượt.
- **Ví dụ.** a) Giải √(2x + 3) = x. b) Giải √(x + 4) − √(x − 1) = 1.
  ```
  a) √(2x + 3) = x  ⇔  { x ≥ 0
                       { 2x + 3 = x²
     x² − 2x − 3 = 0 ⇔ (x − 3)(x + 1) = 0 ⇔ x = 3 hoặc x = −1
     Đối chiếu x ≥ 0: nhận x = 3, loại x = −1.
     Thử lại: √(2 · 3 + 3) = √9 = 3 = x ✔
     Vậy S = {3}.

  b) Điều kiện: x + 4 ≥ 0 và x − 1 ≥ 0 ⇔ x ≥ 1.
     √(x + 4) = 1 + √(x − 1)
     Bình phương hai vế (hai vế đều không âm):
       x + 4 = 1 + 2√(x − 1) + (x − 1)
       4 = 2√(x − 1)  ⇔  √(x − 1) = 2  ⇔  x − 1 = 4  ⇔  x = 5
     Đối chiếu x ≥ 1: nhận. Thử lại: √9 − √4 = 3 − 2 = 1 ✔
     Vậy S = {5}.
  ```
- **Lỗi 1:** bình phương ngay mà quên điều kiện vế phải không âm ⇒ nhận cả nghiệm ngoại lai x = −1.
- **Lỗi 2:** bình phương sai: viết (1 + √(x − 1))² = 1 + (x − 1), quên số hạng 2√(x − 1).

## A10.4. Phương trình – bất phương trình chứa ẩn ở mẫu
- **Nhận dạng:** ẩn x xuất hiện ở mẫu của một phân thức.
- **Các bước:** (1) Đặt **điều kiện xác định**: mọi mẫu ≠ 0. (2) Với phương trình: quy đồng, khử mẫu, giải rồi **đối chiếu điều kiện**. (3) Với bất phương trình: **KHÔNG nhân chéo**; chuyển hết về một vế thành dạng P(x)/Q(x) ≥ 0 (hoặc ≤, <, >). (4) Lập bảng xét dấu tử và mẫu, đọc nghiệm; đầu mút làm mẫu bằng 0 luôn là **mở**.
- **Công thức nhanh:** P/Q > 0 ⇔ P và Q cùng dấu · P/Q ≥ 0 ⇔ {P · Q ≥ 0; Q ≠ 0} · Nghiệm của tử làm dấu đổi và **được lấy** khi có dấu =; nghiệm của mẫu làm dấu đổi nhưng **luôn bị loại**.
- **Ví dụ.** a) Giải phương trình (x² − 3x)/(x − 3) = 0. b) Giải bất phương trình (2x − 1)/(x + 3) ≤ 1.
  ```
  a) Điều kiện: x − 3 ≠ 0 ⇔ x ≠ 3.
     (x² − 3x)/(x − 3) = 0 ⇒ x² − 3x = 0 ⇔ x(x − 3) = 0 ⇔ x = 0 hoặc x = 3
     Đối chiếu điều kiện: loại x = 3.
     Vậy S = {0}.

  b) Điều kiện: x ≠ −3.
     (2x − 1)/(x + 3) ≤ 1 ⇔ (2x − 1)/(x + 3) − 1 ≤ 0
                          ⇔ (2x − 1 − x − 3)/(x + 3) ≤ 0
                          ⇔ (x − 4)/(x + 3) ≤ 0
     Bảng xét dấu:
       x         −∞      −3        4       +∞
       x − 4          −    │   −   0   +
       x + 3          −    0   +       +
       thương         +    ‖   −   0   +
     Thương ≤ 0 ⇔ −3 < x ≤ 4 (x = −3 bị loại vì mẫu bằng 0; x = 4 được lấy).
     Vậy S = (−3; 4].
  ```
- **Lỗi 1:** nhân chéo bất phương trình ((2x − 1) ≤ (x + 3)) mà không biết dấu của x + 3 ⇒ mất một nửa nghiệm.
- **Lỗi 2:** giải phương trình xong quên đối chiếu điều kiện, nhận cả x = 3 làm mẫu bằng 0.

---

# THPT – LỚP 11 (Lượng giác, dãy số, mũ – lôgarit)

> Quy tắc đếm, hoán vị – chỉnh hợp – tổ hợp nằm ở `thong-ke-xac-suat.md` (T10.4, T10.5); ở đây chỉ có **nhị thức Newton**.

## A11.1. Hàm số lượng giác – tập xác định, chu kì, giá trị lớn nhất – nhỏ nhất
- **Nhận dạng:** cho y = a·sin(ux + v) + b (hoặc cos, tan, cot) và hỏi tập xác định, chu kì, tính chẵn lẻ, GTLN – GTNN.
- **Các bước:** (1) Tập xác định: sin, cos xác định trên ℝ; tan cần cos ≠ 0, cot cần sin ≠ 0. (2) Chu kì: chia 2π (hoặc π với tan, cot) cho |hệ số của x|. (3) GTLN – GTNN: dùng −1 ≤ sin ≤ 1 rồi nhân |a| và cộng b, **đổi chiều nếu a < 0**. (4) Chỉ ra giá trị x đạt được để kết luận là GTLN/GTNN thật.
- **Công thức nhanh:** −1 ≤ sin t ≤ 1; −1 ≤ cos t ≤ 1 · y = a·sin(ux + v) + b có max = |a| + b, min = −|a| + b, chu kì T = 2π/|u| · y = tan(ux + v) xác định khi ux + v ≠ π/2 + kπ, chu kì T = π/|u|.
- **Ví dụ.** a) Tìm chu kì, GTLN, GTNN của y = 2sin(x − π/3) + 1. b) Tìm tập xác định của y = tan 2x.
  ```
  a) Chu kì: T = 2π/|1| = 2π.
     Với mọi x:  −1 ≤ sin(x − π/3) ≤ 1
              ⇒  −2 ≤ 2sin(x − π/3) ≤ 2
              ⇒  −1 ≤ 2sin(x − π/3) + 1 ≤ 3
     • y = 3 khi sin(x − π/3) = 1 ⇔ x − π/3 = π/2 + k2π ⇔ x = 5π/6 + k2π.
     • y = −1 khi sin(x − π/3) = −1 ⇔ x = −π/6 + k2π.
     Vậy max y = 3; min y = −1; chu kì T = 2π.

  b) y = tan 2x xác định ⇔ cos 2x ≠ 0 ⇔ 2x ≠ π/2 + kπ ⇔ x ≠ π/4 + kπ/2  (k ∈ ℤ)
     Vậy D = ℝ \ {π/4 + kπ/2, k ∈ ℤ}.  Chu kì T = π/2.
  ```
- **Lỗi 1:** với y = −3sin x + 1 vẫn kết luận max = −3 + 1 = −2 — quên rằng a < 0 thì max ứng với sin x = −1.
- **Lỗi 2:** tính chu kì của y = sin 2x là 2π (đúng phải là 2π/2 = π).

## A11.2. Phương trình lượng giác cơ bản
- **Nhận dạng:** phương trình đưa được về sin u = m, cos u = m, tan u = m, cot u = m.
- **Các bước:** (1) Đưa về **một hàm lượng giác của một cung**. (2) Kiểm tra điều kiện có nghiệm: |m| ≤ 1 với sin, cos. (3) Viết cung đặc biệt α sao cho sin α = m (hoặc cos α = m). (4) Áp công thức nghiệm tổng quát, **luôn kèm k ∈ ℤ**. (5) Nếu đề giới hạn x trên một khoảng thì cho k chạy để chọn nghiệm.
- **Công thức nhanh:** sin u = sin α ⇔ u = α + k2π hoặc u = π − α + k2π · cos u = cos α ⇔ u = ±α + k2π · tan u = tan α ⇔ u = α + kπ · cot u = cot α ⇔ u = α + kπ. (k ∈ ℤ)
- **Ví dụ.** a) Giải sin x = 1/2. b) Giải 2cos(2x − π/3) = 1.
  ```
  a) sin x = 1/2 = sin(π/6)
     ⇔ x = π/6 + k2π  hoặc  x = π − π/6 + k2π = 5π/6 + k2π   (k ∈ ℤ)
     Vậy S = {π/6 + k2π; 5π/6 + k2π, k ∈ ℤ}.

  b) 2cos(2x − π/3) = 1 ⇔ cos(2x − π/3) = 1/2 = cos(π/3)
     ⇔ 2x − π/3 = π/3 + k2π   hoặc   2x − π/3 = −π/3 + k2π
     ⇔ 2x = 2π/3 + k2π        hoặc   2x = k2π
     ⇔ x = π/3 + kπ           hoặc   x = kπ            (k ∈ ℤ)
     Thử lại x = π/3: 2cos(2π/3 − π/3) = 2cos(π/3) = 1 ✔
     Thử lại x = 0:   2cos(−π/3) = 1 ✔
     Vậy S = {π/3 + kπ; kπ, k ∈ ℤ}.
  ```
- **Lỗi 1:** viết nghiệm của sin x = 1/2 thành x = π/6 + k2π rồi dừng — mất **họ nghiệm thứ hai** x = 5π/6 + k2π.
- **Lỗi 2:** quên chia hệ số của x: từ 2x = 2π/3 + k2π suy ra x = π/3 + k2π (đúng phải là x = π/3 + kπ).

## A11.3. Cấp số cộng
- **Nhận dạng:** dãy số mà **hiệu hai số hạng liên tiếp không đổi**; đề cho vài số hạng rời rạc và hỏi u₁, d, uₙ hoặc tổng.
- **Các bước:** (1) Viết mọi dữ kiện theo u₁ và d bằng công thức uₙ = u₁ + (n − 1)d. (2) Lập hệ phương trình, giải ra u₁ và d. (3) Thay vào công thức cần tính. (4) Với tổng, chọn công thức phù hợp dữ kiện (biết uₙ thì dùng dạng có uₙ).
- **Công thức nhanh:** uₙ₊₁ = uₙ + d · uₙ = u₁ + (n − 1)d · Sₙ = n(u₁ + uₙ)/2 = n[2u₁ + (n − 1)d]/2 · Ba số liên tiếp: 2uₖ = uₖ₋₁ + uₖ₊₁.
- **Ví dụ.** Cho cấp số cộng (uₙ) có u₃ = 11 và u₇ = 27. Tìm u₁, d, u₁₀ và tính tổng 15 số hạng đầu.
  ```
  Ta có u₃ = u₁ + 2d = 11  và  u₇ = u₁ + 6d = 27.
  Trừ vế theo vế:  4d = 27 − 11 = 16  ⇒  d = 4
  Thay vào:  u₁ = 11 − 2 · 4 = 3
  Số hạng thứ mười:  u₁₀ = u₁ + 9d = 3 + 9 · 4 = 39
  Tổng 15 số hạng đầu:
    S₁₅ = 15[2 · 3 + (15 − 1) · 4] : 2 = 15(6 + 56) : 2 = 15 · 62 : 2 = 465
  Vậy u₁ = 3; d = 4; u₁₀ = 39; S₁₅ = 465.
  ```
- **Lỗi 1:** dùng uₙ = u₁ + nd (đúng phải là u₁ + (n − 1)d) ⇒ lệch đúng một công sai.
- **Lỗi 2:** thay nhầm n trong Sₙ: lấy n là chỉ số số hạng cuối trong đề chứ không phải **số lượng** số hạng được cộng.

## A11.4. Cấp số nhân
- **Nhận dạng:** dãy số mà **thương hai số hạng liên tiếp không đổi** ("mỗi năm tăng gấp…", "mỗi giờ số vi khuẩn nhân đôi", lãi kép).
- **Các bước:** (1) Xác định u₁ và công bội q (q ≠ 0). (2) Viết dữ kiện theo u₁, q; chia vế theo vế hai đẳng thức để **khử u₁** và tìm q. (3) Thay vào công thức cần tính. (4) Tổng cấp số nhân lùi vô hạn chỉ dùng khi |q| < 1.
- **Công thức nhanh:** uₙ₊₁ = uₙ · q · uₙ = u₁ · qⁿ⁻¹ · Sₙ = u₁(1 − qⁿ)/(1 − q) với q ≠ 1 · S = u₁/(1 − q) khi |q| < 1 · Ba số liên tiếp: uₖ² = uₖ₋₁ · uₖ₊₁.
- **Ví dụ.** a) Cho cấp số nhân có u₁ = 3, q = 2. Tính u₆ và S₆. b) Tính tổng S = 1 + 1/3 + 1/9 + 1/27 + …
  ```
  a) u₆ = u₁ · q⁵ = 3 · 2⁵ = 3 · 32 = 96
     S₆ = u₁(1 − q⁶)/(1 − q) = 3(1 − 64)/(1 − 2) = 3 · (−63)/(−1) = 189
     Vậy u₆ = 96; S₆ = 189.

  b) Đây là cấp số nhân lùi vô hạn với u₁ = 1, q = 1/3; |q| = 1/3 < 1 nên tổng tồn tại.
     S = u₁/(1 − q) = 1/(1 − 1/3) = 1/(2/3) = 3/2
     Vậy S = 3/2.
  ```
- **Lỗi 1:** dùng uₙ = u₁ · qⁿ (đúng là qⁿ⁻¹) ⇒ kết quả gấp thêm q lần.
- **Lỗi 2:** áp công thức tổng lùi vô hạn khi |q| ≥ 1 (tổng khi đó không tồn tại).

## A11.5. Lũy thừa – lôgarit: tính giá trị và rút gọn
- **Nhận dạng:** biểu thức chứa logₐb, ln, log; hoặc "cho log₂3 = a, tính … theo a".
- **Các bước:** (1) Nêu điều kiện: cơ số a > 0, a ≠ 1; biểu thức lấy lôgarit > 0. (2) Đưa mọi số về **lũy thừa cùng cơ số** rồi dùng logₐ(aⁿ) = n. (3) Với bài "theo a": phân tích số thành tích các thừa số nguyên tố rồi tách lôgarit. (4) Rút gọn, kết luận.
- **Công thức nhanh:** logₐ(xy) = logₐx + logₐy · logₐ(x/y) = logₐx − logₐy · logₐ(xⁿ) = n·logₐx · log_(aⁿ)x = (1/n)logₐx · logₐb = log_c b / log_c a · logₐ1 = 0 · logₐa = 1 · a^(logₐx) = x.
- **Ví dụ.** a) Tính A = log₂8 + log₃(1/9) + log₅1. b) Cho log₂3 = a. Tính log₂72 theo a.
  ```
  a) log₂8 = log₂(2³) = 3
     log₃(1/9) = log₃(3⁻²) = −2
     log₅1 = 0
     A = 3 + (−2) + 0 = 1
     Vậy A = 1.

  b) Phân tích 72 = 8 · 9 = 2³ · 3²
     log₂72 = log₂(2³ · 3²) = log₂(2³) + log₂(3²) = 3 + 2·log₂3 = 3 + 2a
     Vậy log₂72 = 3 + 2a.
  ```
- **Lỗi 1:** viết logₐ(x + y) = logₐx + logₐy (công thức chỉ đúng cho **tích**, không đúng cho tổng).
- **Lỗi 2:** log₃(1/9) = 2 vì "bỏ qua dấu âm của số mũ" (đúng là 1/9 = 3⁻² ⇒ bằng −2).

## A11.6. Phương trình mũ và phương trình lôgarit
- **Nhận dạng:** ẩn nằm ở **số mũ** (2^x, 3^(2x−1)…) hoặc nằm trong dấu lôgarit.
- **Các bước:** (1) Với phương trình lôgarit: đặt **điều kiện** cho mọi biểu thức lấy lôgarit dương. (2) Đưa hai vế về **cùng cơ số** rồi so sánh số mũ (mũ) hoặc so sánh biểu thức trong log (lôgarit). (3) Nếu xuất hiện a^x và a^(2x): **đặt ẩn phụ** t = a^x với điều kiện t > 0. (4) Giải, đối chiếu điều kiện, kết luận.
- **Công thức nhanh:** a^u = a^v ⇔ u = v (0 < a ≠ 1) · a^u = b ⇔ u = logₐb (b > 0) · logₐu = logₐv ⇔ {u > 0; u = v} · logₐu = b ⇔ u = a^b · Ẩn phụ: đặt t = a^x > 0.
- **Ví dụ.** a) Giải 2^(x² − x) = 4. b) Giải log₂(x − 1) + log₂(x + 1) = 3. c) Giải 4^x − 5·2^x + 4 = 0.
  ```
  a) 2^(x² − x) = 4 = 2²  ⇔  x² − x = 2  ⇔  x² − x − 2 = 0
     ⇔ (x − 2)(x + 1) = 0 ⇔ x = 2 hoặc x = −1.
     Vậy S = {−1; 2}.

  b) Điều kiện: x − 1 > 0 và x + 1 > 0 ⇔ x > 1.
     log₂(x − 1) + log₂(x + 1) = log₂[(x − 1)(x + 1)] = log₂(x² − 1)
     log₂(x² − 1) = 3 ⇔ x² − 1 = 2³ = 8 ⇔ x² = 9 ⇔ x = 3 hoặc x = −3
     Đối chiếu x > 1: nhận x = 3, loại x = −3.
     Thử lại: log₂2 + log₂4 = 1 + 2 = 3 ✔
     Vậy S = {3}.

  c) 4^x = (2²)^x = (2^x)². Đặt t = 2^x, điều kiện t > 0.
     t² − 5t + 4 = 0 ⇔ (t − 1)(t − 4) = 0 ⇔ t = 1 hoặc t = 4 (cả hai đều > 0)
     • t = 1: 2^x = 1 = 2⁰ ⇒ x = 0
     • t = 4: 2^x = 4 = 2² ⇒ x = 2
     Vậy S = {0; 2}.
  ```
- **Lỗi 1:** giải phương trình lôgarit mà bỏ điều kiện, nhận cả x = −3 làm log₂(−4) vô nghĩa.
- **Lỗi 2:** đặt ẩn phụ t = 2^x nhưng **quên điều kiện t > 0**, giữ lại nghiệm t âm rồi kết luận sai.

## A11.7. Bất phương trình mũ và bất phương trình lôgarit
- **Nhận dạng:** như A11.6 nhưng dấu là <, >, ≤, ≥.
- **Các bước:** (1) Đặt điều kiện xác định (với lôgarit). (2) Đưa hai vế về cùng cơ số a. (3) **So sánh cơ số với 1**: nếu a > 1 thì **giữ chiều** bất đẳng thức; nếu 0 < a < 1 thì **đổi chiều**. (4) Giao nghiệm với điều kiện xác định rồi kết luận bằng kí hiệu khoảng.
- **Công thức nhanh:** a > 1: a^u > a^v ⇔ u > v; logₐu > logₐv ⇔ u > v > 0. 0 < a < 1: a^u > a^v ⇔ u < v; logₐu > logₐv ⇔ 0 < u < v. Ẩn phụ t = a^x > 0.
- **Ví dụ.** a) Giải (1/2)^x > 8. b) Giải log_(0,5)(x − 2) ≥ −2. c) Giải 3^(2x) − 4·3^x + 3 < 0.
  ```
  a) (1/2)^x > 8 ⇔ 2^(−x) > 2³
     Cơ số 2 > 1 nên GIỮ chiều:  −x > 3 ⇔ x < −3.
     Vậy S = (−∞; −3).

  b) Điều kiện: x − 2 > 0 ⇔ x > 2.
     log_(0,5)(x − 2) ≥ −2 = log_(0,5)[(0,5)^(−2)] = log_(0,5)4
     Cơ số 0,5 < 1 nên ĐỔI chiều:  x − 2 ≤ 4 ⇔ x ≤ 6.
     Giao với điều kiện x > 2:  2 < x ≤ 6.
     Vậy S = (2; 6].

  c) Đặt t = 3^x, t > 0:  t² − 4t + 3 < 0 ⇔ (t − 1)(t − 3) < 0 ⇔ 1 < t < 3
     1 < 3^x < 3 ⇔ 3⁰ < 3^x < 3¹ ⇔ 0 < x < 1  (cơ số 3 > 1, giữ chiều)
     Vậy S = (0; 1).
  ```
- **Lỗi 1:** cơ số nhỏ hơn 1 mà vẫn giữ nguyên chiều bất đẳng thức ⇒ ra tập nghiệm ngược hoàn toàn.
- **Lỗi 2:** giải xong quên **giao với điều kiện xác định**, viết S = (−∞; 6] thay vì (2; 6].

## A11.8. Nhị thức Newton – khai triển và tìm hệ số
- **Nhận dạng:** "khai triển (a + b)ⁿ", "tìm hệ số của x^k", "tìm số hạng không chứa x", "tìm số hạng chứa x^k".
- **Các bước:** (1) Viết **số hạng tổng quát** Tₖ₊₁ = Cₙᵏ · a^(n−k) · b^k. (2) Rút gọn số hạng tổng quát về dạng (hệ số) · x^(mũ theo k). (3) Cho **số mũ của x bằng giá trị đề yêu cầu** (bằng 0 nếu tìm số hạng không chứa x), giải ra k. (4) Kiểm tra k nguyên, 0 ≤ k ≤ n, rồi thay k để tính hệ số.
- **Công thức nhanh:** (a + b)ⁿ = Σ_(k=0..n) Cₙᵏ a^(n−k) b^k · Tₖ₊₁ = Cₙᵏ a^(n−k) b^k · Khai triển có n + 1 số hạng · Cₙᵏ = Cₙ^(n−k) · Tổng các hệ số = giá trị khai triển tại x = 1.
- **Ví dụ.** a) Khai triển (x + 2)⁴. b) Tìm hệ số của x⁵ trong khai triển (2x − 1)⁸. c) Tìm số hạng không chứa x trong khai triển (x² + 2/x)⁶.
  ```
  a) (x + 2)⁴ = C₄⁰x⁴ + C₄¹x³·2 + C₄²x²·2² + C₄³x·2³ + C₄⁴·2⁴
              = x⁴ + 4·2x³ + 6·4x² + 4·8x + 16
              = x⁴ + 8x³ + 24x² + 32x + 16

  b) Số hạng tổng quát: Tₖ₊₁ = C₈ᵏ (2x)^(8−k) (−1)^k = C₈ᵏ · 2^(8−k) · (−1)^k · x^(8−k)
     Cần số mũ của x bằng 5:  8 − k = 5 ⇔ k = 3  (thoả 0 ≤ 3 ≤ 8)
     Hệ số = C₈³ · 2⁵ · (−1)³ = 56 · 32 · (−1) = −1792
     Vậy hệ số của x⁵ là −1792.

  c) Số hạng tổng quát: Tₖ₊₁ = C₆ᵏ (x²)^(6−k) (2/x)^k = C₆ᵏ · 2^k · x^(12 − 2k − k) = C₆ᵏ · 2^k · x^(12 − 3k)
     Số hạng không chứa x:  12 − 3k = 0 ⇔ k = 4  (thoả 0 ≤ 4 ≤ 6)
     Số hạng đó là C₆⁴ · 2⁴ = 15 · 16 = 240.
     Vậy số hạng không chứa x bằng 240.
  ```
- **Lỗi 1:** nhầm "số hạng thứ k + 1" với "số hạng thứ k" ⇒ lấy sai k một đơn vị.
- **Lỗi 2:** quên lũy thừa của hệ số: chỉ lấy C₈³ · (−1)³ mà bỏ mất 2⁵ trong (2x)⁵.

---

## Ghi chú khi dùng bảng này

1. Một chuyên đề = 3–6 dạng liền mạch, thường lấy trọn một nhóm (VD "Chuyển động đều lớp 5" = D5.4 + D5.5 + D5.6 tách nhỏ ra thành 4–5 dạng con).
2. Không bê nguyên văn ví dụ ở đây vào giáo án — đổi bối cảnh (tên học sinh, địa danh, đồ vật) và **đổi số**, rồi kiểm lại bằng máy.
3. Ví dụ mẫu trong giáo án nên **dễ hơn** bài Cấp 2, vì học sinh chép theo lần đầu. Bài khó để dành cho Cấp 3.
4. Mục "lỗi thường gặp" ở đây mới là *học sinh làm gì*. Khi viết vào giáo án phải đủ bộ ba **làm gì – vì sao – xử lý/mẹo** (xem `khung-giao-an.md`).

Đã kiểm 12 ví dụ bằng sympy (12 dạng THPT mới A10.1–A11.8; 30 dạng tiểu học – THCS giữ nguyên từ `_dang-toan-goc.md`).
