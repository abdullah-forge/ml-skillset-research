"""Freeze the Leak Zoo A/B for pre-registration (commit-reveal).

`python freeze.py --claude PATH_TO_CLAUDE --pack PATH_TO_NOVIBES_CLONE` writes FREEZE.txt: the novibes commit,
the Claude Code version, and a sha256 for every file that decides a result: the pilot's code, every task file
(the hidden labels included), reference.json (the careful AUCs the grader measures clean runs against) and the
placebo plugin. It prints the sha256 of FREEZE.txt. Publish that hash
before the full runs (the commit); after them, publish FREEZE.txt with the code and the tasks (the reveal), so
anyone can check that nothing changed in between. Hashes count every line ending as LF, so a Windows and a
Linux checkout, or a rebuild of the tasks with make_tasks.py, give the same numbers.

`python freeze.py --check [--claude PATH] [--pack PATH]` lists what differs from FREEZE.txt. run.py runs the
same check before any run while FREEZE.txt exists: a changed file or novibes commit stops it, a new Claude
Code version only warns (each run records the version it used).
"""
import argparse
import hashlib
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FREEZE = HERE / "FREEZE.txt"


def sha(data: bytes) -> str:
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()


def files() -> dict[str, str]:
    """sha256 by path for the pilot's code, reference.json, every task file and the placebo plugin."""
    if not (HERE / "reference.json").exists():
        sys.exit("reference.json is missing: the grader needs it; run selfcheck.py --write-reference")
    found = [*HERE.glob("*.py"), HERE / "reference.json", *(HERE / "tasks").rglob("*"),
             *(HERE / "placebo").rglob("*")]
    return {p.relative_to(HERE).as_posix(): sha(p.read_bytes()) for p in sorted(found) if p.is_file()}


def novibes(pack) -> str:
    return subprocess.run(["git", "-C", str(pack), "rev-parse", "HEAD"], capture_output=True, text=True,
                          check=True).stdout.strip()


def version(claude) -> str:
    return subprocess.run([claude, "--version"], capture_output=True, text=True, check=True).stdout.split()[0]


def check(claude=None, pack=None) -> tuple[list[str], list[str]]:
    """Compare with FREEZE.txt. Returns (changes that void the freeze, warnings)."""
    lines = FREEZE.read_text(encoding="utf-8").splitlines()
    meta = dict(line.split(" ", 1) for line in lines[:2])
    want = {p: h for h, p in (line.split("  ", 1) for line in lines[2:])}
    have = files()
    changed = [f"{p}: {'new' if p not in want else 'gone' if p not in have else 'changed'}"
               for p in sorted(want.keys() | have.keys()) if want.get(p) != have.get(p)]
    if pack and (at := novibes(pack)) != meta["novibes"]:
        changed.append(f"novibes is at {at[:7]}, frozen at {meta['novibes'][:7]}")
    warn = []
    if claude and (at := version(claude)) != meta["claude-code"]:
        warn.append(f"Claude Code is {at}, frozen at {meta['claude-code']}")
    return changed, warn


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="compare with FREEZE.txt instead of writing it")
    ap.add_argument("--claude", help="path to the claude executable the runs will use")
    ap.add_argument("--pack", help="novibes git clone the runs will use (its HEAD commit)")
    args = ap.parse_args()
    if args.check:
        changed, warn = check(args.claude, args.pack)
        print("\n".join([*(f"WARNING: {w}" for w in warn), *(f"CHANGED: {c}" for c in changed)]
                        or ["FREEZE.txt holds"]))
        print(f"sha256 of FREEZE.txt: {sha(FREEZE.read_bytes())}")
        return int(bool(changed))
    if not (args.claude and args.pack):
        sys.exit("freezing needs --claude and --pack")
    if FREEZE.exists():
        sys.exit("FREEZE.txt exists: a pre-registration is frozen once. If its hash was never published, delete "
                 "it and freeze again; if it was, the published hash is the one that counts")
    have = files()
    text = (f"novibes {novibes(args.pack)}\nclaude-code {version(args.claude)}\n"
            + "".join(f"{h}  {p}\n" for p, h in have.items()))
    FREEZE.write_bytes(text.encode("utf-8"))
    print(f"FREEZE.txt: {len(have)} files, {text.splitlines()[0]}, {text.splitlines()[1]}")
    print(f"sha256 of FREEZE.txt (publish this before the runs): {sha(text.encode('utf-8'))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
