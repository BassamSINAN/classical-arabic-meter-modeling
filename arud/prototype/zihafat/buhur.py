"""The buḥūr: their tafāʿīl and the changes allowed at each position.

One entry per baḥr. Each line gives its source. Changes are tuples of operation
names of zihafat.py; () is the sound (سالمة) form. What is not listed is not
allowed.

- hashw: for each position of the ḥašw (counted from 1), the allowed changes;
- arud_darb: for each form of the ʿarūḍ (last foot of the ṣadr), the allowed forms
  of the ḍarb (last foot of the ʿaǧuz); the ḍarb chosen is kept in the whole poem;
- tasri: in the first verse of a poem, the ʿarūḍ may take the form of the ḍarb.
"""

BUHUR = {
    "ṭawīl": {
        "name": "الطويل",
        "tafail": ("فعولن", "مفاعيلن", "فعولن", "مفاعيلن"),
        "hashw": {
            1: [(), ("qabḍ",)],               # فعولن / فعولُ
            2: [(), ("qabḍ",), ("kaff",)],    # مفاعيلن / مفاعلن / مفاعيلُ, never both (مفاعلُ)
            3: [(), ("qabḍ",)],               # فعولن / فعولُ
        },
        "arud_darb": {
            ("qabḍ",): [(), ("qabḍ",), ("ḥaḏf",)],   # مفاعلن -> مفاعيلن / مفاعلن / مفاعي (= فعولن)
        },
        "tasri": True,
        "sources": {
            "arud_darb": "Mīzān al-ḏahab, البحر الأول: الطويل, and its خلاصة "
                         "(«وللطويل عروض واحدة مقبوضة «مفاعلن» لها ثلاثة أضرب»)",
            "tasri": "Mīzān al-ḏahab, خلاصة بحر الطويل («إلا للتصريع»)",
            "hashw": "Mīzān al-ḏahab, جدول الزحاف المفرد (pp. 16-17): the qabḍ enters فعولن "
                     "and مفاعيلن, the kaff enters مفاعيلن (and the ṭawīl, p. 15). The ṭawīl "
                     "chapter leaves the ḥašw as an exercise (p. 36, question 5). Qabḍ and kaff "
                     "never together on مفاعيلن: Ṭālib (2017), to check in ʿAtīq.",
        },
    },
}
