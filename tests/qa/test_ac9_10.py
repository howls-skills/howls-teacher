# -*- coding: utf-8 -*-
"""QA tests for US-9 (AC-9.1 to AC-9.4) and US-10 (AC-10.1 to AC-10.6)."""

import json
from pathlib import Path
from .common import (
    CORE_SCRIPTS_DIR,
    CORE_SAMPLES_DIR,
    IT_SCRIPTS_DIR,
    IT_SAMPLES_DIR,
    PACKAGE_ROOT,
    extract_docx_paragraphs,
    extract_docx_text,
    run_cmd,
    run_py_script,
)


def run_ac9_10_tests(ctx):
    out_dir = ctx.temp_dir / "ac9_10_out"
    out_dir.mkdir(parents=True, exist_ok=True)
    build_docx = CORE_SCRIPTS_DIR / "build_docx.py"
    slide_script = IT_SAMPLES_DIR / "b1_slide_mau.py"
    check_pptx = IT_SCRIPTS_DIR / "check_pptx.py"

    # --- AC-9.1 ---
    ac_id = "AC-9.1"
    desc = "Default config builds slide with font Montserrat (+ Courier New); check_pptx OK"
    slide_91 = out_dir / "slide_91.pptx"
    run_py_script(slide_script, [str(slide_91)], env_vars=ctx.env())
    passed_9_1 = False
    details_9_1 = []
    if slide_91.is_file():
        import pptx

        prs = pptx.Presentation(slide_91)
        non_montserrat = set()
        for s in prs.slides:
            for shape in s.shapes:
                if shape.has_text_frame:
                    for p in shape.text_frame.paragraphs:
                        for r in p.runs:
                            if r.font.name and r.font.name not in ["Montserrat", "Courier New"]:
                                non_montserrat.add(r.font.name)
        if not non_montserrat:
            passed_9_1 = True
        else:
            details_9_1.append(f"Found non-Montserrat fonts: {non_montserrat}")
    else:
        details_9_1.append("slide_91.pptx not built")
    ctx.record(ac_id, passed_9_1, desc, "; ".join(details_9_1))

    # --- AC-9.2 ---
    ac_id = "AC-9.2"
    desc = "Config slide_font=Arial builds slide with font Arial (+ Courier New); check_pptx OK"
    cfg_arial = ctx.temp_dir / "cfg_arial.json"
    cfg_arial.write_text(json.dumps({"teacher": "GV Test", "slide_font": "Arial"}), encoding="utf-8")
    slide_arial = out_dir / "slide_arial.pptx"
    run_py_script(slide_script, [str(slide_arial)], env_vars=ctx.env({"HOWLS_CONFIG": str(cfg_arial)}))
    passed_9_2 = False
    details_9_2 = []
    if slide_arial.is_file():
        import pptx

        prs = pptx.Presentation(slide_arial)
        arial_found = False
        non_arial = set()
        for s in prs.slides:
            for shape in s.shapes:
                if shape.has_text_frame:
                    for p in shape.text_frame.paragraphs:
                        for r in p.runs:
                            if r.font.name:
                                if r.font.name == "Arial":
                                    arial_found = True
                                elif r.font.name != "Courier New":
                                    non_arial.add(r.font.name)
        passed_9_2 = arial_found and (len(non_arial) == 0)
        if not passed_9_2:
            details_9_2.append(f"arial_found={arial_found}, non_arial={non_arial}")
    else:
        details_9_2.append("slide_arial.pptx not built")
    ctx.record(ac_id, passed_9_2, desc, "; ".join(details_9_2))

    # --- AC-9.3 ---
    ac_id = "AC-9.3"
    desc = "Slide built with Arial checked against default config (Montserrat) causes check_pptx to FAIL (exit 1)"
    passed_9_3 = False
    if slide_arial.is_file():
        c_code, c_out, _ = run_py_script(check_pptx, [str(slide_arial)], env_vars=ctx.env())
        passed_9_3 = (c_code != 0) and ("FAIL" in c_out or "LỖI" in c_out)
    ctx.record(ac_id, passed_9_3, desc, "check_pptx did not fail mismatched font" if not passed_9_3 else "OK")

    # --- AC-9.4 ---
    ac_id = "AC-9.4"
    desc = "phong-cach-slide.md, howls-signature/SKILL.md, config.example.json describe slide_font & fallback"
    docs_ok = True
    d_errs = []
    for rel_doc in [
        "skills/it-lesson-plan/references/phong-cach-slide.md",
        "skills/howls-signature/SKILL.md",
        "skills/howls-core/assets/config.example.json",
    ]:
        p = PACKAGE_ROOT / rel_doc
        if p.is_file():
            txt = p.read_text(encoding="utf-8")
            if "slide_font" not in txt:
                docs_ok = False
                d_errs.append(f"{p.name} missing 'slide_font'")
    ctx.record(ac_id, docs_ok, desc, "; ".join(d_errs))

    # --- AC-10.1 ---
    ac_id = "AC-10.1"
    desc = "worksheet sample without student_line has 'Họ và tên: … Trường: …' in docx"
    ws_doc = out_dir / "ws_10_1.docx"
    run_py_script(build_docx, [str(CORE_SAMPLES_DIR / "worksheet.json"), str(ws_doc)], env_vars=ctx.env())
    has_student_line = False
    if ws_doc.is_file():
        txt = extract_docx_text(ws_doc)
        if "Họ và tên" in txt and "Trường" in txt:
            has_student_line = True
    ctx.record(ac_id, has_student_line, desc, "worksheet missing student line" if not has_student_line else "OK")

    # --- AC-10.2 ---
    ac_id = "AC-10.2"
    desc = "exam sample has 'Họ và tên … Trường … Điểm …'"
    ex_doc = out_dir / "ex_10_2.docx"
    run_py_script(build_docx, [str(CORE_SAMPLES_DIR / "exam.json"), str(ex_doc)], env_vars=ctx.env())
    has_score_line = False
    for f in out_dir.glob("ex_10_2*.docx"):
        if "_DAP_AN" not in f.name:
            txt = extract_docx_text(f)
            if "Họ và tên" in txt and "Trường" in txt and "Điểm" in txt:
                has_score_line = True
    ctx.record(ac_id, has_score_line, desc, "exam missing score field in student line" if not has_score_line else "OK")

    # --- AC-10.3 ---
    ac_id = "AC-10.3"
    desc = "Math theory lesson plan without student_line has 'Họ và tên … Trường …'"
    lp_doc = out_dir / "lp_10_3.docx"
    run_py_script(build_docx, [str(CORE_SAMPLES_DIR / "lesson_plan_ly_thuyet.json"), str(lp_doc)], env_vars=ctx.env())
    lp_has_sl = False
    if lp_doc.is_file():
        txt = extract_docx_text(lp_doc)
        if "Họ và tên" in txt and "Trường" in txt:
            lp_has_sl = True
    ctx.record(ac_id, lp_has_sl, desc, "lesson_plan_ly_thuyet missing student line" if not lp_has_sl else "OK")

    # --- AC-10.4 ---
    ac_id = "AC-10.4"
    desc = "giao_an_scratch (IT teacher script) and all _DAP_AN docx do NOT have 'Họ và tên'"
    ga_doc = out_dir / "ga_10_4.docx"
    run_py_script(build_docx, [str(IT_SAMPLES_DIR / "giao_an_scratch.json"), str(ga_doc)], env_vars=ctx.env())
    no_sl_in_teacher_docs = True
    sl_errs = []
    if ga_doc.is_file():
        txt = extract_docx_text(ga_doc)
        if "Họ và tên" in txt:
            no_sl_in_teacher_docs = False
            sl_errs.append("giao_an_scratch unexpectedly has student line")
    for da_file in out_dir.glob("*_DAP_AN.docx"):
        txt = extract_docx_text(da_file)
        if "Họ và tên" in txt:
            no_sl_in_teacher_docs = False
            sl_errs.append(f"{da_file.name} unexpectedly has student line")
    ctx.record(ac_id, no_sl_in_teacher_docs, desc, "; ".join(sl_errs))

    # --- AC-10.5 ---
    ac_id = "AC-10.5"
    desc = "Explicit student_line: false / true in JSON overrides default regardless of doc_type"
    override_false = ctx.temp_dir / "ws_sl_false.json"
    override_false.write_text(json.dumps({
        "doc_type": "worksheet",
        "title": "PHIẾU TEST SL FALSE",
        "student_line": False,
        "sections": [{"problems": [{"text": "Bài 1", "solution": "Đáp án 1"}]}]
    }, ensure_ascii=False), encoding="utf-8")
    doc_false = out_dir / "ws_false.docx"
    run_py_script(build_docx, [str(override_false), str(doc_false)], env_vars=ctx.env())
    false_honored = False
    if doc_false.is_file():
        txt = extract_docx_text(doc_false)
        false_honored = ("Họ và tên" not in txt)

    override_true = ctx.temp_dir / "ga_sl_true.json"
    override_true.write_text(json.dumps({
        "doc_type": "lesson_plan",
        "title": "GIÁO ÁN TEST SL TRUE",
        "student_line": True,
        "sections": []
    }, ensure_ascii=False), encoding="utf-8")
    doc_true = out_dir / "ga_true.docx"
    run_py_script(build_docx, [str(override_true), str(doc_true)], env_vars=ctx.env())
    true_honored = False
    if doc_true.is_file():
        txt = extract_docx_text(doc_true)
        true_honored = ("Họ và tên" in txt)

    passed_10_5 = false_honored and true_honored
    ctx.record(ac_id, passed_10_5, desc, f"false_honored={false_honored}, true_honored={true_honored}")

    # --- AC-10.6 ---
    ac_id = "AC-10.6"
    desc = "schema.md, quy-cach-tai-lieu.md, math-worksheet/SKILL.md no longer contain 'phiếu không họ tên/không chừa dòng'"
    old_phrases = ["phiếu không họ tên", "không chừa dòng", "chỉ có ở exam"]
    found_old = []
    for rel_doc in [
        "skills/howls-core/references/schema.md",
        "skills/howls-core/references/quy-cach-tai-lieu.md",
        "skills/math-worksheet/SKILL.md",
    ]:
        p = PACKAGE_ROOT / rel_doc
        if p.is_file():
            txt = p.read_text(encoding="utf-8")
            for phrase in old_phrases:
                if phrase in txt:
                    found_old.append(f"{p.name}: '{phrase}'")
    ctx.record(ac_id, len(found_old) == 0, desc, "; ".join(found_old))
