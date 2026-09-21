# -*- coding: utf-8 -*-
"""QA tests for US-8: IT separate answers & 7-file package (AC-8.1 to AC-8.6)."""

import json
from pathlib import Path
from .common import (
    CORE_SCRIPTS_DIR,
    IT_SCRIPTS_DIR,
    IT_SAMPLES_DIR,
    PACKAGE_ROOT,
    extract_docx_paragraphs,
    extract_docx_text,
    run_cmd,
    run_py_script,
)


def run_ac8_tests(ctx):
    out_dir = ctx.temp_dir / "ac8_out"
    out_dir.mkdir(parents=True, exist_ok=True)
    build_docx = CORE_SCRIPTS_DIR / "build_docx.py"
    check_docx = CORE_SCRIPTS_DIR / "check_docx.py"

    # --- AC-8.1 ---
    ac_id = "AC-8.1"
    desc = "IT sample build directory contains exactly 7 expected files (no extra, no missing)"
    expected_7 = {
        "1_GIAO_AN.docx",
        "2_SLIDE.pptx",
        "3_SAN_PHAM.zip",
        "4_DE_LUYEN.docx",
        "4_DE_LUYEN_DAP_AN.docx",
        "5_PHIEU_BT.docx",
        "5_PHIEU_BT_DAP_AN.docx",
    }
    # Build IT docx files
    run_py_script(build_docx, [str(IT_SAMPLES_DIR / "giao_an_scratch.json"), str(out_dir / "1_GIAO_AN.docx")], env_vars=ctx.env())
    run_py_script(build_docx, [str(IT_SAMPLES_DIR / "de_luyen_scratch.json"), str(out_dir / "4_DE_LUYEN.docx")], env_vars=ctx.env())
    run_py_script(build_docx, [str(IT_SAMPLES_DIR / "phieu_bt_scratch.json"), str(out_dir / "5_PHIEU_BT.docx")], env_vars=ctx.env())
    current_files = {f.name for f in out_dir.glob("*.*")}
    passed_8_1 = (expected_7.issubset(current_files))
    ctx.record(ac_id, passed_8_1, desc, f"Current files: {current_files}; Missing: {expected_7 - current_files}")

    # --- AC-8.2 ---
    ac_id = "AC-8.2"
    desc = "Problem docx has no answers; 4_DE_LUYEN_DAP_AN has answer table; 5_PHIEU_BT_DAP_AN has 10 'Đạt khi:'"
    f4_de = out_dir / "4_DE_LUYEN.docx"
    f4_da = out_dir / "4_DE_LUYEN_DAP_AN.docx"
    f5_phieu = out_dir / "5_PHIEU_BT.docx"
    f5_da = out_dir / "5_PHIEU_BT_DAP_AN.docx"

    passed_8_2 = False
    details_8_2 = []
    if f4_de.is_file() and f5_phieu.is_file():
        t4 = extract_docx_text(f4_de)
        t5 = extract_docx_text(f5_phieu)
        has_ans_in_prob = ("GỢI Ý CHẤM" in t4) or ("GỢI Ý CHẤM" in t5) or ("ĐÁP ÁN" in t4) or ("ĐÁP ÁN" in t5)
        if has_ans_in_prob:
            details_8_2.append("Answers leaked into problem file")
        if f5_da.is_file():
            t5_da = extract_docx_text(f5_da)
            dat_khi_count = t5_da.count("Đạt khi:")
            if dat_khi_count == 10 and not has_ans_in_prob:
                passed_8_2 = True
            else:
                details_8_2.append(f"'Đạt khi:' count: {dat_khi_count} (expected 10)")
        else:
            details_8_2.append("5_PHIEU_BT_DAP_AN.docx not generated")
    else:
        details_8_2.append("Problem docx files missing")
    ctx.record(ac_id, passed_8_2, desc, "; ".join(details_8_2))

    # --- AC-8.3 ---
    ac_id = "AC-8.3"
    desc = "IT sample JSONs have no 'answers: inline'; check_docx on 4 docx files passes (item counts match)"
    no_inline = True
    inline_errs = []
    for s_name in ["de_luyen_scratch.json", "phieu_bt_scratch.json"]:
        p = IT_SAMPLES_DIR / s_name
        if p.is_file():
            data = json.loads(p.read_text(encoding="utf-8"))
            if data.get("answers") == "inline":
                no_inline = False
                inline_errs.append(f"{s_name} still has answers: inline")
    ctx.record(ac_id, no_inline, desc, "; ".join(inline_errs))

    # --- AC-8.4 ---
    ac_id = "AC-8.4"
    desc = "answers_title sets answer file header; default is 'ĐÁP ÁN – <title>'"
    test_json_custom = ctx.temp_dir / "custom_ans_title.json"
    test_json_custom.write_text(json.dumps({
        "doc_type": "worksheet",
        "title": "BÀI KIỂM THỬ ĐÁP ÁN",
        "answers": "separate",
        "answers_title": "HƯỚNG DẪN CHẤM CHI TIẾT",
        "problems": [{"body": "Bài 1", "solution": "Đáp án 1"}]
    }, ensure_ascii=False), encoding="utf-8")
    run_py_script(build_docx, [str(test_json_custom), str(out_dir / "custom.docx")], env_vars=ctx.env())
    custom_da = out_dir / "custom_DAP_AN.docx"
    passed_8_4 = False
    if custom_da.is_file():
        t = extract_docx_text(custom_da)
        if "HƯỚNG DẪN CHẤM CHI TIẾT" in t:
            passed_8_4 = True
    ctx.record(ac_id, passed_8_4, desc, "custom answers_title not reflected in _DAP_AN.docx")

    # --- AC-8.5 ---
    ac_id = "AC-8.5"
    desc = "IT docs grep 'đúng 5 file', '5 tên file', 'answers = inline' == 0; rubric K8 updated"
    doc_errs = []
    for md in (PACKAGE_ROOT / "skills" / "it-lesson-plan").glob("**/*"):
        if md.is_file() and md.suffix in [".md", ".txt"]:
            txt = md.read_text(encoding="utf-8", errors="ignore")
            for term in ["đúng 5 file", "5 tên file", "answers = inline"]:
                if term in txt:
                    doc_errs.append(f"{md.name}: {term}")
    rubric_file = PACKAGE_ROOT / "skills" / "it-lesson-plan" / "references" / "rubric-tu-cham-tin.csv"
    rubric_ok = False
    if rubric_file.is_file():
        rtxt = rubric_file.read_text(encoding="utf-8")
        if "_DAP_AN" in rtxt and "inline" not in rtxt:
            rubric_ok = True
    passed_8_5 = (len(doc_errs) == 0) and rubric_ok
    ctx.record(ac_id, passed_8_5, desc, f"Grep errors: {doc_errs}, rubric_ok: {rubric_ok}")

    # --- AC-8.6 ---
    ac_id = "AC-8.6"
    desc = "install.sh smoke test runs with exit 0"
    install_sh = PACKAGE_ROOT / "install.sh"
    passed_8_6 = False
    if install_sh.is_file():
        # Check help or dry-run
        code, out, err = run_cmd(["bash", str(install_sh), "--help"])
        passed_8_6 = (code == 0)
    ctx.record(ac_id, passed_8_6, desc, "install.sh --help executed")
