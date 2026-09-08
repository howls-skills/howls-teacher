#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Khôi phục công thức MathType từ ảnh xem trước WMF (Windows Metafile) nhúng trong .docx.

Dùng: python wmf_text.py file.wmf [file2.wmf ...]   → mỗi file một dòng text đã giải mã.
Cách làm: đọc các record WMF (font, MoveTo/LineTo, ExtTextOut), đặt từng ký tự vào
toạ độ (x, y) rồi ghép lại theo thứ tự x; gạch ngang → overline(...) hoặc phân số.
"""
import re
import struct
import sys
from collections import Counter

# --- record WMF quan tâm ---
_R_CREATEFONT = 0x02FB
_R_SELECTOBJ = 0x012D
_R_DELETEOBJ = 0x01F0
_R_MOVETO = 0x0214
_R_LINETO = 0x0213
_R_EXTTEXTOUT = 0x0A32
_R_TEXTOUT = 0x0521
# mọi record tạo object đều chiếm một ô trong bảng object
_R_CREATE_OTHER = {0x00F7, 0x00F8, 0x0142, 0x01F9, 0x02FA, 0x02FC, 0x02FD, 0x06FE, 0x06FF}

# --- bảng ký tự font Symbol (Adobe Symbol encoding, phần hay gặp trong MathType) ---
_SYMBOL = {
    0x22: "∀", 0x24: "∃", 0x27: "∍", 0x2A: "∗", 0x2D: "−", 0x40: "≅", 0x5C: "∴",
    0x5E: "⊥", 0x5F: "_", 0x60: "‾", 0x7E: "∼",
    0xA0: "€", 0xA3: "≤", 0xA4: "⁄", 0xA5: "∞", 0xA6: "ƒ", 0xA7: "♣", 0xA8: "♦",
    0xA9: "♥", 0xAA: "♠", 0xAB: "↔", 0xAC: "←", 0xAD: "↑", 0xAE: "→", 0xAF: "↓",
    0xB0: "°", 0xB1: "±", 0xB2: "″", 0xB3: "≥", 0xB4: "×", 0xB5: "∝", 0xB6: "∂",
    0xB7: "·", 0xB8: ":", 0xB9: "≠", 0xBA: "≡", 0xBB: "≈", 0xBC: "…", 0xBD: "|",
    0xBE: "—", 0xBF: "↵", 0xC0: "ℵ", 0xC4: "⊗", 0xC5: "⊕", 0xC6: "∅", 0xC7: "∩",
    0xC8: "∪", 0xC9: "⊃", 0xCA: "⊇", 0xCB: "⊄", 0xCC: "⊂", 0xCD: "⊆", 0xCE: "∈",
    0xCF: "∉", 0xD0: "∠", 0xD1: "∇", 0xD5: "∏", 0xD6: "√", 0xD7: "·", 0xD8: "¬",
    0xD9: "∧", 0xDA: "∨", 0xDB: "⇔", 0xDC: "⇐", 0xDD: "⇑", 0xDE: "⇒", 0xDF: "⇓",
    0xE5: "∑", 0xF2: "∫", 0xB9: "≠",
}
# chữ cái Symbol → Hy Lạp
_GREEK_LOWER = "αβχδεφγηιϕκλμνοπθρστυϖωξψζ"
_GREEK_UPPER = "ΑΒΧΔΕΦΓΗΙϑΚΛΜΝΟΠΘΡΣΤΥςΩΞΨΖ"
for _i in range(26):
    _SYMBOL.setdefault(0x61 + _i, _GREEK_LOWER[_i])
    _SYMBOL.setdefault(0x41 + _i, _GREEK_UPPER[_i])
_PASS = set("0123456789+=()[]{},.;:!|<>/?%&#@")  # giữ nguyên trong mọi font

_MT_EXTRA = {0xA5: "ℕ", 0xA2: "ℤ", 0xA3: "ℚ", 0xA4: "ℝ", 0xA1: "ℂ"}
_OPS = "+−×÷=<>≤≥≠∈∉⊂⊆⇒⇔∧∨"


def _records(data):
    """Sinh (function, params_bytes) cho từng record WMF."""
    off = 22 if data[:4] == b"\xd7\xcd\xc6\x9a" else 0
    off += 18  # META_HEADER
    n = len(data)
    while off + 6 <= n:
        size, fn = struct.unpack_from("<IH", data, off)
        if size < 3 or off + size * 2 > n:
            break
        yield fn, data[off + 6:off + size * 2]
        off += size * 2


def _map_char(byte, face):
    """byte + tên font → ký tự Unicode; trả về (ch, ok)."""
    f = (face or "").lower()
    if "extra" in f:                      # MT Extra / Euclid Extra (font MathType)
        return _MT_EXTRA.get(byte, chr(byte)), byte in _MT_EXTRA
    if f.startswith("symbol") or f.startswith("euclid symbol"):
        ch = chr(byte)
        if ch in _PASS:
            return ch, True
        return (_SYMBOL[byte], True) if byte in _SYMBOL else (ch, False)
    return bytes([byte]).decode("cp1252", "replace"), True


def wmf_to_text(data):
    """bytes WMF → (text, stats). stats: n_unmapped, unmapped."""
    glyphs = []          # (x, baseline_y, height, char)
    hlines = []          # (x0, x1, y) đoạn thẳng nằm ngang
    objs, font, cp = [], None, (0, 0)
    bad = Counter()
    for fn, pr in _records(data):
        if fn == _R_CREATEFONT and len(pr) >= 19:
            h = abs(struct.unpack_from("<h", pr)[0]) or 1
            obj = ("f", h, pr[18:].split(b"\0")[0].decode("latin-1"))
            _put(objs, obj)
        elif fn in _R_CREATE_OTHER:
            _put(objs, ("x", 0, ""))
        elif fn == _R_SELECTOBJ and len(pr) >= 2:
            i = struct.unpack_from("<H", pr)[0]
            if i < len(objs) and objs[i] and objs[i][0] == "f":
                font = objs[i]
        elif fn == _R_DELETEOBJ and len(pr) >= 2:
            i = struct.unpack_from("<H", pr)[0]
            if i < len(objs):
                objs[i] = None
        elif fn == _R_MOVETO and len(pr) >= 4:
            y, x = struct.unpack_from("<2h", pr)
            cp = (x, y)
        elif fn == _R_LINETO and len(pr) >= 4:
            y, x = struct.unpack_from("<2h", pr)
            if y == cp[1] and x != cp[0]:
                hlines.append((min(x, cp[0]), max(x, cp[0]), y))
            cp = (x, y)
        elif fn in (_R_EXTTEXTOUT, _R_TEXTOUT) and font:
            _text_out(fn, pr, cp, font, glyphs, bad)
    text = _layout(glyphs, hlines)
    return text, {"n_unmapped": sum(bad.values()), "unmapped": dict(bad)}


def _put(objs, obj):
    """Đặt object vào ô trống đầu tiên (WMF quy định vậy)."""
    for i, o in enumerate(objs):
        if o is None:
            objs[i] = obj
            return
    objs.append(obj)


def _text_out(fn, pr, cp, font, glyphs, bad):
    h = font[1]
    if fn == _R_TEXTOUT:
        cnt = struct.unpack_from("<h", pr)[0]
        s, dx = pr[2:2 + cnt], None
    else:
        if len(pr) < 8:
            return
        _y, _x, cnt, opts = struct.unpack_from("<4h", pr)
        s = pr[8:8 + cnt]
        pos = 8 + cnt + (cnt & 1)
        if opts & 0x6:
            pos += 8
        dx = struct.unpack_from("<%dh" % cnt, pr, pos) if pos + 2 * cnt <= len(pr) else None
    x, y = cp
    for i, b in enumerate(s):
        ch, ok = _map_char(b, font[2])
        if not ok:
            bad[ch] += 1
        if ch.strip():
            glyphs.append((x, y, h, ch))
        x += dx[i] if dx and i < len(dx) else h // 2


def _layout(glyphs, hlines):
    """Ghép glyph theo toạ độ: tách dòng theo baseline, mỗi dòng ghép theo x."""
    if not glyphs:
        return ""
    H = Counter(g[2] for g in glyphs).most_common(1)[0][0]
    bands = []  # baseline của các dòng (chỉ tính glyph cỡ chuẩn)
    for y in sorted({g[1] for g in glyphs if g[2] >= 0.92 * H}):
        if not bands or y - bands[-1] > 0.4 * H:
            bands.append(y)
    rows = [[] for _ in bands]
    for g in glyphs:
        rows[min(range(len(bands)), key=lambda i: abs(bands[i] - g[1]))].append(g)
    bars = [[] for _ in bands]
    pair = {}  # dòng tử -> dòng mẫu (phân số)
    for x0, x1, ly in hlines:
        lo = [i for i, y in enumerate(bands) if 0 < y - ly <= 1.4 * H]
        hi = [i for i, y in enumerate(bands) if 0 < ly - y <= 0.9 * H]
        if lo and hi and _spans(rows[hi[-1]], x0, x1, H) and _spans(rows[lo[0]], x0, x1, H):
            pair[hi[-1]] = lo[0]          # gạch giữa hai dòng hẹp = phân số
        elif lo:
            bars[lo[0]].append((x0, x1))  # gạch ngay trên một dòng = overline
    parts, skip = [], set()
    for i in range(len(bands)):
        if i in skip:
            continue
        t = _row(rows[i], bars[i], bands[i], H)
        if i in pair:
            skip.add(pair[i])
            t = "(%s)/(%s)" % (t, _row(rows[pair[i]], bars[pair[i]], bands[pair[i]], H))
        if t:
            parts.append(t)
    return " ; ".join(parts)


def _spans(gs, x0, x1, H):
    return bool(gs) and all(x0 - 0.2 * H <= g[0] <= x1 + 0.2 * H for g in gs)


def _row(gs, bars, Y, H):
    """Một dòng: sắp theo x, chèn dấu cách theo khoảng hở, xử lý overline và mũ/chỉ số."""
    gs = sorted(gs, key=lambda g: g[0])
    over = {}
    for x0, x1 in bars:
        idx = [i for i, g in enumerate(gs) if x0 - 0.2 * H <= g[0] <= x1 + 0.2 * H]
        if idx:
            over[idx[0]] = idx[-1]
    ends = set(over.values())
    out, state, prev = [], "b", None
    for i, g in enumerate(gs):
        cls = "b"
        if abs(g[1] - Y) > 0.25 * H and g[2] < 0.92 * H:
            cls = "s" if g[1] < Y else "u"
        if cls != state:
            if state != "b":
                out.append("}")
            out.append({"s": "^{", "u": "_{", "b": ""}[cls])
            state = cls
        elif prev and cls == "b" and g[0] - prev[0] - 0.5 * prev[2] > 0.45 * H:
            out.append(" ")
        if i in over:
            out.append("overline(")
        out.append(g[3])
        if i in ends:
            out.append(")")
        prev = g
    if state != "b":
        out.append("}")
    return _tidy("".join(out))


def _tidy(s):
    s = re.sub(r"\.{3,}", "…", s)
    s = re.sub(r"\s*([%s])\s*" % re.escape(_OPS), r" \1 ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return re.sub(r"\(\s+|\s+\)", lambda m: m.group(0).strip(), s)


def decode_file(path):
    with open(path, "rb") as f:
        return wmf_to_text(f.read())


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    for p in argv:
        text, _ = decode_file(p)
        print("%s\t%s" % (p, text) if len(argv) > 1 else text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
