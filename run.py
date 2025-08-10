"""Run from the portfolio root."""
import argparse
import importlib
import json
import os
from pathlib import Path

os.environ.setdefault("MPLCONFIGDIR", str(Path(".cache").resolve()))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("study", nargs="?", choices=[p.parent.name for p in Path("studies").glob("*/__init__.py")])
    args = parser.parse_args()
    Path("results").mkdir(exist_ok=True)
    for file in sorted(Path("studies").glob("*/__init__.py")):
        name = file.parent.name
        if args.study and name != args.study:
            continue
        fig = plt.figure(figsize=(7, 3.6), layout="constrained")
        results = importlib.import_module("studies."+name).run(fig)
        fig.savefig(f"results/{name}.png", dpi=180)
        plt.close(fig)
        Path(f"results/{name}.json").write_text(json.dumps(results, indent=2, allow_nan=False)+"\n")
        print(name, {k: v for k, v in results.items() if k not in ("windows", "plans")})


if __name__ == "__main__":
    main()
