#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm tra 3_SAN_PHAM.zip đã đóng gói có đúng quy cách không.

Dùng: python check_zip.py file.zip [--config path.json]

Kiểm tra:
  - zip phẳng (không thư mục con) và mở được
  - có README.txt, nội dung ASCII không dấu (Notepad máy nào cũng đọc)
  - README.txt có dòng `Giao vien: <tên bỏ dấu>` khi config đã cấu hình
    (chưa cấu hình ⇒ SKIP, không phải FAIL)
  - ngoài README.txt còn ít nhất một file sản phẩm (đáp án mẫu / template)
Thoát 0 nếu OK, 1 nếu có lỗi. In từng dòng OK/FAIL/SKIP.
"""
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "howls-core" / "scripts"))
from config import ascii_name, load_config, signature_text  # noqa: E402
from checks import Reporter  # noqa: E402
from zip_product import README_NAME, TEACHER_PREFIX  # noqa: E402


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__); return 2
    opt = {argv[i]: argv[i + 1] for i, a in enumerate(argv) if a.startswith("--") and i + 1 < len(argv)}
    cfg = load_config(opt.get("--config"))
    path = Path(args[0])
    r = Reporter()

    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        r.check(all("/" not in n for n in names), f"zip phẳng ({len(names)} file: {', '.join(names)})")
        has_readme = README_NAME in names
        r.check(has_readme, f"có {README_NAME}")
        r.check(len([n for n in names if n != README_NAME]) >= 1,
                "có file sản phẩm ngoài README.txt")
        readme = z.read(README_NAME).decode("utf-8") if has_readme else ""

    r.check(readme.isascii(), f"{README_NAME} ASCII không dấu")
    want = ascii_name(signature_text(cfg))
    if want:
        line = f"{TEACHER_PREFIX} {want}"
        r.check(line in readme.splitlines(), f"{README_NAME} có dòng '{line}'")
    else:
        r.skip("dòng tên giáo viên (chưa cấu hình giáo viên)")
    return r.finish()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
