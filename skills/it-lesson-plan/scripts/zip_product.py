# -*- coding: utf-8 -*-
"""Đóng gói 3_SAN_PHAM.zip — zip PHẲNG: đáp án mẫu + template trống + README.txt.

Ghi thẳng vào thư mục bài bằng writestr nên không để lại file tạm nào.
README.txt luôn được thêm, bắt buộc ASCII không dấu (mở bằng Notepad mọi máy).

`pack()` tự chèn dòng `Giao vien: <tên bỏ dấu>` ở đầu README (form chuẩn S-9) — chèn ở đây
chứ không ở từng script bài, để mọi gói sản phẩm đều mang chữ ký dù script bài viết sau này.
Chưa cấu hình tên giáo viên ⇒ không chèn gì, chỉ cảnh báo stderr.

Dùng: from zip_product import pack
      pack(TGT, {"DAP_AN_X.sb3": dapan_path, "TEMPLATE_X.sb3": tpl_path}, readme)
"""
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "howls-core" / "scripts"))
from config import ascii_name, load_config, signature_text, warn_unconfigured  # noqa: E402

README_NAME = "README.txt"
TEACHER_PREFIX = "Giao vien:"


def _blob(value):
    """Path → đọc file; bytes → giữ nguyên; str → nội dung text UTF-8."""
    if isinstance(value, Path):
        return value.read_bytes()
    if isinstance(value, bytes):
        return value
    return value.encode("utf-8")


def sign_readme(readme, cfg=None):
    """Thêm dòng `Giao vien: <tên bỏ dấu>` ở đầu README nếu chưa có. Gọi hai lần không nhân đôi dòng."""
    if any(ln.startswith(TEACHER_PREFIX) for ln in readme.splitlines()):
        return readme
    name = ascii_name(signature_text(cfg if cfg is not None else load_config()))
    if not name:
        warn_unconfigured("zip")
        return readme
    return f"{TEACHER_PREFIX} {name}\n\n{readme}"


def pack(tgt_dir, files, readme, name="3_SAN_PHAM.zip", extract=False):
    """Ghi <tgt_dir>/<name>. files: {tên trong zip: bytes | str | Path}.

    Thứ tự trong zip = thứ tự files, README.txt cuối cùng. Trả Path file zip.
    extract=True ghi thêm bản giải nén ra <tgt_dir>/3_SAN_PHAM/ — vài bài
    PowerPoint nguồn giữ thư mục này song song với zip; mặc định tắt vì chuẩn V2
    chỉ giao nộp file zip.
    """
    assert README_NAME not in files, f"{README_NAME} truyền qua tham số readme"
    readme = sign_readme(readme)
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
