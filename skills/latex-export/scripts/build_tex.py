#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dựng tài liệu .tex (XeLaTeX) từ cùng JSON của build_docx.py — chỉ worksheet và exam.

Dùng:
  python build_tex.py in.json [out.tex] [--answers separate|inline|none] [--config path]
                      [--no-header] [--pdf]

Quy tắc file ra giống build_docx: answers separate => <tên>_DAP_AN.tex; exam nhiều mã =>
<tên>_DE_<mã>.tex mỗi mã + một <tên>_DAP_AN.tex. Cùng seed => cùng hoán vị phương án như docx.
--pdf => biên dịch từng file bằng compile_tex.py (latexmk -xelatex), PDF đặt cạnh file .tex.
Thoát 0 = xong; 2 = thiếu tham số hoặc doc_type chưa hỗ trợ; 1 = JSON sai schema hoặc biên dịch lỗi.
"""
import copy
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "howls-core" / "scripts"))
sys.path.insert(0, str(HERE))
import build_docx as bd                                  # noqa: E402
import howls_docx as cd                                  # noqa: E402
from config import load_config, signature_text           # noqa: E402

BODY = 14.0   # đặt lại theo cfg trong main()

# ---------- text -> LaTeX ----------

_SPECIAL = {"\\": r"\textbackslash{}", "#": r"\#", "$": r"\$", "%": r"\%", "&": r"\&", "_": r"\_",
            "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
            "<": r"\textless{}", ">": r"\textgreater{}", "\t": r"\quad{}", "\n": r"\newline{}",
            "\x00": "*", "\x01": r"\{", "\x02": r"\}"}   # \x00-\x02: chỗ giữ \* \{ \} của howls_docx._esc
_MATH = re.compile("[∈∉∋⊂⊃⊆⊇⊄∪∩∅∀∃∄⇒⇔⇐→←↔↦≤≥≠≈≡≢≪≫∞∑∏∫∮∂∇ℝℕℤℚℂ∠∡∆△⊥∥∦∽≅°±∓×÷·⋅−√∛∜′″"
                   "\u0391-\u03a9\u03b1-\u03c9\u03d5\u03f5]+")


def _esc_text(s):
    """Chữ thường: thoát ký tự đặc biệt LaTeX, bọc chuỗi ký hiệu toán Unicode trong $…$ (unicode-math)."""
    s = "".join(_SPECIAL.get(c, c) for c in s)
    return _MATH.sub(lambda m: "$" + m.group(0) + "$", s)


def _math(s, top=False):
    r"""Mảnh đã _esc trong chế độ toán: chữ -> \text{}, {a/b} -> \dfrac (lồng: \frac), √{} / ∛{}."""
    out = []
    for x in cd._parse(s):
        if x[0] == "t":
            out.append(r"\text{%s}" % _esc_text(x[1]))
        elif x[0] == "f":
            out.append(r"%s{%s}{%s}" % (r"\dfrac" if top else r"\frac", _math(x[1]), _math(x[2])))
        else:
            out.append(r"\sqrt%s{%s}" % ("[3]" if x[1] else "", _math(x[2])))
    return "".join(out)


def _plain(s):
    """Như howls_docx._plain: chữ thường + công thức ({a/b}, √{}, ∛{}) trên text đã _esc."""
    return "".join(_esc_text(x[1]) if x[0] == "t" else "$%s$" % _math(_one(x), True) for x in cd._parse(s))


def _one(x):
    """Mảnh công thức của _parse -> lại thành markup để _math dựng ở mức ngoài cùng."""
    return "{%s/%s}" % x[1:] if x[0] == "f" else ("∛{%s}" if x[1] else "√{%s}") % x[2]


def _marks(text):
    """Như howls_docx._marks: **đậm** / *nghiêng* (không bắt * dính chữ/số, 3*4*5 giữ nguyên)."""
    out, last = [], 0
    for m in cd._MARK.finditer(text):
        tok = m.group(0)
        inner = tok[2:-2] if tok.startswith("**") else tok[1:-1]
        if not tok.startswith("**"):
            before = text[m.start() - 1] if m.start() > 0 else " "
            after = text[m.end()] if m.end() < len(text) else " "
            if before.isalnum() or after.isalnum() or inner.startswith(" ") or inner.endswith(" "):
                continue
        out.append(_plain(text[last:m.start()]))
        out.append((r"\textbf{%s}" if tok.startswith("**") else r"\textit{%s}") % _plain(inner))
        last = m.end()
    out.append(_plain(text[last:]))
    return "".join(out)


def to_tex(s):
    """Markup howls (schema.md) -> LaTeX: giữ token markup, thoát ký tự đặc biệt, dựng công thức.
    Hệ ⎧ ⎨ ⎩ -> cases (cùng regex _SYS của howls_docx); chữ sau tab ở dòng ⎩ in sau hệ."""
    s, out, last = cd._esc(str(s)), [], 0
    for m in cd._SYS.finditer(s):
        out.append(_marks(s[last:m.start()]))
        out.append(r"$\begin{cases}%s\end{cases}$" % r"\\".join(_math(r, True) for r in cd._sys_rows(m)))
        if m.group(4):
            out.append(_marks(m.group(4)))
        last = m.end()
    out.append(_marks(s[last:]))
    return "".join(out)


def fs(size):
    return r"\fontsize{%g}{%.1f}\selectfont{}" % (size, size * 1.3)


# ---------- khối ----------

def para(L, tex, indent=0.0, before=0, after=3, align="", keep=False):
    """align: '' trái | 'c' giữa | 'r' phải. keep => không ngắt trang ngay sau đoạn (keep_next của docx)."""
    env = {"c": r"\centering", "r": r"\raggedleft"}.get(align, "")
    ind = r"\leftskip=%.2fcm\relax" % indent if indent else ""
    L.append(r"\par\vspace{%dpt}{%s%s %s\par}%s\vspace{%dpt}" % (before, env, ind, tex,
                                                                 r"\nopagebreak" if keep else "", after))


def heading(L, text, level=1):
    size = BODY + {1: 3, 2: 1, 3: 0.5}.get(level, 0)
    shape = r"\itshape" if level == 3 else ""
    L.append(r"\par\vspace{%dpt}{%s\bfseries%s\color{navy}%s\par}" % (14 if level == 1 else 8, fs(size), shape,
                                                                     _plain(cd._esc(text))))
    if level == 1:
        L.append(r"\vspace{2pt}{\color{hblue}\rule{\linewidth}{0.6pt}}\par")
    L.append(r"\nopagebreak\vspace{4pt}\nopagebreak")


def grid(L, cells, cols, indent=0.76):
    """Bảng không viền, đọc theo hàng (a b c / d e f) như _parts_grid / mcq của docx."""
    w = r"\dimexpr(\linewidth-%.2fcm)/%d-2\tabcolsep\relax" % (indent, cols)
    L.append(r"\par\noindent\begin{tabular}{@{\hspace{%.2fcm}}*{%d}{>{\raggedright\arraybackslash}p{%s}}@{}}"
             % (indent, cols, w))
    rows = [cells[i:i + cols] for i in range(0, len(cells), cols)]
    L.append(" \\\\\n".join(" & ".join(r) for r in rows))
    L.append(r"\end{tabular}\par")


def table(L, headers, rows, widths=None):
    n = len(headers)
    if widths:
        tot = sum(widths)
        spec = "|" + "|".join(r">{\raggedright\arraybackslash}p{%.3f\linewidth}" % (w / tot * 0.86) for w in widths) + "|"
    else:
        spec = "|" + "|".join("c" * n) + "|"
    cell = lambda i, v: (r"\textbf{%s}" if i == 0 and n > 2 else "%s") % to_tex(v)
    L.append(r"\par\vspace{4pt}{\centering%s\begin{tabular}{%s}\hline" % (fs(BODY - 1), spec))
    L.append(" & ".join(r"{%s\bfseries\color{navy}%s}" % (fs(BODY - 0.5), _esc_text(str(h))) for h in headers)
             + r" \\\hline")
    for r in rows:
        L.append(" & ".join(cell(i, v) for i, v in enumerate(r)) + r" \\\hline")
    L.append(r"\end{tabular}\par}\vspace{4pt}")


def figure(L, path, width_cm=6, base_dir=None):
    """Cùng quy tắc howls_docx.figure: tương đối thư mục JSON; thiếu file chỉ cảnh báo."""
    p = Path(path)
    if not p.is_absolute() and not p.exists() and base_dir:
        p = Path(base_dir) / path
    if not p.exists():
        print(f"[build] CẢNH BÁO: không tìm thấy hình '{path}' — bỏ qua.", file=sys.stderr)
        return
    L.append(r"\par{\centering\includegraphics[width=%gcm]{%s}\par}" % (width_cm, p.resolve().as_posix()))


def student_line(L, with_score=False):
    # tái hiện howls_docx.student_line (hàm đó ghi thẳng vào docx): chấm kín dòng bằng \dotfill
    tail = r" Điểm: \makebox[2.5cm]{\dotfill}" if with_score else ""
    L.append(r"\par\vspace{2pt}\noindent Họ và tên: \dotfill{} Trường: \dotfill%s\par\vspace{8pt}" % tail)


def where_comment(L, p):
    L.append("%% id: %s (%s)" % (p.get("_label", "?"), p.get("_where", "?")))


def _tag(tag):
    return r" {\itshape\color{grey2}%s[%s]}" % (fs(BODY - 1), _esc_text(tag)) if tag else ""


def mcq(L, p, tag, points, base_dir):
    head = r"{\bfseries\color{navy}%s}" % _esc_text(p["_label"])
    if points is not None:
        head += r" \textbf{(%s điểm)}" % _esc_text(str(points))
    para(L, head + _tag(tag) + " " + to_tex(p["text"]), before=4, after=2, keep=True)
    if p.get("figure"):
        figure(L, p["figure"], p.get("figure_width", 6), base_dir)
    opts = p.get("options", [])
    cells = [r"\textbf{%s.} %s" % (chr(65 + i), to_tex(o)) for i, o in enumerate(opts)]
    if len(opts) != 4:
        for c in cells:
            para(L, c, indent=0.76, after=1)
    elif max(cd.text_width(o) for o in opts) <= cd.MCQ_INLINE_MAX * 12 / BODY:
        grid(L, cells, 4)
    else:
        grid(L, cells, 2)


def problem(L, p, text, parts, space, hint, tag, points, exam, base_dir):
    label = p["_label"]
    if points is not None and exam:
        head = r"{\bfseries\color{navy}%s (%sđ):}" % (_esc_text(label.rstrip(".")), _esc_text(f"{points}".replace(".", ",")))
    else:
        head = r"{\bfseries\color{navy}%s}" % _esc_text(label)
        if points is not None:
            head += r" \textbf{(%s điểm)}" % _esc_text(f"{points}".replace(".", ","))
    parts = parts or []
    para(L, head + _tag(tag) + " " + to_tex(text), before=5, after=3, keep=bool(parts or hint or space))
    cols = cd._parts_cols(parts)
    if cols > 1:
        grid(L, [to_tex(x) for x in parts], cols)
    else:
        for x in parts:
            para(L, to_tex(x), indent=0.76, after=2)
    if hint:
        para(L, r"{\color{grey}%s}" % to_tex(f"*Gợi ý: {hint}*"), indent=0.76, after=2)
    if p.get("figure"):
        figure(L, p["figure"], p.get("figure_width", 6), base_dir)
    for _ in range(int(space or 0)):
        L.append(r"\par\noindent{\color{grey2}\dotfill}\par" if exam else r"\par\mbox{}\par")


def render_problem(L, sec, p, show_levels, is_exam, base_dir):
    where_comment(L, p)
    kind = sec.get("kind", "essay")
    tag = bd.level_tag(p) if show_levels else None
    pts = p.get("points")
    if kind == "mcq":
        mcq(L, p, tag, pts if not is_exam else None, base_dir)
    elif kind == "truefalse":
        problem(L, p, p["text"], None, 0, None, tag, pts if not is_exam else None, False, base_dir)
        for i, st in enumerate(p.get("statements", [])):
            para(L, to_tex(f"{chr(97 + i)}) {st['text']}"), indent=0.76, after=1)
    elif is_exam:
        problem(L, p, p["text"], p.get("parts"), bd.exam_space(p), p.get("hint"), tag, pts, True, base_dir)
    else:
        problem(L, p, p["text"], p.get("parts"), p.get("space", 0), p.get("hint"), tag, pts, False, base_dir)


def section_heading(L, secs, sec, level, state):
    # như build_docx.section_heading (hàm đó gọi cd.heading trực tiếp)
    has_parts = any(s.get("part") for s in secs)
    part = sec.get("part")
    if part and part != state.get("part"):
        heading(L, part.replace("\\*", "*"), level)
        state["part"] = part
    title = sec.get("title")
    if title and title != part:
        heading(L, title.replace("\\*", "*"), level + 1 if has_parts else level)


def render_sections(L, data, heading_level=2, is_exam=False, base_dir=None):
    show_levels = bool(data.get("show_levels", False))
    secs, state = data.get("sections", []), {}
    for sec in secs:
        if sec.get("page_break_before"):
            L.append(r"\newpage")
        section_heading(L, secs, sec, heading_level, state)
        intro = bd.section_intro(sec, is_exam)
        if intro:
            para(L, r"\textit{%s}" % to_tex(intro), after=4, keep=True)
        for p in sec.get("problems", []):
            render_problem(L, sec, p, show_levels, is_exam, base_dir)


def solution_lines(L, lines, indent=0.76):
    if isinstance(lines, str):
        lines = [lines]
    merged = []   # hệ ⎧ … ⎩ tách nhiều phần tử => gộp lại một dòng (như cd.solution_lines)
    for ln in lines:
        if merged and "⎧" in merged[-1] and "⎩" not in merged[-1] and ln.strip()[:1] in ("⎨", "⎩"):
            merged[-1] += "\n" + ln.strip()
        else:
            merged.append(ln)
    for ln in merged:
        if ln.strip().startswith("Đáp số"):
            para(L, to_tex(ln.strip()), align="r", after=4)
        elif ln.startswith("  "):
            para(L, to_tex(ln.strip()), indent=indent + 1.02, after=1)
        else:
            para(L, to_tex(ln), indent=indent, after=1)


def problem_answer(L, kind, p, show_source, base_dir):
    """Như build_docx._problem_answer."""
    if kind == "truefalse":
        ans = "; ".join(f"{chr(97 + i)}) {'Đ' if st.get('answer') else 'S'}"
                        for i, st in enumerate(p.get("statements", [])))
    elif not (p.get("solution") or (kind != "mcq" and p.get("answer") is not None)):
        return
    where_comment(L, p)
    sol = p.get("solution")
    head = r"{\bfseries\color{navy}%s}" % _esc_text(p["_label"])
    note = bd.source_note(p, show_source)
    if note:
        head += r" {\itshape\color{grey2}%s%s}" % (fs(BODY - 1), _esc_text(note))
    if kind == "mcq":
        head += r" \textbf{Đáp án %s.}" % _esc_text(str(p.get("answer", "")))
    elif kind == "truefalse":
        head += r" \textbf{%s.}" % _esc_text(ans)
    elif p.get("answer") is not None and not sol:
        head += " " + to_tex(f"**Đáp số:** {p['answer']}")
    inline = kind in ("mcq", "truefalse") and isinstance(sol, str)
    para(L, head + (" " + to_tex(sol) if sol and inline else ""), before=4, after=2, keep=bool(sol) and not inline)
    if sol and not inline:
        solution_lines(L, sol)
    if p.get("answer_figure"):
        figure(L, p["answer_figure"], p.get("figure_width", 6), base_dir)


def render_answers(L, data, title, with_break=True, key_tables=True, base_dir=None):
    if with_break:
        L.append(r"\newpage")
    if title:
        heading(L, title, 1)
    show_source = data.get("show_source", bd.has_sample(data))
    secs, state = data.get("sections", []), {}
    for sec in secs:
        if len(secs) > 1:
            section_heading(L, secs, sec, 2, state)
        kind, probs = sec.get("kind", "essay"), sec.get("problems", [])
        if kind == "mcq" and key_tables:
            nums = [p["_label"].rstrip(".").replace("Câu ", "") for p in probs]
            table(L, ["Câu"] + nums, [["Đáp án"] + [str(p.get("answer", "")) for p in probs]])
        for p in probs:
            problem_answer(L, kind, p, show_source, base_dir)


def doc_title(L, data, cfg, lines):
    """Như build_docx.doc_title: tiêu đề đậm căn giữa; show_brand => 2 cột brand | tiêu đề."""
    def col(ls):
        return r"\newline ".join(to_tex(f"**{x}**" if i == 0 else x) for i, x in enumerate(ls))
    if data.get("show_brand") and cfg.get("brand"):
        left = [x for x in [cfg.get("brand"), cfg.get("contact")] if x]
        L.append(r"\par\noindent\begin{tabular}{@{}p{0.38\linewidth}p{0.58\linewidth}@{}}")
        L.append(r"%s & {\centering %s\par}\end{tabular}\par\vspace{6pt}" % (col(left), col(lines)))
        return
    for i, ln in enumerate(lines):
        size = BODY + (3 if i == 0 else 0)
        para(L, fs(size) + to_tex(f"**{ln}**" if i == 0 else ln), align="c",
             after=2 if i < len(lines) - 1 else 8)


def footer_note(L, data, default, bold=False):
    note = data.get("footer_note", default)
    if note:
        para(L, (r"\textbf{%s}" if bold else r"\textit{%s}") % _esc_text(note), align="c", before=10)


# ---------- tài liệu ----------

def preamble(cfg, header):
    font = cfg.get("font") or "Times New Roman"
    fc = shutil.which("fc-list")
    if not (fc and subprocess.run([fc, f":family={font}"], capture_output=True, text=True).stdout.strip()):
        font = None
    m = float(cfg.get("margin_cm") or 1.27)
    # header/footer cách mép giấy 0,7 cm như docx (header_distance/footer_distance)
    gap = max(m - 0.7, 0.2)
    sig = _esc_text(signature_text(cfg)) if header else ""
    foot = _esc_text(cfg.get("footer_text") or "")
    hdr = (r"\pagestyle{fancy}\fancyhf{}\renewcommand{\headrulewidth}{0pt}" "\n"
           r"\fancyhead[R]{%s\itshape\color{grey2}%s}" "\n"
           r"\fancyfoot[R]{%s%s\thepage}" % (fs(10), sig, fs(10),
                                            r"{\itshape\color{grey2}%s}\quad " % foot if foot else "")
           ) if header else r"\pagestyle{empty}"
    # ponytail: luôn article + \fontsize cho mọi cỡ (không cần extarticle), \small/\large của lớp không dùng
    return r"""\documentclass[a4paper,12pt]{article}
\usepackage{fontspec}
\usepackage{amsmath}
\usepackage{unicode-math}
%(mainfont)s
\setmathfont{texgyretermes-math.otf}
\usepackage[vietnamese]{babel}
\usepackage[a4paper,margin=%(m).2fcm,headheight=14pt,headsep=%(hs).2fcm,footskip=%(fs).2fcm]{geometry}
\usepackage{array,fancyhdr,graphicx,xcolor,enumitem}
\definecolor{ink}{HTML}{222B35}\definecolor{navy}{HTML}{1F3A5F}\definecolor{hblue}{HTML}{2E6FB0}
\definecolor{grey}{HTML}{555F6B}\definecolor{grey2}{HTML}{707070}
\makeatletter\renewcommand\normalsize{\@setfontsize\normalsize{%(sz)g}{%(bl).1f}}\makeatother
%(hdr)s
\tracinglostchars=2
\setlength{\parindent}{0pt}\setlength{\parskip}{0pt}\setlength{\tabcolsep}{4pt}
\begin{document}
\normalsize\color{ink}\raggedright
""" % {"mainfont": (r"\setmainfont{%s}[Ligatures=TeXOff]" % font) if font else TERMES, "m": m, "hs": max(gap - 0.5, 0.1), "fs": gap, "sz": BODY, "bl": BODY * 1.35, "hdr": hdr}


# XeTeX trên macOS không tìm font TeX Live theo tên => nạp theo tên file
TERMES = (r"\setmainfont{texgyretermes}[Extension=.otf,UprightFont=*-regular,BoldFont=*-bold,"
          r"ItalicFont=*-italic,BoldItalicFont=*-bolditalic,Ligatures=TeXOff]")


def write_doc(path, cfg, header, L):
    path.write_text(preamble(cfg, header) + "\n".join(L) + "\n\\end{document}\n", encoding="utf-8")
    return path


def render_worksheet(L, data, cfg, answers_mode, base_dir):
    doc_title(L, data, cfg, [data["title"]] + ([data["subtitle"]] if data.get("subtitle") else []))
    if data.get("student_line", True):
        student_line(L)
    if data.get("notes"):
        heading(L, "A. KIẾN THỨC CẦN NHỚ", 2)
        L.append(r"\begin{itemize}[nosep,leftmargin=0.76cm]")
        for n in data["notes"]:
            sub = n.startswith("  - ")
            txt = n[4:] if sub else (n[2:] if n.startswith("- ") else n)
            L.append((r"\item[] \hspace{0.76cm}◦ %s" if sub else r"\item %s") % to_tex(txt))
        L.append(r"\end{itemize}")
        heading(L, data.get("problems_title", "B. BÀI TẬP"), 2)
    render_sections(L, data, heading_level=3 if data.get("notes") else 2, base_dir=base_dir)
    footer_note(L, data, "--- Hết ---")
    if answers_mode == "inline":
        render_answers(L, data, bd.answers_heading(data, "ĐÁP ÁN – HƯỚNG DẪN GIẢI"), base_dir=base_dir)


def render_exam_variant(L, v, data, cfg, code, base_dir):
    # như build_docx.exam_header + render_exam_variant
    lines = [data["title"]]
    if code:
        name = (data.get("exam_code_names") or bd.CODE_NAMES).get(code)
        lines.append(f"{name} (Mã đề {code})" if name else f"Mã đề {code}")
    if data.get("time_minutes"):
        lines.append(f"Thời gian làm bài: {data['time_minutes']} phút (không kể thời gian giao đề)")
    doc_title(L, data, cfg, lines)
    if data.get("student_line", True):
        student_line(L, with_score=True)
    if data.get("instructions"):
        para(L, to_tex(f"*{data['instructions']}*"), after=4)
    render_sections(L, v, heading_level=2, is_exam=True, base_dir=base_dir)
    footer_note(L, data, "--------- HẾT ---------", bold=True)


def render_exam_answers(L, data, variants, base_dir):
    # như build_docx.render_exam_answers
    heading(L, bd.answers_heading(data), 1)
    for code, v in variants:
        for sec in v.get("sections", []):
            if sec.get("kind") in ("mcq", "truefalse"):
                probs = sec["problems"]
                nums = [p["_label"].rstrip(".").replace("Câu ", "") for p in probs]
                if sec.get("kind") == "mcq":
                    ans = [str(p.get("answer", "")) for p in probs]
                else:
                    ans = ["".join("Đ" if s.get("answer") else "S" for s in p.get("statements", [])) for p in probs]
                title = sec.get("title") or "Trắc nghiệm"
                named = len(variants) > 1 or data.get("exam_code")
                para(L, to_tex(f"**Mã đề {code}** – {title}" if named else f"**{title}**"), before=6)
                table(L, ["Câu"] + nums, [["Đáp án"] + ans])
    if data.get("scoring"):
        para(L, to_tex(f"**Thang điểm:** {data['scoring']}"))
    order = [p.get("unit") for sec in data.get("sections", []) for p in sec["problems"] if p.get("unit")]
    for code, base in (variants if data.get("variants") else variants[:1]):
        units = {}
        for sec in base.get("sections", []):
            for p in sec["problems"]:
                if p.get("unit"):
                    u = units.setdefault(p["unit"], {"labels": [], "NB": 0, "TH": 0, "VD": 0, "VDC": 0})
                    u["labels"].append(p["_label"].rstrip(".:").split(" (")[0])
                    lv = bd.level_tag(p)
                    if lv in u:
                        u[lv] += 1
        if units:
            para(L, to_tex("**Phân bố nội dung** (số câu theo mã đề %s)" % code), before=6)
            rows = [[u, *(str(units[u][k]) for k in ("NB", "TH", "VD", "VDC")), str(len(units[u]["labels"])),
                     ", ".join(units[u]["labels"])] for u in dict.fromkeys(order + list(units)) if u in units]
            table(L, ["Nội dung", "NB", "TH", "VD", "VDC", "Tổng", "Câu"], rows,
                  widths=[2.4, 0.5, 0.5, 0.5, 0.5, 0.6, 2.2])
        heading(L, f"HƯỚNG DẪN GIẢI (theo mã đề {code})", 2)
        render_answers(L, base, title="", with_break=False, key_tables=False, base_dir=base_dir)


def build_exam(data, cfg, out, answers_mode, header, base_dir):
    # cùng luồng build_docx.build_exam (cùng seed => cùng hoán vị)
    codes = data.get("exam_codes") or (["01", "02"] if data.get("exam_code") is None else [data["exam_code"]])
    if len(codes) > 1:
        for code in codes:
            if code != codes[0] and code not in (data.get("variants") or {}):
                print(f"[build] Mã đề {code} chưa có nội dung riêng (variants) — chỉ xáo thứ tự; "
                      "nên đổi số và câu chữ.", file=sys.stderr)
    variants = []
    for code in codes:
        v = bd.shuffle_variant(data, code) if len(codes) > 1 else copy.deepcopy(data)
        if len(codes) == 1:
            bd.assign_labels(v)
        variants.append((code, v))
    written = []
    for code, v in variants:
        L = []
        render_exam_variant(L, v, data, cfg, code if len(codes) > 1 else data.get("exam_code"), base_dir)
        if answers_mode == "inline":
            L.append(r"\newpage")
            render_exam_answers(L, data, [(code, v)], base_dir)
        path = out if len(codes) == 1 else out.with_name(f"{out.stem}_DE_{code}{out.suffix}")
        written.append(write_doc(path, cfg, header, L))
    if answers_mode == "separate":
        L = []
        render_exam_answers(L, data, variants, base_dir)
        written.append(write_doc(out.with_name(f"{out.stem}_DAP_AN{out.suffix}"), cfg, header, L))
    return written


def tag_where(data):
    """Ghi vị trí gốc trong JSON vào mỗi bài (đi theo bản sao khi xáo mã đề) cho chú thích % id."""
    for si, sec in enumerate(data.get("sections", [])):
        for pi, p in enumerate(sec.get("problems", [])):
            p["_where"] = f"sections[{si}].problems[{pi}]"
    for code, own in (data.get("variants") or {}).items():
        for si, sec in enumerate(own.get("sections", [])):
            for pi, p in enumerate(sec.get("problems", [])):
                p["_where"] = f"variants.{code}.sections[{si}].problems[{pi}]"


def main(argv):
    opts, args, i = {}, [], 0
    while i < len(argv):
        a = argv[i]
        if a in ("--answers", "--config") and i + 1 < len(argv):
            opts[a] = argv[i + 1]; i += 2; continue
        if a.startswith("--"):
            opts[a] = True
        else:
            args.append(a)
        i += 1
    if not args:
        print(__doc__); return 2
    inp = Path(args[0])
    data = json.loads(inp.read_text(encoding="utf-8"))
    bd.validate(data)
    if data["doc_type"] == "lesson_plan":
        # ponytail: lesson_plan chưa hỗ trợ, thêm khi thầy cần
        print("[build_tex] doc_type 'lesson_plan' chưa hỗ trợ xuất LaTeX — dùng build_docx.py.", file=sys.stderr)
        return 2
    bd.warn_dropped_keys(data)
    out = Path(args[1]) if len(args) > 1 else inp.with_suffix(".tex")
    header = "--no-header" not in opts
    cfg = load_config(opts.get("--config"))
    if not cfg["configured"]:
        print("[build] Cảnh báo: chưa cấu hình tên giáo viên (python config.py --init). Header sẽ trống.",
              file=sys.stderr)
    global BODY
    BODY = float(cfg.get("font_size") or 14)
    cd._STATE["size"] = BODY          # _parts_cols đọc cỡ chữ từ howls_docx
    dt = data["doc_type"]
    answers_mode = opts.get("--answers") or data.get("answers") or (
        "separate" if dt == "exam" else cfg.get("answers_default", "separate"))
    out.parent.mkdir(parents=True, exist_ok=True)
    base_dir = inp.parent
    tag_where(data)
    if data.get("balance_mcq", True):
        bd.balance_mcq(data)
    if dt == "exam":
        written = build_exam(data, cfg, out, answers_mode, header, base_dir)
    else:
        bd.assign_labels(data)
        L = []
        render_worksheet(L, data, cfg, answers_mode, base_dir)
        written = [write_doc(out, cfg, header, L)]
        if answers_mode == "separate" and any(s.get("problems") for s in data.get("sections", [])):
            L = []
            render_answers(L, data, bd.answers_heading(data), with_break=False, base_dir=base_dir)
            written.append(write_doc(out.with_name(f"{out.stem}_DAP_AN{out.suffix}"), cfg, header, L))
    rc = 0
    for w in written:
        print("SAVED", w)
    if opts.get("--pdf"):
        import compile_tex
        for w in written:
            rc = max(rc, compile_tex.compile_tex(w))
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
