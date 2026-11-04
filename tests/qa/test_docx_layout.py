# -*- coding: utf-8 -*-
"""Watermark, cỡ chữ mặc định, heading theo cỡ thân bài, ý nhỏ xếp cột, dòng họ tên."""

import sys
from .common import CORE_SCRIPTS_DIR

sys.path.insert(0, str(CORE_SCRIPTS_DIR))
import howls_docx as H  # noqa: E402

SHORT = [f"{c}) 12 + 35" for c in "abcdef"]


def _header_xml(doc):
    return doc.sections[0].header._element.xml


def test_co_watermark_thi_header_co_wordart_va_escape():
    x = _header_xml(H.base_doc({"watermark": 'A & "B"'}))
    assert "v:textpath" in x and 'string="A &amp; &quot;B&quot;"' in x


def test_khong_watermark_thi_khong_co_shape():
    assert "v:shape" not in _header_xml(H.base_doc({"teacher": "GV X"}))


def test_no_header_van_co_watermark():
    assert "v:textpath" in _header_xml(H.base_doc({"watermark": "X"}, header=False))


def test_co_chu_mac_dinh_14():
    assert H.base_doc({}).styles["Normal"].font.size.pt == 14


def test_heading_lon_hon_than_bai_va_giu_co_cu_o_12():
    doc = H.base_doc({})
    assert H.heading(doc, "x", 2).runs[0].font.size.pt > 14
    doc = H.base_doc({"font_size": 12})
    assert [H.heading(doc, "x", n).runs[0].font.size.pt for n in (1, 2, 3)] == [15, 13, 12.5]


def _grid(parts):
    doc = H.base_doc({})
    H.problem(doc, "Bài 1.", "Tính:", parts)
    return doc.tables


def test_sau_y_ngan_ra_3_cot_doc_theo_hang():
    t = _grid(SHORT)[0]
    assert len(t.columns) == 3 and len(t.rows) == 2
    assert [c.text for r in t.rows for c in r.cells] == SHORT


def test_bon_y_ngan_ra_2_cot():
    assert len(_grid(SHORT[:4])[0].columns) == 2


def test_y_dai_hoac_hai_y_khong_ra_bang():
    assert not _grid(["a) " + "x" * 40] * 3)
    assert not _grid(SHORT[:2])


def test_nguong_cot_co_theo_co_chu():
    mid = ["a) " + "x" * 19] * 3          # 22 ký tự: 3 cột ở cỡ 12, 2 cột ở cỡ 14
    H.base_doc({"font_size": 12}); assert H._parts_cols(mid) == 3
    H.base_doc({"font_size": 14}); assert H._parts_cols(mid) == 2


def test_dong_ho_ten_in_truong_khong_in_lop():
    for score in (False, True):
        doc = H.base_doc({})
        txt = H.student_line(doc, with_score=score).text
        assert "Trường:" in txt and "Lớp" not in txt and ("Điểm:" in txt) == score
