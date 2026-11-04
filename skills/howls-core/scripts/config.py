#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Đọc cấu hình signature của giáo viên (tên, thương hiệu lớp, liên hệ...).

Thứ tự tìm file config:
  1. $HOWLS_CONFIG
  2. howls.config.json trong thư mục hiện tại hoặc thư mục cha (đi lên tới /)  ← scope project (mặc định)
  3. ~/.config/howls/config.json                                            ← scope user (fallback)

Dùng:
  python config.py                   # in config đang có hiệu lực (JSON)
  python config.py --path            # in đường dẫn file config đang dùng
  python config.py --init            # hỏi MỘT câu (tên giáo viên) rồi ghi ./howls.config.json (thư mục hiện tại)
  python config.py --init --global   # ... ghi ~/.config/howls/config.json
  python config.py --set teacher="GV Nguyễn Văn A" brand="LỚP TOÁN ..."   # ghi vào file đang dùng, chưa có thì ./howls.config.json
  python config.py --set --global teacher="..."                           # luôn ghi ~/.config/howls/config.json

Người dùng không cần chạy tay: skill howls-signature dịch yêu cầu trong chat thành --set.
"""
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

DEFAULTS = {
    "teacher": "",            # VD: "GV Nguyễn Văn A"  (header phải mọi trang)
    "brand": "",              # VD: "LỚP TOÁN THẦY HOWL" (góc trái khối tiêu đề)
    "contact": "",            # VD: "Zalo 09xx xxx xxx" (tuỳ chọn, dòng dưới brand)
    "header_text": "",        # rỗng => dùng teacher
    "footer_text": "",        # rỗng => chỉ số trang
    "watermark": "",          # chữ chìm chéo giữa mọi trang docx; rỗng => không in
    "font": "Times New Roman",
    "font_size": 14,
    "margin_cm": 1.27,
    "answers_default": "separate",  # separate = đáp án ra file _DAP_AN.docx riêng (mặc định) | inline
    "slide_font": "Montserrat",  # font slide .pptx; khối code luôn Courier New
}

USER_CONFIG = Path.home() / ".config" / "howls" / "config.json"
LOCAL_NAME = "howls.config.json"
LOCAL_CONFIG = Path.cwd() / LOCAL_NAME


def find_config_path(start: Path | None = None) -> Path | None:
    env = os.environ.get("HOWLS_CONFIG")
    if env and Path(env).is_file():
        return Path(env)
    cur = (start or Path.cwd()).resolve()
    for d in [cur, *cur.parents]:
        p = d / LOCAL_NAME
        if p.is_file():
            return p
    if USER_CONFIG.is_file():
        return USER_CONFIG
    return None


def load_config(path: Path | None = None) -> dict:
    """Trả về dict đủ mọi khoá của DEFAULTS + 'configured' + '_path'."""
    p = Path(path) if path else find_config_path()
    cfg = dict(DEFAULTS)
    if p:
        try:
            cfg.update(json.loads(Path(p).read_text(encoding="utf-8")))
        except Exception as e:  # file hỏng: báo rõ, không im lặng
            print(f"[config] Không đọc được {p}: {e}", file=sys.stderr)
    if not cfg["header_text"]:
        cfg["header_text"] = cfg["teacher"]
    cfg["configured"] = bool(cfg["teacher"])
    cfg["_path"] = str(p) if p else ""
    return cfg


# ---------- helper dùng chung (nguồn DUY NHẤT cho docx, pptx, README, script kiểm) ----------

def signature_text(cfg: dict) -> str:
    """Tên giáo viên in trên artifact. Đây là nơi duy nhất còn biểu thức header_text -> teacher."""
    return (cfg.get("header_text") or cfg.get("teacher") or "").strip()


def slide_font(cfg: dict) -> str:
    """Font slide .pptx; rỗng hoặc thiếu khoá => Montserrat."""
    return (cfg.get("slide_font") or DEFAULTS["slide_font"]).strip()


_DASHES = re.compile(r"[\u2013\u2014\u2212]")


def ascii_name(s: str) -> str:
    """Tên giáo viên dạng ASCII không dấu cho README.txt trong zip sản phẩm.

    Đổi gạch Unicode thành '-' TRƯỚC khi bỏ dấu, nếu không NFKD bỏ luôn ký tự và
    để lại hai khoảng trắng dính nhau.
    """
    s = (s or "").replace("đ", "d").replace("Đ", "D")
    s = _DASHES.sub("-", s)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"\s+", " ", s).strip()


def warn_unconfigured(where: str) -> None:
    """Một cảnh báo cho mỗi lệnh khi chưa cấu hình tên giáo viên (artifact vẫn dựng được)."""
    print(f"[{where}] Cảnh báo: chưa cấu hình tên giáo viên (python config.py --init).",
          file=sys.stderr)


def save_config(values: dict, path: Path = LOCAL_CONFIG) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    current = {}
    if path.is_file():
        try:
            current = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            current = {}
    current.update({k: v for k, v in values.items() if k in DEFAULTS})
    path.write_text(json.dumps(current, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return path


def interactive_init(path: Path = LOCAL_CONFIG) -> Path:
    old = load_config(path if path.is_file() else None)
    cur = old.get("teacher", "")
    ans = input(f"Tên giáo viên in trên header (VD: GV Nguyễn Văn A) [{cur}]: ").strip()
    p = save_config({"teacher": ans or cur}, path)
    print(f"Đã ghi {p}. Tuỳ chọn thêm: python config.py --set brand=\"…\" contact=\"…\" footer_text=\"…\"")
    return p


def main(argv):
    if "--init" in argv:
        interactive_init(USER_CONFIG if "--global" in argv else LOCAL_CONFIG)
        return 0
    if "--path" in argv:
        p = find_config_path()
        print(p or "")
        return 0 if p else 1
    if "--set" in argv:
        pairs = [a for a in argv[argv.index("--set") + 1:] if "=" in a and not a.startswith("--")]
        vals = dict(a.split("=", 1) for a in pairs)
        target = USER_CONFIG if "--global" in argv else (find_config_path() or LOCAL_CONFIG)
        print(f"Đã ghi {save_config(vals, Path(target))}")
        return 0
    cfg = load_config()
    print(json.dumps(cfg, ensure_ascii=False, indent=2))
    if not cfg["configured"]:
        print("[config] CHƯA có tên giáo viên. Chạy: python config.py --init", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
