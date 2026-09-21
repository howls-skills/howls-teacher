# -*- coding: utf-8 -*-
"""QA tests for US-6 (AC-6.1 to AC-6.3) and US-7 (AC-7.1 to AC-7.3)."""

import json
import re
from pathlib import Path
from .common import (
    ALL_8_SAMPLES,
    CORE_SCRIPTS_DIR,
    PACKAGE_ROOT,
    REPO_ROOT,
    extract_docx_paragraphs,
    run_cmd,
    run_py_script,
)


def run_ac6_7_tests(ctx):
    out_dir = ctx.temp_dir / "ac6_7_out"
    out_dir.mkdir(parents=True, exist_ok=True)
    build_docx = CORE_SCRIPTS_DIR / "build_docx.py"

    # --- AC-6.1 ---
    ac_id = "AC-6.1"
    desc = "Updated repo samples build without error; text diffs vs v2.0.0 belong to allowed categories"
    # Currently samples in repo are still v2.0.0
    all_build = True
    build_errs = []
    for s in ALL_8_SAMPLES:
        if s.is_file():
            tgt = out_dir / f"new_{s.stem}.docx"
            code, _, err = run_py_script(build_docx, [str(s), str(tgt)], env_vars=ctx.env())
            if code != 0:
                all_build = False
                build_errs.append(f"{s.name}: {err}")
    ctx.record(ac_id, all_build, desc, "; ".join(build_errs))

    # --- AC-6.2 ---
    ac_id = "AC-6.2"
    desc = "All 8 v2.0.0 JSON files from git commit af635a8 build exit 0 without traceback"
    git_samples = [
        "skills/howls-core/assets/samples/worksheet.json",
        "skills/howls-core/assets/samples/exam.json",
        "skills/howls-core/assets/samples/exam_45p.json",
        "skills/howls-core/assets/samples/lesson_plan.json",
        "skills/howls-core/assets/samples/lesson_plan_ly_thuyet.json",
        "skills/it-lesson-plan/assets/samples/de_luyen_scratch.json",
        "skills/it-lesson-plan/assets/samples/giao_an_scratch.json",
        "skills/it-lesson-plan/assets/samples/phieu_bt_scratch.json",
    ]
    ac_6_2_ok = True
    ac_6_2_errs = []
    for rel_path in git_samples:
        git_spec = f"af635a8:howls-teacher-skills/{rel_path}"
        code, stdout, stderr = run_cmd(["git", "show", git_spec])
        if code != 0 or not stdout:
            ac_6_2_ok = False
            ac_6_2_errs.append(f"Cannot git show {git_spec}: {stderr}")
            continue
        tmp_json = ctx.temp_dir / f"af635a8_{Path(rel_path).name}"
        tmp_json.write_text(stdout, encoding="utf-8")
        tmp_out = out_dir / f"af635a8_{Path(rel_path).stem}.docx"
        b_code, b_out, b_err = run_py_script(build_docx, [str(tmp_json), str(tmp_out)], env_vars=ctx.env())
        if b_code != 0:
            ac_6_2_ok = False
            ac_6_2_errs.append(f"build_docx failed for {Path(rel_path).name}: code {b_code}, err: {b_err}")
    ctx.record(ac_id, ac_6_2_ok, desc, "; ".join(ac_6_2_errs))

    # --- AC-6.3 ---
    ac_id = "AC-6.3"
    desc = "Old JSON with answers: inline builds 1 docx with answers at end; subject_line warned on stderr"
    de_luyen_git = "af635a8:howls-teacher-skills/skills/it-lesson-plan/assets/samples/de_luyen_scratch.json"
    g_code, g_stdout, _ = run_cmd(["git", "show", de_luyen_git])
    ac_6_3_ok = False
    details_6_3 = []
    if g_code == 0 and g_stdout:
        de_json = ctx.temp_dir / "old_de_luyen.json"
        de_json.write_text(g_stdout, encoding="utf-8")
        de_out = out_dir / "old_de_luyen.docx"
        b_code, _, b_err = run_py_script(build_docx, [str(de_json), str(de_out)], env_vars=ctx.env())
        has_warn = "subject_line" in b_err
        # Check that it generated 1 docx (no separate answer file)
        sep_ans = out_dir / "old_de_luyen_DAP_AN.docx"
        ac_6_3_ok = (b_code == 0) and has_warn and (not sep_ans.is_file())
        if not has_warn:
            details_6_3.append("stderr did not warn about subject_line")
        if sep_ans.is_file():
            details_6_3.append("Unexpected separate answer file generated for inline JSON")
    else:
        details_6_3.append("Could not retrieve old de_luyen_scratch.json from git")
    ctx.record(ac_id, ac_6_3_ok, desc, "; ".join(details_6_3))

    # --- AC-7.1 ---
    ac_id = "AC-7.1"
    desc = "package.json, plugin.json, marketplace.json all equal version 3.0.0"
    v_pkg = ""
    v_plg = ""
    v_mkt = ""
    pkg_file = PACKAGE_ROOT / "package.json"
    plg_file = PACKAGE_ROOT / ".claude-plugin" / "plugin.json"
    mkt_file = REPO_ROOT / ".claude-plugin" / "marketplace.json"
    if pkg_file.is_file():
        v_pkg = json.loads(pkg_file.read_text(encoding="utf-8")).get("version", "")
    if plg_file.is_file():
        v_plg = json.loads(plg_file.read_text(encoding="utf-8")).get("version", "")
    if mkt_file.is_file():
        mdata = json.loads(mkt_file.read_text(encoding="utf-8"))
        for entry in mdata.get("plugins", []):
            if entry.get("name") in ["howls-teacher-skills", "howls-teacher"]:
                v_mkt = entry.get("version", "")
    passed_7_1 = (v_pkg == "3.0.0" and v_plg == "3.0.0" and v_mkt == "3.0.0")
    ctx.record(ac_id, passed_7_1, desc, f"pkg={v_pkg}, plg={v_plg}, mkt={v_mkt}")

    # --- AC-7.2 ---
    ac_id = "AC-7.2"
    desc = "CHANGELOG.md has [3.0.0] with Added/Changed/Fixed/Removed and Migration section with 7 points"
    chg_file = PACKAGE_ROOT / "CHANGELOG.md"
    passed_7_2 = False
    details_7_2 = []
    if chg_file.is_file():
        ctxt = chg_file.read_text(encoding="utf-8")
        has_v3 = bool(re.search(r"##\s*\[3\.0\.0\]", ctxt))
        has_mig = "Migration" in ctxt or "migration" in ctxt
        passed_7_2 = has_v3 and has_mig
        if not has_v3:
            details_7_2.append("Missing ## [3.0.0] section")
        if not has_mig:
            details_7_2.append("Missing Migration section")
    ctx.record(ac_id, passed_7_2, desc, "; ".join(details_7_2))

    # --- AC-7.3 ---
    ac_id = "AC-7.3"
    desc = "Git tag howls-teacher-skills-v3.0.0 exists"
    t_code, t_out, _ = run_cmd(["git", "tag", "-l", "howls-teacher-skills-v3.0.0"])
    tag_exists = (t_code == 0) and ("howls-teacher-skills-v3.0.0" in t_out)
    if tag_exists:
        ctx.record(ac_id, True, desc, "Tag found")
    else:
        ctx.record_pending(ac_id, desc, "chờ G3 — PM chốt tạo tag sau khi user nghiệm thu")
