"""One test per ʿilla, with the example of the Mīzān al-ḏahab, and ziḥāf + ʿilla together."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from ilal import apply  # noqa: E402
from zihafat import TAFAIL  # noqa: E402


# deletion

def test_hadhf():    # إسقاط السبب الخفيف: مفاعيلن -> مفاعي (= فعولن)
    assert apply(("ḥaḏf",), TAFAIL["مفاعيلن"]) == TAFAIL["فعولن"]


def test_qasr():     # حذف ساكن السبب الخفيف وإسكان متحركه: فاعلاتن -> فاعلاتْ (= فاعلان)
    assert apply(("qaṣr",), TAFAIL["فاعلاتن"]) == "101100"


def test_qatf():     # حذف مع عصب: مفاعلتن -> مفاعلْ (= فعولن)
    assert apply(("qaṭf",), TAFAIL["مفاعلتن"]) == TAFAIL["فعولن"]


def test_qat():      # حذف ساكن الوتد المجموع وإسكان ما قبله: فاعلن -> فاعلْ (= فعْلن)
    assert apply(("qaṭʿ",), TAFAIL["فاعلن"]) == "1010"
    assert apply(("qaṭʿ",), TAFAIL["مستفعلن"]) == "101010"      # مستفعلْ (= مفعولن)


def test_hadhadh():  # حذف الوتد المجموع: متفاعلن -> متفا (= فعِلن)
    assert apply(("ḥaḏaḏ",), TAFAIL["متفاعلن"]) == "1110"


def test_salm():     # حذف الوتد المفروق: مفعولات -> مفعو (= فعْلن)
    assert apply(("ṣalm",), TAFAIL["مفعولات"]) == "1010"


def test_kasf():     # حذف آخر الوتد المفروق: مفعولات -> مفعولا (= مفعولن)
    assert apply(("kasf",), TAFAIL["مفعولات"]) == "101010"


def test_waqf():     # إسكان آخر الوتد المفروق: مفعولات -> مفعولاتْ
    assert apply(("waqf",), TAFAIL["مفعولات"]) == "1010100"


def test_tashith():  # حذف أول الوتد المجموع أو ثانيه: فاعلاتن -> فالاتن (= مفعولن)
    assert apply(("tašʿīth",), TAFAIL["فاعلاتن"]) == "101010"


def test_batr():     # حذف + قطع: فاعلاتن -> فاعلْ (= فعْلن) ; فعولن -> فعْ
    assert apply(("batr",), TAFAIL["فاعلاتن"]) == "1010"
    assert apply(("batr",), TAFAIL["فعولن"]) == "10"


# addition

def test_tarfil():   # زيادة سبب خفيف على ما آخره وتد مجموع: فاعلن -> فاعلاتن
    assert apply(("tarfīl",), TAFAIL["فاعلن"]) == TAFAIL["فاعلاتن"]


def test_tadhyil():  # زيادة ساكن على ما آخره وتد مجموع: مستفعلن -> مستفعلان
    assert apply(("taḏyīl",), TAFAIL["مستفعلن"]) == "10101100"


def test_tasbigh():  # زيادة ساكن على ما آخره سبب خفيف: فاعلاتن -> فاعلاتان
    assert apply(("tasbīgh",), TAFAIL["فاعلاتن"]) == "10110100"


# ziḥāfāt first, then the ʿilla

def test_zihaf_then_illa():
    assert apply(("ḫabn", "ḥaḏf"), TAFAIL["فاعلاتن"]) == "1110"             # madīd: فعِلن
    assert apply(("iḍmār", "ḥaḏaḏ"), TAFAIL["متفاعلن"]) == "1010"           # kāmil: متْفا (= فعْلن)
    assert apply(("ṭayy", "kasf"), TAFAIL["مفعولات"]) == TAFAIL["فاعلن"]    # sarīʿ: مفعلا
    assert apply(("ḫabn", "ṭayy", "kasf"), TAFAIL["مفعولات"]) == "1110"     # sarīʿ: معلا (= فعِلن)


def test_an_illa_that_does_not_apply_gives_none():
    assert apply(("ḥaḏaḏ",), TAFAIL["فعولن"]) is None        # فعولن does not end with a watad
