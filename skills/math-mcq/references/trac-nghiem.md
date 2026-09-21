# Kỹ thuật soạn câu trắc nghiệm Toán

Tài liệu này chỉ nói về **cách viết câu hỏi**. Bốn mức độ NB/TH/VD/VDC, luật Đúng/Sai 4 ý,
luật Trả lời ngắn, thang chấm và cấu trúc đề: xem `../../math-worksheet/references/dinh-dang-de.md`.
Ngữ cảnh, tên nhân vật, số liệu thật: `../../math-knowledge/references/ngu-canh.md`.
Các trường JSON (`options`, `statements`, `answer`, `solution`, `check`, `level`, `source`):
`../../howls-core/references/schema.md`.

## 1. Ba định dạng và khi nào dùng

| Định dạng | `kind` | Cấu trúc | Đo được gì | Thời gian/câu |
|---|---|---|---|---|
| 4 phương án, 1 đúng | `mcq` | 1 stem + `options` (đúng 4) + `answer` là chữ cái | Nhận dạng, tính nhanh, phát hiện lỗi sai | 1–1,5 phút (NB/TH), 2–3 phút (VD) |
| Đúng/Sai 4 ý | `truefalse` | 1 ngữ cảnh chung + `statements` (đúng 4 ý, mỗi ý Đ hoặc S) | Nhiều mức trong một câu, chặn đoán mò | 3–4 phút cả câu |
| Trả lời ngắn | `fill` | 1 stem + `answer` là **một số duy nhất** | Kết quả cuối, chặn thử ngược đáp án | 2–4 phút |

Chọn theo cấp:

| Cấp | Định dạng dùng | Lý do |
|---|---|---|
| Lớp 1–5 | Chỉ 4 phương án | Học sinh chưa quen ký hiệu Đ/S theo ý; đề tiểu học vẫn theo mẫu cũ |
| Lớp 6–9 | 4 phương án + Đúng/Sai 4 ý | Cấu trúc đề mới của THCS đã có phần Đúng/Sai |
| Lớp 10–12 | Đủ 3 phần, theo đề tốt nghiệp THPT 2025 | Phần I trắc nghiệm 4 phương án, Phần II Đúng/Sai, Phần III trả lời ngắn |

Với THPT, giữ đúng trật tự ba phần như đề tốt nghiệp: dễ → khó theo phần, không trộn lẫn.

## 2. Phương án nhiễu: mỗi nhiễu là **một lỗi có tên**

Nguyên tắc gốc: nhiễu không phải số bịa cho khác đáp án, mà là **kết quả thật mà học sinh thu được
khi mắc một lỗi cụ thể**. Nhờ vậy, thầy nhìn học sinh chọn B là biết em sai ở đâu.

Sáu họ lỗi hay dùng: quên đổi đơn vị · cộng thay trừ (hoặc lấy nhầm số phần) · sai dấu khi chuyển vế ·
quên điều kiện · dùng công thức của dạng khác · đảo tử–mẫu.

| Dạng toán | Đáp án đúng | Nhiễu 1 | Nhiễu 2 | Nhiễu 3 |
|---|---|---|---|---|
| Tổng – tỉ (tổng 48, tỉ 1:3, hỏi số lớn) | 48:4×3 = 36 | 12 — trả lời **nhầm đại lượng** (số bé) | 16 — chia cho **3 thay vì 4** (quên +1 phần) | 144 — **nhân** tổng với 3 |
| Chuyển động (s = 120 km, t = 2 giờ 30 phút) | 48 km/giờ | 60 — **không đổi** 2 giờ 30 phút, chia cho 2 | 300 — nhân **s × t** thay vì chia | 0,02 — **đảo** t : s |
| Tỉ số phần trăm (18/40) | 45% | 22,2% — **đảo tử–mẫu** (40/18) | 0,45% — quên **nhân 100** | 55% — lấy **phần còn lại** |
| Tìm x (3x − 7 = 20) | x = 9 | x = 13/3 — **cộng thay trừ** khi chuyển vế | x = 27 — quên **chia cho 3** | x = −9 — **sai dấu** kết quả |
| PT bậc hai (x² − 5x + 6 = 0, hỏi x₁ + x₂) | 5 | −5 — quên **dấu −b/a** | 6 — lấy **tích** thay tổng | 1 — lấy **hiệu** hai nghiệm |
| Đạo hàm (y = (2x+1)³) | 6(2x+1)² | 3(2x+1)² — quên **nhân đạo hàm trong** | 6(2x+1)³ — sai **bậc** | (2x+1)²·2 chia 3 — dùng công thức **nguyên hàm** |
| Xác suất (2 lần tung, đúng 1 mặt sấp) | 1/2 | 1/4 — quên **hai trường hợp** SN và NS | 3/4 — lấy **biến cố đối** nhầm | 1/3 — đếm **không gian mẫu** thiếu |

Kiểm nhanh trước khi chốt bộ nhiễu:

- Mỗi nhiễu **phải giải thích được bằng một câu** ("đây là kết quả nếu quên đổi phút ra giờ"). Không giải thích được ⇒ bỏ.
- Không có hai nhiễu cùng một lỗi (thừa), không có nhiễu **cũng đúng** (nguy hiểm nhất — kiểm bằng `check`).
- Không có nhiễu vô lý về độ lớn (đáp án 48 km/giờ mà nhiễu 4800 km/giờ ⇒ học sinh loại ngay, câu mất giá trị).

Trong `solution` của câu MCQ **bắt buộc ghi vì sao từng nhiễu sai** — đây là phần thầy dùng để chữa bài,
không phải phần trang trí. Khuôn mẫu một dòng theo **nội dung phương án, không theo chữ cái**: `Phương án 12 sai: <lỗi> ⇒ <kết quả sai>.` — vì script hoán vị phương án khác nhau giữa các mã đề, chữ cái trong lời giải sẽ sai ở mã khác.

## 3. Quy tắc hình thức

| Quy tắc | Vì sao |
|---|---|
| 4 phương án **cùng loại, cùng đơn vị, độ dài xấp xỉ nhau** | Phương án dài hơn hẳn thường là đáp án ⇒ lộ bài |
| Là số thì viết tăng dần trong JSON nhưng **không** đặt `fixed_options` (script xáo để hai mã khác nhau và cân bằng A/B/C/D; thứ tự tăng dần không phải yêu cầu) | Học sinh đọc nhanh hơn; xáo dãy tăng dần sẽ mất tính tự nhiên |
| Không "Tất cả các đáp án trên" / "Không có đáp án nào" | Không xáo được, và biến câu 1 đáp án thành câu suy luận về đề |
| Không phủ định kép ("Khẳng định nào **không** phải là **không** đúng") | Đo khả năng đọc chứ không đo toán |
| Một câu hỏi = một ý | Học sinh sai một nửa vẫn bị 0 điểm ⇒ không đo được gì |
| Stem đủ dữ kiện, đọc xong biết phải tính gì | Không được để dữ kiện nằm rải trong các phương án |
| Không dùng từ tuyệt đối ("luôn luôn", "không bao giờ") trừ khi đó chính là điểm kiểm tra | Học sinh mẹo vặt loại ngay các phương án đó |
| Trả lời ngắn: ghi rõ quy ước làm tròn ngay trong stem | VD "(làm tròn đến hàng phần trăm)" ⇒ 0,7990… ghi **0,80** |

## 4. Cân bằng đáp án A/B/C/D

Mục tiêu trong một đề N câu: mỗi chữ cái xuất hiện ≈ N/4 (đề 20 câu: 5–5–5–5, lệch tối đa ±1);
**không để 3 câu liên tiếp cùng chữ cái**. Lý do: học sinh tô lụi theo cột vẫn được điểm nếu đề lệch.

**Không phải lo phân bố khi viết JSON.** `scripts/build_docx.py` tự cân bằng bằng cách **hoán vị thứ tự
4 phương án** rồi cập nhật lại `answer` cho khớp — nội dung câu và nội dung từng phương án giữ nguyên,
kể cả câu lấy từ đề mẫu (hoán vị vị trí không làm sai lệch câu mẫu). Ngoại lệ duy nhất:
câu có `fixed_options: true` (phương án tham chiếu nhau kiểu "Cả A và B" — nên viết lại để tránh) — script bỏ qua, giữ nguyên thứ tự. Giữ số câu khoá ≤ 1–2 mỗi đề; khoá nhiều làm hai mã giống nhau và lệch phân bố.

Vì vậy khi soạn: chỉ cần **`answer` đúng với `options` đang viết**, không cần đếm A/B/C/D.
Muốn tự kiểm sau khi build: đọc bảng đáp án trong file `_DAP_AN.docx`.

## 5. Câu lấy từ tài liệu / đề mẫu / SGK

| Việc | Cách làm |
|---|---|
| Câu từ tài liệu, đề mẫu | **Giữ nguyên văn** stem và cả 4 phương án — không sửa số, không "làm đẹp" câu chữ. `"source": "mau"` và `"source_ref": "<tên file/sách> – Câu N"` |
| Câu từ SGK | Giữ **dạng, cách hỏi, ngữ cảnh**; **chỉ thay số**, rồi **dựng lại cả 4 phương án** theo số mới (3 nhiễu vẫn là 3 lỗi thật của học sinh). `"source": "moi"` và `"source_ref": "SGK <bộ> <lớp> – tr. N – Bài X (đã thay số)"`. Thầy bảo giữ nguyên câu SGK ⇒ xử như câu đề mẫu |
| Lời giải | **Vẫn phải tự giải lại** và viết `solution`, `check` như câu mới — kể cả câu SGK đã thay số |
| Câu mẫu lỗi | Nếu giải ra **2 đáp án đúng**, **không đáp án nào đúng**, hoặc thiếu dữ kiện ⇒ **báo cho người dùng**, nêu rõ câu nào sai ở đâu. **Không tự sửa im lặng** |
| Câu bổ sung | Thiếu mức độ hoặc thiếu dạng ⇒ lấy câu SGK thay số trước, tự soạn sau; cả hai dùng `"source": "moi"` |

## 6. Ma trận mức độ mẫu

| Số câu | NB | TH | VD | VDC | Thời gian làm bài |
|---|---|---|---|---|---|
| 10 | 4 | 3 | 2 | 1 | 15 phút |
| 15 | 6 | 5 | 3 | 1 | 20–25 phút |
| 20 | 8 | 6 | 4 | 2 | 30–35 phút |

Đề THPT có đủ 3 phần (theo đề tốt nghiệp 2025), quy đổi thời gian: mỗi câu 4 phương án 1,5 phút;
mỗi câu Đúng/Sai 4 ý tính bằng 3 câu thường; mỗi câu trả lời ngắn tính bằng 2 câu thường.
Cộng thêm 5 phút đọc đề và tô đáp án.

## 7. Bốn ví dụ JSON

**(a) Tiểu học — 4 phương án** (lớp 5, tổng – tỉ):

```json
{ "level": "TH", "source": "moi", "unit": "Tìm hai số khi biết tổng và tỉ số",
  "text": "Hai tổ của lớp 5A trồng được 48 cây trong vườn trường. Số cây tổ 1 trồng được bằng 1/3 số cây tổ 2. Hỏi tổ 2 trồng được bao nhiêu cây?",
  "options": ["12 cây", "16 cây", "36 cây", "144 cây"],
  "answer": "C",
  "solution": "Tổng số phần bằng nhau: 1 + 3 = 4 (phần). Tổ 2 trồng được 48 : 4 × 3 = 36 (cây). Phương án 12 sai: trả lời nhầm sang số cây tổ 1 (48 : 4 × 1 = 12). Phương án 16 sai: chia cho 3 thay vì 4, tức quên cộng phần của tổ 1. Phương án 144 sai: nhân tổng với 3 thay vì chia cho tổng số phần.",
  "check": "48/(1+3)*3 == 36" }
```

**(b) Lớp 8 — Đúng/Sai 4 ý** (một ngữ cảnh, 4 ý leo mức NB → VDC, 3Đ–1S):

```json
{ "level": "VD", "source": "moi", "unit": "Giải bài toán bằng cách lập phương trình",
  "text": "Bác Ba có một mảnh đất hình chữ nhật chu vi 68 m, chiều dài hơn chiều rộng 10 m.",
  "statements": [
    { "text": "Nửa chu vi mảnh đất là 34 m.", "answer": true },
    { "text": "Gọi chiều rộng là x (m, x > 0) thì ta có phương trình x + (x + 10) = 34.", "answer": true },
    { "text": "Chiều rộng mảnh đất là 12 m.", "answer": true },
    { "text": "Diện tích mảnh đất là 240 m².", "answer": false } ],
  "solution": "a) Đ: 68 : 2 = 34 (m). b) Đ: chiều dài là x + 10, tổng hai kích thước bằng nửa chu vi. c) Đ: 2x + 10 = 34 ⇒ x = 12; chiều dài 22 m. d) S: 12 × 22 = 264 m²; con số 240 là kết quả nếu lấy nhầm chiều dài bằng 20 m (cộng 10 vào nửa chu vi rồi chia đôi sai).",
  "check": "x + (x+10) = 34 ; x=12" }
```

**(c) Lớp 12 — trả lời ngắn** (`kind: "fill"`, đáp án là một số nguyên):

```json
{ "level": "VD", "source": "moi", "unit": "Ứng dụng GTLN – GTNN",
  "text": "Từ một tấm bìa hình vuông cạnh 12 cm, người ta cắt bỏ bốn hình vuông bằng nhau ở bốn góc rồi gấp lên thành một chiếc hộp không nắp. Thể tích lớn nhất của hộp bằng bao nhiêu xăng-ti-mét khối? (không cần ghi đơn vị)",
  "answer": "128",
  "solution": ["Gọi cạnh hình vuông cắt bỏ là x (cm), 0 < x < 6.", "  V(x) = x(12 − 2x)²", "  V'(x) = (12 − 2x)(12 − 6x) = 0 ⇒ x = 2 (loại x = 6)", "V(2) = 2 · 8² = 128 (cm³).", "Đáp số: 128."],
  "check": "2*(12-2*2)^2 == 128" }
```

**(d) Câu lấy từ đề mẫu** (giữ nguyên văn, ghi nguồn, vẫn giải lại):

```json
{ "level": "TH", "source": "mau", "source_ref": "de-cuoi-ki-1-lop-9.docx – Câu 7",
  "unit": "Hệ thức lượng trong tam giác vuông",
  "text": "Cho tam giác ABC vuông tại A, AB = 6 cm, AC = 8 cm, đường cao AH. Độ dài AH bằng:",
  "options": ["3,6 cm", "4,8 cm", "5 cm", "10 cm"],
  "answer": "B",
  "solution": "BC = √(6² + 8²) = 10 cm; AH · BC = AB · AC ⇒ AH = 6 · 8 : 10 = 4,8 cm. Phương án 3,6 cm sai: đó là BH = 6² : 10. Phương án 5 cm sai: nhầm đường cao với trung tuyến AM = BC : 2. Phương án 10 cm sai: trả lời nhầm sang cạnh huyền BC.",
  "check": "6*8/10 == 4.8" }
```

Ghi chú ví dụ (d): phương án là dãy số nhưng vẫn để script hoán vị (không `fixed_options`)
câu này khi cân bằng A/B/C/D, và bù phân bố ở các câu khác.
