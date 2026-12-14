"""Unit tests of the kitāba: one test per rule, with the rule's own examples, then whole hemistichs.

Each rule is applied alone, on words, as kitaba() does; norm() puts the marks of each
letter in one fixed order, so that equal texts compare equal.
"""
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import kitaba as k  # noqa: E402
from kitaba import kitaba, norm  # noqa: E402


def run(rule, text):
    """Apply one rule to a text and return the result, normalised."""
    return norm(" ".join(rule(text.split())))


def test_alif_marks():
    """alif marks: Marks typed on an alif belong to the letter before it (a frequent typing
    habit in the corpus): لاَ is لَا, إلاَّ is إلَّا, لآِمِرِ is لِآمِرِ. Not the kasra
    or ḍamma of a hamzat al-waṣl right after a one-letter prefix (وَاِبيَضَّ), which is
    its own vowel."""
    assert run(k.alif_marks, "ولاَ") == norm("ولَا")
    assert run(k.alif_marks, "إلاَّ") == norm("إلَّا")
    assert run(k.alif_marks, "لآِمِرِ") == norm("لِآمِرِ")
    assert run(k.alif_marks, "وَاِبيَضَّ") == norm("وَاِبيَضَّ")


def test_hidden_alif():
    """hidden alif: Some words are pronounced with an alif that is not written: هذا is read
    hāḏā, الله allāh. Also after a one-letter prefix (وَهَذا، وَاللَّهِ), and for لكن /
    ذلك before a pronoun (لَكِنَّها)."""
    assert run(k.hidden_alif, "هذا الأَمْرُ") == norm("هاذا الأَمْرُ")
    assert run(k.hidden_alif, "هَذا") == norm("هَاذا")
    assert run(k.hidden_alif, "لَكِنْ") == norm("لَاكِنْ")
    assert run(k.hidden_alif, "الرَّحْمَنِ") == norm("الرَّحْمَانِ")
    assert run(k.hidden_alif, "شَهِدَ اللَهُ") == norm("شَهِدَ اللَاهُ")
    assert run(k.hidden_alif, "لِلَّهِ") == norm("لِلَّاهِ")
    assert run(k.hidden_alif, "وَهَذا") == norm("وَهَاذا")
    assert run(k.hidden_alif, "وَهَذِي") == norm("وَهَاذِي")
    assert run(k.hidden_alif, "وَاللَّهِ") == norm("وَاللَّاهِ")
    assert run(k.hidden_alif, "وَلَدٌ") == norm("وَلَدٌ")
    assert run(k.hidden_alif, "لَكِنَّها") == norm("لَاكِنَّها")
    assert run(k.hidden_alif, "وَلَكِنَّهُ") == norm("وَلَاكِنَّهُ")
    assert run(k.hidden_alif, "ذَلِكُمْ") == norm("ذَالِكُمْ")


def test_article():
    """article: In the article ال, the lām is pronounced (with sukūn) before a moon letter, and
    assimilated before a sun letter, which is then doubled."""
    assert run(k.article, "الهَوَى") == norm("الْهَوَى")
    assert run(k.article, "الشَّمْسُ") == norm("اشَّمْسُ")
    assert run(k.article, "الدُجى") == norm("ادُّجى")
    assert run(k.article, "وَالضُّحَى") == norm("وَاضُّحَى")
    assert run(k.article, "بِالقَلْبِ") == norm("بِالْقَلْبِ")
    assert run(k.article, "بالقَلْبِ") == norm("بالْقَلْبِ")
    assert run(k.article, "الَّذِي") == norm("الَّذِي")
    assert run(k.article, "وَالِدِي") == norm("وَالِدِي")
    assert run(k.article, "والي") == norm("والي")


def test_shadda():
    """šadda: A doubled letter is written twice, as it is pronounced: the first copy with
    sukūn, the second with the vowel (قَدَّمَ → قَدْدَمَ)."""
    assert run(k.shadda, "قَدَّمَ") == norm("قَدْدَمَ")
    assert run(k.shadda, "رَبُّنا") == norm("رَبْبُنا")
    assert run(k.shadda, "اشَّمْسُ") == norm("اشْشَمْسُ")


def test_tanwin():
    """tanwīn: The tanwīn is pronounced as a vowel followed by a nūn sākin: رَجُلٌ → رَجُلُنْ.
    A final alif or yāʾ that only carries the tanwīn (يَوْماً، حَصىً) is not pronounced.
    At the end of the hemistich (pause), only the vowel remains."""
    assert run(k.tanwin, "رَجُلٌ قَامَ") == norm("رَجُلُنْ قَامَ")
    assert run(k.tanwin, "يَوْماً مِنَ") == norm("يَوْمَنْ مِنَ")
    assert run(k.tanwin, "حَصىً لَهُ") == norm("حَصَنْ لَهُ")
    assert run(k.tanwin, "جَاءَ رَجُلٌ") == norm("جَاءَ رَجُلُ")


def test_taa_marbuta():
    """tāʾ marbūṭa: Inside the hemistich, a vowelled tāʾ marbūṭa is pronounced t (عِزَّةُ
    القَوْمِ → عِزَّتُ). At the end of the hemistich without a vowel, it is a pause:
    written ه."""
    assert run(k.taa_marbuta, "عِزَّةُ القَوْمِ") == norm("عِزَّتُ القَوْمِ")
    assert run(k.taa_marbuta, "رَحْمَةٍ") == norm("رَحْمَتٍ")
    assert run(k.taa_marbuta, "جَاءَتْ رَحْمَة") == norm("جَاءَتْ رَحْمَه")


def test_silent_letters():
    """silent letters: Letters written but not pronounced are removed: the alif after the
    plural wāw (جاهَدوا → جاهَدو), the wāw of عَمْرو and of أُولَئِك."""
    assert run(k.silent_letters, "جاهَدوا") == norm("جاهَدو")
    assert run(k.silent_letters, "شَرَوا") == norm("شَرَو")
    assert run(k.silent_letters, "عَمْرٌو") == norm("عَمْرٌ")
    assert run(k.silent_letters, "أُولَئِكَ") == norm("أُلَئِكَ")


def test_madda():
    """madda: آ is a hamza followed by a long ā: it is written أَا."""
    assert run(k.madda, "آمَالِي") == norm("أَامَالِي")
    assert run(k.madda, "القُرْآنِ") == norm("القُرْأَانِ")


def test_wasl_start():
    """hamzat al-waṣl (start): At the start of the hemistich, the hamzat al-waṣl is pronounced:
    with a fatḥa for the article (الْهَوَى → أَلْهَوَى), with a kasra otherwise (اخْتَرْ
    → إِخْتَرْ)."""
    assert run(k.wasl_start, "الْهَوَى غَلَبْ") == norm("أَلْهَوَى غَلَبْ")
    assert run(k.wasl_start, "اشْشَمْسُ") == norm("أَشْشَمْسُ")
    assert run(k.wasl_start, "اخْتَرْ") == norm("إِخْتَرْ")


def test_wasl_prefix():
    """hamzat al-waṣl (prefix): After a one-letter prefix, the hamzat al-waṣl is not
    pronounced: وَالضُّحَى → وَضْضُحَى, بِالْقَلْبِ → بِلْقَلْبِ, فَاِعْلَمْ → فَعْلَمْ.
    The prefix may be written without its vowel (بالْفُنْدُقِ)."""
    assert run(k.wasl_prefix, "وَاضْضُحَى") == norm("وَضْضُحَى")
    assert run(k.wasl_prefix, "بِالْقَلْبِ") == norm("بِلْقَلْبِ")
    assert run(k.wasl_prefix, "فَاِعْلَمْ") == norm("فَعْلَمْ")
    assert run(k.wasl_prefix, "بالْفُنْدُقِ") == norm("بلْفُنْدُقِ")
    assert run(k.wasl_prefix, "فَاضِلٌ") == norm("فَاضِلٌ")
    assert run(k.wasl_prefix, "كانَ") == norm("كانَ")


def test_hamzat_al_wasl():
    """hamzat al-waṣl: A word-initial alif without hamza is not pronounced after another word;
    a long vowel just before it is shortened, and both words are read together."""
    assert run(k.hamzat_al_wasl, "ما اخْتَرْتُ") == norm("مَخْتَرْتُ")
    assert run(k.hamzat_al_wasl, "فِي الهَوَى") == norm("فِلهَوَى")
    assert run(k.hamzat_al_wasl, "عَلَى الْأَرْضِ") == norm("عَلَلْأَرْضِ")
    assert run(k.hamzat_al_wasl, "الأَسيرُ اِبنَ") == norm("الأَسيرُبنَ")


def test_alif_maqsura():
    """alif maqṣūra: A final ى pronounced ā is written ا (الهَوَى → الهَوَا); after a kasra it
    is a yāʾ (فِى → فِي)."""
    assert run(k.alif_maqsura, "الهَوَى") == norm("الهَوَا")
    assert run(k.alif_maqsura, "عَلَى") == norm("عَلَا")
    assert run(k.alif_maqsura, "فِى") == norm("فِي")


def test_sila():
    """ṣila: Inside the hemistich, the pronoun hāʾ after a vowelled letter is pronounced long
    (رَبِّهِ → رَبِّهِي، لَهُ → لَهُو), and so is the plural mīm with ḍamma (كُمُ →
    كُمُو)."""
    assert run(k.sila, "إِلى رَبْبِهِ في") == norm("إِلى رَبْبِهِي في")
    assert run(k.sila, "لَهُ وَلَدٌ") == norm("لَهُو وَلَدٌ")
    assert run(k.sila, "فِيهِ رَجُلٌ") == norm("فِيهِ رَجُلٌ")
    assert run(k.sila, "لِغَيْرِكُمُ يَوْمَنْ") == norm("لِغَيْرِكُمُو يَوْمَنْ")


def test_rhyme_ha():
    """rhyme hāʾ: A final hāʾ without a mark, at the end of the hemistich after a vowelled
    letter, is the rhyme pronoun: it is read with a vowel, lengthened by the išbāʿ."""
    assert run(k.rhyme_ha, "لابِسِه") == norm("لابِسِهِ")


def test_ishba():
    """išbāʿ: The final short vowel of the hemistich is lengthened."""
    assert run(k.ishba, "غَيْرَكُمُ") == norm("غَيْرَكُمُو")
    assert run(k.ishba, "بَدَلا") == norm("بَدَلا")
    assert run(k.ishba, "لابِسِهِ") == norm("لابِسِهِي")


# Whole hemistichs: all the rules together, as f uses them.

@pytest.mark.parametrize("hemistich, expected", [
    ("لَوْ كانَ قَلْبِي مَعِي ما اخْتَرْتُ غَيْرَكُمُ", "لَوْ كانَ قَلْبِي مَعِي مَخْتَرْتُ غَيْرَكُمُو"),
    ("بَلَى وَالضُّحَى وَاللَّيلِ يَا بَدرُ إِذ سَجَى", "بَلَا وَضْضُحَا وَلْلَيلِ يَا بَدرُ إِذ سَجَا"),
    ("إِن قَدَّمَ اللَهُ أَقواماً وَأَخَّرَني", "إِن قَدْدَمَلْلَاهُ أَقوامَنْ وَأَخْخَرَني"),
    # the two bugs found on the training step 0.5 % (06/12)
    ("نَأَت حِقَبٌ وَاِبيَضَّ مِنكَ المُرَجَّلُ", "نَأَت حِقَبُنْ وَبيَضْضَ مِنكَلْمُرَجْجَلُو"),
    ("لِعَمرِيَ لَو كانَ الأَسيرُ اِبنَ مَعمرٍ", "لِعَمرِيَ لَو كانَلْأَسيرُبنَ مَعمرِي"),
])
def test_whole_hemistich(hemistich, expected):
    assert kitaba(hemistich) == norm(expected)
