# -*- coding: utf-8 -*-
"""Hệ phương trình ⎧/⎨/⎩ nhiều dòng => ngoặc nhọn OMML (m:d + m:eqArr)."""

import sys
from .common import CORE_SCRIPTS_DIR

sys.path.insert(0, str(CORE_SCRIPTS_DIR))
import howls_docx as H  # noqa: E402
from docx import Document  # noqa: E402


def _xml(text):
    doc = Document()
    p = doc.add_paragraph()
    H.rich(p, text)
    return p._p.xml


def test_he_hai_hang_co_tien_to_va_phan_so():
    x = _xml("a) ⎧ {1/x} − y = 1\n     ⎩ 3x + y = 5\nTìm x.")
    assert x.count("<m:eqArr>") == 1 and x.count("<m:f>") == 1
    assert "⎧" not in x and "⎩" not in x
    assert "a) " in x and "Tìm x." in x


def test_he_ba_hang_va_phan_sau_tab():
    x = _xml("\t⎧ x + y = 1\n\t⎨ y + z = 2\n\t⎩ z + x = 3\t\t(*)")
    assert x.count("<m:e>") == 1 + 3 and "(*)" in x


def test_solution_lines_gop_he_tach_dong():
    doc = Document()
    H.solution_lines(doc, ["Ta có hệ:", "  ⎧ x + y = 3", "  ⎩ y − x = 1.", "", "Đáp số: (1; 2)"])
    assert sum("m:eqArr" in p._p.xml for p in doc.paragraphs) == 1
    assert len(doc.paragraphs) == 4


def test_text_width_tinh_theo_hang_dai_nhat():
    assert H.text_width("⎧ x + y = 1\n⎩ 2x = 4") == len("x + y = 1")


def test_can_va_phan_so_long_nhau():
    x = _xml("Tính √{2x + 1} + ∛{−8} + {√{3}/2} + √{{1/2}}, 3/4 và \\{1/2\\}.")
    assert x.count("<m:rad>") == 4 and x.count("<m:f>") == 2
    assert x.count("<m:degHide") == 3 and "3/4" in x and "{1/2}" in x


def test_text_width_can():
    assert H.text_width("√{12}") == 3 and H.text_width("{√{3}/2}") == 2


def test_heading_co_can():
    doc = Document()
    x = H.heading(doc, "Dạng 4. Rút gọn √{A²} = |A|", level=2)._p.xml
    assert "<m:rad>" in x and "√{" not in x
