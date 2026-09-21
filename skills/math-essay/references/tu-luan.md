# Kỹ thuật soạn bài tự luận Toán

Tài liệu này chỉ nói về **cách nghĩ ra và viết một bài tự luận**. Bốn mức độ NB/TH/VD/VDC,
thang chấm, cấu trúc phiếu/đề: `../../math-worksheet/references/dinh-dang-de.md`.
Nhân vật, địa điểm, giá cả, vận tốc thật: `../../math-knowledge/references/ngu-canh.md`.
Trường JSON (`parts`, `points`, `hint`, `answer`, `solution`, `check`, `level`, `source`):
`../../howls-core/references/schema.md`.

## 1. Bốn kiểu bài tự luận

| Kiểu | Học sinh phải làm | Dùng khi |
|---|---|---|
| Tính toán / biến đổi | Thực hiện phép tính, rút gọn, giải phương trình theo quy trình | Luyện kỹ thuật ngay sau bài mới (NB–TH) |
| Lời văn (có ngữ cảnh) | Đọc hiểu → tóm tắt → chọn phép tính → trả lời có đơn vị | Đo hiểu bản chất, phần lớn bài VD ở tiểu học và THCS |
| Chứng minh (hình / đại số) | Nêu căn cứ cho từng bước suy luận | THCS–THPT; đo lập luận, không đo tính |
| Thực tế / mô hình hoá | Đặt ẩn, dựng hàm hoặc mô hình từ tình huống, giải, **trả lời lại cho tình huống** | THPT (tối ưu, xác suất, lãi suất); bài cuối đề |

Theo cấp:

| Cấp | Yêu cầu bắt buộc |
|---|---|
| Lớp 1–5 | Lời văn 1–3 bước; có **tóm tắt** (lớp 3–5), mỗi phép tính kèm **câu lời giải**, kết bằng `Đáp số:` có đơn vị |
| Lớp 6–9 | Lập phương trình/hệ (nêu ẩn + điều kiện + đối chiếu điều kiện); chứng minh phải ghi **căn cứ** cho mỗi bước ("vì … nên …") |
| Lớp 10–12 | Khảo sát hàm, bài toán tối ưu, xác suất; nêu tập xác định, lập luận GTLN–GTNN đầy đủ, kết luận trả về ngữ cảnh thực tế |

## 2. Tính trước – ra đề sau

**Không bao giờ viết đề rồi mới thử giải.** Quy trình đúng có 4 bước:

1. **Chọn đáp số đẹp** trước (theo bảng dưới).
2. **Dựng ngược** dữ kiện từ đáp số đó (VD muốn hai số 90 và 66 ⇒ tổng 156, hiệu 24).
3. **Kiểm tra tính hợp lý**: tuổi 0–100, số học sinh nguyên dương, vận tốc trong khoảng thật, tiền tròn nghìn, độ dài dương và thoả bất đẳng thức tam giác, mẫu số ≠ 0.
4. **Giải xuôi lại** như học sinh, viết `solution`, rồi viết `check` cho máy chạy.

| Cấp | Đáp số nên là | Tránh |
|---|---|---|
| Lớp 1–3 | Số tự nhiên ≤ 100, mọi phép chia đều chia hết | Số dư, số thập phân |
| Lớp 4–5 | Số tự nhiên; phân số tối giản mẫu ≤ 12; thập phân ≤ 2 chữ số; tiền tròn nghìn | 33,333…; phân số mẫu 17 |
| Lớp 6–7 | Số nguyên; phân số tối giản; phần trăm tròn hoặc 1 chữ số thập phân | Kết quả âm ở bài đo lường |
| Lớp 8–9 | Nghiệm nguyên hoặc phân số đơn giản; Δ **chính phương**; căn ra số đẹp (√100, √144) | Nghiệm vô tỉ lẻ khi chưa học |
| Lớp 10–12 | Điểm cực trị tại số nguyên; xác suất là phân số tối giản mẫu ≤ 100 hoặc số làm tròn 2 chữ số | Kết quả cần máy tính mới ra |

## 3. Leo thang độ khó trong một phiếu

Bốn cách nâng mức từ **cùng một bài gốc** (giữ nguyên ngữ cảnh, chỉ đổi cách cho dữ kiện):

| Cách | Việc làm | Nâng từ → đến |
|---|---|---|
| Thêm bước gián tiếp | Hỏi thêm một đại lượng phải tính tiếp | NB → TH |
| Ẩn dữ kiện | Không cho tổng/hiệu trực tiếp, phải tính ra trước | TH → VD |
| Đổi trạng thái | "Lúc đầu … sau khi thêm/bớt … thì …" | VD → VDC |
| Ghép hai dạng | Tổng–tỉ + phần trăm, chuyển động + tỉ lệ | VD → VDC |

**Ví dụ A — tổng–tỉ lớp 5, một bài gốc leo 4 mức** (đáp số neo: tổ 1 = 12, tổ 2 = 36):

| Mức | Đề | Đáp số |
|---|---|---|
| NB | Hai tổ trồng được 48 cây. Số cây tổ 1 bằng 1/3 số cây tổ 2. Tính số cây mỗi tổ. | 12 và 36 |
| TH | Hai tổ trồng được 48 cây, tổ 2 trồng **gấp 3 lần** tổ 1. Hỏi tổ 2 trồng **nhiều hơn** tổ 1 bao nhiêu cây? | 24 cây (thêm bước trừ) |
| VD | Lớp 5A trồng 60 cây, riêng tổ 3 trồng 12 cây. Số cây tổ 1 bằng 1/3 số cây tổ 2. Tính số cây tổ 1. | 12 cây (**ẩn tổng**: 60 − 12 = 48) |
| VDC | Lúc đầu số cây tổ 1 bằng 1/3 số cây tổ 2. Sau khi tổ 1 trồng thêm 8 cây thì số cây tổ 1 bằng 3/5 số cây tổ 2. Tính số cây mỗi tổ lúc đầu. | 10 và 30 (**đổi trạng thái**: 3/5 − 1/3 = 4/15 ứng với 8 cây) |

**Ví dụ B — lập phương trình THCS, một bài gốc leo 3 mức** (đáp số neo: con 10 tuổi, mẹ 38 tuổi):

| Mức | Đề | Cách giải |
|---|---|---|
| TH | Mẹ hơn con 28 tuổi. Sau 4 năm nữa tuổi mẹ gấp 3 lần tuổi con. Tính tuổi mỗi người hiện nay. | x + 28 + 4 = 3(x + 4) ⇒ x = 10 |
| VD | Cách đây 3 năm tuổi mẹ gấp 5 lần tuổi con; sau 4 năm nữa tuổi mẹ gấp 3 lần tuổi con. Tính tuổi hiện nay. | **Ẩn hiệu tuổi** ⇒ hệ y − 3 = 5(x − 3), y + 4 = 3(x + 4) ⇒ x = 10, y = 38 |
| VDC | Mẹ hơn con 28 tuổi, cách đây 3 năm tuổi mẹ gấp 5 lần tuổi con. Hỏi **sau bao nhiêu năm nữa** tuổi mẹ gấp đôi tuổi con? | Giải ra tuổi hiện nay rồi lập PT thứ hai: 38 + n = 2(10 + n) ⇒ n = 18 |

Trong một phiếu 10 bài, không xếp 4 bài leo thang cạnh nhau (học sinh chép ý nhau); rải theo thứ tự NB → VDC của phiếu.

## 4. Ý nhỏ `parts` a) b) c)

- Ý sau **dùng kết quả ý trước** — đó là lý do chia ý, không phải để nhồi ba bài rời vào một chỗ.
- Điểm **tăng dần** theo ý: quen dùng 0,5 – 1,0 – 1,5 (bài 3 điểm) hoặc 0,5 – 0,75 – 0,75 (bài 2 điểm).
- Ý a) luôn ở mức NB/TH để học sinh yếu vẫn có điểm; ý cuối là chỗ phân loại.
- Trong JSON: `parts` là danh sách chuỗi `["a) …", "b) …"]`; `points` ghi ở **cấp bài** (tổng), còn điểm từng ý nêu trong `solution` hoặc trong `scoring` của đề.
- Nếu ý b) không cần kết quả ý a) ⇒ tách thành hai bài riêng.

## 5. Bài lấy từ tài liệu / đề mẫu / SGK

| Việc | Cách làm |
|---|---|
| Bài từ tài liệu, đề mẫu | Giữ **nguyên văn** đề, kể cả cách diễn đạt cũ; **không đổi số liệu**. `"source": "mau"` + `"source_ref": "<tên file/sách> – Bài N"` |
| Bài từ SGK | Giữ **dạng, cách hỏi, ngữ cảnh**; **chỉ thay số liệu**, tính trước để đáp số đẹp. `"source": "moi"` + `"source_ref": "SGK <bộ> <lớp> – tr. N – Bài X (đã thay số)"`. Thầy bảo giữ nguyên bài SGK ⇒ xử như bài đề mẫu |
| Bổ sung khi thiếu | Thiếu mức độ hoặc thiếu dạng ⇒ lấy bài SGK thay số trước, tự soạn sau; bài tự soạn để `"source": "moi"` |
| Lời giải | Luôn tự giải lại và viết `solution` + `check`, kể cả bài mẫu và bài SGK đã thay số |
| Đề mẫu sai | Thiếu dữ kiện, số liệu vô lý, kết quả không đẹp ⇒ **báo lại**, không tự sửa im lặng |

## 6. Lời giải mẫu (`solution`)

Cách trình bày chuẩn theo cấp (câu lời giải, tóm tắt, ký hiệu, câu kết luận):
xem `../../math-knowledge/references/loi-giai/<cap>.md` (`tieu-hoc.md`, `thcs.md`, `thpt.md`).

Quy tắc viết trong JSON:

- `solution` là **danh sách dòng**, mỗi dòng một ý — không nhét cả bài vào một chuỗi dài.
- Dòng **phép tính** bắt đầu bằng **2 khoảng trắng** ⇒ script thụt vào: `"  156 : 2 = 78 (quyển)"`.
- Dòng lời giải viết đủ câu, đặt **trước** dòng phép tính tương ứng (tiểu học bắt buộc).
- Dòng cuối: tiểu học `"Đáp số: 90 quyển; 66 quyển."` (tự căn phải); THCS–THPT `"Vậy quãng đường AB dài 150 km."`.
- Bài nhiều ý: mở mỗi ý bằng dòng `"a) …"`.
- Ký hiệu dùng đúng kiểu Việt Nam: `×`, `:`, `−`, dấu phẩy thập phân `3,5`, `12.000 đồng`, `cm²`. Phân số xếp tầng viết `{1/4}`, hỗn số `10{1/4}` (`../../howls-core/references/schema.md` § Phân số xếp tầng); riêng `check` vẫn viết `10 + 1/4`.

## 7. Viết `check` theo từng kiểu

| Kiểu bài | Cách viết `check` | Ví dụ |
|---|---|---|
| Lời văn (tính xuôi) | Dãy phép tính đúng như lời giải, nối bằng `and` | `"(156+24)/2 == 90 and (156-24)/2 == 66"` |
| Lập phương trình | `pt ; x=nghiệm` (phần sau `;` là gán biến) | `"s/50 - s/60 = 1/2 ; s=150"` |
| Hệ / nhiều ẩn | Các quan hệ nối `and`, gán tất cả biến sau `;` | `"y-3 = 5*(x-3) and y+4 = 3*(x+4) ; x=10 y=38"` |
| Bài nhiều ý | Một biểu thức cho mỗi ý, viết dạng danh sách | `["150/50 - 150/60 == 0.5", "90/60*60 + 15 + 60/72*60 == 155"]` |
| Chứng minh **có** đại lượng số | Chỉ kiểm đại lượng số đó (độ dài, số đo góc, diện tích) | `"6*8/10 == 4.8"` |
| Chứng minh **thuần** suy luận | **Bỏ** `check`, và ghi lý do trong report | "Bài 5: chứng minh hai tam giác bằng nhau, không có đại lượng số để máy kiểm chứng." |

Mọi bài có tính toán **phải** có `check`; chạy `math_verify.py check-json` trước khi build docx.

## 8. `hint` cho bài thử thách

Chỉ đặt ở bài VDC cuối phiếu. Gợi **hướng đi**, không lộ bước then chốt:

- Được: "Hãy vẽ sơ đồ đoạn thẳng cho lúc sau, rồi so sánh với lúc đầu."
- Được: "Thử gọi ẩn là số cây của tổ 2 lúc đầu."
- **Không** được: "Lấy 8 : 4 × 15 = 30." (đó là lời giải, không phải gợi ý)

## 9. Ba ví dụ JSON

**(a) Lớp 4 — lời văn tổng – hiệu:**

```json
{ "level": "TH", "source": "moi", "unit": "Tìm hai số khi biết tổng và hiệu", "space": 6,
  "text": "Hai lớp 4A và 4B quyên góp được 156 quyển vở tặng các bạn vùng lũ. Lớp 4A góp nhiều hơn lớp 4B 24 quyển. Hỏi mỗi lớp góp được bao nhiêu quyển vở?",
  "answer": "Lớp 4A: 90 quyển; lớp 4B: 66 quyển",
  "solution": ["Số vở lớp 4A góp được là:", "  (156 + 24) : 2 = 90 (quyển)", "Số vở lớp 4B góp được là:", "  90 − 24 = 66 (quyển)", "Đáp số: lớp 4A 90 quyển; lớp 4B 66 quyển."],
  "check": "(156+24)/2 == 90 and 90-24 == 66 and 90+66 == 156" }
```

**(b) Lớp 8 — lập phương trình, có `parts` và điểm tăng dần:**

```json
{ "level": "VD", "source": "moi", "unit": "Giải bài toán bằng cách lập phương trình", "points": 3,
  "text": "Một ô tô đi từ A đến B với vận tốc 50 km/giờ. Lúc về, xe đi với vận tốc 60 km/giờ nên thời gian về ít hơn thời gian đi 30 phút.",
  "parts": ["a) Gọi quãng đường AB là s (km, s > 0). Lập phương trình biểu thị mối liên hệ trên. (0,5 điểm)",
            "b) Tính quãng đường AB. (1,0 điểm)",
            "c) Trên đường về, sau khi đi được 90 km xe nghỉ 15 phút rồi đi tiếp với vận tốc 72 km/giờ. Tính tổng thời gian về. (1,5 điểm)"],
  "answer": "a) s/50 − s/60 = 1/2; b) AB = 150 km; c) 2 giờ 35 phút",
  "solution": ["a) Thời gian đi là s/50 (giờ), thời gian về là s/60 (giờ); 30 phút = 1/2 giờ nên:", "  s/50 − s/60 = 1/2",
               "b) Quy đồng: 6s − 5s = 150 nên s = 150.", "Vậy quãng đường AB dài 150 km.",
               "c) Thời gian đi 90 km đầu:", "  90 : 60 = 1,5 (giờ) = 90 phút", "Thời gian đi 60 km còn lại:", "  60 : 72 = 5/6 (giờ) = 50 phút", "Tổng thời gian về:", "  90 + 15 + 50 = 155 (phút)", "Vậy tổng thời gian về là 2 giờ 35 phút."],
  "check": ["s/50 - s/60 = 1/2 ; s=150", "90/60*60 + 15 + 60/72*60 == 155"] }
```

**(c) Lớp 12 — bài thực tế, tối ưu:**

```json
{ "level": "VDC", "source": "moi", "unit": "Ứng dụng GTLN – GTNN", "points": 2,
  "text": "Bác Ba muốn rào một mảnh vườn hình chữ nhật dọc theo bờ sông thẳng, phía giáp sông không phải rào. Bác có 120 m lưới rào.",
  "parts": ["a) Gọi chiều rộng (cạnh vuông góc với bờ sông) là x (m). Lập công thức tính diện tích mảnh vườn theo x và nêu điều kiện của x. (0,75 điểm)",
            "b) Tìm kích thước mảnh vườn để diện tích lớn nhất. (1,25 điểm)"],
  "hint": "Phía giáp sông không rào nên tổng độ dài lưới bằng hai lần chiều rộng cộng chiều dài.",
  "answer": "a) S(x) = x(120 − 2x), 0 < x < 60; b) 30 m × 60 m, S lớn nhất 1800 m²",
  "solution": ["a) Chiều dài mảnh vườn là 120 − 2x (m).", "  S(x) = x(120 − 2x) = −2x² + 120x, với 0 < x < 60",
               "b) S'(x) = −4x + 120; S'(x) = 0 ⇔ x = 30.", "S'(x) > 0 trên (0; 30) và S'(x) < 0 trên (30; 60) nên S đạt giá trị lớn nhất tại x = 30.", "  S(30) = 30 · (120 − 60) = 1800 (m²)", "Vậy mảnh vườn rộng 30 m, dài 60 m thì diện tích lớn nhất là 1800 m²."],
  "check": ["(120-2*30)*30 == 1800", "-2*30^2 + 120*30 == 1800"] }
```
