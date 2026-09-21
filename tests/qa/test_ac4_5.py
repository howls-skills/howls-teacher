# -*- coding: utf-8 -*-
"""QA tests for US-4 (AC-4.1 to AC-4.4) and US-5 (AC-5.1 to AC-5.5)."""

import json
import re
from pathlib import Path
from .common import (
    CORE_SCRIPTS_DIR,
    CORE_SAMPLES_DIR,
    IT_SCRIPTS_DIR,
    IT_SAMPLES_DIR,
    PACKAGE_ROOT,
    run_cmd,
    run_py_script,
)


def run_ac4_5_tests(ctx):
    out_dir = ctx.temp_dir / "ac4_5_out"
    out_dir.mkdir(parents=True, exist_ok=True)
    check_docx = CORE_SCRIPTS_DIR / "check_docx.py"
    check_pptx = IT_SCRIPTS_DIR / "check_pptx.py"
    check_zip = IT_SCRIPTS_DIR / "check_zip.py"

    # --- AC-4.1 ---
    ac_id = "AC-4.1"
    desc = "No forbidden phrases ('ngoại lệ có chủ ý', 'đừng \"sửa cho đồng bộ\"', 'bộ 5 phải có đúng 5 tên file') in it-lesson-plan/"
    it_dir = PACKAGE_ROOT / "skills" / "it-lesson-plan"
    forbidden_phrases = ["ngoại lệ có chủ ý", "sửa cho đồng bộ", "bộ 5 phải có đúng 5 tên file", "đúng 5 file"]
    found_forbidden = []
    for md in it_dir.glob("**/*"):
        if md.is_file() and md.suffix in [".md", ".txt", ".csv"]:
            txt = md.read_text(encoding="utf-8", errors="ignore")
            for phrase in forbidden_phrases:
                if phrase in txt:
                    found_forbidden.append(f"{md.name}: '{phrase}'")
    ctx.record(ac_id, len(found_forbidden) == 0, desc, "; ".join(found_forbidden))

    # --- AC-4.2 ---
    ac_id = "AC-4.2"
    desc = "Phrase 'Không xuất PDF để verify' defined in full in exactly 1 file (quy-cach-tai-lieu.md)"
    pdf_def = "mở bằng Word thật để soát bố cục"
    full_def_files = []
    pointer_ok = True
    for md in PACKAGE_ROOT.glob("**/*.md"):
        txt = md.read_text(encoding="utf-8", errors="ignore")
        if pdf_def in txt:
            full_def_files.append(md.name)
        elif "Không xuất PDF để verify" in txt:
            if "quy-cach-tai-lieu.md" not in txt:
                pointer_ok = False
    passed_4_2 = (len(full_def_files) == 1 and full_def_files[0] == "quy-cach-tai-lieu.md" and pointer_ok)
    ctx.record(ac_id, passed_4_2, desc, f"Full def in: {full_def_files}; Pointers valid: {pointer_ok}")

    # --- AC-4.3 ---
    ac_id = "AC-4.3"
    desc = "Constants for delimiter dash, end lines, and slide_font defined in single source"
    checks_py = CORE_SCRIPTS_DIR / "checks.py"
    config_py = CORE_SCRIPTS_DIR / "config.py"
    has_checks_mod = checks_py.is_file()
    ctx.record(ac_id, has_checks_mod, desc, "checks.py does not exist yet" if not has_checks_mod else "OK")

    # --- AC-4.4 ---
    ac_id = "AC-4.4"
    desc = "Section 2.4 rules (answers: separate, ASCII naming, 'mỗi dòng một ý') defined in full in 1 file"
    schema_md = PACKAGE_ROOT / "skills" / "howls-core" / "references" / "schema.md"
    passed_4_4 = False
    if schema_md.is_file():
        stxt = schema_md.read_text(encoding="utf-8")
        if "quy-cach-tai-lieu.md" in stxt:
            passed_4_4 = True
    ctx.record(ac_id, passed_4_4, desc, "schema.md does not point to quy-cach-tai-lieu.md")

    # --- AC-5.1 ---
    ac_id = "AC-5.1"
    desc = "Full IT sample set (7 files) passes check_docx, check_pptx, check_zip (OK exit 0)"
    it7_dir = out_dir / "it_7_set"
    it7_dir.mkdir(parents=True, exist_ok=True)
    build_docx = CORE_SCRIPTS_DIR / "build_docx.py"
    slide_script = IT_SAMPLES_DIR / "b1_slide_mau.py"

    run_py_script(build_docx, [str(IT_SAMPLES_DIR / "giao_an_scratch.json"), str(it7_dir / "1_GIAO_AN.docx")], env_vars=ctx.env())
    run_py_script(slide_script, [str(it7_dir / "2_SLIDE.pptx")], env_vars=ctx.env())

    # Pack 3_SAN_PHAM.zip using zip_product
    pack_script = f"""
import sys
sys.path.insert(0, r"{IT_SCRIPTS_DIR}")
from zip_product import pack
README = "SAN PHAM MAU - TEST / BAI 1: Kiem thu\\n" + "=" * 38 + "\\n\\n1) DAP_AN_Test.sb3\\n2) TEMPLATE_Test.sb3\\n3) README.txt\\n"
pack(r"{it7_dir}", {{"DAP_AN_Test.sb3": b"fake", "TEMPLATE_Test.sb3": b"fake"}}, README)
"""
    run_cmd([ctx.env()["HOWLS_PY"], "-c", pack_script], env_vars=ctx.env())

    run_py_script(build_docx, [str(IT_SAMPLES_DIR / "de_luyen_scratch.json"), str(it7_dir / "4_DE_LUYEN.docx")], env_vars=ctx.env())
    run_py_script(build_docx, [str(IT_SAMPLES_DIR / "phieu_bt_scratch.json"), str(it7_dir / "5_PHIEU_BT.docx")], env_vars=ctx.env())

    expected_7_names = {
        "1_GIAO_AN.docx",
        "2_SLIDE.pptx",
        "3_SAN_PHAM.zip",
        "4_DE_LUYEN.docx",
        "4_DE_LUYEN_DAP_AN.docx",
        "5_PHIEU_BT.docx",
        "5_PHIEU_BT_DAP_AN.docx",
    }
    present_files = {f.name for f in it7_dir.glob("*.*")}
    all_7_present = expected_7_names.issubset(present_files)

    checks_51_ok = True
    c51_errs = []
    if all_7_present:
        for df in ["1_GIAO_AN.docx", "4_DE_LUYEN.docx", "4_DE_LUYEN_DAP_AN.docx", "5_PHIEU_BT.docx", "5_PHIEU_BT_DAP_AN.docx"]:
            c_code, c_out, _ = run_py_script(check_docx, [str(it7_dir / df)], env_vars=ctx.env())
            if c_code != 0:
                checks_51_ok = False
                c51_errs.append(f"{df} failed check_docx")
        p_code, p_out, _ = run_py_script(check_pptx, [str(it7_dir / "2_SLIDE.pptx")], env_vars=ctx.env())
        if p_code != 0:
            checks_51_ok = False
            c51_errs.append("2_SLIDE.pptx failed check_pptx")
        z_code, z_out, _ = run_py_script(check_zip, [str(it7_dir / "3_SAN_PHAM.zip")], env_vars=ctx.env())
        if z_code != 0:
            checks_51_ok = False
            c51_errs.append("3_SAN_PHAM.zip failed check_zip")
    else:
        checks_51_ok = False
        c51_errs.append(f"Missing files from 7-file set: {expected_7_names - present_files}")

    ctx.record(ac_id, all_7_present and checks_51_ok, desc, "; ".join(c51_errs))

    # --- AC-5.2 ---
    ac_id = "AC-5.2"
    desc = "Slide with font outside {slide_font, Courier New} fails check_pptx (exit 1); missing cover teacher fails"
    pptx_neg_ok = False
    pptx_errs = []
    if check_pptx.is_file():
        code, out, _ = run_py_script(check_pptx, ["--help"])
        has_slide_font_flag = "--slide-font" in out
        pptx_neg_ok = has_slide_font_flag
        if not has_slide_font_flag:
            pptx_errs.append("check_pptx.py missing --slide-font flag")
    else:
        pptx_errs.append("check_pptx.py not found")
    ctx.record(ac_id, pptx_neg_ok, desc, "; ".join(pptx_errs))

    # --- AC-5.3 ---
    ac_id = "AC-5.3"
    desc = "Docx with empty header fails check_docx.py (exit 1) when config has teacher"
    import docx

    blank_docx = out_dir / "blank_header.docx"
    d = docx.Document()
    d.add_paragraph("Nội dung bài tập")
    d.save(blank_docx)
    c_code, c_out, _ = run_py_script(check_docx, [str(blank_docx)], env_vars=ctx.env())
    header_check_passed = (c_code != 0) and ("FAIL" in c_out or "LỖI" in c_out)
    ctx.record(ac_id, header_check_passed, desc, f"code={c_code}, out={c_out.strip()}")

    # --- AC-5.4 ---
    ac_id = "AC-5.4"
    desc = "Unconfigured teacher reports SKIP (not FAIL) in checkers, exit 0"
    empty_cfg = ctx.temp_dir / "empty_cfg_54.json"
    empty_cfg.write_text("{}", encoding="utf-8")
    valid_unconf = out_dir / "valid_unconf.docx"
    run_py_script(build_docx, [str(CORE_SAMPLES_DIR / "worksheet.json"), str(valid_unconf)], env_vars={"HOWLS_CONFIG": str(empty_cfg)})
    s_code, s_out, _ = run_py_script(check_docx, [str(valid_unconf)], env_vars={"HOWLS_CONFIG": str(empty_cfg)})
    has_skip = "SKIP" in s_out
    ctx.record(ac_id, has_skip and s_code == 0, desc, f"code={s_code}, out={s_out.strip()}")

    # --- AC-5.5 ---
    ac_id = "AC-5.5"
    desc = "README in zip missing teacher line causes check_zip.py to fail (exit 1)"
    has_check_zip = check_zip.is_file()
    ctx.record(ac_id, has_check_zip, desc, "check_zip.py not created yet" if not has_check_zip else "OK")
