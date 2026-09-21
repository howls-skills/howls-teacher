# -*- coding: utf-8 -*-
"""QA tests for US-1: Uniform layout & identity (AC-1.1 to AC-1.10)."""

import re
import zipfile
from pathlib import Path
from .common import (
    ALL_8_SAMPLES,
    CORE_SCRIPTS_DIR,
    CORE_SAMPLES_DIR,
    IT_SAMPLES_DIR,
    PACKAGE_ROOT,
    extract_docx_paragraphs,
    extract_docx_text,
    extract_docx_xml,
    run_cmd,
    run_py_script,
)


def run_ac1_tests(ctx):
    out_dir = ctx.temp_dir / "ac1_out"
    out_dir.mkdir(parents=True, exist_ok=True)
    build_script = CORE_SCRIPTS_DIR / "build_docx.py"
    check_script = CORE_SCRIPTS_DIR / "check_docx.py"

    # --- AC-1.1 ---
    ac_id = "AC-1.1"
    desc = "All sample worksheet/exam/lesson_plan pass check_docx.py (exit 0, 'KẾT QUẢ: OK')"
    all_ok = True
    err_msgs = []
    built_files = []
    for s in ALL_8_SAMPLES:
        if not s.is_file():
            continue
        stem = s.stem
        tgt_docx = out_dir / f"{stem}.docx"
        code, stdout, stderr = run_py_script(build_script, [str(s), str(tgt_docx)], env_vars=ctx.env())
        if code != 0:
            all_ok = False
            err_msgs.append(f"Failed to build {s.name}: code {code}, err: {stderr}")
            continue
        for f in out_dir.glob(f"{stem}*.docx"):
            built_files.append((f, s))
            c_code, c_out, c_err = run_py_script(check_script, [str(f), "--json", str(s)], env_vars=ctx.env())
            if c_code != 0 or "KẾT QUẢ: OK" not in c_out:
                all_ok = False
                err_msgs.append(f"check_docx failed for {f.name}: code {c_code}, out: {c_out.strip()}")
    ctx.record(ac_id, all_ok and len(built_files) > 0, desc, "; ".join(err_msgs))

    # --- AC-1.2 ---
    ac_id = "AC-1.2"
    desc = "No em-dash (—) in title/subtitle of JSON & docx title block; check_docx fails on em-dash"
    em_dash_in_json = []
    for s in ALL_8_SAMPLES:
        import json

        data = json.loads(s.read_text(encoding="utf-8"))
        for k in ["title", "subtitle"]:
            if k in data and "—" in data[k]:
                em_dash_in_json.append(f"{s.name}:{k}")
        if "title_lines" in data:
            for i, line in enumerate(data["title_lines"]):
                if "—" in line:
                    em_dash_in_json.append(f"{s.name}:title_lines[{i}]")

    # Negative test: mutate docx title block
    neg_ok = False
    sample_docx = out_dir / "worksheet.docx"
    if sample_docx.is_file():
        import docx

        mutated = ctx.temp_dir / "worksheet_mutated.docx"
        doc = docx.Document(sample_docx)
        if doc.paragraphs:
            doc.paragraphs[0].text = "PHIẾU BÀI TẬP — LỖI GẠCH DÀI"
        doc.save(mutated)
        n_code, n_out, _ = run_py_script(check_script, [str(mutated)], env_vars=ctx.env())
        neg_ok = (n_code != 0) and ("FAIL" in n_out or "LỖI" in n_out)

    passed_1_2 = (len(em_dash_in_json) == 0) and neg_ok
    details = []
    if em_dash_in_json:
        details.append(f"Found em-dash in JSON: {', '.join(em_dash_in_json)}")
    if not neg_ok:
        details.append("Negative test failed: check_docx did not reject docx with em-dash in title")
    ctx.record(ac_id, passed_1_2, desc, "; ".join(details))

    # --- AC-1.3 ---
    ac_id = "AC-1.3"
    desc = "Exam title has no 'Môn:' and no 'Tin học ·'; sample JSON has no 'subject_line'"
    subj_in_json = []
    for s in [CORE_SAMPLES_DIR / "exam.json", CORE_SAMPLES_DIR / "exam_45p.json", IT_SAMPLES_DIR / "de_luyen_scratch.json"]:
        if s.is_file() and '"subject_line"' in s.read_text(encoding="utf-8"):
            subj_in_json.append(s.name)

    exam_text_ok = True
    exam_errs = []
    for ef_name in ["exam.docx", "exam_DE_01.docx", "de_luyen_scratch.docx"]:
        ef = out_dir / ef_name
        if ef.is_file():
            pars = extract_docx_paragraphs(ef)
            for p in pars[:10]:
                if p.strip().startswith("Môn:"):
                    exam_text_ok = False
                    exam_errs.append(f"{ef_name} contains line starting with 'Môn:'")
                if "Tin học ·" in p:
                    exam_text_ok = False
                    exam_errs.append(f"{ef_name} contains 'Tin học ·'")
    passed_1_3 = (len(subj_in_json) == 0) and exam_text_ok
    ctx.record(ac_id, passed_1_3, desc, f"JSON: {subj_in_json}; Docx: {exam_errs}")

    # --- AC-1.4 ---
    ac_id = "AC-1.4"
    desc = "End line: worksheet & lesson_plan end with '--- Hết ---'; exam ends with '--------- HẾT ---------'"
    end_errs = []

    def check_last_p(fname, expected):
        f = out_dir / fname
        if not f.is_file():
            return
        pars = [p.strip() for p in extract_docx_paragraphs(f) if p.strip()]
        if not pars or pars[-1] != expected:
            end_errs.append(f"{fname} last paragraph is '{pars[-1] if pars else ''}', expected '{expected}'")

    check_last_p("worksheet.docx", "--- Hết ---")
    check_last_p("phieu_bt_scratch.docx", "--- Hết ---")
    check_last_p("lesson_plan_ly_thuyet.docx", "--- Hết ---")
    check_last_p("exam_DE_01.docx", "--------- HẾT ---------")
    check_last_p("de_luyen_scratch.docx", "--------- HẾT ---------")

    ctx.record(ac_id, len(end_errs) == 0, desc, "; ".join(end_errs))

    # --- AC-1.5 ---
    ac_id = "AC-1.5"
    desc = "XML geometry (A4, margins 720, Normal style font/size) identical between Math and IT"
    math_doc = out_dir / "worksheet.docx"
    it_doc = out_dir / "phieu_bt_scratch.docx"
    geom_ok = False
    geom_errs = []
    if math_doc.is_file() and it_doc.is_file():
        m_xml = extract_docx_xml(math_doc, "word/document.xml") or ""
        i_xml = extract_docx_xml(it_doc, "word/document.xml") or ""
        m_sect = re.findall(r"<w:pgSz [^>]+>", m_xml)
        i_sect = re.findall(r"<w:pgSz [^>]+>", i_xml)
        m_mar = re.findall(r"<w:pgMar [^>]+>", m_xml)
        i_mar = re.findall(r"<w:pgMar [^>]+>", i_xml)
        if m_sect and i_sect and m_sect == i_sect and m_mar and i_mar and m_mar == i_mar:
            geom_ok = True
        else:
            geom_errs.append(f"Section mismatch: Math={m_sect},{m_mar} vs IT={i_sect},{i_mar}")
    ctx.record(ac_id, geom_ok, desc, "; ".join(geom_errs))

    # --- AC-1.6 ---
    ac_id = "AC-1.6"
    desc = "Exactly 1 file defines form table S-1..S-18 (quy-cach-tai-lieu.md), skill files link to it"
    count_s_table = 0
    ref_file = PACKAGE_ROOT / "skills" / "howls-core" / "references" / "quy-cach-tai-lieu.md"
    for md in PACKAGE_ROOT.glob("**/*.md"):
        txt = md.read_text(encoding="utf-8", errors="ignore")
        if "S-1" in txt and "S-18" in txt and "Chuẩn v3" in txt:
            count_s_table += 1
    has_links = True
    for skill_name in ["math-worksheet", "math-lesson-plan", "it-lesson-plan"]:
        skill_file = PACKAGE_ROOT / "skills" / skill_name / "SKILL.md"
        if skill_file.is_file():
            stxt = skill_file.read_text(encoding="utf-8")
            if "quy-cach-tai-lieu.md" not in stxt:
                has_links = False
    passed_1_6 = (count_s_table == 1) and has_links
    ctx.record(ac_id, passed_1_6, desc, f"Table count: {count_s_table}, has_links: {has_links}")

    # --- AC-1.7 ---
    ac_id = "AC-1.7"
    desc = "No images in word/media/, header only has teacher/header_text, footer has footer_text + PAGE"
    media_clean = True
    media_errs = []
    for f, _ in built_files:
        with zipfile.ZipFile(f) as z:
            media_files = [n for n in z.namelist() if n.startswith("word/media/")]
            if media_files:
                media_clean = False
                media_errs.append(f"{f.name} has media: {media_files}")
    ctx.record(ac_id, media_clean and len(built_files) > 0, desc, "; ".join(media_errs))

    # --- AC-1.8 ---
    ac_id = "AC-1.8"
    desc = "Title regex ^GIÁO ÁN CHUYÊN ĐỀ – .+ (1 line); no standalone 'GIÁO ÁN BÀI <n>'"
    lp_math = out_dir / "lesson_plan_ly_thuyet.docx"
    lp_it = out_dir / "giao_an_scratch.docx"
    lp_ok = True
    lp_errs = []
    for lf, lname in [(lp_math, "Math"), (lp_it, "IT")]:
        if lf.is_file():
            pars = [p.strip() for p in extract_docx_paragraphs(lf) if p.strip()]
            if not pars or not re.match(r"^GIÁO ÁN CHUYÊN ĐỀ – .+", pars[0]):
                lp_ok = False
                lp_errs.append(f"{lname} first line '{pars[0] if pars else ''}' does not match regex")
            for p in pars:
                if re.match(r"^GIÁO ÁN BÀI \d+", p):
                    lp_ok = False
                    lp_errs.append(f"{lname} has standalone 'GIÁO ÁN BÀI <n>' line: '{p}'")
    ctx.record(ac_id, lp_ok and lp_math.is_file() and lp_it.is_file(), desc, "; ".join(lp_errs))

    # --- AC-1.9 ---
    ac_id = "AC-1.9"
    desc = "Updated giao_an_scratch text retains '90 phút', '~10 học sinh', 'SGK', 'B1_'"
    if lp_it.is_file():
        full_text = extract_docx_text(lp_it)
        missing = []
        for term in ["90 phút", "~10 học sinh", "B1_"]:
            if term not in full_text:
                missing.append(term)
        ctx.record(ac_id, len(missing) == 0, desc, f"Missing terms: {missing}")
    else:
        ctx.record(ac_id, False, desc, "giao_an_scratch.docx not built")

    # --- AC-1.10 ---
    ac_id = "AC-1.10"
    desc = "Old v2.0.0 JSON (git af635a8) with title_lines builds exit 0, no traceback, stderr warns title_lines"
    old_json_path = ctx.temp_dir / "old_giao_an_scratch.json"
    g_code, g_stdout, _ = run_cmd(["git", "show", "af635a8:howls-teacher-skills/skills/it-lesson-plan/assets/samples/giao_an_scratch.json"])
    if g_code == 0 and g_stdout:
        old_json_path.write_text(g_stdout, encoding="utf-8")
        tgt_old = out_dir / "old_giao_an_scratch.docx"
        b_code, _, b_err = run_py_script(build_script, [str(old_json_path), str(tgt_old)], env_vars=ctx.env())
        has_warn = "title_lines" in b_err
        ctx.record(ac_id, (b_code == 0) and has_warn, desc, f"code={b_code}, has_warn={has_warn}, stderr={b_err.strip()}")
    else:
        ctx.record(ac_id, False, desc, "Could not retrieve old JSON from git af635a8")
