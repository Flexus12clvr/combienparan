"""Publie ce qui est arrivé à l'heure prévue. Lancé par GitHub Actions.

python -m moteur.robot              publie si CPA_ACTIF vaut « oui », sinon dit ce qui partirait
python -m moteur.robot --verifier   teste le jeton, le compte et les fichiers, sans rien publier
"""
import json
import os
import sys
import urllib.request
from datetime import datetime, time, timedelta
from zoneinfo import ZoneInfo

from moteur import publier
from moteur.planning import D, TOUT, etat, programme
from moteur.socle import SORTIES

HEURE = time(19, 0)  # heure de Paris
RETARD_MAX = timedelta(hours=16)  # au-delà, deux contenus se suivraient de trop près


def trier(e, maintenant):
    """(à publier, manqués) parmi les contenus ni publiés ni déjà signalés."""
    dus = [(datetime.combine(j, HEURE), i) for j, i in programme(e) if i not in e["publies"] and i not in e.get("manques", [])]
    return [i for d, i in dus if d <= maintenant <= d + RETARD_MAX], [i for d, i in dus if maintenant > d + RETARD_MAX]


def verifier():
    jeton = os.environ.get("CPA_IG_JETON", "").strip()
    if not jeton or len(jeton.split()) > 1 or not jeton.isascii():
        raise SystemExit("Secret CPA_IG_JETON absent, vide, ou contenant autre chose que le jeton")
    ig = publier.compte()
    publier.appel(f"{ig}/content_publishing_limit", "GET")
    publier.appel(f"{ig}/media", "GET", fields="caption,permalink", limit=1)
    try:
        d = publier.appel("debug_token", "GET", input_token=jeton)["data"]
        if "instagram_content_publish" not in d.get("scopes", ["instagram_content_publish"]):
            raise SystemExit("Il manque l'autorisation instagram_content_publish")
        fin = f"valable jusqu'au {datetime.fromtimestamp(d['expires_at']):%d/%m/%Y}" if d.get("expires_at") else "sans date de fin"
    except publier.ErreurApi:
        fin = "d'échéance inconnue"
    ko, fichiers = 0, [f for i in TOUT for f in sorted((SORTIES / i).iterdir()) if f.suffix in (".jpg", ".mp4")]
    for f in fichiers:
        u = publier.adresse(f)
        try:
            with urllib.request.urlopen(urllib.request.Request(u, method="HEAD"), timeout=30) as r:
                genre = r.headers.get("Content-Type", "")
        except OSError as err:
            genre = str(err)
        if not genre.startswith("image/jpeg" if f.suffix == ".jpg" else "video/mp4"):
            ko += 1
            print("KO", u, genre)
    actif = "ACTIF" if os.environ.get("CPA_ACTIF") == "oui" else "EN PAUSE"
    print(f"::{'error' if ko else 'notice'}::robot {actif}, compte {publier.COMPTE} relié, jeton {fin}, {len(fichiers) - ko} fichiers accessibles sur {len(fichiers)}")
    sys.exit(ko > 0)


def main():
    maintenant = datetime.now(ZoneInfo("Europe/Paris")).replace(tzinfo=None)
    actif, e = os.environ.get("CPA_ACTIF") == "oui", etat()
    a_publier, manques = trier(e, maintenant)
    print(f"{maintenant:%d/%m/%Y %H:%M} | robot {'actif' if actif else 'en pause'} | à publier : {a_publier} | manqués : {manques}")
    if not actif:
        return
    if manques:
        e["manques"] = e.get("manques", []) + manques
        (D / "etat.json").write_text(json.dumps(e, indent=1, ensure_ascii=False), encoding="utf-8")
    for i in a_publier[:1]:
        publier.publier(i, True)
    if manques:  # l'échec déclenche un e-mail de GitHub, une seule fois par contenu
        raise SystemExit(f"Non publiés, à replacer dans le calendrier : {manques}")


if __name__ == "__main__":
    try:
        verifier() if "--verifier" in sys.argv else main()
    except (Exception, SystemExit) as err:
        if isinstance(err, SystemExit) and not isinstance(err.code, str):
            raise
        t = f"{type(err).__name__} : {err}".replace(os.environ.get("CPA_IG_JETON", "").strip() or "\0", "***").replace("\n", " ")
        print(f"::error::{t}")
        sys.exit(1)
