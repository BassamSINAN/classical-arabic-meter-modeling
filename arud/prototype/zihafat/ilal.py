"""ʿIlal: changes of the end of the last foot (ʿarūḍ or ḍarb), as operations on its
Khalilian notation (al-Hāšimī, *Mīzān al-ḏahab*, المقدمة السادسة والسابعة).

Unlike a ziḥāf, an ʿilla may touch a watad, and once chosen in the first verse of
a poem it is kept in all its verses («لازم لها»). Each operation returns the new
notation, or None when it does not apply.

apply() applies a full change, ziḥāfāt first (zihafat.py), then ʿilal.
"""
from zihafat import SAKIN, apply_zihafat, quiet


def _ends(x, tail, f):
    """f(x) if the notation x ends with tail, else None."""
    return f(x) if x is not None and x.endswith(tail) else None


# The ʿilal (المقدمة السادسة والسابعة): name -> (Arabic name, definition, operation).
# They act on the end of the tafʿīla, once its ziḥāfāt are applied.
ILAL = {
    # deletion
    "ḥaḏf": ("الحذف", "إسقاط السبب الخفيف من آخر التفعيلة",
             lambda x: _ends(x, "10", lambda y: y[:-2])),
    "qaṣr": ("القصر", "حذف ساكن السبب الخفيف وإسكان متحركه",
             lambda x: _ends(x, "10", lambda y: y[:-2] + SAKIN)),
    "qaṭʿ": ("القطع", "حذف ساكن الوتد المجموع وإسكان ما قبله",
             lambda x: _ends(x, "110", lambda y: y[:-2] + SAKIN)),
    "ḥaḏaḏ": ("الحذذ", "حذف الوتد المجموع من آخر التفعيلة",
              lambda x: _ends(x, "110", lambda y: y[:-3])),
    "qaṭf": ("القطف", "إسقاط السبب الخفيف من آخر التفعيلة مع إسكان ما قبله (حذف مع عصب)",
             lambda x: ILAL["ḥaḏf"][2](quiet(x, 5))),
    "batr": ("البتر", "حذف وقطع معا",
             lambda x: ILAL["qaṭʿ"][2](ILAL["ḥaḏf"][2](x))),
    "kasf": ("الكسف", "حذف آخر الوتد المفروق",
             lambda x: _ends(x, "101", lambda y: y[:-1])),
    "waqf": ("الوقف", "إسكان آخر الوتد المفروق",
             lambda x: _ends(x, "101", lambda y: y[:-1] + SAKIN)),
    "ṣalm": ("الصلم", "حذف الوتد المفروق",
             lambda x: _ends(x, "101", lambda y: y[:-3])),
    "tašʿīth": ("التشعيث", "حذف أول الوتد المجموع أو ثانيه (فاعلاتن -> فالاتن = مفعولن)",
                lambda x: x[:2] + x[3:] if x is not None and x.startswith("1011") else None),
    # addition
    "tarfīl": ("الترفيل", "زيادة سبب خفيف على ما آخره وتد مجموع",
               lambda x: _ends(x, "110", lambda y: y + "10")),
    "taḏyīl": ("التذييل", "زيادة حرف ساكن على ما آخره وتد مجموع",
               lambda x: _ends(x, "110", lambda y: y + SAKIN)),
    "tasbīgh": ("التسبيغ", "زيادة حرف ساكن على ما آخره سبب خفيف",
                lambda x: _ends(x, "10", lambda y: y + SAKIN)),
}

ILAL_NAMES = set(ILAL)


def apply(changes, notation):
    """Apply changes (names of ziḥāfāt and ʿilal) to a sound tafʿīla; None if one does not apply.

    The ziḥāfāt are applied first, each on its letter of the sound tafʿīla, then
    the ʿilal, in the order given, on the end of the result.
    """
    result = apply_zihafat([c for c in changes if c not in ILAL_NAMES], notation)
    for name in changes:
        if name in ILAL_NAMES:
            result = ILAL[name][2](result)
            if result is None:
                return None
    return result
