"""Sauvegarde de la base CinéVault (table movies) dans backups/movies-backup.json.
Lecture seule avec la clé publique : aucun secret nécessaire."""
import json
import os
import sys
import urllib.request

SU = os.environ.get("SUPABASE_URL", "https://dnzrpvyeiyxplrcomsuo.supabase.co")
SK = "sb_publishable_xQ7sFvWkvQnrflE1ZZUzmQ_BxRRro3I"  # clé publique
FICHIER = "backups/movies-backup.json"


def recuperer():
    rows, offset = [], 0
    while True:
        url = f"{SU}/rest/v1/movies?select=*&order=id.asc&limit=1000&offset={offset}"
        req = urllib.request.Request(url, headers={"apikey": SK})
        with urllib.request.urlopen(req, timeout=60) as resp:
            page = json.loads(resp.read().decode("utf-8"))
        rows.extend(page)
        if len(page) < 1000:
            return rows
        offset += 1000


def main():
    rows = recuperer()
    if not rows:
        sys.exit("Sauvegarde annulée : la base renvoie 0 ligne (on garde l'ancienne sauvegarde).")
    if os.path.exists(FICHIER):
        try:
            ancien = len(json.load(open(FICHIER, encoding="utf-8")))
        except Exception:
            ancien = 0
        if ancien and len(rows) < ancien * 0.7:
            sys.exit(f"Sauvegarde annulée : {len(rows)} lignes contre {ancien} avant (baisse suspecte).")
    os.makedirs(os.path.dirname(FICHIER), exist_ok=True)
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=1, sort_keys=True)
    print(f"{len(rows)} lignes sauvegardées dans {FICHIER}")


if __name__ == "__main__":
    main()
