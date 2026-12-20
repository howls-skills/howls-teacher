#!/usr/bin/env bash
# TEST_CMD của howls-teacher-skills — dựng lại toàn bộ sample rồi kiểm bằng chính script kiểm
# của package, cộng các test âm (chèn lỗi vào artifact, script kiểm phải báo).
#
#   bash tests/run_tests.sh                  # bộ đủ, không cần mạng
#   bash tests/run_tests.sh --with-assets    # chạy thêm b1_sanpham_mau.py thật (tải asset Scratch)
#   bash tests/run_tests.sh --keep           # giữ thư mục tạm để soi artifact
#   HOWLS_PY=/đường/dẫn/python3 bash tests/run_tests.sh
#
# Mọi thứ chạy trong thư mục tạm NGOÀI repo; không ghi file nào vào repo.
# Exit code = số bước lỗi (0 = tất cả đạt).
set -uo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
PKG="$(dirname "$HERE")"
REPO="$PKG"
S="$PKG/skills"
CORE="$S/howls-core/scripts"
IT="$S/it-lesson-plan/scripts"
SAMPLES_CORE="$S/howls-core/assets/samples"
SAMPLES_IT="$S/it-lesson-plan/assets/samples"

WITH_ASSETS=0; KEEP=0
for a in "$@"; do
  case "$a" in
    --with-assets) WITH_ASSETS=1;;
    --keep) KEEP=1;;
    -h|--help) sed -n '2,12p' "$0"; exit 0;;
    *) echo "Tham số lạ: $a" >&2; exit 2;;
  esac
done

# ---- Python có python-docx + python-pptx ----------------------------------
find_py() {
  local c
  for c in ${HOWLS_PY:-} $(command -v -a python3 2>/dev/null) $(command -v -a python 2>/dev/null) \
           "${CONDA_PREFIX:-}/bin/python3" "$HOME/miniconda3/bin/python3" "$HOME/anaconda3/bin/python3" \
           /opt/miniconda3/bin/python3 /opt/homebrew/Caskroom/miniconda/base/bin/python3; do
    [ -x "$c" ] || continue
    "$c" -c 'import docx, pptx' >/dev/null 2>&1 && { echo "$c"; return 0; }
  done
  return 1
}
PY="$(find_py)" || {
  echo "Không tìm thấy python3 có python-docx và python-pptx." >&2
  echo "Cài: python3 -m pip install -r $PKG/requirements.txt   — hoặc: HOWLS_PY=<python> bash $0" >&2
  exit 2
}
echo "python: $PY ($("$PY" -c 'import sys;print(sys.version.split()[0])'))"

WORK="$(mktemp -d "${TMPDIR:-/tmp}/howls-tests-XXXXXX")"
cleanup() { [ "$KEEP" -eq 1 ] && echo "giữ lại: $WORK" || rm -rf "$WORK"; }
trap cleanup EXIT
HOME="$WORK/home"; export HOME; mkdir -p "$HOME"   # cách ly config user của máy
mkdir -p "$WORK/build" "$WORK/it" "$WORK/legacy" "$WORK/cfg"
# Config fixture nằm trong thư mục con: bước "chưa cấu hình" chạy ở $WORK/nocfg, nếu fixture
# đặt thẳng ở $WORK thì find_config_path() đi ngược lên cây thư mục sẽ nhặt phải nó.
cat > "$WORK/cfg/howls.config.json" <<'JSON'
{
  "teacher": "GV Nguyễn Văn A",
  "footer_text": "Zalo 0900000000",
  "brand": "LỚP THẦY HOWL",
  "contact": "Zalo 0900000000"
}
JSON
export HOWLS_CONFIG="$WORK/cfg/howls.config.json"

FAILS=0; STEPS=0
LOG="$WORK/step.log"
check() {  # check "<tên bước>" <lệnh...>
  local name="$1"; shift
  STEPS=$((STEPS + 1))
  if "$@" >"$LOG" 2>&1; then
    echo "OK   $name"
  else
    echo "FAIL $name"
    FAILS=$((FAILS + 1))
    sed 's/^/     | /' "$LOG" | tail -20
  fi
}
check_fails() {  # lệnh PHẢI thoát khác 0 (test âm)
  local name="$1"; shift
  STEPS=$((STEPS + 1))
  if "$@" >"$LOG" 2>&1; then
    echo "FAIL $name (lệnh đáng lẽ phải báo lỗi nhưng exit 0)"
    FAILS=$((FAILS + 1))
    sed 's/^/     | /' "$LOG" | tail -20
  else
    echo "OK   $name"
  fi
}

# ===========================================================================
echo; echo "== 1. Dựng sample và kiểm .docx =="
build_all() {
  local j n
  for j in "$SAMPLES_CORE"/*.json "$SAMPLES_IT"/*.json; do
    n="$(basename "$j" .json)"
    "$PY" "$CORE/build_docx.py" "$j" "$WORK/build/$n.docx" >/dev/null || return 1
  done
}
check "dựng 8 sample JSON" build_all

json_for() {  # docx -> sample JSON tương ứng
  local b="${1%.docx}"; b="${b%_DAP_AN}"; b="${b%_DE_01}"; b="${b%_DE_02}"
  [ -f "$SAMPLES_CORE/$b.json" ] && echo "$SAMPLES_CORE/$b.json" || echo "$SAMPLES_IT/$b.json"
}
for d in "$WORK"/build/*.docx; do
  [ -e "$d" ] || continue
  check "check_docx $(basename "$d")" "$PY" "$CORE/check_docx.py" "$d" --json "$(json_for "$(basename "$d")")"
done

# ===========================================================================
echo; echo "== 2. Nội dung tài liệu (form chuẩn S-4…S-14) =="
check "nội dung docx: dòng môn, dòng kết, họ tên, đầu giáo án" \
  "$PY" - "$WORK/build" <<'PYEOF'
import re, sys
from pathlib import Path
import docx

d = Path(sys.argv[1])
fails = []


def text(name):
    return "\n".join(p.text for p in docx.Document(d / name).paragraphs)


def want(cond, msg):
    if not cond:
        fails.append(msg)


EXAM_END, SHEET_END = "--------- HẾT ---------", "--- Hết ---"

for f in sorted(d.glob("*.docx")):
    t = text(f.name)
    want("Môn:" not in t, f"{f.name}: còn dòng 'Môn:'")
    want("Tin học ·" not in t, f"{f.name}: còn dòng môn kiểu Tin 'Tin học ·'")

# dòng kết theo loại
for n in ("worksheet", "phieu_bt_scratch", "lesson_plan", "lesson_plan_ly_thuyet", "giao_an_scratch"):
    if (d / f"{n}.docx").exists():
        want(SHEET_END in text(f"{n}.docx"), f"{n}.docx: thiếu '{SHEET_END}'")
for n in ("exam_DE_01", "exam_45p_DE_01", "de_luyen_scratch"):
    if (d / f"{n}.docx").exists():
        want(EXAM_END in text(f"{n}.docx"), f"{n}.docx: thiếu '{EXAM_END}'")

# dòng họ tên: có ở tài liệu phát cho HS, không có ở file đáp án
for f in sorted(d.glob("*_DAP_AN.docx")):
    want("Họ và tên" not in text(f.name), f"{f.name}: file đáp án không được có dòng họ tên")
for n in ("worksheet", "lesson_plan_ly_thuyet", "exam_DE_01", "phieu_bt_scratch", "de_luyen_scratch"):
    if (d / f"{n}.docx").exists():
        want("Họ và tên" in text(f"{n}.docx"), f"{n}.docx: thiếu dòng 'Họ và tên'")
if (d / "giao_an_scratch.docx").exists():
    want("Họ và tên" not in text("giao_an_scratch.docx"),
         "giao_an_scratch.docx: giáo án kịch bản GV không được có dòng họ tên (cần student_line: false)")

# đầu giáo án một dòng, hai môn cùng dạng
for n in ("lesson_plan_ly_thuyet", "giao_an_scratch", "lesson_plan"):
    p = d / f"{n}.docx"
    if not p.exists():
        continue
    heads = [x.text.strip() for x in docx.Document(p).paragraphs if x.text.strip()]
    want(re.match(r"^GIÁO ÁN CHUYÊN ĐỀ – .+", heads[0]),
         f"{n}.docx: đầu giáo án '{heads[0][:60]}' không khớp 'GIÁO ÁN CHUYÊN ĐỀ – …'")
    want(not any(re.match(r"^GIÁO ÁN BÀI \d", h) for h in heads[:4]),
         f"{n}.docx: còn dòng 'GIÁO ÁN BÀI n' riêng")

# giáo án Tin giữ được thông tin cũ của title_lines (AC-1.9)
if (d / "giao_an_scratch.docx").exists():
    t = text("giao_an_scratch.docx")
    for needle in ("90 phút", "học sinh", "SGK", "B1_"):
        want(needle in t, f"giao_an_scratch.docx: mất thông tin '{needle}' sau khi bỏ title_lines")

for m in fails:
    print("  -", m)
sys.exit(1 if fails else 0)
PYEOF

check "AC-1.5/AC-1.7: khung trang hai môn giống nhau, không ảnh nhúng" \
  "$PY" - "$WORK/build" <<'PYEOF'
import re, sys, zipfile
from pathlib import Path

d = Path(sys.argv[1])
fails = []


def part(name, member):
    with zipfile.ZipFile(d / name) as z:
        names = z.namelist()
        if member not in names:
            return ""
        return z.read(member).decode("utf-8")


def media(name):
    with zipfile.ZipFile(d / name) as z:
        return [n for n in z.namelist() if n.startswith("word/media/")]


# AC-1.7: không ảnh nào được nhúng; footer chỉ có footer_text + trường PAGE
for f in sorted(d.glob("*.docx")):
    if media(f.name):
        fails.append(f"{f.name}: có ảnh trong word/media/ ({media(f.name)})")
    foot = part(f.name, "word/footer1.xml")
    if foot and 'w:instr="PAGE"' not in foot:
        fails.append(f"{f.name}: footer thiếu trường PAGE")

# AC-1.5: cùng doc_type, hai môn => header, footer, style Normal, sectPr giống nhau
PAIRS = [("worksheet.docx", "phieu_bt_scratch.docx"),
         ("exam_DE_01.docx", "de_luyen_scratch.docx"),
         ("lesson_plan_ly_thuyet.docx", "giao_an_scratch.docx")]
SECTPR = re.compile(r"<w:sectPr.*?</w:sectPr>", re.S)
NORMAL = re.compile(r'<w:style [^>]*w:styleId="Normal".*?</w:style>', re.S)

for a, b in PAIRS:
    if not (d / a).exists() or not (d / b).exists():
        continue
    for member, label in (("word/header1.xml", "header"), ("word/footer1.xml", "footer")):
        if part(a, member) != part(b, member):
            fails.append(f"{a} ↔ {b}: {label} khác nhau")
    for rx, label in ((SECTPR, "sectPr (khổ giấy/lề)"), (NORMAL, "style Normal")):
        xa = rx.search(part(a, "word/document.xml") or part(a, "word/styles.xml"))
        xb = rx.search(part(b, "word/document.xml") or part(b, "word/styles.xml"))
        if label == "style Normal":
            xa, xb = rx.search(part(a, "word/styles.xml")), rx.search(part(b, "word/styles.xml"))
        if (xa.group(0) if xa else None) != (xb.group(0) if xb else None):
            fails.append(f"{a} ↔ {b}: {label} khác nhau")

for m in fails:
    print("  -", m)
sys.exit(1 if fails else 0)
PYEOF

# ===========================================================================
echo; echo "== 3. Slide .pptx =="
check "dựng slide mẫu" "$PY" "$SAMPLES_IT/b1_slide_mau.py" "$WORK/it/2_SLIDE.pptx"
check "check_pptx (font theo config + cover có tên GV)" "$PY" "$IT/check_pptx.py" "$WORK/it/2_SLIDE.pptx"
check "howls_pptx --selfcheck" "$PY" "$IT/howls_pptx.py" --selfcheck
check "checks.py --selfcheck" "$PY" "$CORE/checks.py" --selfcheck

check "slide_font đổi được (Arial)" bash -c '
  set -e
  "$1" "$2/config.py" --set slide_font="Arial" >/dev/null
  "$1" "$3" "$4/arial.pptx" >/dev/null
  "$1" "$5/check_pptx.py" "$4/arial.pptx" >/dev/null
' _ "$PY" "$CORE" "$SAMPLES_IT/b1_slide_mau.py" "$WORK/it" "$IT"

check_fails "test âm: slide font lạ so với config mặc định" bash -c '
  set -e
  "$1" "$2/config.py" --set slide_font="" >/dev/null
  "$1" "$3/check_pptx.py" "$4/arial.pptx"
' _ "$PY" "$CORE" "$IT" "$WORK/it"

check "--slide-font kiểm được slide dựng bằng font khác" \
  "$PY" "$IT/check_pptx.py" "$WORK/it/arial.pptx" --slide-font Arial

check_fails "test âm: cover thiếu tên giáo viên" bash -c '
  set -e
  "$1" - "$2" <<'"'"'EOF'"'"'
import sys
from pptx import Presentation
prs = Presentation(sys.argv[1] + "/2_SLIDE.pptx")
for sp in prs.slides[0].shapes:
    if sp.has_text_frame:
        for p in sp.text_frame.paragraphs:
            for r in p.runs:
                if "GV " in r.text:
                    r.text = "90 phút"
prs.save(sys.argv[1] + "/no_teacher.pptx")
EOF
  "$1" "$3/check_pptx.py" "$2/no_teacher.pptx"
' _ "$PY" "$WORK/it" "$IT"

# ===========================================================================
echo; echo "== 4. Gói sản phẩm .zip + README =="
check "pack() chèn dòng tên giáo viên (không cần mạng)" \
  "$PY" - "$IT" "$WORK/it" <<'PYEOF'
import sys
sys.path.insert(0, sys.argv[1])
from zip_product import pack, sign_readme

README = "SAN PHAM MAU - TEST / BAI 1: Kiem thu\n" + "=" * 38 + "\n\n1) DAP_AN_Test.sb3\n2) TEMPLATE_Test.sb3\n3) README.txt - file nay.\n"
pack(sys.argv[2], {"DAP_AN_Test.sb3": b"fake", "TEMPLATE_Test.sb3": b"fake"}, README)
twice = sign_readme(sign_readme(README))
n = sum(l.startswith("Giao vien:") for l in twice.splitlines())
assert n == 1, f"sign_readme không idempotent: {n} dòng"
PYEOF
check "check_zip" "$PY" "$IT/check_zip.py" "$WORK/it/3_SAN_PHAM.zip"

check_fails "test âm: README thiếu dòng 'Giao vien:'" bash -c '
  set -e
  "$1" - "$2" <<'"'"'EOF'"'"'
import sys, zipfile
src = zipfile.ZipFile(sys.argv[1] + "/3_SAN_PHAM.zip")
with zipfile.ZipFile(sys.argv[1] + "/bad.zip", "w") as out:
    for n in src.namelist():
        d = src.read(n)
        if n == "README.txt":
            d = b"\n".join(l for l in d.split(b"\n") if not l.startswith(b"Giao vien:"))
        out.writestr(n, d)
EOF
  "$1" "$3/check_zip.py" "$2/bad.zip"
' _ "$PY" "$WORK/it" "$IT"

if [ "$WITH_ASSETS" -eq 1 ]; then
  check "b1_sanpham_mau.py thật (cần mạng)" \
    "$PY" "$SAMPLES_IT/b1_sanpham_mau.py" "$WORK/it/real" "$WORK/it/real/_assets"
  check "check_zip trên zip thật" "$PY" "$IT/check_zip.py" "$WORK/it/real/3_SAN_PHAM.zip"
else
  echo "SKIP b1_sanpham_mau.py thật (cần mạng) — chạy lại với --with-assets"
fi

# ===========================================================================
echo; echo "== 5. Bộ tài liệu Tin đúng 7 file (AC-8.1) =="
check "bộ Tin ra đúng 7 file" bash -c '
  set -e
  PY="$1"; CORE="$2"; SI="$3"; IT="$4"; OUT="$5/bo7"
  mkdir -p "$OUT"
  "$PY" "$CORE/build_docx.py" "$SI/giao_an_scratch.json"  "$OUT/1_GIAO_AN.docx"  >/dev/null
  "$PY" "$CORE/build_docx.py" "$SI/de_luyen_scratch.json" "$OUT/4_DE_LUYEN.docx" >/dev/null
  "$PY" "$CORE/build_docx.py" "$SI/phieu_bt_scratch.json" "$OUT/5_PHIEU_BT.docx" >/dev/null
  cp "$5/it/2_SLIDE.pptx" "$5/it/3_SAN_PHAM.zip" "$OUT/"
  got=$(cd "$OUT" && ls | sort | tr "\n" " ")
  want="1_GIAO_AN.docx 2_SLIDE.pptx 3_SAN_PHAM.zip 4_DE_LUYEN.docx 4_DE_LUYEN_DAP_AN.docx 5_PHIEU_BT.docx 5_PHIEU_BT_DAP_AN.docx "
  [ "$got" = "$want" ] || { echo "có:  $got"; echo "cần: $want"; exit 1; }
' _ "$PY" "$CORE" "$SAMPLES_IT" "$IT" "$WORK"

# ===========================================================================
echo; echo "== 6. Test âm trên .docx =="
check_fails "test âm: '—' trong tiêu đề" bash -c '
  set -e
  PY="$1"; CORE="$2"; SC="$3"; W="$4"
  "$PY" - "$SC" "$W" <<'"'"'EOF'"'"'
import json, sys
from pathlib import Path
d = json.loads((Path(sys.argv[1]) / "worksheet.json").read_text(encoding="utf-8"))
d["title"] = d["title"].replace("–", "—")
(Path(sys.argv[2]) / "emdash.json").write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
EOF
  "$PY" "$CORE/build_docx.py" "$W/emdash.json" "$W/emdash.docx" >/dev/null 2>&1
  "$PY" "$CORE/check_docx.py" "$W/emdash.docx" --json "$W/emdash.json"
' _ "$PY" "$CORE" "$SAMPLES_CORE" "$WORK"

check_fails "test âm: header thiếu tên giáo viên" bash -c '
  set -e
  "$1" "$2/build_docx.py" "$3/worksheet.json" "$4/noheader.docx" --no-header >/dev/null 2>&1
  "$1" "$2/check_docx.py" "$4/noheader.docx"
' _ "$PY" "$CORE" "$SAMPLES_CORE" "$WORK"

# ===========================================================================
echo; echo "== 7. JSON bản 2.0.0 vẫn dựng được (AC-6.2) =="
check "JSON bbd29c4 dựng exit 0, không traceback" bash -c '
  PY="$1"; CORE="$2"; REPO="$3"; W="$4"
  cd "$REPO" || exit 1
  git rev-parse --verify bbd29c4 >/dev/null 2>&1 || { echo "không có commit bbd29c4 (repo shallow?)"; exit 1; }
  rc=0
  for p in $(git ls-tree -r --name-only bbd29c4 | grep "assets/samples/.*\.json$"); do
    n=$(basename "$p" .json)
    git show "bbd29c4:$p" > "$W/legacy/$n.json" || rc=1
    if ! "$PY" "$CORE/build_docx.py" "$W/legacy/$n.json" "$W/legacy/$n.docx" >/dev/null 2>"$W/legacy/$n.err"; then
      echo "$n: exit khác 0"; rc=1
    fi
    if grep -q Traceback "$W/legacy/$n.err"; then echo "$n: traceback"; rc=1; fi
  done
  exit $rc
' _ "$PY" "$CORE" "$REPO" "$WORK"

# ===========================================================================
echo; echo "== 8. Signature một nguồn (AC-3.1, AC-3.2, AC-3.3) =="
check "đổi teacher ⇒ docx + slide + README đều đổi" bash -c '
  set -e
  PY="$1"; CORE="$2"; IT="$3"; SC="$4"; SI="$5"; W="$6"
  NEW="GV Kiem Thu Moi"
  "$PY" "$CORE/config.py" --set teacher="$NEW" >/dev/null
  "$PY" "$CORE/build_docx.py" "$SC/worksheet.json" "$W/new.docx" >/dev/null 2>&1
  "$PY" "$SI/b1_slide_mau.py" "$W/new.pptx" >/dev/null
  "$PY" - "$IT" "$W" "$NEW" <<'"'"'EOF'"'"'
import re, sys, zipfile
sys.path.insert(0, sys.argv[1])
from zip_product import pack
w, new = sys.argv[2], sys.argv[3]
pack(w, {"X.sb3": b"a"}, "SAN PHAM MAU\n===\n", name="new.zip")
bad = []
with zipfile.ZipFile(w + "/new.docx") as z:
    h = "".join(z.read(n).decode() for n in z.namelist() if re.match(r"word/header", n))
if new not in h:
    bad.append("header docx")
from pptx import Presentation
t = "\n".join(sp.text_frame.text for sp in Presentation(w + "/new.pptx").slides[0].shapes if sp.has_text_frame)
if new not in t:
    bad.append("cover slide")
r = zipfile.ZipFile(w + "/new.zip").read("README.txt").decode()
if "Giao vien: " + new not in r:
    bad.append("README zip")
if bad:
    print("  - tên mới không xuất hiện ở:", ", ".join(bad))
    sys.exit(1)
EOF
' _ "$PY" "$CORE" "$IT" "$SAMPLES_CORE" "$SAMPLES_IT" "$WORK"

check "header_text khác teacher ⇒ mọi artifact dùng header_text" bash -c '
  set -e
  PY="$1"; CORE="$2"; SC="$3"; SI="$4"; W="$5"
  "$PY" "$CORE/config.py" --set teacher="GV X" header_text="GV X – Zalo 09" >/dev/null
  "$PY" "$CORE/build_docx.py" "$SC/worksheet.json" "$W/ht.docx" >/dev/null 2>&1
  "$PY" "$SI/b1_slide_mau.py" "$W/ht.pptx" >/dev/null
  "$PY" - "$W" <<'"'"'EOF'"'"'
import re, sys, zipfile
w, want = sys.argv[1], "GV X – Zalo 09"
with zipfile.ZipFile(w + "/ht.docx") as z:
    h = "".join(z.read(n).decode() for n in z.namelist() if re.match(r"word/header", n))
from pptx import Presentation
t = "\n".join(sp.text_frame.text for sp in Presentation(w + "/ht.pptx").slides[0].shapes if sp.has_text_frame)
bad = [k for k, v in (("header docx", h), ("cover slide", t)) if want not in v]
if bad:
    print("  - thiếu header_text ở:", ", ".join(bad))
    sys.exit(1)
EOF
' _ "$PY" "$CORE" "$SAMPLES_CORE" "$SAMPLES_IT" "$WORK"

# Bước này phải thấy "không có config nào cả". Ba lớp cách ly, kiểm lại bằng `config.py --path`
# trước khi dựng: (1) $HOME đã trỏ vào thư mục tạm từ đầu file nên ~/.config/howls/config.json
# của thầy không lọt vào; (2) fixture nằm ở $WORK/cfg/ nên không phải thư mục cha của $WORK/nocfg;
# (3) HOWLS_CONFIG bị unset. Không bước nào của bộ test ghi vào config thật của người dùng.
check "chưa cấu hình ⇒ cả ba định dạng vẫn dựng, đúng 1 cảnh báo mỗi lệnh" bash -c '
  set -e
  PY="$1"; CORE="$2"; IT="$3"; SC="$4"; SI="$5"; W="$6"
  unset HOWLS_CONFIG
  mkdir -p "$W/nocfg"; cd "$W/nocfg"
  seen=$("$PY" "$CORE/config.py" --path || true)
  [ -z "$seen" ] || { echo "cách ly hỏng: vẫn thấy config $seen"; exit 1; }
  "$PY" "$CORE/build_docx.py" "$SC/worksheet.json" "$W/nocfg/w.docx" >/dev/null 2>"$W/nocfg/docx.err"
  "$PY" "$SI/b1_slide_mau.py" "$W/nocfg/s.pptx" >/dev/null 2>"$W/nocfg/pptx.err"
  "$PY" - "$IT" "$W/nocfg" >/dev/null 2>"$W/nocfg/zip.err" <<'"'"'EOF'"'"'
import sys
sys.path.insert(0, sys.argv[1])
from zip_product import pack
pack(sys.argv[2], {"X.sb3": b"a"}, "SAN PHAM MAU\n===\n")
EOF
  rc=0
  for f in docx pptx zip; do
    n=$(grep -c "chưa cấu hình tên giáo viên" "$W/nocfg/$f.err" || true)
    [ "$n" -eq 1 ] || { echo "$f: $n cảnh báo (cần đúng 1)"; rc=1; }
  done
  "$PY" - "$W/nocfg" <<'"'"'EOF'"'"'
import sys, zipfile
from pptx import Presentation
w = sys.argv[1]
t = "\n".join(sp.text_frame.text for sp in Presentation(w + "/s.pptx").slides[0].shapes if sp.has_text_frame)
line = [l for l in t.splitlines() if "90 phút" in l]
assert line and not line[0].rstrip().endswith("·"), f"cover còn dấu · treo: {line}"
r = zipfile.ZipFile(w + "/3_SAN_PHAM.zip").read("README.txt").decode()
assert "Giao vien:" not in r and r.isascii(), "README chèn chuỗi rỗng"
EOF
  exit $rc
' _ "$PY" "$CORE" "$IT" "$SAMPLES_CORE" "$SAMPLES_IT" "$WORK"

check "docx: watermark, cỡ chữ mặc định, ý ngắn xếp cột" bash -c '
  cd "$2/tests" && "$1" -c "import qa.test_docx_layout as t; [getattr(t, n)() for n in dir(t) if n.startswith(\"test_\")]"
' _ "$PY" "$PKG"

# ===========================================================================
echo; echo "== 9. Xuất LaTeX/PDF (latex-export) =="
LX="$S/latex-export/scripts"
if command -v latexmk >/dev/null 2>&1; then
  mkdir -p "$WORK/tex"
  for n in worksheet exam exam_45p; do
    check "build_tex --pdf $n.json" "$PY" "$LX/build_tex.py" "$SAMPLES_CORE/$n.json" "$WORK/tex/$n.tex" --pdf
  done
  check "đủ PDF: phiếu + đáp án, đề từng mã + đáp án gộp" bash -c '
    for f in worksheet worksheet_DAP_AN exam_DE_01 exam_DE_02 exam_DAP_AN exam_45p_DE_01 exam_45p_DE_02 exam_45p_DAP_AN; do
      [ -s "$1/$f.pdf" ] || { echo "thiếu $f.pdf"; exit 1; }
    done
  ' _ "$WORK/tex"
  if command -v pdftotext >/dev/null 2>&1; then
    check "PDF phiếu có tiêu đề và 'Bài 1'" bash -c '
      title=$("$1" -c "import json,sys; print(json.load(open(sys.argv[1], encoding=\"utf-8\"))[\"title\"])" "$2")
      t=$(pdftotext "$3" -)
      echo "$t" | grep -qF "$title" || { echo "thiếu tiêu đề: $title"; exit 1; }
      echo "$t" | grep -qF "Bài 1" || { echo "thiếu Bài 1"; exit 1; }
    ' _ "$PY" "$SAMPLES_CORE/worksheet.json" "$WORK/tex/worksheet.pdf"
  else
    echo "SKIP pdftotext (chưa cài poppler)"
  fi

  inject() {  # inject <chuỗi> <json ra>: thêm chuỗi vào đề Bài 2 của worksheet.json
    "$PY" -c 'import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
d["sections"][1]["problems"][1]["text"] += sys.argv[2]
json.dump(d, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False)' "$SAMPLES_CORE/worksheet.json" "$1" "$2"
  }
  inject " Lãi 5% & phí_1 #2 \$3 ~ ^ {x}" "$WORK/tex/special.json"
  check "test âm: % & _ # \$ trong đề vẫn biên dịch (thoát ký tự)" \
    "$PY" "$LX/build_tex.py" "$WORK/tex/special.json" "$WORK/tex/special.tex" --answers none --pdf
  inject " 𓀀" "$WORK/tex/glyph.json"
  check "test âm: ký tự thiếu font ⇒ compile_tex lỗi, chỉ ra '% id:' của bài" bash -c '
    "$1" "$2/build_tex.py" "$3/glyph.json" "$3/glyph.tex" --answers none >/dev/null 2>&1 || exit 1
    if "$1" "$2/compile_tex.py" "$3/glyph.tex" >"$3/glyph.out" 2>&1; then echo "compile_tex exit 0"; exit 1; fi
    cat "$3/glyph.out"
    grep -q "% id: Bài 2\. (sections\[1\]\.problems\[1\])" "$3/glyph.out"
  ' _ "$PY" "$LX" "$WORK/tex"
  check "lesson_plan ⇒ exit 2 (chưa hỗ trợ)" bash -c '
    "$1" "$2/build_tex.py" "$3/lesson_plan.json" "$4/lp.tex"; [ $? -eq 2 ]
  ' _ "$PY" "$LX" "$SAMPLES_CORE" "$WORK/tex"
else
  echo "SKIP latex-export (chưa có latexmk — cài TinyTeX: https://yihui.org/tinytex/)"
fi

# ===========================================================================
echo
echo "KẾT QUẢ: $((STEPS - FAILS))/$STEPS bước đạt$([ "$FAILS" -gt 0 ] && echo " — $FAILS lỗi")"
exit "$FAILS"
