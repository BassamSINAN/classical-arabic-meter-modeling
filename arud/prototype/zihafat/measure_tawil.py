"""Compare the ṭawīl of the prototype (f.py) and of the new table (scan.py).

Training step reached: verses recognised, false alarms on the other buḥūr.
Validation: score only, no verse shown.
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parent.parent.parent / "data" / "3_split"))
import pandas as pd  # noqa: E402
from split_corpus import load_split, training_pool  # noqa: E402
from f import f as prototype_f  # noqa: E402
from scan import scan  # noqa: E402


def outcomes(verses):
    rows = []
    for _, v in verses.iterrows():
        try:
            old = "ṭawīl" in prototype_f(v["sadr"], v["ajuz"])[1]
        except Exception:
            old = None
        try:
            new = "ṭawīl" in scan(v["sadr"], v["ajuz"])
        except Exception:
            new = None
        rows.append((v["bahr"] == "طويل", old, new))
    return pd.DataFrame(rows, columns=["is_tawil", "prototype", "new_table"])


def summary(r):
    t = r[r["is_tawil"]]
    o = r[~r["is_tawil"]]
    return pd.DataFrame({
        "ṭawīl verses recognised": [(t[c] == True).sum() for c in ("prototype", "new_table")],
        "of": [len(t)] * 2,
        "% recognised": [round((t[c] == True).mean() * 100, 1) for c in ("prototype", "new_table")],
        "other buḥūr read as ṭawīl": [(o[c] == True).sum() for c in ("prototype", "new_table")],
        "crash": [r[c].isna().sum() for c in ("prototype", "new_table")],
    }, index=["prototype", "new table"])


if __name__ == "__main__":
    corpus = load_split()
    corpus = corpus[corpus["variant"].isna()]
    print("Training step reached:")
    step = outcomes(training_pool(corpus))
    print(summary(step).to_string())
    print("\nValidation (counts only):")
    print(summary(outcomes(corpus[corpus["split"] == "validation"])).to_string())
