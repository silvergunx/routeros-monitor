# Additional sites in Caddy / Dodatkowe strony w Caddy

**EN.** Caddy can serve more than the panel: other containers joined to the compose network or servers in your
local network. Put each site in its own file here, named `something.caddy`; the files are imported after the
configuration the application generates, both at start and whenever you save the HTTPS settings, so they survive
restarts. The `*.caddy` files stay on your server only (they are listed in `.gitignore`).

```
# sites/example.caddy
example.com {
	reverse_proxy some-container:8080
}
```

Apply a change without restarting anything:

```
docker compose exec caddy caddy reload --config /etc/caddy/Caddyfile --adapter caddyfile --address unix//run/caddy-admin/admin.sock
```

Note: this reloads the static `Caddyfile`, which does not contain the panel's own domain. Saving the HTTPS settings
in the panel (or restarting the `app` container) sends the full configuration, including these files, again.

**PL.** Caddy może obsługiwać nie tylko panel, ale też inne kontenery dołączone do sieci compose albo serwery w sieci
lokalnej. Każdą stronę wpisz do osobnego pliku `nazwa.caddy` w tym katalogu. Pliki są dołączane po konfiguracji
generowanej przez aplikację, przy starcie i przy każdym zapisie ustawień HTTPS, więc przetrwają restarty. Pliki
`*.caddy` zostają tylko na Twoim serwerze (są w `.gitignore`).

Przeładowanie po zmianie, bez restartu: komenda powyżej. Uwaga: przeładowuje ona statyczny `Caddyfile`, w którym nie ma
domeny panelu. Zapis ustawień HTTPS w panelu (albo restart kontenera `app`) wysyła pełną konfigurację razem z tymi plikami.
