# Khung đề luyện và phiếu bài tập Tin học

Hai tài liệu bài tập của bộ 7 file: `4_DE_LUYEN.docx` (kèm `4_DE_LUYEN_DAP_AN.docx`) và `5_PHIEU_BT.docx`
(kèm `5_PHIEU_BT_DAP_AN.docx`). Cả hai dựng bằng `howls-core/scripts/build_docx.py`, JSON mẫu đầy đủ
ở `assets/samples/de_luyen_scratch.json` và `assets/samples/phieu_bt_scratch.json` (Scratch 1.1 — Bài 1).

Mọi câu hỏi và bài tập chỉ được dùng khối lệnh / hàm **đã dạy ở phần III giáo án cùng bài**.
Bài nào học sinh chưa được xem demo thì không được xuất hiện ở đề và phiếu.

## 1. Đề luyện — `doc_type: "exam"`

Đầu đề: tên bài · thời gian · dòng Họ tên/Trường/Điểm (không có dòng môn). Rồi
**PHẦN A. TRẮC NGHIỆM (4 điểm)** 16 câu × 0,25 → **PHẦN B. THỰC HÀNH (6 điểm)** 3 bài × 2,
làm trên máy → `--------- HẾT ---------`. Đáp án tách file riêng `4_DE_LUYEN_DAP_AN.docx`
(bảng đáp án · thang điểm · bảng phân bố nội dung · barem thực hành).

Khoá JSON bắt buộc và lý do:

| Khoá | Giá trị | Vì sao |
|---|---|---|
| `doc_type` | `"exam"` | Sinh khối tiêu đề đề kiểm tra, nhãn `Bài 1 (2đ):`, dòng `--------- HẾT ---------` |
| `exam_codes` | `["01"]` | Một mã duy nhất. Script không xáo câu, không xáo phương án, **không in "Mã đề" ở đầu đề** và ghi ra đúng tên file không hậu tố `_DE_01` |
| *(không có)* `exam_code` | — | Có khoá này thì "Mã đề 01" hiện lên đầu đề. Mặc định một mã không dùng mã đề nên bỏ hẳn khoá |
| `answers` | `"separate"` (hoặc bỏ trống) | Mặc định của package: tách đáp án ra file riêng `4_DE_LUYEN_DAP_AN.docx` (xem `quy-cach-tai-lieu.md §Mặc định answers: separate`) |
| `points_each` (phần A) | `0.25` | Script tự sinh dòng *Chọn chữ cái đứng trước câu trả lời đúng nhất (16 câu × 0,25 điểm = 4 điểm).* — không gõ tay, không lệch tổng |
| `points` (mỗi bài phần B) | `2` | Nhãn in `Bài 1 (2đ):`; 3 bài × 2 = 6 điểm |
| `space` (mỗi bài phần B) | `0` | Học sinh làm trên máy, không viết ra giấy. Bỏ khoá này thì script tự chừa 6 dòng chấm `……` vô nghĩa cho bài thực hành |
| `student_line` | `true` | Dòng Họ tên · Trường · Điểm |
| `instructions` | 1 dòng | Nói rõ phần A làm giấy, phần B làm máy rồi gọi giáo viên chấm tại chỗ |
| `scoring` | chuỗi | In ở phần đáp án; ghi đủ 4 + 6 = 10 điểm |
| `unit`, `level` | mỗi câu TN | Dựng bảng "Phân bố nội dung" trong đáp án. Chỉ gắn cho 16 câu trắc nghiệm — gắn thêm cho bài thực hành thì bảng trộn "Câu" với "Bài", đọc rối |
| `balance_mcq` | bỏ trống | Mặc định `true`: script tự hoán vị phương án cho đáp án rải đều A/B/C/D. Cứ viết đáp án đúng ở vị trí nào cũng được |

### Phân bổ 16 câu

Một bài = đúng 3 kiến thức chính (KT1 · KT2 · KT3 ở phần I giáo án) ⇒ mỗi kiến thức 5–6 câu.
Trong mỗi kiến thức leo mức: nhận biết thao tác → hiểu → vận dụng.

| Mức | Hỏi cái gì | Ví dụ (Scratch bài 1) |
|---|---|---|
| NB (~8 câu) | Gọi tên vùng màn hình, nút, khối lệnh; nhớ thao tác đã demo | *Sân khấu (Stage) trong Scratch là gì?* |
| TH (~6 câu) | Vì sao dùng khối này mà không dùng khối kia; phân biệt hai khối gần giống nhau | *Khối nào giúp mèo đi MƯỢT để thấy cả đường đi?* (lướt ≠ đi tới) |
| VD (~2 câu) | Đọc tình huống trên máy rồi đoán nguyên nhân / đoán kết quả chạy | *Bấm cờ xanh mà mèo không nhúc nhích. Nguyên nhân thường gặp nhất là gì?* |

Không hỏi mẹo chữ nghĩa, không hỏi năm ra đời phần mềm, không hỏi định nghĩa học thuộc lòng.

### Phương án nhiễu cho Tin học

Ba phương án sai phải là **lỗi thật học sinh mắc khi ngồi máy**, không phải chữ bịa cho đủ bốn ô:

- Nhầm hai vùng màn hình cho nhau (sân khấu ↔ vùng lắp lệnh).
- Nhầm hai khối gần giống (`đi tới` ↔ `lướt`, `nói` ↔ `bắt đầu âm thanh`).
- Đổ lỗi cho máy: "máy tính bị hỏng", "robot cố tình phá" — chính là câu học sinh hay nói.
- Thao tác sai quen tay: nhấn Space để xoá khối, tắt máy mở lại khi lắp nhầm nhân vật.
- Tên tệp máy tự đặt: `project 1.sb3`, `Untitled.sb3`, `aaaa.sb3`.

Lời giải `solution` viết theo **nội dung** phương án, không nhắc chữ cái A/B/C/D — script hoán vị
phương án nên chữ cái sẽ đổi (build_docx in cảnh báo nếu lỡ nhắc).

### Barem bài thực hành

`parts` là các yêu cầu a) b) c) d) — mỗi ý một thao tác quan sát được. `solution` là barem chấm
theo ý, mỗi dòng một mức điểm, **cộng đúng 2,0**:

```json
"solution": [
  "Có khối “khi bấm cờ xanh” làm đầu cụm: 0,5 điểm.",
  "Đủ và đúng thứ tự: đi tới trái → lướt sang phải → nói “meo”: 1 điểm.",
  "Chạy được bằng cờ xanh, dừng được bằng nút đỏ: 0,25 điểm.",
  "Nói đúng khối nào chạy trước, khối nào chạy sau: 0,25 điểm."
]
```

Ba bài thực hành leo theo sản phẩm: bài 1 thao tác lẻ → bài 2 lắp trọn cụm lệnh của buổi →
bài 3 lưu tệp và mở lại (kỹ năng phải đạt, không đạt thì buổi sau không có bài để làm tiếp).

## 2. Phiếu bài tập — `doc_type: "worksheet"`

10 bài thực hành dễ → khó, bám đúng thao tác buổi học, mỗi bài 3–5 ý nhỏ.

| Khoá | Giá trị | Vì sao |
|---|---|---|
| `answers` | `"separate"` (hoặc bỏ trống) | Mặc định của package: tách gợi ý chấm ra file riêng `5_PHIEU_BT_DAP_AN.docx` |
| `answers_title` | `"GỢI Ý CHẤM (dành cho giáo viên)"` | Bài thực hành không có "đáp án" đúng/sai mà có mức đạt; đổi tiêu đề cho đúng việc |
| `notes` | `[]` | Lý thuyết đã nằm ở giáo án và slide, phiếu không nhắc lại. Để rỗng thì script bỏ luôn mục "A. KIẾN THỨC CẦN NHỚ" và "B. BÀI TẬP" |
| `student_line` | `true` | Học sinh nộp phiếu, cần dòng họ tên |
| `space` | `0` | Làm trên máy |
| `hint` | bài 10 | Một dòng gợi ý để học sinh chậm không bỏ cuộc |

Thang 10 bài:

| Bài | Vai trò |
|---|---|
| 1–2 | Khởi động, phần lớn làm trên giấy hoặc chỉ tay gọi tên — ai cũng làm được |
| 3–4 | Thao tác cơ bản với công cụ (kéo · ghép · tách · xoá) |
| 5–7 | Mỗi bài một khối lệnh / một lệnh mới, có đổi tham số rồi quan sát khác biệt |
| 8 | Chạy · dừng · kiểm tra kết quả |
| 9 | Lưu tệp đúng tên `B<n>_<TenBai>_<HoTen>.<ext>` và mở lại — kỹ năng bắt buộc |
| 10 | Thử thách tổng hợp: gộp mọi thứ đã học thành một sản phẩm dài hơn, có phần sáng tạo |

Mỗi bài một dòng `solution` bắt đầu bằng **"Đạt khi: …"** — mô tả sản phẩm quan sát được, kèm
lỗi hay gặp nếu có. Không chấm điểm số ở phiếu.

## 3. Kiểm chứng

Bài thực hành Tin học không có `check` kiểu SymPy ⇒ **không chạy `math_verify.py`**. Thay bằng:

```bash
python ../howls-core/scripts/build_docx.py de_luyen.json <bài>/4_DE_LUYEN.docx
python ../howls-core/scripts/build_docx.py phieu_bt.json <bài>/5_PHIEU_BT.docx
ls <bài>        # kiểm tra đủ 4 file docx: 4_DE_LUYEN.docx, 4_DE_LUYEN_DAP_AN.docx, 5_PHIEU_BT.docx, 5_PHIEU_BT_DAP_AN.docx
python ../howls-core/scripts/check_docx.py <bài>/4_DE_LUYEN.docx --json de_luyen.json
python ../howls-core/scripts/check_docx.py <bài>/4_DE_LUYEN_DAP_AN.docx --json de_luyen.json
python ../howls-core/scripts/check_docx.py <bài>/5_PHIEU_BT.docx --json phieu_bt.json
python ../howls-core/scripts/check_docx.py <bài>/5_PHIEU_BT_DAP_AN.docx --json phieu_bt.json
python ../howls-core/scripts/extract_text.py <bài>/4_DE_LUYEN.docx | head -60
```

Soát bằng mắt trên bản `extract_text`: cả đầu đề lẫn file đáp án không có chữ "Mã đề", có dòng
*16 câu × 0,25 điểm = 4 điểm*, phần B không có dòng chấm `……`. `check_docx.py` tìm phần đáp án
ở file `_DAP_AN.docx` theo `answers_title` của JSON, nên phiếu đặt tiêu đề "GỢI Ý CHẤM" vẫn được kiểm đúng.

Sản phẩm mẫu (`_build/b<n>_sanpham.py` tự assert PASS) là chân lý cho đáp án thực hành: barem
phải mô tả đúng sản phẩm mà script đó dựng ra, không mô tả một cách làm khác.

## 4. Checklist trước khi giao file

- [ ] Phần A đúng 16 câu, mỗi câu đúng 4 phương án và đúng 1 đáp án.
- [ ] 16 × 0,25 + 3 × 2 = 10 điểm; barem mỗi bài thực hành cộng đúng 2,0.
- [ ] Sau `balance_mcq`, số câu A/B/C/D chênh nhau ≤ 1 (đọc bảng đáp án ở cuối file).
- [ ] 16 câu chia theo đúng 3 kiến thức chính, mỗi kiến thức 5–6 câu; bảng "Phân bố nội dung" khớp.
- [ ] Mọi khối lệnh / hàm trong đề và phiếu đã được demo ở phần III giáo án cùng bài.
- [ ] Phiếu đủ 10 bài, dễ → khó, bài 10 là thử thách tổng hợp; mỗi bài có dòng "Đạt khi: …".
- [ ] Tên file học sinh nộp viết giống hệt nhau ở giáo án, slide, README.txt, đề và phiếu.
- [ ] `ls` thư mục bài ra đúng 4 file docx bài tập (`4_DE_LUYEN.docx`, `4_DE_LUYEN_DAP_AN.docx`, `5_PHIEU_BT.docx`, `5_PHIEU_BT_DAP_AN.docx`).
- [ ] `check_docx.py` trả KẾT QUẢ: OK cho cả 4 file docx.
