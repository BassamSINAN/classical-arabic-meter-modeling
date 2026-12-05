# Rescue rules of the kitāba (experimental)

Rules tried only when f recognises no baḥr. They are not part of the kitāba
itself: `kitaba.py` and `maqati.py` are unchanged, and f alone gives the same
answers as before. **Experimental: it is not yet decided whether these rules
stay.**

- `sukun_trap.py`: the *sukūn trap*. A letter without mark looks sākin, but if
  it stands right before a sākin letter (or a šadda), it must carry a vowel
  (وَسوَّدَ: the س). The rule gives it one.
- `count_rescued.py`: how many verses the rule rescues on the training step
  reached, and its effect on the validation (counts only).
