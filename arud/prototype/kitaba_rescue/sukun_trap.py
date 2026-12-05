"""The sukūn trap: a rescue rule of the kitāba, tried only when f recognises no baḥr.

EXPERIMENTAL: pushed to observe its effect; it is not yet decided whether it stays.

The trap: a letter written without any mark looks like a sākin letter (f reads it
with a sukūn by default), but it is not meant to be one. Arabic never lets two
sākin letters follow each other inside a word, so a letter without mark right
before a sākin letter (or before the first half of a šadda) must carry a vowel:

    وَسوَّدَ  -> kitāba وَسوْوَدَ   : the س is before وْ, so it carries a vowel (سَوَّدَ)
    من القُبِّ -> kitāba منلْقُبْبِ : the ن is before لْ, so it carries a vowel (مِنَ الْ)

The rule works on the words of the kitāba, so the words joined by the hamzat
al-waṣl are covered too. It is not applied to the last word of the hemistich,
where the pause allows two sākin letters. The vowel added is a placeholder: the
rule only says that the letter is mutaḥarrik, not which vowel it carries, and
the meter needs no more.

kitaba() and maqati() are not changed: the rule is applied after the kitāba, and
only by f_with_rescue, when f alone finds nothing.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from kitaba import FATHA, SUKUN, cut_word_into_letters, join_letters_into_word, kitaba  # noqa: E402
from maqati import maqati  # noqa: E402
from f import BUHUR, match  # noqa: E402

EXPERIMENTAL = True            # not yet decided whether the rule is kept
VOWEL_UNKNOWN = FATHA          # placeholder: "this letter carries a vowel"
LONG = "اآىوي"                 # letters left alone: long vowels (or their carriers)


def sukun_trap(kitaba_text):
    """Give a vowel to a letter without mark right before a sākin letter (kitāba text)."""
    words = kitaba_text.split()
    out = []
    for k, word in enumerate(words):
        items = cut_word_into_letters(word)
        if k < len(words) - 1:                         # last word: pause, left as it is
            for i in range(len(items) - 1):
                letter, marks = items[i]
                if not marks and letter not in LONG and SUKUN in items[i + 1][1]:
                    items[i][1] = VOWEL_UNKNOWN
        out.append(join_letters_into_word(items))
    return " ".join(out)


def buhur_found(sadr, ajuz, rescue=False):
    """The buḥūr whose miftāḥ fits both hemistichs, with or without the sukūn trap rule."""
    notes = []
    for hemistich in (sadr, ajuz):
        text = kitaba(hemistich)
        notes.append(maqati(sukun_trap(text) if rescue else text))
    return {bahr for bahr, feet in BUHUR.items() if all(match(n, feet) for n in notes)}


def f_with_rescue(sadr, ajuz):
    """f, then the sukūn trap rule only if f finds no baḥr. Returns (buḥūr found, rescued)."""
    found = buhur_found(sadr, ajuz)
    if found:
        return found, False
    found = buhur_found(sadr, ajuz, rescue=True)
    return found, bool(found)


if __name__ == "__main__":
    for hemistich in ["وَسوَّدَ مُبيضَّ اللِّحى غَيرَ هائِبِ", "أَغرَّ من القُبِّ العِتاقِ مُجَجَّلٍ"]:
        text = kitaba(hemistich)
        print(hemistich)
        print("  kitāba:      ", text, "   ", maqati(text))
        print("  sukūn trap:  ", sukun_trap(text), "   ", maqati(sukun_trap(text)))
