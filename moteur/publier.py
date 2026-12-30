"""Publie par l'API officielle d'Instagram. Simulation par défaut.

python -m moteur.publier C01                montre ce qui serait envoyé
python -m moteur.publier C01 --confirmer    publie réellement

Variables d'environnement, jamais dans un fichier du projet :
  CPA_IG_JETON      jeton du compte (« connexion unifiée » de Meta, commence par EAA)
  CPA_URL_MEDIAS    adresse https publique du dossier sorties/
  CPA_URL_VIDEOS    idem pour les .mp4 (GitHub les sert avec un mauvais type, jsDelivr non)
"""
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date

from moteur.controle import verifier
from moteur.planning import D, TOUT, etat
from moteur.socle import SORTIES

API = "https://graph.facebook.com/v27.0"
COMPTE = "combienparan"


class ErreurApi(Exception):
    def __init__(self, texte, code):
        super().__init__(texte)
        self.code = code


def noter(ident, lien):
    e = etat()
    e["publies"][ident] = {"date": date.today().isoformat(), "lien": lien}
    (D / "etat.json").write_text(json.dumps(e, indent=1, ensure_ascii=False), encoding="utf-8")


def appel(chemin, methode="POST", **champs):
    donnees = urllib.parse.urlencode(champs)
    req = urllib.request.Request(f"{API}/{chemin}" + ("?" + donnees if methode == "GET" else ""),
                                 data=donnees.encode() if methode == "POST" else None, method=methode,
                                 headers={"Authorization": f"Bearer {os.environ['CPA_IG_JETON'].strip()}"})
    try:
        with urllib.request.urlopen(req, timeout=60) as rep:
            return json.load(rep)
    except urllib.error.HTTPError as err:
        raise ErreurApi(f"Instagram répond {err.code} : {err.read().decode('utf-8', 'replace')[:400]}", err.code) from None


def compte():
    """Seul @combienparan peut recevoir une publication, même si le jeton couvre d'autres comptes."""
    vus = appel("me/assigned_instagram_accounts", "GET", fields="id,username")["data"]
    for d in vus:
        if d["username"] == COMPTE:
            return d["id"]
    raise SystemExit(f"Le jeton donne accès à {[d['username'] for d in vus]}, pas à {COMPTE}")


def deja_en_ligne(ig, legende):
    """Évite un doublon si une panne a empêché de noter une publication réussie."""
    for m in appel(f"{ig}/media", "GET", fields="caption,permalink", limit=25)["data"]:
        if (m.get("caption") or "").split() == legende.split():
            return m.get("permalink", m["id"])


def image(ig, url, alt):
    champs = dict(image_url=url, is_carousel_item="true")
    try:
        return appel(f"{ig}/media", **champs, alt_text=alt[:1000])["id"]
    except ErreurApi as err:  # texte alternatif refusé : l'image part sans
        if err.code != 400:
            raise
        return appel(f"{ig}/media", **champs)["id"]


def attendre(ident):
    for _ in range(40):
        s = appel(ident, "GET", fields="status_code")["status_code"]
        if s == "FINISHED":
            return
        if s in ("ERROR", "EXPIRED"):
            raise SystemExit(f"Média refusé par Instagram : {s}")
        time.sleep(8)
    raise SystemExit("Média toujours en traitement : rien n'a été publié.")


def adresse(f):
    images = os.environ.get("CPA_URL_MEDIAS", "https://exemple.invalid")
    base = os.environ.get("CPA_URL_VIDEOS", images) if f.suffix == ".mp4" else images
    return f"{base.rstrip('/')}/{f.relative_to(SORTIES).as_posix()}"


def publier(ident, confirmer=False):
    if ident not in TOUT:
        raise SystemExit(f"{ident} : contenu inconnu")
    if ident in etat()["publies"]:
        raise SystemExit(f"{ident} est déjà publié.")
    pb = verifier(ident, date.today())
    if pb:
        raise SystemExit(f"{ident} bloqué : " + " ; ".join(pb))
    d = SORTIES / ident
    legende = (d / "legende.txt").read_text(encoding="utf-8").strip()
    medias = sorted(d.glob("[0-9]*.jpg")) if ident[0] == "C" else [d / "reel.mp4"]
    if not confirmer:
        print("SIMULATION, rien n'est envoyé.", *map(adresse, medias), "", legende, sep="\n")
        return
    ig = compte()
    if lien := deja_en_ligne(ig, legende):
        noter(ident, lien)
        print("Déjà en ligne, rien renvoyé :", lien)
        return
    if ident[0] == "C":
        alts = [l.split(". ", 1)[1] for l in (d / "alt.txt").read_text(encoding="utf-8").strip().splitlines()]
        enfants = [image(ig, adresse(f), t) for f, t in zip(medias, alts, strict=True)]
        for e in enfants:
            attendre(e)
        boite = appel(f"{ig}/media", media_type="CAROUSEL", children=",".join(enfants), caption=legende)["id"]
    else:
        boite = appel(f"{ig}/media", media_type="REELS", video_url=adresse(medias[0]), cover_url=adresse(d / "couverture.jpg"), caption=legende)["id"]
    attendre(boite)
    pub = appel(f"{ig}/media_publish", creation_id=boite)["id"]
    noter(ident, pub)  # noté tout de suite : protège d'une double publication
    lien = appel(pub, "GET", fields="permalink").get("permalink", pub)
    noter(ident, lien)
    print("Publié :", lien)


if __name__ == "__main__":
    ids = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(ids) != 1:
        sys.exit(__doc__)
    publier(ids[0], "--confirmer" in sys.argv)
