"""Training step: ṭawīl verses the prototype recognises and the new table does not. Why?"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent)); sys.path.insert(0, str(HERE.parent.parent.parent / "data" / "3_split"))
from split_corpus import load_split, training_pool
from f import f as prototype_f
from scan import scan, notation, cut
from forms import FORMS

c = load_split(); c = c[c.variant.isna()]
t = training_pool(c); t = t[t.bahr == "طويل"]
T = FORMS["ṭawīl"]
for _, v in t.iterrows():
    try:
        old = "ṭawīl" in prototype_f(v.sadr, v.ajuz)[1]; new = "ṭawīl" in scan(v.sadr, v.ajuz)
    except Exception:
        continue
    if old and not new:
        ns, na = notation(v.sadr), notation(v.ajuz)
        s_ok = bool(cut(ns, T["sadr"])); a_ok = bool(cut(na, T["ajuz"]))
        # does the ṣadr fit if the ʿarūḍ may take any ḍarb form?
        s_any = bool(cut(ns, T["sadr"][:-1] + [T["ajuz"][-1]]))
        old_notes = prototype_f(v.sadr, v.ajuz)[0]
        print(f"ṣadr ok={s_ok} (any ʿarūḍ form={s_any}) ʿaǧuz ok={a_ok} | {v.sadr} # {v.ajuz}")
        print(f"    new: {ns} # {na}\n    old: {old_notes[0]} # {old_notes[1]}")
