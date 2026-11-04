---
name: howls-signature
description: Dùng khi người dùng muốn đặt, đổi, xoá hoặc xem thông tin ký tên in trên tài liệu dạy học — tên giáo viên trên header, tên lớp / thương hiệu, số Zalo / điện thoại liên hệ, chân trang, font, cỡ chữ, lề, mặc định đáp án — kể cả nói ngắn như "ký tên GV Nguyễn Văn A", "đổi tên trên phiếu", "thêm số Zalo vào tài liệu", "bỏ dòng Zalo / xoá liên hệ trên tài liệu", "chân trang ghi …", "tài liệu đang in tên ai", "dùng tên này cho mọi dự án / cả máy", hoặc khi build_docx cảnh báo "chưa cấu hình tên giáo viên". Người dùng không cần biết terminal. Không dùng để soạn nội dung tài liệu (math-worksheet, math-lesson-plan).
---

# howls-signature — cấu hình chữ ký giáo viên bằng chat

Người dùng chỉ nói; mọi lệnh do Claude chạy. **Không bao giờ** bảo người dùng "mở terminal", "chạy `config.py`", "sửa file JSON". Không tự sửa `howls.config.json` bằng tay — luôn qua script để giữ đúng khoá và định dạng.

Script: `../howls-core/scripts/config.py` — đường dẫn tương đối từ thư mục skill này, đúng khi `howls-signature` và `howls-core` được cài cạnh nhau (mặc định của `install.sh` / `npx skills`); skill này không hoạt động nếu thiếu `howls-core`. Chạy từ thư mục dự án của người dùng để `./howls.config.json` nằm đúng chỗ.

## Quy trình

1. **Xem hiện trạng** — `python ../howls-core/scripts/config.py` (exit 1 = chưa có tên giáo viên). `--path` in file đang có hiệu lực.
2. **Dịch lời nói → trường** theo bảng dưới. Nhiều thay đổi trong một câu ⇒ ghi hết trong một lần `--set`. Có phần không rõ ⇒ ghi ngay các trường đã rõ, hỏi phần còn lại bằng một câu gộp.
3. **Chốt scope** — mặc định project (`./howls.config.json`). Người dùng nói "mọi dự án / cả máy / mặc định chung / global" ⇒ thêm `--global` (`~/.config/howls/config.json`).
4. **Ghi** — `python ../howls-core/scripts/config.py --set teacher="…" brand="…" [--global]`. Xoá một trường ⇒ đặt rỗng: `contact=""`.
5. **Báo lại** trong chat: các trường vừa đổi + đường dẫn file + các nơi thấy thay đổi khi đổi `teacher`: **header docx** mọi trang, dòng chữ ký trên **cover slide** (slide 1 bài Tin học), và dòng `Giao vien: <tên bỏ dấu>` ở đầu file **README.txt trong zip** sản phẩm Tin học. Nhắc lại: `brand`/`contact` chỉ in khi JSON tài liệu có `show_brand: true`. Nếu đổi `slide_font`, nêu font mới áp dụng cho slide (khối code giữ Courier New). Nếu chính phiên này vừa dựng artifact ⇒ dựng lại từ nguồn rồi báo file mới; không tự dựng lại file cũ của phiên khác.

## Lời nói → trường

| Người dùng nói | Trường | Ghi chú |
|---|---|---|
| tên giáo viên, ký tên, tên trên header, "in tên tôi" | `teacher` | ghi đúng nguyên văn, kể cả danh xưng ("GV", "Thầy", "Cô") — không tự thêm/bớt |
| tên lớp, thương hiệu, "Lớp Toán thầy…", trung tâm | `brand` | chỉ in khi JSON tài liệu có `show_brand: true`; nói rõ điều này khi đặt |
| Zalo, số điện thoại, email, liên hệ | `contact` | chỉ in dưới `brand` (cần `show_brand: true`). Muốn hiện trên **mọi** tài liệu ⇒ ghi vào `footer_text` (hoặc `header_text` "GV X – Zalo …") và nói rõ cho người dùng |
| header ghi khác tên giáo viên | `header_text` | rỗng ⇒ dùng `teacher` |
| chân trang, footer, dòng cuối trang | `footer_text` | rỗng ⇒ chỉ số trang |
| watermark, chữ chìm, chữ mờ giữa trang | `watermark` | rỗng ⇒ không in; chỉ in trên docx, slide không có |
| font, phông chữ | `font` | mặc định Times New Roman |
| cỡ chữ | `font_size` | số, mặc định 14 |
| lề, canh lề | `margin_cm` | số cm, mặc định 1.27 |
| đáp án chung file / tách file | `answers_default` | `separate` (mặc định, đáp án ra file `_DAP_AN.docx` riêng) hoặc `inline` |
| font slide, phông chữ slide, phông PowerPoint | `slide_font` | mặc định Montserrat; khối code luôn giữ Courier New. Cảnh báo người dùng: máy chiếu chưa cài Montserrat thì PowerPoint tự thay thế font khi mở (không nhúng font trong file) |

## Quy tắc

- **Đang soạn tài liệu mà chưa có config** ⇒ hỏi đúng một câu "Tên giáo viên in trên header?", ghi `teacher`, tiếp tục soạn. Không hỏi thêm `brand`/`contact`.
- **Người dùng đã nêu tên trong yêu cầu soạn** ("header ghi GV X") ⇒ ghi luôn, không hỏi lại.
- **Project đã có file mà người dùng đòi global** ⇒ vẫn ghi global, nhưng báo: file project sẽ ưu tiên khi làm việc trong thư mục này.
- **Chỉ đổi trường được nhắc**; trường khác giữ nguyên (script tự merge).
- **Không hardcode** tên vào JSON tài liệu hay script.

## Ví dụ

Người dùng: "Từ giờ ký tên GV Trần Thị B, thêm Zalo 0912 345 678 lên tài liệu, font đổi sang Arial."

```bash
python ../howls-core/scripts/config.py --set teacher="GV Trần Thị B" footer_text="Zalo 0912 345 678" font="Arial"
```

Trả lời: "Đã ghi `./howls.config.json`: header mọi trang in GV Trần Thị B, chân trang có Zalo 0912 345 678, font Arial. Áp dụng cho mọi tài liệu dựng từ giờ trong thư mục này."
