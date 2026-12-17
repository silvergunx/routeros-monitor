"""Domeny obsługiwane przez działającą konfigurację Caddy (z JSON-a z panelu administracyjnego)."""


def hosts_from(cfg):
    """Zbiór nazw hostów ze wszystkich dopasowań `host` w konfiguracji (serwery, trasy, zagnieżdżone podtrasy)."""
    found = set()

    def walk(x):
        if isinstance(x, dict):
            for k, v in x.items():
                if k == "host" and isinstance(v, list):
                    found.update(str(h).lower() for h in v if isinstance(h, str))
                else:
                    walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)

    walk(cfg)
    return found
