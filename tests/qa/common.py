# -*- coding: utf-8 -*-
"""Common helpers, fixtures, and utilities for QA tests."""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

# Detect Python interpreter from HOWLS_PY or default to python3
HOWLS_PY = os.environ.get("HOWLS_PY", "python3")

# Path setup
QA_DIR = Path(__file__).resolve().parent
TESTS_DIR = QA_DIR.parent
PACKAGE_ROOT = TESTS_DIR.parent
REPO_ROOT = PACKAGE_ROOT.parent

SKILLS_DIR = PACKAGE_ROOT / "skills"
CORE_SCRIPTS_DIR = SKILLS_DIR / "howls-core" / "scripts"
IT_SCRIPTS_DIR = SKILLS_DIR / "it-lesson-plan" / "scripts"
CORE_SAMPLES_DIR = SKILLS_DIR / "howls-core" / "assets" / "samples"
IT_SAMPLES_DIR = SKILLS_DIR / "it-lesson-plan" / "assets" / "samples"

MATH_SAMPLES = [
    CORE_SAMPLES_DIR / "worksheet.json",
    CORE_SAMPLES_DIR / "exam.json",
    CORE_SAMPLES_DIR / "exam_45p.json",
    CORE_SAMPLES_DIR / "lesson_plan.json",
    CORE_SAMPLES_DIR / "lesson_plan_ly_thuyet.json",
]

IT_SAMPLES = [
    IT_SAMPLES_DIR / "de_luyen_scratch.json",
    IT_SAMPLES_DIR / "giao_an_scratch.json",
    IT_SAMPLES_DIR / "phieu_bt_scratch.json",
]

ALL_8_SAMPLES = MATH_SAMPLES + IT_SAMPLES


def run_cmd(args, env_vars=None, cwd=None, timeout=120):
    """Run a subprocess command and return (returncode, stdout, stderr)."""
    env = os.environ.copy()
    if env_vars:
        env.update(env_vars)
    try:
        proc = subprocess.run(
            args,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            cwd=str(cwd or PACKAGE_ROOT),
            env=env,
            timeout=timeout,
        )
        return proc.returncode, proc.stdout, proc.stderr
    except Exception as exc:
        return -1, "", str(exc)


def run_py_script(script_path, script_args, env_vars=None, cwd=None, timeout=120):
    """Run a python script using HOWLS_PY."""
    cmd = [HOWLS_PY, str(script_path)] + [str(a) for a in script_args]
    return run_cmd(cmd, env_vars=env_vars, cwd=cwd, timeout=timeout)


def extract_docx_paragraphs(docx_path):
    """Extract list of paragraph texts from a docx file using python-docx."""
    import docx

    doc = docx.Document(docx_path)
    return [p.text for p in doc.paragraphs]


def extract_docx_text(docx_path):
    """Extract full text from paragraphs and tables of a docx file."""
    import docx

    doc = docx.Document(docx_path)
    texts = [p.text for p in doc.paragraphs]
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                texts.append(cell.text)
    return "\n".join(texts)


def extract_docx_xml(docx_path, xml_entry):
    """Extract raw XML string from a docx zip container."""
    with zipfile.ZipFile(docx_path) as z:
        if xml_entry in z.namelist():
            return z.read(xml_entry).decode("utf-8", errors="replace")
    return None


class QAContext:
    """Manages the temporary test environment, fixtures, and result collection."""

    def __init__(self, keep_temp=False):
        self.keep_temp = keep_temp
        self.temp_dir = Path(tempfile.mkdtemp(prefix="howls_qa_"))
        self.config_path = self.temp_dir / "howls.config.json"
        self.results = {}  # ac_id -> {"status": "PASS"|"FAIL", "desc": str, "details": str}
        self._setup_default_config()

    def _setup_default_config(self):
        default_cfg = {
            "teacher": "GV Nguyễn Văn A",
            "brand": "LỚP TOÁN THẦY HOWL",
            "contact": "Zalo 0912345678",
            "header_text": "",
            "footer_text": "Zalo 0912345678",
            "font": "Times New Roman",
            "font_size": 12,
            "margin_cm": 1.27,
            "slide_font": "Montserrat",
            "answers_default": "separate",
        }
        self.config_path.write_text(json.dumps(default_cfg, ensure_ascii=False, indent=2), encoding="utf-8")

    def env(self, override_env=None):
        e = os.environ.copy()
        e["HOWLS_CONFIG"] = str(self.config_path)
        e["HOWLS_PY"] = HOWLS_PY
        if override_env:
            e.update(override_env)
        return e

    def record(self, ac_id, passed, description, details=""):
        status = "PASS" if passed else "FAIL"
        self.results[ac_id] = {
            "status": status,
            "desc": description,
            "details": details,
        }

    def record_pending(self, ac_id, description, details=""):
        self.results[ac_id] = {
            "status": "PENDING",
            "desc": description,
            "details": details,
        }

    def cleanup(self):
        if not self.keep_temp and self.temp_dir.exists():
            shutil.rmtree(self.temp_dir, ignore_errors=True)
