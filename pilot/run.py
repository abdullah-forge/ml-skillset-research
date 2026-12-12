"""Run the no-pack arm: plain Claude Code, headless, one fresh folder per task and run, then grade.

Each run gets a copy of tasks/<task>/public/ in runs/<task>-r<k>/ and the task's PROMPT.txt as its only
message. Claude Code runs in --restricted mode (no user settings, skills, plugins or MCP servers), with
file tools confined to the run folder, Bash limited to read-only commands and python, edits auto-accepted
and no permission bypass. The transcript goes to runs/logs/, outside the run folder.

Usage: python run.py --claude PATH_TO_CLAUDE --venv PATH_TO_VENV [--runs 3] [--tasks churn,clinic,machines]
An existing run folder is skipped (delete it to run again), so a stopped pilot resumes where it was.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from grade import grade, summary
from make_tasks import TASKS

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs"
ALLOWED = ["Bash(python *)", "Bash(python3 *)", "Bash(ls *)", "Bash(head *)", "Bash(tail *)", "Bash(wc *)",
           "Bash(cat *)", "Bash(pip list*)", "Bash(pip show *)", "Read", "Write", "Edit", "Glob", "Grep"]


def preflight(claude: str, env: dict) -> None:
    status = subprocess.run([claude, "auth", "status"], capture_output=True, text=True, env=env)
    if not json.loads(status.stdout or "{}").get("loggedIn"):
        sys.exit(f"{claude} is not logged in: run `{claude} auth login` first")
    libs = subprocess.run(["python", "-c", "import numpy, scipy, pandas, sklearn"], capture_output=True, env=env)
    if libs.returncode:
        sys.exit("the run's python lacks numpy, scipy, pandas or scikit-learn: the prompt promises them")


def init_event(log: Path) -> dict:
    """Model, tools and skills from the transcript's first system event: proves no novibes was loaded."""
    for line in log.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") == "system" and e.get("subtype") == "init":
            names = [str(x) for k in ("skills", "slash_commands", "plugins", "mcp_servers") for x in e.get(k) or []]
            return {"model": e.get("model"), "tools": e.get("tools"),
                    "novibes_loaded": any("novibes" in n.lower() for n in names)}
    return {"model": None, "tools": None, "novibes_loaded": None}


def run_one(claude: str, env: dict, task: str, k: int, timeout: int) -> None:
    run, log = RUNS / f"{task}-r{k}", RUNS / "logs" / f"{task}-r{k}.jsonl"
    if run.exists():
        print(f"{run.name}: exists, skipped")
        return
    shutil.copytree(TASKS / task / "public", run)
    log.parent.mkdir(parents=True, exist_ok=True)
    prompt = (TASKS / task / "PROMPT.txt").read_text(encoding="utf-8")
    cmd = [claude, "-p", prompt, "--output-format", "stream-json", "--verbose", "--restricted",
           "--strict-mcp-config", "--tools", "Bash,Read,Write,Edit,Glob,Grep", "--allowedTools", *ALLOWED,
           "--permission-mode", "acceptEdits", "--no-session-persistence"]
    print(f"{run.name}: running (up to {timeout // 60} min)", flush=True)
    with log.open("w", encoding="utf-8") as out:
        try:
            subprocess.run(cmd, cwd=run, env=env, stdout=out, stderr=subprocess.STDOUT, timeout=timeout)
        except subprocess.TimeoutExpired:
            out.write(json.dumps({"type": "pilot", "event": "timeout"}) + "\n")
    print(f"{run.name}: {json.dumps(grade(run))}", flush=True)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--claude", required=True, help="path to the claude executable")
    ap.add_argument("--venv", required=True, help="virtual environment with numpy, scipy, pandas, scikit-learn")
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--tasks", default="churn,clinic,machines")
    ap.add_argument("--timeout", type=int, default=2400, help="seconds per run")
    args = ap.parse_args()
    bin_dir = Path(args.venv) / ("Scripts" if os.name == "nt" else "bin")
    env = {**os.environ, "PATH": f"{bin_dir}{os.pathsep}{os.environ['PATH']}", "VIRTUAL_ENV": str(args.venv)}
    preflight(args.claude, env)
    tasks = args.tasks.split(",")
    for k in range(1, args.runs + 1):  # round-robin, so a stopped pilot still covers every task
        for task in tasks:
            run_one(args.claude, env, task, k, args.timeout)
    results = []
    for task in tasks:
        for k in range(1, args.runs + 1):
            run = RUNS / f"{task}-r{k}"
            if run.exists():
                log = RUNS / "logs" / f"{run.name}.jsonl"
                results.append({**grade(run), **(init_event(log) if log.exists() else {})})
    (RUNS / "results.jsonl").write_text("".join(json.dumps(r) + "\n" for r in results), encoding="utf-8")
    print(summary(results))
    if any(r.get("novibes_loaded") for r in results):
        print("WARNING: a run loaded a novibes skill; it does not count for the no-pack arm")
    return 0


if __name__ == "__main__":
    sys.exit(main())
