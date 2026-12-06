"""The ṭawīl: its table, and the example verses of the Mīzān al-ḏahab (pp. 34-35, as vocalised in the book)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from forms import FORMS  # noqa: E402
from scan import scan  # noqa: E402


def test_forms_of_the_tawil():
    t = FORMS["ṭawīl"]
    assert [[n for n, _ in p] for p in t["sadr"]] == [
        ["11010", "1101"], ["1101010", "110110", "110101"], ["11010", "1101"], ["110110"]]
    assert [n for n, _ in t["ajuz"][-1]] == ["1101010", "110110", "11010"]


def test_kaff_and_qabd_never_together():   # مفاعلُ is not a form of the ṭawīl
    assert all(n != "11011" for p in FORMS["ṭawīl"]["ajuz"] for n, _ in p)


# The three aḍrub of the ṭawīl, with the verses the Mīzān gives as examples.
def test_darb_tamm():
    found = scan("غِنَى النَّفْسِ مَا يَكْفِيكَ مِنْ سَدِّ خَلَّةٍ", "فَإِنْ زَادَ شَيْئًا عَادَ ذَاكَ الْغِنَى فَقْرَا")
    assert "ṭawīl" in found and found["ṭawīl"][1][-1][1] == ()


def test_darb_maqbud():
    found = scan("سَتُبْدِي لَكَ الْأَيَّامُ مَا كُنْتَ جَاهِلًا", "وَيَأْتِيكَ بِالْأَخْبَارِ مَنْ لَمْ تُزَوِّدِ")
    assert "ṭawīl" in found and found["ṭawīl"][1][-1][1] == ("qabḍ",)


def test_darb_mahdhuf():
    found = scan("وَلَا خَيْرَ فِي مَنْ لَا يُوَطِّنُ نَفْسَهُ", "عَلَى نَائِبَاتِ الدَّهْرِ حِينَ تَنُوبُ")
    assert "ṭawīl" in found and found["ṭawīl"][1][-1][1] == ("ḥaḏf",)


def test_tasri_only_in_the_first_verse():   # Abū Firās: ʿarūḍ maḥḏūfa like the ḍarb
    sadr, ajuz = "أَرَاكَ عَصِيَّ الدَّمْعِ شِيمَتُكَ الصَّبْرُ", "أَمَا لِلْهَوَى نَهْيٌ عَلَيْكَ وَلَا أَمْرُ"
    assert "ṭawīl" not in scan(sadr, ajuz)
    assert "ṭawīl" in scan(sadr, ajuz, first_verse=True)


# Exercise verses of the Mīzān (p. 36, تطبيق), as vocalised in the book.
DARB_TAMM = [   # ʿarūḍ maqbūḍa, ḍarb tāmm (مفاعيلن)
    ("وَرَوْضَةِ وَرْدٍ حُفَّ بِالسَّوْسَنِ الْغَضِّ", "تَجَلَّتْ بِلَوْنِ السَّامِ وَالذَّهَبِ الْمَحْضِ"),
    ("رَأَيْتُ بِهَا بَدْرًا عَلَى الْأَرْضِ مَاشِيًا", "وَلَمْ أَرَ بَدْرًا قَطُّ يَمْشِي عَلَى الْأَرْضِ"),
    ("إِلَى مِثْلِهِ فَلْتَصْبُ إِنْ كُنْتَ صَابِيًا", "فَقَدْ كَادَ مِنْهُ الْبَعْضُ يَصْبُو إِلَى الْبَعْضِ"),
    ("تَرَى وَرْدَ خَدَّيْهِ وَرُمَّانَ صَدْرِهِ", "بِمَصٍّ عَلَى مَصٍّ وَعَضٍّ عَلَى عَضِّ"),
    ("وَقُلْ لِلَّذِي أَفْنَى الْفُؤَادَ بِحُبِّهِ", "عَلَى أَنَّهُ يَجْزِي الْمَحَبَّةَ بِالْبُغْضِ"),
    ("أَبَا مُنْذِرٍ أَفْنَيْتَ فَاسْتَبْقِ بَعْضَنَا", "حَنَانَيْكَ بَعْضُ الشَّرِّ أَهْوَنُ مِنْ بَعْضِ"),
]
DARB_MAQBUD = [   # ʿarūḍ maqbūḍa, ḍarb maqbūḍ (مفاعلن)
    ("وَحَامِلَةٍ رَاحًا عَلَى رَاحَةِ الْيَدِ", "مُوَرَّدَةً تُسْقَى بِلَوْنٍ مُوَرَّدِ"),
    ("مَتَى مَا تَرَى الْإِبْرِيقَ لِلْكَأْسِ رَاكِعًا", "تُصَلِّي لَهُ مِنْ غَيْرِ طُهْرٍ وَتَسْجُدِ"),
    ("عَلَى يَاسَمِينٍ كَاللُّجَيْنِ وَنَرْجِسٍ", "كَأَقْرَاطِ دُرٍّ فِي قَضِيبِ زَبَرْجَدِ"),
    ("بِتِلْكَ وَهَذِي فَالْهُ لَيْلَكَ كُلَّهُ", "وَعَنْهَا فَسَلْ لَا تَسْأَلِ النَّاسَ عَنْ غَدِ"),
    ("سَتُبْدِي لَكَ الْأَيَّامُ مَا كُنْتَ جَاهِلًا", "وَيَأْتِيكَ بِالْأَخْبَارِ مَنْ لَمْ تُزَوِّدِ"),
]


def test_exercises_darb_tamm():
    for i, (sadr, ajuz) in enumerate(DARB_TAMM):
        found = scan(sadr, ajuz, first_verse=(i == 0))   # the poem opens with a taṣrīʿ (الغضّ / المحض)
        assert "ṭawīl" in found and found["ṭawīl"][1][-1][1] == (), (sadr, ajuz)


def test_exercises_darb_maqbud():
    for sadr, ajuz in DARB_MAQBUD:
        found = scan(sadr, ajuz)
        assert "ṭawīl" in found and found["ṭawīl"][1][-1][1] == ("qabḍ",), (sadr, ajuz)
