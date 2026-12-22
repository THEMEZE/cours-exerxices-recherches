# -*- coding: utf-8 -*-
"""Contenu YAML du Bloc Laser, partie 1 (TD01 image seule, TD02 ajustement gaussien).
Les chiffres proviennent des scripts de fichiers/Bloc Laser/Data/corriges/."""
from am_part1 import META

EX = {}

# ============================================================== TD01 / EX01
EX["bloclaser_td01_ex01_lecture_donnees_et_image"] = dict(
    id="bloclaser_td01_ex01", intitule="Lire data.csv et une image de caméra (Profil1.tif)",
    td="bloclaser_td01", facultatif=False, seance=1, cours_rattache=["onip.images_numpy"],
    metadonnees=META("50 min", 2),
    enonce_intro="""Le projet exploite 15 images d'un faisceau laser prises à des distances $z$ différentes du col (waist). Les distances sont dans \\texttt{data.csv} (colonne 1 en {\\bf mm}, colonne 2 : nom du fichier image). Ici, on lit ce fichier et {\\bf une} image (\\texttt{Profil1.tif}, $z=-51$ mm), on affiche l'image et on en relève les extrema.""",
    prerequis=[dict(titre="Python et Numpy", texte="Listes, tableaux, \\texttt{np.append}, indexation 2D, Bloc 1."),
               dict(titre="Matplotlib", texte="\\texttt{plt.imread}, \\texttt{plt.imshow}.")],
    objectifs_pedagogiques_etudiants=[
        dict(titre="Lire un fichier CSV", texte="Comprendre ce que font les lignes fournies par l'énoncé et en proposer une version plus robuste."),
        dict(titre="Contrôler le type des données", texte="Constater qu'une image « 8 bits » est ici stockée en \\texttt{uint16} et en tirer les conséquences."),
    ],
    objectifs_pedagogiques_enseignants=[dict(titre="Points de vigilance", texte="(i) Les fichiers sont des TIFF \\texttt{uint16} big-endian (valeurs 0--222), alors que l'énoncé annonce 8 bits ; (ii) \\texttt{data.csv} a 15 lignes mais le dossier contient 16 images plus \\texttt{Profil5ini.tif} : \\texttt{Profil16.tif} n'est pas référencé ; (iii) \\texttt{Profil5ini.tif} est la même mesure que \\texttt{Profil5.tif} avec un fond non nul (voir TD04).")],
    point_cours=[
        dict(titre="Structure d'une image", texte="Une image en niveaux de gris est un tableau \\texttt{image[ligne, colonne]} $=$ \\texttt{image[y, x]} : le {\\bf premier} indice est l'ordonnée (vers le bas). Ici $500\\times500$ pixels, valeurs de $0$ (noir) à $222$ au maximum selon l'image."),
        dict(titre="Unités", texte="$z$ est donné en {\\bf mm} ; la taille d'un pixel est $4{,}65\\ \\mu$m ; la longueur d'onde est $1{,}3\\ \\mu$m. Les ajustements se font en unités SI (mètres) pour que les paramètres aient des ordres de grandeur comparables."),
    ],
    accroche_point_cours_essentiel=[dict(duree_introduction="4 min", titre="Un faisceau laser vu par une caméra",
        question_d_accroche="Une caméra voit une tache lumineuse. Que peut-on mesurer à partir d'une seule image ? De combien d'images a-t-on besoin pour savoir si le faisceau est « bon » ?",
        texte="{\\bf Une image donne la taille du faisceau à une distance $z$ ; la qualité du faisceau se lit dans l'évolution de cette taille avec $z$.} D'où les 15 images prises à des positions différentes.")],
    outils_informatiques=[dict(titre="Lecture robuste de data.csv", texte="""Les lignes fournies construisent deux tableaux en ajoutant un élément à la fois :
\\begin{verbatim}
z = []; nom = []
with open('data.csv', 'r') as f:
    reader = csv.reader(f, delimiter=',')
    for row in reader:
        z = np.append(z, float(row[0]))
        nom = np.append(nom, row[1])
\\end{verbatim}
Elles lisent chaque ligne, convertissent la 1\\up{re} colonne en flottant et gardent la 2\\up{e} comme chaîne : \\texttt{z} contient les 15 positions (mm), \\texttt{nom} les 15 noms de fichiers. Défaut : \\texttt{np.append} {\\bf recopie} le tableau à chaque appel (coût $O(n^2)$ au total) ; sans importance pour 15 lignes, mais à éviter pour 15\\,000. Variante recommandée : accumuler dans des listes puis convertir une fois avec \\texttt{np.array}, ouvrir avec \\texttt{newline=''} (recommandation du module \\texttt{csv}), et convertir $z$ en mètres.""")],
    validation_resultats=[dict(titre="Contrôles", texte="(i) $z$ a 15 éléments de $-51$ à $+106$ mm, \\texttt{nom[0]} vaut \\texttt{Profil1.tif} ; (ii) image de forme $(500,500)$ ; (iii) \\texttt{dtype} : \\texttt{>u2} ; (iv) $I_{\\max}=171$ et $I_{\\min}=0$ pour \\texttt{Profil1.tif}.")],
    difficultes_numeriques=[dict(titre="Entiers non signés", texte="Un \\texttt{uint16} {\\bf enroule} : \\texttt{image - 5} vaut $65\\,535$ là où \\texttt{image} $<5$ (mesuré : maximum $65\\,535$ au lieu de $166$). Convertir d'abord en \\texttt{float64} : \\texttt{image.astype(float)}. Les produits $I^2$ sont sûrs ici ($222^2=49\\,284<65\\,536$) mais cela tient du hasard des valeurs.")],
    interpretation_physique=[dict(titre="Ce que montre l'image", texte="Une tache brillante à peu près gaussienne, décentrée par rapport au centre du capteur (barycentre en $(241,265)$ pour un centre à $(249{,}5;249{,}5)$) : le faisceau ne se propage pas exactement selon l'axe de translation de la caméra.")],
    liens_autres_disciplines=[dict(discipline="Instrumentation", texte="Une caméra CCD/CMOS est une matrice de capteurs ; chaque pixel intègre une énergie convertie en niveaux de gris sur $n$ bits."),
        dict(discipline="Informatique", texte="Boutisme (endianness) : l'ordre des octets des \\texttt{uint16} d'un TIFF est déclaré dans le fichier ; une bibliothèque d'images le lit pour vous.")],
    remarques_pedagogiques_ecueils_classiques=[
        dict(titre="Confondre mm et m", texte="$z=-51$ correspond à $-0{,}051$ m ; un oubli de conversion donne un M$^2$ faux d'un facteur $10^3$."),
        dict(titre="Lire \\texttt{image[x, y]}", texte="L'indexation est \\texttt{image[y, x]} ; l'inversion produit des profils transposés."),
        dict(titre="Supposer 8 bits", texte="Le type est \\texttt{uint16} : toute opération qui suppose des \\texttt{uint8} (division, comparaison à $255$) est à vérifier.")],
    remarques_pedagogiques_conseils_animation=[dict(titre="Faire vérifier le type", texte="Demander à chaque binôme d'imprimer \\texttt{image.dtype} et \\texttt{image.max()} avant toute autre opération.")],
    bilan=[dict(titre="À retenir", texte="Une image est un tableau \\texttt{[y, x]} dont il faut contrôler type, forme et unités avant calcul ; $z$ en mm doit être converti ; le type entier non signé impose une conversion en flottant.")],
    questions=[
        dict(id="Q1", enonce="Écrire les lignes de lecture de \\texttt{data.csv} fournies. Que permettent-elles de faire ?",
             coup_de_pouce="Que contient \\texttt{row} à chaque itération ? Quel est le type de \\texttt{z} et de \\texttt{nom} à la fin ?",
             correction="Elles lisent \\texttt{data.csv} et construisent \\texttt{z} (15 positions en mm, flottants) et \\texttt{nom} (15 noms de fichiers).",
             solution=[dict(titre="Contrôle", texte="Avec la fonction \\texttt{read\\_positions} de \\texttt{laser\\_utils.py} : 15 lignes, $z$ de $-51$ à $106$ mm, \\texttt{nom[0] = Profil1.tif}. Le fichier a des fins de ligne de type Windows (\\texttt{CRLF}) et pas de saut de ligne final : \\texttt{csv.reader} gère les deux.")]),
        dict(id="Q2", enonce="Lire \\texttt{Profil1.tif} et l'afficher.",
             coup_de_pouce="\\texttt{plt.imread} puis \\texttt{plt.imshow}. Avant d'afficher, regarder la forme et le type du tableau.",
             correction="Tableau $(500,500)$ de type \\texttt{uint16} ; faisceau décentré, de forme proche d'une gaussienne.",
             solution=[dict(titre="Conversion", texte="\\texttt{image = np.asarray(Image.open('Profil1.tif')).astype(float)} garantit un tableau \\texttt{float64}. \\texttt{plt.imread} renvoie ici un \\texttt{uint16}, mais renverrait des flottants dans $[0,1]$ pour un PNG : le comportement dépend du format, d'où l'intérêt de convertir explicitement.")]),
        dict(id="Q4", enonce="Que valent l'intensité maximale et l'intensité minimale de l'image ?",
             coup_de_pouce="\\texttt{image.max()}, \\texttt{image.min()}. Que dire de la saturation de la caméra ?",
             correction="Maximum $171$, minimum $0$ : le capteur n'est pas saturé (la limite d'un 8 bits serait 255 ; pour la série, le maximum atteint $222$).",
             solution=[dict(titre="Interprétation", texte="Un minimum à $0$ indique un fond nul après prétraitement des images. Le maximum varie d'une image à l'autre ($171$ pour \\texttt{Profil1}, $200$ pour \\texttt{Profil7}, $222$ pour \\texttt{Profil16}) : l'exposition n'est pas constante, ce qui est sans conséquence pour la largeur du faisceau mais interdit de comparer les intensités absolues.")]),
    ],
)

# ============================================================== TD01 / EX02
EX["bloclaser_td01_ex02_barycentre"] = dict(
    id="bloclaser_td01_ex02", intitule="Calculer le barycentre d'une image (boucles, meshgrid, pièges d'indices)",
    td="bloclaser_td01", facultatif=False, seance=1, cours_rattache=["onip.images_numpy"],
    metadonnees=META("70 min", 3),
    enonce_intro="""Le barycentre de l'image est le point moyen pondéré par l'intensité : c'est le centre du faisceau. On le calcule de trois façons (double boucle, \\texttt{meshgrid}, \\texttt{np.average}), on compare au résultat de la formule {\\bf littérale} de l'énoncé et on trace les droites $x=x_{\\rm bary}$ et $y=y_{\\rm bary}$ sur l'image.""",
    prerequis=[dict(titre="Exercice précédent", texte="Lecture d'image."), dict(titre="Meshgrid", texte="\\texttt{np.meshgrid} : Bloc 1, séance 3.")],
    objectifs_pedagogiques_etudiants=[
        dict(titre="Vectoriser un calcul d'image", texte="Passer d'une double boucle à \\texttt{meshgrid} et vérifier l'égalité des résultats."),
        dict(titre="Détecter une convention incohérente", texte="Voir qu'une formule recopiée sans contrôle donne des axes inversés."),
    ],
    objectifs_pedagogiques_enseignants=[dict(titre="L'erreur de l'énoncé", texte="La formule donnée écrit $x_{\\rm bary}=\\sum_j\\sum_i i\\,I(i,j)/\\sum I$ où $i$ est l'indice de {\\bf ligne} ($1\\ldots n$) : appliquée littéralement, elle donne une coordonnée de ligne notée $x$ et une origine à 1. Pour \\texttt{Profil1} : $266{,}059$ au lieu de $240{,}886$ (colonne) ; et $241{,}886$ au lieu de $265{,}059$. L'étape 5 (tracer les droites et vérifier qu'elles se coupent au barycentre) permet aux étudiants de {\\bf détecter} l'erreur : à encourager plutôt qu'à corriger d'emblée.")],
    point_cours=[
        dict(titre="Définition", texte="Pour une image $I(x,y)$ discrète : $x_{\\rm bary}=\\dfrac{\\sum_{y}\\sum_{x}x\\,I(x,y)}{\\sum_y\\sum_xI(x,y)}$, de même pour $y_{\\rm bary}$. C'est le centre de masse d'une plaque de densité $I$."),
        dict(titre="Meshgrid", texte="\\texttt{X, Y = np.meshgrid(np.arange(nx), np.arange(ny))} fournit deux tableaux de forme $(n_y,n_x)$ avec \\texttt{X[i,j] = j} (colonne) et \\texttt{Y[i,j] = i} (ligne). Alors \\texttt{(X*image).sum()/image.sum()} est $x_{\\rm bary}$."),
    ],
    accroche_point_cours_essentiel=[dict(duree_introduction="3 min", titre="Où est le centre d'une tache lumineuse ?",
        question_d_accroche="Si un coin de l'image contient un peu de lumière parasite, le centre calculé reste-t-il le centre du faisceau ?",
        texte="{\\bf Non : le barycentre est une moyenne pondérée, il subit toute lumière, même faible, qui est loin du centre.} C'est l'objet de l'analyse critique (TD04).")],
    outils_mathematiques=[dict(titre="Moyenne pondérée et centre de masse", texte="$x_{\\rm bary}=\\sum_kx_kw_k/\\sum_kw_k$ avec $w_k=I_k\\ge0$. Propriété utile : le barycentre est {\\bf linéaire} en $I$ ; pour $I\\to I+c$ (fond constant), $x_{\\rm bary}\\to\\dfrac{S\\,x_{\\rm bary}+c\\,N\\,x_{\\rm centre}}{S+cN}$ où $S=\\sum I$, $N$ nombre de pixels et $x_{\\rm centre}=249{,}5$.")],
    outils_informatiques=[dict(titre="Trois implémentations", texte="""\\begin{verbatim}
# (a) double boucle (250 000 iterations Python) -- pedagogique
for i in range(ny):
    for j in range(nx):
        total += I[i, j]; sx += j * I[i, j]; sy += i * I[i, j]
# (b) vectorise
X, Y = np.meshgrid(np.arange(nx), np.arange(ny))
x_bary = (X * I).sum() / I.sum()
# (c) verification
x_bary = np.average(X, weights=I)
\\end{verbatim}
La version (b) est environ cent fois plus rapide que (a) : le travail est fait en C par Numpy.""")],
    algorithmes=[dict(titre="Complexité", texte="Les trois versions sont en $O(n_xn_y)$ ; seule la constante change. La vectorisation fait aussi disparaître les erreurs de bornes de boucle.")],
    validation_resultats=[dict(titre="Contrôles", texte="Pour \\texttt{Profil1} : $(x_{\\rm bary},y_{\\rm bary})=(240{,}8859;\\,265{,}0594)$ px pour les trois méthodes (écart $<10^{-9}$ px) ; formule littérale : $(266{,}0594;\\,241{,}8859)=(y_{\\rm bary}+1;\\,x_{\\rm bary}+1)$. Ces valeurs coïncident avec le notebook de l'enseignant (\\texttt{essai-barycentre.ipynb}).")],
    interpretation_physique=[dict(titre="Décentrage", texte="Le centre de l'image est en $(249{,}5;\\,249{,}5)$ : le faisceau est décalé de $\\approx(-8{,}6;\\,+15{,}6)$ px, soit $\\approx(-40;\\,+72)\\ \\mu$m. Sur la série, le barycentre bouge de $x\\approx201$ à $380$ px : le faisceau n'est pas parallèle à l'axe de translation de la caméra.")],
    liens_autres_disciplines=[dict(discipline="Mécanique", texte="Même formule que le centre de masse d'un solide de densité $\\rho(x,y)$."),
        dict(discipline="Statistiques", texte="Le barycentre est la moyenne d'une loi de probabilité $p(x,y)=I/\\sum I$ ; les variances de la même loi fourniront le D4$\\sigma$ (TD04).")],
    remarques_pedagogiques_ecueils_classiques=[
        dict(titre="Recopier la formule de l'énoncé", texte="Les étudiants qui appliquent $\\sum i\\,I(i,j)$ obtiennent $x_{\\rm bary}=266{,}06$ et tracent \\texttt{plt.axvline(266)} : la droite verticale est à côté du faisceau. Question à poser : « quel indice parcourt les colonnes ? »."),
        dict(titre="Origine à 1", texte="Python indexe depuis $0$ ; la formule (indices de $1$ à $n$) décale le résultat de $+1$ px."),
        dict(titre="Entiers non signés", texte="\\texttt{(X*image)} avec \\texttt{image} en \\texttt{uint16} et \\texttt{X} en entiers peut dépasser $65\\,535$ : convertir en flottant avant.")],
    remarques_pedagogiques_conseils_animation=[dict(titre="Laisser l'erreur apparaître", texte="Ne pas signaler la convention de l'énoncé : le tracé de l'étape 5 est conçu pour la révéler. Prévoir 10 minutes de discussion.")],
    bilan=[dict(titre="À retenir", texte="Un barycentre se calcule en une ligne avec \\texttt{meshgrid} ; $x$ est l'indice de colonne ; on valide un calcul en traçant le résultat ; une formule d'énoncé doit être testée, pas crue.")],
    exercices_approfondissement=[dict(niveau="licence", titre="Effet d'un fond constant sur le barycentre",
        enonce="On ajoute un fond constant $c$ à \\texttt{Profil1}. (1) Établir la formule du nouveau barycentre. (2) Calculer le décalage pour $c=5$ et $c=20$. (3) Vérifier numériquement.",
        correction="""(1) $x'=\\dfrac{\\sum x(I+c)}{\\sum(I+c)}=\\dfrac{S\\,x_{\\rm bary}+c\\sum_{\\rm pixels}x}{S+cN}$ et $\\sum x=N\\,x_{\\rm centre}$ avec $x_{\\rm centre}=249{,}5$ : le barycentre est tiré vers le centre de l'image avec un poids $cN/(S+cN)$. (2) $S=1\\,493\\,884$, $N=250\\,000$, $x_{\\rm bary}=240{,}886$ : $c=5$ donne $x'=244{,}81$ ; $c=20$ donne $x'=247{,}52$ (décalages totaux, avec $y$ : $8{,}10$ px et $13{,}69$ px). (3) Les valeurs mesurées sont identiques : $244{,}81$ et $247{,}52$. Un fond de seulement $5$ niveaux sur un maximum de $171$ déplace le barycentre de plus de 8 pixels."""),],
    questions=[
        dict(id="Q3", enonce="Calculer les coordonnées du barycentre $(x_{\\rm bary},y_{\\rm bary})$ en pixels par trois méthodes.",
             coup_de_pouce="Une double boucle d'abord, puis \\texttt{np.meshgrid}. Quel tableau contient les indices de colonne ?",
             correction="$(240{,}886;\\,265{,}059)$ px par les trois méthodes.",
             solution=[dict(titre="Comparaison", texte="Double boucle, \\texttt{meshgrid} et \\texttt{np.average} coïncident à $10^{-9}$ px. La formule littérale de l'énoncé donne $(266{,}059;\\,241{,}886)$ : les deux coordonnées sont échangées et décalées de $1$.")]),
        dict(id="Q5", enonce="Tracer sur l'image les droites $x=x_{\\rm bary}$ et $y=y_{\\rm bary}$. Se coupent-elles au barycentre du faisceau ?",
             coup_de_pouce="\\texttt{plt.axvline(x=...)} trace une droite verticale, c'est-à-dire à $x$ constant. Si les droites croisent le faisceau en dehors du maximum, que soupçonner ?",
             correction="Oui avec $(240{,}9;\\,265{,}1)$ ; non avec les valeurs de la formule littérale.",
             solution=[dict(titre="Diagnostic visuel", texte="Avec $x_{\\rm bary}=266{,}06$ (formule littérale), la droite verticale passe à $25$ px à droite du centre du faisceau, et la droite horizontale à $23$ px au-dessus : le point d'intersection est hors du maximum. Ce contrôle visuel est la seule validation de l'étape 3 ; une erreur sur les axes passe inaperçue d'un test purement numérique.")]),
    ],
)

# ============================================================== TD02 / EX01
EX["bloclaser_td02_ex01_profils_et_fonction_gaussienne"] = dict(
    id="bloclaser_td02_ex01", intitule="Profils transverses et fonction gaussienne $A+B\\,e^{-2(x-x_0)^2/w^2}$",
    td="bloclaser_td02", facultatif=False, seance=2, cours_rattache=["onip.faisceaux_gaussiens"],
    metadonnees=META("60 min", 3),
    enonce_intro="""On extrait de \\texttt{Profil1.tif} les deux profils passant par le barycentre, on écrit la fonction gaussienne à quatre paramètres, on explique la signification de chacun et on la teste.""",
    prerequis=[dict(titre="TD01", texte="Barycentre. Fonctions Python : \\texttt{def}.")],
    objectifs_pedagogiques_etudiants=[
        dict(titre="Extraire une coupe", texte="Choisir ligne et colonne passant par le barycentre sans confondre les axes."),
        dict(titre="Interpréter un modèle", texte="Donner la signification physique de $A,B,x_0,w$ et vérifier la définition du rayon à $1/e^2$."),
    ],
    objectifs_pedagogiques_enseignants=[dict(titre="Convention de nommage", texte="La coupe « selon $y=y_{\\rm bary}$ » est la {\\bf ligne} \\texttt{image[iy, :]}, fonction de $x$ : elle donne $w_x$. La coupe « selon $x=x_{\\rm bary}$ » est la colonne \\texttt{image[:, ix]}, fonction de $y$ : elle donne $w_y$. L'énoncé dit « deux coupes dans la direction $x=x_{\\rm bary}$ et $y=y_{\\rm bary}$ » : la formulation est ambiguë, il faut la clarifier avec les étudiants.")],
    point_cours=[
        dict(titre="Faisceau gaussien", texte="L'intensité transverse est $I(x)=I_0\\exp(-2x^2/w^2)$. Le {\\bf rayon} $w$ est la distance du centre où l'intensité vaut $I_0/e^2\\approx13{,}5\\,\\%$ du maximum : $\\exp(-2)=0{,}1353$."),
        dict(titre="Modèle à quatre paramètres", texte="$f(x)=A+B\\exp\\!\\big(-2(x-x_0)^2/w^2\\big)$ : $A$ fond (niveau hors du faisceau), $B$ hauteur du pic au-dessus du fond, $x_0$ centre, $w$ rayon à $1/e^2$ en intensité."),
        dict(titre="Largeur à mi-hauteur", texte="$f=A+B/2$ pour $2(x-x_0)^2/w^2=\\ln2$ : $\\mathrm{FWHM}=w\\sqrt{2\\ln2}\\approx1{,}1774\\,w$. Utile pour initialiser $w$ à partir du graphe."),
    ],
    accroche_point_cours_essentiel=[dict(duree_introduction="3 min", titre="Que mesure-t-on : la taille de la tache ?",
        question_d_accroche="La tache n'a pas de bord net. Comment définir « sa taille » de façon reproductible ?",
        texte="{\\bf On convient du rayon à $1/e^2$ de l'intensité.} Pour un faisceau gaussien, $86{,}5\\,\\%$ de la puissance est contenue dans le disque de rayon $w$ ; la définition ne dépend ni de l'éclairement ni du réglage de la caméra.")],
    outils_mathematiques=[dict(titre="Vérification de la définition du rayon", texte="$f(x_0+w)-A=B\\,e^{-2}=0{,}1353\\,B$. Test numérique : \\texttt{gauss(x0+w, A, B, x0, w) - A} $=0{,}135335\\,B$ (pour $B=1$), égal à $e^{-2}$ à $10^{-6}$ près. Fraction de puissance dans le disque de rayon $w$ : $1-e^{-2}=86{,}5\\,\\%$.")],
    outils_informatiques=[dict(titre="Ordre des arguments de la fonction", texte="Pour \\texttt{curve\\_fit}, la variable doit être le {\\bf premier} argument : \\texttt{def gauss(x, A, B, x0, w)}. Le sujet cite $A,B,x_0,\\omega$ ; le notebook de l'enseignant utilise \\texttt{gauss(x, w, A, B, x0)} : l'ordre des paramètres doit être le même dans la fonction, dans \\texttt{p0} et dans l'exploitation de \\texttt{popt}.")],
    validation_resultats=[dict(titre="Tests de la fonction", texte="(i) \\texttt{gauss(x0, A, B, x0, w)} $=A+B$ ; (ii) \\texttt{gauss(x0+w)} $-A=Be^{-2}$ ; (iii) \\texttt{gauss(x)} $\\to A$ pour $|x-x_0|\\gg w$ ; (iv) symétrie autour de $x_0$.")],
    interpretation_physique=[dict(titre="Le paramètre $A$", texte="$A$ n'est pas du bruit : c'est le niveau de fond de la caméra (courant d'obscurité, lumière parasite). Pour \\texttt{Profil1}, $A=0{,}95$ (coupe en $x$) et $0{,}23$ (coupe en $y$), négligeable devant $B=164$ et $172$.")],
    liens_autres_disciplines=[dict(discipline="Probabilités", texte="$\\exp(-2x^2/w^2)$ est une loi normale de variance $\\sigma^2=w^2/4$, donc $w=2\\sigma$ : le rayon à $1/e^2$ vaut deux écarts-types de l'intensité."),
        dict(discipline="Optique", texte="Pour un faisceau gaussien, c'est la {\\bf puissance} (et non l'amplitude) qui est gaussienne : le champ électrique varie en $\\exp(-x^2/w^2)$.")],
    remarques_pedagogiques_ecueils_classiques=[
        dict(titre="Confondre intensité et amplitude", texte="Dans $\\exp(-2x^2/w^2)$ le facteur 2 vient du carré de l'amplitude $\\exp(-x^2/w^2)$. Oublier ce 2 donne un rayon sous-estimé d'un facteur $\\sqrt2$."),
        dict(titre="Axes inversés", texte="Prendre \\texttt{image[:, iy]} au lieu de \\texttt{image[iy, :]} : le profil tracé est celui d'une autre direction.")],
    remarques_pedagogiques_conseils_animation=[dict(titre="Tester avant d'ajuster", texte="Faire tracer \\texttt{gauss} pour des valeurs choisies par les étudiants ($A=10$, $B=100$, $x_0=250$, $w=60$) et prédire la largeur à mi-hauteur ($70{,}6$ px) avant de la lire.")],
    bilan=[dict(titre="À retenir", texte="$A$ : fond, $B$ : amplitude, $x_0$ : centre, $w$ : rayon à $1/e^2$ de l'intensité ; $\\mathrm{FWHM}=1{,}177\\,w$ ; une coupe selon $y=y_{\\rm bary}$ est une fonction de $x$.")],
    questions=[
        dict(id="Q6", enonce="Tracer, sur deux graphiques, les profils de \\texttt{Profil1} selon la ligne $y=y_{\\rm bary}$ et la colonne $x=x_{\\rm bary}$.",
             coup_de_pouce="Arrondir $x_{\\rm bary}$ et $y_{\\rm bary}$ à l'entier le plus proche pour indexer. Quel indice choisit la ligne ? Quelle abscisse donner au graphe (pixels ou mètres) ?",
             correction="Deux profils en cloche, de maximum $171$ ; abscisse en pixels ou, mieux, en mètres (pixel $=4{,}65\\ \\mu$m).",
             solution=[dict(titre="Code", texte="""\\begin{verbatim}
ix, iy = int(round(x_bary)), int(round(y_bary))     # 241, 265
profil_x = image[iy, :]      # ligne iy : fonction de x
profil_y = image[:, ix]      # colonne ix : fonction de y
\\end{verbatim}
On observe que les maxima des deux coupes valent tous deux $171$ (le maximum de l'image) : les droites passent bien par le sommet.""")]),
        dict(id="Q7", enonce="Écrire la fonction \\texttt{gauss(x, A, B, x0, w)}. Que représentent les quatre paramètres ? La tester.",
             coup_de_pouce="Que vaut la fonction en $x_0$ ? loin de $x_0$ ? en $x_0+w$ ?",
             correction="$A$ fond, $B$ amplitude du pic, $x_0$ centre, $w$ rayon à $1/e^2$ ; $\\mathrm{gauss}(x_0+w)-A=Be^{-2}$.",
             solution=[dict(titre="Fonction et tests", texte="""\\begin{verbatim}
def gauss(x, A, B, x0, w):
    return A + B * np.exp(-2.0 * (x - x0) ** 2 / w ** 2)
\\end{verbatim}
Tests : $f(x_0)=A+B$ ; $f(x_0\\pm w)=A+B\\,e^{-2}$ (mesuré : $0{,}135335=e^{-2}$) ; $f\\to A$ à l'infini. {\\bf Piège} : $w$ n'intervient que par $w^2$ : $(A,B,x_0,w)$ et $(A,B,x_0,-w)$ donnent la même courbe ; l'ajustement peut renvoyer $w<0$ : prendre la valeur absolue.""")]),
    ],
)

# ============================================================== TD02 / EX02
EX["bloclaser_td02_ex02_moindres_carres_curve_fit"] = dict(
    id="bloclaser_td02_ex02", intitule="Moindres carrés et \\texttt{curve\\_fit} : principe, initialisation, incertitudes",
    td="bloclaser_td02", facultatif=False, seance=2, cours_rattache=["onip.moindres_carres"],
    metadonnees=META("90 min", 4),
    enonce_intro="""On ajuste la fonction gaussienne sur les deux profils de \\texttt{Profil1.tif} avec \\texttt{scipy.optimize.curve\\_fit}. Il faut comprendre ce que minimise la méthode, choisir des valeurs de départ \\texttt{p0} {\\bf à partir des données}, interpréter les incertitudes renvoyées et convertir les rayons en micromètres.""",
    prerequis=[dict(titre="Régression linéaire", texte="Bloc 1 séance 1 : moindres carrés pour une droite."), dict(titre="Dérivées partielles", texte="Dérivation, gradient, matrice jacobienne.")],
    objectifs_pedagogiques_etudiants=[
        dict(titre="Principe", texte="Écrire $\\chi^2(p)=\\sum_k[f(x_k,p)-y_k]^2$ et savoir pourquoi on le minimise."),
        dict(titre="Initialiser un ajustement non linéaire", texte="Déduire $p_0$ du graphe (fond, hauteur, position du maximum, largeur à mi-hauteur)."),
        dict(titre="Lire les incertitudes", texte="Interpréter la matrice de covariance renvoyée par \\texttt{curve\\_fit}."),
    ],
    objectifs_pedagogiques_enseignants=[dict(titre="Ce qui se passe avec p0 par défaut", texte="Mesuré sur \\texttt{Profil1} avec $p_0=[1,1,1,1]$ : {\\bf en pixels}, l'ajustement renvoie $w=-109$ (coupe $x$) et $-125$ (coupe $y$) avec des centres à $65$ et $76$ px au lieu de $241$ et $266$ : solutions aberrantes ; {\\bf en mètres}, la coupe $x$ converge (par chance) et la coupe $y$ échoue (\\texttt{RuntimeError}). Le comportement est {\\bf erratique} : ne pas laisser les étudiants conclure que « ça marche » parce qu'une des deux coupes a convergé.")],
    point_cours=[
        dict(titre="Moindres carrés non linéaires", texte="On cherche $p^\\star=\\arg\\min\\chi^2(p)$. Le gradient est $\\partial_{p_i}\\chi^2=2\\sum_k r_k\\,\\partial_{p_i}f(x_k)$ avec $r_k=f(x_k,p)-y_k$. Pour un modèle {\\bf linéaire} en $p$, $f=J p$ ($J$ matrice des dérivées), le minimum est donné par les équations normales $J^{\\!\\top}J\\,p=J^{\\!\\top}y$. Pour un modèle non linéaire (ici en $x_0$ et $w$), on itère : $p\\leftarrow p-(J^{\\!\\top}J+\\mu\\,\\mathrm{diag})^{-1}J^{\\!\\top}r$ (Gauss--Newton, amorti par Levenberg--Marquardt)."),
        dict(titre="Minimum local", texte="$\\chi^2$ n'est pas convexe en $(x_0,w)$ : l'algorithme converge vers le minimum {\\bf le plus proche} de $p_0$, pas forcément global. Un mauvais $p_0$ conduit à un minimum parasite (courbe presque plate, $w<0$) ou à l'échec."),
        dict(titre="Incertitudes", texte="Sous l'hypothèse d'un bruit indépendant de variance $s^2$ sur chaque point, la covariance des paramètres est $C=s^2(J^{\\!\\top}J)^{-1}$ avec $s^2=\\chi^2/(n-p)$ ($p$ paramètres) ; \\texttt{curve\\_fit} renvoie $C$ (\\texttt{pcov}) ; $\\sigma_i=\\sqrt{C_{ii}}$. C'est l'incertitude {\\bf statistique} : elle ne contient aucune erreur de modèle."),
    ],
    accroche_point_cours_essentiel=[dict(duree_introduction="5 min", titre="Pourquoi pas simplement lire la largeur sur le graphe ?",
        question_d_accroche="Lire la largeur à mi-hauteur sur le graphe prend 10 secondes. Pourquoi ajuster une courbe ?",
        texte="{\\bf Un ajustement utilise les 500 points de la coupe, pas seulement deux, et fournit une incertitude.} Lecture directe : $\\pm$ quelques pixels. Ajustement : $w=70{,}65\\pm0{,}14$ px (statistique).")],
    outils_mathematiques=[
        dict(titre="Moindres carrés = maximum de vraisemblance", texte="Si $y_k=f(x_k,p)+\\epsilon_k$ avec $\\epsilon_k\\sim\\mathcal N(0,s^2)$ indépendants, la vraisemblance est $\\propto\\exp(-\\chi^2/2s^2)$ : maximiser la vraisemblance revient à minimiser $\\chi^2$. L'hypothèse (bruit gaussien, homoscédastique, indépendant) justifie la méthode ; ici le « bruit » comprend aussi un défaut de modèle (halo, quantification)."),
        dict(titre="Estimation initiale de $w$", texte="$w_0=\\mathrm{FWHM}/\\sqrt{2\\ln2}$ où FWHM est la largeur du profil à la hauteur $A+B/2$ ; $A_0=\\min$, $B_0=\\max-\\min$, $x_{00}$ = position du maximum."),
    ],
    outils_informatiques=[dict(titre="Appel de curve\\_fit", texte="""\\begin{verbatim}
x = np.arange(500) * 4.65e-6                       # metres
p0 = [profil.min(), profil.max() - profil.min(),   # A0, B0
      x[np.argmax(profil)], fwhm / np.sqrt(2*np.log(2))]   # x00, w0
popt, pcov = curve_fit(gauss, x, profil, p0=p0)
sigma = np.sqrt(np.diag(pcov))
w = abs(popt[3])                                   # w apparait par w**2
\\end{verbatim}""")],
    algorithmes=[dict(titre="Levenberg--Marquardt", texte="\\texttt{curve\\_fit} utilise par défaut Levenberg--Marquardt : interpolation entre descente de gradient (loin du minimum, robuste) et Gauss--Newton (près du minimum, rapide). Le nombre d'évaluations de la fonction est borné (paramètre \\texttt{maxfev}) ; un \\texttt{RuntimeError} (« Number of calls to function has reached maxfev ») signale que la borne a été atteinte sans convergence.")],
    difficultes_numeriques=[dict(titre="Conditionnement et échelle des paramètres", texte="Avec $x$ en mètres ($\\sim10^{-3}$), $w\\sim3\\times10^{-4}$, $B\\sim170$, $A\\sim1$ : les paramètres diffèrent de 6 ordres de grandeur, ce qui rend le problème mal conditionné pour une valeur de départ de $1$ partout. Travailler en pixels ($w\\sim70$) rapproche les échelles mais ne suffit pas non plus avec $p_0=1$. La solution durable est de donner un $p_0$ du bon ordre de grandeur.")],
    validation_resultats=[dict(titre="Résultats mesurés sur Profil1", texte="Coupe $x$ : $w_x=70{,}655\\pm0{,}14$ px $=328{,}54\\pm0{,}67\\ \\mu$m ; $A=0{,}951$, $B=163{,}88$, $x_0=241{,}22$ px ; résidu rms $1{,}70$ niveaux. Coupe $y$ : $w_y=72{,}024\\pm0{,}09$ px $=334{,}91\\pm0{,}43\\ \\mu$m ; $A=0{,}229$, $B=171{,}51$, $y_0=266{,}34$ px ; résidu rms $1{,}12$. Ellipticité $w_y/w_x=1{,}019$. {\\bf Test synthétique} : une gaussienne de paramètres connus ($A=1$, $B=160$, $w=325{,}5\\ \\mu$m) avec bruit $\\mathcal N(0,1)$ est retrouvée à $0{,}16\\,\\%$ sur $w$ ($324{,}98\\pm0{,}41\\ \\mu$m).")],
    interpretation_physique=[dict(titre="Centre ajusté et barycentre", texte="Le centre ajusté diffère du barycentre de $+0{,}34$ px (coupe $x$) et $+1{,}28$ px (coupe $y$) : en effet la coupe est prise sur une ligne {\\bf entière} (pixel $265$), alors que le faisceau est incliné ; le maximum de la coupe $y$ est à $266{,}34$ et non à $265{,}06$. Cela préfigure l'effet d'ellipse inclinée du TD04.")],
    liens_autres_disciplines=[dict(discipline="Métrologie", texte="Toute grandeur ajustée doit être donnée avec son incertitude et ses hypothèses ; l'erreur statistique ($\\pm0{,}67\\ \\mu$m) est ici très inférieure à l'incertitude systématique (définition du rayon, halo, quantification)."),
        dict(discipline="Optimisation", texte="L'initialisation guide la convergence de toutes les méthodes locales (réseaux de neurones, recalage d'images).")],
    remarques_pedagogiques_ecueils_classiques=[
        dict(titre="Garder les paramètres à 1", texte="Voir mesures ci-dessus : l'ajustement peut « marcher » sur une coupe et échouer sur l'autre."),
        dict(titre="Se fier à $\\sigma$", texte="$\\sigma_w=0{,}67\\ \\mu$m ne mesure que le bruit des points : tous les points sont affectés de la même erreur de modèle (halo, offset de position)."),
        dict(titre="Oublier la valeur absolue", texte="Un $w$ négatif a un sens mathématique nul mais n'est pas signalé par \\texttt{curve\\_fit}.")],
    remarques_pedagogiques_conseils_animation=[dict(titre="Faire échouer d'abord", texte="Faire lancer \\texttt{curve\\_fit} sans \\texttt{p0}, observer l'échec ou le résultat absurde, puis demander comment déduire $p_0$ du graphe ; les étudiants redécouvrent seuls la règle $w=\\mathrm{FWHM}/1{,}177$.")],
    bilan=[dict(titre="À retenir", texte="Les moindres carrés minimisent $\\chi^2$ ; pour un modèle non linéaire le résultat dépend de $p_0$ ; $p_0$ se déduit du graphe ; \\texttt{pcov} donne une incertitude statistique seulement ; on valide l'ajustement sur un cas de paramètres connus.")],
    exercices_approfondissement=[
        dict(niveau="licence", titre="Équations normales pour un modèle linéaire",
             enonce="Pour $f(x,p)=a x+b$ avec $\\chi^2=\\sum_k(ax_k+b-y_k)^2$, (1) écrire $\\partial_a\\chi^2=\\partial_b\\chi^2=0$ ; (2) résoudre ; (3) retrouver $a=S_{xy}/S_{xx}$ ; (4) montrer que $\\mathrm{Var}(a)=s^2/S_{xx}$ pour la formule $C=s^2(J^{\\!\\top}J)^{-1}$.",
             correction="""(1) $\\partial_a\\chi^2=2\\sum(ax_k+b-y_k)x_k=0$ ; $\\partial_b\\chi^2=2\\sum(ax_k+b-y_k)=0$. (2) La 2\\up{e} donne $b=\\bar y-a\\bar x$ ; en reportant dans la 1\\up{re} : $a\\sum x_k^2+(\\bar y-a\\bar x)n\\bar x-\\sum x_ky_k=0$ soit $a\\big(\\sum x_k^2-n\\bar x^2\\big)=\\sum x_ky_k-n\\bar x\\bar y$. (3) Donc $a=S_{xy}/S_{xx}$. (4) $J=[x_k\\ 1]$ ; $J^{\\!\\top}J=\\begin{pmatrix}\\sum x_k^2&n\\bar x\\\\n\\bar x&n\\end{pmatrix}$, de déterminant $nS_{xx}$ ; l'élément $(1,1)$ de l'inverse vaut $n/(nS_{xx})=1/S_{xx}$ : $\\mathrm{Var}(a)=s^2/S_{xx}$ (résultat vérifié par simulation au Bloc 1)."""),
        dict(niveau="master", titre="Bruit de la coupe et incertitude sur $w$",
             enonce="Pour la coupe $x$ de \\texttt{Profil1}, le résidu rms vaut $1{,}70$ niveaux et l'incertitude statistique sur $w_x$ est $0{,}67\\ \\mu$m. (1) Comment l'incertitude dépend-elle du nombre de points effectivement dans le pic ? (2) Prévoir l'effet d'un facteur 2 sur le résidu.",
             correction="""(1) Seuls les points où $\\partial_wf\\neq0$ (le pic et ses flancs, de l'ordre de $4w/\\Delta x\\approx280$ pixels sur 500) informent sur $w$ ; $\\mathrm{Var}(w)\\propto s^2/(\\sum_k(\\partial_wf)^2)$, qui varie comme $1/N_{\\rm utiles}$ : multiplier la résolution (plus de pixels sur le faisceau) réduit $\\sigma_w$ en $1/\\sqrt N$. (2) $\\sigma_w\\propto s$ : un résidu doublé double $\\sigma_w$ ($1{,}3\\ \\mu$m). Mais comme l'erreur de modèle (halo) ne diminue pas avec $N$, il existe une borne inférieure irréductible sur l'incertitude totale."""),
    ],
    questions=[
        dict(id="Q8a", enonce="Mettre en place la méthode des moindres carrés avec \\texttt{curve\\_fit} sur les deux profils, d'abord avec \\texttt{p0} par défaut puis avec un \\texttt{p0} raisonné. Comment initialiser correctement ?",
             coup_de_pouce="Que vaut $A$ loin du pic ? que vaut $A+B$ ? où est le maximum ? Comment relier la largeur lue sur le graphe à $w$ ?",
             correction="$p_0=[\\min,\\ \\max-\\min,\\ x_{\\rm argmax},\\ \\mathrm{FWHM}/\\sqrt{2\\ln2}]$ (unités SI). Avec $p_0=1$ : échec ou solution aberrante (voir ci-dessus).",
             solution=[dict(titre="Résultats", texte="Avec $p_0$ raisonné : $w_x=328{,}5\\ \\mu$m et $w_y=334{,}9\\ \\mu$m (voir \\texttt{laser\\_02\\_ajustement\\_profil.py}). Pour la coupe $x$, $p_0=[0;171;1{,}111\\times10^{-3};3{,}12\\times10^{-4}]$ en SI ; la valeur ajustée de $w$ ($3{,}285\\times10^{-4}$ m) diffère de $5\\,\\%$ de $w_0$ : une estimation à $20\\,\\%$ suffit.")]),
        dict(id="Q8b", enonce="La taille d'un pixel est $4{,}65\\ \\mu$m. Quelles sont les tailles de faisceau en $x$ et en $y$ ?",
             coup_de_pouce="L'ajustement a-t-il été fait en pixels ou en mètres ? Convertir une seule fois.",
             correction="$w_x=70{,}66$ px $=328{,}5\\ \\mu$m ; $w_y=72{,}02$ px $=334{,}9\\ \\mu$m.",
             solution=[dict(titre="Précision", texte="Incertitudes statistiques : $\\pm0{,}67$ et $\\pm0{,}43\\ \\mu$m. L'écart $w_y-w_x=6{,}4\\ \\mu$m ($1{,}9\\,\\%$) est {\\bf 8 fois} l'incertitude statistique : le faisceau est légèrement elliptique, ce qui est cohérent avec la remarque de l'analyse critique.")]),
    ],
)
