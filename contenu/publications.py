"""Contenus de Combien par an. Chaque montant est calculé depuis data/ : ne jamais écrire un résultat à la main."""
from moteur.socle import USAGES, eur, kwh_an, nb, p, u

J = 365
JT = 218  # jours travaillés (hypothèse affichée)

# --- calculs partagés -------------------------------------------------
abos = p("abos") * 12
ecart_abos = (49 - 31.5) * 12
watt = 24 * J / 1000 * p("elec")
robinet = u("robinet") * J / 1000 * p("eau")
chasse = u("chasse") * J / 1000 * p("eau")
# 1 litre porté de 15 à 38 °C : 1,163 Wh par litre et par degré, sans pertes
litre_eau = p("eau") / 1000
litre_chaleur = 1.163 * (38 - 15) / 1000 * p("elec")
litre_chaud = litre_eau + litre_chaleur
douche_a, douche_b = (u(k) * litre_chaud * J for k in ("douche_min", "douche_max"))
bain_a, bain_b = (u(k) * litre_chaud * J for k in ("bain_min", "bain_max"))
degre_maison = kwh_an("chauffage_maison") * u("degre")
degre_appart = kwh_an("chauffage_appart") * u("degre")
box = kwh_an("box")
box_nuit = box * 8 / 24
paquet = 14
km10 = 10 * JT * 6.5 / 100 * p("e10")
seuil_hc = (p("elec_hp") - p("elec")) / (p("elec_hp") - p("elec_hc"))


def hphc(total, part):
    return total * ((1 - part) * p("elec_hp") + part * p("elec_hc"))


gain_40 = 4000 * p("elec") - hphc(4000, .40)
perte_15 = hphc(4000, .15) - 4000 * p("elec")
TOP = ["combine", "congelateur", "frigo", "cave_vin", "seche_linge", "plaque", "tele", "lave_vaisselle", "four", "box"]
OUBLIES = ["piscine", "deshu", "aquarium", "camera", "cave_vin"]
elec_txt = f"{nb(p('elec'), 4)} €"
barres = lambda cles: [(USAGES[c]["nom"], kwh_an(c)) for c in cles]

CARROUSELS = [
    dict(id="C01", rubrique="habitudes", picto="piece", valeur=1 * J, titre="1 € par jour, ça fait combien par an ?",
         objectif="Enregistrements : la table à garder", cles=[], src=["calcul"],
         pages=[
             ("liste", "La table à garder", [("1 €/jour", f"{eur(365)} par an"), ("1 €/semaine", f"{eur(52)} par an"), ("1 €/mois", f"{eur(12)} par an"), ("1 € par jour travaillé", f"{eur(JT)} par an, pour {JT} jours")]),
             ("barres", "Trois dépenses courantes", [("2,50 € par jour travaillé", 2.5 * JT), ("9,99 € par mois", 9.99 * 12), ("6 € par semaine", 6 * 52)], "Montants donnés en exemple. Remplacez-les par les vôtres."),
             ("texte", "Pourquoi l'année ?", ["Un prix au jour paraît petit. Un prix au mois se fait oublier.", "À l'année, tout est dans la même unité. On peut enfin comparer un café, un abonnement et un frigo."]),
             ("fin", "Une dépense quotidienne × 365", "Laquelle voulez-vous qu'on calcule ?")],
         legende="1 € par jour, c'est 365 € par an. Dit comme ça, on ne regarde plus la dépense de la même façon.\n\nIci, on ramène tout à l'année : les appareils, les abonnements, l'eau, les trajets. Le calcul est toujours affiché, pour que vous puissiez le refaire avec vos chiffres.\n\nÉcrivez une dépense en commentaire : elle peut devenir une prochaine publication.",
         tags="#budget #economies #depenses #argent #combienparan"),
    dict(id="C02", rubrique="énergie", picto="prise", valeur=sum(kwh_an(c) for c in TOP), titre="10 appareils classés par ce qu'ils coûtent",
         accroche_val="par an, à eux dix",
         objectif="Partages et enregistrements : le classement de référence", cles=["elec"] + TOP, src=["ademe"],
         pages=[
             ("barres", "De 1 à 5", barres(TOP[:5]), "En euros par an."),
             ("barres", "De 6 à 10", barres(TOP[5:]), "Même échelle que la page précédente."),
             ("texte", "Le froid gagne, et de loin", [f"Un frigo combiné et un congélateur coûtent {eur(kwh_an('combine') + kwh_an('congelateur'))} par an à eux deux.", "Ils ne chauffent rien, mais ils tournent jour et nuit. La durée compte plus que la puissance."]),
             ("texte", "Ce qui n'est pas dans la liste", [f"Le chauffage électrique d'une maison : {eur(kwh_an('chauffage_maison'))} par an en moyenne.", f"Le ballon d'eau chaude de 200 litres : {eur(kwh_an('ballon'))}.", "C'est là que se joue la facture."]),
             ("fin", f"kWh de votre appareil × {elec_txt}", "Quel appareil vous surprend le plus ?")],
         legende="Le classement de 10 appareils courants, en euros par an.\n\nLes consommations viennent du panel de l'ADEME, qui mesure de vrais foyers. Nous les avons multipliées par le prix actuel de l'électricité au tarif réglementé.\n\nVotre appareil peut consommer plus ou moins : l'âge, la taille et l'usage changent tout.\n\nÀ enregistrer avant votre prochain achat d'électroménager.",
         tags="#electricite #electromenager #factureelectricite #economiesdenergie #combienparan"),
    dict(id="C03", rubrique="achats", picto="etiquette", valeur=60, titre="60 € à −50 % : vous avez économisé combien ?",
         accroche_val="dépensés, pas économisés", objectif="Partages : contenu de saison (soldes)", cles=[], src=["soldes", "calcul"],
         pages=[
             ("calc", "Le vrai calcul des soldes", [("Prix de départ", "120 €"), ("Remise de 50 %", "− 60 €")], 60, "Si vous comptiez l'acheter, vous gagnez 60 €. Sinon, vous en dépensez 60.", "", "à payer"),
             ("barres", "Le coût par utilisation", [("Manteau à 150 €, porté 100 fois", 1.5), ("Pull à 40 €, porté 10 fois", 4), ("Robe à 60 €, portée 2 fois", 30)], "Prix divisé par le nombre d'utilisations. Exemples.", 2),
             ("liste", "3 questions avant de payer", [("Combien ?", "de fois vais-je m'en servir cette année ?"), ("À la place ?", "de quoi, que je possède déjà ?"), ("Plein tarif ?", "l'aurais-je envisagé sans la remise ?")]),
             ("texte", "Les dates à connaître", ["Dans la plupart des départements, les soldes d'hiver vont du 6 janvier au 9 février 2027.", "Elles durent cinq semaines cette année, au lieu de quatre. Quelques départements ont leurs propres dates."]),
             ("fin", "Prix payé ÷ nombre d'utilisations", "Quel est votre achat le plus rentable ?")],
         legende="Les soldes d'hiver commencent le 6 janvier dans la plupart des départements.\n\nUne remise ne dit pas ce que vous économisez. Elle dit ce que vous payez en moins si vous aviez déjà décidé d'acheter.\n\nLe chiffre utile est le coût par utilisation : le prix, divisé par le nombre de fois où vous vous en servirez.\n\nEnvoyez-le à la personne qui vous accompagne en magasin.",
         tags="#soldes #soldesdhiver #budget #consommation #combienparan"),
    dict(id="C04", rubrique="abonnements", picto="ecran", valeur=abos, titre="Vos abonnements numériques, à l'année",
         objectif="Commentaires : faire compter les abonnés", cles=["abos"], src=[],
         pages=[
             ("calc", "Le calcul", [("Moyenne par foyer en 2026", "41 €"), ("Mois dans l'année", "× 12")], abos, "Streaming et autres abonnements numériques."),
             ("barres", "Ce qu'on croit payer", [("Estimation des foyers, 2025", 31.5 * 12), ("Dépense réelle, 2025", 49 * 12)], f"Un écart de {eur(ecart_abos)} par an."),
             ("liste", "Le tri en 10 minutes", [("1", "Cherchez « abonnement » dans votre application bancaire."), ("2", "Notez chaque montant, multiplié par 12."), ("3", "Barrez ceux que vous n'avez pas ouverts depuis un mois.")]),
             ("texte", "Garder n'est pas une faute", ["Un abonnement utilisé chaque semaine peut être votre loisir le moins cher.", "Le but n'est pas de tout couper. C'est de ne payer que ce qui sert."]),
             ("fin", "Montant mensuel × 12", "Combien en avez-vous trouvé ?")],
         legende=f"41 € par mois en moyenne, soit {eur(abos)} par an et par foyer pour les abonnements numériques.\n\nEn 2025, les foyers estimaient payer 31,50 € par mois. La dépense réelle était de 49 €.\n\nFaites le compte ce soir et donnez votre total en commentaire. Sans le détail, juste le chiffre.",
         tags="#abonnements #streaming #budget #economies #combienparan"),
    dict(id="C05", rubrique="eau", picto="robinet", valeur=robinet, titre="Un robinet qui goutte, laissé un an",
         objectif="Partages : utile à un proche", cles=["eau", "robinet", "chasse"], src=["inc"],
         pages=[
             ("calc", "Le calcul", [("Jusqu'à 120 litres par jour", f"{nb(u('robinet') * J / 1000, 1)} m³"), ("Prix moyen de l'eau", f"× {nb(p('eau'), 2)} €")], robinet, "C'est le haut de la fourchette. Un goutte-à-goutte lent coûte moins."),
             ("barres", "Et la chasse d'eau ?", [("Robinet, jusqu'à", robinet), ("Chasse d'eau, 600 L/jour", chasse)], "Fuite forte et continue pendant un an."),
             ("liste", "Le test du soir", [("Le soir", "Relevez le compteur d'eau, puis ne tirez plus d'eau."), ("Le matin", "Relevez-le avant d'ouvrir un robinet."), ("Il a bougé ?", "Il y a une fuite quelque part.")]),
             ("texte", "Où chercher d'abord", ["Les toilettes : posez du papier sec au fond de la cuvette, au-dessus de l'eau. S'il se mouille tout seul, l'eau coule.", "Ensuite : robinets, groupe de sécurité du ballon, tuyau du jardin."]),
             ("fin", f"Litres par jour × 0,365 × {nb(p('eau'), 2)} €", "Quand avez-vous relevé votre compteur ?")],
         legende=f"Un robinet qui goutte peut perdre jusqu'à 120 litres par jour. Sur un an, au prix moyen de l'eau, cela fait {eur(robinet)}.\n\nUne chasse d'eau qui fuit fort peut coûter bien plus : 600 litres par jour, selon l'Institut national de la consommation.\n\nLe test ne prend que deux relevés de compteur : un le soir, un le matin.\n\nLe prix de l'eau varie beaucoup selon la commune. Le vôtre figure sur votre facture.",
         tags="#fuitedeau #eau #maison #economies #combienparan"),
    dict(id="C06", rubrique="habitudes", picto="agenda", valeur=paquet * J, titre="Un paquet à 14 € par jour, sur un an",
         objectif="Partages : résolutions de janvier", cles=[], src=["tabac", "calcul"],
         pages=[
             ("calc", "Le calcul", [("Prix du paquet", "14 €"), ("Un par jour", "× 365")], paquet * J, "Plusieurs marques passent à ce prix au 1er janvier 2027."),
             ("barres", "Selon le rythme", [("1 paquet par jour", paquet * J), ("1 paquet tous les 2 jours", paquet * J / 2), ("1 paquet par semaine", paquet * 52)], "Au même prix de 14 €."),
             ("texte", "Au bout d'un mois sans", [f"{eur(paquet * 30)} restent sur le compte.", "Astuce : programmez un virement de cette somme vers un livret. L'économie devient visible."]),
             ("texte", "Vous n'êtes pas seul", ["Tabac info service : 39 89, ou tabac-info-service.fr.", "Des professionnels vous accompagnent gratuitement."]),
             ("fin", "Paquets par semaine × 52 × prix", "Qu'est-ce que vous feriez de cette somme ?")],
         legende=f"14 € par jour, c'est {eur(paquet * J)} par an.\n\nDe nouveaux prix du tabac s'appliquent au 1er janvier 2027 et d'autres hausses sont prévues dans l'année.\n\nAucune leçon ici, seulement le calcul. Si vous pensez à arrêter, Tabac info service répond au 39 89.\n\nPour quelqu'un qui cherche une raison de plus : envoyez-lui.",
         tags="#arreterdefumer #resolutions2027 #budget #sante #combienparan"),
    dict(id="C07", rubrique="énergie", picto="prise", valeur=10 * watt, titre="La règle du watt : 10 W branchés toute l'année",
         objectif="Enregistrements : la règle à retenir", cles=["elec"], src=["ademe"],
         pages=[
             ("calc", "Le calcul pour 1 watt", [("24 h × 365 jours", "8,76 kWh"), ("Prix du kWh", f"× {elec_txt}")], None, "À retenir : 1 watt allumé en permanence coûte un peu moins de 2 € par an.", eur(watt, 2)),
             ("barres", "Branché jour et nuit", [("5 watts", 5 * watt), ("10 watts", 10 * watt), ("30 watts", 30 * watt), ("60 watts", 60 * watt)], "Uniquement pour ce qui ne s'éteint jamais."),
             ("liste", "Trouver vos watts", [("Wattmètre", "Il se branche entre la prise et l'appareil. Certains se prêtent."), ("Compteur", "Coupez tout, lisez la puissance qui reste."), ("Notice", "Cherchez « consommation en veille ».")]),
             ("texte", "Inutile de tout débrancher", ["Un chargeur seul consomme très peu. Une machine à expresso en veille : 3 à 4 € par an selon l'ADEME.", "Visez les appareils qui restent tièdes : ils consomment."]),
             ("fin", f"Watts permanents × {nb(watt, 2)} €", "Quel appareil ne s'éteint jamais chez vous ?")],
         legende=f"Une seule règle à retenir : 1 watt branché toute l'année coûte {eur(watt, 2)}.\n\nUn appareil qui tire 10 watts en permanence vous coûte donc {eur(10 * watt)} par an. Attention, la règle ne vaut que pour ce qui tourne 24 h sur 24.\n\nEnregistrez-la, elle vous servira à chaque étiquette.",
         tags="#electricite #veille #factureelectricite #astucemaison #combienparan"),
    dict(id="C08", rubrique="eau", picto="douche", valeur=douche_b, titre="Une douche par jour : jusqu'à combien par an ?",
         objectif="Partages en famille", cles=["eau", "elec", "douche_min", "douche_max", "bain_min", "bain_max"], src=["inc"],
         pages=[
             ("calc", "1 litre chaud = 1 centime", [("L'eau", f"{nb(litre_eau * 100, 3)} c"), ("La chauffer à 38 °C", f"+ {nb(litre_chaleur * 100, 3)} c")], None, "Eau froide à 15 °C, chauffage électrique, hors pertes du ballon.", f"{nb(litre_chaud * 100, 3)} c"),
             ("barres", "Par personne et par an", [("Douche de 30 litres", douche_a), ("Douche de 80 litres", douche_b), ("Bain de 150 litres", bain_a), ("Bain de 200 litres", bain_b)], "Une fois par jour, tous les jours."),
             ("texte", "Deux douches de 5 minutes, deux prix", ["Une douche de 4 à 5 minutes consomme de 30 à 80 litres, selon le débit.", f"Du simple au double, et plus : {eur(douche_b - douche_a)} d'écart par an et par personne."]),
             ("liste", "Mesurer le vôtre", [("Un seau", "Remplissez-le à la douche pendant 30 secondes."), ("× 2", "Vous avez votre débit, en litres par minute."), ("× durée", "Vous avez vos litres, donc vos centimes.")]),
             ("fin", f"Litres par douche × {nb(litre_chaud * J, 2)} €", "Combien de litres pour la vôtre ?")],
         legende=f"Un litre d'eau chaude coûte environ 1 centime : la moitié pour l'eau, la moitié pour la chauffer.\n\nUne douche de 80 litres par jour revient donc à {eur(douche_b)} par an et par personne. À 30 litres, c'est {eur(douche_a)}.\n\nLe calcul suppose un chauffage électrique et ne compte pas les pertes du ballon. Avec une autre énergie, le résultat change.\n\nÀ transmettre à la personne qui reste 20 minutes sous l'eau.",
         tags="#douche #eau #factureeau #economiesdenergie #combienparan"),
    dict(id="C09", rubrique="énergie", picto="box", valeur=box, titre="Votre box internet allumée toute l'année",
         objectif="Commentaires : corriger une idée reçue", cles=["elec", "box"], src=["ademe"],
         pages=[
             ("calc", "Le calcul", [("Consommation moyenne", "92 kWh"), ("Prix du kWh", f"× {elec_txt}")], box, "Électricité seule, sans l'abonnement internet."),
             ("calc", "L'éteindre la nuit", [("8 heures sur 24", "un tiers"), ("Du coût annuel", f"× {eur(box, 2)}")], box_nuit, "En supposant une consommation constante."),
             ("texte", "Et les « 30 € par an » ?", ["On lit souvent qu'éteindre la box économise jusqu'à 30 € par an.", f"À 92 kWh, la box entière coûte {eur(box)}. Il faut donc éteindre aussi le décodeur, la télé ou l'ordinateur."]),
             ("texte", "Avant de l'éteindre", ["Le téléphone fixe, l'alarme et certains objets connectés passent par elle.", "Une prise programmable ne se rentabilise que si elle coupe aussi les appareils voisins."]),
             ("fin", f"92 kWh × votre prix du kWh", "La vôtre reste allumée la nuit ?")],
         legende=f"Une box consomme en moyenne 92 kWh par an, soit {eur(box)} d'électricité au tarif réglementé actuel.\n\nL'éteindre 8 heures par nuit rapporte environ {eur(box_nuit)} par an. C'est mieux que rien, mais loin des 30 € souvent annoncés, qui supposent d'éteindre d'autres appareils.\n\nOn préfère vous donner le petit chiffre exact que le gros chiffre qui fait cliquer.",
         tags="#boxinternet #electricite #ideerecue #economies #combienparan"),
    dict(id="C10", rubrique="énergie", picto="thermo", valeur=degre_maison, titre="1 °C de moins au thermostat",
         objectif="Enregistrements : contenu d'hiver", cles=["elec", "chauffage_maison", "chauffage_appart", "degre"], src=["ademe"],
         pages=[
             ("calc", "Le calcul, en maison", [("Chauffage électrique", eur(kwh_an("chauffage_maison"))), ("1 °C de moins", "× 7 %")], degre_maison, "Moyennes ADEME, au prix actuel du kWh."),
             ("barres", "Selon le logement", [("Maison", degre_maison), ("Appartement", degre_appart)], "Économie moyenne pour 1 °C, chauffage électrique."),
             ("texte", "Pourquoi 7 % ?", ["Plus l'écart avec l'extérieur est grand, plus la maison perd de chaleur.", "Baisser d'un degré réduit cette perte toute la saison, y compris la nuit."]),
             ("liste", "Sans avoir froid", [("La nuit", "Baissez dans les chambres et fermez les volets."), ("En journée", "Baissez avant de partir, pas en rentrant."), ("Programmé", "Un thermostat programmable fait gagner 15 % en moyenne, selon l'ADEME.")]),
             ("fin", "Votre facture de chauffage × 7 %", "À combien chauffez-vous votre salon ?")],
         legende=f"Baisser le chauffage de 1 °C réduit la dépense d'environ 7 %.\n\nPour une maison chauffée à l'électricité, cela fait {eur(degre_maison)} par an en moyenne. Pour un appartement, {eur(degre_appart)}.\n\nCe sont des moyennes : dans une maison mal isolée, l'écart est plus grand. Et le confort des personnes fragiles passe avant l'économie.\n\nÀ combien réglez-vous votre salon ?",
         tags="#chauffage #thermostat #hiver #economiesdenergie #combienparan"),
    dict(id="C11", rubrique="énergie", picto="lune", valeur=gain_40, titre="Heures creuses : gagnant ou perdant ?",
         accroche_val=f"gagnés, ou {eur(perte_15)} perdus", objectif="Enregistrements : aide à la décision", cles=["elec", "elec_hp", "elec_hc"], src=["calcul"],
         pages=[
             ("barres", "Trois prix pour 1 kWh", [("Option Base, à toute heure", p("elec") * 100), ("Heures pleines", p("elec_hp") * 100), ("Heures creuses", p("elec_hc") * 100)], "En centimes, tarif réglementé, 6 kVA.", 2, "c"),
             ("texte", f"Le seuil : {nb(seuil_hc * 100, 1)} %", [f"Il faut consommer plus de {nb(seuil_hc * 100, 1)} % de son électricité en heures creuses pour y gagner.", "En dessous, l'option Base revient moins cher."]),
             ("barres", "Pour 4 000 kWh par an", [("40 % en heures creuses", hphc(4000, .4)), ("Option Base", 4000 * p("elec")), ("15 % en heures creuses", hphc(4000, .15))], f"{eur(gain_40)} gagnés dans un cas, {eur(perte_15)} perdus dans l'autre. Hors abonnement."),
             ("liste", "Où trouver votre part", [("Facture", "Les kWh en heures pleines et creuses y sont séparés."), ("Espace client", "Le détail par mois ou par jour."), ("Ballon", "Un ballon électrique la nuit fait souvent la différence.")]),
             ("fin", "kWh creux ÷ kWh total", "Vous êtes au-dessus du seuil ?")],
         legende=f"L'option heures creuses n'est pas toujours une économie. L'heure creuse est moins chère, mais l'heure pleine coûte plus que l'option Base.\n\nLe point d'équilibre est à {nb(seuil_hc * 100, 1)} % de consommation en heures creuses, au tarif réglementé actuel pour 6 kVA.\n\nVotre part se calcule en une minute avec votre facture : les kWh creux, divisés par le total.\n\nÀ enregistrer avant de changer d'option.",
         tags="#heurescreuses #electricite #factureelectricite #energie #combienparan"),
    dict(id="C12", rubrique="énergie", picto="poisson", valeur=kwh_an("aquarium"), titre="Le gros aquarium, plus cher que deux frigos",
         objectif="Partages : effet de surprise", cles=["elec"] + OUBLIES + ["combine"], src=["ademe"],
         pages=[
             ("barres", "5 appareils qu'on oublie", barres(OUBLIES), "En euros par an, au prix actuel du kWh."),
             ("texte", "Aquarium contre frigo", [f"Un gros aquarium chauffé et éclairé : {eur(kwh_an('aquarium'))} par an.", f"Deux réfrigérateurs combinés : {eur(2 * kwh_an('combine'))}. Un petit aquarium avec une simple pompe : {eur(32 * p('elec'))}."]),
             ("texte", "À prendre avec précaution", ["Le déshumidificateur mesuré tournait toute l'année dans une cave très humide. C'est un cas extrême.", "La caméra est un maximum. La plupart consomment moins."]),
             ("liste", "Où agir", [("Piscine", "Réduisez les heures de filtration hors saison."), ("Cave humide", "Cherchez la cause avant de brancher un appareil."), ("Aquarium", "Couvrez le bac, éloignez-le des courants d'air.")]),
             ("fin", f"kWh mesurés × {elec_txt}", "Vous avez l'un des cinq ?")],
         legende=f"On surveille la télé et le four. On oublie l'aquarium : {eur(kwh_an('aquarium'))} par an pour un grand modèle chauffé et éclairé.\n\nCe sont des mesures de l'ADEME dans une centaine de foyers, au prix actuel de l'électricité. Deux de ces cas sont des maximums, nous l'indiquons dans le carrousel.\n\nVous connaissez quelqu'un qui a une piscine ? Envoyez-lui la page 2.",
         tags="#aquarium #piscine #electricite #factureelectricite #combienparan"),
]

# Reels : l'accroche, le compteur qui défile sur 365 jours, puis la phrase utile.
REELS = [
    dict(id="R01", picto="robinet", valeur=robinet, titre="Ce robinet goutte.", sous="On le laisse un an.", chute="Jusqu'à 120 litres par jour.", geste="Relevez votre compteur d'eau ce soir et demain matin. S'il a bougé, ça fuit.", cles=["eau", "robinet"], src=["inc"],
         legende=f"Un robinet qui goutte, pendant un an : jusqu'à {eur(robinet)}.\n\nLe calcul : 120 litres par jour × 365 × {nb(p('eau'), 2)} € le m³. C'est le haut de la fourchette.\n\nLe test : relevez le compteur le soir, puis le matin avant d'ouvrir un robinet.", tags="#fuitedeau #eau #maison #economies #combienparan"),
    dict(id="R02", picto="ecran", valeur=abos, titre="41 € par mois d'abonnements.", sous="On compte sur un an.", chute="C'est la moyenne d'un foyer en 2026.", geste="Ouvrez votre banque, cherchez « abonnement », multipliez par 12.", cles=["abos"], src=[],
         legende=f"41 € par mois en moyenne, soit {eur(abos)} par an pour les abonnements numériques d'un foyer.\n\nQuel est votre total ? Donnez juste le chiffre en commentaire.", tags="#abonnements #streaming #budget #economies #combienparan"),
    dict(id="R03", picto="box", valeur=box, titre="Votre box ne s'éteint jamais.", sous="Combien d'électricité en un an ?", chute="Bien moins qu'on ne le dit.", geste=f"L'éteindre la nuit économise environ {eur(box_nuit)} par an. Pas 30 €.", cles=["elec", "box"], src=["ademe"],
         legende=f"92 kWh par an × {elec_txt} = {eur(box)}.\n\nL'éteindre 8 heures par nuit fait gagner environ {eur(box_nuit)} par an. Utile, mais votre chauffage et votre eau chaude méritent plus d'attention.", tags="#boxinternet #electricite #ideerecue #economies #combienparan"),
    dict(id="R04", picto="douche", valeur=douche_b, titre="80 litres par douche.", sous="Une par jour, pendant un an.", chute="1 litre d'eau chaude = 1 centime.", geste=f"À 30 litres, la même douche coûte {eur(douche_a)} par an.", cles=["eau", "elec", "douche_min", "douche_max"], src=["inc"],
         legende=f"Un litre d'eau chaude coûte environ 1 centime : la moitié pour l'eau, la moitié pour la chauffer à l'électricité.\n\n80 litres par jour, cela fait {eur(douche_b)} par an et par personne, hors pertes du ballon.\n\nPour mesurer votre débit : un seau, 30 secondes, et on multiplie par deux.", tags="#douche #eau #factureeau #economiesdenergie #combienparan"),
    dict(id="R05", picto="voiture", valeur=km10, titre="10 km de plus par jour de travail.", sous="Combien de carburant en un an ?", chute=f"{JT} jours, 6,5\u00a0L/100\u00a0km, SP95\u2011E10.", geste="Et seulement en carburant : l'usure, l'entretien et l'assurance s'ajoutent.", cles=["e10"], src=["calcul"],
         legende=f"10 km de plus par jour travaillé, c'est {eur(km10)} de carburant par an.\n\nLe calcul : 10 km × {JT} jours × 6,5 L aux 100 × {nb(p('e10'), 3)} € le litre (moyenne nationale du 24 décembre 2026).\n\nÀ garder en tête pour comparer deux logements ou deux emplois.", tags="#carburant #voiture #trajet #budget #combienparan"),
    dict(id="R06", picto="thermo", valeur=degre_maison, titre="1 °C de moins au chauffage.", sous="Combien gagné en un an ?", chute="Pour une maison chauffée à l'électricité.", geste=f"En appartement : {eur(degre_appart)}. Soit 7 % du chauffage.", cles=["elec", "chauffage_maison", "chauffage_appart", "degre"], src=["ademe"],
         legende=f"1 °C de moins, c'est environ 7 % de chauffage en moins. En maison, à l'électricité : {eur(degre_maison)} par an en moyenne.\n\nÀ combien chauffez-vous votre salon ?", tags="#chauffage #thermostat #hiver #economiesdenergie #combienparan"),
]
