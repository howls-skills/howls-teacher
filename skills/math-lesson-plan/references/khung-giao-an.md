# Khung giáo án chuyên đề Toán

Khung này rút từ các giáo án thật đang dùng (Tổng – Hiệu, Tổng – Tỉ, Tỉ số phần trăm, Chuyển động,
Phép cộng – phép trừ STN lớp 6). Giáo án là **tài liệu tự chạy**: thầy phát ra, học sinh đọc lý thuyết → làm bài; đáp án ở file riêng, thầy chủ động phát khi chữa.

**Không có trong giáo án này** (quyết định của người dùng, không tự thêm): timeline theo phút · mục tiêu kiểu
Bloom ("Sau bài học, HS có thể…") · khởi động/trò chơi · exit ticket · mục "phương pháp – phương tiện dạy
học" · rubric đánh giá.

---

## 0. Hai chế độ

| Chế độ | Khi dùng | Sản phẩm | Độ dài |
|---|---|---|---|
| **A. GA lý thuyết + Phiếu** (mặc định) | Mọi yêu cầu thông thường: "giáo án", "giáo án và bài tập", "soạn bài N", "tài liệu dạy bài X" | 3 file: `GA_<Chu_de>_L<lop>.docx` (chỉ lý thuyết) + `Phieu_BT_<Chu_de>_L<lop>.docx` (chỉ đề) + `Phieu_BT_<Chu_de>_L<lop>_DAP_AN.docx` | GA **2–4 trang**; phiếu **3–4 trang đề**; đáp án ở file riêng |
| **B. GA đầy đủ một file** | Người dùng nói rõ "giáo án đầy đủ", "có bài tập trong giáo án", "gộp một file", "ôn tập hè" | 2 file: `GA_<Chu_de>_L<lop>.docx` (Lý thuyết – Bài tập) + `GA_<Chu_de>_L<lop>_DAP_AN.docx` | GA **4–7 trang**; đáp án ở file riêng |

Chọn sai chế độ là lỗi hay gặp nhất: mặc định **luôn là A**; chế độ B chỉ khi có câu chữ ở cột "Khi dùng".

## 1. Chế độ A – GA lý thuyết + Phiếu

### 1.1 Giáo án (chỉ lý thuyết)

`doc_type: lesson_plan`, `answers: "separate"`, **`sections: []`** — mảng rỗng để `build_docx.py` bỏ hẳn phần bài
tập và đáp án (không bài ⇒ không sinh file `_DAP_AN`); `part1_title` giữ nguyên văn "PHẦN I. LÝ THUYẾT VÀ CÁC DẠNG TOÁN ĐIỂN HÌNH".

| Mục | Nội dung | Giới hạn |
|---|---|---|
| `notes` — Kiến thức cần nhớ | Định nghĩa, tính chất, công thức, quan hệ giữa các thành phần | **≤ 5 ý lớn** (lead in đậm), ý con là dòng `"  - …"`; **mỗi dòng một ý** |
| `theory[]` level 2 | Một khối `"2. Phân loại các dạng toán và ví dụ minh họa"`, `lines: []` | 1 khối |
| `theory[]` level 3 | Mỗi Dạng: 5 mục trong `lines` (bước giải tách dòng) + `examples` | **3–6 dạng** |

**Quy tắc mỗi dòng một ý** (áp dụng cho `notes` và `lines`): một dòng chỉ chứa một công thức, một tính chất
hoặc một câu. Không xâu nhiều ý bằng `;` `,` trong một dòng — VD sai: `"Tính chất: giao hoán ab = ba; kết hợp
(ab)c = a(bc); phân phối a(b + c) = ab + ac"`; đúng: dòng lead `"**Tính chất của phép nhân:**"` rồi ba dòng
`"  - Giao hoán: ab = ba."`, `"  - Kết hợp: (ab)c = a(bc)."`, `"  - Phân phối: a(b + c) = ab + ac."`.
Dòng bắt đầu `"  - "` (2 khoảng trắng) in thành gạch đầu dòng cấp 2 thụt vào dưới ý lớn.

Năm mục bắt buộc của mỗi Dạng, đúng thứ tự:

1. `**Nhận dạng:**` — dấu hiệu nhìn thấy trong đề, **1 câu**.
2. `**Các bước giải:**` — dòng lead, rồi **mỗi bước một dòng** `"  - (1) …"`, `"  - (2) …"`, `"  - (3) …"`; 2–3 bước, mỗi bước một hành động.
3. `**Lỗi thường gặp:**` — *học sinh làm gì (sai ở đâu)*, **1 dòng**.
4. `**Mẹo:**` — cách nhớ / cách tránh lỗi trên, **1 dòng**.
5. **Gợi ý phiếu bài tập** — dòng lead `"**Gợi ý phiếu bài tập:**"` rồi các dòng `"  - Trên lớp: Bài …."`, `"  - Bài tập về nhà: Bài …."`, (nếu có) `"  - Học sinh khá, giỏi (về nhà): Bài …."` — số bài **có thật** bên phiếu, thuộc đúng Dạng n của phiếu (quy tắc chia: §1.5).

`examples`: **đúng 1 ví dụ** mỗi dạng, lời giải **tối thiểu**, đúng văn phong cấp học
(`../../math-knowledge/references/loi-giai/<cap>.md`). Dạng mở rộng / nâng cao thêm một dòng in nghiêng ở đầu
`lines` báo phạm vi, VD `*Phần mở rộng, dùng phép nhân và phép chia đã học ở Tiểu học.*`. Xúc tích là yêu cầu cứng:
dài quá 4 trang là đã viết thừa — cắt ví dụ thứ hai, cắt bước giải, không cắt số dạng.

### 1.2 Ví dụ JSON một Dạng (trích giáo án Phép cộng – phép trừ STN lớp 6)

```json
{ "heading": "Dạng 3. Tìm số chưa biết (tìm x)", "level": 3,
  "lines": [
    "**Nhận dạng:** đề ghi \"Tìm số tự nhiên x, biết…\"; đẳng thức chỉ có phép cộng và phép trừ.",
    "**Các bước giải:**",
    "  - (1) Gọi tên vai trò của x trong phép tính.",
    "  - (2) Dùng đúng một quan hệ đã học.",
    "  - (3) Lặp lại tới khi còn x, thử lại.",
    "**Lỗi thường gặp:** học sinh dừng ở x + 14 = 309 rồi trả lời x = 309.",
    "**Mẹo:** luôn thử lại vào đề.",
    "**Gợi ý phiếu bài tập:**",
    "  - Trên lớp: Bài 9, 11.",
    "  - Bài tập về nhà: Bài 10, 12."
  ],
  "examples": [
    { "text": "Tìm số tự nhiên x, biết: 987 − (x + 14) = 678.",
      "solution": [
        "  x + 14 = 987 − 678      (Số trừ = Số bị trừ − Hiệu)", "  x + 14 = 309",
        "  x = 309 − 14      (Số hạng chưa biết = Tổng − Số hạng đã biết)", "  x = 295",
        "Thử lại: 987 − (295 + 14) = 987 − 309 = 678 ✔", "Vậy x = 295."
      ] } ] }
```

Dòng bắt đầu bằng 2 khoảng trắng = phép tính (script thụt thêm). Dòng **Thử lại** chỉ có ở đây, không lặp lại trong file đáp án của phiếu.

### 1.3 Phiếu bài tập đi kèm

`doc_type: worksheet`, `answers: "separate"` (⇒ `build_docx.py` tự sinh `Phieu_BT_…_DAP_AN.docx`), `footer_note: "--- Hết ---"`.
**Không** `notes` (lý thuyết đã ở giáo án), **không** `subtitle` (không in dòng "Toán 6 – Kết nối tri thức – Bài N"),
không `problems_title`. Phần trắc nghiệm đặt `"part": "A. Trắc nghiệm"`, mọi section Dạng đặt `"part": "B. Tự luận"`
(Dạng thành mục con). **70–80% bài cơ bản**, trong mỗi phần xếp dễ → khó — `../../howls-core/references/nguyen-tac-ra-de.md` §5.
Soạn theo `../../math-worksheet`.

| Section | `kind` | Nội dung | Ghi chú |
|---|---|---|---|
| `A. Trắc nghiệm` (`part` = title) | `mcq` | 8–10 câu NB–TH, 1–2 câu VD | Luôn đứng **đầu** phiếu; `intro`: "Chọn một phương án đúng cho mỗi câu." |
| `Dạng 1. …` → `Dạng n. …` (`part: "B. Tự luận"`) | `essay` | 2–6 bài mỗi dạng, dễ → khó | **Trùng số và trùng tên với Dạng trong giáo án**; `intro` một câu nhắc cách làm |
| Dạng mở rộng | `essay` | Dạng vượt trọng tâm bài (VD tổng dãy số cách đều) | `"page_break_before": true` — bắt đầu trang mới |
| `Dạng n*. Nâng cao (dành cho học sinh khá, giỏi)` | `essay` | 3–5 bài VD/VDC | Xếp **cuối cùng**; nhãn có dấu `*`; mỗi bài khó có `hint` |

`Bài` đánh số **liên tục** qua mọi dạng (Bài 1 → Bài 26), `Câu` trắc nghiệm đếm riêng; tổng ~20–26 bài;
`space`: 0 (làm vào vở). **Nguồn bài theo 3 bậc, dùng hết bậc trên mới xuống bậc dưới, xét theo từng Dạng**:
bài trong tài liệu thầy đưa (giữ nguyên văn, `source: "mau"` + `source_ref`) → bài SGK **chỉ thay số liệu**, giữ
dạng · cách hỏi · ngữ cảnh (`source: "moi"` + `source_ref: "SGK … – tr. N – Bài X (đã thay số)"`, có `check`,
đáp số đẹp) → tự soạn với ngữ cảnh cụ thể. Quy tắc đầy đủ: `../../howls-core/references/nguyen-tac-ra-de.md` §1.

**Độ dài đáp án** — file `…_DAP_AN.docx` **≤ ~1,5 lần** phần đề. Cụ thể:

- Dạng thuần tính toán (thực hiện phép tính, tính hợp lí): chỉ ghi **đáp số từng ý**, không chép lại đề.
- Dạng tìm x: đủ các bước biến đổi kèm căn cứ trong ngoặc, **bỏ dòng "Thử lại"**.
- Dạng lời văn / nâng cao: lời giải đầy đủ, kết bằng `Đáp số:`.

### 1.4 Quy tắc ánh xạ GA ↔ phiếu

- Mỗi Dạng trong giáo án có **≥ 2 bài** trong phiếu; không dạng nào bị phiếu bỏ trống. Ngược lại, mọi bài trong
  phiếu nằm dưới một section Dạng có trong giáo án — bài không thuộc dạng nào thì bỏ, hoặc bổ sung Dạng vào GA.
- Tiêu đề section của phiếu dùng **cùng số, cùng tên** với `heading` của Dạng trong giáo án (được phép bỏ phần
  mô tả trong ngoặc; đổi tên như GA "Dạng 2. Tính nhanh, tính hợp lí" ↔ phiếu "Dạng 2. Tính hợp lí, tính nhẩm" là **sai**).
- Trắc nghiệm phủ các dạng đầu (NB–TH), không tạo dạng mới.


### 1.5 Gợi ý bài làm trên lớp và bài tập về nhà (trong giáo án)

Giáo án đánh dấu sẵn bài nào của phiếu chữa trên lớp, bài nào giao về nhà:

- Cuối `lines` mỗi Dạng: khối **Gợi ý phiếu bài tập** (§1.1 mục 5). Dạng `n*.` nâng cao: "Trên lớp: chữa Bài … nếu còn thời gian" + "Bài tập về nhà (học sinh khá, giỏi): Bài …".
- Cuối `theory` thêm mục level 2 `"N. Gợi ý sử dụng phiếu bài tập"` tổng hợp ba nhóm: **Trên lớp** (trắc nghiệm ~5 câu làm nhanh đầu giờ + tự luận ~2 bài/dạng: một bài NB, một bài TH/VD), **Bài tập về nhà** (phần cơ bản còn lại), **Dành cho học sinh khá, giỏi** (câu/bài nâng cao).
- Mỗi Câu/Bài của phiếu xuất hiện **đúng một lần** trong mục tổng hợp (kiểm bằng script khi dựng).
- Bài trùng hoặc gần ví dụ mẫu của giáo án ⇒ giao về nhà, không chữa lại trên lớp; ghi chú một dòng nghiêng.
---

## 2. Chế độ B – GA đầy đủ một file

### 2.1 Hai phần cố định trong file GA

```
GIÁO ÁN CHUYÊN ĐỀ – <TÊN CHUYÊN ĐỀ VIẾT HOA>
Toán lớp <N> – <Ôn tập hè / Buổi số …>

PHẦN I. LÝ THUYẾT VÀ CÁC DẠNG TOÁN ĐIỂN HÌNH
  1. Kiến thức cần nhớ        2. Phân loại các dạng toán và ví dụ minh họa (Dạng 1. … Dạng n. …)
PHẦN II. HỆ THỐNG BÀI TẬP
  A. TRẮC NGHIỆM (8–10 câu, Câu 1 → Câu 10)
  B. TỰ LUẬN: CẤP 1 – KHỞI ĐỘNG (Bài 1 → …) / CẤP 2 – VẬN DỤNG / CẤP 3 – VẬN DỤNG CAO (số chạy tiếp)
  C. BÀI TẬP VỀ NHÀ (số chạy tiếp)

→ ĐÁP ÁN – HƯỚNG DẪN GIẢI ra file riêng `GA_<Chu_de>_L<lop>_DAP_AN.docx` (`"answers": "separate"`), đúng thứ tự trên
```

Tiêu đề phải viết **đúng nguyên văn** như trên. Trong JSON dùng `part1_title`/`part2_title`
chỉ khi chuyên đề đòi tên khác (hiếm).

Độ dài mục tiêu **4–7 trang A4** cho file GA: phần I 1,5–3 trang, phần II 2–4 trang; file đáp án 2–3 trang.
Chuyên đề nhỏ (một dạng duy nhất, VD "Chia có dư") có thể còn 3–4 trang — đừng độn cho đủ.

### 2.2 PHẦN I – Lý thuyết và các dạng toán

**1. Kiến thức cần nhớ** — 3–8 ý lớn: định nghĩa ngắn, công thức, quy tắc; không chứng minh. Vào JSON qua
`notes[]` (mỗi dòng một chuỗi, **mỗi dòng một ý**, ý con `"  - …"` — xem quy tắc ở §1.1) hoặc `theory[].table` khi cần bảng hai cột.

**2. Phân loại các dạng toán và ví dụ minh họa** — số dạng **3–6** (ít hơn 3 thì quá hẹp, nhiều hơn 6 thì tách
hai buổi); thứ tự: trực tiếp → gián tiếp → biến đổi trạng thái → nâng cao.

**Mỗi Dạng bắt buộc đủ 4 mục, theo đúng thứ tự:**

| Mục | Nội dung | Độ dài |
|---|---|---|
| **Nhận dạng** | Dấu hiệu *nhìn thấy trong đề*: từ khoá, dữ kiện nào được cho, dữ kiện nào bị giấu | 1–2 câu |
| **Các bước giải** | Dòng lead rồi mỗi bước **một dòng** `"  - (k) …"`, mỗi bước một hành động làm được ngay | 3–5 bước |
| **Ví dụ mẫu** | 1 bài + lời giải **đầy đủ, đúng văn phong cấp học** (`../../math-knowledge/references/loi-giai/<cap>.md`) | 1 bài, tối đa 2 với dạng khó |
| **Lỗi thường gặp & mẹo** | Bộ ba: *học sinh làm gì – vì sao sai – giáo viên xử lý / mẹo nhớ* | 1–2 lỗi |

Bộ ba của mục Lỗi viết liền một dòng, ví dụ: "Học sinh **cộng số phần** thay vì trừ — vì vừa học tổng–tỉ ở buổi
trước nên phản xạ theo thói quen — *xử lý:* bắt khoanh từ khoá trước khi tính; *mẹo:* "hơn/kém" → **trừ** số phần."

**Map Phần I ↔ Phần II** — cuối mỗi Dạng thêm một dòng in nghiêng trỏ đúng số bài luyện tập:
`*Luyện tập tương ứng: Bài 3 (Cấp 1 – Khởi động), Bài 7 (Cấp 2 – Vận dụng), Bài 12 (Cấp 3 – Vận dụng cao).*`
(chế độ A dùng khối **Gợi ý phiếu bài tập** — §1.1 mục 5 — thay cho dòng này).

Quy tắc: **mỗi dạng phải xuất hiện ở ít nhất 2 trong 3 cấp**; không có dạng nào trong Phần I mà Phần II không
có bài, và không có bài nào ở Phần II không thuộc dạng nào — nếu có, bổ sung Dạng.

### 2.3 PHẦN II – Hệ thống bài tập

| Mục | Số lượng | Mức độ | Ghi chú |
|---|---|---|---|
| A. Trắc nghiệm | 8–10 câu | NB, TH là chính; 1–2 câu VD | 4 phương án; nhiễu là **lỗi thật** (cộng số phần thay vì trừ, quên đổi đơn vị…) |
| B. Cấp 1 – Khởi động | 4–6 bài | NB / TH | Áp thẳng công thức, số đẹp, một bước |
| B. Cấp 2 – Vận dụng | 4–6 bài | TH / VD | 2–3 bước, dữ kiện gián tiếp (nửa chu vi, trung bình cộng, "sau khi bán…") |
| B. Cấp 3 – Vận dụng cao | 4–6 bài | VD / VDC | Đổi trạng thái, suy luận ngược, ghép hai dạng |
| C. Bài tập về nhà | 5–10 bài | trải đều 3 cấp | Nhại lại các bài trên lớp với số khác; không ra dạng lạ |

**Đánh số `Bài` chạy liên tục** qua cả 3 cấp và cả phần Bài tập về nhà (Bài 1 → Bài 25…).
`Câu` của trắc nghiệm đếm riêng. Đây là hành vi mặc định của `build_docx.py`; không đặt
`"numbering": "restart"` trừ khi người dùng yêu cầu.

**Nguồn bài — 3 bậc, dùng hết bậc trên mới xuống bậc dưới, xét theo từng Dạng**: (1) bài trong tài liệu thầy đưa —
nguyên văn, `"source": "mau"` + `source_ref`; (2) bài SGK — giữ dạng · cách hỏi · ngữ cảnh, **chỉ thay số liệu**,
`"source": "moi"` + `source_ref: "SGK … – tr. N – Bài X (đã thay số)"`; (3) tự soạn (`"source": "moi"`, đáp án ghi
"(bài bổ sung)"). Không ép tỉ lệ; quy tắc đầy đủ: `../../howls-core/references/nguyen-tac-ra-de.md` §1.
`space`: 0 cho mọi bài (làm vào vở), chỉ đặt khi thầy yêu cầu chừa chỗ.

### 2.4 File đáp án – Hướng dẫn giải

- `"answers": "separate"` ⇒ `build_docx.py` tự sinh `GA_<Chu_de>_L<lop>_DAP_AN.docx`; file GA không chứa đáp án.
- Trắc nghiệm: bảng ngang `Câu | 1 | 2 | …` + dòng `Đáp án | A | D | C | …`, rồi 1 dòng giải thích cho câu có bẫy.
- Tự luận: giữ nguyên tiêu đề CẤP 1 / CẤP 2 / CẤP 3 / BÀI TẬP VỀ NHÀ, mỗi bài mở đầu
  `Bài N. Hướng dẫn giải:` rồi lời giải đầy đủ, kết bằng `Đáp số: …`.
- Lời giải phải **giải được bằng kiến thức của lớp đó** (`math-knowledge/references/chuong-trinh/<cap>.md`):
  tiểu học lời giải + phép tính + Đáp số, không đặt ẩn; THCS được đặt ẩn, lập luận có căn cứ.
- Mọi bài có tính toán phải có khoá `check` để `math_verify.py check-json` chạy được.

### 2.5 Ví dụ JSON rút gọn của một Dạng

```json
"theory": [
  { "heading": "1. Kiến thức cần nhớ", "level": 2,
    "lines": ["Số bé = Tổng : (a + b) × a", "Số lớn = Tổng − Số bé"] },
  { "heading": "2. Phân loại các dạng toán và ví dụ minh họa", "level": 2, "lines": [] },
  { "heading": "Dạng 2. Tổng bị giấu (nửa chu vi, trung bình cộng)", "level": 3,
    "lines": [
      "**Nhận dạng:** đề không cho thẳng tổng mà cho *chu vi*, *trung bình cộng*, hoặc \"cả hai … được …\".",
      "**Các bước giải:** (1) Tính tổng thật: chu vi : 2 hoặc TBC × 2. (2) Vẽ sơ đồ theo tỉ số. (3) Tìm tổng số phần. (4) Tìm số bé, số lớn. (5) Trả lời đúng câu hỏi của đề.",
      "**Lỗi thường gặp & mẹo:** học sinh lấy thẳng chu vi làm tổng — vì quen bài Dạng 1 cho tổng sẵn — *xử lý:* yêu cầu viết dòng \"Nửa chu vi là:\" trước khi vẽ sơ đồ; *mẹo:* \"thấy chu vi thì chia đôi đã rồi mới chia phần\".",
      "*Luyện tập tương ứng: Bài 9, 15, 26.*"
    ],
    "examples": [
      { "text": "Một mảnh vườn hình chữ nhật có chu vi 90 m, chiều rộng bằng 2/3 chiều dài. Tính chiều dài và chiều rộng.",
        "solution": [
          "Nửa chu vi mảnh vườn là:", "  90 : 2 = 45 (m)",
          "Tổng số phần bằng nhau là:", "  2 + 3 = 5 (phần)",
          "Chiều rộng mảnh vườn là:", "  45 : 5 × 2 = 18 (m)",
          "Chiều dài mảnh vườn là:", "  45 − 18 = 27 (m)",
          "Đáp số: Chiều rộng 18 m; chiều dài 27 m." ] } ] }
]
```

`level: 2` cho hai mục lớn của Phần I, `level: 3` cho từng Dạng. **Nhận dạng / Các bước giải / Lỗi thường gặp
& mẹo** nằm trong `lines` (in đậm bằng `**…**`); **Ví dụ mẫu** nằm trong `examples[]` để `build_docx.py` in
đúng khối thụt lề của lời giải.

---

## 3. Checklist trước khi xuất file

**Chế độ A — giáo án**

- [ ] `sections: []`; file chỉ có PHẦN I; **2–4 trang** (thầy soát trên Word).
- [ ] `notes` ≤ 5 ý lớn, ý con `"  - …"`; **không dòng nào gộp ≥ 2 ý bằng `;` `,`** (cả `notes` lẫn `lines`).
- [ ] 3–6 Dạng; mỗi Dạng đủ 5 mục (bước giải mỗi bước một dòng, Lỗi 1 dòng + Mẹo 1 dòng) + **đúng 1** ví dụ, lời giải tối thiểu; dòng cuối là
      khối **Gợi ý phiếu bài tập** (Trên lớp / Bài tập về nhà / khá, giỏi); cuối `theory` có mục tổng hợp
      "Gợi ý sử dụng phiếu bài tập"; mỗi Câu/Bài của phiếu xuất hiện **đúng một lần** (§1.5).
- [ ] Không dùng kiến thức vượt lớp (đối chiếu `math-knowledge/references/chuong-trinh/`).

**Chế độ A — phiếu**

- [ ] Section `Trắc nghiệm` (8–10 câu) đứng đầu, đáp án rải đều A/B/C/D.
- [ ] Section Dạng **trùng số, trùng tên** với giáo án; mỗi dạng ≥ 2 bài; tổng ~20–26 bài.
- [ ] Dạng mở rộng có `page_break_before: true`; dạng nâng cao `Dạng n*.` xếp cuối, bài khó có `hint`.
- [ ] Không `notes`, không `subtitle`, không `problems_title`; có trắc nghiệm ⇒ `part` "A. Trắc nghiệm" / "B. Tự luận"; `Bài` chạy liên tục, không nhảy cóc, không lặp.
- [ ] **70–80% bài cơ bản** (đối chiếu bài SGK cụ thể); mỗi Dạng xếp dễ → khó, bài CB trước bài NC (`../../howls-core/references/nguyen-tac-ra-de.md` §5).
- [ ] Bài bổ sung không trùng ví dụ mẫu trong giáo án.
- [ ] Nguồn đúng thứ tự 3 bậc: tài liệu (nguyên văn) → SGK **thay số** (`source_ref` có "(đã thay số)") → tự soạn; mọi bài tính toán có `check`; `math_verify.py check-json` sạch.
- [ ] `answers: "separate"`; file `Phieu_BT_…_DAP_AN.docx` có sinh ra, đủ đáp án cho **mọi** câu/bài, cùng thứ tự và cùng số với đề.
- [ ] Đáp án: dạng tính toán chỉ ghi đáp số, tìm x không có "Thử lại"; file đáp án ≤ ~1,5 lần phần đề.

**Chế độ B**

- [ ] File GA đủ PHẦN I + PHẦN II, tiêu đề đúng nguyên văn; 4–7 trang A4; mỗi Dạng đủ 4 mục (mục Lỗi theo bộ ba).
- [ ] Mỗi Dạng có dòng "Luyện tập tương ứng", số bài trỏ tới có thật; mỗi dạng ở ≥ 2 trong 3 cấp.
- [ ] Trắc nghiệm 8–10 câu; ba cấp mỗi cấp 4–6 bài; bài về nhà 5–10 bài, không có dạng chưa dạy.
- [ ] `answers: "separate"`; file `GA_…_DAP_AN.docx` đủ đáp án cho **mọi** câu/bài, cùng thứ tự; mọi bài tính toán có `check`.
