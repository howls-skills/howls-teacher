#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm tra .docx đã dựng có đúng quy cách in ấn không.

Dùng: python check_docx.py file.docx [--json input.json] [--config path.json]

Kiểm tra:
  - không có w:highlight, không w:shd tô nền (in đen trắng)
  - header chứa tên giáo viên trong config (nếu đã cấu hình)
  - font Times New Roman (hoặc font trong config) ở style Normal
  - nếu có --json: số "Bài N." / "Câu N." trong phần đề khớp số bài trong JSON,
    và có phần đáp án khi answers = inline (mặc định separate => đáp án ở file _DAP_AN.docx riêng)
Thoát 0 nếu OK, 1 nếu có lỗi. In từng dòng OK/FAIL.
"""
import json
import re
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from config import load_config  # noqa: E402

_OMML_F = re.compile(r"<m:f>.*?<m:num>(.*?)</m:num>\s*<m:den>(.*?)</m:den>\s*</m:f>", re.S)


def plain_text(body):
    """XML đoạn văn -> text phẳng. Phân số xếp tầng (OMML) trả về dạng 'tử/mẫu' như trong JSON,
    nếu không hai chữ số bị thẻ ngăn thành hai từ rời và mọi phép so khớp text đều lệch."""
    body = _OMML_F.sub(lambda m: "{%s/%s}" % (re.sub(r"<[^>]+>", "", m.group(1)),
                                              re.sub(r"<[^>]+>", "", m.group(2))), body)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body))


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__); return 2
    path = Path(args[0])
    opt = {argv[i]: argv[i + 1] for i, a in enumerate(argv) if a.startswith("--") and i + 1 < len(argv)}
    cfg = load_config(opt.get("--config"))
    z = zipfile.ZipFile(path)
    names = z.namelist()
    body = z.read("word/document.xml").decode("utf-8")
    styles = z.read("word/styles.xml").decode("utf-8") if "word/styles.xml" in names else ""
    headers = "".join(z.read(n).decode("utf-8") for n in names if re.match(r"word/header\d*\.xml", n))
    fails = 0

    def report(ok, msg):
        nonlocal fails
        print(("OK   " if ok else "FAIL ") + msg)
        if not ok:
            fails += 1

    report("w:highlight" not in body, "không dùng highlight")
    shd = re.findall(r'<w:shd [^>]*w:fill="([0-9A-Fa-f]{6})"', body)
    bad = [f for f in shd if f.upper() not in ("FFFFFF", "AUTO")]
    report(not bad, f"không tô nền ô/đoạn ({len(bad)} chỗ có màu nền)" if bad else "không tô nền ô/đoạn")
    font = cfg.get("font") or "Times New Roman"
    report(f'w:ascii="{font}"' in styles or f'w:ascii="{font}"' in body, f"font {font}")
    if cfg.get("configured"):
        want = cfg.get("header_text") or cfg["teacher"]
        report(want in headers, f"header có '{want}'")
    else:
        print("SKIP header (chưa cấu hình giáo viên)")
    report('w:instr="PAGE"' in "".join(z.read(n).decode("utf-8") for n in names if "footer" in n),
           "footer có số trang")

    text = plain_text(body)
    if opt.get("--json") and "DAP_AN" in path.stem.upper():
        print("SKIP đếm bài (file đáp án riêng, không chứa đề)")
    elif opt.get("--json"):
        data = json.loads(Path(opt["--json"]).read_text(encoding="utf-8"))
        n_bai = sum(len(s.get("problems", [])) for s in data["sections"] if s.get("kind", "essay") in ("essay", "fill"))
        n_cau = sum(len(s.get("problems", [])) for s in data["sections"] if s.get("kind") in ("mcq", "truefalse"))
        answers = data.get("answers") or ("separate" if data["doc_type"] == "exam"
                                          else cfg.get("answers_default", "separate"))
        key = data.get("answers_title") or "ĐÁP ÁN"
        has_key = key in text
        # phần đề = trước tiêu đề đáp án (nếu đáp án inline)
        de = text.split(key)[0] if has_key else text
        got_bai = len(set(re.findall(r"\bBài (\d+)\s*[.(:]", de)))
        got_cau = len(set(re.findall(r"\bCâu (\d+)\s*[.(:]", de)))
        if n_bai:
            report(got_bai == n_bai, f"số bài tự luận trong đề = {got_bai} (JSON: {n_bai})")
        if n_cau:
            report(got_cau == n_cau, f"số câu trắc nghiệm trong đề = {got_cau} (JSON: {n_cau})")
        if answers == "inline" and (n_bai or n_cau):
            report(has_key, "có phần ĐÁP ÁN ở cuối")
            report("<w:br w:type=\"page\"/>" in body, "ngắt trang trước đáp án")
    print("KẾT QUẢ:", "OK" if fails == 0 else f"{fails} lỗi")
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
