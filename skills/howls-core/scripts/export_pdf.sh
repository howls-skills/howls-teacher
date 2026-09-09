#!/bin/zsh
# Xuất PDF từ .docx bằng Microsoft Word qua AppleScript (macOS).
# Dùng: export_pdf.sh in.docx [out.pdf]     (mặc định out = cùng tên, đuôi .pdf, cạnh file docx)
# - Word sandbox chỉ đọc được file trong /private/tmp ⇒ copy docx vào /private/tmp/howls-pdf/ rồi copy PDF về.
# - Không quit Word (người dùng có thể đang mở tài liệu khác). Lần `open` đầu có thể AppleEvent timeout (-1712)
#   nhưng tài liệu đã mở ⇒ thử lại `save as` theo tên tài liệu.
# Exit: 0 xong · 1 lỗi tham số/xuất · 2 không có Microsoft Word.
set -u
SRC="${1:-}"; [ -z "$SRC" ] && { sed -n 2,7p "$0"; exit 1; }
[ -f "$SRC" ] || { echo "Không thấy $SRC" >&2; exit 1; }
DST="${2:-${SRC%.docx}.pdf}"
if ! mdfind "kMDItemCFBundleIdentifier == 'com.microsoft.Word'" 2>/dev/null | grep -q . && [ ! -d "/Applications/Microsoft Word.app" ]; then
  echo "Không có Microsoft Word: mở $SRC bằng Word/LibreOffice rồi File → Save As → PDF." >&2; exit 2
fi
TMPD=/private/tmp/howls-pdf; mkdir -p "$TMPD"
BASE="$(basename "${SRC%.docx}")"
cp "$SRC" "$TMPD/$BASE.docx"; rm -f "$TMPD/$BASE.pdf"
osascript - "$TMPD/$BASE.docx" "$TMPD/$BASE.pdf" "$BASE.docx" <<'AS' 2>&1 | grep -v "^$" || true
on run argv
  set srcPath to item 1 of argv
  set dstPath to item 2 of argv
  set docName to item 3 of argv
  with timeout of 300 seconds
    tell application "Microsoft Word"
      try
        open (POSIX file srcPath)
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
