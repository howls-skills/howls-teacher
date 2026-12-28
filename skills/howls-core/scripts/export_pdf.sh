#!/bin/zsh
# Xuất PDF từ .docx bằng Microsoft Word qua AppleScript (macOS).
# Dùng: export_pdf.sh in.docx [out.pdf]     (mặc định out = cùng tên, đuôi .pdf, cạnh file docx)
# - Word chạy sandbox: mở file ngoài container sẽ bật hộp thoại "Grant File Access" ⇒ copy docx vào
#   container của Word, mở bản sao, copy PDF về rồi xoá bản sao.
# - Không quit Word (người dùng có thể đang mở tài liệu khác). Lần `open` đầu có thể AppleEvent timeout (-1712)
#   nhưng tài liệu đã mở ⇒ thử lại `save as` theo tên tài liệu.
# Exit: 0 xong · 1 lỗi tham số/xuất · 2 không có Microsoft Word.
set -u
SRC="${1:-}"; [ -z "$SRC" ] && { sed -n 2,8p "$0"; exit 1; }
[ -f "$SRC" ] || { echo "Không thấy $SRC" >&2; exit 1; }
DST="${2:-${SRC%.docx}.pdf}"
if ! mdfind "kMDItemCFBundleIdentifier == 'com.microsoft.Word'" 2>/dev/null | grep -q . && [ ! -d "/Applications/Microsoft Word.app" ]; then
  echo "Không có Microsoft Word: mở $SRC bằng Word/LibreOffice rồi File → Save As → PDF." >&2; exit 2
fi
TMPD="$HOME/Library/Containers/com.microsoft.Word/Data/howls-tmp"
mkdir -p "$TMPD" || { echo "Không ghi được vào $TMPD — mở Word một lần rồi chạy lại." >&2; exit 1; }
BASE="$(basename "${SRC%.docx}")"
trap 'rm -f "$TMPD/$BASE.docx" "$TMPD/$BASE.pdf"' EXIT
cp "$SRC" "$TMPD/$BASE.docx" || exit 1; rm -f "$TMPD/$BASE.pdf"
osascript - "$TMPD/$BASE.docx" "$TMPD/$BASE.pdf" "$BASE.docx" <<'AS' 2>&1 | grep -v "^$" || true
on run argv
  set srcPath to item 1 of argv
  set dstPath to item 2 of argv
  set docName to item 3 of argv
  with timeout of 300 seconds
    tell application "Microsoft Word"
      try
        open file name srcPath
      end try
      -- Word khởi động lần đầu chậm: `open` trả về trước khi tài liệu được đăng ký ⇒ chờ tối đa 90 s
      repeat 90 times
        try
          if exists document docName then exit repeat
        end try
        delay 1
      end repeat
      set d to document docName
      save as d file name dstPath file format format PDF
      close d saving no
    end tell
  end timeout
end run
AS
if [ -s "$TMPD/$BASE.pdf" ]; then
  cp "$TMPD/$BASE.pdf" "$DST"; echo "PDF: $DST"
else
  echo "Word không xuất được PDF cho $SRC — export tay từ Word." >&2; exit 1
fi
