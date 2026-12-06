"""One test per ziḥāf and ʿilla, with the example of the Mīzān al-ḏahab when it gives one."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from zihafat import TAFAIL, apply  # noqa: E402


def test_notation_of_the_tafail():
    assert TAFAIL["فعولن"] == "11010"          # ف ع و ل ن
    assert TAFAIL["مفاعيلن"] == "1101010"      # م ف ا ع ي ل ن
    assert TAFAIL["متفاعلن"] == "1110110"      # م ت ف ا ع ل ن


def test_idmar():   # تسكين الثاني المتحرك: متفاعلن -> متْفاعلن
    assert apply(("iḍmār",), TAFAIL["متفاعلن"]) == "1010110"


def test_khabn():   # حذف الثاني الساكن: فاعلن -> فعلن
    assert apply(("ḫabn",), TAFAIL["فاعلن"]) == "1110"


def test_waqs():    # حذف الثاني المتحرك: متفاعلن -> مفاعلن
    assert apply(("waqṣ",), TAFAIL["متفاعلن"]) == "110110"


def test_tayy():    # حذف الرابع الساكن: مستفعلن -> مستعلن
    assert apply(("ṭayy",), TAFAIL["مستفعلن"]) == "101110"


def test_asb():     # تسكين الخامس المتحرك: مفاعلتن -> مفاعلْتن
    assert apply(("ʿaṣb",), TAFAIL["مفاعلتن"]) == "1101010"


def test_qabd():    # حذف الخامس الساكن: فعولن -> فعولُ ; مفاعيلن -> مفاعلن
    assert apply(("qabḍ",), TAFAIL["فعولن"]) == "1101"
    assert apply(("qabḍ",), TAFAIL["مفاعيلن"]) == "110110"


def test_aql():     # حذف الخامس المتحرك: مفاعلتن -> مفاعلن
    assert apply(("ʿaql",), TAFAIL["مفاعلتن"]) == "110110"


def test_kaff():    # حذف السابع الساكن: مفاعيلن -> مفاعيلُ
    assert apply(("kaff",), TAFAIL["مفاعيلن"]) == "110101"


def test_hadhf():   # إسقاط سبب خفيف من آخر التفعيلة: مفاعيلن -> مفاعي (= فعولن)
    assert apply(("ḥaḏf",), TAFAIL["مفاعيلن"]) == TAFAIL["فعولن"]


def test_a_change_that_does_not_apply_gives_none():
    assert apply(("qabḍ",), TAFAIL["متفاعلن"]) is None      # 5th letter of متفاعلن is mutaḥarrik
    assert apply(("qabḍ", "kaff"), TAFAIL["مفاعيلن"]) == "11011"   # possible as an operation...
