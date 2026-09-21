# -*- coding: utf-8 -*-
"""Machine visual inspection helper (Kiểm tra mắt máy)."""

import json
import re
import sys
import tempfile
import zipfile
from pathlib import Path

QA_DIR = Path(__file__).resolve().parent
TESTS_DIR = QA_DIR.parent
PACKAGE_ROOT = TESTS_DIR.parent

SKILLS_DIR = PACKAGE_ROOT / "skills"
CORE_SCRIPTS_DIR = SKILLS_DIR / "howls-core" / "scripts"
IT_SCRIPTS_DIR = SKILLS_DIR / "it-lesson-plan" / "scripts"
CORE_SAMPLES_DIR = SKILLS_DIR / "howls-core" / "assets" / "samples"
IT_SAMPLES_DIR = SKILLS_DIR / "it-lesson-plan" / "assets" / "samples"

sys.path.insert(0, str(CORE_SCRIPTS_DIR))
sys.path.insert(0, str(IT_SCRIPTS_DIR))

from common import HOWLS_PY, run_cmd, run_py_script, extract_docx_paragraphs, extract_docx_text


def fail(msg):
    """Dừng với lý do rõ ràng và exit code khác 0 (không để bước nào 'đạt giả')."""
    print(f"   => KHÔNG ĐẠT: {msg}")
    raise SystemExit(1)


def must_run(rc_out_err, what):
    """run_cmd/run_py_script trả tuple chứ không raise — lệnh hỏng mà bỏ qua là nguồn của đạt giả."""
    rc, out, err = rc_out_err
    if rc != 0:
        fail(f"{what} thoát mã {rc}\n{(err or out).strip()[:500]}")
    return out


def main():
    print("=== KIỂM TRA MẮT MÁY (MACHINE VISUAL INSPECTION) ===")
    tmp = Path(tempfile.mkdtemp(prefix="howls_visual_"))
    cfg_file = tmp / "howls.config.json"
    cfg_file.write_text(json.dumps({
        "teacher": "GV Nguyễn Văn A",
        "brand": "LỚP TOÁN THẦY HOWL",
        "contact": "Zalo 0912345678",
        "slide_font": "Montserrat"
    }), encoding="utf-8")
    env = {"HOWLS_CONFIG": str(cfg_file), "HOWLS_PY": HOWLS_PY}

    build_docx = CORE_SCRIPTS_DIR / "build_docx.py"
    slide_script = IT_SAMPLES_DIR / "b1_slide_mau.py"

    # 1. Tiêu đề giáo án hai môn
    print("\n1. Tiêu đề giáo án hai môn:")
    lp_math = tmp / "lp_math.docx"
    lp_it = tmp / "lp_it.docx"
    must_run(run_py_script(build_docx, [str(CORE_SAMPLES_DIR / "lesson_plan_ly_thuyet.json"), str(lp_math)], env_vars=env),
             "dựng giáo án Toán")
    must_run(run_py_script(build_docx, [str(IT_SAMPLES_DIR / "giao_an_scratch.json"), str(lp_it)], env_vars=env),
             "dựng giáo án Tin")

    p_math = [p.strip() for p in extract_docx_paragraphs(lp_math) if p.strip()]
    p_it = [p.strip() for p in extract_docx_paragraphs(lp_it) if p.strip()]
    print(f"   - Toán: '{p_math[0]}'")
    print(f"   - Tin : '{p_it[0]}'")
    assert p_math[0].startswith("GIÁO ÁN CHUYÊN ĐỀ – ")
    assert p_it[0].startswith("GIÁO ÁN CHUYÊN ĐỀ – ")
    assert not p_it[0].startswith("GIÁO ÁN CHUYÊN ĐỀ – GIÁO ÁN")
    print("   => ĐẠT: Cùng dạng 'GIÁO ÁN CHUYÊN ĐỀ – …' đúng 1 dòng, không lặp tiền tố.")

    # 2. Bộ Tin đủ 7 file
    print("\n2. Bộ Tin đủ 7 file:")
    bo7 = tmp / "bo7"
    bo7.mkdir()
    must_run(run_py_script(build_docx, [str(IT_SAMPLES_DIR / "giao_an_scratch.json"), str(bo7 / "1_GIAO_AN.docx")], env_vars=env),
             "dựng 1_GIAO_AN.docx")
    must_run(run_py_script(slide_script, [str(bo7 / "2_SLIDE.pptx")], env_vars=env), "dựng 2_SLIDE.pptx")
    pack_code = f"""
import sys; sys.path.insert(0, r"{IT_SCRIPTS_DIR}")
from zip_product import pack
pack(r"{bo7}", {{"test.sb3": b"data"}}, "README TEST\\n")
"""
    must_run(run_cmd([HOWLS_PY, "-c", pack_code], env_vars=env), "đóng 3_SAN_PHAM.zip")
    must_run(run_py_script(build_docx, [str(IT_SAMPLES_DIR / "de_luyen_scratch.json"), str(bo7 / "4_DE_LUYEN.docx")], env_vars=env),
             "dựng 4_DE_LUYEN.docx")
    must_run(run_py_script(build_docx, [str(IT_SAMPLES_DIR / "phieu_bt_scratch.json"), str(bo7 / "5_PHIEU_BT.docx")], env_vars=env),
             "dựng 5_PHIEU_BT.docx")
    files = sorted([f.name for f in bo7.iterdir()])
    for f in files:
        print(f"   + {f}")
    expected = [
        "1_GIAO_AN.docx", "2_SLIDE.pptx", "3_SAN_PHAM.zip",
        "4_DE_LUYEN.docx", "4_DE_LUYEN_DAP_AN.docx",
        "5_PHIEU_BT.docx", "5_PHIEU_BT_DAP_AN.docx"
    ]
    assert files == expected
    print(f"   => ĐẠT: Đúng 7 file: {len(files)}/7")

    # 3. Không có dòng "Môn:"
    print("\n3. Kiểm tra dòng 'Môn:':")
    exam_doc = tmp / "exam.docx"
    must_run(run_py_script(build_docx, [str(CORE_SAMPLES_DIR / "exam.json"), str(exam_doc)], env_vars=env),
             "dựng exam.json")
    # exam.json có exam_codes ["01","02"] ⇒ phải ra đúng hai file mã đề. Thiếu file là KHÔNG ĐẠT,
    # không được bỏ qua: bỏ qua thì bước này đạt mà chẳng kiểm gì.
    exam_docs = [tmp / "exam_DE_01.docx", tmp / "exam_DE_02.docx"]
    missing = [d.name for d in exam_docs if not d.is_file()]
    if missing:
        fail(f"không dựng ra {', '.join(missing)} — không có file thì không kiểm được dòng 'Môn:'")
    checked = []
    has_mon = False
    for d in exam_docs + [bo7 / "4_DE_LUYEN.docx"]:
        checked.append(d.name)
        for p in extract_docx_paragraphs(d)[:10]:
            if p.strip().startswith("Môn:") or "Tin học ·" in p:
                has_mon = True
    print(f"   - File đã soi: {', '.join(checked)}")
    print(f"   - Có dòng 'Môn:' hay 'Tin học ·': {has_mon}")
    if has_mon:
        fail("còn dòng môn ở đầu đề")
    print("   => ĐẠT: Không có dòng 'Môn:' ở đầu đề thi.")

    # 4. Slide font Montserrat + cover có tên GV
    print("\n4. Slide font Montserrat + cover có tên GV:")
    import pptx
    prs = pptx.Presentation(bo7 / "2_SLIDE.pptx")
    s1_text = "\n".join(sp.text_frame.text for sp in prs.slides[0].shapes if sp.has_text_frame)
    has_teacher_cover = "GV Nguyễn Văn A" in s1_text
    fonts = set()
    for s in prs.slides:
        for sp in s.shapes:
            if sp.has_text_frame:
                for p in sp.text_frame.paragraphs:
                    for r in p.runs:
                        if r.font.name:
                            fonts.add(r.font.name)
    print(f"   - Tên GV ở cover (slide 1): {has_teacher_cover}")
    print(f"   - Danh sách font trong slide: {fonts}")
    assert has_teacher_cover
    # set() rỗng là subset của mọi tập ⇒ phải đòi có font thật, nếu không bước này đạt mà không kiểm gì
    if not fonts:
        fail("không run nào trong slide đặt font tường minh — không kết luận được font slide")
    if "Montserrat" not in fonts:
        fail(f"slide không dùng Montserrat (thấy: {sorted(fonts)})")
    if not fonts.issubset({"Montserrat", "Courier New"}):
        fail(f"slide có font lạ: {sorted(fonts - {'Montserrat', 'Courier New'})}")
    print("   => ĐẠT: Cover có tên GV, font slide chuẩn Montserrat (+ Courier New).")

    # 5. README zip có "Giao vien: …" ASCII
    print("\n5. README zip có 'Giao vien: …' ASCII:")
    with zipfile.ZipFile(bo7 / "3_SAN_PHAM.zip") as z:
        rm = z.read("README.txt").decode("ascii")
        first_line = rm.splitlines()[0] if rm.splitlines() else ""
        print(f"   - Dòng đầu README: '{first_line}'")
        assert first_line == "Giao vien: GV Dang Nguyen Van A"
        assert rm.isascii()
    print("   => ĐẠT: README có 'Giao vien: GV Dang Nguyen Van A' và là ASCII chuẩn.")

    # 6. Đổi teacher => cả 3 định dạng đổi
    print("\n6. Đổi teacher => cả 3 định dạng đổi:")
    cfg_file.write_text(json.dumps({
        "teacher": "GV Nguyễn Văn A",
        "slide_font": "Montserrat"
    }), encoding="utf-8")
    must_run(run_py_script(build_docx, [str(CORE_SAMPLES_DIR / "worksheet.json"), str(tmp / "new_ws.docx")], env_vars=env),
             "dựng lại phiếu sau khi đổi teacher")
    must_run(run_py_script(slide_script, [str(tmp / "new_slide.pptx")], env_vars=env),
             "dựng lại slide sau khi đổi teacher")
    must_run(run_cmd([HOWLS_PY, "-c", f"""
import sys; sys.path.insert(0, r"{IT_SCRIPTS_DIR}")
from zip_product import pack
pack(r"{tmp}", {{"t.txt": b"1"}}, "README\\n", name="new.zip")
"""], env_vars=env), "đóng lại zip sau khi đổi teacher")

    with zipfile.ZipFile(tmp / "new_ws.docx") as z:
        h_xml = z.read("word/header1.xml").decode("utf-8", errors="ignore")
        doc_has_new = "GV Nguyễn Văn A" in h_xml

    prs_new = pptx.Presentation(tmp / "new_slide.pptx")
    s_new_text = "\n".join(sp.text_frame.text for sp in prs_new.slides[0].shapes if sp.has_text_frame)
    slide_has_new = "GV Nguyễn Văn A" in s_new_text

    with zipfile.ZipFile(tmp / "new.zip") as z:
        rm_new = z.read("README.txt").decode("ascii")
        zip_has_new = "Giao vien: GV Nguyen Van A" in rm_new

    print(f"   - Header Docx có tên mới: {doc_has_new}")
    print(f"   - Cover Slide có tên mới: {slide_has_new}")
    print(f"   - Zip README có tên mới (ASCII): {zip_has_new}")
    assert doc_has_new and slide_has_new and zip_has_new
    print("   => ĐẠT: Cả 3 định dạng đều cập nhật theo teacher mới.")

    print("\n=== TẤT CẢ 6 MỤC KIỂM TRA MẮT MÁY ĐỀU ĐẠT (PASS) ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
