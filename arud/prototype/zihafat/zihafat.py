"""Ziḥāfāt: changes of the asbāb of a tafʿīla, as operations on its Khalilian notation.

A tafʿīla is written letter by letter, "1" for a mutaḥarrik letter and "0" for a
sākin one: فَعُولُن = ف ع و ل ن = 11010. Every single ziḥāf of al-Hāšimī's
*Mīzān al-ḏahab* (المقدمة الرابعة) acts on one letter, counted from the start of
the tafʿīla: it deletes the letter, or makes it sākin. The ʿilal, which act on the
end of the last foot, are in ilal.py.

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


def quiet(notation, n):
    """Make the n-th letter sākin; None if it is not mutaḥarrik."""
    if notation is None or len(notation) < n or notation[n - 1] != MUTAHARRIK:
        return None
    return notation[:n - 1] + SAKIN + notation[n:]


def apply_zihafat(names, notation):
    """Apply ziḥāfāt (names of ZIHAFAT) to a sound tafʿīla; None if one does not apply.

    Each ziḥāf acts on its letter of the sound tafʿīla, so the order of the names
    does not matter (the kaff of مفاعيلن is on its 7th letter, also after a qabḍ).
    """
    letters = list(notation)
    for name in names:
        action, n, state = ZIHAFAT[name][2]
        if len(letters) < n or letters[n - 1] != state:
            return None
        letters[n - 1] = "" if action == "delete" else SAKIN
    return "".join(letters)
