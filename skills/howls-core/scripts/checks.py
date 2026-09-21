# -*- coding: utf-8 -*-
"""Khung chung cho các script kiểm artifact (`check_docx.py`, `check_pptx.py`, `check_zip.py`).

Một nơi định nghĩa định dạng dòng kết quả, dòng tổng kết và exit code — trước đây mỗi
script kiểm tự chép một bản `report()` riêng nên `.docx` in "FAIL" còn `.pptx` in "LỖI".

Dùng:
    from checks import Reporter, EM_DASH

    r = Reporter()
    r.check(cond, "font Times New Roman")     # OK / FAIL
    r.skip("header (chưa cấu hình giáo viên)")
    return r.finish()                         # in "KẾT QUẢ: …", trả 0 hoặc 1

Self-check: python checks.py --selfcheck
"""
import sys

EM_DASH = "—"   # gạch dài — cấm trong khối tiêu đề (quy-cach-tai-lieu.md, S-4)


class Reporter:
    """Gom kết quả kiểm: mỗi mục một dòng `OK   ` / `FAIL ` / `SKIP `, cuối cùng một dòng tổng kết."""

    def __init__(self, stream=None):
        self.stream = stream or sys.stdout
        self.fails = 0
        self.checks = 0
        self.skips = 0

    def check(self, ok: bool, msg: str) -> bool:
        """Ghi một mục kiểm. Trả về chính `ok` để gọi lồng trong biểu thức."""
        ok = bool(ok)
        self.checks += 1
        if not ok:
            self.fails += 1
        print(("OK   " if ok else "FAIL ") + msg, file=self.stream)
        return ok

    def ok(self, msg: str) -> None:
        self.check(True, msg)

    def fail(self, msg: str) -> None:
        self.check(False, msg)

    def skip(self, msg: str) -> None:
        """Mục không kiểm được (ví dụ chưa cấu hình giáo viên) — không tính là lỗi."""
        self.skips += 1
        print("SKIP " + msg, file=self.stream)

    @property
    def exit_code(self) -> int:
        return 0 if self.fails == 0 else 1

    def finish(self) -> int:
        """In dòng tổng kết và trả exit code."""
        print("KẾT QUẢ:", "OK" if self.fails == 0 else f"{self.fails} lỗi", file=self.stream)
        return self.exit_code


def _selfcheck() -> int:
    import io

    buf = io.StringIO()
    r = Reporter(buf)
    assert r.check(True, "mục đúng") is True
    assert r.check(False, "mục sai") is False
    r.ok("mục đúng nữa")
    r.fail("mục sai nữa")
    r.skip("mục bỏ qua")
    code = r.finish()
    out = buf.getvalue()
    assert code == 1 and r.exit_code == 1, code
    assert (r.checks, r.fails, r.skips) == (4, 2, 1), (r.checks, r.fails, r.skips)
    assert "OK   mục đúng\n" in out and "FAIL mục sai\n" in out and "SKIP mục bỏ qua\n" in out, out
    assert out.rstrip().endswith("KẾT QUẢ: 2 lỗi"), out

    buf2 = io.StringIO()
    r2 = Reporter(buf2)
    r2.ok("mọi thứ ổn")
    r2.skip("không kiểm được")
    assert r2.finish() == 0
    assert buf2.getvalue().rstrip().endswith("KẾT QUẢ: OK"), buf2.getvalue()

    assert EM_DASH == chr(0x2014)
    print("SELFCHECK OK: Reporter + EM_DASH")
    return 0


if __name__ == "__main__":
    if "--selfcheck" in sys.argv:
        sys.exit(_selfcheck())
    print(__doc__)
    sys.exit(2)
