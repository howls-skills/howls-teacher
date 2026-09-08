#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Thu thập dữ kiện khách quan từ các .docx trong một thư mục outputs của eval
(để chấm assertions). Dùng: python inspect_outputs.py <outputs_dir> [--sample BT_Tong_ti.docx]
In JSON: mỗi docx → header, highlight, số Bài/Câu, có ĐÁP ÁN sau ngắt trang, text đầy đủ;
nếu --sample: tỉ lệ khớp nguyên văn của 10 câu TN + 8 bài TL đầu."""
import difflib
import json
import re
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "howls-core" / "scripts"))
from extract_text import from_docx  # noqa: E402


def norm(s):
    s = s.replace("−", "-").replace("–", "-").replace("×", "x")
    return re.sub(r"\s+", " ", s).strip().lower()


def inspect(path: Path):
    z = zipfile.ZipFile(path)
    names = z.namelist()
    body = z.read("word/document.xml").decode("utf-8")
    headers = "".join(z.read(n).decode("utf-8") for n in names if re.match(r"word/header\d*\.xml", n))
    text = from_docx(path)
    de = text.split("ĐÁP ÁN")[0] if "ĐÁP ÁN" in text else text
    return {
        "file": path.name,
        "header_text": re.sub(r"<[^>]+>", "", headers).strip(),
        "highlight": "w:highlight" in body,
        "shading": bool([f for f in re.findall(r'w:fill="([0-9A-Fa-f]{6})"', body) if f.upper() != "FFFFFF"]),
        "has_dap_an": "ĐÁP ÁN" in text,
        "page_break_count": body.count('w:type="page"'),
        "bai_labels_in_de": sorted(set(int(x) for x in re.findall(r"\bBài (\d+)\s*[.(:]", de))),
        "cau_labels_in_de": sorted(set(int(x) for x in re.findall(r"\bCâu (\d+)\s*[.(:]", de))),
        "mcq_tables_1x4": len(re.findall(r"<w:tbl>(?:(?!</w:tbl>).)*?<w:tblGrid>(?:<w:gridCol[^>]*/>){4}</w:tblGrid>", body, re.S)),
        "mcq_tables_2x2": len(re.findall(r"<w:tbl>(?:(?!</w:tbl>).)*?<w:tblGrid>(?:<w:gridCol[^>]*/>){2}</w:tblGrid>", body, re.S)),
        "student_line": next((l for l in text.splitlines() if l.startswith("Họ và tên")), ""),
        "n_chars": len(text),
        "text": text,
    }


def match_sample(sample_text, doc_text):
    """So từng câu/bài của mẫu với văn bản đầu ra: tỉ lệ khớp tốt nhất."""
    lines = [l for l in sample_text.splitlines() if re.match(r"(Câu|Bài) \d+[.:]", l)]
    out_lines = [norm(l) for l in doc_text.splitlines() if l.strip()]
    res = []
    for l in lines:
        m = re.match(r"(Câu|Bài) (\d+)", l)
        kind, n = m.group(1), int(m.group(2))
        if (kind == "Câu" and n > 10) or (kind == "Bài" and n > 8):
            continue
        body = norm(re.sub(r"^(Câu|Bài) \d+[.:]\s*", "", l))
        best = max((difflib.SequenceMatcher(None, body, re.sub(r"^(câu|bài) \d+[.:]\s*", "", o)).ratio() for o in out_lines), default=0)
        res.append({"label": f"{kind} {n}", "best_ratio": round(best, 3)})
    return res


def main(argv):
    d = Path(argv[0])
    sample = None
    if "--sample" in argv:
        sample = from_docx(Path(argv[argv.index("--sample") + 1]))
    result = []
    for p in sorted(d.rglob("*.docx")):
        if p.name.startswith("~$"):
            continue
        info = inspect(p)
        if sample:
            info["sample_match"] = match_sample(sample, info["text"])
        result.append(info)
    print(json.dumps(result, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
