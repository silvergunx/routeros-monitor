# Bezpieczeństwo

- **Sekrety tylko w `.env`.** Plik jest w `.gitignore` i nigdy nie trafia do repozytorium. Aplikacja nie wystartuje
  z przykładowymi hasłami ani z `SECRET_KEY` krótszym niż 16 znaków.
- **Hasła użytkowników** są przechowywane jako skróty z solą, nie jawnym tekstem.
- **Role:** administrator może zmieniać ustawienia, routery i whitelistę; konto podglądu tylko przegląda.
- **Token routera** w adresie komendy konfiguracyjnej działa jak hasło. Bez HTTPS przechodzi przez sieć jawnym tekstem,
  dlatego przy routerach łączących się przez internet włącz HTTPS (Ustawienia → HTTPS) albo użyj VPN.
- **Panel w internecie:** najlepiej udostępniaj go tylko w sieci lokalnej lub przez VPN. Jeśli musi być publiczny, włącz HTTPS
  i używaj silnych haseł.
- **Panel administracyjny Caddy** nie jest portem w sieci: działa przez gniazdo unix we wspólnym wolumenie, widocznym tylko dla kontenerów `app` i `caddy`. Inne kontenery dołączone do sieci compose nie mogą przepisać konfiguracji Caddy.
- **Zasięg sieci** (Ustawienia → Bezpieczeństwo → Zasięg sieci): panel tylko słucha routerów i nigdy nie łączy się z nimi ani niczego na nich nie zmienia. Możesz dodatkowo zamknąć przyjmowanie danych od routerów do sieci prywatnych i VPN (domyślnie wyłączone, bo routery poza siecią lokalną przestałyby raportować) oraz zabronić modułom, w których serwer sam łączy się z urządzeniami (sondy, SNMP), sięgania pod adresy publiczne (domyślnie włączone). Nie wystawiaj SNMP do internetu. Własną listę sieci (np. adresację VPN) dopisujesz w „Dodatkowe dozwolone sieci”; panel pokazuje adresy, z których routery faktycznie się łączą, i ostrzega przed odcięciem któregoś.
- **Prywatność** (Ustawienia → Bezpieczeństwo → Prywatność): serwer panelu sam pyta internet tylko o to, na co się zgodzisz: nowe wydania panelu (GitHub), najnowszą wersję RouterOS (MikroTik) i rejestr producentów (IEEE). Nowe instalacje startują z tym wyłączonym, a „Tryb lokalny” wyłącza wszystko naraz. Wykresy są dostarczane razem z panelem, więc przeglądarka niczego nie pobiera z zewnątrz.
- **Syslog (UDP 514)** nie ma uwierzytelniania; ogranicz port w firewallu serwera do adresów routerów, np.:
  ```
  sudo ufw allow from 192.168.88.0/24 to any port 514 proto udp
  ```
- **Kopie zapasowe** w `./backups` zawierają całą bazę (w tym skróty haseł i tokeny routerów). Nie udostępniaj ich.
- **Zasoby zewnętrzne:** wykresy (Chart.js) są dostarczane razem z panelem, a zapytania serwera do internetu (nowe wydania panelu, wersje RouterOS,
  rejestr producentów) włączasz w karcie Prywatność; test prędkości łączy się z serwerami Ookla lub Cloudflare, gdy sam go uruchomisz.

Znalazłeś problem z bezpieczeństwem? Zgłoś go w zakładce Issues bez publikowania szczegółów pozwalających go wykorzystać.
