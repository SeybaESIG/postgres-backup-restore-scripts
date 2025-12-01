# **PostgreSQL – Scripts de Backup & Restore (Bash + Python)**

## **Description**
Petit projet montrant comment automatiser la sauvegarde et la restauration d’une base PostgreSQL à l’aide de scripts Bash et Python. Une base PostgreSQL de test tourne dans Docker pour permettre d’exécuter les opérations sans configuration locale.

## **Fonctionnalités**

* Sauvegarde PostgreSQL via script Bash
* Restauration PostgreSQL via script Bash
* Sauvegarde PostgreSQL en Python
* Restauration PostgreSQL en Python
* Base PostgreSQL dockerisée pour tester les opérations
* Structure de projet simple et claire

## **Structure du projet**

```
postgres-backup-restore-scripts/
├── scripts/
│   ├── backup.sh
│   ├── restore.sh
│   ├── backup.py
│   └── restore.py
├── docker-compose.yml
├── .gitignore
└── README.md
```

## **Prérequis**
Docker  
Docker Compose  
Bash  
Python 3  

## **Installation**
git clone [https://github.com/SeybaESIG/postgres-backup-restore-scripts.git](https://github.com/SeybaESIG/postgres-backup-restore-scripts.git)  
cd postgres-backup-restore-scripts  
docker compose up -d

## **Version Bash**

**Créer un backup** 
```
./scripts/backup.sh
```

**Restaurer un backup**
```
./scripts/restore.sh backups/<nom_du_fichier.sql>
```

## **Version Python**

**Créer un backup** 
```
python scripts/backup.py
```
**Restaurer un backup**
```
python scripts/restore.py backups/<nom_du_fichier.sql>
```

## **Licence**
Libre d’utilisation pour toute expérimentation ou amélioration personnelle.
