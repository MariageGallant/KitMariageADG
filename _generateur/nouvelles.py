# Onglet « Nouvelles » / « What's new » du mini site.
# Pour chaque mise à jour du site, ajouter une ligne EN HAUT de NOUVELLES (la plus récente d'abord).
# date : AAAA-MM-JJ. lien : "rubrique.html#ancre" (relatif au dossier fr/ ou en/), ou "" sans lien.
# Le site compare la date la plus récente à la dernière visite de l'onglet pour afficher la pastille « Nouveau ».

# Annonce mise en évidence en haut de l'onglet (mettre None pour la retirer).
ANNONCE = {
 "date": "2026-12-13",
 "fr": dict(
   titre="Blocs de chambres et souper du Salon : où en sommes-nous?",
   texte=[
     "Tous les blocs de chambres des mariages de 2027 ont maintenant été envoyés par courriel.",
     "Souper dégustation du Salon des Mariés : si vous avez réservé votre place au plus tard le 11 décembre, vous avez reçu par courriel une facture qui contient un lien pour effectuer le paiement (pensez à vérifier aussi vos courriers indésirables). Le paiement est attendu d'ici le 18 décembre.",
     "Vous n'avez pas encore réservé? Un courriel vous a été envoyé le 12 décembre : il suffit d'y répondre, et nous vous transmettrons un lien pour réserver votre place. Les places restantes sont limitées : premier arrivé, premier servi.",
   ],
   lien=("Tout savoir sur le souper dégustation", "salon-des-maries.html#souper-degustation"),
 ),
 "en": dict(
   titre="Room blocks and Wedding Show dinner: where things stand",
   texte=[
     "All the room blocks for our 2027 weddings have now been sent by email.",
     "Wedding Show Tasting Dinner: if you booked your seat by December 11, you have received an invoice by email with a link to make your payment (please check your junk mail folder too). Payment is due by December 18.",
     "Haven't booked yet? We sent you an email on December 12: simply reply to it, and we will send you a link to book your seat. Remaining seats are limited and offered on a first-come, first-served basis.",
   ],
   lien=("All about the Tasting Dinner", "wedding-show.html#tasting-dinner"),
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
 dict(date="2026-12-18", docs=[],
   fr="Salle, montage et décoration : nouvelle fiche « À l'extérieur : la nature d'abord » (lanternes célestes non permises, seuls les vrais pétales se lancent, idées de rechange)",
   en="Hall setup and decor: new \"Outdoors: nature comes first\" section (sky lanterns not permitted, only real petals may be tossed, lovely alternatives)"),
 dict(date="2026-12-13", docs=["kit"],
   fr="Salon des Mariés : mise à jour sur la réservation et le paiement du souper dégustation; annonce sur l'envoi des blocs de chambres 2027",
   en="Wedding Show: update on Tasting Dinner bookings and payment; announcement on the 2027 room blocks being sent"),
 dict(date="2026-12-11", docs=["kit"],
   fr="Hébergement : précisions sur le tarif des chambres (frais de villégiature de 15\u00a0$ par chambre, par nuitée, et adulte supplémentaire à 25\u00a0$)",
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
