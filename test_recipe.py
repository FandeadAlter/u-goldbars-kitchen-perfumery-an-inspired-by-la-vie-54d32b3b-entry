"""Checks: length gate, all nine public notes, grams sum, patch test last."""
import re
from main import ENTRY

NOTES = ["blackcurrant", "pear", "iris", "jasmine", "orange blossom",
         "praline", "vanilla", "patchouli", "tonka"]


def test_entry():
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    low = ENTRY.lower()
    for note in NOTES:
        assert note in low, note
    # pyramid order: top notes before heart before base
    assert low.index("blackcurrant") < low.index("iris") < low.index("praline")
    amounts = [float(x) for x in re.findall(r"(\d+\.\d+)g", ENTRY.split("Top:")[1])]
    oils = amounts[:9]
    assert abs(sum(oils) - 6.0) < 1e-9, oils
    assert all(a >= 0.3 for a in oils), "weighable on a 0.1g scale"
    assert 24.0 in amounts and abs(sum(oils) + 24.0 - 30.0) < 1e-9
    assert ENTRY.strip().splitlines()[-1].startswith("Patch test")


if __name__ == "__main__":
    test_entry()
    print("ok", len(ENTRY), "chars")
