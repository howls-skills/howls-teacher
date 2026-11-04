# Schema JSON tài liệu (đầu vào của `scripts/build_docx.py`)

Một file JSON = một tài liệu. Viết nội dung vào JSON rồi chạy
`python scripts/build_docx.py _build/tai_lieu.json tai_lieu.docx` (JSON luôn đặt trong `_build/` cạnh docx). Mẫu đầy đủ trong `assets/samples/`.

## Khoá cấp tài liệu

| Khoá | Bắt buộc | Ý nghĩa |
|---|---|---|
| `doc_type` | ✔ | `worksheet` (phiếu bài tập) · `exam` (đề kiểm tra) · `lesson_plan` (giáo án chuyên đề 3 phần) |
| `title` | ✔ | Tiêu đề in đậm: `PHIẾU BÀI TẬP – CHUYỂN ĐỘNG ĐỀU`, `ĐỀ KIỂM TRA 15 PHÚT`, tên chuyên đề |
| `subtitle` | | Dòng phụ (giáo án): `Toán 6 – Kết nối tri thức – Bài 4`. **Phiếu bài tập Toán không đặt** (không in dòng phụ đề). **Không in ở `exam`** — đề kiểm tra không ghi tên chương/bài/phạm vi |
| `grade`, `subject`, `topic` | | Siêu dữ liệu (không in), dùng để kiểm tra chương trình |
| `student_line` | | Dòng "Họ và tên … Trường …". Mặc định **true** cho mọi tài liệu phát cho học sinh (`worksheet`, `exam`, đề cương, giáo án lý thuyết; `exam` kèm "Điểm"). Chỉ không in ở file đáp án và giáo án kịch bản giáo viên (đặt `"student_line": false`). Chi tiết: xem `quy-cach-tai-lieu.md §S-13` |
| `show_brand` | | `true` ⇒ khối tiêu đề 2 cột brand \| tên đề. Mặc định **false**: một tiêu đề in đậm căn giữa (+ `subtitle` nếu có). Signature giáo viên vẫn ở header mọi trang |
| `balance_mcq` | | Mặc định `true`: script hoán vị phương án để đáp án đúng rải đều A/B/C/D (giữ nguyên nội dung câu, kể cả câu mẫu; bỏ qua câu `fixed_options`). Đặt `false` khi muốn giữ đúng thứ tự phương án của đề gốc |
| `show_levels` | | `true` in nhãn `[NB]/[TH]/[VD]/[VDC]` cạnh số bài (bản giáo viên) |
| `show_source` | | Ghi "(bài bổ sung)" trong đáp án cho bài `source: "moi"`. Mặc định: tự bật khi tài liệu có ít nhất một bài `source: "mau"` (trộn mẫu + mới), tắt khi toàn bộ là bài mới. Bài có `source_ref` luôn được ghi "(nguồn: …)" |
| `notes` | | Danh sách dòng "Kiến thức cần nhớ" (giáo án: mục 1 phần I). **Phiếu bài tập Toán không đặt** (lý thuyết nằm ở giáo án); có `notes` thì phiếu in mục A. KIẾN THỨC CẦN NHỚ + `problems_title` |
| `theory` | | Chỉ `lesson_plan`: các khối lý thuyết/dạng toán (xem dưới) |
| `objectives` | | Chỉ `lesson_plan`: 2–4 dòng mục tiêu, in trong khung |
| `sections` | ✔ | Danh sách phần bài tập (xem dưới) |
| `answers` | | `separate` (mặc định) · `inline` · `none`. Chi tiết quy tắc tách file: xem `quy-cach-tai-lieu.md §Mặc định answers: separate` |
| `footer_note` | | Dòng kết thúc tài liệu. Mặc định `--- Hết ---` cho `worksheet` và `lesson_plan`, `--------- HẾT ---------` cho `exam`. Đặt chuỗi khác để ghi đè; đặt `"footer_note": ""` ⇒ không in dòng kết (xem `quy-cach-tai-lieu.md §S-6`) |
| `time_minutes` | | Đề kiểm tra: thời gian làm bài |
| `subject_line` | | Khoá cũ: bị bỏ qua và cảnh báo qua stderr (v3 không in dòng môn; xem `quy-cach-tai-lieu.md §S-5`) |
| `exam_codes` | | Đề kiểm tra: mặc định `["01","02"]` (01 = ĐỀ LẺ, 02 = ĐỀ CHẴN, đổi tên qua `exam_code_names`) ⇒ mỗi mã một file `_DE_01.docx`, `_DE_02.docx`; xáo thứ tự câu trắc nghiệm và phương án theo mã, tự luận giữ thứ tự; đáp án gộp trong `_DAP_AN.docx`. **Mã thứ 2 trở đi phải có nội dung riêng qua `variants`** (thiếu ⇒ cảnh báo) |
| `variants` | | Đề nhiều mã: `{"02": {"sections": [...]}}` — nội dung riêng của mã (cùng shape `sections`), mã không có dùng `sections` gốc. Cùng ma trận với mã gốc (số câu, `unit`, `level`, `points`, dạng) nhưng **đổi số liệu và câu chữ/ngữ cảnh**, không chỉ đổi thứ tự. `_DAP_AN.docx` in phân bố + hướng dẫn giải cho từng mã; `math_verify.py check-json` kiểm cả `variants` |
| `exam_code` | | Một mã đề duy nhất (không xáo) |
| `instructions` | | Đề kiểm tra: dòng hướng dẫn in nghiêng |
| `scoring` | | Đề kiểm tra: mô tả thang điểm in trong file đáp án |
| `part1_title`, `part2_title`, `part3_title` | | Giáo án: đổi tên 3 phần nếu cần. `"part1_title": ""` ⇒ không in heading Phần I (giáo án tự đặt mục I/II/III trong `theory[]`) |
| `title_lines` | | Khoá cũ: bị bỏ qua và cảnh báo qua stderr (v3 giáo án dùng 1 dòng tiêu đề; xem `quy-cach-tai-lieu.md §S-14`) |
| `answers_title` | | Đổi tiêu đề phần đáp án (áp dụng cho mọi loại tài liệu, cả `separate` và `inline`), VD `GỢI Ý CHẤM (dành cho giáo viên)`. Mặc định: file đáp án riêng `_DAP_AN.docx` và đáp án đề ⇒ `ĐÁP ÁN – <title>`; `answers: "inline"` ⇒ `ĐÁP ÁN – HƯỚNG DẪN GIẢI` (giáo án: `part3_title`, xem `quy-cach-tai-lieu.md §S-15`) |

## `sections[]`

```json
{ "title": "B. TỰ LUẬN – CẤP 1. KHỞI ĐỘNG",
  "part": "B. Tự luận",       // tuỳ chọn: mục cha của section (xem dưới)
  "kind": "essay",            // essay (Bài N.) · mcq (Câu N., 4 phương án) · truefalse (Câu N., 4 ý Đ/S) · fill (Bài N., điền chỗ chấm)
  "intro": "…",               // tuỳ chọn, in nghiêng dưới tiêu đề phần
  "numbering": "restart",     // tuỳ chọn: đánh số lại từ 1 (mặc định: tiếp tục xuyên suốt tài liệu)
  "page_break_before": true,  // tuỳ chọn: ngắt trang trước tiêu đề phần này (dạng mở rộng / nâng cao in rời)
  "shuffle": true,            // đề nhiều mã: xáo thứ tự bài trong phần (mặc định: mcq/truefalse true, essay false)
  "points_each": 0.25,        // đề kiểm tra: điểm mỗi câu ⇒ tự sinh dòng "Chọn chữ cái … (16 câu × 0,25 điểm = 4 điểm)"; phân số ghi "2/3" (chuỗi) hoặc 2/3
  "problems": [ … ] }
```

**Mục cha `part`** (phiếu bài tập có cả trắc nghiệm và tự luận): đặt `"part": "A. Trắc nghiệm"` cho section trắc
nghiệm (title trùng part ⇒ chỉ in một lần) và `"part": "B. Tự luận"` cho mọi section Dạng. `build_docx.py` in `part`
khi đổi phần, tiêu đề section lùi xuống một cấp (cả đề lẫn file đáp án). Không section nào có `part` ⇒ như cũ.

```json
"sections": [
  { "part": "A. Trắc nghiệm", "title": "A. Trắc nghiệm", "kind": "mcq", "problems": [ … ] },
  { "part": "B. Tự luận", "title": "Dạng 1. Nhận biết …", "kind": "essay", "problems": [ … ] },
  { "part": "B. Tự luận", "title": "Dạng 2. …", "kind": "essay", "problems": [ … ] } ]
```

Số thứ tự: `Bài` cho essay/fill, `Câu` cho mcq/truefalse; mỗi loại đếm riêng và **tiếp tục qua các phần** (giáo án: Bài 1–20 chạy liên tục qua CẤP 1/2/3). Muốn đặt nhãn tay: `"label": "Bài 3*."`.

## `problems[]`

| Khoá | Ý nghĩa |
|---|---|
| `text` ✔ | Đề bài. Hỗ trợ `**đậm**`, `*nghiêng*`, phân số xếp tầng `{tử/mẫu}` (xem dưới). Ký hiệu: `×`, `:`, `−`, `3,5`, `12.000 đồng`, `cm²`, `∈`, `≤` |
| `level` | `NB` · `TH` · `VD` · `VDC` (hoặc viết đầy đủ) |
| `source` | `mau` = lấy nguyên văn từ đề mẫu / SGK · `moi` = tự soạn |
| `source_ref` | Vị trí ở tài liệu gốc, in trong đáp án "(nguồn: …)": `"BT Tổng tỉ.docx – Bài 3"`, `"SGK Toán 5 KNTT tập 2, tr. 12, Bài 2"`. Quy ước `<Tên nguồn> – <mục> – <bài/ý>`: `"Bai 4 (Toan_6/Tai_lieu) – Dạng 2 – Bài 1 ý 3"`, `"Phân dạng Toán 6 T1 (CĐOT) – Bài 4 – Mục C – Câu 16"`; bài ghép nhiều nguồn nối bằng "; ". Bài SGK thay số thêm hậu tố `(đã thay số)`: `"SGK Toán 6 KNTT tập 1 – tr. 17 – Bài 1.21 (đã thay số)"`. Bắt buộc với mọi bài `source: "mau"` — thầy cần tra lại tài liệu gốc khi chữa |
| `unit` | Bài/chủ đề gốc (đề kiểm tra: dùng cho bảng "Phân bố nội dung") |
| `parts` | `["a) …", "b) …"]` các ý nhỏ, in thụt vào. Từ 3 ý và ý ngắn ⇒ tự xếp 2–3 cột (phép tính nhiều dòng viết ở đây, không gộp vào `text`) |
| `hint` | Gợi ý in nghiêng dưới đề (bài thử thách) |
| `space` | Phiếu/giáo án: số dòng trống, mặc định 0 (làm vào vở). Đề kiểm tra tự luận: số **dòng chấm** `……`, mặc định theo điểm (≤1đ: 4, 2đ: 6, ≥3đ: 8) |
| `points` | Điểm. Phiếu: `Bài 1. (2 điểm)`; đề kiểm tra: `Bài 1 (2đ):` |
| `options` | MCQ: đúng 4 chuỗi, thứ tự A B C D |
| `fixed_options` | MCQ: `true` = không xáo phương án khi tạo nhiều mã đề (VD "Cả A và B") |
| `statements` | truefalse: `[{"text": "…", "answer": true}, …]` đúng 4 ý |
| `answer` | Đáp số ngắn (essay) · chữ cái `"B"` (mcq) |
| `solution` | Lời giải: danh sách dòng (essay) hoặc một chuỗi (mcq: giải thích + vì sao phương án nhiễu sai). Dòng bắt đầu `Đáp số:` tự căn phải; dòng bắt đầu 2 khoảng trắng = phép tính, thụt thêm |
| `check` | Chuỗi hoặc danh sách biểu thức kiểm chứng máy chạy: `"48/(1+3)*1 == 12"`, `"x^2-5x+6 = 0 ; x=2"` (quan hệ ; gán biến), `"a+b==48 and a==3b ; a=36 b=12"`. Chạy bằng `math_verify.py check-json`. Mọi bài có tính toán **phải** có `check` |
| `figure` | Đường dẫn ảnh (PNG/JPG) chèn căn giữa ngay sau đề bài — tương đối thư mục chứa file JSON, ví dụ `"hinh/bai1_hcn.png"`. Không tìm thấy file ⇒ chỉ cảnh báo, không chặn build |
| `figure_width` | Bề rộng ảnh (cm), mặc định `6` |
| `answer_figure` | Ảnh chèn trong phần đáp án (hình lời giải), cùng quy tắc với `figure` |

## Phân số xếp tầng `{tử/mẫu}`

Mọi trường text (`title`, `notes`, `text`, `parts`, `hint`, `options`, `solution`, `theory[].lines`, ô bảng…) đều đi qua `rich()` nên nhận cú pháp này.

| Viết | In ra |
|---|---|
| `{1/4}` | phân số xếp tầng, gạch ngang, chữ số **thẳng** (không nghiêng) |
| `10{1/4}` | hỗn số — phần nguyên là chữ thường, phân số dính ngay sau |
| `{2x + 1/3}` | tử/mẫu được phép có chữ, khoảng trắng, `×`, `−`, `√` (khoảng trắng hai đầu tự cắt) |
| `**Đáp số: {41/4} kg**` | phân số trong `**đậm**` / `*nghiêng*` vẫn đúng đậm + màu của ngữ cảnh |
| `3/4` | **không** có ngoặc nhọn ⇒ giữ nguyên một dòng như cũ (dùng cho tỉ số trong câu, `points_each`) |
| `\{`, `\}` | in ngoặc nhọn thật (giống cơ chế `\*` để in dấu sao) |

Giới hạn: tử và mẫu **không** được chứa `{`, `}` hay dấu `/` thứ hai ⇒ không lồng phân số, không viết phân số tầng. Cần phân số phức tạp hơn thì tách thành nhiều bước trong `solution`.

Trường `check` là biểu thức cho máy chạy, **không** dùng cú pháp này — vẫn viết tường minh `"10 + 1/4 == 41/4"` hoặc `"Rational(41,4)"`.

## `theory[]` (giáo án)

```json
{ "heading": "Dạng 2. Cho tổng và tỉ số gián tiếp", "level": 3,
  "lines": ["**Nhận dạng:** …", "**Các bước:** (1) … (2) …", "- gạch đầu dòng", "**Lỗi thường gặp:** …"],
  "code": ["for i in range(3):", "    print(i)"],
  "table": {"headers": ["Đại lượng", "Công thức"], "rows": [["Vận tốc", "v = s : t"]]},
  "box": {"title": "Mẹo", "lines": ["…"]},
  "figure": "hinh/dang2_minh_hoa.png", "figure_width": 6,
  "examples": [{"text": "…", "solution": ["…", "Đáp số: …"], "figure": "hinh/vd1.png"}] }
```

Thứ tự in trong một khối: `heading` → `lines` → `code` → `table` → `box` → `figure` → `examples`; mọi khoá đều tuỳ chọn. `code` = danh sách dòng in font đơn cách (Courier New), giữ nguyên khoảng trắng thụt lề, không tô nền; cần code nằm **sau** bảng ⇒ tách thành khối kế tiếp chỉ có `code`. `figure`/`figure_width` như ở `problems[]` (tương đối thư mục JSON); trong `examples[]`, ảnh in sau lời giải.

`level` 1 = mục lớn có gạch chân (I. MỤC TIÊU), 2 = mục lớn (2. Các dạng toán), 3 = từng dạng. Dòng trong `lines` bắt đầu `- ` thành gạch đầu dòng; bắt đầu `  - ` (2 khoảng trắng) thành gạch đầu dòng **cấp 2** thụt vào. `notes` cũng nhận `  - ` cho ý con dưới một ý lớn. Quy tắc viết tuân theo quy tắc **mỗi dòng một ý** (chi tiết xem `quy-cach-tai-lieu.md §Quy tắc "mỗi dòng một ý"`).

## Ví dụ tối thiểu

```json
{ "doc_type": "worksheet", "title": "PHIẾU BÀI TẬP – PHÉP NHÂN",
  "sections": [{ "kind": "essay", "problems": [
    { "level": "NB", "source": "moi",
      "text": "Bạn Lan có 6 viên bi, bạn Hùng có số bi gấp 4 lần bạn Lan. Hỏi bạn Hùng có bao nhiêu viên bi?",
      "space": 4, "answer": "24 viên bi",
      "solution": ["Số viên bi của bạn Hùng là:", "  6 × 4 = 24 (viên)", "Đáp số: 24 viên bi."],
      "check": "6*4 == 24" } ] }] }
```
