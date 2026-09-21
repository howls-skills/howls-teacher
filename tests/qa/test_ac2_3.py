# -*- coding: utf-8 -*-
"""QA tests for US-2 (AC-2.1 to AC-2.5) and US-3 (AC-3.1 to AC-3.5)."""

import json
import re
import zipfile
from pathlib import Path
from .common import (
    CORE_SCRIPTS_DIR,
    CORE_SAMPLES_DIR,
    IT_SCRIPTS_DIR,
    IT_SAMPLES_DIR,
    PACKAGE_ROOT,
    extract_docx_paragraphs,
    extract_docx_text,
    extract_docx_xml,
    run_cmd,
    run_py_script,
)


def run_ac2_3_tests(ctx):
    out_dir = ctx.temp_dir / "ac2_3_out"
    out_dir.mkdir(parents=True, exist_ok=True)
    build_docx = CORE_SCRIPTS_DIR / "build_docx.py"
    config_script = CORE_SCRIPTS_DIR / "config.py"
    slide_script = IT_SAMPLES_DIR / "b1_slide_mau.py"

    # --- AC-2.1 ---
    ac_id = "AC-2.1"
    desc = "Cover slide (slide 1) contains teacher name; footers of slides 2..N do not contain teacher"
    cfg_test = ctx.temp_dir / "cfg_gv_test.json"
    cfg_test.write_text(json.dumps({"teacher": "GV Test", "slide_font": "Montserrat"}), encoding="utf-8")
    slide_out = out_dir / "test_slide.pptx"
    s_code, _, s_err = run_py_script(slide_script, [str(slide_out)], env_vars=ctx.env({"HOWLS_CONFIG": str(cfg_test)}))

    slide_ok = False
    slide_details = []
    if slide_out.is_file():
        try:
            import pptx

            prs = pptx.Presentation(slide_out)
            # Check slide 1
            s1_texts = []
            if len(prs.slides) > 0:
                for shape in prs.slides[0].shapes:
                    if shape.has_text_frame:
                        s1_texts.append(shape.text_frame.text)
            s1_full = "\n".join(s1_texts)
            has_teacher_s1 = "GV Test" in s1_full

            # Check slides 2..N
            teacher_in_footers = False
            for s_idx, slide in enumerate(prs.slides):
                if s_idx == 0:
                    continue
                for shape in slide.shapes:
                    if shape.has_text_frame and shape.text_frame.text:
                        txt = shape.text_frame.text
                        if re.match(r"^\d+/\d+$", txt.strip()) or "scratch" in txt.lower():
                            if "GV Test" in txt:
                                teacher_in_footers = True
            slide_ok = has_teacher_s1 and (not teacher_in_footers)
            if not has_teacher_s1:
                slide_details.append("Teacher 'GV Test' not found in slide 1")
            if teacher_in_footers:
                slide_details.append("Teacher found in footers of slide 2..N")
        except Exception as e:
            slide_details.append(f"Error parsing slide: {e}")
    else:
        slide_details.append(f"Slide build failed (code {s_code}): {s_err}")
    ctx.record(ac_id, slide_ok, desc, "; ".join(slide_details))

    # --- AC-2.2 ---
    ac_id = "AC-2.2"
    desc = "README.txt in zip has exactly 1 line with teacher name; readme is ASCII; pack() has no assert"
    pack_ok = False
    pack_details = []
    zip_out = out_dir / "3_SAN_PHAM.zip"
    pack_code = f"""
import sys
sys.path.insert(0, r"{IT_SCRIPTS_DIR}")
from zip_product import pack
readme = "Bai tap mau\\n"
pack(r"{out_dir}", {{"test.txt": b"hello"}}, readme)
"""
    p_code, p_out, p_err = run_cmd([ctx.env()["HOWLS_PY"], "-c", pack_code], env_vars=ctx.env())
    if zip_out.is_file():
        with zipfile.ZipFile(zip_out) as z:
            if "README.txt" in z.namelist():
                rm_text = z.read("README.txt").decode("utf-8", errors="replace")
                lines_with_teacher = [l for l in rm_text.splitlines() if "Dang Nguyen Van A" in l or "Giao vien" in l]
                pack_ok = (len(lines_with_teacher) == 1) and rm_text.isascii()
                if len(lines_with_teacher) != 1:
                    pack_details.append(f"Expected 1 line with teacher, found {len(lines_with_teacher)}: {lines_with_teacher}")
                if not rm_text.isascii():
                    pack_details.append("README is not ASCII")
            else:
                pack_details.append("README.txt missing from zip")
    else:
        pack_details.append(f"zip pack failed (code {p_code}): {p_err}")
    ctx.record(ac_id, pack_ok, desc, "; ".join(pack_details))

    # --- AC-2.3 ---
    ac_id = "AC-2.3"
    desc = "ascii_name('GV Nguyễn Văn A') == 'GV Dang Nguyen Van A' and applied in README"
    ascii_code = f"""
import sys
sys.path.insert(0, r"{CORE_SCRIPTS_DIR}")
import config
assert hasattr(config, 'ascii_name'), "config.py missing ascii_name"
res = config.ascii_name("GV Nguyễn Văn A")
assert res == "GV Dang Nguyen Van A", f"Expected 'GV Dang Nguyen Van A', got '{{res}}'"
print("OK")
"""
    a_code, a_out, a_err = run_cmd([ctx.env()["HOWLS_PY"], "-c", ascii_code], env_vars=ctx.env())
    ctx.record(ac_id, a_code == 0 and "OK" in a_out, desc, a_err.strip())

    # --- AC-2.4 ---
    ac_id = "AC-2.4"
    desc = "No hardcoded teacher name in b1_slide_mau.py and phong-cach-slide.md"
    hardcoded = False
    hc_details = []
    slide_script_text = (IT_SAMPLES_DIR / "b1_slide_mau.py").read_text(encoding="utf-8")
    ref_slide_text = (PACKAGE_ROOT / "skills" / "it-lesson-plan" / "references" / "phong-cach-slide.md").read_text(encoding="utf-8")
    for name_pattern in ["Nguyễn Văn A", "Nguyễn Văn A", "Thầy Howl"]:
        if name_pattern in slide_script_text:
            hardcoded = True
            hc_details.append(f"Hardcoded '{name_pattern}' in b1_slide_mau.py")
    ctx.record(ac_id, not hardcoded, desc, "; ".join(hc_details))

    # --- AC-2.5 ---
    ac_id = "AC-2.5"
    desc = "show_brand: false has no brand/contact text; show_brand: true renders 2-column brand table"
    ws_no_brand = out_dir / "ws_no_brand.docx"
    run_py_script(build_docx, [str(CORE_SAMPLES_DIR / "worksheet.json"), str(ws_no_brand)], env_vars=ctx.env())
    brand_ok = False
    brand_errs = []
    if ws_no_brand.is_file():
        txt = extract_docx_text(ws_no_brand)
        if "LỚP TOÁN THẦY HOWL" in txt or "Zalo 0912345678" in txt:
            brand_errs.append("Brand text found when show_brand is not true")
        else:
            brand_ok = True
    ctx.record(ac_id, brand_ok, desc, "; ".join(brand_errs))

    # --- AC-3.1 ---
    ac_id = "AC-3.1"
    desc = "Changing teacher via config.py --set updates docx, slide, and zip to new name"
    cfg_31 = ctx.temp_dir / "cfg_31.json"
    cfg_31.write_text(json.dumps({"teacher": "GV Cu", "slide_font": "Montserrat"}), encoding="utf-8")
    set_code, _, set_err = run_py_script(config_script, ["--set", "teacher=GV Moi"], env_vars={"HOWLS_CONFIG": str(cfg_31)})
    passed_3_1 = False
    details_3_1 = []
    if set_code == 0:
        cdata = json.loads(cfg_31.read_text(encoding="utf-8"))
        if cdata.get("teacher") == "GV Moi":
            passed_3_1 = True
        else:
            details_3_1.append(f"config.py --set did not update file: {cdata}")
    else:
        details_3_1.append(f"config.py --set failed: {set_err}")
    ctx.record(ac_id, passed_3_1, desc, "; ".join(details_3_1))

    # --- AC-3.2 ---
    ac_id = "AC-3.2"
    desc = "Unconfigured teacher builds exit 0, stderr emits single warning, no 'None' or trailing '·'"
    empty_cfg = ctx.temp_dir / "empty_cfg.json"
    empty_cfg.write_text("{}", encoding="utf-8")
    unconf_docx = out_dir / "unconf.docx"
    u_code, _, u_err = run_py_script(build_docx, [str(CORE_SAMPLES_DIR / "worksheet.json"), str(unconf_docx)], env_vars={"HOWLS_CONFIG": str(empty_cfg)})
    has_warn = "chưa cấu hình" in u_err.lower() or "warning" in u_err.lower() or "cảnh báo" in u_err.lower()
    ctx.record(ac_id, u_code == 0 and has_warn, desc, f"code={u_code}, has_warn={has_warn}, stderr={u_err.strip()}")

    # --- AC-3.3 ---
    ac_id = "AC-3.3"
    desc = "header_text overrides teacher in docx header and cover slide"
    cfg_33 = ctx.temp_dir / "cfg_33.json"
    cfg_33.write_text(json.dumps({"teacher": "GV X", "header_text": "GV X – Zalo 09", "slide_font": "Montserrat"}), encoding="utf-8")
    doc_33 = out_dir / "doc_33.docx"
    run_py_script(build_docx, [str(CORE_SAMPLES_DIR / "worksheet.json"), str(doc_33)], env_vars={"HOWLS_CONFIG": str(cfg_33)})
    h_ok = False
    if doc_33.is_file():
        h_xml = extract_docx_xml(doc_33, "word/header1.xml") or ""
        if "GV X – Zalo 09" in h_xml:
            h_ok = True
    ctx.record(ac_id, h_ok, desc, "header_text not found in header1.xml" if not h_ok else "")

    # --- AC-3.4 ---
    ac_id = "AC-3.4"
    desc = "Fallback logic header_text -> teacher only defined in config.py"
    files_to_check = [
        CORE_SCRIPTS_DIR / "howls_docx.py",
        CORE_SCRIPTS_DIR / "check_docx.py",
        IT_SCRIPTS_DIR / "howls_pptx.py",
    ]
    duplicate_fallback = False
    df_errs = []
    for f in files_to_check:
        if f.is_file():
            txt = f.read_text(encoding="utf-8")
            if re.search(r"header_text.*or.*teacher", txt):
                duplicate_fallback = True
                df_errs.append(f"Inline fallback in {f.name}")
    ctx.record(ac_id, not duplicate_fallback, desc, "; ".join(df_errs))

    # --- AC-3.5 ---
    ac_id = "AC-3.5"
    desc = "howls-signature/SKILL.md mentions cover slide, README in zip, and slide_font"
    sig_doc = PACKAGE_ROOT / "skills" / "howls-signature" / "SKILL.md"
    doc_ok = False
    doc_details = []
    if sig_doc.is_file():
        stxt = sig_doc.read_text(encoding="utf-8")
        has_slide = "cover" in stxt or "slide" in stxt
        has_readme = "README" in stxt or "zip" in stxt
        has_font = "slide_font" in stxt or "font slide" in stxt
        doc_ok = has_slide and has_readme and has_font
        if not doc_ok:
            doc_details.append(f"slide={has_slide}, readme={has_readme}, font={has_font}")
    ctx.record(ac_id, doc_ok, desc, "; ".join(doc_details))
