#!/usr/bin/env bash

USER="app"
DB="app_db"
CONTAINER="pg-backup-demo"

if [ -z "$1" ]; then
  echo "Usage : ./restore.sh <fichier.sql>"
  exit 1
fi

FILE="$1"

docker exec -i $CONTAINER psql -U $USER -d $DB < $FILE

echo "Restauration terminée depuis : $FILE"

