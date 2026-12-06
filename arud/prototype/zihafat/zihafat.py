"""Ziḥāfāt and ʿilal: changes of a tafʿīla, as operations on its Khalilian notation.

A tafʿīla is written letter by letter, "1" for a mutaḥarrik letter and "0" for a
sākin one: فَعُولُن = ف ع و ل ن = 11010. Every single ziḥāf of al-Hāšimī's
*Mīzān al-ḏahab* (المقدمة الرابعة) acts on one letter, counted from the start of
the tafʿīla: it deletes the letter, or makes it sākin. The ʿilal act on the end
of the tafʿīla, in the ʿarūḍ or the ḍarb (المقدمة السادسة والسابعة).

Each operation returns the new notation, or None when it does not apply (the
letter is not what the definition requires).
"""

MUTAHARRIK, SAKIN = "1", "0"

# The ten tafāʿīl (المقدمة الثانية), in Khalilian notation.
TAFAIL = {
    "فعولن": "11010",
    "مفاعيلن": "1101010",
    "مفاعلتن": "1101110",
    "فاع لاتن": "1011010",
    "فاعلن": "10110",
    "فاعلاتن": "1011010",
    "مستفعلن": "1010110",
    "متفاعلن": "1110110",
    "مفعولات": "1010101",
    "مستفع لن": "1010110",
}


# The eight single ziḥāfāt: name -> (Arabic name, definition in the Mīzān, (action, letter, state)).
# The letter is counted from the start of the sound tafʿīla, even when several
# ziḥāfāt act on the same tafʿīla (the kaff of مفاعيلن is on its 7th letter, also
# after a qabḍ has deleted the 5th).
ZIHAFAT = {
    "iḍmār": ("الإضمار", "تسكين الثاني المتحرك", ("quiet", 2, MUTAHARRIK)),
    "ḫabn": ("الخبن", "حذف الثاني الساكن", ("delete", 2, SAKIN)),
    "waqṣ": ("الوقص", "حذف الثاني المتحرك", ("delete", 2, MUTAHARRIK)),
    "ṭayy": ("الطي", "حذف الرابع الساكن", ("delete", 4, SAKIN)),
    "ʿaṣb": ("العصب", "تسكين الخامس المتحرك", ("quiet", 5, MUTAHARRIK)),
    "qabḍ": ("القبض", "حذف الخامس الساكن", ("delete", 5, SAKIN)),
    "ʿaql": ("العقل", "حذف الخامس المتحرك", ("delete", 5, MUTAHARRIK)),
    "kaff": ("الكف", "حذف السابع الساكن", ("delete", 7, SAKIN)),
}


# Letters that are the second letter of a sabab, in each tafʿīla: the only letters
# a ziḥāf may touch (المقدمة الثالثة: «الزحاف ... تغيير يلحق ثواني الأسباب»).
# فاع لاتن and مستفع لن have a watad mafrūq (فاعِ, تفعِ) in the middle.
SABAB_SECOND = {
    "فعولن": {5},             # فعو لن
    "مفاعيلن": {5, 7},        # مفا عي لن
    "مفاعلتن": {5, 7},        # مفا علَ تن (sabab ṯaqīl علَ)
    "فاع لاتن": {5, 7},       # فاعِ لا تن
    "فاعلن": {2},             # فا علن
    "فاعلاتن": {2, 7},        # فا علا تن
    "مستفعلن": {2, 4},        # مس تف علن
    "متفاعلن": {2, 4},        # متَ فا علن (sabab ṯaqīl متَ)
    "مفعولات": {2, 4},        # مف عو لاتُ
    "مستفع لن": {2, 7},       # مس تفعِ لن
}

# The four compound ziḥāfāt (المقدمة الخامسة): two single ones in the same tafʿīla.
# Two single ziḥāfāt that do not form one of these never meet in a tafʿīla.
COMPOUND = {
    ("ḫabn", "ṭayy"): ("الخبل", "مركب من الخبن والطي"),
    ("iḍmār", "ṭayy"): ("الخزل", "مركب من الإضمار والطي"),
    ("ḫabn", "kaff"): ("الشكل", "مركب من الخبن والكف"),
    ("ʿaṣb", "kaff"): ("النقص", "مركب من العصب والكف"),
}


def _ends(x, tail, f):
    return f(x) if x is not None and x.endswith(tail) else None


def _quiet(x, n):
    return x[:n - 1] + SAKIN + x[n:] if x is not None and len(x) >= n and x[n - 1] == MUTAHARRIK else None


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
             lambda x: ILAL["ḥaḏf"][2](_quiet(x, 5))),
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
    """Apply changes (names) to a sound tafʿīla; None if one of them does not apply.

    The ziḥāfāt are applied first, each on its letter of the sound tafʿīla, then
    the ʿilal, on the end of the result.
    """
    letters = list(notation)
    for name in changes:
        if name in ILAL_NAMES:
            continue
        action, n, state = ZIHAFAT[name][2]
        if len(letters) < n or letters[n - 1] != state:
            return None
        letters[n - 1] = "" if action == "delete" else SAKIN
    result = "".join(letters)
    for name in changes:
        if name in ILAL_NAMES:
            result = ILAL[name][2](result)
            if result is None:
                return None
    return result
