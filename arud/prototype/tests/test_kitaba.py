"""Tests of the kitāba: every example of every rule, and whole hemistichs."""
import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from kitaba import RULES, kitaba, norm  # noqa: E402

EXAMPLES = [(r["name"], given, expected) for r in RULES for given, expected in r["examples"]]


@pytest.mark.parametrize("rule_name, given, expected", EXAMPLES)
def test_rule_example(rule_name, given, expected):
    rule = next(r for r in RULES if r["name"] == rule_name)
    assert norm(" ".join(rule["apply"](given.split()))) == norm(expected)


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
