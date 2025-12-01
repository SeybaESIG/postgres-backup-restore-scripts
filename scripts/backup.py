import os
import datetime
import subprocess

USER = "app"
DB = "app_db"
CONTAINER = "pg-backup-demo"

backup_dir = "./backups"
os.makedirs(backup_dir, exist_ok=True)

timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
output_file = f"{backup_dir}/backup_{timestamp}.sql"

cmd = f"docker exec {CONTAINER} pg_dump -U {USER} {DB}"

with open(output_file, "w") as f:
    subprocess.run(cmd, shell=True, stdout=f)

print(f"Backup créé : {output_file}")

