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
  python config.py --init            # hỏi tương tác rồi ghi ./howls.config.json (thư mục hiện tại)
  python config.py --init --global   # ... ghi ~/.config/howls/config.json
  python config.py --set teacher="GV Nguyễn Văn A" brand="LỚP TOÁN ..."   # ghi vào file đang dùng, chưa có thì ./howls.config.json
"""
import json
import os
import sys
from pathlib import Path

DEFAULTS = {
    "teacher": "",            # VD: "GV Nguyễn Văn A"  (header phải mọi trang)
    "brand": "",              # VD: "LỚP TOÁN THẦY HOWL" (góc trái khối tiêu đề)
    "contact": "",            # VD: "Zalo 09xx xxx xxx" (tuỳ chọn, dòng dưới brand)
    "header_text": "",        # rỗng => dùng teacher
    "footer_text": "",        # rỗng => chỉ số trang
    "font": "Times New Roman",
    "font_size": 12,
    "margin_cm": 1.27,
    "answers_default": "inline",   # inline | separate  (đề kiểm tra luôn separate)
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
    print("Cấu hình signature cho tài liệu (Enter để bỏ trống / giữ giá trị cũ).")
    old = load_config(path if path.is_file() else None)
    vals = {}
    prompts = [
        ("teacher", "Tên giáo viên in trên header (VD: GV Nguyễn Văn A)"),
        ("brand", "Tên lớp / thương hiệu (VD: LỚP TOÁN THẦY HOWL)"),
        ("contact", "Liên hệ (SĐT/Zalo, có thể bỏ trống)"),
        ("footer_text", "Dòng footer thêm (bỏ trống = chỉ số trang)"),
    ]
    for key, label in prompts:
        cur = old.get(key, "")
        ans = input(f"  {label} [{cur}]: ").strip()
        vals[key] = ans or cur
    p = save_config(vals, path)
    print(f"Đã ghi {p}")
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
        target = find_config_path() or (USER_CONFIG if "--global" in argv else LOCAL_CONFIG)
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
