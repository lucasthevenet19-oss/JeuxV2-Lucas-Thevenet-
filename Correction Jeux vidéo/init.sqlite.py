import sqlite3
from pathlib import Path

dossier = Path(__file__).resolve().parent
fichier_db = dossier / "db.db"
fichier_sql = dossier / "init.sql"

connexion = sqlite3.connect(fichier_db)
try:
    connexion.execute("PRAGMA foreign_keys = ON")
    connexion.executescript(fichier_sql.read_text(encoding="utf-8"))
finally:
    connexion.close()

print(f"Base créée et remplie : {fichier_db}")