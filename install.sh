#!/usr/bin/env bash
# howls-teacher-skills — cài đặt bộ skill + phụ thuộc Python + cấu hình signature.
#
#   bash install.sh                      # cài vào DỰ ÁN hiện tại (hỏi agent nếu là terminal, mặc định claude-code)
#   bash install.sh -g                   # cài user-level (thư mục global theo từng agent)
#   bash install.sh --agent codex --agent hermes-agent   # chọn nhiều agent đích (lặp lại --agent)
#   agent hợp lệ: claude-code (alias claude), codex, hermes-agent (alias hermes), openclaw, antigravity
#   bash install.sh --teacher "GV Nguyễn Văn A" --brand "LỚP TOÁN THẦY A" --contact "Zalo 09xx"
#   bash install.sh --reconfigure        # nhập lại signature
#   bash install.sh --plugin             # cài thêm dạng Claude Code plugin (marketplace howls-skills)
#   bash install.sh --copy               # copy thay vì symlink/npx (khi không dùng npx skills)
#   bash install.sh --no-deps            # bỏ qua pip install
#   HOWLS_PY=/đường/dẫn/python3 bash install.sh   # dùng bản Python khác (mặc định python3 trên PATH)
#
# Cũng chạy được qua npx skills (chỉ chép SKILL.md; vẫn cần install.sh --no-npx để cài deps + signature):
#   npx skills add https://scm.howlpendragon.io.vn/howls-skills/howls-teacher.git -a claude-code   # tương tác: chọn header nhóm "Howls Teacher" để lấy cả bộ
#   ... -s howls-core howls-signature math-knowledge math-mcq math-essay math-worksheet math-lesson-plan math-solver-grader it-lesson-plan   # không tương tác
#   thêm -g nếu muốn user-level.
# Chạy từ thư mục dự án của bạn (nơi đặt tài liệu). Chạy ngay trong thư mục repo => symlink (dev).
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
SKILLS_DIR="$HERE/skills"
TEACHER=""; BRAND=""; CONTACT=""
RECONF=0; PLUGIN=0; COPY=0; NODEPS=0; NONPX=0; GLOBAL=0
AGENTS=()

VALID_AGENTS="claude-code, codex, hermes-agent, openclaw, antigravity"
canon_agent() {  # alias -> slug chuẩn; slug lạ => return 1
  case "$1" in
    claude) echo "claude-code";;
    hermes) echo "hermes-agent";;
    claude-code|codex|hermes-agent|openclaw|antigravity) echo "$1";;
    *) return 1;;
  esac
}

while [ $# -gt 0 ]; do
  case "$1" in
    --teacher) TEACHER="$2"; shift 2;;
    --brand) BRAND="$2"; shift 2;;
    --contact) CONTACT="$2"; shift 2;;
    --reconfigure) RECONF=1; shift;;
    --plugin) PLUGIN=1; shift;;
    --copy) COPY=1; shift;;
    --no-deps) NODEPS=1; shift;;
    --no-npx) NONPX=1; shift;;
    -g|--global) GLOBAL=1; shift;;
    --agent)
      slug=$(canon_agent "$2") || { echo "Agent không hợp lệ: $2 (hợp lệ: $VALID_AGENTS)" >&2; exit 1; }
      AGENTS+=("$slug"); shift 2;;
    -h|--help) sed -n '2,16p' "$0"; exit 0;;
    *) echo "Tham số lạ: $1" >&2; exit 1;;
  esac
done

# Chưa chọn agent nào: terminal thì hỏi, không thì mặc định claude-code
if [ ${#AGENTS[@]} -eq 0 ]; then
  if [ -t 0 ]; then
    read -rp "Cài cho agent nào? ($VALID_AGENTS, cách nhau dấu phẩy) [claude]: " ans
    if [ -z "$ans" ]; then
      AGENTS=(claude-code)
    else
      IFS=',' read -ra parts <<< "$ans"
      for p in "${parts[@]}"; do
        p="${p#"${p%%[![:space:]]*}"}"; p="${p%"${p##*[![:space:]]}"}"   # trim
        [ -z "$p" ] && continue
        slug=$(canon_agent "$p") || { echo "Agent không hợp lệ: $p (hợp lệ: $VALID_AGENTS)" >&2; exit 1; }
        AGENTS+=("$slug")
      done
      [ ${#AGENTS[@]} -eq 0 ] && AGENTS=(claude-code)
    fi
  else
    AGENTS=(claude-code)
  fi
fi

say() { printf '\033[1;34m==>\033[0m %s\n' "$*"; }

agent_dir() {  # $1 = slug; thư mục đích theo scope (GLOBAL quyết định)
  if [ "$GLOBAL" -eq 1 ]; then
    case "$1" in
      claude-code)  echo "$HOME/.claude/skills";;
      codex)        echo "$HOME/.codex/skills";;
      hermes-agent) echo "$HOME/.hermes/skills";;
      openclaw)     echo "$HOME/.openclaw/skills";;
      antigravity)  echo "$HOME/.gemini/antigravity/skills";;
    esac
  else
    case "$1" in
      claude-code)         echo "$PWD/.claude/skills";;
      codex|antigravity)   echo "$PWD/.agents/skills";;
      hermes-agent)        echo "$PWD/.hermes/skills";;
      openclaw)            echo "$PWD/skills";;
    esac
  fi
}

copy_to_agent() {  # $1 = slug; copy cả 7 skill vào thư mục đích
  local slug="$1" dir n
  dir=$(agent_dir "$slug")
  if [ "$GLOBAL" -eq 0 ] && [ "$slug" = "openclaw" ] && [ "$dir" = "$SKILLS_DIR" ]; then
    echo "Bỏ qua openclaw (project): thư mục đích trùng nguồn $SKILLS_DIR. Dùng -g để cài global." >&2
    return 0
  fi
  mkdir -p "$dir"
  say "Copy skill → $dir (agent: $slug)"
  for n in $NAMES; do rm -rf "$dir/$n"; cp -R "$SKILLS_DIR/$n" "$dir/$n"; done
}

if [ "$GLOBAL" -eq 1 ]; then
  SCOPE="user"; DEST="$HOME/.claude/skills"; CONFIG="$HOME/.config/howls/config.json"; NPX_G="-g"; INIT_G="--global"
else
  SCOPE="project ($PWD)"; DEST="$PWD/.claude/skills"; CONFIG="$PWD/howls.config.json"; NPX_G=""; INIT_G=""
  if [ "$PWD" = "$HERE" ]; then LINK=1; SCOPE="repo (symlink, sửa skill có hiệu lực ngay)"; fi
fi
LINK=${LINK:-0}

# ---- 1. Python ----
PY="${HOWLS_PY:-python3}"     # HOWLS_PY để chỉ định bản Python khác (dùng cả trong tests/)
if ! command -v "$PY" >/dev/null 2>&1; then
  echo "Cần Python 3.10+ (brew install python hoặc https://python.org)" >&2; exit 1
fi
PYV=$("$PY" -c 'import sys; print("%d.%d" % sys.version_info[:2])')
"$PY" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)' || {
  echo "Python $PYV quá cũ, cần ≥ 3.10" >&2; exit 1; }
say "Python $PYV ($PY)"

if [ "$NODEPS" -eq 0 ]; then
  say "Cài phụ thuộc Python (python-docx, sympy, pypdf, python-pptx, openpyxl)"
  "$PY" -m pip install -q -r "$HERE/requirements.txt" 2>/dev/null \
    || "$PY" -m pip install -q --user -r "$HERE/requirements.txt" 2>/dev/null \
    || "$PY" -m pip install -q --user --break-system-packages -r "$HERE/requirements.txt" \
    || { echo "pip thất bại. Tự cài: $PY -m pip install python-docx sympy pypdf python-pptx openpyxl" >&2; exit 1; }
fi
"$PY" -c "import docx, sympy, pypdf, pptx, openpyxl" || { echo "Thiếu module Python sau khi cài." >&2; exit 1; }

# ---- 2. Cài skill ----
NAMES=$(ls "$SKILLS_DIR")
if [ "$LINK" -eq 1 ]; then
  for a in "${AGENTS[@]}"; do
    if [ "$a" != "claude-code" ]; then
      echo "Chế độ symlink dev chỉ hỗ trợ claude-code; bỏ qua '$a' (dùng --copy để cài thêm agent khác)." >&2
      continue
    fi
    mkdir -p "$DEST"; say "Symlink skill vào $DEST (agent: claude-code)"
    for n in $NAMES; do rm -rf "$DEST/$n"; ln -s "../../skills/$n" "$DEST/$n"; done
  done
elif [ "$NONPX" -eq 0 ] && [ "$COPY" -eq 0 ] && command -v npx >/dev/null 2>&1; then
  say "Cài skill bằng npx skills (scope $SCOPE, agent: ${AGENTS[*]})"
  cmd=(npx -y skills add "$HERE" --skill '*')
  for a in "${AGENTS[@]}"; do cmd+=(-a "$a"); done
  [ -n "$NPX_G" ] && cmd+=("$NPX_G")
  cmd+=(-y)
  if ! "${cmd[@]}"; then
    echo "npx skills lỗi — chuyển sang copy thủ công" >&2; COPY=1
  fi
else
  COPY=1
fi
if [ "$COPY" -eq 1 ]; then
  for a in "${AGENTS[@]}"; do copy_to_agent "$a"; done
fi

if [ "$PLUGIN" -eq 1 ] && command -v claude >/dev/null 2>&1; then
  say "Đăng ký marketplace howls-skills và cài plugin howls-teacher"
  claude plugin marketplace add https://scm.howlpendragon.io.vn/howls-skills/howls-skills.git || true
  claude plugin install howls-teacher@howls-skills || true
fi

# ---- 3. Signature ----
CFG_PY="$SKILLS_DIR/howls-core/scripts/config.py"
if [ -n "$TEACHER$BRAND$CONTACT" ]; then
  say "Ghi signature vào $CONFIG"
  "$PY" "$CFG_PY" --set $INIT_G ${TEACHER:+"teacher=$TEACHER"} ${BRAND:+"brand=$BRAND"} ${CONTACT:+"contact=$CONTACT"}
elif [ "$RECONF" -eq 1 ] || ! "$PY" "$CFG_PY" >/dev/null 2>&1; then
  if [ -t 0 ]; then
    say "Cấu hình signature → $CONFIG (tên giáo viên in trên header, tên lớp in ở tiêu đề)"
    "$PY" "$CFG_PY" --init $INIT_G
  else
    echo "Chưa có signature. Nói với Claude: \"ký tên GV Nguyễn Văn A\" (skill howls-signature tự ghi), hoặc: install.sh --teacher ..." >&2
  fi
fi

# ---- 4. Smoke test ----
# Phiếu Toán: dựng + kiểm + kiểm chứng đáp án. Tài liệu Tin: giáo án (đầu trang một dòng,
# không còn title_lines) và phiếu (đáp án tách ra file _DAP_AN riêng — bộ Tin 7 file).
TMP="${TMPDIR:-/tmp}/howls-smoke"; rm -rf "$TMP"; mkdir -p "$TMP"
say "Dựng thử phiếu mẫu → $TMP/worksheet.docx"
"$PY" "$SKILLS_DIR/howls-core/scripts/build_docx.py" \
  "$SKILLS_DIR/howls-core/assets/samples/worksheet.json" "$TMP/worksheet.docx" >/dev/null
"$PY" "$SKILLS_DIR/howls-core/scripts/check_docx.py" "$TMP/worksheet.docx" \
  --json "$SKILLS_DIR/howls-core/assets/samples/worksheet.json" | tail -1
"$PY" "$SKILLS_DIR/math-solver-grader/scripts/math_verify.py" check-json \
  "$SKILLS_DIR/howls-core/assets/samples/worksheet.json" | tail -1
say "Dựng thử tài liệu Tin mẫu → $TMP"
"$PY" "$SKILLS_DIR/howls-core/scripts/build_docx.py" \
  "$SKILLS_DIR/it-lesson-plan/assets/samples/giao_an_scratch.json" "$TMP/1_GIAO_AN.docx" >/dev/null
"$PY" "$SKILLS_DIR/howls-core/scripts/check_docx.py" "$TMP/1_GIAO_AN.docx" | tail -1
"$PY" "$SKILLS_DIR/howls-core/scripts/build_docx.py" \
  "$SKILLS_DIR/it-lesson-plan/assets/samples/phieu_bt_scratch.json" "$TMP/5_PHIEU_BT.docx" >/dev/null
echo "    file phiếu Tin dựng ra: $(cd "$TMP" && ls 5_PHIEU_BT*.docx | tr '\n' ' ')"
"$PY" "$SKILLS_DIR/it-lesson-plan/scripts/howls_pptx.py" --selfcheck | tail -1
"$PY" "$SKILLS_DIR/howls-core/scripts/checks.py" --selfcheck | tail -1

say "Xong. Skill đã cài: $(echo $NAMES | tr '\n' ' ')"
echo "    Mở Claude Code và thử: \"soạn phiếu 10 bài tổng – tỉ lớp 5, có đáp án\""
