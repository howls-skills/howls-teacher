#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Master QA Test Runner for teacher-doc-unify (howls-teacher-skills v3.0.0).

Usage:
  python runner.py
  HOWLS_PY=/path/to/python python howls-teacher-skills/tests/qa/runner.py
"""

import sys
from pathlib import Path

# Ensure qa package is in sys.path
qa_dir = Path(__file__).resolve().parent
if str(qa_dir.parent) not in sys.path:
    sys.path.insert(0, str(qa_dir.parent))

from qa.common import QAContext, HOWLS_PY
from qa.test_ac1 import run_ac1_tests
from qa.test_ac2_3 import run_ac2_3_tests
from qa.test_ac4_5 import run_ac4_5_tests
from qa.test_ac6_7 import run_ac6_7_tests
from qa.test_ac8 import run_ac8_tests
from qa.test_ac9_10 import run_ac9_10_tests

EXPECTED_ACS = [
    # US-1
    "AC-1.1", "AC-1.2", "AC-1.3", "AC-1.4", "AC-1.5", "AC-1.6", "AC-1.7", "AC-1.8", "AC-1.9", "AC-1.10",
    # US-2
    "AC-2.1", "AC-2.2", "AC-2.3", "AC-2.4", "AC-2.5",
    # US-3
    "AC-3.1", "AC-3.2", "AC-3.3", "AC-3.4", "AC-3.5",
    # US-4
    "AC-4.1", "AC-4.2", "AC-4.3", "AC-4.4",
    # US-5
    "AC-5.1", "AC-5.2", "AC-5.3", "AC-5.4", "AC-5.5",
    # US-6
    "AC-6.1", "AC-6.2", "AC-6.3",
    # US-7
    "AC-7.1", "AC-7.2", "AC-7.3",
    # US-8
    "AC-8.1", "AC-8.2", "AC-8.3", "AC-8.4", "AC-8.5", "AC-8.6",
    # US-9
    "AC-9.1", "AC-9.2", "AC-9.3", "AC-9.4",
    # US-10
    "AC-10.1", "AC-10.2", "AC-10.3", "AC-10.4", "AC-10.5", "AC-10.6",
]


def main():
    print("================================================================================")
    print(" QA TEST SUITE — teacher-doc-unify (howls-teacher-skills v3.0.0)")
    print(f" Python Interpreter (HOWLS_PY): {HOWLS_PY}")
    print("================================================================================")

    ctx = QAContext(keep_temp=False)
    print("\n--- Running US-1 tests (AC-1.1 ... AC-1.10) ---")
    try:
        run_ac1_tests(ctx)
    except Exception as exc:
        print(f"Error in US-1 tests: {exc}", file=sys.stderr)

    print("\n--- Running US-2 & US-3 tests (AC-2.1 ... AC-2.5, AC-3.1 ... AC-3.5) ---")
    try:
        run_ac2_3_tests(ctx)
    except Exception as exc:
        print(f"Error in US-2/3 tests: {exc}", file=sys.stderr)

    print("\n--- Running US-4 & US-5 tests (AC-4.1 ... AC-4.4, AC-5.1 ... AC-5.5) ---")
    try:
        run_ac4_5_tests(ctx)
    except Exception as exc:
        print(f"Error in US-4/5 tests: {exc}", file=sys.stderr)

    print("\n--- Running US-6 & US-7 tests (AC-6.1 ... AC-6.3, AC-7.1 ... AC-7.3) ---")
    try:
        run_ac6_7_tests(ctx)
    except Exception as exc:
        print(f"Error in US-6/7 tests: {exc}", file=sys.stderr)

    print("\n--- Running US-8 tests (AC-8.1 ... AC-8.6) ---")
    try:
        run_ac8_tests(ctx)
    except Exception as exc:
        print(f"Error in US-8 tests: {exc}", file=sys.stderr)

    print("\n--- Running US-9 & US-10 tests (AC-9.1 ... AC-9.4, AC-10.1 ... AC-10.6) ---")
    try:
        run_ac9_10_tests(ctx)
    except Exception as exc:
        print(f"Error in US-9/10 tests: {exc}", file=sys.stderr)

    # Fill any missing ACs
    for ac in EXPECTED_ACS:
        if ac not in ctx.results:
            ctx.record(ac, False, "Not executed", "Test case was not invoked")

    # Print results
    print("\n================================================================================")
    print(" TEST RESULTS SUMMARY (51 ACs)")
    print("================================================================================")
    pass_count = 0
    pending_count = 0
    fail_count = 0

    for ac in EXPECTED_ACS:
        info = ctx.results[ac]
        status = info["status"]
        desc = info["desc"]
        details = info.get("details", "")
        if status == "PASS":
            pass_count += 1
            print(f"  [{status}] {ac}: {desc}")
        elif status == "PENDING":
            pending_count += 1
            detail_str = f" | {details}" if details else ""
            print(f"  [{status}] {ac}: {desc}{detail_str}")
        else:
            fail_count += 1
            detail_str = f" | {details}" if details else ""
            print(f"  [{status}] {ac}: {desc}{detail_str}")

    print("--------------------------------------------------------------------------------")
    print(f" Total ACs: {len(EXPECTED_ACS)} | PASS: {pass_count} | PENDING: {pending_count} | FAIL: {fail_count}")
    print("================================================================================")

    ctx.cleanup()
    sys.exit(0 if fail_count == 0 else 1)


if __name__ == "__main__":
    main()
