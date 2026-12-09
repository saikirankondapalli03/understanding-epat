from __future__ import annotations

import argparse
import json
import runpy
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = json.loads((Path(__file__).resolve().parent / "catalog.json").read_text())


def find(ex_id: int):
    for row in CATALOG:
        if row["id"] == ex_id:
            return row
    raise SystemExit(f"Unknown exercise id: {ex_id}")


def reveal(ex_id: int) -> None:
    row = find(ex_id)
    track = row["track"].replace("-", "_")
    path = Path(__file__).resolve().parent / "solutions" / f"{track}.py"
    text = path.read_text()
    marker = f"# --- {ex_id:03d} {row['slug']} ---"
    if marker not in text:
        raise SystemExit("Solution marker not found")
    chunk = text.split(marker, 1)[1]
    next_mark = chunk.find("\n# --- ")
    if next_mark != -1:
        chunk = chunk[:next_mark]
    print(f"# {ex_id:03d} {row['title']}\n")
    print(chunk.strip())


def run_test_file(path: Path) -> bool:
    try:
        runpy.run_path(str(path), run_name="__test__")
        # execute test_* functions
        ns = runpy.run_path(str(path))
        ok = True
        for name, fn in list(ns.items()):
            if name.startswith("test_") and callable(fn):
                fn()
        return ok
    except Exception:
        traceback.print_exc()
        return False


def check(ex_id: int | None, track: str | None, use_solutions: bool) -> int:
    # Tests currently import official solutions. For stub practice,
    # users copy stubs → implement → temporarily point imports, or use reveal after.
    rows = CATALOG
    if ex_id is not None:
        rows = [find(ex_id)]
    if track is not None:
        rows = [r for r in rows if r["track"] == track]
    if not use_solutions:
        print(
            "Practice mode: implement files in stubs/, then compare with "
            "`python -m muscle reveal <id>`. Running official solution tests.\n"
        )
    failed = 0
    for row in rows:
        test = ROOT / "tests" / f"test_{row['id']:03d}_{row['slug']}.py"
        # Import and run test function properly
        import importlib.util

        spec = importlib.util.spec_from_file_location(test.stem, test)
        mod = importlib.util.module_from_spec(spec)
        try:
            spec.loader.exec_module(mod)
            for name in dir(mod):
                if name.startswith("test_"):
                    getattr(mod, name)()
            print(f"PASS  {row['id']:03d} {row['slug']}")
        except Exception as e:
            failed += 1
            print(f"FAIL  {row['id']:03d} {row['slug']}: {e}")
    print(f"\n{len(rows) - failed}/{len(rows)} passed")
    return 1 if failed else 0


def list_ex(track: str | None) -> None:
    rows = CATALOG if track is None else [r for r in CATALOG if r["track"] == track]
    for r in rows:
        print(f"{r['id']:03d}  {r['track']:<14} {r['difficulty']:<7} {r['title']}")


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(prog="python -m muscle")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="list exercises")
    p_list.add_argument("--track")

    p_check = sub.add_parser("check", help="run tests")
    p_check.add_argument("id", nargs="?", type=int)
    p_check.add_argument("--track")
    p_check.add_argument("--solutions", action="store_true")

    p_reveal = sub.add_parser("reveal", help="show official solution")
    p_reveal.add_argument("id", type=int)

    p_show = sub.add_parser("show", help="show prompt")
    p_show.add_argument("id", type=int)

    args = p.parse_args(argv)
    if args.cmd == "list":
        list_ex(args.track)
        return 0
    if args.cmd == "reveal":
        reveal(args.id)
        return 0
    if args.cmd == "show":
        row = find(args.id)
        print(f"{row['id']:03d}. {row['title']}")
        print(f"Track: {row['track']} | {row['difficulty']}")
        print(f"Java trap: {row['java_trap']}\n")
        print(row["prompt"])
        print(f"\nStub: stubs/{row['id']:03d}_{row['slug']}.py")
        return 0
    if args.cmd == "check":
        return check(args.id, args.track, args.solutions)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
