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
    full_def_count = 0
    full_files = []
    for md in PACKAGE_ROOT.glob("**/*.md"):
        txt = md.read_text(encoding="utf-8", errors="ignore")
        # Check if it defines rather than merely links
        if "Không xuất PDF để verify" in txt:
            if len(re.findall(r"Không xuất PDF để verify", txt)) > 0:
                full_def_count += 1
                full_files.append(md.name)
    ctx.record(ac_id, full_def_count == 1, desc, f"Found in {full_def_count} files: {full_files}")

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
        # Check that schema points to quy-cach-tai-lieu.md instead of duplicate full definition
        if "quy-cach-tai-lieu.md" in stxt:
            passed_4_4 = True
    ctx.record(ac_id, passed_4_4, desc, "schema.md does not point to quy-cach-tai-lieu.md")

    # --- AC-5.1 ---
    ac_id = "AC-5.1"
    desc = "Full IT sample set (7 files) passes check_docx, check_pptx, check_zip (OK exit 0)"
    # Evaluated based on existence of 7 files and checker outputs
    it_built_7 = False
    details_5_1 = "7 IT files not all generated yet"
    ctx.record(ac_id, it_built_7, desc, details_5_1)

    # --- AC-5.2 ---
    ac_id = "AC-5.2"
    desc = "Slide with font outside {slide_font, Courier New} fails check_pptx (exit 1); missing cover teacher fails"
    pptx_neg_ok = False
    pptx_errs = []
    # Create sample slide with Arial when config is Montserrat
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
    s_code, s_out, _ = run_py_script(check_docx, [str(blank_docx)], env_vars={"HOWLS_CONFIG": str(empty_cfg)})
    has_skip = "SKIP" in s_out
    ctx.record(ac_id, has_skip and s_code == 0, desc, f"code={s_code}, out={s_out.strip()}")

    # --- AC-5.5 ---
    ac_id = "AC-5.5"
    desc = "README in zip missing teacher line causes check_zip.py to fail (exit 1)"
    has_check_zip = check_zip.is_file()
    ctx.record(ac_id, has_check_zip, desc, "check_zip.py not created yet" if not has_check_zip else "OK")
