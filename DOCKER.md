# Bot auf dem Server aktualisieren und starten

`load_env.sh` bleibt nur auf dem Server und muss alle benötigten Variablen mit `export` setzen. Die Datei wird weder von Git erfasst noch in das Docker-Image kopiert.

```bash
git fetch --all --prune
git pull --ff-only
source /pfad/zu/load_env.sh
sh start.sh
```

`start.sh` baut das Image bei Bedarf neu und startet den Bot im Hintergrund. Der Container heißt `telegram-moderation-bot` und startet nach einem Server-Neustart automatisch wieder (`restart: unless-stopped`).

Falls `load_env.sh` nur Zuweisungen ohne `export` enthält:

```bash
set -a
source /pfad/zu/load_env.sh
set +a
sh start.sh
```

## Nützliche Befehle

```bash
# Logs live ansehen
docker compose logs -f bot

# Nach einem Code-Update neu bauen und starten
sh start.sh

# Bot stoppen
docker compose stop
```

Die SQLite-Datenbanken liegen im benannten Volume `bot_data` und bleiben bei einem Container-Neubau erhalten. Beim ersten Start werden vorhandene Dateien aus `database/users.db` und `database/post.db` automatisch übernommen. Da `*.db` nicht in Git liegt, müssen diese Dateien bei einem neuen Server bei Bedarf vor dem ersten Start separat mitkopiert werden. Danach wird immer der Stand im Docker-Volume verwendet.

`docker compose down` löscht die Daten nicht; nur `docker compose down -v` würde das Volume entfernen.
