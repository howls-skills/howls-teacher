# Khung giáo án chuyên đề Toán

Khung này rút từ các giáo án thật đang dùng (Tổng – Hiệu, Tổng – Tỉ, Tỉ số phần trăm, Chuyển động).
Giáo án chuyên đề là **tài liệu tự chạy**: thầy phát ra, học sinh đọc lý thuyết → làm bài → tự đối chiếu đáp án.

**Không có trong giáo án này** (quyết định của người dùng, không tự thêm):
timeline theo phút · mục tiêu kiểu Bloom ("Sau bài học, HS có thể…") · khởi động/trò chơi · exit ticket ·
mục "phương pháp – phương tiện dạy học" · rubric đánh giá.

---

## 1. Ba phần cố định

```
GIÁO ÁN CHUYÊN ĐỀ – <TÊN CHUYÊN ĐỀ VIẾT HOA>
Toán lớp <N> – <Ôn tập hè / Buổi số …>

PHẦN I. LÝ THUYẾT VÀ CÁC DẠNG TOÁN ĐIỂN HÌNH
  1. Kiến thức cần nhớ
  2. Phân loại các dạng toán và ví dụ minh họa
     Dạng 1. …
     Dạng 2. …
PHẦN II. HỆ THỐNG BÀI TẬP
  A. TRẮC NGHIỆM                     (8–10 câu, đánh Câu 1 → Câu 10)
  B. TỰ LUẬN
     CẤP 1 – KHỞI ĐỘNG               (Bài 1 → …)
     CẤP 2 – VẬN DỤNG                (đánh số tiếp)
     CẤP 3 – VẬN DỤNG CAO            (đánh số tiếp)
  C. BÀI TẬP VỀ NHÀ                  (đánh số tiếp)
PHẦN III. ĐÁP ÁN – HƯỚNG DẪN GIẢI    (đúng thứ tự trên, ngắt trang riêng)
```

Tiêu đề phải viết **đúng nguyên văn** như trên. Trong JSON dùng `part1_title`/`part2_title`/`part3_title`
chỉ khi chuyên đề đòi tên khác (hiếm).

Độ dài mục tiêu: **6–10 trang A4**. Phần I chiếm 1,5–3 trang; phần II 2–4 trang; phần III 2–3 trang.
Chuyên đề nhỏ (một dạng duy nhất, VD "Chia có dư") có thể còn 4–5 trang — đừng độn cho đủ.

---

## 2. PHẦN I – Lý thuyết và các dạng toán

### 1. Kiến thức cần nhớ
3–8 dòng: định nghĩa ngắn, công thức, quy tắc, bảng công thức nếu có nhiều. Không chứng minh.
Vào JSON qua `notes[]` (mỗi dòng một chuỗi) hoặc `theory[].table` khi cần bảng hai cột.

> *Mẫu thật (Tổng – Hiệu):* "Cách 1: Tìm số bé trước — Số bé = (Tổng − Hiệu) : 2 … **Lưu ý:** Khi làm bài,
> nên chọn cách tính tạo ra phép tính nhẩm thuận lợi hơn, ví dụ tạo số tròn chục, tròn trăm."

### 2. Phân loại các dạng toán và ví dụ minh họa
Số dạng: **3–6**. Ít hơn 3 thì chuyên đề quá hẹp; nhiều hơn 6 thì tách thành hai buổi.
Thứ tự dạng đi từ trực tiếp → gián tiếp → biến đổi trạng thái → nâng cao.

**Mỗi Dạng bắt buộc đủ 4 mục, theo đúng thứ tự:**

| Mục | Nội dung | Độ dài |
|---|---|---|
| **Nhận dạng** | Dấu hiệu *nhìn thấy trong đề*: từ khoá, dữ kiện nào được cho, dữ kiện nào bị giấu | 1–2 câu |
| **Các bước giải** | Đánh số (1) (2) (3)… mỗi bước một hành động làm được ngay | 3–5 bước |
| **Ví dụ mẫu** | 1 bài + lời giải **đầy đủ, đúng văn phong cấp học** (xem `../../math-knowledge/references/loi-giai/<cap>.md`) | 1 bài, tối đa 2 với dạng khó |
| **Lỗi thường gặp & mẹo** | Bộ ba: *học sinh làm gì – vì sao sai – giáo viên xử lý / mẹo nhớ* | 1–2 lỗi |

Bộ ba của mục Lỗi viết liền một dòng, ví dụ:

> Học sinh **cộng số phần** thay vì trừ — vì vừa học tổng–tỉ ở buổi trước nên phản xạ theo thói quen —
> *xử lý:* bắt học sinh khoanh từ khoá trước khi tính; *mẹo:* "hơn/kém" → **hiệu** → **trừ** số phần.

> *Mẫu thật (Tổng – Tỉ):* "Nhầm với toán Tổng − Hiệu → Phân tích từ khoá: 'Hơn kém' là Hiệu;
> 'Gấp', 'Bằng một phần mấy' là Tỉ số."

> *Mẫu thật (Tổng – Hiệu, Dạng 4 – bài toán tuổi):* "Kiến thức cốt lõi: hiệu số tuổi của hai người
> luôn không đổi theo thời gian."

### Map Phần I ↔ Phần II
Cuối mỗi Dạng thêm một dòng in nghiêng chỉ đúng số bài luyện tập tương ứng:

```
Luyện tập tương ứng: Bài 3, 7, 12.
```

hoặc dạng chi tiết hơn (như giáo án Tỉ số phần trăm):

```
Luyện tập tương ứng: Bài 3 (Cấp 1 – Khởi động), Bài 7 (Cấp 2 – Vận dụng), Bài 12 (Cấp 3 – Vận dụng cao).
```

Quy tắc: **mỗi dạng phải xuất hiện ở ít nhất 2 trong 3 cấp**; không có dạng nào trong Phần I mà
Phần II không có bài. Ngược lại, không có bài nào ở Phần II không thuộc dạng nào — nếu có, bổ sung Dạng.

---

## 3. PHẦN II – Hệ thống bài tập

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

**Tỉ lệ bài mẫu / bài mới**: nếu người dùng đưa file đề gốc, giữ **60–70 % bài nguyên văn từ đề mẫu**
(`"source": "mau"`) và **30–40 % bài tự soạn** (`"source": "moi"`) để lấp lỗ hổng dạng còn thiếu.
Không có đề gốc thì 100 % `moi`. Bài `moi` được ghi "(bài bổ sung)" trong phần đáp án.

`space`: 0 cho mọi bài (học sinh làm vào vở). Chỉ đặt khi thầy yêu cầu chừa chỗ.

---

## 4. PHẦN III – Đáp án – Hướng dẫn giải

- Ngắt trang trước phần III (`"answers": "inline"` làm sẵn).
- Trắc nghiệm: bảng ngang `Câu | 1 | 2 | … ` + dòng `Đáp án | A | D | C | …`, rồi 1 dòng giải thích
  cho mỗi câu có bẫy.
- Tự luận: giữ nguyên tiêu đề CẤP 1 / CẤP 2 / CẤP 3 / BÀI TẬP VỀ NHÀ, mỗi bài mở đầu
  `Bài N. Hướng dẫn giải:` rồi lời giải đầy đủ, kết bằng `Đáp số: …`.
- Lời giải phải **giải được bằng kiến thức của lớp đó** (đối chiếu `math-knowledge/references/chuong-trinh/<cap>.md`).
  Tiểu học: lời giải + phép tính + Đáp số, không đặt ẩn. THCS: được đặt ẩn, lập luận có căn cứ.
- Mọi bài có tính toán phải có khoá `check` để `math_verify.py check-json` chạy được.

---

## 5. Ví dụ JSON rút gọn của một Dạng

```json
"theory": [
  { "heading": "1. Kiến thức cần nhớ", "level": 2,
    "lines": ["Số bé = Tổng : (a + b) × a", "Số lớn = Tổng − Số bé"] },
  { "heading": "2. Phân loại các dạng toán và ví dụ minh họa", "level": 2, "lines": [] },
  { "heading": "Dạng 2. Tổng bị giấu (nửa chu vi, trung bình cộng)", "level": 3,
    "lines": [
      "**Nhận dạng:** đề không cho thẳng tổng mà cho *chu vi*, *trung bình cộng*, hoặc \"cả hai … được …\".",
      "**Các bước giải:** (1) Tính tổng thật: chu vi : 2 hoặc TBC × 2. (2) Vẽ sơ đồ theo tỉ số. (3) Tìm tổng số phần. (4) Tìm số bé, số lớn. (5) Trả lời đúng câu hỏi của đề (có thể là diện tích, không phải hai số).",
      "**Lỗi thường gặp & mẹo:** học sinh lấy thẳng chu vi làm tổng — vì quen bài Dạng 1 cho tổng sẵn — *xử lý:* yêu cầu viết dòng \"Nửa chu vi là:\" trước khi vẽ sơ đồ; *mẹo:* \"thấy chu vi thì chia đôi đã rồi mới chia phần\".",
      "*Luyện tập tương ứng: Bài 9, 15, 26.*"
    ],
    "examples": [
      { "text": "Một mảnh vườn hình chữ nhật có chu vi 90 m, chiều rộng bằng 2/3 chiều dài. Tính chiều dài và chiều rộng.",
        "solution": [
          "Nửa chu vi mảnh vườn là:",
          "  90 : 2 = 45 (m)",
          "Tổng số phần bằng nhau là:",
          "  2 + 3 = 5 (phần)",
          "Chiều rộng mảnh vườn là:",
          "  45 : 5 × 2 = 18 (m)",
          "Chiều dài mảnh vườn là:",
          "  45 − 18 = 27 (m)",
          "Đáp số: Chiều rộng 18 m; chiều dài 27 m."
        ] }
    ] }
]
```

`level: 2` cho hai mục lớn của Phần I, `level: 3` cho từng Dạng. Các mục **Nhận dạng / Các bước giải /
Lỗi thường gặp & mẹo** nằm trong `lines` (in đậm bằng `**…**`); **Ví dụ mẫu** nằm trong `examples[]`
để `build_docx.py` in đúng khối thụt lề của lời giải.

---

## 6. Checklist trước khi xuất file

- [ ] Đủ 3 phần, tiêu đề đúng nguyên văn.
- [ ] Mỗi Dạng đủ 4 mục; mục Lỗi viết theo bộ ba *làm gì – vì sao – xử lý/mẹo*.
- [ ] Mỗi Dạng có dòng "Luyện tập tương ứng"; số bài trỏ tới có thật.
- [ ] Trắc nghiệm 8–10 câu; đáp án đúng rải đều A/B/C/D.
- [ ] Ba cấp mỗi cấp 4–6 bài; số `Bài` chạy liên tục, không nhảy cóc, không lặp.
- [ ] Bài tập về nhà 5–10 bài, không có dạng chưa dạy ở phần I.
- [ ] Phần III đủ đáp án cho **mọi** câu/bài, cùng thứ tự.
- [ ] Không dùng kiến thức vượt lớp (đối chiếu `math-knowledge/references/chuong-trinh/`).
- [ ] Mọi bài tính toán có `check`; chạy `math_verify.py check-json` không lỗi.
- [ ] Tổng 6–10 trang A4.
