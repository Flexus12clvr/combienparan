"""Contenus de février 2027. Aucun ne dépend du tarif de l'électricité ni du carburant, révisés entre-temps."""
from moteur.socle import eur, nb, p, u

J, JT, S = 365, 218, 52  # jours, jours travaillés (hypothèse affichée), semaines

# --- exemples affichés comme tels sur les images ------------------------
CAFE, GRAMMES, KILO, CAPSULE = 2.10, 7, 20, .31
SPORT = 29.99
TEL, BATTERIE = 600, 60
LIVRAISON = 5
DEHORS, GAMELLE = 12, 4

# --- calculs ------------------------------------------------------------
cafe_dehors, cafe_maison, cafe_capsule = CAFE * JT, GRAMMES * KILO / 1000 * JT, CAPSULE * JT
defi = lambda n: n * (n + 1) // 2
ttc = lambda c: p(c) * 1.2
box_an, mobile_an = ttc("box_abo") * 12, ttc("mobile") * 12
bouteille = 1.5 * J * p("eau_bouteille")
robinet_boire = 1.5 * J * p("eau") / 1000
sport13, sport12 = SPORT * 13, SPORT * 12
auto = p("auto") * 12
jete = u("gaspillage") * u("prix_kilo_jete")
gain_gamelle = (DEHORS - GAMELLE) * JT / 5

CARROUSELS = [
    dict(id="C13", rubrique="habitudes", picto="tirelire", valeur=defi(52), titre="1 € de plus chaque semaine pendant un an",
         accroche_val="de côté au bout d'un an", objectif="Enregistrements : un défi à suivre", cles=[], src=["calcul"],
         pages=[
             ("liste", "La règle", [("Semaine 1", "Vous mettez 1 € de côté."), ("Semaine 2", "Vous mettez 2 €."), ("Semaine 52", "Vous mettez 52 €. C'est la plus grosse somme.")]),
             ("barres", "Où vous en êtes", [("Après 3 mois", defi(13)), ("Après 6 mois", defi(26)), ("Après 9 mois", defi(39)), ("Après 1 an", defi(52))], "Total mis de côté, sans intérêts."),
             ("texte", "Le piège : la fin", [f"Les 4 dernières semaines demandent {eur(49 + 50 + 51 + 52)} à elles seules.", "Faites-le à l'envers : 52 € la première semaine, 1 € la dernière. Le total est le même."]),
             ("texte", "La version tranquille", [f"{eur(defi(52) / 52, 2)} par semaine, toujours la même somme, donnent aussi {eur(defi(52))}.", "Un virement automatique évite d'y penser. Baissez le montant s'il est trop lourd."]),
             ("fin", "52 × 53 ÷ 2", "À l'endroit, à l'envers ou régulier ?")],
         legende=f"1 € la première semaine, 2 € la deuxième, et ainsi de suite. Au bout d'un an : {eur(defi(52))} de côté.\n\nOn peut commencer n'importe quand, pas seulement en janvier.\n\nLe défi devient difficile à la fin. Le faire à l'envers, ou avec une somme fixe, mène au même total.\n\nEnregistrez-le pour suivre vos semaines.",
         tags="#epargne #defi52semaines #budget #economies #combienparan"),
    dict(id="C14", rubrique="habitudes", picto="tasse", valeur=cafe_dehors, titre="Le café du matin, combien par an ?",
         accroche_val="par an, pris dehors", objectif="Commentaires : chacun a son prix", cles=[], src=["calcul"],
         pages=[
             ("calc", "Le calcul, au comptoir", [("Un café, prix d'exemple", eur(CAFE, 2)), ("Jours travaillés", f"× {JT}")], cafe_dehors, "Les prix varient beaucoup d'une ville à l'autre : prenez le vôtre."),
             ("barres", "Le même café, trois prix", [("Au comptoir", cafe_dehors), ("En capsule", cafe_capsule), ("Moulu ou en grains", cafe_maison)], f"Exemples : {eur(CAFE, 2)}, {eur(CAPSULE, 2)} et {eur(GRAMMES * KILO / 1000, 2)} la tasse. Machine non comprise."),
             ("calc", "La tasse à la maison", [("Café par tasse", f"{GRAMMES} g"), ("Prix au kilo, exemple", f"× {KILO} €")], None, "Café seul, sans l'eau, l'électricité ni la machine.", eur(GRAMMES * KILO / 1000, 2)),
             ("texte", "Ce que le calcul oublie", ["Au comptoir, vous payez aussi un lieu, un service et une pause.", "Si ce café compte pour vous, gardez-le. L'idée est de savoir ce qu'il coûte, pas de le supprimer."]),
             ("fin", f"Prix du café × {JT}", "Vous le payez combien, le vôtre ?")],
         legende=f"Un café à {eur(CAFE, 2)} chaque jour travaillé : {eur(cafe_dehors)} par an. Le même, moulu à la maison : environ {eur(cafe_maison)}, sans compter la machine.\n\nCe sont des prix d'exemple. Le vôtre change le résultat, et c'est justement l'intérêt de refaire le calcul.\n\nAucune leçon : une pause au comptoir vaut peut-être ce prix. Combien coûte le café près de chez vous ?",
         tags="#cafe #budget #pausecafe #economies #combienparan"),
    dict(id="C15", rubrique="abonnements", picto="box", valeur=box_an + mobile_an, titre="Internet et mobile, combien par an ?",
         objectif="Enregistrements : repère pour comparer", cles=["box_abo", "mobile"], src=[],
         pages=[
             ("calc", "Le calcul", [("Box, moyenne par mois", eur(ttc("box_abo"), 2)), ("Un forfait mobile", f"+ {eur(ttc('mobile'), 2)}"), ("Mois dans l'année", "× 12")], box_an + mobile_an, "Moyennes Arcep hors taxes, TVA de 20 % ajoutée."),
             ("barres", "Selon le foyer", [("1 box et 1 mobile", box_an + mobile_an), ("1 box et 2 mobiles", box_an + 2 * mobile_an), ("1 box et 4 mobiles", box_an + 4 * mobile_an)], "Par an, au prix moyen, sans l'achat des téléphones."),
             ("texte", "Le mobile baisse. Et le vôtre ?", ["La facture mobile moyenne a baissé de 70 centimes hors taxes en un an, selon l'Arcep.", "Si la vôtre n'a pas bougé, ou si elle a monté, c'est le moment de comparer."]),
             ("liste", "3 vérifications", [("Promo", "Le prix de départ est-il terminé ?"), ("Options", "Lesquelles servent vraiment ?"), ("Données", "Combien de Go utilisés, sur combien de payés ?")]),
             ("fin", "(Box + forfaits) × 12", "Vous êtes au-dessus ou en dessous ?")],
         legende=f"Une box et un forfait mobile, au prix moyen : {eur(box_an + mobile_an)} par an.\n\nLe calcul part des factures moyennes publiées par l'Arcep pour le deuxième trimestre 2026 : {nb(p('box_abo'), 1)} € et {nb(p('mobile'), 1)} € hors taxes par mois. Nous avons ajouté la TVA.\n\nRegardez votre dernière facture : le prix de la première année est-il encore là ?",
         tags="#forfaitmobile #internet #budget #facture #combienparan"),
    dict(id="C16", rubrique="abonnements", picto="haltere", valeur=sport13, titre="Salle de sport : 12 prélèvements ou 13 ?",
         accroche_val="par an, avec 13 prélèvements", objectif="Partages : le détail que l'on rate", cles=[], src=["sport", "calcul"],
         pages=[
             ("calc", "Toutes les 4 semaines", [("Prix d'exemple", eur(SPORT, 2)), ("52 semaines ÷ 4", "× 13")], sport13, "Certaines salles prélèvent toutes les 4 semaines, pas tous les mois."),
             ("barres", "Le prélèvement en plus", [("Par mois, 12 fois", sport12), ("Par 4 semaines, 13 fois", sport13)], f"Même prix affiché, {eur(sport13 - sport12, 2)} d'écart par an."),
             ("barres", "Le prix d'une séance", [("1 séance par mois", sport13 / 12), ("1 séance par semaine", sport13 / S), ("2 séances par semaine", sport13 / (2 * S))], "Le même abonnement, divisé par vos venues.", 2),
             ("liste", "À lire avant de signer", [("Rythme", "« Par mois » ou « par 4 semaines » ?"), ("Durée", "Y a-t-il un engagement minimum ?"), ("Départ", "Quel préavis, et par quel moyen ?")]),
             ("fin", "Prix par 4 semaines × 13", "Combien de séances le mois dernier ?")],
         legende=f"{eur(SPORT, 2)} toutes les 4 semaines, ce n'est pas {eur(SPORT, 2)} par mois. Une année compte 52 semaines, donc 13 prélèvements : {eur(sport13)}.\n\nTout est écrit dans le contrat, mais on le lit rarement avec une calculatrice.\n\nL'autre chiffre utile est le prix par séance. À deux séances par semaine, il tombe à {eur(sport13 / (2 * S), 2)}.\n\nPour quelqu'un qui s'apprête à s'inscrire : envoyez-lui la page 2.",
         tags="#salledesport #abonnement #fitness #budget #combienparan"),
    dict(id="C17", rubrique="achats", picto="coeur", valeur=p("valentin"), titre="Saint-Valentin : une fête ou toute l'année ?",
         accroche_val="de budget cadeau, en moyenne", objectif="Partages en couple", cles=["valentin"], src=[],
         pages=[
             ("calc", "Le même budget, étalé", [("Budget cadeau moyen", eur(p("valentin"))), ("Mois dans l'année", "÷ 12")], None, "Soit une petite attention chaque mois, pour la même somme.", eur(p("valentin") / 12, 2)),
             ("barres", "Trois façons de fêter", [("Le 14 février, budget moyen", p("valentin")), ("Un bouquet à 10 € par mois", 120), ("Un restaurant à 50 €, 2 fois", 100)], "Par an. Les deux derniers prix sont des exemples."),
             ("texte", "Une moyenne à relire", ["Ces 154 € concernent les personnes qui comptent fêter avec leur conjoint.", "Elles sont une minorité : 36 % des Français prévoyaient de célébrer la date en 2025."]),
             ("liste", "À 0 €, vraiment", [("Un mot", "Écrit à la main, il se garde plus longtemps qu'un bouquet."), ("Un repas", "Cuisiné à deux, téléphones éteints."), ("Un bon", "Pour une corvée faite à sa place.")]),
             ("fin", "Budget de la fête ÷ 12", "Une grande fête ou douze petites ?")],
         legende=f"{eur(p('valentin'))} : c'est le budget cadeau moyen des Français qui comptaient fêter la Saint-Valentin avec leur conjoint, selon YouGov, en 2025.\n\nLa même somme représente {eur(p('valentin') / 12, 2)} par mois pendant un an.\n\nPas de bonne réponse, seulement une question à se poser à deux : une grande fête ou douze petites ?",
         tags="#saintvalentin #couple #budget #cadeau #combienparan"),
    dict(id="C18", rubrique="eau", picto="bouteille", valeur=bouteille, titre="L'eau en bouteille, combien par an ?",
         accroche_val="par an et par personne", objectif="Partages en famille", cles=["eau_bouteille", "eau"], src=[],
         pages=[
             ("calc", "Le calcul", [("1,5 litre par jour", f"{nb(1.5 * J, 1)} L"), ("Prix moyen du litre", f"× {eur(p('eau_bouteille'), 2)}")], bouteille, "Prix moyen. Une grande marque coûte plus, un premier prix moins."),
             ("calc", "La même eau au robinet", [("1,5 litre par jour", f"{nb(1.5 * J, 1)} L"), ("Prix moyen du litre", f"× {nb(p('eau') / 1000, 5)} €")], None, "Par an et par personne, assainissement compris.", eur(robinet_boire, 2)),
             ("barres", "En bouteille, selon le foyer", [("1 personne", bouteille), ("2 personnes", 2 * bouteille), ("4 personnes", 4 * bouteille)], f"Au robinet, à quatre : {eur(4 * robinet_boire)} par an."),
             ("texte", "Avant de changer", ["Le goût de chlore part en laissant une carafe ouverte au frais.", "En cas de restriction dans votre commune, ou pour un biberon, suivez les consignes de la mairie ou du médecin."]),
             ("fin", f"Litres par jour × 365 × prix du litre", "Bouteille, robinet ou carafe ?")],
         legende=f"1,5 litre d'eau en bouteille par jour : {eur(bouteille)} par an et par personne, au prix moyen de {eur(p('eau_bouteille'), 2)} le litre.\n\nAu robinet, la même quantité coûte {eur(robinet_boire, 2)}. Par an, pas par mois.\n\nLa qualité de l'eau de votre commune est publique : le résultat des contrôles est affiché en mairie et en ligne.\n\nÀ envoyer à la personne qui porte les packs.",
         tags="#eaudurobinet #eau #courses #economies #combienparan"),
    dict(id="C19", rubrique="trajets", picto="voiture", valeur=auto, titre="Votre voiture, tout compris, sur un an",
         objectif="Enregistrements : le budget complet", cles=["auto"], src=[],
         pages=[
             ("barres", "Où part l'argent", [("Achat", 167 * 12), ("Carburant", 100 * 12), ("Entretien et péages", (44 + 16) * 12), ("Assurance", 45 * 12), ("Stationnement au domicile", 44 * 12)], "Moyennes par an, pour 12 000 km."),
             ("calc", "Même sans rouler", [("Frais fixes par mois", "257 €"), ("Mois dans l'année", "× 12")], 257 * 12, "Achat, assurance et stationnement : près des deux tiers du budget."),
             ("barres", "Neuve ou d'occasion", [("Neuve", 522 * 12), ("D'occasion", 384 * 12)], f"{eur((522 - 384) * 12)} d'écart par an, surtout à cause du prix d'achat."),
             ("texte", "Une moyenne, pas votre facture", ["Une voiture déjà payée, garée gratuitement, coûte bien moins.", "Mais l'usure continue. Mettre un peu de côté chaque mois évite la mauvaise surprise."]),
             ("fin", "(Achat − revente) ÷ années + frais de l'année", "Vous l'aviez estimée à combien ?")],
         legende=f"416 € par mois en moyenne, soit {eur(auto)} par an : c'est le coût complet d'une voiture selon Roole Data, sur des données de 2024.\n\nLe carburant n'en représente qu'un quart environ. L'achat, l'assurance et le stationnement courent même quand la voiture ne bouge pas.\n\nLe total dépend beaucoup du modèle et des kilomètres. Faites le vôtre avec la formule en dernière page.",
         tags="#voiture #budgetauto #automobile #budget #combienparan"),
    dict(id="C20", rubrique="achats", picto="mobile", valeur=TEL / 2, titre="Un téléphone à 600 € : combien par an ?",
         accroche_val="par an, si on le garde 2 ans", objectif="Enregistrements : aide à l'achat", cles=[], src=["calcul"],
         pages=[
             ("barres", "Tout dépend de la durée", [(f"Gardé {n} ans", TEL / n) for n in (2, 3, 4, 5)], f"Prix d'achat de {TEL} €, divisé par les années."),
             ("calc", "Batterie changée", [("Téléphone", f"{TEL} €"), ("Batterie, exemple", f"+ {BATTERIE} €"), ("Gardé 5 ans", "÷ 5")], (TEL + BATTERIE) / 5, "Même avec la réparation, l'année coûte moins qu'en changeant tôt.", "", "par an, sur 5 ans"),
             ("texte", "Et la revente ?", [f"Revendu 200 € au bout de 2 ans, le même téléphone revient à {eur((TEL - 200) / 2)} par an.", f"Gardé 4 ans sans revente : {eur(TEL / 4)}. La durée gagne encore, dans cet exemple."]),
             ("liste", "Avant d'en changer", [("Batterie", "Son remplacement suffit-il ?"), ("Mémoire", "Un tri de photos règle souvent la lenteur."), ("Sécurité", "Reçoit-il encore les mises à jour ?")]),
             ("fin", "(Achat − revente) ÷ années", "Le vôtre a quel âge ?")],
         legende=f"Un téléphone à {TEL} € gardé 2 ans coûte {eur(TEL / 2)} par an. Gardé 5 ans : {eur(TEL / 5)}.\n\nLe prix de l'étiquette compte moins que la durée. Une batterie neuve à mi-parcours change peu le résultat.\n\nLa vraie limite est la sécurité : vérifiez que le modèle reçoit encore ses mises à jour.\n\nTous les prix sont des exemples. Remplacez-les par les vôtres.",
         tags="#smartphone #telephone #budget #reparation #combienparan"),
    dict(id="C21", rubrique="habitudes", picto="sac", valeur=LIVRAISON * S, titre="5 € de frais de livraison par semaine",
         objectif="Commentaires : le compte est vite fait", cles=[], src=["calcul"],
         pages=[
             ("calc", "Le calcul", [("Frais par commande", f"{LIVRAISON} €"), ("Une par semaine", f"× {S}")], LIVRAISON * S, "Les frais seuls. Le repas n'est pas compté. Prix d'exemple."),
             ("barres", "Selon le rythme", [("Une fois par mois", LIVRAISON * 12), ("Toutes les 2 semaines", LIVRAISON * S / 2), ("Une fois par semaine", LIVRAISON * S), ("Deux fois par semaine", LIVRAISON * S * 2)], f"Avec {LIVRAISON} € de frais à chaque commande."),
             ("liste", "Où regarder", [("Livraison", "Le montant affiché en premier."), ("Service", "Une ligne à part, au moment de payer."), ("Le plat", "Comparez avec le prix sur place.")]),
             ("texte", "Trois réflexes", ["Aller chercher la commande supprime les frais de livraison.", "Commander à plusieurs les partage. Et un plat d'avance au congélateur règle les soirs sans envie de cuisiner."]),
             ("fin", f"Frais par commande × commandes par an", "Combien de livraisons ce mois-ci ?")],
         legende=f"{LIVRAISON} € de frais par commande, une fois par semaine : {eur(LIVRAISON * S)} par an. Sans compter un seul repas.\n\nVotre application garde l'historique des commandes. Ouvrez-le, comptez, multipliez.\n\nDonnez juste le nombre de commandes du mois en commentaire, on fait le calcul.",
         tags="#livraison #repas #budget #economies #combienparan"),
    dict(id="C22", rubrique="habitudes", picto="pomme", valeur=4 * jete, titre="Ce qu'une famille de quatre jette en un an",
         accroche_val="de nourriture, par an", objectif="Commentaires : corriger une idée reçue", cles=["gaspillage", "prix_kilo_jete"], src=["sdes", "ademe_gaspi"],
         pages=[
             ("calc", "Le calcul", [("Jeté à la maison, par personne", "19 kg"), ("Repère de prix au kilo", "× 3 €"), ("Quatre personnes", "× 4")], 4 * jete, "Aliments qui pouvaient être mangés. Épluchures et os exclus."),
             ("texte", "Et les « 100 € par personne » ?", [f"On lit souvent 30 kg et 100 € par personne. La statistique publique pour 2024 donne 19 kg à la maison, soit {eur(jete)}.", "Avec des produits chers, comme la viande, votre total peut être plus élevé."]),
             ("liste", "DLC ou DDM ?", [("DLC", "« À consommer jusqu'au » : on respecte la date."), ("DDM", "« De préférence avant » : après, le produit perd du goût mais reste souvent bon.")]),
             ("liste", "3 gestes simples", [("Devant", "Les produits à finir, à hauteur des yeux."), ("La liste", "Écrite après un coup d'œil au frigo."), ("Le reste", "Un repas par semaine sans rien acheter.")]),
             ("fin", "Kilos jetés en 2 semaines × 26 × 3 €", "Que jetez-vous le plus souvent ?")],
         legende=f"19 kg de nourriture encore mangeable jetés à la maison, par personne et par an. Pour quatre, au repère de 3 € le kilo de l'ADEME : {eur(4 * jete)}.\n\nVous avez sans doute lu un chiffre plus élevé. Celui-ci vient de la statistique publique pour 2024, et ne compte que ce qui se jette à domicile.\n\nPour connaître le vôtre : pesez pendant deux semaines, puis multipliez par 26.",
         tags="#antigaspi #gaspillagealimentaire #courses #cuisine #combienparan"),
    dict(id="C23", rubrique="habitudes", picto="patte", valeur=1200, titre="Un chat ou un chien, combien par an ?",
         accroche_val="par an au plus, pour un chat", objectif="Partages : avant une adoption", cles=[], src=["animaux"],
         pages=[
             ("barres", "La fourchette courante", [("Chat, en bas", 600), ("Chat, en haut", 1200), ("Chien, en bas", 800), ("Grand chien, en haut", 2000)], "Par an, hors imprévus. Ordres de grandeur."),
             ("liste", "Ce qui est compté", [("Nourriture", "Le premier poste, pour un chat comme pour un chien."), ("Soins", "Consultations, vaccins, antiparasitaires."), ("Matériel", "Litière, couchage, jouets.")]),
             ("calc", "Sur une vie de chat", [("Par an, milieu de fourchette", "900 €"), ("15 ans, exemple", "× 15")], None, "Un engagement long : il se compte aussi en années.", eur(900 * 15)),
             ("texte", "L'imprévu", ["Pour un chat, une réserve de 300 à 600 € par an est conseillée pour les accidents et maladies.", "Assurance ou épargne : dans les deux cas, prévoyez-le avant l'adoption."]),
             ("fin", "Nourriture du mois × 12 + soins de l'année", "Le vôtre coûte combien ?")],
         legende="De 600 à 1 200 € par an pour un chat, de 800 à 2 000 € pour un chien selon sa taille. Ce sont les ordres de grandeur donnés par Les clés de la banque, hors imprévus.\n\nLe calcul n'est pas là pour décourager. Il sert à adopter en sachant à quoi s'attendre.\n\nVous connaissez quelqu'un qui hésite ? Envoyez-lui.",
         tags="#chat #chien #adoption #budget #combienparan"),
    dict(id="C24", rubrique="habitudes", picto="gamelle", valeur=gain_gamelle, titre="Une gamelle par semaine, combien gagné ?",
         accroche_val="gagnés par an", objectif="Enregistrements : un petit changement chiffré", cles=[], src=["calcul"],
         pages=[
             ("calc", "Le calcul", [("Déjeuner acheté", f"{DEHORS} €"), ("Gamelle maison", f"− {GAMELLE} €"), ("Un jour sur cinq", f"× {nb(JT / 5, 1)}")], gain_gamelle, f"Prix d'exemple, pour {JT} jours travaillés."),
             ("barres", "Selon le nombre de jours", [(f"{n} jour{'s' if n > 1 else ''} par semaine", n * gain_gamelle) for n in (1, 2, 3, 5)], "Économie par an, avec les mêmes prix."),
             ("texte", "Et le titre-restaurant ?", ["L'employeur en paie une partie. Comptez seulement ce qui sort de votre poche.", "Avec votre vraie part, l'écart se réduit. Il peut même disparaître."]),
             ("liste", "Sans y passer sa soirée", [("Doubler", "Une part de plus au dîner, dans une boîte."), ("Un jour fixe", "Le même chaque semaine, on n'y pense plus."), ("Au froid", "Boîte au frigo dès le soir, sac isotherme le matin.")]),
             ("fin", f"(Acheté − gamelle) × {nb(JT / 5, 1)}", "Vous êtes à combien de jours ?")],
         legende=f"Remplacer un seul déjeuner acheté par semaine par une gamelle : {eur(gain_gamelle)} gagnés par an, avec un repas à {DEHORS} € et une gamelle à {GAMELLE} €.\n\nPas besoin de le faire tous les jours. Un jour fixe suffit pour commencer.\n\nCe sont des prix d'exemple : si votre employeur finance une partie du repas, l'écart est plus petit. Refaites le calcul avec les vôtres.",
         tags="#gamelle #dejeuner #lunchbox #budget #combienparan"),
]

REELS = [
    dict(id="R07", picto="tasse", valeur=cafe_dehors, titre=f"{eur(CAFE, 2)} le café.", sous="Un par jour travaillé, pendant un an.", chute=f"{JT} cafés au comptoir.", geste=f"Le même, moulu à la maison : environ {eur(cafe_maison)}, sans la machine.", cles=[], src=["calcul"],
         legende=f"Un café à {eur(CAFE, 2)} × {JT} jours travaillés = {eur(cafe_dehors)} par an.\n\nC'est un prix d'exemple. À la maison, avec {GRAMMES} g à {KILO} € le kilo, la tasse revient à {eur(GRAMMES * KILO / 1000, 2)}.\n\nCombien coûte le café près de chez vous ?", tags="#cafe #budget #pausecafe #economies #combienparan"),
    dict(id="R08", picto="bouteille", valeur=bouteille, titre="1,5 litre d'eau en bouteille.", sous="Chaque jour, pendant un an.", chute=f"{eur(p('eau_bouteille'), 2)} le litre en moyenne, par personne.", geste=f"Au robinet, la même quantité : {eur(robinet_boire, 2)}. Pour l'année.", cles=["eau_bouteille", "eau"], src=[],
         legende=f"1,5 litre par jour × 365 × {eur(p('eau_bouteille'), 2)} = {eur(bouteille)} par an et par personne.\n\nAu robinet, au prix moyen de {nb(p('eau'), 2)} € le m³ : {eur(robinet_boire, 2)}.\n\nLes contrôles de l'eau de votre commune sont publics.", tags="#eaudurobinet #eau #courses #economies #combienparan"),
    dict(id="R09", picto="haltere", valeur=sport13, titre="29,99 € toutes les 4 semaines.", sous="Ça ne fait pas 12 prélèvements.", chute="Ça en fait 13.", geste=f"Soit {eur(sport13 - sport12, 2)} de plus qu'au mois. Lisez le rythme avant de signer.", cles=[], src=["sport", "calcul"],
         legende=f"52 semaines ÷ 4 = 13 prélèvements. À {eur(SPORT, 2)}, cela fait {eur(sport13)} par an, contre {eur(sport12)} avec un paiement mensuel.\n\nPrix d'exemple. Certaines salles de sport prélèvent ainsi : c'est écrit au contrat, à vérifier avant de signer.", tags="#salledesport #abonnement #fitness #budget #combienparan"),
    dict(id="R10", picto="sac", valeur=LIVRAISON * S, titre="5 € de livraison.", sous="Une commande par semaine, pendant un an.", chute="Les frais seuls, sans un repas.", geste="Aller chercher la commande supprime cette ligne.", cles=[], src=["calcul"],
         legende=f"{LIVRAISON} € de frais × {S} semaines = {eur(LIVRAISON * S)} par an.\n\nPrix d'exemple, repas non compris. L'historique de votre application donne le vrai nombre de commandes.\n\nCombien ce mois-ci ?", tags="#livraison #repas #budget #economies #combienparan"),
    dict(id="R11", picto="voiture", valeur=auto, titre="Votre voiture, tout compris.", sous="Combien en un an ?", chute="La moyenne, achat inclus.", geste=f"Dont {eur(257 * 12)} même sans rouler : achat, assurance, stationnement.", cles=["auto"], src=[],
         legende=f"416 € par mois en moyenne × 12 = {eur(auto)} par an, selon Roole Data (données 2024, 12 000 km par an).\n\nPrès des deux tiers sont des frais fixes : ils tombent même si la voiture reste au garage.\n\nVous l'aviez estimée à combien ?", tags="#voiture #budgetauto #automobile #budget #combienparan"),
    dict(id="R12", picto="pomme", valeur=4 * jete, titre="La nourriture qu'on jette.", sous="Une famille de quatre, pendant un an.", chute="19 kg par personne, encore bons à manger.", geste="Ce soir, mettez devant ce qui doit être fini en premier.", cles=["gaspillage", "prix_kilo_jete"], src=["sdes", "ademe_gaspi"],
         legende=f"19 kg par personne × 4 × 3 € le kilo = {eur(4 * jete)} par an.\n\nLes quantités viennent de la statistique publique pour 2024, à domicile seulement. Le prix au kilo est un repère de l'ADEME.\n\nQue jetez-vous le plus souvent ?", tags="#antigaspi #gaspillagealimentaire #courses #cuisine #combienparan"),
]
