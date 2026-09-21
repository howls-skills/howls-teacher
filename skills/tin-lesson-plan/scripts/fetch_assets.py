# -*- coding: utf-8 -*-
"""Tải asset thư viện Scratch 3 (costume .svg/.png, sound .wav) về thư mục _assets/.

Tên file trong _assets luôn là <md5>.<ext> đúng như thư viện Scratch — sb3.py kiểm
md5 nội dung trước khi nhúng vào .sb3. File đã có và đúng md5 thì bỏ qua.
Offline hoặc lỗi mạng → dừng hẳn (exit 1), báo user tự tải; không sinh file giả.

Asset thuộc thư viện Scratch 3 (scratch.mit.edu), giấy phép CC BY-SA 2.0 —
README.txt của gói sản phẩm phải ghi nguồn và giấy phép này.

CLI:    python fetch_assets.py <md5ext> [<md5ext> ...] --dir <_assets>
Module: from fetch_assets import fetch; fetch([...], "<chuong>/_assets")
"""
import argparse
import hashlib
import sys
import urllib.error
import urllib.request
from pathlib import Path

URL = "https://assets.scratch.mit.edu/internalapi/asset/{}/get/"


def download(md5ext, dest_dir):
    """Tải 1 asset về dest_dir. Trả mô tả kết quả; md5 không khớp → dừng."""
    dst = Path(dest_dir) / md5ext
    want = md5ext.rsplit(".", 1)[0]
    if dst.exists() and hashlib.md5(dst.read_bytes()).hexdigest() == want:
        return "có sẵn"
    req = urllib.request.Request(URL.format(md5ext),
                                 headers={"User-Agent": "Mozilla/5.0"})
    data = urllib.request.urlopen(req, timeout=30).read()
    got = hashlib.md5(data).hexdigest()
    if got != want:
        raise SystemExit(f"md5 sai {md5ext}: nhận {got}")
    dst.write_bytes(data)
    return f"tải {len(data)} B"


def fetch(md5exts, dest_dir):
    """Tải nhiều asset vào dest_dir (tự tạo). Trả Path thư mục.

    Lỗi mạng → SystemExit(1) kèm URL để tải tay, không nuốt lỗi.
    """
    dest = Path(dest_dir)
    dest.mkdir(parents=True, exist_ok=True)
    try:
        for md5ext in md5exts:
            print(f"  {md5ext}  →  {download(md5ext, dest)}")
    except (urllib.error.URLError, TimeoutError) as e:
        sys.exit(f"OFFLINE hoặc lỗi mạng: {e}\n"
                 f"Tải thủ công {URL} rồi lưu đúng tên <md5>.<ext> vào {dest}")
    return dest


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Tải asset Scratch theo md5ext.")
    ap.add_argument("md5ext", nargs="+", help="tên asset dạng <md5>.<svg|png|wav>")
    ap.add_argument("--dir", required=True, help="thư mục _assets đích")
    args = ap.parse_args()
    print("Xong. Tất cả asset trong", fetch(args.md5ext, args.dir))
