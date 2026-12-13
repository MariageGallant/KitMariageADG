# Onglet « Nouvelles » / « What's new » du mini site.
# Pour chaque mise à jour du site, ajouter une ligne EN HAUT de NOUVELLES (la plus récente d'abord).
# date : AAAA-MM-JJ. lien : "rubrique.html#ancre" (relatif au dossier fr/ ou en/), ou "" sans lien.
# Le site compare la date la plus récente à la dernière visite de l'onglet pour afficher la pastille « Nouveau ».

# Annonce mise en évidence en haut de l'onglet (mettre None pour la retirer).
ANNONCE = {
 "date": "2026-12-04",
 "fr": dict(
   titre="Blocs de chambres des mariages 2027 : où en sommes-nous?",
   texte=[
     "Nous préparons présentement les blocs de chambres des mariages de 2027. Les couples qui se marient en début de saison devraient recevoir le lien de réservation de leur bloc d'ici une semaine, au plus tard. Les autres suivront peu de temps après.",
     "Notre changement de système de réservation a un peu retardé les opérations liées aux chambres, mais nous avons bien repris le rythme. Vous n'avez aucune inquiétude à avoir : vous recevrez votre lien en temps voulu.",
   ],
   lien=("Tout savoir sur votre bloc de chambres", "hebergement.html#votre-bloc-de-chambres"),
 ),
 "en": dict(
   titre="2027 wedding room blocks: where things stand",
   texte=[
     "We are currently setting up the room blocks for our 2027 weddings. Couples getting married early in the season should receive the booking link for their block within the next week at the latest. The others will follow shortly after.",
     "Our change of reservation system slightly delayed our room operations, but we are now fully back on track. There is no need to worry: you will receive your link in good time.",
   ],
   lien=("All about your room block", "accommodations.html#your-room-block"),
 ),
}

# Documents téléchargeables (clé -> libellé et fichier de downloads/<langue>/).
DOCS = {
 "kit":    {"fr": ("Kit complet (PDF et ZIP)", "Kit_de_planification_Auberge_des_Gallant.pdf"), "en": ("Complete kit (PDF and ZIP)", "Planning_kit_Auberge_des_Gallant.pdf")},
 "echeancier": {"fr": ("Échéancier (Excel)", "Echeancier_mariage_Auberge_des_Gallant.xlsx"), "en": ("Planning timeline (Excel)", "Wedding_timeline_Auberge_des_Gallant.xlsx")},
 "budget": {"fr": ("Budget (Excel)", "Budget_mariage_Auberge_des_Gallant.xlsx"), "en": ("Wedding budget (Excel)", "Wedding_budget_Auberge_des_Gallant.xlsx")},
 "plans":  {"fr": ("Plans de nos salles (ZIP)", "Plans_de_nos_salles.zip"), "en": ("Floor plans of our reception halls (ZIP)", "Floor_plans_of_our_reception_halls.zip")},
 "plafond": {"fr": ("Plan du plafond du Pavillon (nouveau)", "Plan_plafond_Pavillon_des_Gallant.pdf"), "en": ("Pavillon ceiling plan (new)", "Pavillon_des_Gallant_ceiling_plan.pdf")},
 "guide_mp": {"fr": ("Guide des marque-places", "Guide_des_marque-places.pdf"), "en": ("Place card guide", "Place_card_guide.pdf")},
 "gabarits_mp": {"fr": ("Gabarits de marque-places (ZIP)", "Gabarits_de_marque-places.zip"), "en": ("Place card templates (ZIP)", "Place_card_templates.zip")},
 "formulaire": {"fr": ("Formulaire La Grande Finale", "Formulaire_La_Grande_Finale.pdf"), "en": ("La Grande Finale form", "La_Grande_Finale_form.pdf")},
}

# Une ligne par mise à jour : mention générale + documents à télécharger de nouveau (clés de DOCS).
NOUVELLES = [
 dict(date="2026-12-11", docs=["kit"],
   fr="Hébergement : précisions sur le tarif des chambres (frais de villégiature de 15 $ par chambre, par nuitée, et adulte supplémentaire à 25 $)",
   en="Accommodations: clarifications on room rates ($15 per room, per night resort fee and $25 per additional adult)"),
 dict(date="2026-12-04", docs=[],
   fr="Ajout de cet onglet Nouvelles et d'une annonce sur les blocs de chambres 2027",
   en="New What's new tab and an announcement about the 2027 room blocks"),
 dict(date="2026-12-01", docs=["guide_mp", "gabarits_mp", "kit"],
   fr="Marque-places : ajout du symbole « Sans alcool »",
   en="Place cards: new \"Alcohol-free\" symbol"),
 dict(date="2026-11-24", docs=[],
   fr="Ajout d'une vidéo de nos salles",
   en="Video of our reception halls added"),
 dict(date="2026-11-19", docs=["kit", "echeancier", "plans", "plafond"],
   fr="Nouvelle rubrique Salon des Mariés et précisions sur le Pavillon, la décoration et vos échanges avec l'Auberge",
   en="New Wedding Show section and clarifications on the Pavillon, decor and how to reach the Auberge"),
 dict(date="2026-11-17", docs=[],
   fr="Mise en ligne du kit de planification",
   en="The planning kit goes online"),
]
