# -*- coding: utf-8 -*-
"""Đóng gói 3_SAN_PHAM.zip — zip PHẲNG: đáp án mẫu + template trống + README.txt.

Ghi thẳng vào thư mục bài bằng writestr nên không để lại file tạm nào.
README.txt luôn được thêm, bắt buộc ASCII không dấu (mở bằng Notepad mọi máy).

Dùng: from zip_product import pack
      pack(TGT, {"DAP_AN_X.sb3": dapan_path, "TEMPLATE_X.sb3": tpl_path}, readme)
"""
import zipfile
from pathlib import Path

README_NAME = "README.txt"


def _blob(value):
    """Path → đọc file; bytes → giữ nguyên; str → nội dung text UTF-8."""
    if isinstance(value, Path):
        return value.read_bytes()
    if isinstance(value, bytes):
        return value
    return value.encode("utf-8")


def pack(tgt_dir, files, readme, name="3_SAN_PHAM.zip", extract=False):
    """Ghi <tgt_dir>/<name>. files: {tên trong zip: bytes | str | Path}.

    Thứ tự trong zip = thứ tự files, README.txt cuối cùng. Trả Path file zip.
    extract=True ghi thêm bản giải nén ra <tgt_dir>/3_SAN_PHAM/ — vài bài
    PowerPoint nguồn giữ thư mục này song song với zip; mặc định tắt vì chuẩn V2
    chỉ giao nộp file zip.
    """
    assert README_NAME not in files, f"{README_NAME} truyền qua tham số readme"
    assert readme.isascii(), f"{README_NAME} phải ASCII không dấu"

    blobs = {fn: _blob(v) for fn, v in files.items()}
    blobs[README_NAME] = readme.encode("utf-8")
    assert all("/" not in fn for fn in blobs), "zip phẳng: tên không có thư mục con"

    tgt = Path(tgt_dir)
    tgt.mkdir(parents=True, exist_ok=True)
    zpath = tgt / name
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for fn, data in blobs.items():
            z.writestr(fn, data)

    names = list(blobs)
    with zipfile.ZipFile(zpath) as z:
        assert z.namelist() == names, z.namelist()

    if extract:
        out = tgt / zpath.stem
        out.mkdir(exist_ok=True)
        for fn, data in blobs.items():
            (out / fn).write_bytes(data)

    print("SAVED", zpath)
    print("CONTENTS:", names)
    return zpath
