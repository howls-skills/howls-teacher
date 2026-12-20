#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Biên dịch .tex bằng latexmk -xelatex, tóm tắt lỗi theo bài (chú thích "% id:" do build_tex.py ghi).

Dùng:
  python compile_tex.py file.tex [--outdir DIR] [--preview]

Mặc định DIR = <thư mục .tex>/_build/tex. Lỗi ("!", "file.tex:N:"), thiếu ký tự trong font
("Missing character") => exit 1, in tối đa 5 mục kèm "% id:" của bài gần nhất phía trên.
Thành công => chép PDF cạnh file .tex, in "PDF <path>", exit 0. Thiếu latexmk => exit 2.
--preview => pdftoppm -r 60 ra DIR/preview/<tên>-N.png.
"""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

INSTALL = "Chưa có latexmk/XeLaTeX — cài TinyTeX: https://yihui.org/tinytex/"
_FILE_LINE = re.compile(r"^(?:.*[/\\])?([^/\\:]+\.tex):(\d+): (.*)")
_MISSING = re.compile(r"Missing character: There is no (.+?) (?:\(U\+[0-9A-F]+\) )?in font")
_OVERFULL = re.compile(r"Overfull \\hbox \(([\d.]+)pt too wide\).*?lines? (\d+)")


def _nearest_id(tex_lines, n):
    for ln in reversed(tex_lines[:n]):
        if ln.startswith("% id:"):
            return ln.strip()
    return ""


def parse_log(log_text, tex_lines):
    """Trả về (errors, warnings); mỗi mục (thông điệp, số dòng | None)."""
    errors, warns = [], []
    lines = log_text.splitlines()
    for i, ln in enumerate(lines):
        m = _FILE_LINE.match(ln)
        if m:
            more = [y.strip(" ()") for y in lines[i + 1:i + 4] if y.startswith("(")]   # dòng tiếp "(fontspec) …"
            more += [f"tại «…{y[-40:]}»" for y in lines[i + 1:i + 3] if re.match(r"l\.\d+ ", y)]
            errors.append((" ".join([m.group(3).strip(), *more]), int(m.group(2))))
        elif ln.startswith("!"):
            # không có file:line: tìm "l.N" trong vài dòng sau
            ref = next((int(x.group(1)) for x in (re.match(r"l\.(\d+)", y) for y in lines[i + 1:i + 8]) if x), None)
            errors.append((ln, ref))
        m = _MISSING.search(ln)
        if m:
            ch = m.group(1)
            at = next((k + 1 for k, t in enumerate(tex_lines) if ch in t), None)
            errors.append((f"Thiếu ký tự trong font: '{ch}'", at))
        m = _OVERFULL.search(ln)
        if m and float(m.group(1)) > 10:
            warns.append((f"Overfull \\hbox {m.group(1)}pt", int(m.group(2))))
        if re.search(r"(Reference|Citation) .* undefined|There were undefined references", ln):
            warns.append((ln.strip(), None))
    seen, uniq = set(), []
    for e in errors:          # bỏ trùng (lỗi "!" và dòng file:line cùng một lỗi)
        key = (e[0].split(": ", 1)[-1].lstrip("! "), e[1])
        if key not in seen:
            seen.add(key); uniq.append(e)
    return uniq, warns


def compile_tex(tex, outdir=None, preview=False):
    tex = Path(tex).resolve()
    latexmk = shutil.which("latexmk")
    if not latexmk:
        print(INSTALL, file=sys.stderr)
        return 2
    outdir = Path(outdir) if outdir else tex.parent / "_build" / "tex"
    outdir.mkdir(parents=True, exist_ok=True)
    job = tex.stem
    for ext in (".pdf", ".log", ".fdb_latexmk", ".xdv"):
        (outdir / (job + ext)).unlink(missing_ok=True)
    cmd = [latexmk, "-xelatex", "-interaction=nonstopmode", "-halt-on-error", "-file-line-error",
           "-no-shell-escape", f"-outdir={outdir}", str(tex)]
    env = dict(os.environ, max_print_line="10000")   # log không bẻ dòng ở 79 ký tự
    try:
        r = subprocess.run(cmd, cwd=tex.parent, capture_output=True, text=True, timeout=180, env=env)
        rc = r.returncode
    except subprocess.TimeoutExpired:
        print(f"LỖI {tex.name}: latexmk quá 180 giây", file=sys.stderr)
        return 1
    log = outdir / (job + ".log")
    tex_lines = tex.read_text(encoding="utf-8").splitlines()
    errors, warns = parse_log(log.read_text(encoding="utf-8", errors="replace") if log.exists() else "", tex_lines)
    pdf = outdir / (job + ".pdf")
    if rc != 0 and not errors:
        errors.append((f"latexmk thoát {rc} (xem {log})", None))
    if not pdf.exists() and not errors:
        errors.append((f"không thấy {pdf}", None))
    items = [("LỖI", e) for e in errors] + [("CẢNH BÁO", w) for w in warns]
    for kind, (msg, n) in items[:5]:
        print(f"{kind} {tex.name}{f':{n}' if n else ''}: {re.sub(r' {2,}', ' ', msg)}")
        pid = _nearest_id(tex_lines, n) if n else ""
        if pid:
            print(f"     {pid}")
    if len(items) > 5:
        print(f"… còn {len(items) - 5} mục, xem {log}")
    if errors:
        return 1
    dest = tex.with_suffix(".pdf")
    shutil.copyfile(pdf, dest)
    print("PDF", dest)
    if preview:
        pv = outdir / "preview"
        pv.mkdir(exist_ok=True)
        for old in pv.glob(f"{job}-*.png"):
            old.unlink()
        if shutil.which("pdftoppm"):
            subprocess.run(["pdftoppm", "-r", "60", "-png", str(dest), str(pv / job)], check=False)
            for png in sorted(pv.glob(f"{job}-*.png")):
                print("PNG", png)
        else:
            print("Không có pdftoppm (poppler) — bỏ qua --preview.", file=sys.stderr)
    return 0


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__); return 2
    outdir = argv[argv.index("--outdir") + 1] if "--outdir" in argv else None
    if outdir:
        args.remove(outdir)
    return compile_tex(args[0], outdir, "--preview" in argv)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
