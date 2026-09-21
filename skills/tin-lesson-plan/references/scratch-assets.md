# Asset Scratch cho bài .sb3

File `.sb3` nhúng asset theo tên `<md5>.<ext>` (md5ext). `sb3.py` kiểm md5 nội dung khớp tên trước
khi nhúng, nên asset phải tải đúng từ thư viện Scratch 3 chứ không tự vẽ lại.

Asset **không commit vào package skill** — mỗi dự án để trong `<chuong>/_assets/`, dùng chung cho
mọi bài của chương.

## Bảng md5ext hay dùng

| md5ext | Là gì |
|---|---|
| `b7853f557e4426412e64bb3da6531a99.svg` | Mèo (Sprite1) — costume1 |
| `0fb9be3e8397c983338cb71dc84d0b25.svg` | Mèo — costume2 (ghép với costume1 thành bước đi) |
| `d66c399ca35a4a14d94ec9c594b29dc6.svg` | Chó (Dog2) — dog2-a |
| `c175ca8709626b61d31565c5cc297024.svg` | Chó (Dog2) — dog2-b |
| `deef1eaa96d550ae6fc11524a1935024.svg` | Gấu (Bear) — bear-a |
| `6f303e972f33fcb7ef36d0d8012d0975.svg` | Gấu (Bear) — bear-b |
| `83c36d806dc92327b9e7049a565c6bff.wav` | Âm thanh Meow (tiếng mèo mặc định) |
| `83a9787d4cb6f3b7632b4ddfebf74367.wav` | Âm thanh pop (tiếng "bụp" ngắn) |
| `cd21514d0531fdffb22204e0ec5ed84a.svg` | Phông nền trắng (backdrop1) |
| `e7c147730f19d284bcd7b3f00af19bb6.svg` | Phông nền Blue Sky |
| `92968ac16b2f0c3f7835a6dacd172c7b.png` | Phông nền Forest (cảnh rừng) |
| `a81668321aa3dcc0fc185d3e36ae76f6.png` | Phông nền Room 1 (cảnh lớp học) |

Cần asset ngoài bảng: mở https://scratch.mit.edu, thêm nhân vật/phông vào một dự án trống, tải dự án
về rồi giải nén `.sb3` lấy tên file — đó chính là md5ext. Thêm dòng vào bảng này cho chương sau dùng.

## Cách tải

```bash
python <skill>/scripts/fetch_assets.py \
    b7853f557e4426412e64bb3da6531a99.svg 83c36d806dc92327b9e7049a565c6bff.wav \
    --dir <chuong>/_assets
```

Trong script build thì gọi như module — chỉ tải những file còn thiếu:

```python
from fetch_assets import fetch

missing = [a for a in NEED if not (ASSETS / a).exists()]
if missing:
    fetch(missing, ASSETS)
```

File đã có và đúng md5 thì bỏ qua, chạy lại bao nhiêu lần cũng được.

## Offline

Không có mạng ⇒ `fetch_assets.py` dừng hẳn (exit 1) và in URL để tải tay. Script build sẽ không
chạy tiếp, **không** sinh asset giả — file .sb3 có asset sai md5 là file hỏng, Scratch mở ra trắng
trơn. Cách gỡ: tải file trên máy khác rồi chép đúng tên `<md5>.<ext>` vào `<chuong>/_assets/`, hoặc
chép lại `_assets/` của chương Scratch đã build trước đó.

## Giấy phép

Nhân vật, phông nền và âm thanh lấy từ thư viện Scratch 3 (scratch.mit.edu), giấy phép
**CC BY-SA 2.0**. README.txt của mọi gói `3_SAN_PHAM.zip` có file .sb3 phải có dòng ghi nguồn:

```
NGUON ASSET: nhan vat, phong nen va am thanh lay tu thu vien Scratch 3
(scratch.mit.edu), giay phep CC BY-SA 2.0.
```
