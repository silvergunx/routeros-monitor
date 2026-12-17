"""Polityka częstotliwości raportowania routera: ustawienie globalne, rekomendacja klasy sprzętu i nadpisanie przez użytkownika.

Profil tylko ogranicza: nigdy nie przyspiesza ponad interwał globalny (harmonogram na routerze działa z interwałem globalnym,
a skrypt pomija część uruchomień na polecenie serwera)."""
SKIP_MAX = 99
FIXED_CHOICES = (5, 10, 15, 30, 60)


def parse_mode(v):
    """'auto', 'global' albo liczba sekund z FIXED_CHOICES -> znormalizowany tryb; inne wartości dają 'auto'."""
    v = str(v or "").strip().lower()
    if v in ("auto", "global"):
        return v
    return v if v.isdigit() and int(v) in FIXED_CHOICES else "auto"


def effective(base, rec, mode):
    """Efektywny odstęp między raportami (s): auto = nie szybciej niż rekomenduje klasa, global = interwał globalny (na ryzyko
    użytkownika), liczba = stały odstęp; nigdy krócej niż interwał globalny `base`."""
    mode = parse_mode(mode)
    if mode == "global":
        return base
    if mode == "auto":
        return max(base, rec or 0)
    return max(base, int(mode))


def skips(base, eff):
    """Ile kolejnych uruchomień skryptu monitora router ma pominąć po udanym raporcie (0 = wysyłaj za każdym razem)."""
    if not base or base <= 0:
        return 0
    return min(SKIP_MAX, max(0, round(eff / base) - 1))


def expected_gap(measured, interval, eff):
    """Odstęp między raportami, od którego liczymy progi „brak odpowiedzi” i offline: zmierzony (albo interwał z ustawień),
    ale nie krótszy niż odstęp wynikający z polityki, bo serwer wie o zwolnieniu, zanim mediana próbek je zauważy."""
    g = measured or interval
    return max(g, eff) if eff else g
