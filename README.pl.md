# RouterOS Monitor

[English](README.md) · **Polski**

Panel WWW do monitorowania routerów **MikroTik RouterOS 7** oraz centralne źródło **whitelisty adresów IP**,
którą routery pobierają same. Całość działa w Dockerze (`docker compose`), bez instalowania czegokolwiek na serwerze poza Dockerem.

Interfejs jest dostępny po polsku i angielsku, działa w trybie jasnym i ciemnym oraz na telefonie.

**Spis treści:** [Zrzuty ekranu](#zrzuty-ekranu) · [Co potrafi](#co-potrafi) · [Wymagania](#wymagania) · [Instalacja](#instalacja) · [Aktualizacja](#aktualizacja) · [Konfiguracja](#konfiguracja-env) · [Kopie zapasowe](#kopie-zapasowe) · [Diagnostyka](#diagnostyka) · [Języki](#języki) · [Dokumentacja](#dokumentacja) · [Licencja](#licencja)

## Zrzuty ekranu

<p align="center"><img src="docs/img/routers-dark.png" alt="Lista routerów w ciemnym motywie" width="900"></p>

| | |
|---|---|
| ![Strona routera: CPU, RAM, temperatura, ruch WAN i wykresy](docs/img/router-system-light.png)<br>*Strona routera: CPU, RAM, temperatura, ruch WAN i wykresy* | ![Jakość łącza: sondy, przerwy i nocny test prędkości](docs/img/link-quality-dark.png)<br>*Jakość łącza: sondy, przerwy i nocny test prędkości* |
| ![Klienci Wi-Fi z oceną jakości połączenia](docs/img/wifi-dark.png)<br>*Klienci Wi-Fi z oceną jakości połączenia* | ![Logi routerów wyjaśnione po ludzku, z poradami](docs/img/log-analysis-dark.png)<br>*Logi routerów wyjaśnione po ludzku, z poradami* |
| ![Tryb ustawiania Wi-Fi na żywo (szukanie miejsca dla AP)](docs/img/live-wifi-dark.png)<br>*Tryb ustawiania Wi-Fi na żywo (szukanie miejsca dla AP)* | ![Whitelista i blacklista z gotową regułą firewalla do wklejenia](docs/img/blacklist-light.png)<br>*Whitelista i blacklista z gotową regułą firewalla do wklejenia* |
| ![Test prędkości: wybór silnika i automatyczny wybór najlepszego serwera](docs/img/settings-speedtest-expanded-light.png)<br>*Test prędkości: wybór silnika i automatyczny wybór najlepszego serwera* | ![Kopie zapasowe bazy z limitem rozmiaru](docs/img/settings-backups-light.png)<br>*Kopie zapasowe bazy z limitem rozmiaru* |

<p align="center"><img src="docs/img/mobile-routers-light.png" alt="Działa na telefonie, w jasnym i ciemnym motywie" width="260"> &nbsp; <img src="docs/img/mobile-router-dark.png" alt="Działa na telefonie, w jasnym i ciemnym motywie" width="260"></p>
<p align="center"><em>Działa na telefonie, w jasnym i ciemnym motywie</em></p>

<sub>Zrzuty pokazują fikcyjne dane demonstracyjne (`tools/demo_data.py`); wszystkie nazwy i adresy są zmyślone.</sub>

## Co potrafi

**Monitoring routerów**
- CPU, RAM, dysk, temperatura, uptime, wersja RouterOS i firmware, informacja o dostępnej aktualizacji
- interfejsy i ruch (także łącze WAN), grupy interfejsów, wykresy historii
- klienci DHCP z nazwami urządzeń i stanem online
- klienci Wi-Fi (wifi-qcom / CAPsMAN i starszy wireless) z sygnałem, SNR, prędkością i oceną jakości połączenia
- tunele VPN (WireGuard i inne)
- porty Ethernet każdego routera narysowane w rzędzie: stan łącza, prędkość, dupleks, ruch, bridge i oznaczenie WAN
- topologia sieci (opcjonalna, domyślnie wyłączona): mapa i drzewo routerów, access pointów, urządzeń kablowych i Wi-Fi oraz połączeń VPN, zbudowane z list sąsiadów samych routerów

**Jakość łącza**
- sondy Netwatch: opóźnienie, jitter i utrata pakietów do bramy, a na routerze brzegowym także DNS, HTTP i dostępność internetu w %
- lista przerw z typem (brak internetu / nie działa DNS / nie działa HTTP)
- test prędkości wykonywany przez serwer aplikacji, z wyborem silnika i serwera testowego: **LibreSpeed** (otwartoźródłowy, wbudowany w obraz),
  **Speedtest by Ookla** (ten sam co speedtest.net; dostępny po własnej budowie obrazu) i zapasowo Cloudflare;
  pobieranie, wysyłanie, ping i jitter; codziennie w nocy i na żądanie

**Logi**
- odbiór logów z routerów przez syslog (UDP), kolorowanie wg ważności, potwierdzanie, eksport z zakresem dat
- tłumaczenie typowych komunikatów RouterOS na zrozumiały opis po polsku i zakładka analizy z poradami

**Whitelista i blacklista**
- adresy IP, sieci i domeny w bazie aplikacji; routery pobierają listy skryptami do `/ip firewall address-list`
  (listy `whitelist` i `blacklist`), dla wszystkich routerów albo jednego
- blacklista (banowanie): opcjonalny termin ważności dla banów czasowych, ochrona przed zbanowaniem siebie, serwera aplikacji
  i monitorowanego routera oraz gotowa reguła firewalla do wklejenia (sama aplikacja nigdy nie zmienia firewalla)
- import i eksport, włączanie/wyłączanie wpisów; każdy moduł można wyłączyć w Ustawieniach

**Pozostałe**
- tryb ustawiania / analizy Wi-Fi na żywo (odczyt co 2 s) do szukania najlepszego miejsca dla punktu dostępowego
- użytkownicy z rolami (administrator / podgląd), dziennik zmian
- automatyczne kopie zapasowe bazy z pobieraniem i usuwaniem w panelu oraz opcjonalnym limitem rozmiaru przechowywanych kopii
- HTTPS jednym kliknięciem: podajesz domenę w Ustawieniach, certyfikat Let's Encrypt wystawia się sam (Caddy)

## Zasady projektu

RouterOS Monitor jest darmowy, ma otwarty kod (MIT) i tak ma pozostać. Opiera się na kilku założeniach:

- **Przyjazny dla początkujących.** Nie trzeba znać RouterOS, żeby dostać użyteczny obraz swojej sieci: jedna komenda do wklejenia, komunikaty prostym językiem, rozsądne ustawienia domyślne i krótkie wyjaśnienie wszędzie tam, gdzie pojęcie jest nowe.
- **Bez ingerencji w bezpieczeństwo.** Aplikacja nigdy nie zna haseł do routerów i sama nie zmienia firewalla. Wszystko, co instaluje na routerze, jest wypisane w [docs/ROUTERY.md](docs/ROUTERY.md) i łatwo to usunąć.
- **Pozytywne zaskoczenie.** Dobre ustawienia domyślne, automatyczne wykrywanie zamiast ręcznej konfiguracji i wizualizacje, dzięki którym sieć widać na pierwszy rzut oka.
- **Darmowy i otwarty, bez ukrytych elementów.** Bez telemetrii, bez płatnego wariantu i bez zamkniętych składników w obrazie (opcjonalne programy innych autorów są wypisane w [THIRD_PARTY.md](THIRD_PARTY.md)).
- **Nauka i dzielenie się wiedzą.** RouterOS pozwala mieć za rozsądną cenę monitoring z rodziny rozwiązań, które zwykle kojarzą się z big data. Chcemy, żeby jak najwięcej osób mogło się z tego uczyć i dzielić tym, co zbudują, więc kod, dokumentacja i uzasadnienia są publiczne. Pytania, pomysły i pomoc są mile widziane.

## Wymagania

- serwer z Linuksem (testowane na Ubuntu 26.04 LTS) i Dockerem z wtyczką Compose
- routery MikroTik z **RouterOS 7** (testowane na 7.24), które widzą serwer aplikacji w sieci
- porty na serwerze: TCP 80 i 443 (panel), UDP 514 (logi z routerów)

## Instalacja

1. Zainstaluj Dockera:
   ```
   curl -fsSL https://get.docker.com | sudo sh
   sudo usermod -aG docker $USER
   ```
   Wyloguj się i zaloguj ponownie, żeby grupa `docker` zaczęła działać.
2. Pobierz projekt:
   ```
   git clone https://github.com/silvergunx/routeros-monitor.git
   cd routeros-monitor
   ```
3. Przygotuj konfigurację:
   ```
   cp .env.example .env
   openssl rand -hex 32
   nano .env
   ```
   Ustaw własne `DB_PASSWORD` i `ADMIN_PASSWORD`, a jako `SECRET_KEY` wklej wynik `openssl rand -hex 32`.
   Aplikacja nie wystartuje z przykładowymi hasłami.
4. Uruchom (jedna z dwóch dróg):
   ```
   docker compose pull && docker compose up -d      # gotowy obraz (szybko)
   docker compose up -d --build                     # albo budowa z kodu
   ```
5. Otwórz `http://ADRES_SERWERA/` i zaloguj się danymi z `.env`.
6. Dodaj router (**Routery → Dodaj router**), skopiuj komendę ze strony routera i wklej ją w terminalu RouterOS.
   Po kilkudziesięciu sekundach pojawią się pierwsze dane.
7. Opcjonalnie HTTPS: **Ustawienia → HTTPS**, podaj domenę wskazującą na serwer (porty 80 i 443 muszą być dostępne z internetu).

Szczegóły konfiguracji routerów: [docs/ROUTERY.md](docs/ROUTERY.md).

## Aktualizacja

Wydania są na [stronie Releases](https://github.com/silvergunx/routeros-monitor/releases) i w [CHANGELOG.pl.md](CHANGELOG.pl.md) (wersja angielska: [CHANGELOG.md](CHANGELOG.md)).
Najpierw zrób kopię bazy, potem zaktualizuj wybraną drogą:

```
cd routeros-monitor
touch backups/.now        # kopia bazy przed aktualizacją (po kilkunastu sekundach pojawi się w backups/)
```

**Droga A: gotowy obraz** (bez budowania na serwerze)
```
docker compose pull
docker compose up -d
```

**Przed podmianą plików, jeśli dopisałeś własne bloki stron do `Caddyfile`** (dotyczy wydania, które wprowadziło `sites/`; nowy `Caddyfile` nadpisuje ten plik):
1. Zrób kopię: `cp Caddyfile Caddyfile.bak`.
2. Przenieś własne bloki stron (wszystko poza blokiem globalnym, `:80` i domeną panelu) do `sites/<nazwa>.caddy`.
3. Dopiero potem podmień pliki i uruchom `docker compose up -d`.
4. Sprawdź swoje strony.

Bez tego kroku te strony przestaną działać po aktualizacji, bo nowy `Caddyfile` ich nie zawiera.

Droga A aktualizuje tylko **obraz aplikacji**. Pliki obok `docker-compose.yml` (`docker-compose.yml`, `backup.sh`, `Caddyfile`) nie są częścią obrazu.
Gdy notatki wydania mówią, że któryś się zmienił, pobierz go ponownie (poniżej `main` dla wersji `stable`; dla beta użyj `develop`):
```
cd routeros-monitor
curl -fsSL https://raw.githubusercontent.com/silvergunx/routeros-monitor/main/backup.sh -o backup.sh
curl -fsSL https://raw.githubusercontent.com/silvergunx/routeros-monitor/main/docker-compose.yml -o docker-compose.yml
curl -fsSL https://raw.githubusercontent.com/silvergunx/routeros-monitor/main/Caddyfile -o Caddyfile
mkdir -p sites
docker compose up -d
```
`Caddyfile` i `docker-compose.yml` zmieniły się w wydaniu, które wprowadziło `sites/` i gniazdo administracyjne Caddy (patrz changelog): pobierz oba pliki i utwórz katalog `sites/` jak wyżej.
(Własny `.env` zostaje; nowe zmienne mają wartości domyślne.) W drodze B `git pull` odświeża te pliki za Ciebie.

**Droga B: budowa z kodu**
```
git pull
docker compose up -d --build
```

Potem sprawdź logi: `docker compose logs app --tail 30`.

**Kanały.** `stable` (domyślny) to przetestowane wydanie. Wersje testowe: ustaw `APP_CHANNEL=beta` w `.env` (droga A) albo
`git checkout develop` (droga B). Wersje testowe mogą zawierać błędy, więc nie używaj ich na routerze, do którego nie masz dostępu.
Konkretną wersję przypniesz przez `APP_CHANNEL=1.0.0`.

Baza danych jest w wolumenie Dockera `dbdata`, a `.env` i `backups/` nie są częścią repozytorium, więc aktualizacja ich nie nadpisuje.
Nowe kolumny w bazie aplikacja dodaje sama przy starcie.
**Nie używaj `docker compose down -v`**, bo przełącznik `-v` usuwa wolumen z bazą.

Jeśli zmiana dotyczy skryptów na routerach, w opisie wersji będzie informacja, że trzeba ponownie wkleić komendę konfiguracyjną.

## Konfiguracja (`.env`)

| Zmienna | Domyślnie | Opis |
|---|---|---|
| `UPDATE_CHECK` | `1` | `0` wyłącza sprawdzanie nowych wydań na GitHubie (patrz niżej) |
| `OUI_DOWNLOAD` | `1` | `0` wyłącza pobieranie rejestru producentów kart sieciowych z IEEE przez serwer (przycisk ręczny w Ustawieniach działa nadal; nowe instalacje startują z wyłączonym, patrz karta Prywatność) |
| `CADDY_EXTRA` | `/etc/caddy/sites/*.caddy` | wzorzec plików dodatkowych stron Caddy importowanych po konfiguracji panelu (puste = brak); patrz *Dodatkowe strony w Caddy* |
| `APP_CHANNEL` | `stable` | kanał obrazu: `stable`, `beta` albo konkretna wersja, np. `1.0.0` |
| `DB_PASSWORD` | – | hasło bazy PostgreSQL (ustawiane tylko przy pierwszym starcie bazy) |
| `ADMIN_USER` / `ADMIN_PASSWORD` | `admin` / – | pierwsze konto administratora |
| `SECRET_KEY` | – | klucz sesji, min. 16 znaków (`openssl rand -hex 32`) |
| `RETENTION_DAYS` | `30` | ile dni trzymać pomiary (CPU, RAM, jakość łącza itd.) |
| `IFACE_RETENTION_DAYS` | `7` | ile dni trzymać próbki ruchu interfejsów (największa tabela); starsze są usuwane w tle |
| `HTTP_PORT` / `HTTPS_PORT` | `80` / `443` | porty panelu na serwerze, gdy 80 lub 443 zajmuje inna usługa (wtedy otwórz `http://ADRES:PORT`). Automatyczny certyfikat Let's Encrypt wymaga dostępu do serwera z internetu na portach 80 i 443 |
| `SYSLOG_PORT` | `514` | port UDP na serwerze dla logów z routerów |
| `LOG_RETENTION_DAYS` | `14` | ile dni trzymać logi |
| `TZ` | `Europe/Warsaw` | strefa czasu |
| `BACKUP_HOUR` / `BACKUP_KEEP_DAYS` | `3` / `14` | godzina kopii zapasowej i czas jej przechowywania |
| `BACKUP_INCLUDE_METRICS` | `0` | `1` dołącza do kopii także historię wykresów (pomiary); domyślnie kopie są małe i zawierają logi, dziennik zmian, użytkowników, routery i listy IP, ale bez historii wykresów |
| `SPEEDTEST_TIME` | `03:30:00` | godzina nocnego testu prędkości |
| `SPEEDTEST_STREAMS` | `6` | liczba połączeń w zapasowym teście Cloudflare |

**Powiadomienie o aktualizacji.** Panel (tylko administratorowi) pokazuje znaczek, gdy na GitHubie jest nowsze wydanie. Serwer pyta publiczne
API GitHuba (`api.github.com`) najwyżej co 6 godzin, w tle, i nie wysyła nic poza adresem IP i wersją aplikacji w nagłówku User-Agent.
Wersje testowe (`-beta`) widzą też wydania testowe. Nowe instalacje startują z wyłączonym tym i innymi zapytaniami, które serwer wysyła sam (Ustawienia → Bezpieczeństwo → Prywatność); sprawdzanie wydań wyłączysz na stałe przez `UPDATE_CHECK=0`. Panel nigdy sam się nie aktualizuje.

Nie używaj znaku `$` w wartościach (Compose traktuje go jako zmienną).
Pozostałe ustawienia (interwał odczytu, test prędkości, whitelista, kolejność routerów, HTTPS) są w panelu w zakładce **Ustawienia**.

## Dodatkowe strony w Caddy

Gdy kontener `caddy` jest jedynym wejściem z internetu na hoście, może obsługiwać nie tylko panel, ale też inne kontenery dołączone do sieci
compose albo serwery w sieci lokalnej. Każdą stronę wpisz do osobnego pliku `sites/nazwa.caddy`, np.:

```
# sites/example.caddy
example.com {
	reverse_proxy some-container:8080
}
```

Pliki są dołączane **po** konfiguracji generowanej przez aplikację (jej domena i ustawienia HTTPS), przy każdym starcie kontenera `app` i przy
każdym zapisie ustawień HTTPS, więc restart ich już nie usuwa. Zostają tylko na Twoim serwerze (`sites/*.caddy` jest w `.gitignore`).
Brak katalogu `sites/` albo pusty katalog nie przeszkadza. Zastosowanie zmiany bez restartu:

```
docker compose exec caddy caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile --address unix//run/caddy-admin/admin.sock
```

Ta komenda przeładowuje statyczny `Caddyfile`, w którym nie ma domeny panelu; zapis ustawień HTTPS w panelu (albo restart `app`) wysyła pełną konfigurację ponownie.
Panel administracyjny Caddy nie jest już portem w sieci: to gniazdo we wspólnym wolumenie widocznym tylko dla kontenerów `app` i `caddy`, więc inne kontenery dołączone do sieci nie przepiszą konfiguracji Caddy.

## Kopie zapasowe

Kontener `backup` robi kopię codziennie o `BACKUP_HOUR` do katalogu `./backups`. Kopię na żądanie, pobieranie i usuwanie
znajdziesz w **Ustawienia → Kopie zapasowe bazy**.

Domyślnie kopie zawierają wszystko oprócz historii wykresów (ruch interfejsów, pomiary CPU/RAM i liczba klientów): logi, dziennik zmian,
użytkownicy, routery, ustawienia i listy IP są w kopii. Po przywróceniu wykresy zaczynają od zera. `BACKUP_INCLUDE_METRICS=1` dołącza historię
(kopie są wtedy znacznie większe).

Przywracanie (nadpisuje obecne dane):
```
docker compose stop app
docker compose exec -T db pg_restore -U monitor -d monitor --clean --if-exists < backups/NAZWA_PLIKU.dump
docker compose start app
```
Przeniesienie na nowy serwer: zainstaluj aplikację, skopiuj swój `.env` i plik kopii, uruchom i wykonaj przywracanie.

## Diagnostyka

Rozmiar bazy: `docker compose exec db psql -U monitor -d monitor -c "SELECT relname, pg_size_pretty(pg_total_relation_size(relid)) FROM pg_catalog.pg_statio_user_tables ORDER BY pg_total_relation_size(relid) DESC LIMIT 8;"`.
Zwykle największa jest tabela interfejsów; zmniejsz `IFACE_RETENTION_DAYS`, aby ją odchudzić. Usunięcie starych wierszy zwalnia miejsce na nowe, ale nie zmniejsza plików
na dysku; aby oddać miejsce systemowi, uruchom (na chwilę blokuje tabelę i potrzebuje wolnego miejsca na kopię) `docker compose exec db psql -U monitor -d monitor -c "VACUUM FULL iface_metrics;"`.

```
docker compose ps
docker compose logs -f app caddy
docker compose exec app speedtest --version
```

## Budowa

| Usługa | Obraz | Zadanie |
|---|---|---|
| `app` | Python 3.12, FastAPI | panel, API dla routerów, odbiór syslog, testy prędkości |
| `db` | PostgreSQL 16 | dane |
| `backup` | PostgreSQL 16 | kopie `pg_dump` |
| `caddy` | Caddy 2 | reverse proxy i certyfikaty HTTPS |

Routery same wysyłają dane do aplikacji (`/tool fetch`), więc aplikacja nie potrzebuje loginu ani hasła do routerów.

Bezpieczeństwo: [docs/BEZPIECZENSTWO.md](docs/BEZPIECZENSTWO.md) oraz [SECURITY.md](SECURITY.md) (zgłaszanie błędów).

## Języki

Interfejs działa po polsku i angielsku (przełącznik PL / EN w menu i na ekranie logowania, wybór zapamiętuje ciasteczko). Kolejne języki dodaje się samym plikiem JSON, bez zmian w kodzie: [docs/TRANSLATING.md](docs/TRANSLATING.md).

## Dokumentacja

| Dokument | Co zawiera |
|---|---|
| [Releases](https://github.com/silvergunx/routeros-monitor/releases) i [CHANGELOG.pl.md](CHANGELOG.pl.md) | co zmieniło się w każdej wersji i co trzeba zrobić na routerach lub serwerze po aktualizacji |
| [docs/START.md](docs/START.md) | pierwsze 5 minut dla kogoś, kto nie zna RouterOS: od instalacji do pierwszego obrazu sieci |
| [docs/ROUTERY.md](docs/ROUTERY.md) | co instaluje komenda konfiguracyjna na routerze, reguły firewalla dla whitelisty i blacklisty, routery poza siecią lokalną |
| [docs/NTFY.md](docs/NTFY.md) | powiadomienia przez własny serwer ntfy: jak to działa, przetestowane wersje i minima, instalacja, konta, telefon (Android, iPhone), dostęp spoza domu, rozwiązywanie problemów |
| [docs/BEZPIECZENSTWO.md](docs/BEZPIECZENSTWO.md) i [SECURITY.md](SECURITY.md) | zalecenia bezpieczeństwa i zgłaszanie błędów bezpieczeństwa |
| [docs/TRANSLATING.md](docs/TRANSLATING.md) | jak dodać język |
| [CONTRIBUTING.md](CONTRIBUTING.md) | gałęzie (`main` stabilna, `develop` beta), testy, wydawanie wersji |
| [THIRD_PARTY.md](THIRD_PARTY.md) | licencje dołączonych składników (LibreSpeed CLI) i opcjonalnego programu Ookla |

Pytania i zgłoszenia błędów: [GitHub Issues](https://github.com/silvergunx/routeros-monitor/issues).

## Licencja

Kod projektu: [MIT](LICENSE).

Obraz zawiera **LibreSpeed CLI** (LGPL-3.0, bez zmian) do testu prędkości; licencje dołączonych składników są w [THIRD_PARTY.md](THIRD_PARTY.md).
Działa bez udostępniania wyników, więc do publicznych serwerów LibreSpeed trafia tylko ruch testowy.

Przy własnej budowie obrazu (`docker compose up -d --build`) pobierany jest dodatkowo program **Speedtest CLI firmy Ookla**, który nie jest częścią
tego repozytorium i ma własną licencję (użytek osobisty, niekomercyjny); aplikacja uruchamia go z akceptacją licencji i polityki prywatności Ookla.
Gotowe obrazy go **nie zawierają** (w Ustawieniach jest wtedy podpowiedź, jak zbudować obraz z Ooklą). Zawsze możesz wybrać silnik LibreSpeed lub Cloudflare.

Projekt nie jest powiązany z MikroTik, Ookla ani Cloudflare. Nazwy należą do ich właścicieli.
