# Khung giáo án Tin học V2 (`1_GIAO_AN.docx`)

Giáo án này là **bản kịch bản buổi dạy cho thầy cầm đi dạy**: mở máy chiếu, biết phút nào làm gì, gõ gì, HS
nhìn thấy gì. Không phải giáo án hành chính, cũng không phải tài liệu phát cho HS (HS nhận `4_DE_LUYEN.docx`
và `5_PHIEU_BT.docx`).

Mẫu chuẩn: `../assets/samples/giao_an_scratch.json` (Scratch 1.1 Bài 1). Bài Excel/Word/PowerPoint dùng đúng
khung này — **không** theo mẫu Excel cũ (có emoji, có showcase): mẫu cũ đã bỏ.

**Bỏ hẳn, không tự thêm lại**: rubric đánh giá · showcase cuối buổi · phân hóa mixed-level · mục quản lý lớp ·
checklist từng học sinh · mục "phương pháp – phương tiện dạy học". Độ dài **3–4 trang**.

---

## 1. Tiêu đề đầu trang

```
GIÁO ÁN CHUYÊN ĐỀ – KHÁM PHÁ SÂN KHẤU SCRATCH
Chuyên đề 5.1 · Scratch – Bài 1
```

Tiêu đề trong file in ra đúng chuẩn S-14: `GIÁO ÁN CHUYÊN ĐỀ – <TÊN BÀI>`, dòng phụ `subtitle` (mã chuyên đề + phần mềm + số bài, ví dụ `Chuyên đề 5.1 · Scratch – Bài 1`). Dấu phân cách dùng en-dash `–` (U+2013) hoặc chấm giữa `·`, cấm dùng em-dash `—`.

**Lưu ý quan trọng cho JSON:**
- Khoá `"title"` trong JSON **chỉ ghi tên bài viết hoa** (ví dụ `"title": "KHÁM PHÁ SÂN KHẤU SCRATCH"`), **KHÔNG** chứa tiền tố "GIÁO ÁN CHUYÊN ĐỀ" vì engine `build_docx.py` tự thêm tiền tố này khi render `doc_type: "lesson_plan"`.
- Khoá `"subtitle"` ghi mã chuyên đề + phần mềm + số bài (ví dụ `"subtitle": "Chuyên đề 5.1 · Scratch – Bài 1"`). Các thông tin về thời lượng, quy mô, bộ SGK (`90 phút · ~10 học sinh · SGK: …`) và các keyword của bài được chuyển vào Mục I (Mục tiêu).
- **Bỏ hẳn `title_lines`** (khoá cũ bị engine bỏ qua và cảnh báo qua stderr).
- **Bắt buộc `"student_line": false`**: Giáo án là bản kịch bản cho giáo viên cầm dạy, không phát cho học sinh nên không in dòng `Họ và tên … Lớp …` (chuẩn S-13).

**Không ghi tên giáo viên ở đây.** Tên GV in ở header mọi trang, lấy từ config signature (`../howls-core/SKILL.md` §0).

## 2. I. MỤC TIÊU

Hai dòng đầu của Mục I (`theory[0].lines`, trước bảng):
- Dòng 1: `<thời lượng> · ~<sĩ số> học sinh · SGK: …` (ví dụ: `90 phút · ~10 học sinh · SGK: Tin học 3 KNTT Bài 14 · Tin học 4 KNTT Bài 13–14`). **Không có bài SGK tương ứng thì bỏ hẳn cụm `SGK: …`, không ghi "không có".**
- Dòng 2: `Từ khoá: <3–5 keyword cách nhau · >` (ví dụ: `Từ khoá: Ba vùng màn hình · Kéo–ghép–xoá khối · Cờ xanh chạy, nút đỏ dừng · Lưu .sb3`).

Tiếp theo là **một bảng 2 cột** (`widths: [3.4, 4.0]`) + một box nối cầu. 5–6 dòng; dòng cuối luôn là dòng **lưu bài**, nêu
đúng tên file HS nộp: `B1_MeoDiNgang_<HoTen>.sb3`.

- Cột **Sau buổi này, HS có thể…**: một hành động HS làm được, mở đầu bằng động từ — "Kéo khối từ hộp lệnh,
  ghép khối, tách khối, xoá khối". Không "hiểu", "nắm được", "biết về".
- Cột **Kiểm tra nhanh**: thầy quan sát được **ngay tại chỗ**, có kết quả nhìn thấy — "Bấm cờ xanh → mèo chạy;
  bấm nút đỏ → mèo dừng ngay".

Box `NỐI CẦU — bài này nằm ở đâu?` đúng 4 ý, mỗi ý một dòng:

- `**TRƯỚC**` (bài/chương trước): em đã học gì — nói bằng việc HS đã làm, không bằng tên khái niệm.
- `**BÀI NÀY:**` cái cũ nâng thành cái mới ra sao — nói bằng kiến thức/thao tác cụ thể, không ẩn dụ.
- `**SAU**` (bài kế): buổi tới nâng lên thế nào.
- `**XA HƠN**` (chương/cấp sau): đích xa, để HS thấy mình đang leo thang.

Nội dung 4 ý lấy từ `0_Design/<chu_de>/<cap>.<chuong>_<Ten>.md` của bài trước và bài sau — đọc thật, không đoán.

## 3. II. TIẾN TRÌNH 90 PHÚT

**Một bảng duy nhất**, 4 cột `Thời gian | Hoạt động | Giáo viên | Học sinh`, `widths: [0.9, 1.5, 2.6, 2.4]`.

Ô thời gian là **list 2 dòng**: `["0–15'", "KIẾN THỨC"]` — mốc phút ở trên, tên hoạt động in đậm ở dưới.

| Hoạt động | Thời lượng gợi ý | Việc |
|---|---|---|
| KIẾN THỨC | 10–15' | Chiếu các slide KIẾN THỨC: mỗi khái niệm định nghĩa/cú pháp + 1 ví dụ tối giản, hỏi nhanh 1–2 câu |
| DEMO | 20–30' (dài nhất sau thực hành) | GV demo **trực tiếp trên phần mềm** theo mục III Bước 1…n, chạy đáp án mẫu; HS làm theo trên máy |
| THỰC HÀNH | **≥ 25'** | HS ngồi máy làm từ template. Cứng: dưới 25' là cắt DEMO, không cắt thực hành |
| TỔNG KẾT | 8–10' | Vài HS chạy bài trước lớp, chốt 3 kiến thức, giao BTVN |

Không còn HOOK / UNPLUGGED / khởi động / ẩn dụ đời sống.

Cột **Giáo viên**: mệnh lệnh cụ thể — nói gì, bấm gì, hỏi gì, chốt câu nào. Cột **Học sinh**: HS làm
gì quan sát được. Cả hai viết câu ngắn, không viết "GV hướng dẫn HS tìm hiểu…".

**Mốc thời gian phải cộng đúng 90'** và nối liền nhau: `0–15' · 15–40' · 40–80' · 80–90'`.

## 4. III. DEMO TỪNG BƯỚC

Mỗi `Bước n — <việc>` là một heading level 2 + **một bảng 3 cột** `Thao tác | Cách làm | Kết quả`,
`widths: [1.6, 3.6, 2.2]`, 4–6 dòng.

- **Thao tác**: tên việc, 2–4 chữ.
- **Cách làm**: đường đi bấm được ngay — `Hộp Sự kiện (vàng) → kéo khối "khi bấm cờ xanh" vào vùng lắp lệnh`,
  `Trang đầu (Home) → nhóm Số (Number) → chọn Phần trăm (%)`. Có tên tiếng Anh trong ngoặc cho menu.
- **Kết quả**: HS **nhìn thấy gì** sau thao tác đó. Không bỏ trống, không ghi "hoàn thành".

Mục III giữ **đầy đủ bước thao tác** (đây là chỗ GV cầm để demo trực tiếp), viết thẳng, bỏ kể chuyện/ẩn dụ.

3–5 bước là vừa. Sau các bước, hai mục cố định:

- `Lỗi thường gặp khi HS ngồi máy` — bảng 2 cột `Hiện tượng | Xử lý ngay`, `widths: [3.7, 3.7]`, 6–8 dòng.
  Hiện tượng là **cái HS kêu lên**: "Bấm cờ xanh mà mèo không nhúc nhích". Xử lý là một câu làm được ngay.
- `Đề bài thực hành (40–80')` — một dòng đề in đậm + các gạch đầu dòng, mỗi dòng một bước. Dòng cuối luôn là
  lưu file đúng tên.

## 5. Ánh xạ khung → JSON

| Khung | JSON |
|---|---|
| Loại tài liệu · tiêu đề · dòng phụ | `"doc_type": "lesson_plan"`, `"title": "<TÊN BÀI VIẾT HOA>"` (chỉ ghi tên bài, engine tự thêm tiền tố `GIÁO ÁN CHUYÊN ĐỀ – `), `"subtitle": "<Chuyên đề> · <Phần mềm> – Bài <n>"` |
| Giáo án giáo viên (không chừa dòng họ tên) | `"student_line": false` (bắt buộc, kịch bản cho thầy) |
| Bỏ heading "PHẦN I…" · bỏ "Kiến thức cần nhớ" | `"part1_title": ""` · `"notes": []` |
| Không có phần bài tập ⇒ không sinh file `_DAP_AN` | `"sections": []` |
| I / II / III | entry `theory[]` `level: 1` (có gạch chân) |
| `Bước n — …`, `Lỗi thường gặp…`, `Đề bài thực hành` | entry `level: 2` |
| Bảng mục tiêu, tiến trình, demo | `table` trong cùng entry với heading |
| Box nối cầu | `box: {"title": …, "lines": [4 dòng]}` |
| Danh sách bước của đề bài thực hành | `lines` — dòng `"- …"` thành gạch đầu dòng |
| Code mẫu (Python, công thức Excel) | `code: ["…", "…"]` — Courier New, giữ nguyên thụt lề |

Thứ tự in trong **một** entry: `heading` → `lines` → `code` → `table` → `box` → `examples`. Cần code **sau**
bảng ⇒ tách thành entry kế tiếp chỉ có `code` (không `heading`).

Tổng `widths` của mọi bảng ≈ **7,4 inch** (khổ A4 lề Narrow). Lệch nhiều là bảng tràn lề.

## 6. JSON mẫu rút gọn

Bản đầy đủ: `../assets/samples/giao_an_scratch.json`. Bộ khung tối thiểu:

```json
{ "doc_type": "lesson_plan",
  "title": "KHÁM PHÁ SÂN KHẤU SCRATCH",
  "subtitle": "Chuyên đề 5.1 · Scratch – Bài 1",
  "student_line": false,
  "part1_title": "", "notes": [], "sections": [],
  "theory": [
    { "heading": "I. MỤC TIÊU", "level": 1,
      "lines": ["90 phút · ~10 học sinh · SGK: Tin học 3 KNTT Bài 14",
                "Từ khoá: Ba vùng màn hình · Kéo–ghép–xoá khối · Lưu .sb3"],
      "table": { "headers": ["Sau buổi này, HS có thể…", "Kiểm tra nhanh"], "widths": [3.4, 4.0],
                 "rows": [["Kéo, ghép, tách, xoá khối lệnh", "Ghép 3 khối · tách 1 khối · kéo 1 khối trả về hộp"]] },
      "box": { "title": "NỐI CẦU — bài này nằm ở đâu?",
               "lines": ["**TRƯỚC** (Bài 4): em đã xếp các thẻ bước trên giấy.",
                         "**BÀI NÀY:** dãy thẻ ấy thành khối lệnh chạy thật.",
                         "**SAU** (Bài 2): sân khấu thành bản đồ có toạ độ.",
                         "**XA HƠN** (1.2): từ tiết mục lẻ thành phim nhiều cảnh."] } },
    { "heading": "II. TIẾN TRÌNH 90 PHÚT", "level": 1,
      "table": { "headers": ["Thời gian", "Hoạt động", "Giáo viên", "Học sinh"], "widths": [0.9, 1.5, 2.6, 2.4],
                 "rows": [[["0–15'", "KIẾN THỨC"], "Slide 2–4: ba vùng màn hình · kéo–ghép khối · cờ xanh, lưu .sb3",
                           "Chiếu từng slide kiến thức, mỗi slide 1 ví dụ. Hỏi nhanh: “Cụm khối chạy theo thứ tự nào?”",
                           "Đọc ví dụ trên slide, gọi tên ba vùng màn hình."]] } },
    { "heading": "III. DEMO TỪNG BƯỚC", "level": 1, "lines": [] },
    { "heading": "Bước 1 — Mở Scratch và gọi tên ba vùng màn hình", "level": 2,
      "table": { "headers": ["Thao tác", "Cách làm", "Kết quả"], "widths": [1.6, 3.6, 2.2],
                 "rows": [["Mở Scratch", "Mở Scratch Desktop, hoặc vào scratch.mit.edu → Tạo (Create)",
                           "Hiện sân khấu có sẵn chú mèo, khung lắp lệnh trống bên phải"]] } } ] }
```

## 7. Entry `code` — bài Python

Bảng nói thao tác, code nói kết quả gõ ra. Đặt entry `code` ngay sau entry chứa bảng của bước đó:

```json
{ "heading": "Bước 2 — Gõ chương trình đoán số", "level": 2,
  "table": { "headers": ["Thao tác", "Cách làm", "Kết quả"], "widths": [1.6, 3.6, 2.2],
             "rows": [["Nhập từ bàn phím", "Gõ input(), bọc int() để đổi chữ thành số",
                       "Gõ 7 rồi Enter, máy nhận số 7 chứ không phải chữ “7”"]] } },
{ "code": ["so_bi_mat = 42", "doan = int(input(\"Đoán số: \"))",
           "if doan < so_bi_mat:", "    print(\"Nhỏ quá\")", "else:", "    print(\"Lớn quá\")"] }
```

Thụt lề trong chuỗi giữ nguyên khi in. Code dài quá 12 dòng ⇒ cắt thành hai bước, đừng in một khối dài.

## 8. Checklist trước khi xuất

- [ ] `title` viết hoa chỉ chứa tên bài (ví dụ `"KHÁM PHÁ SÂN KHẤU SCRATCH"`), **không** chứa tiền tố `GIÁO ÁN CHUYÊN ĐỀ`; `subtitle` dạng `<Chuyên đề> · <Phần mềm> – Bài <n>`; không dùng `title_lines`.
- [ ] Bắt buộc `"student_line": false` (không in dòng Họ tên/Trường cho giáo án giáo viên).
- [ ] `part1_title: ""`, `notes: []`, `sections: []` ⇒ build **không** sinh file `_DAP_AN.docx`.
- [ ] Bảng mục tiêu: mọi dòng "Kiểm tra nhanh" quan sát được ngay; có dòng lưu file đúng tên `B<n>_<TenBai>_<HoTen>.<ext>`.
- [ ] Box nối cầu đủ 4 ý TRƯỚC / BÀI NÀY / SAU / XA HƠN, lấy từ `0_Design` thật.
- [ ] Tiến trình: mốc thời gian nối liền, **cộng đúng 90'**, đủ KIẾN THỨC → DEMO → THỰC HÀNH → TỔNG KẾT, THỰC HÀNH ≥ 25'; không HOOK / UNPLUGGED.
- [ ] Đúng **3 kiến thức chính**, mỗi cái định nghĩa/cú pháp trực tiếp + 1 ví dụ tối giản; không ẩn dụ, không kể chuyện.
- [ ] Mỗi bước demo là một bảng 3 cột, cột Kết quả không trống; có mục Lỗi thường gặp và Đề bài thực hành.
- [ ] Tổng `widths` mỗi bảng ≈ 7,4.
- [ ] Mọi khối/hàm/thao tác xuất hiện ở `4_DE_LUYEN.docx` và `5_PHIEU_BT.docx` đều đã dạy ở phần III.
- [ ] Thầy mở Word soát: **3–4 trang**, không bảng nào tràn lề, không trang trống nửa chừng.
