import os
import subprocess
import sys

USER = "app"
DB = "app_db"
CONTAINER = "pg-backup-demo"

if len(sys.argv) < 2:
    print("Usage : python restore.py <fichier.sql>")
    sys.exit(1)

file = sys.argv[1]

cmd = f"docker exec -i {CONTAINER} psql -U {USER} -d {DB}"

with open(file, "r") as f:
    subprocess.run(cmd, shell=True, stdin=f)

print(f"Restauration terminée depuis : {file}")

