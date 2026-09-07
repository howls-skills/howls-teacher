# Dạng toán Thống kê và Xác suất (tiểu học → đại học)

Dùng khi soạn **PHẦN I** của giáo án chuyên đề Thống kê – Xác suất: tra nhanh tên dạng chuẩn, dấu hiệu nhận dạng,
quy trình giải, công thức và hai lỗi học sinh hay mắc. Mỗi mã dạng gắn với lớp/chương trình GDPT 2018,
chọn dạng đúng lớp — không dùng công thức vượt cấp (ví dụ: không đưa tổ hợp vào bài lớp 8–9).

Quy ước: mọi số trong ví dụ đã được kiểm bằng sympy/python (statistics, scipy.stats); **đổi số phải kiểm lại**
trước khi ghi vào giáo án. Tứ phân vị tính theo quy ước SGK Việt Nam: chia mẫu đã sắp xếp thành hai nửa,
khi n lẻ **không** lấy trung vị vào nửa nào. Phương sai mẫu chia cho n (không chia n − 1) theo SGK lớp 10, 12.
Văn phong: tiểu học = *lời giải + phép tính (đơn vị) + Đáp số*, không đặt ẩn. THCS/THPT = được đặt ẩn, lập luận có căn cứ.

---

# TIỂU HỌC – THCS

## TK4.1. Đọc và xử lí bảng số liệu (lớp 4–6)
- **Nhận dạng:** đề cho một **bảng** (hàng – cột) kèm câu hỏi "nhiều nhất / ít nhất", "tổng cộng", "hơn kém bao nhiêu", "trung bình mỗi …".
- **Các bước:** (1) Đọc tên hàng, tên cột và **đơn vị** của số liệu. (2) Ghi lại các số cần dùng. (3) Thực hiện phép tính tương ứng với câu hỏi (cộng để lấy tổng, trừ để so sánh, chia để lấy trung bình). (4) Trả lời đúng câu hỏi kèm đơn vị.
- **Công thức nhanh:** Tổng = tổng các số liệu · Trung bình = Tổng : số hàng (số cột) · Hơn kém = Số lớn − Số bé.
- **Ví dụ.** Bảng ghi số học sinh giỏi của bốn lớp khối 4: 4A: 12 em; 4B: 15 em; 4C: 9 em; 4D: 16 em. Hỏi cả khối có bao nhiêu học sinh giỏi và trung bình mỗi lớp có bao nhiêu học sinh giỏi?
  ```
  Số học sinh giỏi của cả khối 4 là:
        12 + 15 + 9 + 16 = 52 (học sinh)
  Trung bình mỗi lớp có số học sinh giỏi là:
        52 : 4 = 13 (học sinh)
                        Đáp số: 52 học sinh; 13 học sinh.
  ```
- **Lỗi 1:** đọc nhầm hàng/cột (lấy số của 4B trả lời cho 4D). → Bắt học sinh dùng ngón tay dò theo hàng trước khi viết.
- **Lỗi 2:** tính trung bình xong chia cho **số học sinh** thay vì chia cho **số lớp**; hoặc quên đơn vị trong ngoặc.

## TK6.1. Biểu đồ tranh, biểu đồ cột, biểu đồ đoạn thẳng – đọc và vẽ
- **Nhận dạng:** dữ liệu **rời rạc theo danh mục** (môn thể thao, loại quả, tên lớp) → biểu đồ tranh/cột; dữ liệu **thay đổi theo thời gian** (tháng, năm) → biểu đồ đoạn thẳng. Câu hỏi thường là "đọc giá trị", "so sánh", "vẽ biểu đồ".
- **Các bước:** (1) Lập bảng thống kê (danh mục – số liệu). (2) Chọn loại biểu đồ theo dữ liệu. (3) Vẽ: trục ngang ghi danh mục/thời gian, trục đứng ghi số liệu, **chọn một đơn vị chia đều**. (4) Ghi số liệu trên đầu cột (hoặc tại điểm), ghi tên biểu đồ. (5) Trả lời câu hỏi đọc số liệu.
- **Công thức nhanh:** Biểu đồ tranh: giá trị = (số hình) · (giá trị 1 hình) · Cột cao hơn ⇔ số liệu lớn hơn · Đoạn thẳng đi lên ⇔ tăng, đi xuống ⇔ giảm · Tỉ lệ mỗi mục = (số liệu : tổng) · 100%.
- **Ví dụ.** Khảo sát môn thể thao yêu thích của lớp 6A thu được: Bóng đá 14 bạn; Cầu lông 8 bạn; Bơi 10 bạn; Bóng bàn 8 bạn. Vẽ biểu đồ cột và cho biết lớp có bao nhiêu học sinh, môn bóng đá chiếm bao nhiêu phần trăm?
  ```
  Bảng thống kê:
    Bóng đá 14 | Cầu lông 8 | Bơi 10 | Bóng bàn 8
  Biểu đồ cột: trục ngang ghi 4 môn, trục đứng chia mỗi vạch 2 bạn,
  bốn cột lần lượt cao 14; 8; 10; 8 (ghi số ngay trên đầu mỗi cột).

  Số học sinh của lớp 6A là:
        14 + 8 + 10 + 8 = 40 (bạn)
  Tỉ lệ học sinh thích bóng đá là:
        14 : 40 = 0,35 = 35%
                        Đáp số: 40 bạn; 35%.
  ```
- **Lỗi 1:** trục đứng chia **không đều** (0 – 5 – 10 – 20) làm cột sai tỉ lệ, so sánh sai.
- **Lỗi 2:** dùng biểu đồ đoạn thẳng cho dữ liệu danh mục (nối "bóng đá" với "bơi" bằng đoạn thẳng) — nối như vậy vô nghĩa.

## TK7.1. Biểu đồ hình quạt tròn – tỉ lệ phần trăm
- **Nhận dạng:** hình tròn chia thành các hình quạt kèm **phần trăm**; đề hỏi "chiếm bao nhiêu %", "ứng với bao nhiêu học sinh", "số đo góc ở tâm".
- **Các bước:** (1) Kiểm tổng các phần trăm phải bằng 100%. (2) Từ % và tổng số → số lượng: số lượng = tổng · % . (3) Từ số lượng → %: % = (số lượng : tổng) · 100%. (4) Muốn vẽ: góc ở tâm = % · 360°.
- **Công thức nhanh:** Số lượng = Tổng · Tỉ lệ % · Tỉ lệ % = (Số lượng : Tổng) · 100% · Góc ở tâm = Tỉ lệ % · 360° (1% ứng với 3,6°).
- **Ví dụ.** Biểu đồ hình quạt tròn về kết quả rèn luyện của 40 học sinh lớp 7A: Tốt 25%; Khá 40%; Đạt 30%; Chưa đạt 5%. Tính số học sinh mỗi loại và số đo góc ở tâm của hình quạt "Khá".
  ```
  Kiểm tra: 25% + 40% + 30% + 5% = 100%  (hợp lệ)

  Số học sinh loại Tốt là:      40 · 25 : 100 = 10 (học sinh)
  Số học sinh loại Khá là:      40 · 40 : 100 = 16 (học sinh)
  Số học sinh loại Đạt là:      40 · 30 : 100 = 12 (học sinh)
  Số học sinh Chưa đạt là:      40 ·  5 : 100 =  2 (học sinh)
  Kiểm tra: 10 + 16 + 12 + 2 = 40 (học sinh)

  Góc ở tâm của hình quạt "Khá" là:
        40 : 100 · 360° = 144°
                        Đáp số: 10; 16; 12; 2 học sinh và 144°.
  ```
- **Lỗi 1:** cộng các phần trăm ra khác 100% mà vẫn làm tiếp (thường do đọc sót một hình quạt nhỏ).
- **Lỗi 2:** nhầm **phần trăm với số học sinh** (trả lời "Khá 40 học sinh" thay vì 16 học sinh).

## XS6.1. Xác suất thực nghiệm (lớp 6–7)
- **Nhận dạng:** đề nói **đã làm thí nghiệm/gieo/tung bao nhiêu lần** và đếm được bao nhiêu lần xảy ra biến cố. Từ khoá: "trong 60 lần gieo", "kết quả thu được", "xác suất thực nghiệm".
- **Các bước:** (1) Xác định tổng số lần thực hiện. (2) Đếm số lần biến cố xảy ra. (3) Lập tỉ số. (4) Rút gọn, có thể viết dưới dạng số thập phân hoặc phần trăm.
- **Công thức nhanh:** Xác suất thực nghiệm của biến cố A = (số lần A xảy ra) : (tổng số lần thực hiện). Giá trị luôn nằm trong đoạn từ 0 đến 1; số lần thực hiện càng lớn thì càng gần xác suất lí thuyết.
- **Ví dụ.** Bạn Bình gieo một con xúc xắc 60 lần, thấy mặt 6 chấm xuất hiện 9 lần. Tính xác suất thực nghiệm của biến cố "gieo được mặt 6 chấm" và của biến cố "gieo được mặt khác 6 chấm".
  ```
  Xác suất thực nghiệm của biến cố "mặt 6 chấm" là:
        9 : 60 = 3/20 = 0,15 = 15%
  Số lần xuất hiện mặt khác 6 chấm là:
        60 − 9 = 51 (lần)
  Xác suất thực nghiệm của biến cố "mặt khác 6 chấm" là:
        51 : 60 = 17/20 = 0,85 = 85%
                        Đáp số: 0,15 và 0,85.
  ```
- **Lỗi 1:** lấy số lần xảy ra chia cho số lần **không** xảy ra (9 : 51) thay vì chia cho tổng số lần.
- **Lỗi 2:** khẳng định "xác suất thực nghiệm phải bằng 1/6 vì xúc xắc có 6 mặt" — nhầm xác suất thực nghiệm với xác suất lí thuyết.

## XS8.1. Xác suất cổ điển của biến cố đơn giản (lớp 8–9)
- **Nhận dạng:** một phép thử có các kết quả **đồng khả năng** (lấy ngẫu nhiên 1 viên bi, rút 1 thẻ, quay 1 vòng quay), đề hỏi "tính xác suất của biến cố …" mà **không** cần tổ hợp.
- **Các bước:** (1) Liệt kê/đếm tất cả kết quả có thể — đó là số phần tử của không gian mẫu. (2) Nêu rõ các kết quả **thuận lợi** cho biến cố. (3) Lập tỉ số. (4) Rút gọn và kết luận.
- **Công thức nhanh:** P(A) = (số kết quả thuận lợi cho A) : (số kết quả có thể) · 0 ≤ P(A) ≤ 1 · P(biến cố không xảy ra A) = 1 − P(A).
- **Ví dụ.** Một hộp có 5 viên bi đỏ, 3 viên bi xanh và 2 viên bi vàng, các viên bi cùng kích thước. Lấy ngẫu nhiên 1 viên. Tính xác suất của biến cố A: "lấy được bi đỏ" và biến cố B: "lấy được viên bi không phải màu vàng".
  ```
  Tổng số viên bi trong hộp là:
        5 + 3 + 2 = 10 (viên)
  Các kết quả là đồng khả năng, số kết quả có thể là 10.

  Biến cố A có 5 kết quả thuận lợi nên:
        P(A) = 5/10 = 1/2
  Biến cố B (bi đỏ hoặc bi xanh) có 5 + 3 = 8 kết quả thuận lợi nên:
        P(B) = 8/10 = 4/5
                        Vậy P(A) = 1/2; P(B) = 4/5.
  ```
- **Lỗi 1:** quên cộng đủ các loại bi khi tính tổng (lấy mẫu số là 5 + 3 = 8).
- **Lỗi 2:** với biến cố phủ định, trừ nhầm: viết P(B) = 1 − 2 = −1 thay vì P(B) = 1 − 2/10 = 4/5.

---

# THPT – THỐNG KÊ (lớp 10, 12)

## T10.1. Số đặc trưng đo xu thế trung tâm: số trung bình, trung vị, mốt (mẫu số liệu không ghép nhóm)
- **Nhận dạng:** cho một **dãy số liệu rời** (điểm kiểm tra, số sản phẩm, tuổi) và yêu cầu tính x̄, Me, Mo; hoặc hỏi "nên dùng số đặc trưng nào để đại diện".
- **Các bước:** (1) **Sắp xếp mẫu theo thứ tự không giảm** (bắt buộc trước khi tìm Me). (2) Tính x̄ = tổng : n. (3) Tìm Me: n lẻ → số chính giữa; n chẵn → trung bình cộng hai số chính giữa. (4) Tìm Mo = giá trị có tần số lớn nhất (có thể có nhiều mốt). (5) Kết luận, nêu ý nghĩa nếu đề hỏi.
- **Công thức nhanh:** x̄ = (x₁ + x₂ + … + xₙ)/n = (∑xᵢ)/n · n lẻ: Me = x₍₍ₙ₊₁₎/₂₎ · n chẵn: Me = (xₙ/₂ + xₙ/₂₊₁)/2 · Mẫu có giá trị bất thường (outlier) ⇒ dùng Me đại diện tốt hơn x̄.
- **Ví dụ.** Điểm kiểm tra môn Toán của 10 học sinh tổ 1 lớp 10A: 7; 6; 8; 5; 7; 9; 6; 10; 7; 8. Tính số trung bình, trung vị và mốt.
  ```
  Sắp xếp theo thứ tự không giảm:
        5; 6; 6; 7; 7; 7; 8; 8; 9; 10        (n = 10)

  Số trung bình:
        x̄ = (5 + 6 + 6 + 7 + 7 + 7 + 8 + 8 + 9 + 10)/10 = 73/10 = 7,3

  Trung vị: n = 10 chẵn, hai số chính giữa là x₅ = 7 và x₆ = 7 nên
        Me = (7 + 7)/2 = 7

  Mốt: giá trị 7 có tần số 3 (lớn nhất) nên Mo = 7.

  Vậy x̄ = 7,3; Me = 7; Mo = 7.
  ```
- **Lỗi 1:** tìm trung vị trên dãy **chưa sắp xếp** (lấy luôn số ở giữa danh sách đề cho).
- **Lỗi 2:** với n chẵn chỉ lấy **một** số chính giữa; hoặc nhầm mốt là **tần số lớn nhất** (trả lời Mo = 3) thay vì **giá trị** có tần số lớn nhất.

## T10.2. Tứ phân vị và khoảng biến thiên, khoảng tứ phân vị
- **Nhận dạng:** đề yêu cầu tìm Q₁, Q₂, Q₃, tính R, ΔQ, hoặc "so sánh độ phân tán", "tìm giá trị bất thường".
- **Các bước:** (1) Sắp xếp mẫu không giảm. (2) Q₂ = Me. (3) Chia mẫu thành hai nửa: nếu n **lẻ thì bỏ Me ra, không đưa vào nửa nào**; nếu n chẵn thì cắt đôi. (4) Q₁ = trung vị nửa dưới, Q₃ = trung vị nửa trên. (5) Tính R = xₘₐₓ − xₘᵢₙ và ΔQ = Q₃ − Q₁.
- **Công thức nhanh:** R = xₘₐₓ − xₘᵢₙ · ΔQ = Q₃ − Q₁ · Giá trị x là bất thường nếu x < Q₁ − 1,5 · ΔQ hoặc x > Q₃ + 1,5 · ΔQ · ΔQ nhỏ ⇔ nửa giữa của mẫu tập trung.
- **Ví dụ.** Chiều cao (cm) của 11 học sinh lớp 10B: 156; 150; 162; 153; 168; 158; 152; 165; 155; 160; 159. Tìm Q₁, Q₂, Q₃, khoảng biến thiên và khoảng tứ phân vị.
  ```
  Sắp xếp không giảm:
        150; 152; 153; 155; 156; 158; 159; 160; 162; 165; 168     (n = 11)

  n = 11 lẻ ⇒ Q₂ = Me = x₆ = 158.
  Bỏ Me, chia hai nửa (mỗi nửa 5 số liệu):
        nửa dưới: 150; 152; 153; 155; 156   ⇒ Q₁ = 153
        nửa trên: 159; 160; 162; 165; 168   ⇒ Q₃ = 162

  Khoảng biến thiên:      R = 168 − 150 = 18 (cm)
  Khoảng tứ phân vị:      ΔQ = Q₃ − Q₁ = 162 − 153 = 9 (cm)

  Vậy Q₁ = 153 cm; Q₂ = 158 cm; Q₃ = 162 cm; R = 18 cm; ΔQ = 9 cm.
  ```
- **Lỗi 1:** khi n lẻ vẫn **đưa trung vị vào cả hai nửa** (làm mỗi nửa 6 số) ⇒ Q₁, Q₃ sai; đây là điểm khác với một số phần mềm/máy tính.
- **Lỗi 2:** nhầm khoảng tứ phân vị với khoảng biến thiên, hoặc viết ΔQ = Q₁ − Q₃ (ra số âm).

## T10.3. Phương sai và độ lệch chuẩn (mẫu không ghép nhóm)
- **Nhận dạng:** đề hỏi "độ lệch chuẩn", "phương sai", "mẫu nào đồng đều hơn / ổn định hơn".
- **Các bước:** (1) Tính x̄. (2) Lập bảng các độ lệch xᵢ − x̄ và bình phương của chúng. (3) S² = trung bình cộng các bình phương độ lệch (chia cho n). (4) S = √(S²). (5) So sánh: S nhỏ hơn ⇒ số liệu đồng đều hơn.
- **Công thức nhanh:** S² = (∑(xᵢ − x̄)²)/n = (∑xᵢ²)/n − x̄² · S = √(S²) · S cùng đơn vị với số liệu, S² thì bình phương đơn vị · Đổi đơn vị nhân k ⇒ S nhân k, S² nhân k².
- **Ví dụ.** Điểm 5 bài kiểm tra thường xuyên của bạn An: 6; 7; 8; 9; 10. Tính phương sai và độ lệch chuẩn.
  ```
  Số trung bình:
        x̄ = (6 + 7 + 8 + 9 + 10)/5 = 40/5 = 8

  Bảng độ lệch:
        xᵢ        6    7    8    9   10
        xᵢ − x̄   −2   −1    0    1    2
        (xᵢ−x̄)²   4    1    0    1    4

  Phương sai:
        S² = (4 + 1 + 0 + 1 + 4)/5 = 10/5 = 2

  Độ lệch chuẩn:
        S = √2 ≈ 1,41 (điểm)

  Vậy S² = 2; S = √2 ≈ 1,41 điểm.
  ```
- **Lỗi 1:** chia cho n − 1 (công thức phương sai hiệu chỉnh của thống kê suy diễn) trong khi SGK lớp 10 quy định chia cho **n**.
- **Lỗi 2:** quên khai căn, trả lời "độ lệch chuẩn bằng 2"; hoặc dùng công thức rút gọn mà tính (∑xᵢ)²/n thay cho (∑xᵢ²)/n.

## T12.1. Các số đặc trưng của mẫu số liệu GHÉP NHÓM (trung bình, trung vị, tứ phân vị, mốt)
- **Nhận dạng:** số liệu cho dưới dạng **bảng tần số ghép nhóm** [a; b) kèm tần số; đề hỏi x̄, Me, Q₁, Q₃, Mo.
- **Các bước:** (1) Tính giá trị đại diện mỗi nhóm cᵢ = (đầu mút trái + đầu mút phải)/2. (2) x̄ = (∑nᵢcᵢ)/n. (3) Lập **tần số tích luỹ**. (4) Tìm nhóm chứa Me (nhóm đầu tiên có tần số tích luỹ ≥ n/2), chứa Q₁ (≥ n/4), chứa Q₃ (≥ 3n/4) rồi nội suy tuyến tính. (5) Nhóm chứa mốt là nhóm có tần số lớn nhất, áp công thức Mo.
- **Công thức nhanh:** x̄ = (∑nᵢcᵢ)/n · Q_p = a_m + ((p·n − C_{m−1})/n_m)·(a_{m+1} − a_m) với p = 1/4, 1/2, 3/4 (C_{m−1} là tần số tích luỹ trước nhóm m) · Mo = a_m + ((n_m − n_{m−1})/((n_m − n_{m−1}) + (n_m − n_{m+1})))·(a_{m+1} − a_m).
- **Ví dụ.** Chiều cao (cm) của 40 học sinh lớp 11A ghép nhóm: [150;155): 4; [155;160): 10; [160;165): 12; [165;170): 10; [170;175): 4. Tính x̄, Me, Q₁, Q₃, Mo.
  ```
  Giá trị đại diện:      152,5 ; 157,5 ; 162,5 ; 167,5 ; 172,5
  Tần số:                  4  ;  10   ;  12   ;  10   ;   4     (n = 40)
  Tần số tích luỹ:         4  ;  14   ;  26   ;  36   ;  40

  Số trung bình:
        x̄ = (4·152,5 + 10·157,5 + 12·162,5 + 10·167,5 + 4·172,5)/40
          = 6500/40 = 162,5 (cm)

  Trung vị: n/2 = 20; tần số tích luỹ đạt 20 lần đầu ở nhóm [160;165) (C = 14; n_m = 12)
        Me = 160 + ((20 − 14)/12)·5 = 160 + 2,5 = 162,5 (cm)

  Tứ phân vị thứ nhất: n/4 = 10 ⇒ nhóm [155;160) (C = 4; n_m = 10)
        Q₁ = 155 + ((10 − 4)/10)·5 = 155 + 3 = 158 (cm)

  Tứ phân vị thứ ba: 3n/4 = 30 ⇒ nhóm [165;170) (C = 26; n_m = 10)
        Q₃ = 165 + ((30 − 26)/10)·5 = 165 + 2 = 167 (cm)

  Mốt: nhóm có tần số lớn nhất là [160;165) với n_m = 12, n_{m−1} = 10, n_{m+1} = 10
        Mo = 160 + ((12 − 10)/((12 − 10) + (12 − 10)))·5 = 160 + 2,5 = 162,5 (cm)

  Vậy x̄ = Me = Mo = 162,5 cm; Q₁ = 158 cm; Q₃ = 167 cm.
  ```
- **Lỗi 1:** dùng **đầu mút** của nhóm thay cho giá trị đại diện cᵢ khi tính x̄ (lấy 150 thay vì 152,5).
- **Lỗi 2:** quên lập tần số tích luỹ nên chọn sai nhóm chứa Me/Q₁/Q₃, hoặc lấy C là tần số của **chính** nhóm đó thay vì tần số tích luỹ của nhóm **đứng trước**.

## T12.2. Phương sai và độ lệch chuẩn của mẫu số liệu ghép nhóm
- **Nhận dạng:** vẫn là bảng ghép nhóm nhưng đề hỏi "phương sai", "độ lệch chuẩn", "mẫu nào phân tán hơn".
- **Các bước:** (1) Tính cᵢ và x̄ như T12.1. (2) Tính từng nᵢ(cᵢ − x̄)² (hoặc dùng công thức rút gọn với ∑nᵢcᵢ²). (3) Chia tổng cho n được S². (4) Khai căn được S. (5) Kết luận kèm đơn vị.
- **Công thức nhanh:** S² = (∑nᵢ(cᵢ − x̄)²)/n = (∑nᵢcᵢ²)/n − x̄² · S = √(S²) · Ghép nhóm chỉ cho giá trị **xấp xỉ** của phương sai mẫu gốc.
- **Ví dụ.** Vẫn bảng chiều cao 40 học sinh lớp 11A ở T12.1 (x̄ = 162,5 cm). Tính phương sai và độ lệch chuẩn.
  ```
  cᵢ:              152,5   157,5   162,5   167,5   172,5
  nᵢ:                 4      10      12      10       4
  cᵢ − x̄:          −10      −5       0       5      10
  (cᵢ − x̄)²:       100      25       0      25     100
  nᵢ(cᵢ − x̄)²:     400     250       0     250     400

  Phương sai:
        S² = (400 + 250 + 0 + 250 + 400)/40 = 1300/40 = 32,5

  Độ lệch chuẩn:
        S = √32,5 ≈ 5,70 (cm)

  Vậy S² = 32,5 (cm²); S ≈ 5,70 cm.
  ```
- **Lỗi 1:** quên **nhân với tần số nᵢ** (chỉ cộng các (cᵢ − x̄)²) ⇒ S² nhỏ hơn nhiều lần.
- **Lỗi 2:** dùng công thức rút gọn nhưng viết S² = (∑nᵢcᵢ²)/n − (∑nᵢcᵢ)/n, tức quên **bình phương** số trung bình.

---

# THPT – XÁC SUẤT (lớp 10, 11, 12)

## T10.4. Quy tắc đếm: quy tắc cộng, quy tắc nhân
- **Nhận dạng:** đếm số cách thực hiện một công việc. **Cộng** khi công việc có nhiều **phương án rời nhau** ("hoặc", chọn 1 trong các nhóm). **Nhân** khi công việc gồm nhiều **công đoạn liên tiếp** ("và", chọn lần lượt).
- **Các bước:** (1) Xác định công việc cần đếm. (2) Hỏi: chia thành phương án (⇒ cộng) hay chia thành công đoạn (⇒ nhân)? (3) Với bài có **ràng buộc** (chữ số 0, số chẵn, vị trí đặc biệt) thì **chọn vị trí bị ràng buộc trước**. (4) Nhân/cộng các kết quả rồi kết luận.
- **Công thức nhanh:** Quy tắc cộng: m₁ + m₂ + … + mₖ (các phương án đôi một rời nhau) · Quy tắc nhân: m₁ · m₂ · … · mₖ (k công đoạn) · Đếm phần bù: (số cách không ràng buộc) − (số cách vi phạm).
- **Ví dụ.** Từ các chữ số 1; 2; 3; 4; 5; 6 lập được bao nhiêu số tự nhiên chẵn có ba chữ số **đôi một khác nhau**?
  ```
  Gọi số cần lập là abc (a ≠ 0 luôn thoả vì không có chữ số 0), các chữ số đôi một khác nhau.
  Số chẵn ⇒ chữ số c bị ràng buộc, chọn c trước.

  Công đoạn 1: chọn c ∈ {2; 4; 6}                     có 3 cách
  Công đoạn 2: chọn a khác c, từ 5 chữ số còn lại      có 5 cách
  Công đoạn 3: chọn b khác a và c, còn 4 chữ số        có 4 cách

  Theo quy tắc nhân, số các số lập được là:
        3 · 5 · 4 = 60 (số)

  Vậy lập được 60 số.
  ```
- **Lỗi 1:** chọn hàng trăm trước rồi mới xét điều kiện chẵn ⇒ số cách chọn hàng đơn vị **không cố định**, dẫn tới đếm sai.
- **Lỗi 2:** dùng nhầm quy tắc: các phương án **giao nhau** vẫn cứ cộng (đếm trùng), hoặc công đoạn nối tiếp lại đem cộng.

## T10.5. Hoán vị – chỉnh hợp – tổ hợp
- **Nhận dạng:** hỏi "có bao nhiêu cách…". **Có thứ tự + dùng hết n phần tử** → hoán vị. **Có thứ tự + chọn k trong n** (xếp chỗ, phân công chức vụ khác nhau) → chỉnh hợp. **Không thứ tự** (chọn nhóm, chọn ban đại diện ngang hàng) → tổ hợp.
- **Các bước:** (1) Xác định n và k. (2) Hỏi "đổi chỗ hai phần tử đã chọn có ra cách mới không?": có → chỉnh hợp/hoán vị; không → tổ hợp. (3) Áp công thức. (4) Bài nhiều điều kiện: chia trường hợp rời nhau rồi cộng, mỗi trường hợp dùng quy tắc nhân.
- **Công thức nhanh:** Pₙ = n! · Aₙᵏ = n!/(n − k)! · Cₙᵏ = n!/(k!·(n − k)!) · Aₙᵏ = k!·Cₙᵏ · Cₙᵏ = Cₙⁿ⁻ᵏ · Cₙ⁰ = Cₙⁿ = 1.
- **Ví dụ.** Tổ 1 lớp 10A có 10 học sinh. a) Có bao nhiêu cách xếp cả tổ thành một hàng dọc? b) Có bao nhiêu cách chọn 3 bạn làm tổ trưởng, tổ phó, thư kí? c) Có bao nhiêu cách chọn 3 bạn đi trực nhật?
  ```
  a) Xếp cả 10 bạn thành hàng: mỗi cách xếp là một hoán vị của 10 phần tử.
        P₁₀ = 10! = 3 628 800 (cách)

  b) Ba chức vụ khác nhau ⇒ có thứ tự, chọn 3 trong 10: chỉnh hợp.
        A₁₀³ = 10!/7! = 10 · 9 · 8 = 720 (cách)

  c) Ba bạn trực nhật ngang hàng nhau ⇒ không thứ tự: tổ hợp.
        C₁₀³ = (10 · 9 · 8)/(3 · 2 · 1) = 720/6 = 120 (cách)

  Vậy a) 3 628 800; b) 720; c) 120 cách.
  ```
- **Lỗi 1:** dùng chỉnh hợp cho bài **không phân biệt vai trò** (đếm 720 thay vì 120) — mỗi nhóm bị đếm lặp 3! = 6 lần.
- **Lỗi 2:** viết sai công thức Cₙᵏ = n!/(n − k)! (thiếu k! ở mẫu), hoặc bấm máy nhầm phím nCr với nPr.

## T10.6. Xác suất cổ điển (dùng tổ hợp để đếm)
- **Nhận dạng:** phép thử "lấy ngẫu nhiên đồng thời k vật từ n vật", "chọn ngẫu nhiên một nhóm k người"; các kết quả đồng khả năng, phải **đếm bằng tổ hợp**.
- **Các bước:** (1) Mô tả phép thử, tính n(Ω) (thường là Cₙᵏ). (2) Mô tả biến cố A bằng lời. (3) Đếm n(A) theo quy tắc nhân/cộng trên các tổ hợp. (4) P(A) = n(A)/n(Ω), rút gọn. (5) Với "ít nhất" nên dùng biến cố đối.
- **Công thức nhanh:** P(A) = n(A)/n(Ω) · Lấy đồng thời k trong n: n(Ω) = Cₙᵏ · Lấy a vật loại I và b vật loại II: C_{n₁}^a · C_{n₂}^b · P(Ā) = 1 − P(A) ("ít nhất một" ⇒ đối là "không có cái nào").
- **Ví dụ.** Một hộp có 6 viên bi đỏ và 4 viên bi xanh, cùng kích thước. Lấy ngẫu nhiên đồng thời 3 viên bi. Tính xác suất để: a) cả 3 viên đều đỏ; b) có ít nhất 1 viên xanh; c) có đúng 2 viên đỏ.
  ```
  Phép thử: lấy đồng thời 3 viên từ 10 viên bi, các cách lấy là đồng khả năng.
        n(Ω) = C₁₀³ = 120

  a) A: "cả 3 viên đều đỏ" — chọn 3 trong 6 bi đỏ:
        n(A) = C₆³ = 20   ⇒  P(A) = 20/120 = 1/6

  b) B: "có ít nhất 1 viên xanh". Biến cố đối B̄ chính là A nên
        P(B) = 1 − P(A) = 1 − 1/6 = 5/6

  c) C: "có đúng 2 viên đỏ" ⇒ chọn 2 bi đỏ và 1 bi xanh:
        n(C) = C₆² · C₄¹ = 15 · 4 = 60   ⇒  P(C) = 60/120 = 1/2

  Vậy P(A) = 1/6; P(B) = 5/6; P(C) = 1/2.
  ```
- **Lỗi 1:** lấy **đồng thời** nhưng lại đếm có thứ tự (dùng A₁₀³ cho n(Ω) mà n(A) lại tính bằng tổ hợp) ⇒ tử và mẫu không cùng cách đếm.
- **Lỗi 2:** với "đúng 2 viên đỏ" chỉ tính C₆² mà **quên chọn viên còn lại** phải là bi xanh (C₄¹), hoặc lại lấy C₆²·C₈¹ (đếm trùng viên đỏ).

## T11.1. Biến cố hợp, biến cố giao, biến cố xung khắc, biến cố độc lập
- **Nhận dạng:** đề dùng các từ "hoặc" (hợp A ∪ B), "và / cả hai" (giao A ∩ B), "không thể cùng xảy ra" (xung khắc), "hai phép thử riêng rẽ / hai người bắn độc lập" (độc lập). Thường cho P(A), P(B) và hỏi P(A ∪ B).
- **Các bước:** (1) Đặt tên biến cố A, B bằng lời rõ ràng. (2) Dịch câu hỏi sang A ∪ B, A ∩ B hay Ā. (3) Kiểm xung khắc (A ∩ B = ∅?) và độc lập (P(A ∩ B) = P(A)·P(B)?) — **không suy đoán**, phải có căn cứ. (4) Áp công thức phù hợp. (5) Kết luận.
- **Công thức nhanh:** P(A ∪ B) = P(A) + P(B) − P(A ∩ B) · A, B xung khắc ⇒ P(A ∪ B) = P(A) + P(B) · A, B độc lập ⇔ P(A ∩ B) = P(A)·P(B) · P(Ā) = 1 − P(A) · Xung khắc (và cùng có xác suất dương) thì **không** độc lập.
- **Ví dụ.** Lớp 11C có 40 học sinh, trong đó 25 em thích môn Toán, 20 em thích môn Vật lí và 10 em thích cả hai môn. Chọn ngẫu nhiên 1 học sinh. a) Tính xác suất em đó thích Toán hoặc Vật lí. b) Hai biến cố "thích Toán" và "thích Vật lí" có độc lập không?
  ```
  Gọi A: "học sinh được chọn thích Toán"; B: "học sinh được chọn thích Vật lí".
        P(A) = 25/40 = 5/8;  P(B) = 20/40 = 1/2;  P(A ∩ B) = 10/40 = 1/4

  a) Biến cố "thích Toán hoặc Vật lí" là A ∪ B:
        P(A ∪ B) = P(A) + P(B) − P(A ∩ B) = 5/8 + 1/2 − 1/4 = 7/8

  b) Ta có:
        P(A) · P(B) = 5/8 · 1/2 = 5/16 = 0,3125
        P(A ∩ B) = 1/4 = 0,25
        Vì P(A ∩ B) ≠ P(A)·P(B) nên A và B KHÔNG độc lập.

  Vậy P(A ∪ B) = 7/8 và hai biến cố không độc lập.
  ```
- **Lỗi 1:** cộng thẳng P(A) + P(B) = 45/40 > 1 vì tưởng hai biến cố xung khắc (thực ra có 10 em thích cả hai).
- **Lỗi 2:** kết luận "độc lập" chỉ vì hai biến cố **không xung khắc**, hoặc dùng P(A ∩ B) = P(A)·P(B) để **tính** khi chưa chứng minh được tính độc lập.

## T12.3. Xác suất có điều kiện và công thức nhân xác suất
- **Nhận dạng:** từ khoá "biết rằng đã xảy ra…", "trong số những người…", "lấy lần lượt không hoàn lại"; kí hiệu P(B|A).
- **Các bước:** (1) Đặt tên biến cố, xác định rõ đâu là **điều kiện** (đã biết) đâu là biến cố cần tính. (2) Nếu có bảng số liệu: P(B|A) = n(A ∩ B)/n(A). (3) Nếu là quá trình nhiều bước: dùng sơ đồ cây, xác suất nhánh sau chính là xác suất có điều kiện. (4) Nhân dọc theo nhánh để ra xác suất giao.
- **Công thức nhanh:** P(B|A) = P(A ∩ B)/P(A) với P(A) > 0 · P(A ∩ B) = P(A)·P(B|A) = P(B)·P(A|B) · A, B độc lập ⇔ P(B|A) = P(B) · P(B̄|A) = 1 − P(B|A).
- **Ví dụ.** Một hộp có 6 viên bi đỏ và 4 viên bi xanh. Lấy lần lượt 2 viên, **không hoàn lại**. a) Tính xác suất viên thứ hai là bi đỏ, biết viên thứ nhất là bi đỏ. b) Tính xác suất cả hai viên đều đỏ.
  ```
  Gọi A: "viên thứ nhất là bi đỏ"; B: "viên thứ hai là bi đỏ".

  a) Biết A đã xảy ra: trong hộp còn 9 viên, trong đó có 5 viên đỏ. Do đó
        P(B|A) = 5/9

  b) Ta có P(A) = 6/10 = 3/5. Theo công thức nhân xác suất:
        P(A ∩ B) = P(A) · P(B|A) = 3/5 · 5/9 = 15/45 = 1/3

  Vậy P(B|A) = 5/9 và P(A ∩ B) = 1/3.
  ```
- **Lỗi 1:** đảo điều kiện, tính P(A|B) rồi trả lời cho P(B|A) (hai số này nói chung khác nhau).
- **Lỗi 2:** lấy không hoàn lại nhưng vẫn giữ mẫu số 10 ở lần rút thứ hai (viết P(B|A) = 5/10), tức xử lí như có hoàn lại.

## T12.4. Công thức xác suất toàn phần và công thức Bayes
- **Nhận dạng:** tổng thể được **chia thành các nhóm** (hai phân xưởng, hai hộp, nhóm tiêm/không tiêm) với tỉ lệ cho trước, mỗi nhóm có một tỉ lệ đặc trưng. Hỏi "tỉ lệ chung" → toàn phần; hỏi "biết kết quả rồi, xác suất thuộc nhóm nào" → Bayes (xác suất "ngược").
- **Các bước:** (1) Đặt A₁, A₂ là các nhóm (A₁ ∪ A₂ = Ω, A₁ ∩ A₂ = ∅), B là biến cố quan tâm. (2) Ghi P(A₁), P(A₂), P(B|A₁), P(B|A₂) — vẽ sơ đồ cây. (3) Toàn phần: nhân dọc theo từng nhánh rồi cộng. (4) Bayes: lấy nhánh cần tìm chia cho tổng vừa được. (5) Kết luận, đổi ra phần trăm nếu đề dùng %.
- **Công thức nhanh:** P(B) = P(A₁)·P(B|A₁) + P(A₂)·P(B|A₂) · P(A₁|B) = P(A₁)·P(B|A₁)/P(B) · Tổng các P(Aᵢ|B) bằng 1 · Mở rộng cho k nhóm: P(B) = ∑ P(Aᵢ)·P(B|Aᵢ).
- **Ví dụ.** Một nhà máy có hai phân xưởng. Phân xưởng I làm 60% tổng sản phẩm với tỉ lệ phế phẩm 2%; phân xưởng II làm 40% với tỉ lệ phế phẩm 5%. Lấy ngẫu nhiên 1 sản phẩm của nhà máy. a) Tính xác suất lấy được phế phẩm. b) Biết sản phẩm lấy ra là phế phẩm, tính xác suất nó do phân xưởng I sản xuất.
  ```
  Gọi A₁: "sản phẩm do phân xưởng I làm"; A₂: "do phân xưởng II làm";
      B:  "sản phẩm là phế phẩm".
  A₁, A₂ xung khắc và A₁ ∪ A₂ = Ω, với
        P(A₁) = 0,6;  P(A₂) = 0,4;  P(B|A₁) = 0,02;  P(B|A₂) = 0,05

  a) Theo công thức xác suất toàn phần:
        P(B) = 0,6 · 0,02 + 0,4 · 0,05
             = 0,012 + 0,02 = 0,032   (tức 3,2%)

  b) Theo công thức Bayes:
        P(A₁|B) = (0,6 · 0,02)/0,032 = 0,012/0,032 = 3/8 = 0,375

  Vậy P(B) = 3,2% và P(A₁|B) = 0,375 = 37,5%.
  ```
- **Lỗi 1:** cộng thẳng hai tỉ lệ phế phẩm (0,02 + 0,05) hoặc lấy trung bình cộng, **quên nhân trọng số** P(Aᵢ).
- **Lỗi 2:** trả lời P(A₁|B) = P(B|A₁) = 0,02 — nhầm chiều điều kiện; hoặc chia cho P(A₁) thay vì chia cho P(B).

---

# SƠ LƯỢC ĐẠI HỌC

> **Vượt chương trình phổ thông – chỉ dùng khi ôn thi ĐH/dạy nâng cao.** Không đưa các dạng U.4 – U.7 vào
> bài kiểm tra định kì THPT. Khi dạy, luôn nói rõ đây là phần đọc thêm và nêu trước các bảng tra cần dùng
> (bảng Φ(z), giá trị tới hạn z_{α/2}).

## U.4. Biến ngẫu nhiên rời rạc: bảng phân phối, kì vọng, phương sai
- **Nhận dạng:** đại lượng X nhận **hữu hạn giá trị** kèm xác suất tương ứng; đề hỏi "lập bảng phân phối xác suất", "tính kì vọng / phương sai / độ lệch chuẩn", "trung bình mỗi lần được bao nhiêu".
- **Các bước:** (1) Liệt kê tập giá trị của X. (2) Tính xác suất từng giá trị, lập bảng. (3) **Kiểm ∑pᵢ = 1**. (4) E(X) = ∑xᵢpᵢ. (5) Tính E(X²) = ∑xᵢ²pᵢ rồi V(X) = E(X²) − [E(X)]², σ(X) = √(V(X)).
- **Công thức nhanh:** ∑pᵢ = 1 · E(X) = ∑xᵢpᵢ · V(X) = ∑(xᵢ − E(X))²pᵢ = E(X²) − [E(X)]² · σ(X) = √(V(X)) · E(aX + b) = a·E(X) + b · V(aX + b) = a²·V(X).
- **Ví dụ.** Gọi X là số khách vào một quầy sách trong một phút, có bảng phân phối xác suất: X = 1 với p = 0,2; X = 2 với p = 0,5; X = 3 với p = 0,3. Tính E(X), V(X), σ(X).
  ```
  Bảng phân phối xác suất:
        X    |  1    2    3
        P    | 0,2  0,5  0,3
  Kiểm tra: 0,2 + 0,5 + 0,3 = 1  (hợp lệ)

  Kì vọng:
        E(X) = 1·0,2 + 2·0,5 + 3·0,3 = 0,2 + 1 + 0,9 = 2,1

  Mô men bậc hai:
        E(X²) = 1²·0,2 + 2²·0,5 + 3²·0,3 = 0,2 + 2 + 2,7 = 4,9

  Phương sai:
        V(X) = E(X²) − [E(X)]² = 4,9 − 2,1² = 4,9 − 4,41 = 0,49

  Độ lệch chuẩn:
        σ(X) = √0,49 = 0,7

  Vậy E(X) = 2,1 khách; V(X) = 0,49; σ(X) = 0,7.
  ```
- **Lỗi 1:** lập bảng mà tổng xác suất khác 1 vẫn tính tiếp (thường sót một giá trị của X).
- **Lỗi 2:** tính V(X) = E(X²) − E(X) (quên bình phương kì vọng), hoặc lấy V(X) = [E(X)]² − E(X²) ra số âm mà không nghi ngờ.

## U.5. Phân phối nhị thức và phân phối chuẩn
- **Nhận dạng:** **Nhị thức**: n phép thử độc lập giống nhau, mỗi phép thử chỉ "thành công/thất bại" với xác suất p không đổi; hỏi "đúng k lần", "ít nhất 1 lần". **Chuẩn**: đại lượng đo liên tục (chiều cao, khối lượng, thời gian) và đề cho "tuân theo phân phối chuẩn N(μ; σ²)".
- **Các bước:** *Nhị thức*: (1) Xác định n, p. (2) Áp công thức P(X = k). (3) "Ít nhất một" ⇒ 1 − P(X = 0). *Chuẩn*: (1) Chuẩn hoá z = (x − μ)/σ. (2) Đổi câu hỏi về Φ(z). (3) Tra bảng, dùng Φ(−z) = 1 − Φ(z).
- **Công thức nhanh:** X ~ B(n; p): P(X = k) = Cₙᵏ·pᵏ·(1 − p)ⁿ⁻ᵏ, E(X) = np, V(X) = np(1 − p) · X ~ N(μ; σ²): P(a < X < b) = Φ((b − μ)/σ) − Φ((a − μ)/σ) · Quy tắc 68 – 95 – 99,7 cho các khoảng μ ± σ, μ ± 2σ, μ ± 3σ.
- **Ví dụ.** a) Một học sinh làm 5 câu trắc nghiệm độc lập, xác suất đúng mỗi câu là 0,4. Gọi X là số câu đúng. Tính P(X = 2), E(X), V(X). b) Chiều cao học sinh khối 12 tuân theo N(165; 5²) (cm). Tính tỉ lệ học sinh cao từ 160 cm đến 170 cm.
  ```
  a) X ~ B(5; 0,4).
        P(X = 2) = C₅² · 0,4² · 0,6³ = 10 · 0,16 · 0,216 = 0,3456
        E(X) = 5 · 0,4 = 2 (câu)
        V(X) = 5 · 0,4 · 0,6 = 1,2

  b) X ~ N(165; 5²) nên μ = 165; σ = 5. Chuẩn hoá:
        z₁ = (160 − 165)/5 = −1;   z₂ = (170 − 165)/5 = 1
        P(160 < X < 170) = Φ(1) − Φ(−1) = 2Φ(1) − 1
                         = 2 · 0,8413 − 1 = 0,6826 ≈ 68,3%

  Vậy P(X = 2) = 0,3456; E(X) = 2; V(X) = 1,2 và khoảng 68,3% học sinh
  cao từ 160 cm đến 170 cm.
  ```
- **Lỗi 1:** quên hệ số tổ hợp Cₙᵏ (viết P(X = 2) = 0,4²·0,6³ = 0,03456), tức chỉ đếm **một** thứ tự thành công.
- **Lỗi 2:** với phân phối chuẩn dùng nhầm **phương sai σ² = 5** thay vì σ = 5 khi chuẩn hoá; hoặc quên Φ(−z) = 1 − Φ(z) nên tra bảng ra số âm.

## U.6. Ước lượng khoảng cho trung bình
- **Nhận dạng:** đề cho **mẫu** (n, x̄, s hoặc σ) và yêu cầu "ước lượng trung bình của tổng thể với độ tin cậy 95%", "tìm khoảng tin cậy".
- **Các bước:** (1) Ghi n, x̄, độ lệch chuẩn dùng để tính. (2) Đổi độ tin cậy 1 − α ra z_{α/2} (95% ⇒ 1,96; 99% ⇒ 2,576). (3) Tính sai số biên ε = z_{α/2}·s/√n. (4) Viết khoảng (x̄ − ε; x̄ + ε). (5) Phát biểu kết luận đúng nghĩa: khoảng này chứa μ với độ tin cậy đã cho.
- **Công thức nhanh:** ε = z_{α/2}·s/√n · Khoảng tin cậy: (x̄ − ε; x̄ + ε) · z₀,₉₇₅ = 1,96 (95%); z₀,₉₉₅ = 2,576 (99%) · Muốn ε giảm một nửa thì n phải **tăng gấp 4** · n < 30 và σ chưa biết ⇒ thay z bằng t_{n−1}.
- **Ví dụ.** Đo chiều cao 100 học sinh lớp 12 của một trường được x̄ = 165 cm, s = 5 cm. Hãy ước lượng chiều cao trung bình của học sinh lớp 12 toàn trường với độ tin cậy 95%.
  ```
  n = 100;  x̄ = 165;  s = 5;  độ tin cậy 95% ⇒ α = 0,05 ⇒ z_{α/2} = 1,96

  Sai số chuẩn:
        s/√n = 5/√100 = 5/10 = 0,5

  Sai số biên:
        ε = 1,96 · 0,5 = 0,98 (cm)

  Khoảng tin cậy 95% cho μ:
        (165 − 0,98 ; 165 + 0,98) = (164,02 ; 165,98)

  Kết luận: với độ tin cậy 95%, chiều cao trung bình của học sinh lớp 12
  toàn trường nằm trong khoảng từ 164,02 cm đến 165,98 cm.
  ```
- **Lỗi 1:** quên chia cho √n (lấy ε = 1,96 · 5 = 9,8) ⇒ khoảng rộng gấp 10 lần.
- **Lỗi 2:** phát biểu sai ý nghĩa: "xác suất để μ nằm trong khoảng là 95%" áp cho **một khoảng cụ thể** — cách nói đúng là *độ tin cậy* 95% của quy trình ước lượng.

## U.7. Kiểm định giả thuyết về trung bình
- **Nhận dạng:** đề nêu một **giá trị công bố** (nhà sản xuất ghi 50 kg/bao, quảng cáo tuổi thọ 1000 giờ) rồi cho số liệu mẫu và hỏi "có thể chấp nhận / lời công bố có đúng không, ở mức ý nghĩa 5%".
- **Các bước:** (1) Đặt H₀: μ = μ₀ và H₁ (≠, > hoặc <). (2) Ghi n, x̄, s, mức ý nghĩa α. (3) Tính thống kê kiểm định z. (4) So |z| với giá trị tới hạn z_{α/2} (hai phía) hoặc tính p-value. (5) Kết luận: bác bỏ H₀ hay chưa đủ cơ sở bác bỏ — **diễn đạt lại theo ngữ cảnh bài toán**.
- **Công thức nhanh:** z = (x̄ − μ₀)/(s/√n) · Hai phía, α = 0,05: bác bỏ H₀ khi |z| > 1,96 · Một phía, α = 0,05: bác bỏ khi |z| > 1,645 · p-value (hai phía) = 2·(1 − Φ(|z|)); p-value < α ⇒ bác bỏ H₀ · n < 30, σ chưa biết ⇒ dùng thống kê t với n − 1 bậc tự do.
- **Ví dụ.** Nhà máy công bố mỗi bao gạo nặng trung bình 50 kg. Cân ngẫu nhiên 36 bao được x̄ = 49,4 kg và s = 1,8 kg. Với mức ý nghĩa 5%, lời công bố của nhà máy có đáng tin không?
  ```
  Giả thuyết:
        H₀: μ = 50   (lời công bố đúng)
        H₁: μ ≠ 50   (kiểm định hai phía)
  Số liệu: n = 36;  x̄ = 49,4;  s = 1,8;  α = 0,05

  Thống kê kiểm định:
        s/√n = 1,8/√36 = 1,8/6 = 0,3
        z = (49,4 − 50)/0,3 = −0,6/0,3 = −2

  So sánh: |z| = 2 > z₀,₉₇₅ = 1,96  ⇒ bác bỏ H₀.
  (p-value = 2·(1 − Φ(2)) = 2 · 0,0228 = 0,0455 < 0,05, cùng kết luận.)

  Kết luận: với mức ý nghĩa 5%, có cơ sở bác bỏ H₀; khối lượng trung bình
  mỗi bao gạo thực tế nhỏ hơn 50 kg, lời công bố của nhà máy chưa đáng tin.
  ```
- **Lỗi 1:** đặt ngược giả thuyết (H₀ chứa dấu ≠) — H₀ **luôn** là giả thuyết đẳng thức μ = μ₀.
- **Lỗi 2:** khi không bác bỏ được H₀ thì kết luận "đã chứng minh μ = 50"; đúng phải là "chưa đủ cơ sở bác bỏ H₀ ở mức ý nghĩa α".

---

Đã kiểm 20 ví dụ bằng sympy.
