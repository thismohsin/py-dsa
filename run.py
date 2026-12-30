#!/usr/bin/env python3
"""
LeetCode runner.

Usage:
  python run.py two_pointers/0001_two_sum   # run one problem
  python run.py two_pointers                # run all in pattern
  python run.py --all                       # run all problems
  python run.py --progress                  # show completion table
"""
import sys
import os
import json
import importlib.util
import glob

ROOT = os.path.dirname(os.path.abspath(__file__))
PATTERNS_DIR = os.path.join(ROOT, "patterns")
PROGRESS_FILE = os.path.join(ROOT, "progress.json")

RESET = "\033[0m"
GREEN = "\033[32m"
RED   = "\033[31m"
YELLOW = "\033[33m"
BOLD  = "\033[1m"
DIM   = "\033[2m"
CYAN  = "\033[36m"

PATTERNS = [
    "sliding_window",
    "two_pointers",
    "binary_search",
    "stack",
    "strings",
    "greedy",
    "bfs_dfs",
    "dynamic_programming",
    "backtracking",
    "heap",
    "intervals",
]


def _load_module(filepath):
    spec = importlib.util.spec_from_file_location("solution", filepath)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _run_file(filepath):
    mod = _load_module(filepath)
    if not hasattr(mod, "Solution") or not hasattr(mod, "test_cases"):
        print(f"  {DIM}skipping {filepath} (no Solution/test_cases){RESET}")
        return None
    from patterns._runner import run_tests
    # derive key: "two_pointers/0001_two_sum"
    rel = os.path.relpath(filepath, PATTERNS_DIR)
    key = rel.replace(os.sep, "/").replace(".py", "")
    return run_tests(mod.Solution, mod.test_cases, problem_key=key)


def _problem_files(pattern=None):
    if pattern:
        return sorted(glob.glob(os.path.join(PATTERNS_DIR, pattern, "0*.py")))
    files = []
    for p in PATTERNS:
        files.extend(sorted(glob.glob(os.path.join(PATTERNS_DIR, p, "0*.py"))))
    return files


def _show_progress():
    if not os.path.exists(PROGRESS_FILE):
        print("No runs recorded yet.")
        return

    with open(PROGRESS_FILE) as f:
        data = json.load(f)

    by_pattern = {}
    for key, info in data.items():
        parts = key.split("/")
        pat = parts[0] if len(parts) > 1 else "unknown"
        by_pattern.setdefault(pat, []).append((key, info))

    print(f"\n{BOLD}{'─'*60}{RESET}")
    print(f"{BOLD}  LeetCode Progress{RESET}")
    print(f"{BOLD}{'─'*60}{RESET}")

    total_p = total_t = 0
    for pat in PATTERNS:
        problems = by_pattern.get(pat, [])
        if not problems:
            continue
        p = sum(i["passed"] for _, i in problems)
        t = sum(i["total"]  for _, i in problems)
        total_p += p
        total_t += t
        pct = int(100 * p / t) if t else 0
        bar_filled = pct // 5
        bar = "█" * bar_filled + "░" * (20 - bar_filled)
        color = GREEN if pct == 100 else YELLOW if pct > 0 else RED
        print(f"  {pat:<24} {color}{bar}{RESET}  {p}/{t}  ({pct}%)")
        for key, info in problems:
            status = info["status"]
            icon = f"{GREEN}✓{RESET}" if status == "passed" else f"{RED}✗{RESET}"
            name = key.split("/")[-1]
            print(f"    {icon}  {DIM}{name}{RESET}  {info['passed']}/{info['total']}")

    print(f"{BOLD}{'─'*60}{RESET}")
    overall = int(100 * total_p / total_t) if total_t else 0
    color = GREEN if overall == 100 else YELLOW if overall > 0 else RED
    print(f"  {BOLD}Total{RESET}  {color}{total_p}/{total_t} tests ({overall}%){RESET}\n")


def main():
    args = sys.argv[1:]

    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return

    if args[0] == "--progress":
        _show_progress()
        return

    if args[0] == "--all":
        files = _problem_files()
        if not files:
            print("No problem files found.")
            return
        ok = all(_run_file(f) for f in files)
        sys.exit(0 if ok else 1)

    target = args[0].rstrip("/")

    # Pattern only: e.g. "two_pointers"
    if target in PATTERNS:
        files = _problem_files(target)
        if not files:
            print(f"No problems in pattern '{target}' yet.")
            return
        ok = all(_run_file(f) for f in files)
        sys.exit(0 if ok else 1)

    # Specific problem: "two_pointers/0001_two_sum" (with or without .py)
    target = target.replace("/", os.sep)
    if not target.endswith(".py"):
        target += ".py"
    filepath = os.path.join(PATTERNS_DIR, target)
    if not os.path.exists(filepath):
        print(f"Problem not found: {filepath}")
        sys.exit(1)
    ok = _run_file(filepath)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
