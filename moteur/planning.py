"""Génère CONTENT_CALENDAR.md, CONTENT_LIBRARY.md et ANALYTICS.md depuis data/.

python -m moteur.planning                      met à jour les documents
python -m moteur.planning --debut 2027-01-11   décale tout le lancement
python -m moteur.planning --publie C01 https://www.instagram.com/p/...   note une publication réelle
"""
import csv
import json
import sys
from datetime import date, datetime, timedelta

from contenu.publications import CARROUSELS, REELS
from moteur.socle import PRIX, RACINE

D = RACINE / "data"
JOURS = "lundi mardi mercredi jeudi vendredi samedi dimanche".split()
# (décalage en jours depuis le lundi de lancement, contenu)
ORDRE = [(0, "C01"), (1, "R01"), (2, "C03"), (4, "C06"), (6, "R02"), (7, "C02"), (8, "R04"), (9, "C05"), (11, "C10"), (13, "R03"),
         (14, "C04"), (16, "C07"), (18, "C08"), (20, "R05"), (21, "C11"), (23, "C12"), (25, "C09"), (27, "R06"),
         # février
         (28, "C13"), (29, "R07"), (30, "C14"), (32, "C15"), (34, "R08"), (35, "C16"), (36, "R09"), (37, "C17"), (39, "C18"), (41, "R10"),
         (42, "C19"), (44, "C20"), (46, "C21"), (48, "R11"), (49, "C22"), (51, "C23"), (53, "C24"), (55, "R12")]
TOUT = {x["id"]: x for x in CARROUSELS + REELS}


def etat():
    f = D / "etat.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {"debut": "2027-01-04", "publies": {}}


def programme(e):
    d0 = date.fromisoformat(e["debut"])
    return [(d0 + timedelta(days=n), i) for n, i in ORDRE]


def expiration(ident):
    dates = [PRIX[c]["expire"] for c in TOUT[ident]["cles"] if c in PRIX]
    return min(dates) if dates else None


def main(a):
    e = etat()
    if "--debut" in a:
        d = date.fromisoformat(a[a.index("--debut") + 1])
        if d.weekday():
            sys.exit("Le lancement doit tomber un lundi.")
        e["debut"] = d.isoformat()
    if "--publie" in a:
        i = a.index("--publie")
        ident, lien = a[i + 1], a[i + 2]
        if ident not in TOUT or not lien.startswith("https://www.instagram.com/"):
            sys.exit("Identifiant inconnu ou lien Instagram absent.")
        e["publies"][ident] = {"date": date.today().isoformat(), "lien": lien}
    (D / "etat.json").write_text(json.dumps(e, indent=1, ensure_ascii=False), encoding="utf-8")
    stamp = f"*Document généré par `python -m moteur.planning` le {datetime.now():%d/%m/%Y}. Ne pas modifier à la main.*\n\n"

    cal = "# Calendrier éditorial\n\n" + stamp + "Heure proposée : 19 h. C'est une hypothèse à remplacer par les heures réelles de votre audience.\n\n| Date | Contenu | Format | Sujet | État |\n|---|---|---|---|---|\n"
    for d, i in programme(e):
        st = "publié" if i in e["publies"] else "manqué, à replacer" if i in e.get("manques", []) else "prêt, non publié"
        cal += f"| {JOURS[d.weekday()]} {d:%d/%m/%Y} | [{i}](sorties/{i}/) | {'Reel' if i[0] == 'R' else 'Carrousel'} | {TOUT[i]['titre']} | {st} |\n"
    d0 = date.fromisoformat(e["debut"])
    cal += "\n## Stories de lancement\n\n" + "\n".join(f"- {d0 + timedelta(days=n):%d/%m} : `sorties/stories/{s}.jpg`. {t}" for n, s, t in [
        (0, "s1", "Présentation du compte."), (14, "s2", "Ajouter le sticker Question « Combien par mois ? »."), (15, "s3", "La réponse, avec le lien vers C04."), (20, "s4", "Récolter les sujets du mois suivant.")]) + "\n"
    (RACINE / "CONTENT_CALENDAR.md").write_text(cal, encoding="utf-8")

    bib = "# Bibliothèque de contenus\n\n" + stamp + f"{len(CARROUSELS)} carrousels, {len(REELS)} Reels, 4 stories. Publiés : {len(e['publies'])}.\n\n| ID | Sujet | Rubrique | Objectif | Chiffres valables jusqu'au | État |\n|---|---|---|---|---|---|\n"
    for i, x in TOUT.items():
        pub = e["publies"].get(i)
        bib += f"| [{i}](sorties/{i}/) | {x['titre']} | {x.get('rubrique', 'Reel')} | {x.get('objectif', 'Portée : faire découvrir le compte')} | {expiration(i) or 'sans limite'} | {'publié le ' + pub['date'] + ' : ' + pub['lien'] if pub else 'prêt, non publié'} |\n"
    (RACINE / "CONTENT_LIBRARY.md").write_text(bib, encoding="utf-8")

    lignes = lambda f: list(csv.DictReader((D / f).open(encoding="utf-8")))
    compte, stats = lignes("compte.csv"), lignes("stats.csv")
    ana = "# Performances\n\n" + stamp
    if not compte and not stats:
        ana += "**Aucune donnée réelle : rien n'est encore publié.** Aucune estimation n'est affichée ici.\n\n"
    if compte:
        ana += "## Compte\n\n| Semaine | Abonnés | Évolution | Portée | Vues | Clics | Conversions | Revenus | Dépenses | Résultat |\n|---|---|---|---|---|---|---|---|---|---|\n"
        avant = None
        for c in compte:
            n = int(c["abonnes"])
            ana += f"| {c['semaine']} | {n} | {'' if avant is None else f'{n - avant:+d}'} | {c['portee']} | {c['vues']} | {c['clics']} | {c['conversions']} | {c['revenus']} € | {c['depenses']} € | {float(c['revenus'] or 0) - float(c['depenses'] or 0):.2f} € |\n"
            avant = n
    if stats:
        taux = lambda s: (int(s["enregistrements"]) + 2 * int(s["partages"])) / max(1, int(s["portee"]))
        ana += "\n## Publications, de la meilleure à la moins bonne\n\nIndice : (enregistrements + 2 × partages) ÷ portée.\n\n| ID | Sujet | Portée | Vues | J'aime | Commentaires | Partages | Enregistrements | Indice |\n|---|---|---|---|---|---|---|---|---|\n"
        for s in sorted(stats, key=taux, reverse=True):
            ana += f"| {s['id']} | {TOUT[s['id']]['titre']} | {s['portee']} | {s['vues']} | {s['jaime']} | {s['commentaires']} | {s['partages']} | {s['enregistrements']} | {taux(s):.1%} |\n"
    ana += """
## Relevé du lundi

Remplir `data/compte.csv` (une ligne par semaine) et `data/stats.csv` (une ligne par publication, 7 jours après la mise en ligne), puis relancer la commande. Les chiffres viennent de l'écran Statistiques d'Instagram.

## Règles de décision

- Après 12 publications : refaire deux variantes des 3 meilleurs indices, abandonner le format du plus faible.
- Reel dont moins de la moitié des vues dépasse 3 secondes : changer l'accroche, garder le sujet.
- Portée forte et peu d'enregistrements : ajouter une page « à garder » (table, formule).
- Avant 12 publications, ne rien conclure : l'échantillon est trop petit.
"""
    (RACINE / "ANALYTICS.md").write_text(ana, encoding="utf-8")
    print("calendrier, bibliothèque et performances à jour")


if __name__ == "__main__":
    main(sys.argv[1:])
