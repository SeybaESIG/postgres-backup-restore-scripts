#!/usr/bin/env bash

# Variables
USER="app"
DB="app_db"
CONTAINER="pg-backup-demo"
BACKUP_DIR="./backups"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
FILE="$BACKUP_DIR/backup_$TIMESTAMP.sql"

mkdir -p $BACKUP_DIR

docker exec $CONTAINER pg_dump -U $USER $DB > $FILE

echo "Backup créé : $FILE"

