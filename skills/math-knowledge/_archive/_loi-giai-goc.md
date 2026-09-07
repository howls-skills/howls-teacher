# Cách trình bày lời giải

Lời giải mẫu phải giống thứ giáo viên viết lên bảng để học sinh chép theo. Sai văn phong ở đây khiến phụ huynh nghi ngờ tài liệu.

## Tiểu học (lớp 1–5)

Khuôn mẫu **bài toán có lời văn**:

```
Tóm tắt:                          ← bắt buộc với bài từ 2 bước; dùng sơ đồ đoạn thẳng cho tổng–tỉ, hiệu–tỉ
  Số lớn: |----|----|----|
  Số bé:  |----|            Tổng: 48

Bài giải
Tổng số phần bằng nhau là:
      3 + 1 = 4 (phần)
Số bé là:
      48 : 4 × 1 = 12
Số lớn là:
      48 − 12 = 36
             Đáp số: Số bé: 12; Số lớn: 36.
```

Quy tắc:
- Mỗi phép tính đi kèm **một câu lời giải** kết thúc bằng dấu hai chấm ("Quãng đường ô tô đi được là:").
- Phép tính viết dòng riêng, **đơn vị trong ngoặc đơn** sau kết quả: `40 × 2 = 80 (km)`. Không viết đơn vị vào từng số hạng.
- Kết bằng dòng **Đáp số:** căn lề phải, có dấu chấm cuối.
- Không dùng x, không viết "gọi", không dùng dấu ⇒. Có thể gộp phép tính: `48 : (3 + 1) × 1 = 12`.
- Phép chia có dư: `17 : 5 = 3 (dư 2)`.
- Tỉ số phần trăm: `18 : 40 = 0,45 = 45%`.
- Thời gian: `2 giờ 30 phút = 2,5 giờ` (đổi trước khi tính vận tốc).
- "Tìm x" lớp 3–5: viết theo hàng dọc:
  ```
  x × 4 = 36
  x = 36 : 4
  x = 9
  ```

**Bài chuyển động (lớp 5) có đổi đơn vị thời gian** — dòng đổi đơn vị đứng riêng, *trước* phép tính:

```
Đề: Một ô tô khởi hành từ Ninh Bình lúc 6 giờ 30 phút và đến Thanh Hoá lúc 8 giờ 15 phút,
    quãng đường dài 105 km. Tính vận tốc của ô tô.

Bài giải
Thời gian ô tô đi hết quãng đường là:
      8 giờ 15 phút − 6 giờ 30 phút = 1 giờ 45 phút
Đổi: 1 giờ 45 phút = 1,75 giờ
Vận tốc của ô tô là:
      105 : 1,75 = 60 (km/giờ)
                                    Đáp số: 60 km/giờ.
```

Vì sao tách dòng "Đổi:" — lỗi phổ biến nhất của lớp 5 là chia thẳng `105 : 1,45`. Khi dòng đổi
đơn vị nằm riêng, học sinh chép được và giáo viên chấm được đúng chỗ sai. Bảng đổi nhanh:

| Số phút | 15 | 20 | 30 | 40 | 45 | 50 |
|---|---|---|---|---|---|---|
| Ra giờ | 0,25 | 1/3 (≈0,33) | 0,5 | 2/3 | 0,75 | 5/6 |

Chọn số liệu rơi vào 15 / 30 / 45 phút để đáp số là số thập phân đẹp; 20, 40, 50 phút cho phân số
tuần hoàn, tiểu học chưa xử lý gọn được. `check` tương ứng: `"105/1.75 == 60"`.

## THCS (lớp 6–9)

**Tính toán / tìm x**: viết liên tiếp bằng dấu `=` xuống dòng, hoặc `⇔` cho phương trình từ lớp 8.
```
x + 5 = −3
x = −3 − 5
x = −8
Vậy x = −8.
```
Lớp 6–7 kết bằng "Vậy x = ...". Lớp 8–9 phương trình kết bằng "Vậy tập nghiệm của phương trình là S = {...}."

**Tìm x lớp 6 có số nguyên âm** — mỗi dòng chỉ làm *một* việc, và việc đổi dấu được ghi căn cứ:

```
Tìm x, biết: 3x − (−12) = −9

3x + 12 = −9          (trừ một số âm bằng cộng với số đối)
3x = −9 − 12          (chuyển +12 sang vế phải, đổi dấu)
3x = −21
x = (−21) : 3
x = −7
Vậy x = −7.
```

Vì sao viết dài như vậy: gộp `3x + 12 = −9` thành `x = −7` che mất đúng chỗ học sinh mất dấu — mà
mất dấu là lỗi số một của lớp 6. Số âm bị nhân/chia phải đặt trong ngoặc: `(−21) : 3`, `2 · (−5)`.
Luôn thêm dòng thử lại trong phần đáp án: `3 · (−7) + 12 = −21 + 12 = −9` ✔.
`check`: thay nghiệm ngược vào đề — `"3*(-7) - (-12) == -9"` (dạng `A == B` chạy chắc chắn; dạng
`"… ; x=…"` phải chạy bằng `math_verify.py solve … --expect …` chứ không qua `check-json`).

**Hệ hai phương trình bậc nhất (lớp 9)** — nêu rõ phép biến đổi trước khi ra kết quả:

```
Giải hệ:  2x + y = 7   (1)
          3x − y = 8   (2)

Cộng từng vế của (1) và (2), ta được:
  5x = 15 ⇒ x = 3
Thay x = 3 vào (1): 2 · 3 + y = 7 ⇒ y = 7 − 6 = 1
Vậy hệ phương trình có nghiệm duy nhất (x; y) = (3; 1).
```

Ghi rõ "cộng từng vế" / "thế y từ (1) vào (2)" vì barem chấm cho điểm ở bước biến đổi, không chỉ ở
đáp số. Nghiệm viết theo cặp có thứ tự `(x; y)`, dùng dấu chấm phẩy. `check`:
`["2*3 + 1 == 7", "3*3 - 1 == 8"]`.

**Phương trình bậc hai (lớp 9)** — bắt buộc có dòng kết luận dấu của Δ trước khi thay công thức:

```
Giải phương trình: x² − 5x + 6 = 0

Ta có: a = 1; b = −5; c = 6
Δ = b² − 4ac = (−5)² − 4 · 1 · 6 = 25 − 24 = 1 > 0
Phương trình có hai nghiệm phân biệt:
  x₁ = (5 + 1) : 2 = 3
  x₂ = (5 − 1) : 2 = 2
Vậy tập nghiệm của phương trình là S = {2; 3}.
```

| Δ | Kết luận phải viết | Công thức nghiệm |
|---|---|---|
| Δ > 0 | Phương trình có hai nghiệm phân biệt | x₁,₂ = (−b ± √Δ) / (2a) |
| Δ = 0 | Phương trình có nghiệm kép | x₁ = x₂ = −b / (2a) |
| Δ < 0 | Phương trình vô nghiệm | (không có; kết `S = ∅`) |

Nhẩm Vi-ét (`a + b + c = 0 ⇒ x₁ = 1, x₂ = c/a`) chỉ được dùng khi ghi rõ căn cứ đó ra giấy; nếu
không, vẫn phải trình bày Δ. Dùng Vi-ét để **kiểm** đáp số của mọi bài bậc hai: `x₁ + x₂ = −b/a`,
`x₁ · x₂ = c/a`. `check`: `["2^2 - 5*2 + 6 == 0", "3^2 - 5*3 + 6 == 0", "2+3 == 5", "2*3 == 6"]`
— hai nghiệm thoả phương trình *và* thoả Vi-ét, đủ để loại trường hợp thiếu/thừa nghiệm. Muốn máy
tự tìm nghiệm: `python math_verify.py solve "x**2 - 5*x + 6 = 0" --var x --expect 2 3`.

**Giải bài toán bằng cách lập phương trình** (lớp 8–9) — đủ 5 bước, thiếu bước là mất điểm:
```
Gọi số học sinh của lớp là x (học sinh, x ∈ ℕ*).
Theo bài ra, ta có phương trình: ...
Giải: ... ⇔ x = 40
x = 40 thỏa mãn điều kiện.
Vậy lớp có 40 học sinh.
```

**Hình học** — mỗi khẳng định có căn cứ trong ngoặc:
```
Xét ΔABD và ΔACD có:
  AB = AC (gt)
  ∠BAD = ∠CAD (AD là tia phân giác)
  AD là cạnh chung
⇒ ΔABD = ΔACD (c.g.c)
⇒ BD = CD (hai cạnh tương ứng)
```
Viết tắt được chấp nhận: gt (giả thiết), đpcm, cmt (chứng minh trên), tc (tính chất), đ/l (định lí). Kí hiệu góc: ∠ABC hoặc góc ABC; tam giác: Δ hoặc "tam giác".

**Chứng minh dùng định lí Ta-lét (lớp 8)**:

```
Cho ΔABC, điểm M ∈ AB, N ∈ AC sao cho MN // BC. Chứng minh AM · AC = AN · AB.

Xét ΔABC có MN // BC (gt)
⇒ AM/AB = AN/AC        (định lí Ta-lét)
⇒ AM · AC = AN · AB    (nhân chéo)                                  (đpcm)
```

**Chứng minh tứ giác nội tiếp (lớp 9)**:

```
Cho ΔABC nhọn, các đường cao BE và CF cắt nhau tại H. Chứng minh tứ giác BFEC nội tiếp.

Ta có: ∠BFC = 90°      (CF ⊥ AB tại F)
       ∠BEC = 90°      (BE ⊥ AC tại E)
⇒ Hai điểm E và F cùng nhìn đoạn BC dưới một góc 90°
⇒ Bốn điểm B, F, E, C cùng thuộc đường tròn đường kính BC
⇒ Tứ giác BFEC nội tiếp                                             (đpcm)
```

Nguyên tắc chung: **một mũi tên `⇒` = một bước, và bước nào cũng có căn cứ trong ngoặc.** Căn cứ
hợp lệ chỉ có ba loại: giả thiết (gt), một định lí đã học ở đúng lớp đó, hoặc kết quả vừa chứng
minh phía trên (cmt). "Dễ thấy", "hiển nhiên", "theo hình vẽ" không phải căn cứ — người chấm sẽ
trừ điểm và học sinh không học được cách nghĩ.

| Muốn kết luận | Căn cứ hợp lệ để viết trong ngoặc |
|---|---|
| Hai đoạn bằng nhau | hai tam giác bằng nhau ⇒ cạnh tương ứng; tc trung điểm / hình bình hành / đường trung trực |
| Hai góc bằng nhau | so le trong – đồng vị (hai đường song song); tam giác cân; hai góc nội tiếp cùng chắn một cung |
| Tỉ lệ đoạn thẳng | định lí Ta-lét (và hệ quả); hai tam giác đồng dạng; tc đường phân giác |
| Hai tam giác đồng dạng | (g.g) · (c.g.c) · (c.c.c) — ghi rõ ký hiệu trường hợp |
| Tứ giác nội tiếp | tổng hai góc đối bằng 180°; hai đỉnh kề cùng nhìn một cạnh dưới hai góc bằng nhau; bốn điểm cách đều một điểm |
| Hai đường vuông góc | tc trực tâm; góc nội tiếp chắn nửa đường tròn; tc đường kính – dây cung |

Bài hình không đặt được `check` số học: thay bằng kiểm toạ độ khi hình cho phép (gán toạ độ cụ thể
cho các đỉnh rồi kiểm hệ thức bằng `math_verify.py arith`), hoặc ghi `check` cho phần tính toán
(độ dài, diện tích) và tự rà từng căn cứ theo bảng trên.

**Đúng/sai, trắc nghiệm** trong phần đáp án: ghi đáp án + 1–2 dòng giải thích vì sao, và vì sao phương án nhiễu sai (để giáo viên chữa bài).

## Kết luận đúng chuẩn (theo lớp và theo dạng bài)

Dòng cuối là chỗ dễ mất điểm nhất mà lại dễ sửa nhất: barem của hầu hết đề kiểm tra dành 0,25 điểm
cho câu kết luận, và phụ huynh nhìn đúng một dòng này để biết tài liệu có do người dạy thật soạn
hay không.

| Lớp / dạng bài | Câu kết bắt buộc | Ví dụ |
|---|---|---|
| 1–5, bài toán có lời văn | `Đáp số:` căn lề phải, kèm đơn vị, chấm cuối câu | Đáp số: 60 km/giờ. |
| 1–5, bài hỏi nhiều ý | một `Đáp số:` gộp, các ý ngăn bằng dấu chấm phẩy | Đáp số: Số bé: 12; Số lớn: 36. |
| 3–5, "tìm x" | dòng cuối là `x = …` (không cần "Vậy") | x = 9 |
| 6–7, tìm x / tìm số | `Vậy x = …` | Vậy x = −7. |
| 6–7, nhiều giá trị của x | `Vậy x ∈ {…}` | Vậy x ∈ {−2; 2}. |
| 6, tìm ƯCLN/BCNN, ước – bội | `Vậy …` bằng câu văn, không bỏ lửng số | Vậy ƯCLN(24; 36) = 12. |
| 8–9, phương trình | `Vậy tập nghiệm của phương trình là S = {…}` | S = {2; 3} |
| 8–9, phương trình vô nghiệm | `Vậy phương trình vô nghiệm.` (hoặc `S = ∅`) | |
| 8–9, phương trình nghiệm đúng ∀x | `Vậy phương trình có vô số nghiệm.` | |
| 8–9, hệ phương trình | `Vậy hệ phương trình có nghiệm duy nhất (x; y) = (…; …)` | (x; y) = (3; 1) |
| 8–9, bất phương trình | `Vậy tập nghiệm của bất phương trình là S = {x \| x > 3}` | |
| 9, phương trình chứa ẩn ở mẫu / chứa căn | đối chiếu ĐKXĐ **rồi** mới kết luận S | x = 2 (loại, không thoả ĐKXĐ) ⇒ S = {5} |
| 8–9, giải bài toán bằng cách lập phương trình | một câu văn có đơn vị, sau khi đối chiếu điều kiện | Vậy lớp 8A có 40 học sinh. |
| 8–9, hình học – chứng minh | kết thúc dòng cuối bằng `(đpcm)` | ⇒ Tứ giác BFEC nội tiếp (đpcm) |
| 8–9, hình học – tính toán | `Vậy … = …` kèm đơn vị đúng số mũ | Vậy S(ABC) = 24 cm². |
| Mọi lớp, trắc nghiệm (phần đáp án) | chữ cái + 1–2 dòng vì sao đúng và vì sao nhiễu sai | Chọn **B**. Vì … ; phương án A là lỗi quên đổi đơn vị. |

Hai lỗi kết luận hay gặp khi máy sinh lời giải: (1) viết `Vậy x = 2; 3` cho phương trình bậc hai —
lớp 9 phải viết tập nghiệm `S`; (2) trả lời bằng số trần ở bài toán lập phương trình — phải trả về
đúng đại lượng mà đề hỏi, kèm đơn vị, vì ẩn x có thể không phải là thứ đề hỏi.

## Ký hiệu chung

| Việc | Viết |
|---|---|
| Thập phân | 3,75 (dấu phẩy) |
| Hàng nghìn | 12.500 (dấu chấm) hoặc 12 500 |
| Nhân | × (tiểu học), · hoặc × (THCS); giữa chữ và số viết liền: 3x |
| Chia | : (tiểu học, lớp 6); phân số hoặc : (lớp 7+) |
| Phân số trong văn bản | 3/4 |
| Độ | 45° |
| Diện tích, thể tích | cm², m³ |
| Vận tốc | km/giờ (tiểu học), km/h (THCS) |
| Tiền | 25.000 đồng |
| Lũy thừa | 2³, x² |
| Căn | √2, √(x+1) |
