"""Scan a verse against the fixed map of forms.py: which buḥūr fit, and how."""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from kitaba import kitaba  # noqa: E402
from maqati import harakat  # noqa: E402
from forms import FORMS  # noqa: E402


def notation(hemistich):
    """Khalilian notation of a hemistich: "1" mutaḥarrik, "0" sākin."""
    return "".join(str(state) for state in harakat(kitaba(hemistich)))


def cut(notation_text, positions):
    """Every way to cut the notation into the positions; each way lists (form, changes)."""
    if not positions:
        return [[]] if notation_text == "" else []
    ways = []
    for form, changes in positions[0]:
        if notation_text.startswith(form):
            ways += [[(form, changes)] + rest for rest in cut(notation_text[len(form):], positions[1:])]
    return ways


def scan(sadr, ajuz, first_verse=False):
    """{baḥr: (ṣadr reading, ʿaǧuz reading)} for every baḥr that fits the verse."""
    found = {}
    for bahr, table in FORMS.items():
        sadr_positions = list(table["sadr"])
        if first_verse and table["tasri"]:                 # taṣrīʿ: ʿarūḍ like the ḍarb
            sadr_positions[-1] = sadr_positions[-1] + table["ajuz"][-1]
        sadr_ways = cut(notation(sadr), sadr_positions)
        ajuz_ways = cut(notation(ajuz), table["ajuz"])
        pairs = set(map(tuple, table["arud_darb_pairs"]))
        for s in sadr_ways:
            for a in ajuz_ways:
                arud, darb = s[-1][1], a[-1][1]
                if (arud, darb) in pairs or (first_verse and table["tasri"] and arud == darb):
                    found[bahr] = (s, a)
                    break
            if bahr in found:
                break
    return found
