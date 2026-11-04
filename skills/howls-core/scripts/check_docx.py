#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm tra .docx đã dựng có đúng quy cách in ấn không.

Dùng: python check_docx.py file.docx [--json input.json] [--config path.json]

Kiểm tra:
  - không có w:highlight, không w:shd tô nền (in đen trắng)
  - header chứa tên giáo viên trong config (nếu đã cấu hình) và watermark (nếu có)
  - font Times New Roman (hoặc font trong config) ở style Normal
  - khối tiêu đề không chứa gạch dài "—" (U+2014) — form chuẩn S-4 dùng "–" và "·"
  - nếu có --json: số "Bài N." / "Câu N." trong phần đề khớp số bài trong JSON,
    có phần đáp án khi answers = inline (mặc định separate => đáp án ở file _DAP_AN.docx riêng),
    và title / subtitle / title_lines của JSON không chứa "—"
Thoát 0 nếu OK, 1 nếu có lỗi. In từng dòng OK/FAIL/SKIP.
"""
import json
import re
import sys
import zipfile
from xml.sax.saxutils import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from config import load_config, signature_text  # noqa: E402
from checks import Reporter, EM_DASH  # noqa: E402

_OMML_F = re.compile(r"<m:f>.*?<m:num>(.*?)</m:num>\s*<m:den>(.*?)</m:den>\s*</m:f>", re.S)


def plain_text(body):
    """XML đoạn văn -> text phẳng. Phân số xếp tầng (OMML) trả về dạng 'tử/mẫu' như trong JSON,
    nếu không hai chữ số bị thẻ ngăn thành hai từ rời và mọi phép so khớp text đều lệch."""
    body = _OMML_F.sub(lambda m: "{%s/%s}" % (re.sub(r"<[^>]+>", "", m.group(1)),
                                              re.sub(r"<[^>]+>", "", m.group(2))), body)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body))


_PARA = re.compile(r"<w:p[ >].*?</w:p>", re.S)


def title_block(body):
    """Các đoạn của khối tiêu đề = dải đoạn CĂN GIỮA đầu tài liệu (`doc_title` căn giữa mọi dòng tiêu đề,
    kể cả ô phải của bảng brand). Dừng ở đoạn có chữ đầu tiên không căn giữa — dòng họ tên, heading,
    nội dung bài — nên quy tắc cấm "—" không chạm vào phần thân."""
    lines = []
    for m in _PARA.finditer(body):
        chunk = m.group(0)
        text = plain_text(chunk).strip()
        if not text:
            continue
        if 'w:val="center"' not in chunk:
            break
        lines.append(text)
        if len(lines) >= 6:
            break
    return lines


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
    r = Reporter()
    report = r.check

    report("w:highlight" not in body, "không dùng highlight")
    shd = re.findall(r'<w:shd [^>]*w:fill="([0-9A-Fa-f]{6})"', body)
    bad = [f for f in shd if f.upper() not in ("FFFFFF", "AUTO")]
    report(not bad, f"không tô nền ô/đoạn ({len(bad)} chỗ có màu nền)" if bad else "không tô nền ô/đoạn")
    font = cfg.get("font") or "Times New Roman"
    report(f'w:ascii="{font}"' in styles or f'w:ascii="{font}"' in body, f"font {font}")
    if cfg.get("configured"):
        want = signature_text(cfg)
        report(want in headers, f"header có '{want}'")
    else:
        r.skip("header (chưa cấu hình giáo viên)")
    if cfg.get("watermark"):
        wm = cfg["watermark"]
        report(f'string="{escape(wm, {chr(34): "&quot;"})}"' in headers, f"watermark '{wm}'")
    report('w:instr="PAGE"' in "".join(z.read(n).decode("utf-8") for n in names if "footer" in n),
           "footer có số trang")

    bad_title = [ln for ln in title_block(body) if EM_DASH in ln]
    report(not bad_title, f"khối tiêu đề có '{EM_DASH}': {bad_title}" if bad_title
           else f"khối tiêu đề không có '{EM_DASH}'")

    text = plain_text(body)
    if opt.get("--json") and "DAP_AN" in path.stem.upper():
        print("SKIP đếm bài (file đáp án riêng, không chứa đề)")
    elif opt.get("--json"):
        data = json.loads(Path(opt["--json"]).read_text(encoding="utf-8"))
        fields = [data.get("title"), data.get("subtitle")] + list(data.get("title_lines") or [])
        bad_json = [v for v in fields if isinstance(v, str) and EM_DASH in v]
        report(not bad_json, f"JSON: '{EM_DASH}' trong {bad_json}" if bad_json
               else f"JSON: title/subtitle không có '{EM_DASH}'")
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
    return r.finish()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
