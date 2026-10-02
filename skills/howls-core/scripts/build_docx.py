#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Dựng tài liệu .docx từ JSON (schema: ../references/schema.md).

Dùng:
  python build_docx.py input.json [output.docx] [--answers separate|inline|none]
                       [--config path.json] [--no-header]

Mặc định --answers separate: đáp án ra file <tên>_DAP_AN.docx riêng (bỏ qua khi tài liệu
không có bài nào); inline => đáp án ở cuối chính file, sau ngắt trang.

doc_type:
  worksheet    -> phiếu bài tập: tiêu đề, Kiến thức cần nhớ, Bài tập; đáp án file riêng
  exam         -> đề kiểm tra: khối tiêu đề + mã đề; nhiều mã đề (exam_codes) => mỗi mã 1 file
                  đề + 1 file đáp án gộp (luôn separate)
  lesson_plan  -> giáo án chuyên đề: I. Lý thuyết · II. Bài tập; đáp án file riêng (inline => III. Đáp án)

Form chuẩn (references/quy-cach-tai-lieu.md, bảng S-1…S-18): không in dòng môn; đầu giáo án một
dòng `GIÁO ÁN CHUYÊN ĐỀ – <title>`; `student_line` mặc định TRUE cho cả ba loại (đặt false cho
tài liệu của riêng giáo viên, ví dụ giáo án kịch bản); phiếu và giáo án kết bằng `--- Hết ---`.
Khoá cũ `subject_line` và `title_lines` bị bỏ qua, chỉ cảnh báo stderr (tài liệu cũ vẫn dựng được).

Kết quả: in ra đường dẫn các file đã ghi. Thoát khác 0 nếu JSON sai schema.
"""
import copy
import json
import random
import re
from fractions import Fraction
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from config import load_config                       # noqa: E402
import howls_docx as cd                           # noqa: E402
from docx.enum.text import WD_ALIGN_PARAGRAPH        # noqa: E402

LEVELS = {
    "nb": "NB", "nhận biết": "NB", "nhan biet": "NB",
    "th": "TH", "thông hiểu": "TH", "thong hieu": "TH",
    "vd": "VD", "vận dụng": "VD", "van dung": "VD",
    "vdc": "VDC", "vận dụng cao": "VDC", "van dung cao": "VDC",
}
PREFIX = {"essay": "Bài", "fill": "Bài", "mcq": "Câu", "truefalse": "Câu"}


def level_tag(p):
    lv = str(p.get("level", "")).strip().lower()
    return LEVELS.get(lv, p.get("level", "") or "")


class Numbering:
    def __init__(self):
        self.n = {"Bài": 0, "Câu": 0}

    def label(self, sec, p):
        if p.get("label"):
            return p["label"]
        prefix = PREFIX.get(sec.get("kind", "essay"), "Bài")
        self.n[prefix] += 1
        return f"{prefix} {self.n[prefix]}."


_LETTER_REF = re.compile(r"(?<![A-Za-zÀ-ỹ0-9])[A-D]\s*(?i:sai|đúng|là lỗi|:\s*(lỗi|sai|nhầm|quên))")  # chỉ chữ HOA A–D, tránh bắt biến a, b, c


def balance_mcq(data, seed="howls"):
    """Hoán vị phương án để đáp án đúng rải đều A/B/C/D (giữ nguyên nội dung câu, kể cả câu mẫu).
    Bỏ qua câu có fixed_options hoặc không đủ 4 phương án. Tránh 3 câu liên tiếp cùng chữ."""
    rng = random.Random(f"{data.get('title','')}|{seed}")
    count = {c: 0 for c in "ABCD"}
    last = []
    for sec in data.get("sections", []):
        if sec.get("kind") != "mcq":
            continue
        for p in sec.get("problems", []):
            opts = p.get("options", [])
            if len(opts) != 4 or p.get("fixed_options"):
                continue
            ans = str(p.get("answer", "A")).strip().upper()
            if ans not in "ABCD":
                continue
            correct = opts["ABCD".index(ans)]
            others = [o for i, o in enumerate(opts) if i != "ABCD".index(ans)]
            rng.shuffle(others)
            m = min(count.values())
            cands = [c for c in "ABCD" if count[c] == m and not (len(last) >= 2 and last[-1] == last[-2] == c)]
            target = rng.choice(cands or [c for c in "ABCD" if count[c] == m])
            new = []
            for c in "ABCD":
                new.append(correct if c == target else others.pop())
            p["options"], p["answer"] = new, target
            count[target] += 1
            last.append(target)
            sol = p.get("solution") if isinstance(p.get("solution"), str) else " ".join(p.get("solution") or [])
            if _LETTER_REF.search(sol):
                print(f"[build] CẢNH BÁO: lời giải câu '{p.get('text','')[:50]}…' nhắc chữ cái A/B/C/D "
                      f"nhưng phương án đã được hoán vị — hãy giải thích theo NỘI DUNG phương án "
                      f"(hoặc đặt fixed_options: true).", file=sys.stderr)


def source_note(p, mixed):
    """Chú thích nguồn in trong đáp án: bài mẫu ghi vị trí ở tài liệu gốc, bài mới ghi 'bài bổ sung' khi có trộn."""
    if p.get("source_ref"):
        return f"(nguồn: {p['source_ref']})"
    if p.get("source") == "moi" and mixed:
        return "(bài bổ sung)"
    return ""


def assign_labels(data):
    """Gán nhãn cố định cho mọi bài (để phần đáp án khớp phần đề)."""
    num = Numbering()
    for sec in data.get("sections", []):
        if sec.get("numbering") == "restart":
            num = Numbering()
        for p in sec.get("problems", []):
            p["_label"] = num.label(sec, p)


# ---------- các khối ----------

def render_notes(doc, data, title="A. KIẾN THỨC CẦN NHỚ"):
    notes = data.get("notes") or []
    if not notes:
        return
    cd.heading(doc, title, 2)
    for n in notes:
        _line(doc, n, default="bullet")


def _line(doc, ln, default="para"):
    """'  - x' -> gạch đầu dòng cấp 2; '- x' -> cấp 1; còn lại theo default (para | bullet)."""
    if ln.startswith("  - "):
        cd.bullet(doc, ln[4:], level=2)
    elif ln.startswith("- ") or default == "bullet":
        cd.bullet(doc, ln[2:] if ln.startswith("- ") else ln)
    else:
        cd.para(doc, ln, space_after=3)


def _fmt_pts(x):
    """0.25 -> '0,25'; 2/3 (0.6667) -> '2/3'; chuỗi giữ nguyên (VD "2/3")."""
    if isinstance(x, str):
        return x
    from fractions import Fraction
    fr = Fraction(x).limit_denominator(12)
    if abs(float(fr) - x) < 1e-6 and fr.denominator not in (1, 2, 4, 5, 10, 20, 100):
        return f"{fr.numerator}/{fr.denominator}"
    return f"{x:g}".replace(".", ",")


def exam_space(p):
    """Đề kiểm tra: số dòng chấm làm bài mặc định theo điểm (thầy yêu cầu tự luận phải có dòng ......)."""
    if p.get("space") is not None:
        return p["space"]
    pts = p.get("points") or 1
    try:
        pts = float(pts)
    except (TypeError, ValueError):
        pts = 1
    return 4 if pts <= 1 else (6 if pts <= 2 else 8)


def render_problem(doc, sec, p, show_levels, is_exam=False, base_dir=None):
    kind = sec.get("kind", "essay")
    tag = level_tag(p) if show_levels else None
    pts = p.get("points")
    if kind == "mcq":
        cd.mcq(doc, p["_label"], p["text"], p.get("options", []), tag, pts if not is_exam else None,
               figure_path=p.get("figure"), figure_width=p.get("figure_width", 6), base_dir=base_dir)
    elif kind == "truefalse":
        cd.problem(doc, p["_label"], p["text"], level_tag=tag, points=pts if not is_exam else None)
        for i, st in enumerate(p.get("statements", [])):
            cd.para(doc, f"{chr(97 + i)}) {st['text']}", space_after=1, indent=0.3)
    elif is_exam:
        cd.problem(doc, p["_label"], p["text"], p.get("parts"), exam_space(p), p.get("hint"), tag, pts,
                   points_style="đ", lines="dots",
                   figure_path=p.get("figure"), figure_width=p.get("figure_width", 6), base_dir=base_dir)
    else:
        cd.problem(doc, p["_label"], p["text"], p.get("parts"), p.get("space", 0),
                   p.get("hint"), tag, pts,
                   figure_path=p.get("figure"), figure_width=p.get("figure_width", 6), base_dir=base_dir)
    if kind == "truefalse" and p.get("figure"):
        cd.figure(doc, p["figure"], p.get("figure_width", 6), base_dir)


def section_intro(sec, is_exam):
    """Dòng hướng dẫn phần: đề kiểm tra trắc nghiệm tự sinh
    'Chọn chữ cái đứng trước câu trả lời đúng nhất (16 câu × 0,25 điểm = 4 điểm).'"""
    if sec.get("intro"):
        return sec["intro"]
    if not is_exam:
        return ""
    probs = sec.get("problems", [])
    kind = sec.get("kind", "essay")
    pts = sec.get("points_each")
    if pts is None and probs and all(p.get("points") is not None for p in probs) and len({p["points"] for p in probs}) == 1:
        pts = probs[0]["points"]
    total = None
    if pts is not None:
        total = round(float(Fraction(str(pts)) if isinstance(pts, str) and "/" in str(pts) else pts) * len(probs), 2)
    if kind == "mcq":
        if pts is None:
            return "Chọn chữ cái đứng trước câu trả lời đúng nhất."
        return f"Chọn chữ cái đứng trước câu trả lời đúng nhất ({len(probs)} câu × {_fmt_pts(pts)} điểm = {_fmt_pts(total)} điểm)."
    if kind == "truefalse":
        return "Trong mỗi ý a), b), c), d) ở mỗi câu, chọn đúng hoặc sai."
    if kind == "fill":
        return "Ghi kết quả vào chỗ chấm."
    if kind == "essay" and probs and all(p.get("points") is not None for p in probs):
        tot = round(sum(float(p["points"]) for p in probs), 2)
        return f"Trình bày lời giải ({_fmt_pts(tot)} điểm)."
    return ""


def section_heading(doc, secs, sec, level, state):
    """In tiêu đề section. Khi có section mang `part` (vd "A. Trắc nghiệm", "B. Tự luận"), in `part` ở `level`
    lúc đổi phần và lùi tiêu đề section xuống `level + 1`; section có `title` trùng `part` không in lại.
    Không section nào có `part` ⇒ như cũ."""
    has_parts = any(s.get("part") for s in secs)
    part = sec.get("part")
    if part and part != state.get("part"):
        cd.heading(doc, part.replace("\\*", "*"), level)
        state["part"] = part
    title = sec.get("title")
    if title and title != part:
        cd.heading(doc, title.replace("\\*", "*"), level + 1 if has_parts else level)


def render_sections(doc, data, heading_level=2, is_exam=False, base_dir=None):
    show_levels = bool(data.get("show_levels", False))
    secs = data.get("sections", [])
    state = {}
    for sec in secs:
        if sec.get("page_break_before"):
            cd.page_break(doc)
        section_heading(doc, secs, sec, heading_level, state)
        intro = section_intro(sec, is_exam)
        if intro:
            cd.para(doc, intro, italic=True, space_after=4, keep_next=True)
        for p in sec.get("problems", []):
            render_problem(doc, sec, p, show_levels, is_exam, base_dir)


def _problem_answer(doc, kind, p, show_source, base_dir=None):
    """Một mục đáp án: nhãn + đáp số/đáp án + lời giải. Trả về False nếu không có gì để in."""
    if kind == "truefalse":
        ans = "; ".join(f"{chr(97 + i)}) {'Đ' if st.get('answer') else 'S'}"
                       for i, st in enumerate(p.get("statements", [])))
    elif not (p.get("solution") or (kind != "mcq" and p.get("answer") is not None)):
        return False
    sol = p.get("solution")
    # keep_next chỉ khi lời giải in thành các đoạn riêng phía sau; đáp án trắc nghiệm nằm trọn trong
    # một đoạn mà đều keep_next thì Word xích cả khối và đẩy sang trang mới, để trống nửa trang
    inline_sol = kind in ("mcq", "truefalse") and isinstance(sol, str)
    para = cd.para(doc, space_after=2, space_before=4, keep_next=bool(sol) and not inline_sol)
    cd.run(para, f"{p['_label']} ", bold=True, color=cd.NAVY)
    note = source_note(p, show_source)
    if note:
        cd.run(para, note + " ", italic=True, color=cd.GREY2, size=cd.BODY() - 1)
    if kind == "mcq":
        cd.run(para, f"Đáp án {p.get('answer', '')}. ", bold=True)
    elif kind == "truefalse":
        cd.run(para, ans + ". ", bold=True)
    elif p.get("answer") is not None and not p.get("solution"):
        cd.rich(para, f"**Đáp số:** {p['answer']}")
    if sol:
        if kind in ("mcq", "truefalse") and isinstance(sol, str):
            cd.rich(para, sol)
        else:
            cd.solution_lines(doc, sol)
    if p.get("answer_figure"):
        cd.figure(doc, p["answer_figure"], p.get("figure_width", 6), base_dir)
    return True


def has_sample(data):
    """Tài liệu có trộn bài mẫu và bài mới không — chỉ khi đó nhãn '(bài bổ sung)' mới có nghĩa."""
    return any(p.get("source") == "mau" for s in data.get("sections", []) for p in s.get("problems", []))


def answers_heading(data, default=None):
    """Tiêu đề phần/ file đáp án. `answers_title` của JSON luôn thắng; không đặt thì dùng `default`
    của chỗ gọi, không có `default` thì tiêu đề chung hai môn `ĐÁP ÁN – <title>`."""
    return data.get("answers_title") or default or f"ĐÁP ÁN – {data['title']}"


def render_answers(doc, data, title="ĐÁP ÁN – HƯỚNG DẪN GIẢI", with_break=True, key_tables=True, base_dir=None):
    if with_break:
        cd.page_break(doc)
    if title:
        cd.heading(doc, title, 1)
    show_source = data.get("show_source", has_sample(data))
    secs = data.get("sections", [])
    state = {}
    for sec in secs:
        if len(secs) > 1:
            section_heading(doc, secs, sec, 2, state)
        kind = sec.get("kind", "essay")
        probs = sec.get("problems", [])
        if kind == "mcq" and key_tables:
            nums = [p["_label"].rstrip(".").replace("Câu ", "") for p in probs]
            cd.table(doc, ["Câu"] + nums, [["Đáp án"] + [str(p.get("answer", "")) for p in probs]])
        for p in probs:
            _problem_answer(doc, kind, p, show_source, base_dir)


# ---------- worksheet ----------

def doc_title(doc, data, cfg, lines_right):
    """Khối tiêu đề: mặc định 1 tiêu đề căn giữa (+ dòng phụ nếu có); show_brand=true => bảng 2 cột brand | tiêu đề."""
    if data.get("show_brand") and cfg.get("brand"):
        left = [ln for ln in [cfg.get("brand"), cfg.get("contact")] if ln]
        cd.title_block(doc, left, lines_right)
        return
    for i, ln in enumerate(lines_right):
        cd.para(doc, f"**{ln}**" if i == 0 else ln, size=cd.BODY() + (3 if i == 0 else 0),
                align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2 if i < len(lines_right) - 1 else 8)


def footer_note(doc, data, default="--- Hết ---"):
    """Dòng kết của phiếu và giáo án (S-6). `footer_note: ""` trong JSON ⇒ không in."""
    note = data.get("footer_note", default)
    if note:
        cd.para(doc, note, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=8, italic=True)


def render_worksheet(doc, data, cfg, answers_mode, base_dir=None):
    doc_title(doc, data, cfg, [data["title"]] + ([data["subtitle"]] if data.get("subtitle") else []))
    if data.get("student_line", True):
        cd.student_line(doc)
    render_notes(doc, data)
    if data.get("notes"):
        cd.heading(doc, data.get("problems_title", "B. BÀI TẬP"), 2)
    render_sections(doc, data, heading_level=3 if data.get("notes") else 2, base_dir=base_dir)
    footer_note(doc, data)
    if answers_mode == "inline":
        render_answers(doc, data, title=answers_heading(data, "ĐÁP ÁN – HƯỚNG DẪN GIẢI"), base_dir=base_dir)


# ---------- exam ----------

def shuffle_variant(data, code):
    """Bản sao đề: nội dung riêng của mã (`variants[code].sections`, nếu có), xáo thứ tự câu theo
    seed = mã đề, rồi cân bằng lại A/B/C/D cho mã đó."""
    v = copy.deepcopy(data)
    own = (data.get("variants") or {}).get(code)
    if own:
        v["sections"] = copy.deepcopy(own["sections"])
    rng = random.Random(f"{data.get('title','')}|{code}")
    for sec in v.get("sections", []):
        probs = sec.get("problems", [])
        # mặc định chỉ xáo trắc nghiệm; tự luận giữ thứ tự tăng dần độ khó (câu chặn điểm 10 ở cuối)
        default_shuffle = sec.get("kind") in ("mcq", "truefalse")
        if sec.get("shuffle", default_shuffle) and len(probs) > 1:
            rng.shuffle(probs)
    if v.get("balance_mcq", True):
        balance_mcq(v, seed=code)
    assign_labels(v)
    return v


CODE_NAMES = {"01": "ĐỀ LẺ", "02": "ĐỀ CHẴN"}


def exam_header(doc, data, cfg, code=None):
    """Đầu đề kiểm tra: tên đề · ĐỀ LẺ (Mã đề 01) · thời gian. KHÔNG in dòng môn (S-5) và KHÔNG in tên
    chương/bài/phạm vi (thầy yêu cầu đề không ghi phạm vi kiến thức; `subtitle` chỉ dùng cho phiếu/giáo án)."""
    lines = [data["title"]]
    if code:
        name = (data.get("exam_code_names") or CODE_NAMES).get(code)
        lines.append(f"{name} (Mã đề {code})" if name else f"Mã đề {code}")
    if data.get("time_minutes"):
        lines.append(f"Thời gian làm bài: {data['time_minutes']} phút (không kể thời gian giao đề)")
    doc_title(doc, data, cfg, lines)


def render_exam_variant(doc, v, data, cfg, code, base_dir=None):
    exam_header(doc, data, cfg, code)
    if data.get("student_line", True):
        cd.student_line(doc, with_score=True)
    if data.get("instructions"):
        cd.para(doc, f"*{data['instructions']}*", space_after=4)
    render_sections(doc, v, heading_level=2, is_exam=True, base_dir=base_dir)
    cd.para(doc, data.get("footer_note", "--------- HẾT ---------"),
            align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, bold=True)


def render_exam_answers(doc, data, cfg, variants, base_dir=None):
    cd.heading(doc, answers_heading(data), 1)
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
                named = len(variants) > 1 or data.get("exam_code")  # một mã không tên: đầu đề cũng không in mã
                cd.para(doc, f"**Mã đề {code}** – {title}" if named else f"**{title}**", space_before=6)
                cd.table(doc, ["Câu"] + nums, [["Đáp án"] + ans])
    if data.get("scoring"):
        cd.para(doc, f"**Thang điểm:** {data['scoring']}")
    order = [p.get("unit") for sec in data.get("sections", []) for p in sec["problems"] if p.get("unit")]
    # mã có nội dung riêng (variants) ⇒ phân bố + hướng dẫn giải cho từng mã; chỉ xáo ⇒ theo mã đầu
    for code, base in (variants if data.get("variants") else variants[:1]):
        units = {}
        for sec in base.get("sections", []):
            for p in sec["problems"]:
                if p.get("unit"):
                    u = units.setdefault(p["unit"], {"labels": [], "NB": 0, "TH": 0, "VD": 0, "VDC": 0})
                    u["labels"].append(p["_label"].rstrip(".:").split(" (")[0])   # "Câu 3" / "Bài 1" — không trộn số
                    lv = level_tag(p)
                    if lv in u:
                        u[lv] += 1
        if units:
            cd.para(doc, "**Phân bố nội dung** (số câu theo mã đề %s)" % code, space_before=6)
            rows = []
            for u in dict.fromkeys(order + list(units)):
                if u in units:
                    d = units[u]
                    rows.append([u, str(d["NB"]), str(d["TH"]), str(d["VD"]), str(d["VDC"]),
                                 str(len(d["labels"])), ", ".join(d["labels"])])
            cd.table(doc, ["Nội dung", "NB", "TH", "VD", "VDC", "Tổng", "Câu"], rows,
                     widths=[2.4, 0.5, 0.5, 0.5, 0.5, 0.6, 2.2])
        cd.heading(doc, f"HƯỚNG DẪN GIẢI (theo mã đề {code})", 2)
        render_answers(doc, base, title="", with_break=False, key_tables=False, base_dir=base_dir)


def build_exam(data, cfg, out, answers_mode, header, base_dir=None):
    codes = data.get("exam_codes") or (["01", "02"] if data.get("exam_code") is None else [data["exam_code"]])
    if len(codes) > 1:
        for code in codes:
            if code != codes[0] and code not in (data.get("variants") or {}):
                print(f"[build] Mã đề {code} chưa có nội dung riêng (variants) — chỉ xáo thứ tự; "
                      "nên đổi số và câu chữ.", file=sys.stderr)
    variants = []
    for code in codes:
        v = shuffle_variant(data, code) if len(codes) > 1 else copy.deepcopy(data)
        if len(codes) == 1:
            assign_labels(v)
        variants.append((code, v))
    written = []
    for code, v in variants:
        doc = cd.base_doc(cfg, header)
        render_exam_variant(doc, v, data, cfg, code if len(codes) > 1 else data.get("exam_code"), base_dir)
        if answers_mode == "inline":
            cd.page_break(doc)
            render_exam_answers(doc, data, cfg, [(code, v)], base_dir)
        path = out if len(codes) == 1 else out.with_name(f"{out.stem}_DE_{code}{out.suffix}")
        doc.save(path); written.append(path)
    if answers_mode == "separate":
        doc = cd.base_doc(cfg, header)
        render_exam_answers(doc, data, cfg, variants, base_dir)
        path = out.with_name(f"{out.stem}_DAP_AN{out.suffix}")
        doc.save(path); written.append(path)
    return written


# ---------- lesson plan ----------

def render_theory(doc, data, base_dir=None):
    for ent in data.get("theory", []):
        lvl = int(ent.get("level", 2))
        if ent.get("heading"):
            cd.heading(doc, ent["heading"], lvl)
        for ln in ent.get("lines", []):
            _line(doc, ln)
        if ent.get("code"):
            cd.code_block(doc, ent["code"])
        if ent.get("table"):
            cd.table(doc, ent["table"]["headers"], ent["table"]["rows"], ent["table"].get("widths"))
        if ent.get("box"):
            cd.boxed(doc, ent["box"].get("title", ""), ent["box"].get("lines", []))
        if ent.get("figure"):
            cd.figure(doc, ent["figure"], ent.get("figure_width", 6), base_dir)
        for i, ex in enumerate(ent.get("examples", []), 1):
            p = cd.para(doc, space_after=2, space_before=4, keep_next=True)
            cd.run(p, ex.get("label") or f"Ví dụ {i}. ", bold=True, italic=True)
            cd.rich(p, ex["text"])
            if ex.get("solution"):
                cd.para(doc, "**Lời giải**", space_after=1, indent=0.3)
                cd.solution_lines(doc, ex["solution"])
            if ex.get("figure"):
                cd.figure(doc, ex["figure"], ex.get("figure_width", 6), base_dir)


def render_lesson_plan(doc, data, cfg, answers_mode, base_dir=None):
    doc_title(doc, data, cfg,
              ["GIÁO ÁN CHUYÊN ĐỀ – " + data["title"]] + ([data["subtitle"]] if data.get("subtitle") else []))
    if data.get("student_line", True):
        cd.student_line(doc)
    if data.get("objectives"):
        cd.boxed(doc, "Mục tiêu", data["objectives"])
    part1 = data.get("part1_title", "PHẦN I. LÝ THUYẾT VÀ CÁC DẠNG TOÁN")
    if part1:
        cd.heading(doc, part1, 1)
    render_notes(doc, data, title="1. Kiến thức cần nhớ")
    render_theory(doc, data, base_dir)
    if not any(s.get("problems") for s in data.get("sections", [])):
        footer_note(doc, data)
        return  # giáo án chỉ có lý thuyết (chế độ A): không in Phần II/III rỗng
    cd.heading(doc, data.get("part2_title", "PHẦN II. HỆ THỐNG BÀI TẬP"), 1)
    render_sections(doc, data, heading_level=2, base_dir=base_dir)
    footer_note(doc, data)
    if answers_mode == "inline":
        render_answers(doc, data,
                       title=answers_heading(data, data.get("part3_title")
                                             or "PHẦN III. ĐÁP ÁN – HƯỚNG DẪN GIẢI"), base_dir=base_dir)


# ---------- main ----------

REQUIRED = {"doc_type", "title", "sections"}

# Khoá của bản 2.x không còn tác dụng: tài liệu cũ vẫn dựng được, chỉ cảnh báo một lần mỗi lệnh.
DROPPED_KEYS = {
    "subject_line": "v3 không in dòng môn — bỏ khoá này khỏi JSON",
    "title_lines": "v3 dùng 'GIÁO ÁN CHUYÊN ĐỀ – <title>' — chuyển nội dung sang 'subtitle' hoặc mục I",
}


def warn_dropped_keys(data):
    for key, how in DROPPED_KEYS.items():
        if data.get(key):
            print(f"[build] Bỏ qua khoá '{key}': {how}.", file=sys.stderr)


def validate(data):
    missing = REQUIRED - set(data)
    if missing:
        raise SystemExit(f"JSON thiếu khoá bắt buộc: {sorted(missing)}")
    if data["doc_type"] not in ("worksheet", "exam", "lesson_plan"):
        raise SystemExit("doc_type phải là worksheet | exam | lesson_plan")
    for si, sec in enumerate(data["sections"]):
        for pi, p in enumerate(sec.get("problems", [])):
            where = f"sections[{si}].problems[{pi}]"
            if "text" not in p:
                raise SystemExit(f"{where}: thiếu 'text'")
            if sec.get("kind") == "mcq":
                if len(p.get("options", [])) < 2:
                    raise SystemExit(f"{where}: MCQ cần 'options'")
                if str(p.get("answer", "")).upper() not in "ABCDEFGH"[:len(p["options"])]:
                    raise SystemExit(f"{where}: 'answer' MCQ phải là chữ cái A/B/C/D")
            if sec.get("kind") == "truefalse" and not p.get("statements"):
                raise SystemExit(f"{where}: Đúng/Sai cần 'statements'")


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if not args:
        print(__doc__); return 2
    inp = Path(args[0])
    data = json.loads(inp.read_text(encoding="utf-8"))
    validate(data)
    warn_dropped_keys(data)
    out = Path(args[1]) if len(args) > 1 else inp.with_suffix(".docx")
    cfg_path = None
    answers_mode = None
    for i, a in enumerate(argv):
        if a == "--config":
            cfg_path = argv[i + 1]
        if a == "--answers":
            answers_mode = argv[i + 1]
    header = "--no-header" not in argv
    cfg = load_config(cfg_path)
    if not cfg["configured"]:
        print("[build] Cảnh báo: chưa cấu hình tên giáo viên (python config.py --init). Header sẽ trống.",
              file=sys.stderr)
    dt = data["doc_type"]
    if answers_mode is None:
        answers_mode = data.get("answers") or ("separate" if dt == "exam" else cfg.get("answers_default", "separate"))
    out.parent.mkdir(parents=True, exist_ok=True)

    base_dir = inp.parent
    if data.get("balance_mcq", True):
        balance_mcq(data)
    if dt == "exam":
        written = build_exam(data, cfg, out, answers_mode, header, base_dir)
    else:
        assign_labels(data)
        doc = cd.base_doc(cfg, header)
        (render_worksheet if dt == "worksheet" else render_lesson_plan)(doc, data, cfg, answers_mode, base_dir)
        doc.save(out); written = [out]
        if answers_mode == "separate" and any(s.get("problems") for s in data.get("sections", [])):
            adoc = cd.base_doc(cfg, header)
            render_answers(adoc, data, with_break=False, title=answers_heading(data), base_dir=base_dir)
            p = out.with_name(f"{out.stem}_DAP_AN{out.suffix}")
            adoc.save(p); written.append(p)
    for w in written:
        print("SAVED", w)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
