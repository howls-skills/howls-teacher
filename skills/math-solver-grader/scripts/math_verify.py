#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kiểm chứng đáp án toán bằng SymPy / số hữu tỉ chính xác (không nhẩm).

Dùng:
  python math_verify.py arith "48/(1+3)*1" 12              # phép tính = kết quả mong đợi?
  python math_verify.py equiv "(x+1)**2" "x**2+2*x+1"      # hai biểu thức tương đương?
  python math_verify.py solve "2*x + 3 = 11" --var x --expect 4
  python math_verify.py solve "x**2 - 5*x + 6 = 0" --var x --expect 2 3
  python math_verify.py satisfies "a + b == 48 and a == 3*b" --assign a=36 b=12
  python math_verify.py counterexample "x**2 >= x" --var x --range -2 2   # tìm phản ví dụ
  python math_verify.py check-json phieu.json                # chạy mọi trường "check" trong JSON
  ... thêm --json để in kết quả máy đọc được.

Quy ước biểu thức: dùng dấu chấm thập phân (3.5), ** cho luỹ thừa, sqrt(), Rational(1,3) hoặc 1/3
(1/3 được hiểu là phân số chính xác, không phải 0.333). Ký hiệu % không dùng: viết 15/100.
Kết quả: PASS / FAIL / INCONCLUSIVE, exit 0 khi tất cả PASS.
"""
import json
import re
import sys
from pathlib import Path

try:
    import sympy as sp
    from sympy.parsing.sympy_parser import (parse_expr, standard_transformations,
                                            implicit_multiplication_application, convert_xor)
except ImportError:  # pragma: no cover
    print("Cần sympy: pip install sympy", file=sys.stderr)
    sys.exit(2)

TRANS = standard_transformations + (implicit_multiplication_application, convert_xor)
X, Y, Z, A, B, C = sp.symbols("x y z a b c")
NS = {
    "x": X, "y": Y, "z": Z, "a": A, "b": B, "c": C,
    "sqrt": sp.sqrt, "Rational": sp.Rational, "pi": sp.pi, "Abs": sp.Abs,
    "floor": sp.floor, "ceiling": sp.ceiling, "gcd": sp.gcd, "lcm": sp.lcm,
    "factorial": sp.factorial, "sin": sp.sin, "cos": sp.cos, "tan": sp.tan,
    "log": sp.log, "exp": sp.exp, "Eq": sp.Eq, "solve": sp.solve, "simplify": sp.simplify,
    "isprime": sp.isprime, "divisors": sp.divisors, "primefactors": sp.primefactors,
}


_THOUSANDS = re.compile(r"(?<![\d.])(-?\d{1,3}(?:\.\d{3})+)(?![\d])")
_DECIMAL_COMMA = re.compile(r"(?<![\d,])(-?\d+),(\d+)(?![\d])")


def vn_num(s: str) -> str:
    """Chuẩn hoá số kiểu Việt trong biểu thức: '12.000' -> '12000', '3,5' -> '3.5',
    dấu ':' giữa hai số -> '/'. Không đụng '3.14' (dấu chấm thập phân kiểu quốc tế)."""
    s = _THOUSANDS.sub(lambda m: m.group(1).replace(".", ""), s)
    s = _DECIMAL_COMMA.sub(lambda m: f"{m.group(1)}.{m.group(2)}", s)
    s = re.sub(r"(?<=[\d)\s])\s*:\s*(?=[\d(\s])", "/", s)
    return s


def parse(s: str):
    s = vn_num(str(s)).replace("×", "*").replace("·", "*").replace("−", "-").replace("÷", "/")
    s = s.replace("^", "**").replace("√", "sqrt")
    return parse_expr(s, local_dict=NS, transformations=TRANS, evaluate=True)


def fmt(v) -> str:
    try:
        if v == sp.nan:
            return "nan"
        if v.is_Rational:
            return str(v)
        return f"{v} ≈ {sp.N(v, 8)}"
    except Exception:
        return str(v)


# ---------- các phép kiểm ----------

def is_zero(expr, vars_=None, samples=6):
    """Đúng nếu expr ≡ 0: simplify rồi fallback lấy mẫu số."""
    try:
        if sp.simplify(expr) == 0:
            return True
    except Exception:
        pass
    syms = list(expr.free_symbols)
    if not syms:
        try:
            return abs(complex(sp.N(expr))) < 1e-9
        except Exception:
            return False
    import random
    rng = random.Random(7)
    for _ in range(samples):
        sub = {s: sp.Rational(rng.randint(-9, 9), rng.randint(1, 5)) for s in syms}
        try:
            v = complex(sp.N(expr.subs(sub)))
            if abs(v) > 1e-8:
                return False
        except Exception:
            return None
    return True


def cmd_arith(expr, expected):
    lhs, rhs = parse(expr), parse(expected)
    ok = is_zero(lhs - rhs)
    return ok, f"{expr} = {fmt(lhs)} ; mong đợi {fmt(rhs)}"


def cmd_equiv(e1, e2):
    a, b = parse(e1), parse(e2)
    ok = is_zero(a - b)
    return ok, f"{sp.simplify(a)}  vs  {sp.simplify(b)}"


def _relation(text):
    """'2x+3 = 11' -> Eq; 'a+b==48 and a==3b' -> danh sách điều kiện (sympy bool)."""
    text = text.replace("==", "=").replace("≠", "!=")
    parts = [p.strip() for p in re.split(r"\band\b|;", text) if p.strip()]
    rels = []
    for p in parts:
        m = re.match(r"(.+?)(<=|>=|!=|<|>|=)(.+)", p)
        if not m:
            raise ValueError(f"Không nhận ra quan hệ: {p}")
        l, op, r = parse(m.group(1)), m.group(2), parse(m.group(3))
        rels.append({"=": sp.Eq, "!=": sp.Ne, "<": sp.Lt, "<=": sp.Le, ">": sp.Gt, ">=": sp.Ge}[op](l, r))
    return rels


def cmd_solve(relation, var, expected, domain="reals"):
    v = sp.Symbol(var)
    rels = _relation(relation)
    eq = rels[0]
    if isinstance(eq, sp.Eq):
        sols = sp.solve(eq, v, domain=sp.S.Reals if domain == "reals" else sp.S.Complexes)
        if isinstance(sols, dict):
            sols = [sols[v]]
        got = set(sp.nsimplify(s) for s in sols)
    else:
        got = sp.solveset(eq, v, domain=sp.S.Reals)
        return None, f"Bất phương trình: tập nghiệm {got} (so tay với mong đợi {expected})"
    want = set(sp.nsimplify(parse(e)) for e in expected)
    ok = all(any(is_zero(g - w) for g in got) for w in want) and len(got) == len(want)
    return ok, f"nghiệm tìm được {sorted(map(str, got))} ; mong đợi {sorted(map(str, want))}"


def cmd_satisfies(relation, assigns):
    sub = {sp.Symbol(k): parse(v) for k, v in (a.split("=", 1) for a in assigns)}
    rels = _relation(relation)
    results = []
    for r in rels:
        val = r.subs(sub)
        try:
            val = bool(sp.simplify(val))
        except Exception:
            val = None
        results.append((r, val))
    ok = all(v is True for _, v in results)
    return ok, "; ".join(f"{r} -> {v}" for r, v in results)


def cmd_counterexample(claim, var, lo, hi, points=401):
    v = sp.Symbol(var)
    rel = _relation(claim)[0]
    lo, hi = float(parse(lo)), float(parse(hi))
    step = (hi - lo) / (points - 1)
    for i in range(points):
        val = sp.Rational(str(round(lo + i * step, 6)))
        try:
            if not bool(rel.subs(v, val)):
                return False, f"phản ví dụ: {var} = {val}"
        except Exception:
            continue
    return True, f"không tìm thấy phản ví dụ trên [{lo}, {hi}] ({points} điểm)"


_ASSIGN = re.compile(r"^\s*([a-zA-Z_]\w*)\s*=\s*([^=<>!]+)$")


def run_check(expr: str):
    """Trường 'check' trong JSON. Ba dạng:
      'A == B'                     so sánh chính xác (phân số/số thập phân kiểu Việt đều được)
      'x^2-5x+6 = 0 ; x=2'         quan hệ ; gán biến -> thế vào rồi kiểm (như satisfies)
      'a+b==48 and a==3b ; a=36 b=12'
      '36 > 12' / 'isprime(17)'    biểu thức đúng/sai
    """
    expr = str(expr).strip()
    if ";" in expr:
        head, *tail = [t.strip() for t in expr.split(";")]
        assigns = []
        for t in tail:
            assigns += [a for a in re.split(r"[,\s]+", t) if a]
        if all(_ASSIGN.match(a) for a in assigns):
            return cmd_satisfies(head, assigns)
        rels = _relation(expr)
        vals = [bool(sp.simplify(r)) for r in rels]
        return all(vals), f"{expr} -> {vals}"
    if "==" in expr and " and " not in expr:
        l, r = expr.split("==", 1)
        return cmd_arith(l, r)
    if " and " in expr or any(op in expr for op in ("<=", ">=", "!=", "<", ">")):
        rels = _relation(expr)
        vals = [bool(sp.simplify(r)) for r in rels]
        return all(vals), f"{expr} -> {vals}"
    val = parse(expr)
    return bool(val), f"{expr} -> {val}"


def cmd_check_json(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    rows = []
    # đề nhiều mã: kiểm cả nội dung riêng từng mã (variants[code].sections)
    groups = [("", data.get("sections", []))] + [
        (f"Mã {code} · ", v.get("sections", [])) for code, v in (data.get("variants") or {}).items()]
    for tag, sections in groups:
        n = {"Bài": 0, "Câu": 0}
        for sec in sections:
            prefix = "Câu" if sec.get("kind") in ("mcq", "truefalse") else "Bài"
            for p in sec.get("problems", []):
                n[prefix] += 1
                label = tag + (p.get("label") or f"{prefix} {n[prefix]}")
                checks = p.get("check")
                if not checks:
                    rows.append((label, "NONE", "không có trường check"))
                    continue
                for c in (checks if isinstance(checks, list) else [checks]):
                    try:
                        ok, msg = run_check(c)
                        rows.append((label, "PASS" if ok else "FAIL", f"{c}  →  {msg}"))
                    except Exception as e:
                        rows.append((label, "INCONCLUSIVE", f"{c}  →  lỗi: {e}"))
    return rows


# ---------- CLI ----------

def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__); return 2
    as_json = "--json" in argv
    argv = [a for a in argv if a != "--json"]
    cmd, rest = argv[0], argv[1:]

    def opt(name, n=1, default=None):
        if name in rest:
            i = rest.index(name)
            vals = rest[i + 1:i + 1 + n] if n else []
            del rest[i:i + 1 + n]
            return vals if n != 1 else vals[0]
        return default

    def opt_list(name):
        if name in rest:
            i = rest.index(name)
            vals = []
            j = i + 1
            while j < len(rest) and not rest[j].startswith("--"):
                vals.append(rest[j]); j += 1
            del rest[i:j]
            return vals
        return []

    if cmd == "check-json":
        rows = cmd_check_json(rest[0])
        if as_json:
            print(json.dumps([{"label": l, "status": s, "detail": d} for l, s, d in rows], ensure_ascii=False, indent=1))
        else:
            for l, s, d in rows:
                print(f"{s:<12} {l:<10} {d}")
        fails = [r for r in rows if r[1] in ("FAIL", "INCONCLUSIVE")]
        none = [r for r in rows if r[1] == "NONE"]
        print(f"TỔNG: {len(rows) - len(fails) - len(none)} PASS, {len(fails)} FAIL/INCONCLUSIVE, {len(none)} chưa có check")
        return 1 if fails else 0

    try:
        if cmd == "arith":
            ok, msg = cmd_arith(rest[0], rest[1])
        elif cmd == "equiv":
            ok, msg = cmd_equiv(rest[0], rest[1])
        elif cmd == "solve":
            var = opt("--var", default="x"); domain = opt("--domain", default="reals")
            expected = opt_list("--expect")
            ok, msg = cmd_solve(rest[0], var, expected, domain)
        elif cmd == "satisfies":
            assigns = opt_list("--assign")
            ok, msg = cmd_satisfies(rest[0], assigns)
        elif cmd == "counterexample":
            var = opt("--var", default="x"); rng = opt("--range", 2, ["-10", "10"])
            ok, msg = cmd_counterexample(rest[0], var, rng[0], rng[1])
        else:
            print(f"Lệnh không hợp lệ: {cmd}"); return 2
    except Exception as e:
        ok, msg = None, f"lỗi: {e}"
    status = "PASS" if ok else ("FAIL" if ok is False else "INCONCLUSIVE")
    if as_json:
        print(json.dumps({"status": status, "detail": msg}, ensure_ascii=False))
    else:
        print(f"{status}: {msg}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
