import json
import time
import sys
import os
from datetime import datetime

PROGRESS_FILE = os.path.join(os.path.dirname(__file__), "..", "progress.json")

RESET = "\033[0m"
GREEN = "\033[32m"
RED   = "\033[31m"
BOLD  = "\033[1m"
DIM   = "\033[2m"
CYAN  = "\033[36m"


def _load_progress():
    if os.path.exists(PROGRESS_FILE):
        with open(PROGRESS_FILE) as f:
            return json.load(f)
    return {}


def _save_progress(key, passed, total):
    data = _load_progress()
    data[key] = {
        "status": "passed" if passed == total else "partial" if passed > 0 else "failed",
        "passed": passed,
        "total": total,
        "last_run": datetime.utcnow().isoformat(),
    }
    with open(PROGRESS_FILE, "w") as f:
        json.dump(data, f, indent=2)


def run_tests(solution_class, test_cases, problem_key=None):
    sol = solution_class()
    method = _find_method(sol)

    print(f"\n{BOLD}{CYAN}{'─'*55}{RESET}")
    print(f"{BOLD}  {solution_class.__module__}{RESET}")
    print(f"{BOLD}{CYAN}{'─'*55}{RESET}")

    passed = 0
    for i, case in enumerate(test_cases, 1):
        inp = case["input"]
        expected = case["expected"]

        args = inp if isinstance(inp, tuple) else (inp,)

        t0 = time.perf_counter()
        try:
            result = method(*args)
            elapsed = (time.perf_counter() - t0) * 1000
            ok = _equal(result, expected)
        except Exception as e:
            elapsed = (time.perf_counter() - t0) * 1000
            ok = False
            result = f"ERROR: {e}"

        status = f"{GREEN}PASS{RESET}" if ok else f"{RED}FAIL{RESET}"
        timing = f"{DIM}{elapsed:.2f}ms{RESET}"
        print(f"  [{status}]  case {i:>2}  {timing}")

        if not ok:
            print(f"          expected: {expected}")
            print(f"          got:      {result}")

        if ok:
            passed += 1

    total = len(test_cases)
    color = GREEN if passed == total else RED
    print(f"{BOLD}{CYAN}{'─'*55}{RESET}")
    print(f"  {color}{BOLD}{passed}/{total} passed{RESET}\n")

    if problem_key is None:
        frame = sys._getframe(1)
        mod = frame.f_globals.get("__file__", "")
        problem_key = _key_from_path(mod)

    if problem_key:
        _save_progress(problem_key, passed, total)

    return passed == total


def _find_method(sol):
    public = [
        m for m in dir(sol)
        if not m.startswith("_") and callable(getattr(sol, m))
    ]
    if not public:
        raise ValueError("Solution class has no public methods")
    return getattr(sol, public[0])


def _equal(a, b):
    if isinstance(a, list) and isinstance(b, list):
        return sorted(a) == sorted(b)
    return a == b


def _key_from_path(path):
    parts = os.path.normpath(path).split(os.sep)
    try:
        idx = parts.index("patterns")
        return "/".join(parts[idx + 1:]).replace(".py", "")
    except ValueError:
        return None
