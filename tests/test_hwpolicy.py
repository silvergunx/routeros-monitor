import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "app"))
import hwpolicy as H

assert [H.parse_mode(x) for x in ("auto", "GLOBAL", "10", "7", "", None, "abc")] == ["auto", "global", "10", "auto", "auto", "auto", "auto"]
# auto: tylko ogranicza, nigdy nie przyspiesza ponad globalny
assert H.effective(5, 30, "auto") == 30 and H.effective(60, 30, "auto") == 60 and H.effective(5, None, "auto") == 5
assert H.effective(5, 30, "global") == 5          # nadpisanie na ryzyko użytkownika
assert H.effective(5, 30, "15") == 15 and H.effective(30, 30, "10") == 30   # stały odstęp nie jest krótszy niż globalny
assert H.skips(5, 5) == 0 and H.skips(5, 30) == 5 and H.skips(5, 12) == 1 and H.skips(1, 600) == 99 and H.skips(0, 30) == 0
# progi statusu: polityka zwalnia raporty do 30 s, a mediana próbek ciągle pokazuje 5 s -> liczymy od 30 s
assert H.expected_gap(5.0, 60, 30) == 30 and H.expected_gap(None, 60, None) == 60 and H.expected_gap(40.0, 5, 30) == 40
print("test_hwpolicy: OK")
