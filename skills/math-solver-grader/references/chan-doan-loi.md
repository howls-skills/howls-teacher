# Chẩn đoán lỗi bài làm của học sinh

Dùng khi người dùng gửi bài làm của học sinh (ảnh chụp vở, ảnh bài kiểm tra, hoặc gõ lại thành
text) và muốn chấm / chữa. Mục tiêu không phải là chấm đúng con điểm, mà là chỉ ra **học sinh đang
nghĩ sai chỗ nào**.

## Nguyên tắc cốt lõi: tìm bước sai đầu tiên

Đọc bài từ trên xuống, dừng lại ở **ý sai đầu tiên** — không phải ở con số sai cuối cùng.

Vì sao: mọi dòng phía sau đều kế thừa lỗi đó. Một bài lớp 5 ra `Đáp số: 42 km` thay vì `60 km`
có thể chỉ vì dòng đổi đơn vị ở đầu bài; nếu chấm ở đáp số, ta sẽ nói "em tính sai" trong khi
học sinh tính đúng hoàn toàn từ một dữ kiện sai. Chữa vào đáp số là chữa vào triệu chứng.

Hệ quả khi chấm:

- Chấm **tới bước sai rồi dừng**. Các bước sau bước sai: nếu đúng phương pháp thì vẫn được điểm
  phương pháp, không trừ lại lần hai cho cùng một lỗi.
- Chỉ báo cáo **một** bước sai đầu tiên cho mỗi bài. Nếu có lỗi độc lập ở phần sau (không do lỗi
  đầu gây ra), ghi thành lỗi thứ hai và nói rõ "lỗi độc lập".
- Nếu đáp số đúng nhưng có bước sai ở giữa (sai bù trừ), vẫn phải chỉ ra — đây là dấu hiệu học
  sinh đoán đáp án hoặc chép bài.
- Trước khi kết luận học sinh sai, **tự giải lại bài** và chạy `math_verify.py` để chắc chắn đáp
  án của mình đúng. Chấm sai của giáo viên phá niềm tin nhanh hơn mọi lỗi khác.

## Quy trình

| Bước | Việc | Ghi chú |
|---|---|---|
| 1 | Chép lại đề (từ ảnh) và xác nhận đọc đúng | Ảnh mờ / thiếu số ⇒ hỏi lại, đừng đoán |
| 2 | Tự giải độc lập, có `check` bằng `math_verify.py` | Không đọc lời giải học sinh trước, tránh bị dẫn dắt |
| 3 | Đối chiếu từng dòng bài làm với lời giải của mình | Dừng ở dòng đầu tiên lệch |
| 4 | Phân loại lỗi theo bảng dưới | Suy ra "học sinh đang nghĩ gì" |
| 5 | Cho điểm theo bảng trừ điểm | Chỉ trừ một lần cho một lỗi |
| 6 | Viết đầu ra theo mẫu + 1 bài kiểm lại | Câu hỏi gợi mở, không đưa đáp án |

## Taxonomy lỗi — Tiểu học (lớp 1–5)

| Mã | Lỗi | Dấu hiệu trên bài | Học sinh đang nghĩ gì | Câu hỏi gợi mở (không nói đáp án) | Bài kiểm lại |
|---|---|---|---|---|---|
| TH-1 | Sai phép tính / đặt tính | Kết quả lệch ở hàng chục, hàng trăm; quên nhớ; đặt lệch cột | Thuộc quy tắc nhưng thao tác nhớ chưa tự động | "Em thử đặt tính lại theo cột dọc và đọc to từng hàng cho cô nghe nhé?" | 3 phép cùng dạng, có nhớ: 47 + 85; 236 − 148; 27 × 6 |
| TH-2 | Quên đổi đơn vị | Trộn đơn vị trong một phép tính: `2 m + 30 cm = 32` | Coi số là số trần, không gắn với đại lượng | "Hai số này đang đo bằng đơn vị gì? Cộng được ngay không?" | Đổi: 1,5 m = … cm; 2 giờ 15 phút = … giờ; 3 kg 200 g = … g |
| TH-3 | Chọn sai phép tính vì từ khoá | Thấy "hơn" ⇒ cộng, thấy "gấp" ⇒ cộng, "kém" ⇒ trừ máy móc | Dịch từ khoá thành phép tính thay vì hiểu tình huống | "Em vẽ giúp cô sơ đồ đoạn thẳng: đoạn nào dài hơn, dài hơn bao nhiêu?" | 2 bài cùng số liệu, khác từ khoá: "hơn 5" và "gấp 5 lần" |
| TH-4 | Nhầm tổng–tỉ với hiệu–tỉ | Chia *tổng* cho *hiệu* số phần, hoặc ngược lại | Nhớ công thức mà không nhớ nó gắn với dữ kiện nào | "Đề cho em biết hai số cộng lại bằng bao nhiêu, hay hơn kém nhau bao nhiêu?" | Hai bài chỉ khác một chữ: "tổng là 48" / "hiệu là 48", cùng tỉ số 1:3 |
| TH-5 | Sai số phần bằng nhau | Lấy `48 : 3` khi tỉ số là 1:3 (quên cộng phần của số bé) | Đọc "gấp 3 lần" là "chia cho 3" | "Trên sơ đồ, cả hai số cộng lại có tất cả mấy phần?" | Vẽ sơ đồ cho tỉ số 2:5 rồi đếm số phần |
| TH-6 | Thiếu lời giải / thiếu đáp số | Chỉ có dãy phép tính trần, không có câu "… là:", không có "Đáp số:" | Coi bài toán như bài tính, chưa quen chuẩn trình bày | "Phép tính `35 : 7 = 5` này đang tìm ra cái gì? Viết câu đó lên trước phép tính giúp cô." | Chép lại đúng bài vừa làm, thêm đủ lời giải và đáp số |
| TH-7 | Thiếu / sai đơn vị trong ngoặc | `48 : 4 = 12` không có `(học sinh)`; hoặc ghi `(cm)` cho diện tích | Đơn vị bị coi là trang trí | "Kết quả 12 này là 12 cái gì?" | 3 phép tính có sẵn, yêu cầu điền đơn vị vào ngoặc |
| TH-8 | Trả lời không đúng câu hỏi | Tính đúng số lớn nhưng đề hỏi số bé; dừng ở bước trung gian | Dừng khi thấy "ra một số đẹp" | "Em đọc lại câu hỏi cuối đề và khoanh vào cái đề đang hỏi." | Bài 3 bước, yêu cầu gạch chân câu hỏi trước khi giải |
| TH-9 | Sai chia có dư / làm tròn | `17 : 5 = 3,4` ở lớp 3; hoặc bỏ số dư | Chưa phân biệt phép chia hết và chia có dư | "Chia 17 cái kẹo cho 5 bạn, mỗi bạn được mấy cái và còn thừa mấy cái?" | 17 : 5; 23 : 4; 50 : 8 — ghi cả thương và dư |
| TH-10 | Sai tỉ số phần trăm | Nhân 100 nhầm chỗ; `18 : 40 = 0,45` rồi ghi `0,45%` | Bước "×100" bị nhớ như một mẹo rời rạc | "0,45 nghĩa là bao nhiêu phần của một trăm phần?" | Tính tỉ số % của 9 và 20; tìm 15% của 300 |

## Taxonomy lỗi — THCS (lớp 6–9)

| Mã | Lỗi | Dấu hiệu trên bài | Học sinh đang nghĩ gì | Câu hỏi gợi mở (không nói đáp án) | Bài kiểm lại |
|---|---|---|---|---|---|
| CS-1 | Sai dấu khi chuyển vế | `3x + 12 = −9 ⇒ 3x = −9 + 12` | Nhớ "chuyển vế" như thao tác di chuyển, quên phần "đổi dấu" | "Em thử cộng thêm (−12) vào **cả hai vế** rồi viết lại xem được gì?" | `x + 7 = 2`; `5 − x = 9`; `2x − (−3) = 1` |
| CS-2 | Phá ngoặc thiếu số hạng | `2(x + 3) = 2x + 3`; `−(x − 5) = −x − 5` | Nhân với số hạng đầu rồi quên phần còn lại; dấu trừ trước ngoặc chỉ đổi dấu một số hạng | "Dấu trừ trước ngoặc tác động lên mấy số hạng bên trong?" | Rút gọn: `3(2x − 4)`; `−(3x − 7)`; `−2(x + 1) + 5` |
| CS-3 | Chia hai vế cho biểu thức có thể bằng 0 | `x² = 3x ⇒ x = 3` (mất nghiệm `x = 0`) | Coi `x` như một số khác 0 hiển nhiên | "Nếu x = 0 thì hai vế bằng nhau không? Em vừa chia cho cái gì?" | Giải `x² = 5x`; `x(x − 2) = 0`; `2x² = 8x` |
| CS-4 | Quên điều kiện xác định | Phương trình chứa mẫu / căn mà không có dòng ĐKXĐ | ĐKXĐ bị coi là thủ tục hình thức, không phải một phần của bài | "Mẫu số bằng 0 khi x bằng bao nhiêu? Giá trị đó có được phép không?" | Tìm ĐKXĐ của `(x+1)/(x−3)`; `1/(x²−4)`; `√(x−2)` |
| CS-5 | Quên đối chiếu điều kiện của ẩn | Bài lập phương trình ra `x = −5 học sinh` hoặc `x = 2,5 người` mà vẫn kết luận | Giải xong phương trình là coi như xong bài | "Số học sinh có thể là số âm hoặc số lẻ không? Em đặt điều kiện gì cho x ở đầu bài?" | Bài lập phương trình có một nghiệm phải loại |
| CS-6 | Hằng đẳng thức sai dấu | `(a − b)² = a² − b²`; `(a+b)² = a² + b²`; nhầm `a³ − b³` với `(a−b)³` | Nhớ hình dạng công thức, không nhớ số hạng giữa | "Em thử khai triển `(a − b)(a − b)` bằng cách nhân từng số hạng xem có mấy số hạng?" | Khai triển `(x − 3)²`; `(2x + 1)²`; phân tích `x² − 9` |
| CS-7 | Sai thứ tự phép tính / lũy thừa | `−3² = 9`; `2 + 3 × 4 = 20`; `(−2)³ = 8` | Đọc biểu thức từ trái sang phải như đọc chữ | "Trong `−3²`, dấu trừ nằm trong hay ngoài phép bình phương?" | Tính `−4²`; `(−4)²`; `2 + 3 · 5`; `(2 + 3) · 5` |
| CS-8 | Sai quy tắc dấu khi nhân/chia số nguyên | `(−2)(−3) = −6`; `−12 : 3 = 4` | Áp quy tắc dấu của phép cộng sang phép nhân | "Hai số âm nhân nhau cho kết quả cùng dấu hay khác dấu với phép cộng?" | `(−5)(−4)`; `(−18) : 6`; `(−2)³` |
| CS-9 | Cộng phân số bằng cách cộng thẳng tử và mẫu | `1/2 + 1/3 = 2/5` | Áp mẫu hình của phép nhân phân số sang phép cộng | "Một nửa cái bánh cộng một phần ba cái bánh có ít hơn một cái bánh không? `2/5` có hợp lý không?" | `1/2 + 1/3`; `3/4 − 1/6`; `2/3 · 3/5` |
| CS-10 | Sai căn cứ trong chứng minh hình | Có `⇒` nhưng ngoặc trống, hoặc ghi "dễ thấy", "theo hình vẽ" | Nhìn hình thấy đúng nên coi là đã chứng minh | "Câu này em suy ra từ giả thiết nào, hay từ định lí nào mình vừa học?" | Viết lại một chứng minh 3 dòng, mỗi dòng bắt buộc có căn cứ trong ngoặc |
| CS-11 | Nhầm góc/cạnh tương ứng | `ΔABC = ΔDEF ⇒ AB = EF`; ghép sai thứ tự đỉnh khi viết hai tam giác đồng dạng | Viết tên tam giác theo thứ tự tùy ý, không theo thứ tự tương ứng | "Trong cách viết `ΔABC = ΔDEF`, đỉnh A tương ứng với đỉnh nào?" | Cho `ΔMNP ∽ ΔQRS`, viết đủ 3 cặp góc bằng nhau và 3 tỉ số cạnh |
| CS-12 | Dùng sai trường hợp đồng dạng / bằng nhau | Ghi `(c.g.c)` nhưng góc dùng không xen giữa hai cạnh | Nhớ tên trường hợp, không nhớ vị trí của góc | "Góc em vừa dùng có nằm giữa hai cạnh em vừa nêu không?" | 3 hình cho sẵn, chọn đúng ký hiệu trường hợp cho mỗi hình |
| CS-13 | Sai bất phương trình khi nhân/chia số âm | `−2x > 6 ⇒ x > −3` (quên đổi chiều) | Xử lý bất phương trình y hệt phương trình | "Em thử thay `x = 0` vào bất phương trình gốc và vào kết quả xem cả hai có cùng đúng không?" | `−3x ≥ 9`; `−x < 4`; `2 − x > 5` |
| CS-14 | Kết luận sai chuẩn | Lớp 9 viết `Vậy x = 2; 3` thay vì tập nghiệm `S`; thiếu `(đpcm)` | Coi kết luận là phần trang trí | "Với dạng bài này, thầy cô yêu cầu câu kết luận viết như thế nào?" | Viết lại đúng 3 câu kết luận cho 3 bài đã giải (xem `math-knowledge/references/loi-giai/<cap>.md`) |

## Cho điểm

Mặc định thang 10 (nếu đề ghi điểm từng bài thì theo đề). Chia điểm mỗi bài: **phương pháp 60% –
tính toán 30% – trình bày 10%**. Sai kết quả nhưng đúng phương pháp vẫn giữ phần điểm phương pháp.

| Lỗi | Trừ |
|---|---|
| Sai phương pháp / chọn sai dạng ngay từ đầu | toàn bộ điểm bài (giữ 0,25 nếu có tóm tắt/đặt ẩn đúng) |
| Sai bước tính giữa chừng (các bước sau vẫn đúng phương pháp) | 30% điểm bài, chấm tới bước sai |
| Thiếu đơn vị trong phép tính hoặc đáp số | −0,25 (tối đa −0,5 cả bài) |
| Thiếu lời giải (tiểu học) | −0,25 mỗi bài |
| Thiếu "Đáp số" / câu kết luận | −0,25 |
| Thiếu ĐKXĐ hoặc không đối chiếu điều kiện (lớp 8–9) | −0,5 |
| Thiếu căn cứ trong chứng minh hình | −0,25 mỗi bước |
| Trả lời không đúng câu hỏi của đề | −50% điểm bài |
| Trắc nghiệm | đúng/sai trọn ô, không cho điểm một phần |

Không trừ hai lần cho một nguyên nhân: sai đơn vị *dẫn tới* sai đáp số chỉ tính một lỗi.

## Mẫu đầu ra khi chấm

```
Bài 3 — 1,5/2 điểm

Bước sai đầu tiên: dòng "Thời gian đi là 8 giờ 15 phút − 6 giờ 30 phút = 1 giờ 45 phút = 1,45 giờ".

Vì sao sai: 45 phút không phải 45 phần trăm của một giờ. 45 phút = 45/60 giờ = 0,75 giờ, nên
1 giờ 45 phút = 1,75 giờ. Từ dòng này trở đi con làm hoàn toàn đúng phương pháp, chỉ là đang
chia cho một con số sai.

Cách sửa:
  1 giờ 45 phút = 1,75 giờ
  105 : 1,75 = 60 (km/giờ)
  Đáp số: 60 km/giờ.

Bài kiểm lại: đổi ra giờ — 2 giờ 30 phút; 1 giờ 20 phút; 3 giờ 45 phút.

Nhận xét ngắn: Con nắm chắc công thức v = s : t và trình bày rất sạch, đủ lời giải và đáp số.
Con đang đọc "45 phút" như "0,45 giờ" — nhớ giúp cô: một giờ có 60 phút chứ không phải 100 phút.
```

Ngôn ngữ trong "Nhận xét ngắn": mô tả **học sinh đang nghĩ gì** ("con đang đọc 45 phút thành 0,45
giờ"), không dán nhãn năng lực ("con yếu phần đổi đơn vị", "cẩu thả"). Lý do thực dụng: nhận xét
mô tả hành vi thì sửa được ngay hôm sau; nhãn năng lực thì không, và phụ huynh đọc sẽ mất bình
tĩnh với con. Luôn nêu một điều học sinh làm đúng trước khi nêu chỗ sai — điều đúng phải là điều
có thật trong bài, không khen chung chung.

## Nhận xét gửi phụ huynh (3–5 câu)

Cấu trúc: (1) kết quả tổng quát · (2) một điểm mạnh cụ thể · (3) lỗi lặp lại, gọi tên đúng dạng ·
(4) việc cần làm ở nhà, đo được · (5) một câu ghi nhận nỗ lực.

```
Kính gửi anh/chị, hôm nay Minh làm được 7/10 bài của phiếu Tổng – Tỉ.
Con đã vẽ sơ đồ đoạn thẳng rất tốt và trình bày đủ lời giải, đáp số.
Ba bài sai đều rơi vào một lỗi: khi đề cho "hiệu" mà con vẫn chia cho tổng số phần.
Nhờ anh/chị cho con làm lại 3 bài trong phiếu về nhà (bài 4, 7, 9) và hỏi con một câu trước
khi giải: "đề cho tổng hay cho hiệu?".
Con rất kiên trì, bài nào cũng làm hết, chỉ cần phân biệt được hai dạng này là điểm sẽ lên rõ.
```

Tránh trong tin nhắn phụ huynh: xếp hạng so với bạn khác, từ "yếu/kém/lười", danh sách dài lỗi
lặt vặt. Một lỗi chính mỗi lần nhắn — phụ huynh chỉ theo dõi được một việc.

## Khi đề học sinh gửi có lỗi hoặc thiếu dữ kiện

Nói rõ **trước khi giải**, không tự sửa đề rồi giải im lặng. Học sinh chép sai đề là chuyện thường,
và giải một đề đã bị sửa ngầm khiến em không biết bài mình chép sai chỗ nào.

| Tình huống | Cách xử lý |
|---|---|
| Ảnh mờ, mất số, mất một dòng | Chép lại phần đọc được, hỏi đúng chỗ thiếu, chưa giải |
| Thiếu dữ kiện (không đủ để ra đáp số) | Nêu rõ thiếu đại lượng nào; nêu điều kiện tối thiểu để giải được; hỏi lại |
| Số liệu vô lý (tuổi âm, vận tốc 500 km/giờ, tỉ số % > 100 ở bài không thể) | Chỉ ra chỗ vô lý, đoán khả năng chép sai (VD "có phải 15 chứ không phải 150?"), chờ xác nhận |
| Đáp số không đẹp (lẻ nhiều chữ số ở tiểu học) | Giải bình thường nhưng cảnh báo: nhiều khả năng một số trong đề bị chép sai |
| Đề dùng kiến thức vượt lớp | Nói rõ dạng này thuộc lớp nào; hỏi có phải bài nâng cao không, rồi mới chọn cách giải phù hợp |
| Đề mâu thuẫn (dữ kiện chọi nhau) | Nêu hai dữ kiện mâu thuẫn, hỏi giữ dữ kiện nào, không chọn hộ |

Khi buộc phải giả định để giải tiếp (người dùng cần gấp), ghi giả định thành một dòng riêng ngay
đầu lời giải: `Giả sử đề là "… 105 km" (số trong ảnh bị mờ)`, để người đọc kiểm được.
