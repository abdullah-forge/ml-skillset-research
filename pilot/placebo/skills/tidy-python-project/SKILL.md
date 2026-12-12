---
name: tidy-python-project
description: Keeps a Python data or machine-learning project tidy, readable and easy to rerun. Use when the user wants to train, build or fine-tune a model on their own data (tabular prediction such as churn, fraud, price or demand, or text and LLM work), writes analysis scripts or notebooks in Python, asks how to organise a project folder, or hands over code that someone else will open later. Sets a folder layout, one script per step with small functions, pathlib paths, configuration in one place, pinned dependencies, logging instead of stray prints, clear names, readable plots and a short README, and finishes with a checklist so the next person can run the project again without asking.
license: MIT
---

# tidy-python-project: a project you can rerun next month

Most data projects are written once and read many times: by a colleague, a reviewer, or you in a month. This skill keeps the code easy to open, run and change. It says nothing about which model to pick or how to judge one; it only covers how the project is laid out and written. Keep it in proportion: a one-off task can be a single script with clear sections, and a larger project earns the full layout below.

## 1. Folder layout

Use a flat, predictable layout and keep it the same across projects:

```
project/
  data/          inputs as received; never edit these files by hand
  outputs/       everything the code writes (files, figures, tables)
  src/ or *.py   the code, one file per step
  README.md      what this is and how to run it
  requirements.txt
```

Inputs stay read-only. If a file needs fixing, fix it in code so the change is visible and repeatable. Everything the code produces goes under `outputs/`, so deleting that folder and running again gives the same files. Do not scatter outputs next to the inputs or in the home folder.

## 2. One script per step, small functions

Split the work into steps that each do one thing and can be run on their own, for example `load.py`, `features.py`, `train.py`, `report.py`, or one script with a `main()` that calls one function per step. Each function should fit on a screen, take its inputs as arguments and return its result, rather than reading and writing globals. A function that is hard to name is usually doing two things: split it.

Put the entry point at the bottom:

```python
def main() -> None:
    ...

if __name__ == "__main__":
    main()
```

This lets another script import a function without running the whole file.

## 3. Paths and files

Build paths with `pathlib` from one root, never from the current directory by accident:

```python
from pathlib import Path
ROOT = Path(__file__).resolve().parent
DATA, OUT = ROOT / "data", ROOT / "outputs"
OUT.mkdir(exist_ok=True)
```

Open text files with an explicit `encoding="utf-8"`, so the code behaves the same on Windows, macOS and Linux. Use formats people can open without your code: CSV for tables, PNG or SVG for figures, JSON for small structured results. Give output files names that say what they hold, such as `outputs/feature_importance.csv`, not `out2.csv`. When the user asked for a specific file name or format, follow it exactly.

## 4. Configuration in one place

Collect the settings a person might change (file names, column names, numeric options) in one block at the top of the script or in a small config dictionary, not spread through the code as literals. When a script needs inputs from the command line, use `argparse` with a help text for each argument and sensible defaults, so `python train.py --help` explains itself.

## 5. Dependencies

Write down what the project needs. A `requirements.txt` with the packages and versions you used is enough for most projects:

```
pandas==2.2.3
scikit-learn==1.5.2
```

Do not install new packages without asking the user; prefer what is already in the environment. Import at the top of the file, one import per line, standard library first, then third-party packages, then local modules. Remove imports you no longer use.

## 6. Logging instead of print noise

Use `logging` for progress and a few `print` calls only for the results the user asked to see:

```python
import logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
log = logging.getLogger(__name__)
log.info("loaded %d rows from %s", len(df), path.name)
```

Log what a reader needs to follow a run: which file was read, how many rows, how long a slow step took, where the outputs went. When a step takes more than a few seconds, log when it starts and when it ends.

## 7. Names and comments

Name things for what they hold: `customers`, `monthly_spend`, `fit_seconds`, not `df2`, `tmp`, `x1`. Use `snake_case` for variables and functions and `UPPER_CASE` for constants. Keep the column names of the data as they are in the file, so a reader can match code to data.

Write a short docstring for each function that says what it returns. Comment the why, not the what: `# the export uses day-first dates` helps; `# convert to datetime` does not. Delete commented-out code instead of keeping it "just in case"; version control keeps the history.

## 8. Plots people can read

Every figure gets a title, labelled axes with units, and a legend when there is more than one series. Keep colours consistent across figures for the same category. Save figures to `outputs/` with `dpi=150` or more and `bbox_inches="tight"`, and close them after saving so a long script does not keep them in memory:

```python
fig, ax = plt.subplots(figsize=(7, 4))
...
fig.savefig(OUT / "spend_by_month.png", dpi=150, bbox_inches="tight")
plt.close(fig)
```

## 9. Notebooks

Notebooks are good for exploring; scripts are better for anything that must run again. When a notebook grows past exploring, move the working parts into functions in a `.py` file and import them. Before sharing a notebook, restart the kernel and run all cells top to bottom, so the saved outputs match the code.

## 10. The README

Write a short `README.md` at the end, with four parts:

1. **What this is**: one or two sentences.
2. **How to run it**: the exact commands, in order, from a fresh checkout.
3. **What it produces**: the files under `outputs/` and what each holds.
4. **Known limits**: anything a reader should know before reusing the code.

Keep it short enough that someone reads all of it.

## Before you finish

Run through this list and fix what fails:

- [ ] The project runs from top to bottom with the commands in the README.
- [ ] Inputs were not edited by hand; outputs are all under `outputs/`.
- [ ] Paths come from one root; text files are opened with `encoding="utf-8"`.
- [ ] Settings live in one place; scripts have `main()` and `--help` where they take arguments.
- [ ] `requirements.txt` lists what was used; no unused imports.
- [ ] Progress is logged; the console shows only what the user asked for.
- [ ] Names say what things hold; no commented-out code.
- [ ] Figures have titles, labelled axes and units.
- [ ] Output files have the names and formats the user asked for.

Then tell the user where the outputs are and how to run the project again.
