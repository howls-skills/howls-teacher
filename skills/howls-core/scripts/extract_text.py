#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Trích văn bản từ đề mẫu (.docx / .pdf / .txt / .md) để đọc và giữ nguyên nội dung bài tập.

Dùng: python extract_text.py FILE [--out out.txt]
  .docx : python-docx, gồm cả bảng (ô ngăn bằng ' | ')
  .pdf  : pdftotext -layout nếu có, không thì pypdf
  ảnh   : không OCR ở đây — dùng công cụ Read để xem ảnh trực tiếp
In ra stdout (hoặc ghi --out). Mỗi đoạn một dòng, giữ thứ tự xuất hiện.
"""
import shutil
import subprocess
import sys
from pathlib import Path


def from_docx(path: Path) -> str:
    from docx import Document
    from docx.oxml.ns import qn
    doc = Document(str(path))
    out = []
    # duyệt body theo thứ tự thật (đoạn và bảng xen kẽ)
    for el in doc.element.body.iterchildren():
        if el.tag == qn("w:p"):
            t = "".join(n.text or "" for n in el.iter(qn("w:t")))
            if t.strip():
                out.append(t)
        elif el.tag == qn("w:tbl"):
            for tr in el.iter(qn("w:tr")):
                cells = []
                for tc in tr.iter(qn("w:tc")):
                    cells.append(" ".join(("".join(n.text or "" for n in p.iter(qn("w:t")))).strip()
                                          for p in tc.iter(qn("w:p"))).strip())
                out.append(" | ".join(cells))
    return "\n".join(out)


def from_pdf(path: Path) -> str:
    if shutil.which("pdftotext"):
        r = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout
    from pypdf import PdfReader
    return "\n".join((pg.extract_text() or "") for pg in PdfReader(str(path)).pages)


def extract(path: Path) -> str:
    ext = path.suffix.lower()
    if ext == ".docx":
        return from_docx(path)
    if ext == ".pdf":
        return from_pdf(path)
    if ext in (".txt", ".md", ".json", ".csv"):
        return path.read_text(encoding="utf-8", errors="replace")
    if ext in (".png", ".jpg", ".jpeg", ".webp", ".heic"):
        return f"[ẢNH] {path.name}: mở bằng công cụ Read để đọc trực tiếp, không OCR ở đây."
    if ext == ".doc":
        if shutil.which("textutil"):
            r = subprocess.run(["textutil", "-convert", "txt", "-stdout", str(path)], capture_output=True, text=True)
            if r.returncode == 0:
                return r.stdout
        return f"[.doc] {path.name}: chuyển sang .docx (Word / LibreOffice) rồi chạy lại."
    return f"[?] Không hỗ trợ đuôi {ext}"


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__); return 2
    text = extract(Path(args[0]))
    if "--out" in argv:
        Path(argv[argv.index("--out") + 1]).write_text(text, encoding="utf-8")
        print("SAVED", argv[argv.index("--out") + 1])
    else:
        sys.stdout.write(text if text.endswith("\n") else text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
