#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Trích văn bản từ đề mẫu (.docx / .pdf / .txt / .md) để đọc và giữ nguyên nội dung bài tập.

Dùng: python extract_text.py FILE [--out out.txt]
  .docx : python-docx, gồm cả bảng (ô ngăn bằng ' | '); công thức MathType (OLE + ảnh WMF) được giải mã tại chỗ nhờ wmf_text.py
  .pdf  : pdftotext -layout nếu có, không thì pypdf
  ảnh   : không OCR ở đây — dùng công cụ Read để xem ảnh trực tiếp
In ra stdout (hoặc ghi --out). Mỗi đoạn một dòng, giữ thứ tự xuất hiện.
"""
import shutil
import subprocess
import sys
from pathlib import Path


_VML_IMAGEDATA = "{urn:schemas-microsoft-com:vml}imagedata"
_R_ID = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"


def _wmf(node, part, st) -> str:
    """v:imagedata trỏ tới ảnh .wmf (xem trước của OLE MathType) → text công thức."""
    import wmf_text
    rid = node.get(_R_ID)
    try:
        target = part.related_parts[rid]
        name = str(target.partname)
    except Exception:
        return ""
    if not name.lower().endswith(".wmf"):
        return ""
    st["n"] += 1
    try:
        text, info = wmf_text.wmf_to_text(target.blob)
    except Exception:
        text, info = "", {"unmapped": {}}
    st["unmapped"].update(info.get("unmapped", {}))
    if not text:
        st["bad"] += 1
        return "[?công thức]"
    return text


def _para(p, part, st, qn) -> str:
    """Text của một đoạn theo đúng thứ tự: w:t và công thức MathType xen kẽ."""
    buf = []
    for n in p.iter():
        if n.tag == qn("w:t"):
            buf.append(n.text or "")
        elif n.tag in (qn("w:tab"), qn("w:br")):
            buf.append("\t" if n.tag == qn("w:tab") else "\n")
        elif n.tag == _VML_IMAGEDATA:
            buf.append(_wmf(n, part, st))
    return "".join(buf)


def from_docx(path: Path) -> str:
    from collections import Counter
    from docx import Document
    from docx.oxml.ns import qn
    doc = Document(str(path))
    part = doc.part
    st = {"n": 0, "bad": 0, "unmapped": Counter()}
    out = []
    # duyệt body theo thứ tự thật (đoạn và bảng xen kẽ)
    for el in doc.element.body.iterchildren():
        if el.tag == qn("w:p"):
            t = _para(el, part, st, qn)
            if t.strip():
                out.append(t)
        elif el.tag == qn("w:tbl"):
            for tr in el.iter(qn("w:tr")):
                cells = []
                for tc in tr.iter(qn("w:tc")):
                    cells.append(" ".join(_para(p, part, st, qn).strip()
                                          for p in tc.iter(qn("w:p"))).strip())
                out.append(" | ".join(cells))
    if st["n"]:
        odd = "".join(sorted(st["unmapped"]))
        print("# MathType: %d công thức khôi phục, %d không giải mã được (ký tự lạ: %s)"
              % (st["n"] - st["bad"], st["bad"], odd or "không"), file=sys.stderr)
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
