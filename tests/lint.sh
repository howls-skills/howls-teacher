#!/usr/bin/env bash
# LINT_CMD của howls-teacher-skills — kiểm tĩnh, không dựng file:
#   cú pháp Python · JSON đọc được · các bất biến DRY của tài liệu · version đồng bộ 3 nơi.
# Máy này không có ruff/flake8/black nên lint tự làm bằng py_compile + grep có chủ đích.
#
#   bash tests/lint.sh
#   HOWLS_PY=/đường/dẫn/python3 bash tests/lint.sh
#
# Không ghi file nào vào repo (bytecode đẩy ra thư mục tạm). Exit code = số bước lỗi.
set -uo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
PKG="$(dirname "$HERE")"
REPO="$(dirname "$PKG")"
S="$PKG/skills"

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
PY="$(find_py)" || { echo "Không tìm thấy python3 có python-docx và python-pptx." >&2; exit 2; }
echo "python: $PY ($("$PY" -c 'import sys;print(sys.version.split()[0])'))"

WORK="$(mktemp -d "${TMPDIR:-/tmp}/howls-lint-XXXXXX")"
trap 'rm -rf "$WORK"' EXIT
export PYTHONPYCACHEPREFIX="$WORK/pycache"   # không để lại __pycache__ trong repo

FAILS=0; STEPS=0
LOG="$WORK/step.log"
check() {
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

echo; echo "== 1. Cú pháp Python =="
check "py_compile mọi .py trong skills/" bash -c '
  PY="$1"; S="$2"; rc=0
  while IFS= read -r f; do
    "$PY" -m py_compile "$f" || rc=1
  done < <(find "$S" -name "*.py" -not -path "*__pycache__*")
  exit $rc
' _ "$PY" "$S"

echo; echo "== 2. JSON đọc được =="
check "sample JSON + config.example.json + 3 manifest" "$PY" - "$S" "$PKG" "$REPO" <<'PYEOF'
import glob, json, sys

S, PKG, REPO = sys.argv[1], sys.argv[2], sys.argv[3]
paths = sorted(glob.glob(f"{S}/*/assets/samples/*.json")) + sorted(glob.glob(f"{S}/*/assets/*.json")) + [
    f"{PKG}/package.json", f"{PKG}/.claude-plugin/plugin.json", f"{REPO}/.claude-plugin/marketplace.json"]
bad = []
for p in paths:
    try:
        json.load(open(p, encoding="utf-8"))
    except Exception as e:
        bad.append(f"{p}: {e}")
for b in bad:
    print("  -", b)
print(f"  ({len(paths)} file JSON)")
sys.exit(1 if bad else 0)
PYEOF

echo; echo "== 3. Bất biến tài liệu (DRY, form chuẩn) =="
check "0 kết quả cho các chuỗi đã bị bỏ" bash -c '
  S="$1"; rc=0
  # "không họ tên" / "không dòng họ tên" là quy tắc student_line cũ đã bị Q-11 đảo (FR-18).
  # KHÔNG dùng "không chừa dòng": cụm đó còn nghĩa hợp lệ khác (khoá `space`, phan-hoa.md).
  # "chuẩn 5 file" / "5 tài liệu mỗi buổi": bộ Tin nay 7 file. KHÔNG cấm cụm "bộ 5 tài liệu" —
  # it-lesson-plan/SKILL.md giữ nó có chủ ý trong description làm cụm kích hoạt cho thầy gọi theo tên cũ.
  for pat in "đúng 5 file" "5 tên file" "chuẩn 5 file" "5 tài liệu mỗi buổi" \
             "ngoại lệ có chủ ý" "sửa cho đồng bộ" "không họ tên" "không dòng họ tên"; do
    hits=$(grep -rn --binary-files=without-match -F "$pat" "$S" 2>/dev/null | grep -v "__pycache__" || true)
    if [ -n "$hits" ]; then echo "còn \"$pat\":"; echo "$hits" | sed "s/^/  /"; rc=1; fi
  done
  exit $rc
' _ "$S"

check "mỗi quy tắc dùng chung chỉ định nghĩa ở 1 file" bash -c '
  S="$1"; rc=0
  # AC-4.2 đo "định nghĩa ĐẦY ĐỦ ở 1 file", không đo cụm chữ ngắn: các SKILL.md được phép giữ câu
  # "Không xuất PDF để verify" + con trỏ, vì bước quy trình mà không nhắc luật thì agent dễ bỏ sót.
  # Dấu hiệu của định nghĩa đầy đủ = câu giải thích phải làm gì thay cho PDF.
  PDF_DEF="mở bằng Word thật để soát bố cục"
  n=$(grep -rl --binary-files=without-match -F "$PDF_DEF" "$S" 2>/dev/null | grep -vc "__pycache__" || true)
  [ "$n" -eq 1 ] || { echo "định nghĩa đầy đủ \"Không xuất PDF để verify\" ($PDF_DEF): $n file (cần 1)"; grep -rl -F "$PDF_DEF" "$S" | sed "s/^/  /"; rc=1; }
  n=$(grep -rl --binary-files=without-match -F "| S-1 |" "$S" 2>/dev/null | wc -l | tr -d " ")
  [ "$n" -eq 1 ] || { echo "bảng form chuẩn S-1…S-18: $n file (cần 1)"; rc=1; }
  n=$(grep -c --binary-files=without-match -F "(nguồn chuẩn duy nhất)" "$S/howls-core/references/quy-cach-tai-lieu.md" 2>/dev/null || true)
  n=${n:-0}
  [ "$n" -eq 3 ] || { echo "mục \"(nguồn chuẩn duy nhất)\" trong quy-cach-tai-lieu.md: $n (cần 3: answers separate, mỗi dòng một ý, tên file ASCII)"; rc=1; }
  n=$(grep -rl --binary-files=without-match -F "(nguồn chuẩn duy nhất)" "$S" 2>/dev/null | wc -l | tr -d " ")
  [ "$n" -eq 1 ] || { echo "mục \"(nguồn chuẩn duy nhất)\" nằm ở $n file (cần 1)"; rc=1; }
  exit $rc
' _ "$S"

check "signature: chỉ config.py còn biểu thức header_text → teacher" bash -c '
  S="$1"
  hits=$(grep -rnE --include="*.py" "(header_text[^)]*\)|\[.header_text.\])[[:space:]]*or[[:space:]]*(cfg|c)[.\[]?.?teacher" "$S" 2>/dev/null | grep -v "/config.py:" || true)
  defs=$(grep -rnE --include="*.py" "^def (signature_text|slide_font|ascii_name|warn_unconfigured)" "$S" 2>/dev/null | grep -vc "/config.py:" || true)
  rc=0
  [ -z "$hits" ] || { echo "còn biểu thức fallback ngoài config.py:"; echo "$hits" | sed "s/^/  /"; rc=1; }
  [ "$defs" -eq 0 ] || { echo "còn $defs định nghĩa helper signature ngoài config.py"; rc=1; }
  exit $rc
' _ "$S"

check "sample JSON: không có '—' trong title/subtitle/title_lines" "$PY" - "$S" <<'PYEOF'
import glob, json, sys

bad = []
for p in sorted(glob.glob(f"{sys.argv[1]}/*/assets/samples/*.json")):
    d = json.load(open(p, encoding="utf-8"))
    fields = [("title", d.get("title")), ("subtitle", d.get("subtitle")), ("answers_title", d.get("answers_title"))]
    fields += [(f"title_lines[{i}]", v) for i, v in enumerate(d.get("title_lines") or [])]
    for k, v in fields:
        if isinstance(v, str) and "—" in v:
            bad.append(f"{p.split('/')[-1]} {k}: {v[:70]}")
for b in bad:
    print("  -", b)
sys.exit(1 if bad else 0)
PYEOF

echo; echo "== 4. Version đồng bộ 3 nơi =="
check "package.json = plugin.json = entry howls-teacher của marketplace" "$PY" - "$PKG" "$REPO" <<'PYEOF'
import json, sys

PKG, REPO = sys.argv[1], sys.argv[2]
pkg = json.load(open(f"{PKG}/package.json", encoding="utf-8"))["version"]
plg = json.load(open(f"{PKG}/.claude-plugin/plugin.json", encoding="utf-8"))["version"]
mkt = json.load(open(f"{REPO}/.claude-plugin/marketplace.json", encoding="utf-8"))
ent = next((p for p in mkt["plugins"] if p.get("name") == "howls-teacher"), None)
if ent is None:
    print("  - marketplace.json không có entry 'howls-teacher'")
    sys.exit(1)
print(f"  package.json={pkg} plugin.json={plg} marketplace={ent['version']}")
sys.exit(0 if pkg == plg == ent["version"] else 1)
PYEOF

echo
echo "KẾT QUẢ: $((STEPS - FAILS))/$STEPS bước đạt$([ "$FAILS" -gt 0 ] && echo " — $FAILS lỗi")"
exit "$FAILS"
