# -*- coding: utf-8 -*-
"""Contenu du site chauffe-eau. Les prix viennent de data/prix.json (relevé daté)."""

SITE = {
    "name": "Chauffe-eau Maroc",
    "tagline": "Chauffe-eau : guides d'achat, prix relevés, installation et entretien",
    "domain": "chauffe-eau.tmbtpstudio.com",
    "base": "https://chauffe-eau.tmbtpstudio.com",
    "email": "hello@tmbtpstudio.com",
}

PAGES = []

# ---------------------------------------------------------------- ACCUEIL
PAGES.append(dict(
    slug="index.html",
    path="/",
    kicker="Guides d'achat",
    title="Chauffe-eau au Maroc : lequel choisir selon votre logement (2026)",
    h1="Choisir un chauffe-eau au Maroc selon votre logement, pas selon la fiche",
    description="Électrique à accumulation, gaz instantané ou électrique instantané : quel chauffe-eau pour un appartement ou une maison au Maroc, avec des prix relevés en dirhams en décembre 2026.",
    date="23 décembre 2026",
    read="6 min",
    meta=False,
    body="""
<p class="lede">Un chauffe-eau se choisit sur trois données de votre logement : le nombre de personnes, la place disponible, et ce qui arrive au mur, électricité ou gaz. Le reste, la marque et la couleur, vient après. Cette page tranche entre les trois familles avec des prix relevés chez les revendeurs marocains.</p>

<div class="cards">
  <div class="card"><h3>Appartement, 1 à 4 personnes</h3><p>Un chauffe-eau électrique à accumulation de 50 à 80 L couvre le besoin : 549 à 2 279 DH selon la marque et la capacité. Il chauffe la nuit ou avant la douche, et stocke l'eau chaude.</p></div>
  <div class="card"><h3>Maison, gaz disponible</h3><p>Un chauffe-eau gaz instantané chauffe à la demande, sans ballon : 1 390 à 1 999 DH pour 6 à 10 litres par minute. Il faut une évacuation et une bouteille.</p></div>
  <div class="card"><h3>Gros besoins, triphasé</h3><p>Un instantané électrique de 9 à 24 kW demande du 380 V et une installation dédiée : 3 599 à 5 259 DH, hors travaux.</p></div>
</div>

<h2>La question à se poser avant le budget</h2>
<p>Deux informations décident de tout : combien de personnes se douchent le matin, et quelle énergie arrive déjà dans le logement. Un ballon électrique de 50 L ne fait pas deux douches longues d'affilée ; un chauffe-eau gaz sans évacuation correcte est dangereux.</p>

{prix_categories}

<h2>Les guides</h2>
<div class="cards">
  <div class="card"><h3><a href="/guides/quel-chauffe-eau-choisir-maroc.html">Quel chauffe-eau choisir</a></h3><p>Capacité, stéatite ou blindé, vertical ou horizontal, monophasé ou triphasé : ce qui compte vraiment.</p></div>
  <div class="card"><h3><a href="/guides/prix-chauffe-eau-maroc.html">Prix relevés au Maroc</a></h3><p>Vingt-six modèles, leur prix en dirhams, l'enseigne et la date du relevé. Sans prix inventés.</p></div>
  <div class="card"><h3><a href="/guides/electrique-ou-gaz.html">Électrique ou gaz</a></h3><p>Le coût, la place, l'évacuation et les contraintes de chaque solution, selon votre logement.</p></div>
  <div class="card"><h3><a href="/guides/entretien-calcaire.html">Entretien et calcaire</a></h3><p>Détartrage, anode, groupe de sécurité : ce qui prolonge la vie d'un ballon, et ce qui le tue.</p></div>
  <div class="card"><h3><a href="/guides/installer-chauffe-eau.html">Installer au Maroc</a></h3><p>Section de câble, disjoncteur, groupe de sécurité, évacuation du gaz : ce qu'il faut vérifier avant de brancher.</p></div>
</div>

<h2>Dernier relevé de prix</h2>
<p>Notre relevé le plus récent date du <strong>{releve}</strong>. Il couvre les ballons électriques de 30 à 100 litres, les chauffe-eau gaz instantanés de 6 et 10 litres par minute, et les instantanés électriques de 5,5 à 24 kW, chez Bricoma, Electroplanet et Marjane Mall. Les promotions changent vite : chaque ligne porte sa date.</p>
<p><a href="/guides/prix-chauffe-eau-maroc.html">Voir le relevé complet</a></p>

<h2>Comment nous travaillons</h2>
<ul>
  <li><strong>Prix datés.</strong> Chaque montant vient d'une page publique de revendeur marocain, lue à la date indiquée. Nous n'affichons aucun prix que nous n'avons pas vu.</li>
  <li><strong>Pas de classement payant.</strong> Aucun commerçant ne paie pour figurer ici.</li>
  <li><strong>Liens.</strong> Les liens renvoient vers les pages des revendeurs dont nous citons les prix. Aucune commission ne nous est versée aujourd'hui.</li>
</ul>
"""))

# ---------------------------------------------------------------- GUIDE 1
PAGES.append(dict(
    slug="quel-chauffe-eau-choisir-maroc.html",
    path="/guides/quel-chauffe-eau-choisir-maroc.html",
    kicker="Guide d'achat",
    title="Quel chauffe-eau acheter au Maroc ? Le guide par logement (2026)",
    h1="Quel chauffe-eau acheter au Maroc : la décision par logement",
    description="Capacité en litres, stéatite ou blindé, vertical ou horizontal, gaz ou électricité : comment choisir un chauffe-eau au Maroc, avec les prix relevés en décembre 2026.",
    date="23 décembre 2026",
    read="9 min",
    body="""
<p class="lede">Le mauvais chauffe-eau ne se voit pas le jour de l'achat. Il se voit le premier matin d'hiver, quand la deuxième douche est tiède, ou le jour où le disjoncteur saute parce que la machine est trop puissante pour l'installation. Ce guide part donc de votre logement, pas du rayon.</p>

<h2>1. La capacité : combien de litres par personne</h2>
<p>Un ballon électrique à accumulation chauffe une réserve d'eau qu'on consomme ensuite. La règle courante, pour un usage normal :</p>
<ul>
  <li><strong>30 litres</strong> : une personne, douche courte, ou un point d'eau (cuisine, lavabo).</li>
  <li><strong>50 litres</strong> : une à deux personnes, ou deux douches rapides d'affilée.</li>
  <li><strong>80 litres</strong> : trois à quatre personnes.</li>
  <li><strong>100 litres et plus</strong> : famille nombreuse, ou baignoire.</li>
</ul>
<p>Une douche consomme en général 30 à 50 litres d'eau mitigée : la réserve chaude utilisée est plus faible, parce qu'on la mélange à l'eau froide. Un 50 L suffit donc souvent à deux douches, mais pas à deux douches longues avec de l'eau très chaude.</p>

<h2>2. Stéatite ou blindé</h2>
<p>Deux façons de chauffer l'eau, et une différence qui compte au Maroc à cause du calcaire.</p>
<ul>
  <li><strong>Blindé</strong> : la résistance est directement dans l'eau. Moins chère à l'achat, elle s'entartre plus vite et se remplace en général avec la résistance complète.</li>
  <li><strong>Stéatite</strong> : la résistance est protégée dans une gaine. Plus chère, mais elle craint moins le calcaire et se remplace plus facilement.</li>
</ul>
<p>Dans une ville à eau calcaire, la stéatite se rentabilise sur la durée. Dans une eau douce, un blindé de marque correcte fait très bien l'affaire.</p>

<h2>3. Vertical ou horizontal</h2>
<p>C'est une question de place, pas de performance. Un ballon vertical se pose au sol ou au mur dans un placard ; un horizontal se glisse sous un plafond bas, un plan de travail ou dans un faux plafond. Un horizontal chauffe un peu moins bien en stratification, ce qui ne se sent pas à l'usage domestique.</p>
<p>Vérifiez les dimensions et le poids avant d'acheter : un ballon de 100 L plein pèse plus de 120 kg, et le mur doit pouvoir le porter.</p>

<h2>4. Électrique ou gaz</h2>
<p>Le ballon électrique est simple : il ne demande qu'une prise correctement protégée, et il n'y a ni flamme ni évacuation. Il consomme de l'électricité, dont le prix au Maroc pèse sur la facture.</p>
<p>Le chauffe-eau gaz instantané chauffe à la demande, sans réserve : il n'y a pas de limite de litres, mais un débit maximum, exprimé en litres par minute. Il demande une arrivée de gaz, une évacuation des fumées vers l'extérieur, et un entretien. Un 6 L/min suffit pour un lavabo ou une douche économe ; un 10 L/min tient une douche confortable et la cuisine en même temps.</p>

<h2>5. Monophasé ou triphasé : le piège de l'instantané</h2>
<p>Un chauffe-eau instantané électrique de 9 à 24 kW ne fonctionne pas sur une installation domestique ordinaire : il demande du 380 V triphasé et une ligne dédiée. Les modèles relevés au Maroc le disent dans leur référence (09KW380V, 24KW380V).</p>
<p>Les modèles en 220 V monophasé, à 5,5 ou 7 kW, demandent déjà une ligne dédiée et un disjoncteur adapté. Avant d'acheter, vérifiez ce que votre tableau peut supporter : c'est le point qui transforme un achat à 1 349 DH en travaux à plusieurs milliers de dirhams.</p>

<h2>6. Combien ça coûte, en dirhams</h2>
<p>Les ballons électriques relevés le 23 décembre 2026 vont de 549 DH (Bandini 50 L en promotion) à 2 279 DH (Bosch 80 L). Les chauffe-eau gaz instantanés vont de 1 390 à 1 999 DH pour 6 à 10 L/min. Les instantanés électriques triphasés vont de 3 599 à 5 259 DH.</p>
<p>À ce prix s'ajoute l'installation : Electroplanet affiche un service d'installation à 249 DH sur une de ses fiches, ce qui ne couvre pas les travaux électriques ou de plomberie supplémentaires.</p>

<h2>7. La consommation, en ordre de grandeur</h2>
<p>Pour chauffer 50 litres d'eau de 15 °C à 65 °C, il faut environ 2,9 kWh : c'est de la physique, pas une promesse de facture (50 kg × 50 °C × 4,18 kJ/kg/°C). Un ballon de 2 000 W met donc environ une heure et demie à chauffer complètement sa réserve. Un 80 L demande environ 4,7 kWh par chauffe complète.</p>
<p>Un chauffe-eau bien isolé et réglé à 60-65 °C maintient ensuite sa température pour beaucoup moins. C'est pourquoi un ballon de qualité moyenne bien réglé coûte moins qu'un ballon haut de gamme réglé à 80 °C.</p>

<h2>8. Avant de payer, cinq vérifications</h2>
<ol>
  <li>La capacité correspond-elle au nombre de personnes, avec une marge d'une douche ?</li>
  <li>Le modèle est-il en 220 V monophasé, et votre tableau a-t-il la place pour son disjoncteur ?</li>
  <li>La résistance et l'anode se trouvent-elles au Maroc, et à quel prix ?</li>
  <li>Le groupe de sécurité est-il fourni, et la garantie couvre-t-elle la cuve ?</li>
  <li>Le prix affiché est-il celui du jour ? Sur ce rayon, les remises de 10 à 60 % sont courantes.</li>
</ol>

<div class="note">
<strong>Notre règle</strong>
Aucun prix de cette page n'est estimé. Chaque montant vient d'une fiche de revendeur marocain lue le 23 décembre 2026, et la date est indiquée sur la page de relevé.
</div>
"""))
# ---------------------------------------------------------------- GUIDE 2
PAGES.append(dict(
    slug="prix-chauffe-eau-maroc.html",
    path="/guides/prix-chauffe-eau-maroc.html",
    kicker="Relevé de prix",
    title="Prix des chauffe-eau au Maroc : relevé daté de décembre 2026",
    h1="Prix des chauffe-eau au Maroc, relevé du 23 décembre 2026",
    description="Vingt-six chauffe-eau avec leur prix en dirhams, l'enseigne et la date du relevé : ballons électriques, gaz instantanés et instantanés électriques chez Bricoma, Electroplanet et Marjane Mall.",
    date="23 décembre 2026",
    read="5 min",
    body="""
<p class="lede">Ce relevé a été fait le 23 décembre 2026 sur les fiches publiques de trois revendeurs marocains. Il ne prétend pas être exhaustif : il donne des points de repère réels, avec l'enseigne et la date, pour situer un modèle avant de commander. Les prix barrés sont ceux affichés avant remise sur la même fiche.</p>

{prix_table}

<h2>Ce que disent ces chiffres</h2>
<p><strong>De 549 à 1 149 DH</strong>, on trouve les ballons électriques en promotion, notamment les Bandini 50 et 80 litres, affichés à 549 DH et 1 149 DH au lieu de 1 465 DH et 2 500 DH le jour du relevé. Ces remises de 54 à 63 % sont les plus fortes du rayon : elles méritent une vérification du stock et de la garantie avant de commander.</p>
<p><strong>De 1 329 à 2 279 DH</strong>, la gamme courante des ballons de 30 à 100 litres, en marques Zanussi, Bosch, Ariston et REC ECO. Un 80 litres se situe autour de 1 700 à 1 900 DH, un 100 litres autour de 1 900 à 2 200 DH.</p>
<p><strong>De 1 390 à 1 999 DH</strong>, les chauffe-eau gaz instantanés de 6 et 10 litres par minute. Le passage de 6 à 10 L/min coûte environ 300 à 500 DH, et c'est ce qui décide du confort : un 6 L/min suffit pour une douche économe, pas pour deux points d'eau simultanés.</p>
<p><strong>De 1 349 à 5 259 DH</strong>, les instantanés électriques. Les deux modèles 220 V (5,5 et 7 kW) restent dans la gamme d'un ballon ; les modèles 380 V triphasés de 9 à 24 kW sont un autre monde, avec des travaux à prévoir.</p>

<h2>Promotions : ce qu'il faut vérifier</h2>
<ul>
  <li>Un prix barré très élevé peut cacher un modèle de fin de série : vérifiez que la résistance et l'anode restent disponibles.</li>
  <li>Vérifiez le stock et le mode de retrait : un ballon de 100 litres ne se transporte pas dans n'importe quelle voiture.</li>
  <li>Demandez la facture : la garantie de la cuve en dépend, et c'est la partie qui coûte cher quand elle lâche.</li>
  <li>Comparez le prix final, pas le pourcentage de remise.</li>
</ul>

<h2>Ce que le prix ne dit pas</h2>
<p>Deux ballons au même prix peuvent différer sur quatre points invisibles ici : la qualité de la cuve et sa garantie (deux à sept ans selon les modèles), la résistance (stéatite ou blindée), l'épaisseur de l'isolation, et la présence d'une anode de protection. Ces quatre points décident de la durée de vie, pas de la température de l'eau le premier jour.</p>

<h2>Le coût complet</h2>
<p>Au prix du ballon s'ajoutent le groupe de sécurité (souvent fourni), le raccordement, et parfois une ligne électrique dédiée. Sur les fiches relevées, Electroplanet affiche un service d'installation à 249 DH. Pour un remplacement à l'identique, c'est souvent suffisant ; pour une première installation, il faut compter la plomberie et l'électricité en plus.</p>

<div class="note">
<strong>Comment lire ce tableau</strong>
Chaque ligne porte l'enseigne et la date du relevé. Un prix sans date ne vaut rien : sur ce rayon, les promotions changent d'une semaine à l'autre.
</div>
"""))

# ---------------------------------------------------------------- GUIDE 3
PAGES.append(dict(
    slug="electrique-ou-gaz.html",
    path="/guides/electrique-ou-gaz.html",
    kicker="Décision",
    title="Chauffe-eau électrique ou gaz ? Comment trancher",
    h1="Chauffe-eau électrique ou gaz : la décision en trois cas",
    description="Ballon électrique à accumulation ou chauffe-eau gaz instantané : les trois cas qui décident, le coût de chaque solution et les contraintes d'installation au Maroc.",
    date="23 décembre 2026",
    read="7 min",
    body="""
<p class="lede">La question revient à chaque remplacement de ballon, et la réponse dépend de ce qui existe déjà dans le logement. Un chauffe-eau gaz sans évacuation correcte est dangereux ; un ballon électrique dans un logement mal câblé fait sauter le disjoncteur. Voici les trois cas, avec les prix relevés au Maroc.</p>

<h2>Cas 1 : appartement, pas de gaz installé</h2>
<p>La question ne se pose pas : ce sera un ballon électrique à accumulation. Il ne demande qu'une alimentation protégée, et il n'y a ni flamme, ni évacuation, ni bouteille à changer.</p>
<p>Budget : 549 à 2 279 DH selon la capacité et la marque, plus le raccordement. Comptez 50 litres pour deux personnes, 80 litres pour trois ou quatre.</p>

<h2>Cas 2 : maison avec gaz, consommation régulière</h2>
<p>Le chauffe-eau gaz instantané devient intéressant : pas de réserve limitée, pas de ballon qui tourne toute la journée, et de l'eau chaude tant qu'il y a du gaz. Il faut une arrivée de gaz, une évacuation des fumées vers l'extérieur, et un entretien annuel.</p>
<p>Budget : 1 390 à 1 999 DH pour 6 à 10 L/min, plus l'installation gaz. Le 10 L/min est le choix confortable pour une famille : il tient une douche et la cuisine en même temps.</p>

<h2>Cas 3 : gros besoins ou plusieurs salles de bain</h2>
<p>Trois solutions, et aucune n'est universelle : un ballon de 100 litres et plus (2 190 à 2 279 DH relevés), un chauffe-eau gaz de 10 L/min, ou un instantané électrique triphasé si le logement est équipé en 380 V.</p>
<p>L'instantané électrique de 9 à 24 kW coûte 3 599 à 5 259 DH et demande une ligne dédiée : c'est un choix de construction ou de rénovation lourde, pas un remplacement de ballon.</p>

<h2>Ce qu'on ne dit pas dans les fiches</h2>
<ul>
  <li><strong>Le gaz demande une évacuation.</strong> Un chauffe-eau gaz installé dans une salle de bain sans conduit vers l'extérieur est un danger réel, pas un détail de confort.</li>
  <li><strong>Le ballon électrique chauffe la nuit ou en continu.</strong> Selon le réglage, il consomme quand personne ne l'utilise, ce qui pèse sur la facture.</li>
  <li><strong>Le calcaire use les deux.</strong> Un ballon entartré chauffe moins vite et consomme plus ; un échangeur gaz entartré perd du débit.</li>
  <li><strong>La garantie de la cuve</strong> est le vrai indicateur de qualité d'un ballon électrique, pas le nombre de fonctions.</li>
</ul>

<h2>Le calcul honnête</h2>
<p>Un ballon de 50 L à 2 000 W consomme environ 2,9 kWh pour chauffer sa réserve de 15 à 65 °C. Si vous prenez deux douches par jour, il chauffe en gros une fois par jour, parfois moins en été. Le coût annuel dépend donc surtout du prix du kWh et du nombre de personnes, pas de la marque du ballon.</p>
<p>Un chauffe-eau gaz consomme du gaz à chaque usage, sans stockage : la dépense suit exactement la consommation d'eau chaude. Pour une famille qui se douche à heure fixe, les deux solutions se tiennent ; pour une maison occupée toute la journée avec des usages dispersés, le gaz instantané évite de maintenir 80 litres chauds pour rien.</p>

<h2>Le cas de la baignoire et des pics de consommation</h2>
<p>Une baignoire consomme 120 à 150 litres d'eau mitigée, soit bien plus qu'une douche. Avec un ballon de 50 litres, l'eau chaude ne suffit pas et il faut attendre une chauffe complète : c'est le cas typique où un 80 ou 100 litres s'impose, ou un gaz instantané de 10 L/min qui chauffe à la demande.</p>
<p>Attention aussi aux pics : deux douches à la suite, un lave-vaisselle et une machine à laver le matin, et la réserve se vide plus vite que prévu. Si votre logement a plusieurs salles de bain utilisées en même temps, aucun ballon de 50 litres ne suivra, quelle que soit sa marque.</p>

<h2>Ce qu'il faut demander à l'installateur</h2>
<ul>
  <li>La puissance disponible sur le tableau et la section du câble existant, s'il s'agit d'un remplacement.</li>
  <li>L'état du groupe de sécurité et la présence d'un clapet anti-retour.</li>
  <li>Pour le gaz : l'état du conduit d'évacuation et de la ventilation de la pièce.</li>
  <li>Le prix de la pose séparé de celui de la fourniture, et la garantie de la cuve écrite sur la facture.</li>
</ul>

<div class="note">
<strong>Le calcul en une ligne</strong>
Un ballon 50 L à 549 DH plus le raccordement règle le cas d'un appartement de deux personnes. Une maison avec gaz et trois enfants sera mieux servie par un 10 L/min à 1 999 DH, à condition que l'évacuation existe déjà.
</div>
"""))

# ---------------------------------------------------------------- GUIDE 4
PAGES.append(dict(
    slug="entretien-calcaire.html",
    path="/guides/entretien-calcaire.html",
    kicker="Entretien",
    title="Entretien d'un chauffe-eau : calcaire, anode et sécurité",
    h1="Entretien d'un chauffe-eau : ce qui le tue en premier",
    description="Détartrage, anode de magnésium, groupe de sécurité, thermostat : comment entretenir un chauffe-eau électrique ou gaz au Maroc et éviter la panne qui coûte cher.",
    date="23 décembre 2026",
    read="8 min",
    body="""
<p class="lede">Un chauffe-eau meurt rarement de sa résistance. Il meurt du calcaire qui l'isole, de l'anode qui disparaît sans être remplacée, ou d'un groupe de sécurité bouché qui laisse monter la pression. Trois gestes, faits au bon rythme, changent sa durée de vie.</p>

<h2>1. Le calcaire, ennemi numéro un</h2>
<p>L'eau de nombreuses villes marocaines est calcaire. Dans un ballon, le carbonate se dépose sur la résistance et au fond de la cuve. Résultat : la résistance chauffe moins bien, consomme plus, et finit par griller.</p>
<ul>
  <li><strong>Signes</strong> : bruit de bouilloire pendant la chauffe, eau chaude qui met plus longtemps à arriver, facture qui monte sans changement d'usage.</li>
  <li><strong>Fréquence</strong> : un détartrage tous les un à deux ans dans une eau calcaire, tous les trois ans ailleurs.</li>
  <li><strong>Comment</strong> : vidange, démontage de la résistance ou du groupe, nettoyage mécanique doux, rinçage. C'est un travail de plombier, pas une opération à faire seul sur un ballon mural plein.</li>
</ul>

<h2>2. L'anode de magnésium</h2>
<p>C'est la pièce que personne ne regarde et qui protège la cuve de la corrosion. L'anode sacrificielle se ronge à la place de l'acier. Quand elle a disparu, c'est la cuve qui commence à rouiller, et une cuve percée ne se répare pas.</p>
<p>Faites-la vérifier à chaque détartrage, et remplacer si elle est très entamée. Une anode coûte peu ; un ballon neuf coûte entre 549 et 2 279 DH selon la capacité.</p>

<h2>3. Le groupe de sécurité</h2>
<p>Sur un ballon électrique, le groupe de sécurité laisse s'écouler un peu d'eau quand la pression monte pendant la chauffe. C'est normal. Ce qui ne l'est pas :</p>
<ul>
  <li>aucun écoulement pendant des mois (la soupape est peut-être bloquée),</li>
  <li>un écoulement permanent et important (pression du réseau trop haute ou membrane usée).</li>
</ul>
<p>Faites manœuvrer la soupape une à deux fois par an, et vérifiez qu'elle se referme. Un groupe de sécurité bloqué peut faire gonfler puis fissurer la cuve.</p>

<h2>4. Le thermostat et la température</h2>
<p>Régler un ballon à 60-65 °C suffit : au-delà, le calcaire se dépose plus vite et le risque de brûlure augmente. En dessous de 55 °C, le risque de développement bactérien dans la réserve augmente, ce qui n'est pas souhaitable non plus.</p>
<p>Un thermostat fatigué se reconnaît à une eau tiède alors que le voyant de chauffe reste allumé longtemps. C'est une pièce bon marché, à changer avant que la résistance ne souffre.</p>

<h2>5. Le chauffe-eau gaz : l'entretien n'est pas optionnel</h2>
<p>Un chauffe-eau gaz instantané demande un nettoyage de l'échangeur et un contrôle de la combustion. Les signes qui imposent d'arrêter l'appareil tout de suite :</p>
<ul>
  <li>une flamme jaune au lieu de bleue,</li>
  <li>une odeur de gaz, même légère,</li>
  <li>une fumée ou une suie autour de l'appareil,</li>
  <li>un fonctionnement irrégulier à l'ouverture du robinet.</li>
</ul>
<p>Ces symptômes peuvent indiquer une évacuation bouchée ou une combustion incomplète : coupez l'appareil et faites intervenir un professionnel. Un chauffe-eau gaz ne se bricole pas.</p>

<h2>6. Ce qui se répare et ce qui ne se répare pas</h2>
<ul>
  <li><strong>Se répare</strong> : résistance, thermostat, anode, groupe de sécurité, joint.</li>
  <li><strong>Se répare mal</strong> : cuve entartrée en profondeur, échangeur gaz entartré.</li>
  <li><strong>Ne se répare pas</strong> : cuve percée. Un ballon qui fuit par la cuve se remplace.</li>
</ul>

<h2>7. Le calendrier d'entretien</h2>
<p>Une fois par an : manœuvrer la soupape, vérifier l'absence de fuite, écouter la chauffe. Tous les un à deux ans en eau calcaire : détartrage et contrôle de l'anode. Tous les cinq à sept ans : envisager le remplacement si les pièces ne se trouvent plus, même si le ballon fonctionne encore.</p>

<div class="note">
<strong>Le test en une minute</strong>
Ouvrez un robinet d'eau chaude et écoutez la chauffe : si le bruit ressemble à une bouilloire qui bout, le calcaire est là. Un détartrage coûte moins cher qu'un ballon neuf.
</div>
"""))

# ---------------------------------------------------------------- GUIDE 5
PAGES.append(dict(
    slug="installer-chauffe-eau.html",
    path="/guides/installer-chauffe-eau.html",
    kicker="Installer",
    title="Installer un chauffe-eau au Maroc : ce qu'il faut vérifier",
    h1="Installer un chauffe-eau au Maroc : la liste avant de brancher",
    description="Section de câble, disjoncteur, groupe de sécurité, évacuation du gaz, garantie : ce qu'il faut vérifier avant d'installer ou de remplacer un chauffe-eau au Maroc.",
    date="23 décembre 2026",
    read="7 min",
    body="""
<p class="lede">Un chauffe-eau mal installé fonctionne quand même, jusqu'au jour où il ne fonctionne plus. Les trois causes de sinistre sont toujours les mêmes : une ligne électrique sous-dimensionnée, une évacuation gaz absente ou bouchée, et un groupe de sécurité monté à l'envers. Voici la liste à passer avant de brancher.</p>

<h2>1. L'électricité : section et protection</h2>
<p>Un ballon de 2 000 W en 220 V tire environ 9 ampères. Il lui faut une ligne dédiée avec un disjoncteur adapté, et un câble d'une section suffisante pour la longueur du trajet. Un ballon branché sur une prise de circuit éclairage fait sauter le disjoncteur dès qu'autre chose tourne en même temps.</p>
<p>Pour un instantané électrique, la question est plus sérieuse : 7 kW en monophasé demandent une ligne dédiée et une protection bien plus forte, et les modèles de 9 à 24 kW exigent du 380 V triphasé. Aucun de ces appareils ne se branche sur une installation domestique standard sans travaux.</p>

<h2>2. La plomberie</h2>
<ul>
  <li><strong>Groupe de sécurité</strong> obligatoire à l'entrée d'eau froide, avec clapet anti-retour et soupape.</li>
  <li><strong>Vase d'expansion</strong> ou volume d'air suffisant pour absorber la dilatation.</li>
  <li><strong>Raccords souples ou dielectriques</strong> pour éviter la corrosion entre métaux différents.</li>
  <li><strong>Vidange</strong> accessible : un ballon qu'on ne peut pas vidanger ne se détartre pas.</li>
</ul>

<h2>3. Le gaz : évacuation et ventilation</h2>
<p>Un chauffe-eau gaz instantané doit évacuer ses fumées vers l'extérieur, par un conduit adapté, et la pièce doit être ventilée. Installer l'appareil dans une salle de bain sans conduit vers l'extérieur n'est pas un raccourci acceptable : c'est un risque d'intoxication au monoxyde de carbone.</p>
<p>Le raccordement gaz se fait avec un flexible homologué et un détendeur adapté au type de gaz (butane ou propane). Si vous avez un doute sur l'installation existante, faites-la vérifier avant d'acheter l'appareil, pas après.</p>

<h2>4. La pose et le support</h2>
<p>Un ballon de 100 litres plein pèse plus de 120 kg. Il se fixe sur un mur porteur, avec des chevilles adaptées, ou au sol sur un support. Un mur en brique creuse ne porte pas un ballon de 80 litres sans renfort : c'est la cause la plus fréquente de chute.</p>

<h2>5. Le prix de l'installation</h2>
<p>Sur les fiches relevées le 23 décembre 2026, Electroplanet affiche un service d'installation à 249 DH pour un chauffe-eau électrique. C'est un tarif de remplacement à l'identique, avec les raccords existants. Une première installation, un déplacement de ballon ou des travaux électriques se chiffrent à part, souvent par un plombier ou un électricien.</p>
<p>Demandez toujours un devis qui sépare la fourniture, la pose et les travaux éventuels : c'est la seule façon de comparer deux offres.</p>

<h2>6. La garantie</h2>
<p>Un chauffe-eau a deux garanties : celle de l'appareil (souvent deux ans) et celle de la cuve (souvent cinq à sept ans). La seconde est la plus importante, mais elle est conditionnée : il faut une facture, une installation conforme, et parfois un entretien documenté. Conservez la facture d'achat et celle de l'installateur.</p>

<h2>Remplacer un ballon existant : ce qui se réutilise</h2>
<p>Dans un remplacement à l'identique, une partie de l'installation reste : les arrivées d'eau, la ligne électrique si elle est correctement dimensionnée, et parfois le groupe de sécurité. Ce qui se change systématiquement : le groupe de sécurité (pièce d'usure, et souvent la cause de la fuite qui a motivé le remplacement), les raccords souples, et le joint.</p>
<p>Ce qui doit être vérifié avant de commander le nouveau ballon : le diamètre et l'entraxe des fixations murales, la position des piquages eau froide et eau chaude, et l'encombrement. Un ballon de même capacité mais d'une autre marque peut ne pas se poser au même endroit, et transforme un remplacement d'une heure en chantier de plomberie.</p>
<p>Enfin, profitez du remplacement pour vidanger et nettoyer le circuit : remettre un ballon neuf sur des tuyaux entartrés réduit sa durée de vie.</p>

<h2>7. La liste courte</h2>
<ol>
  <li>La ligne électrique est-elle dédiée, avec le bon disjoncteur ?</li>
  <li>Le groupe de sécurité est-il neuf et monté dans le bon sens ?</li>
  <li>Le mur ou le support peut-il porter le poids du ballon plein ?</li>
  <li>Pour le gaz : y a-t-il une évacuation vers l'extérieur et une ventilation ?</li>
  <li>La facture et la garantie de la cuve sont-elles conservées ?</li>
  <li>Le devis sépare-t-il fourniture, pose et travaux ?</li>
</ol>

<div class="note">
<strong>Notre règle</strong>
Nous ne citons que des prix vus sur des fiches de revendeurs marocains, avec la date. Les tarifs d'installation varient d'un plombier à l'autre : demandez un devis, pas une estimation.
</div>
"""))

# ---------------------------------------------------------------- À PROPOS
PAGES.append(dict(
    slug="a-propos.html",
    path="/a-propos.html",
    kicker="À propos",
    title="À propos de Chauffe-eau Maroc",
    h1="À propos de Chauffe-eau Maroc",
    description="Qui publie Chauffe-eau Maroc, comment les prix sont relevés, et pourquoi aucun commerçant ne paie pour figurer dans nos pages.",
    date="23 décembre 2026",
    read="2 min",
    meta=False,
    body="""
<p class="lede">Chauffe-eau Maroc est un site indépendant publié par TMBTP Studio, au Maroc. Il explique comment choisir, installer et entretenir un chauffe-eau, avec des prix relevés en dirhams et datés.</p>

<h2>Pourquoi ce site</h2>
<p>Les fiches produit des revendeurs marocains donnent la capacité, la puissance et le prix. Elles ne disent pas combien de litres il faut pour quatre personnes, ni pourquoi un instantané de 24 kW ne se branche pas sur une prise ordinaire. Ces pages répondent à ces questions, dans l'ordre où elles se posent : choisir, comparer, installer, entretenir.</p>

<h2>Comment les prix sont relevés</h2>
<ul>
  <li>Chaque prix vient d'une page publique de revendeur marocain, lue à la date indiquée sur la ligne.</li>
  <li>Nous ne publions pas de prix estimé, ni de fourchette sans source.</li>
  <li>Les remises affichées par un revendeur sont reprises telles quelles, avec le prix barré d'origine.</li>
  <li>Un prix peut changer le lendemain : la date du relevé est là pour que vous sachiez de quand date l'information.</li>
</ul>

<h2>Indépendance</h2>
<p>Aucun commerçant ne paie pour figurer dans nos pages, et aucun classement n'est vendu. Les liens sortants renvoient vers les fiches des revendeurs dont nous citons les prix. Aujourd'hui, aucune commission ne nous est versée sur ces liens ; si cela change, la mention sera mise à jour sur chaque page concernée, et le pied de page le dira clairement.</p>

<h2>Corrections</h2>
<p>Si un prix, un modèle ou une information technique est faux ou périmé, écrivez-nous : <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>. Nous corrigeons et nous indiquons la date de la correction.</p>
"""))

# ---------------------------------------------------------------- CONTACT
PAGES.append(dict(
    slug="contact.html",
    path="/contact.html",
    kicker="Contact",
    title="Contacter Chauffe-eau Maroc",
    h1="Contacter Chauffe-eau Maroc",
    description="Écrire à la rédaction de Chauffe-eau Maroc : questions sur un guide, correction d'un prix, suggestion de sujet.",
    date="23 décembre 2026",
    read="1 min",
    meta=False,
    body="""
<p class="lede">Une seule adresse pour tout : <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>.</p>

<h2>Ce à quoi nous répondons</h2>
<ul>
  <li>Une erreur de prix ou une fiche qui a changé.</li>
  <li>Une question sur un guide, un modèle cité, une méthode d'entretien.</li>
  <li>Une suggestion de sujet à traiter.</li>
</ul>

<h2>Ce que nous ne faisons pas</h2>
<ul>
  <li>Nous ne vendons pas de chauffe-eau et nous ne prenons pas de commandes.</li>
  <li>Nous ne faisons pas d'installation ni de dépannage : adressez-vous à un plombier ou à un électricien.</li>
  <li>Nous ne donnons pas de diagnostic à distance sur une installation gaz : c'est un professionnel sur place qui doit voir l'appareil.</li>
</ul>

<p class="small">Délai de réponse habituel : quelques jours ouvrés.</p>
"""))

# ---------------------------------------------------------------- CONFIDENTIALITÉ
PAGES.append(dict(
    slug="confidentialite.html",
    path="/confidentialite.html",
    kicker="Confidentialité",
    title="Confidentialité et cookies — Chauffe-eau Maroc",
    h1="Confidentialité et cookies",
    description="Quelles données ce site collecte, quels cookies il utilise, ce qu'il en est de la publicité et des liens vers les revendeurs.",
    date="23 décembre 2026",
    read="3 min",
    meta=False,
    body="""
<p class="lede">Ce site est un site de contenu statique. Il n'a pas de compte utilisateur, pas de formulaire, pas de newsletter, et il ne vous demande aucune donnée personnelle pour être lu.</p>

<h2>Qui est responsable</h2>
<p>Le site chauffe-eau.tmbtpstudio.com est publié par TMBTP Studio. Pour toute question relative à ces données : <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>.</p>

<h2>Données techniques</h2>
<p>Le site est hébergé par GitHub Pages. Comme tout hébergeur, celui-ci reçoit les requêtes nécessaires à l'affichage des pages (adresse IP, type de navigateur, page demandée) et les conserve selon sa propre politique de confidentialité. Nous n'avons pas accès à ces journaux pour identifier des visiteurs.</p>

<h2>Cookies</h2>
<p>Aujourd'hui, ce site ne pose pas de cookie publicitaire ni de cookie de mesure d'audience, et n'utilise pas d'outil d'analyse tiers. Si cela change, cette page sera mise à jour avant la mise en service, avec la liste des cookies et la façon de les refuser.</p>

<h2>Publicité</h2>
<p>Ce site n'affiche pas de publicité à ce jour. S'il en affiche à l'avenir, ce sera très probablement via Google AdSense, et voici ce qu'il faudra savoir :</p>
<ul>
  <li>Google et ses partenaires utilisent des cookies pour diffuser des annonces en fonction de vos visites antérieures sur ce site ou sur d'autres sites.</li>
  <li>La publicité personnalisée peut être désactivée dans les <a href="https://www.google.com/settings/ads" rel="nofollow noopener" target="_blank">paramètres des annonces Google</a>.</li>
  <li>Vous pouvez aussi gérer les cookies des annonceurs partenaires via <a href="https://www.aboutads.info/choices/" rel="nofollow noopener" target="_blank">aboutads.info</a>.</li>
</ul>

<h2>Liens vers les revendeurs</h2>
<p>Nos pages citent des prix relevés sur des sites de revendeurs marocains et renvoient vers leurs fiches. Une fois sur ces sites, ce sont leurs politiques de confidentialité et leurs cookies qui s'appliquent. Nous n'avons aucun accès aux données que vous y saisissez.</p>

<h2>Affiliation</h2>
<p>Aujourd'hui, aucun lien de ce site ne nous verse de commission. Si un programme d'affiliation est mis en place, les pages concernées le mentionneront explicitement, et le pied de page aussi. Cette mention ne changera pas nos relevés de prix : un modèle n'entre pas dans un guide parce qu'il rapporte.</p>

<h2>Vos droits</h2>
<p>Nous ne détenons pas de fichier de visiteurs. Pour toute demande liée à des données qui nous auraient été transmises par courriel, écrivez à <a href="mailto:hello@tmbtpstudio.com">hello@tmbtpstudio.com</a>.</p>

<p class="small">Dernière mise à jour : 23 décembre 2026.</p>
"""))
