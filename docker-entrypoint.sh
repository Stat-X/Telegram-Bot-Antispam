#!/bin/sh
set -eu

# Keep old installations compatible: seed the Docker volume once from the
# database files used before the project was containerized.
if [ ! -e "$DB_PATH" ] && [ -f /legacy-database/users.db ]; then
    cp /legacy-database/users.db "$DB_PATH"
    echo "Imported existing users database into the Docker volume."
fi

if [ ! -e "$DB_POST_PATH" ] && [ -f /legacy-database/post.db ]; then
    cp /legacy-database/post.db "$DB_POST_PATH"
    echo "Imported existing posts database into the Docker volume."
fi

exec "$@"
