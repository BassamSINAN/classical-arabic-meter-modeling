"""How many verses the sukūn trap rule rescues, on the training step reached (and the validation score).

Usage: python count_rescued.py   (needs data/3_split/ashaar_split.parquet)
Only counts are printed: no verse of validation is shown.
"""
import pathlib
import sys

import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent.parent.parent / "data" / "3_split"))
from split_corpus import load_split, training_pool  # noqa: E402
from sukun_trap import f_with_rescue  # noqa: E402

NAMES = {"طويل": "ṭawīl", "بسيط": "basīṭ", "كامل": "kāmil", "وافر": "wāfir"}


def outcomes(verses):
    """One outcome per verse: recognised by f, rescued by the rule, wrong baḥr, false alarm..."""
    rows = []
    for _, verse in verses.iterrows():
        try:
            found, rescued = f_with_rescue(verse["sadr"], verse["ajuz"])
        except Exception:                               # a known bug of the kitāba (P3)
            rows.append((verse["bahr"], "crash"))
            continue
        expected = NAMES.get(verse["bahr"])
        if expected is None:
            outcome = "false alarm" if found else "other baḥr"
        elif expected in found:
            outcome = "rescued by the sukūn trap" if rescued else "recognised by f"
        else:
            outcome = "wrong baḥr" if found else "not recognised"
        if rescued and outcome in ("false alarm", "wrong baḥr"):
            outcome += " (after the sukūn trap)"
        rows.append((verse["bahr"], outcome))
    return pd.DataFrame(rows, columns=["bahr", "outcome"])


if __name__ == "__main__":
    corpus = load_split()
    corpus = corpus[corpus["variant"].isna()]
    step = outcomes(training_pool(corpus))
    print("Training step reached:")
    table = pd.crosstab(step["outcome"], step["bahr"])
    table["total"] = table.sum(axis=1)
    print(table.to_string())
    validation = outcomes(corpus[corpus["split"] == "validation"])
    print("\nValidation (counts only):")
    print(validation["outcome"].value_counts().to_string())
