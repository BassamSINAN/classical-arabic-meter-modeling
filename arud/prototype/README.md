# Prototype of f (exploration)

First prototype of the scansion function `f`, following the chain of the
thesis (chapter 2): kitāba ʿarūḍiyya → maqāṭiʿ → tafāʿīl → baḥr.

- `kitaba.py`: prosodic spelling, as an ordered list of independent rules (hidden alif,
  article, šadda, tanwīn, hamzat al-waṣl, ṣila, išbāʿ, ...). Each rule has examples that
  serve as tests: `python kitaba.py` runs them.
- `maqati.py`: split into long (`-`) and short (`ن`) syllables.
- `f.py`: recognise the tafāʿīl (with ziḥāfāt) and the baḥr, for ṭawīl, basīṭ, kāmil, wāfir.
- `evaluate.py`: run `f` on 40 random ṭawīl and basīṭ verses of the clean corpus.

Status: exploration, not validated. 112 of 160 verses recognised (70%) on
seeds 0–3 of `evaluate.py`; failures come from missing vowels in the text, some label errors in
Ashaar, and kitāba rules not yet written. Ziḥāfāt are accepted at any position.

`kitaba_rescue/` holds rescue rules tried only when f recognises no baḥr
(experimental, not yet decided whether they stay): for now, the *sukūn trap*
(`sukun_trap.py`) and a script counting the verses it rescues
(`count_rescued.py`).
