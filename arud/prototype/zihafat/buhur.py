"""The buḥūr: their tafāʿīl and the changes allowed at each position.

One entry per baḥr. Each line gives its source. Changes are tuples of operation
names of zihafat.py; () is the sound (سالمة) form. What is not listed is not
allowed.

- zihafat: the single and compound ziḥāfāt that enter the ḥašw of the baḥr
  (Mīzān p. 15: «الخبن يدخل عشرة أبحر...»); generate.py applies them to each
  foot of the ḥašw, on the second letters of its asbāb only;
- hashw (optional): for a position, the allowed changes, when the baḥr
  restricts them (e.g. the مفاعيلن of the muḍāriʿ is never sound);
- arud_darb: for each form of the ʿarūḍ (last foot of the ṣadr), the allowed forms
  of the ḍarb (last foot of the ʿaǧuz); the ḍarb chosen is kept in the whole poem;
- tasri: in the first verse of a poem, the ʿarūḍ may take the form of the ḍarb.
"""

BUHUR = {
    "ṭawīl": {
        "name": "الطويل",
        "tafail": ("فعولن", "مفاعيلن", "فعولن", "مفاعيلن"),
        "zihafat": ["qabḍ", "kaff"],
        "arud_darb": {
            ("qabḍ",): [(), ("qabḍ",), ("ḥaḏf",)],   # مفاعلن -> مفاعيلن / مفاعلن / مفاعي (= فعولن)
        },
        "tasri": True,
        "sources": "Mīzān, البحر الأول and its خلاصة; ziḥāfāt: جدول الزحاف المفرد (qabḍ of "
                   "فعولن and مفاعيلن), p. 15 (kaff). Qabḍ and kaff never together: not a "
                   "compound ziḥāf (also Ṭālib 2017), to check in ʿAtīq.",
    },
    "madīd": {
        "name": "المديد",
        "tafail": ("فاعلاتن", "فاعلن", "فاعلاتن"),
        "zihafat": ["ḫabn", "kaff", "šakl"],
        "arud_darb": {
            (): [()],                                       # فاعلاتن -> فاعلاتن
            ("ḥaḏf",): [("qaṣr",), ("ḥaḏf",), ("batr",)],  # فاعلن -> فاعلان / فاعلن / فعْلن
            ("ḫabn", "ḥaḏf"): [("ḫabn", "ḥaḏf"), ("batr",)],  # فعِلن -> فعِلن / فعْلن
        },
        "tasri": False,
        "sources": "Mīzān, البحر الثاني and خلاصة بحر المديد; ziḥāfāt p. 15.",
    },
    "basīṭ": {
        "name": "البسيط",
        "tafail": ("مستفعلن", "فاعلن", "مستفعلن", "فاعلن"),
        "zihafat": ["ḫabn", "ṭayy", "ḫabl"],
        "arud_darb": {
            ("ḫabn",): [("ḫabn",), ("qaṭʿ",)],   # فعِلن -> فعِلن / فعْلن
        },
        "tasri": True,
        "sources": "Mīzān, البحر الثالث and ملخص بحر البسيط («إلا للتصريع»); ziḥāfāt p. 15 "
                   "and the تنبيه of the ملخص (ṭayy «مقبول في الشطر الأول فقط»: not applied yet).",
    },
    "wāfir": {
        "name": "الوافر",
        "tafail": ("مفاعلتن", "مفاعلتن", "مفاعلتن"),
        "zihafat": ["ʿaṣb", "ʿaql", "naqṣ"],
        "arud_darb": {
            ("qaṭf",): [("qaṭf",)],   # فعولن -> فعولن
        },
        "tasri": False,
        "sources": "Mīzān, البحر الرابع and ملخص بحر الوافر; ziḥāfāt p. 15.",
    },
    "kāmil": {
        "name": "الكامل",
        "tafail": ("متفاعلن", "متفاعلن", "متفاعلن"),
        "zihafat": ["iḍmār", "waqṣ", "ḫazl"],
        "arud_darb": {
            (): [(), ("qaṭʿ",), ("iḍmār", "ḥaḏaḏ")],             # متفاعلن -> متفاعلن / متفاعلْ / متْفا
            ("ḥaḏaḏ",): [("ḥaḏaḏ",), ("iḍmār", "ḥaḏaḏ")],         # فعِلن -> فعِلن / فعْلن
        },
        "tasri": True,
        "sources": "Mīzān, البحر الخامس and ملخص الكامل («إلا للتصريع»); ziḥāfāt p. 15.",
    },
    "hazaj": {
        "name": "الهزج",
        "tafail": ("مفاعيلن", "مفاعيلن"),          # always majzūʾ
        "zihafat": ["qabḍ", "kaff"],
        "arud_darb": {
            (): [(), ("ḥaḏf",)],   # مفاعيلن -> مفاعيلن / فعولن
        },
        "tasri": True,
        "sources": "Mīzān, البحر السادس and ملخص الهزج («إلا للتصريع»; kaff and qabḍ «بشرط "
                   "ألا يتفق الزحافان في الجزء الواحد»).",
    },
    "rajaz": {
        "name": "الرجز",
        "tafail": ("مستفعلن", "مستفعلن", "مستفعلن"),
        "zihafat": ["ḫabn", "ṭayy", "ḫabl"],
        "arud_darb": {
            (): [(), ("qaṭʿ",)],   # مستفعلن -> مستفعلن / مفعولن
        },
        "tasri": False,
        "sources": "Mīzān, البحر السابع; ziḥāfāt p. 15.",
    },
    "ramal": {
        "name": "الرمل",
        "tafail": ("فاعلاتن", "فاعلاتن", "فاعلاتن"),
        "zihafat": ["ḫabn", "kaff", "šakl"],
        "arud_darb": {
            ("ḥaḏf",): [(), ("qaṣr",), ("ḥaḏf",)],   # فاعلن -> فاعلاتن / فاعلان / فاعلن
        },
        "tasri": True,
        "sources": "Mīzān, البحر الثامن and ملخص بحر الرمل («إلا للتصريع»); ziḥāfāt p. 15 "
                   "(the qabḍ listed for the ramal falls inside the watad: not applied).",
    },
    "sarīʿ": {
        "name": "السريع",
        "tafail": ("مستفعلن", "مستفعلن", "مفعولات"),
        "zihafat": ["ḫabn", "ṭayy", "ḫabl"],
        "arud_darb": {
            ("ṭayy", "kasf"): [("ṭayy", "waqf"), ("ṭayy", "kasf"), ("ṣalm",)],   # فاعلن -> فاعلان / فاعلن / فعْلن
            ("ḫabn", "ṭayy", "kasf"): [("ḫabn", "ṭayy", "kasf"), ("ṣalm",)],     # فعِلن -> فعِلن / فعْلن
        },
        "tasri": True,
        "sources": "Mīzān, البحر التاسع and ملخص السريع («إلا للتصريع»); ziḥāfāt p. 15.",
    },
    "munsariḥ": {
        "name": "المنسرح",
        "tafail": ("مستفعلن", "مفعولات", "مستفعلن"),
        "zihafat": ["ḫabn", "ṭayy", "ḫabl"],
        "arud_darb": {
            (): [("ṭayy",), ("qaṭʿ",)],   # مستفعلن -> مفتعلن / مفعولن
            ("ṭayy",): [("ṭayy",)],       # مفتعلن -> مفتعلن
        },
        "tasri": False,
        "sources": "Mīzān, البحر العاشر and its ملخص; ziḥāfāt p. 15.",
    },
    "ḫafīf": {
        "name": "الخفيف",
        "tafail": ("فاعلاتن", "مستفع لن", "فاعلاتن"),
        "zihafat": ["ḫabn", "kaff", "šakl"],
        "arud_darb": {
            (): [(), ("tašʿīth",), ("ḥaḏf",)],   # فاعلاتن -> فاعلاتن / مفعولن / فاعلن
            ("ḥaḏf",): [("ḥaḏf",)],              # فاعلن -> فاعلن
        },
        "tasri": True,
        "sources": "Mīzān, البحر الحادي عشر and ملخص بحر الخفيف («إلا للتصريع»); ziḥāfāt p. 15 "
                   "(the qabḍ listed for the ḫafīf falls inside the watad: not applied).",
    },
    "muḍāriʿ": {
        "name": "المضارع",
        "tafail": ("مفاعيلن", "فاع لاتن"),          # always majzūʾ
        "zihafat": ["qabḍ", "kaff"],
        "hashw": {1: [("qabḍ",), ("kaff",)]},       # «لا يأتي مفاعيلن ... إلا مقبوضا أو مكفوفا»
        "arud_darb": {
            (): [()],   # فاع لاتن -> فاع لاتن
        },
        "tasri": False,
        "sources": "Mīzān, البحر الثاني عشر and ملخص بحر المضارع (kaff of the ʿarūḍ: not applied yet).",
    },
    "muqtaḍab": {
        "name": "المقتضب",
        "tafail": ("مفعولات", "مستفعلن"),           # always majzūʾ
        "zihafat": ["ḫabn", "ṭayy"],
        "arud_darb": {
            ("ṭayy",): [("ṭayy",)],   # مفتعلن -> مفتعلن
        },
        "tasri": False,
        "sources": "Mīzān, البحر الثالث عشر; ziḥāfāt p. 15.",
    },
    "mujtathth": {
        "name": "المجتث",
        "tafail": ("مستفع لن", "فاعلاتن"),          # always majzūʾ
        "zihafat": ["ḫabn", "kaff", "šakl"],
        "arud_darb": {
            (): [(), ("tašʿīth",)],   # فاعلاتن -> فاعلاتن / مفعولن
        },
        "tasri": False,
        "sources": "Mīzān, البحر الرابع عشر; ziḥāfāt p. 15.",
    },
    "mutaqārib": {
        "name": "المتقارب",
        "tafail": ("فعولن", "فعولن", "فعولن", "فعولن"),
        "zihafat": ["qabḍ"],
        "arud_darb": {
            (): [(), ("qaṣr",), ("ḥaḏf",), ("batr",)],   # فعولن -> فعولن / فعولْ / فعو / فعْ
        },
        "tasri": False,
        "sources": "Mīzān, البحر الخامس عشر; ziḥāf: جدول الزحاف المفرد (qabḍ of فعولن).",
    },
    "mutadārak": {
        "name": "المتدارك",
        "tafail": ("فاعلن", "فاعلن", "فاعلن", "فاعلن"),
        "zihafat": ["ḫabn"],
        "arud_darb": {
            (): [()],   # فاعلن -> فاعلن
        },
        "tasri": False,
        "sources": "Mīzān, البحر السادس عشر; ziḥāfāt p. 15.",
    },
}
