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


# The ʿilal, added baḥr by baḥr as they are needed.
ILAL = {
    "ḥaḏf": ("الحذف", "إسقاط سبب خفيف من آخر التفعيلة",
             lambda x: x[:-2] if x.endswith(MUTAHARRIK + SAKIN) else None),
}

# The ʿilal act on the end of the tafʿīla, once its ziḥāfāt are applied.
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
