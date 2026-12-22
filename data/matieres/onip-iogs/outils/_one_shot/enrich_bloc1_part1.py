# -*- coding: utf-8 -*-
"""
Contenu d'enrichissement du Bloc 1 (TD01) : nouvelles rubriques fusionnées dans
les YAML existants par ``merge_enrich.py``. Tous les chiffres cités ont été
vérifiés numériquement (voir docs/VERIFICATIONS.md).

Clés compatibles IPSA : accroche_point_cours_essentiel, outils_mathematiques,
liens_autres_disciplines.
Clés propres à ONIP (extension, optionnelles) : outils_informatiques,
algorithmes, validation_resultats, interpretation_physique,
exercices_approfondissement.
"""

E = {}

# ---------------------------------------------------------------- TD01 / EX01
E["bloc1_td01_ex01"] = dict(
    accroche_point_cours_essentiel=[dict(
        duree_introduction="3 min",
        titre="Pourquoi « ça marche chez mon voisin » ?",
        question_d_accroche="Deux étudiants exécutent le même script : l'un obtient un graphe, l'autre une erreur \\texttt{ModuleNotFoundError}. Le code est identique. Qu'est-ce qui diffère ?",
        texte="{\\bf Un résultat numérique dépend du code ET de son environnement} : version de l'interpréteur, version des bibliothèques, système. Un projet PyCharm associe un dossier de travail à un interpréteur précis ; savoir lequel est utilisé est le premier réflexe de débogage.")],
    outils_informatiques=[
        dict(titre="Identifier l'interpréteur et les paquets réellement utilisés",
             texte="""Dans la console du projet :
\\begin{verbatim}
import sys, numpy
print(sys.executable)    # chemin de l'interpréteur actif
print(numpy.__version__) # version réellement importée
print(numpy.__file__)    # d'où vient le module
\\end{verbatim}
Si \\texttt{sys.executable} n'est pas celui du projet, l'installation a été faite pour un autre interpréteur : c'est la cause n°1 des « module introuvable malgré l'installation »."""),
    ],
    validation_resultats=[dict(titre="Critère de réussite de l'exercice",
        texte="L'environnement est valide si et seulement si \\texttt{import numpy, matplotlib} s'exécute dans l'interpréteur du projet {\\bf et} si \\texttt{sys.executable} pointe vers cet interpréteur. Un succès de \\texttt{pip install} seul ne prouve rien.")],
    liens_autres_disciplines=[
        dict(discipline="Reproductibilité scientifique",
             texte="Figer les versions (\\texttt{pip freeze > requirements.txt}) est l'équivalent numérique de consigner le protocole expérimental et le matériel utilisé."),
        dict(discipline="Sécurité informatique",
             texte="\\texttt{pip install} exécute du code téléchargé : n'installer que des paquets connus, depuis l'index officiel, en vérifiant l'orthographe du nom (attaques par « typosquatting »)."),
    ],
)

# ---------------------------------------------------------------- TD01 / EX02
E["bloc1_td01_ex02"] = dict(
    accroche_point_cours_essentiel=[dict(
        duree_introduction="4 min",
        titre="Trouver un mot parmi un million, en 20 coups",
        question_d_accroche="Un dictionnaire trié contient $10^6$ mots. En ouvrant au milieu et en éliminant une moitié à chaque fois, combien d'ouvertures au pire faut-il pour trouver (ou conclure à l'absence) d'un mot ?",
        texte="{\\bf Chaque comparaison divise la zone de recherche par deux} : il faut au plus $\\lfloor\\log_2 n\\rfloor+1$ comparaisons ; pour $n=10^6$ : $\\log_2 10^6\\approx 19{,}93$, donc {\\bf 20} comparaisons au pire, contre $10^6$ pour un parcours linéaire.")],
    outils_mathematiques=[
        dict(titre="Majoration de la taille de la zone de recherche",
             texte="""Soit $m=\\text{haut}-\\text{bas}+1$ la taille de la zone et $\\text{mid}=\\lfloor(\\text{bas}+\\text{haut})/2\\rfloor$. La sous-zone de gauche contient $\\lfloor (m-1)/2\\rfloor$ éléments, celle de droite $\\lceil (m-1)/2\\rceil=\\lfloor m/2\\rfloor$. Donc {\\bf la taille est au plus divisée par deux} : après $k$ appels elle vaut au plus $\\lfloor n/2^k\\rfloor$. La récursion s'arrête quand la taille est nulle, c'est-à-dire pour $k\\le\\lfloor\\log_2 n\\rfloor+1$."""),
        dict(titre="Invariant",
             texte="Si la cible est présente, elle se trouve toujours dans $[\\text{bas},\\text{haut}]$. Cet invariant est préservé {\\bf uniquement} si l'on choisit la bonne moitié : c'est exactement ce que l'inversion des deux appels récursifs de l'original viole."),
    ],
    algorithmes=[dict(titre="Recherche dichotomique : conditions d'application",
        texte="La liste doit être {\\bf triée} (ordre croissant ici) et les éléments {\\bf comparables}. Sur une liste non triée l'algorithme s'exécute sans erreur mais peut répondre $-1$ pour une valeur présente : aucune exception ne signale la violation de la précondition.")],
    validation_resultats=[dict(titre="Test exhaustif",
        texte="Tester {\\bf toutes} les positions présentes, des valeurs absentes avant, entre et après les éléments, et la liste vide. Un seul exemple (\\texttt{x = 10}) ne détecte pas tous les défauts : l'original échoue sur cet exemple mais d'autres bugs de bornes passeraient inaperçus.")],
    liens_autres_disciplines=[
        dict(discipline="Calcul scientifique",
             texte="Même principe que la méthode de la bissection pour trouver le zéro d'une fonction continue (théorème des valeurs intermédiaires)."),
        dict(discipline="Génie logiciel",
             texte="\\texttt{git bisect} localise le commit qui a introduit un bug par dichotomie sur l'historique."),
    ],
    exercices_approfondissement=[dict(
        niveau="licence",
        titre="Bissection sur les réels : nombre d'itérations",
        enonce="Soit $f$ continue sur $[a,b]$ avec $f(a)f(b)<0$. On coupe l'intervalle en deux et on garde la moitié où $f$ change de signe. (1) Montrer qu'après $k$ itérations la longueur de l'intervalle vaut $(b-a)/2^k$. (2) Combien d'itérations pour localiser le zéro à $10^{-12}$ près sur $[0,1]$ ? (3) Pourquoi ne peut-on pas descendre sous $\\sim 10^{-16}$ en double précision ?",
        correction="""(1) Chaque itération divise la longueur par 2 : récurrence immédiate. (2) On veut $2^{-k}\\le 10^{-12}$, soit $k\\ge 12\\log_2 10\\approx 39{,}86$ : {\\bf 40 itérations} ($2^{40}\\approx 1{,}1\\times10^{12}$). (3) Les flottants double précision ont un espacement relatif de $\\varepsilon\\approx 2{,}2\\times10^{-16}$ ; quand $b-a$ devient de l'ordre de l'espacement des flottants autour de la racine, le milieu calculé est égal à l'une des bornes : l'intervalle ne peut plus se réduire. La convergence est {\\bf linéaire} (un bit par itération), donc lente comparée à Newton, mais sans condition de dérivabilité et garantie."""
    )],
)

# ---------------------------------------------------------------- TD01 / EX03
E["bloc1_td01_ex03"] = dict(
    accroche_point_cours_essentiel=[dict(
        duree_introduction="3 min",
        titre="Les grosses valeurs « remontent » comme des bulles",
        question_d_accroche="Après la première passe sur la liste, quel élément est certain d'être à sa place définitive ? Et après la deuxième passe ?",
        texte="{\\bf Après la passe $i$, les $i$ plus grands éléments sont à leur place définitive, en fin de liste.} Cet invariant justifie à la fois la correction de l'algorithme et la réduction de la borne de la boucle interne.")],
    outils_mathematiques=[dict(titre="Nombre de comparaisons",
        texte="""Sans arrêt anticipé, la passe $i$ ($i=0,\\dots,n-2$) fait $n-1-i$ comparaisons : $\\sum_{i=0}^{n-2}(n-1-i)=\\dfrac{n(n-1)}{2}=\\Theta(n^2)$, {\\bf quelle que soit la liste}. Pour $n=10$ : 45 comparaisons, vérifié aussi bien sur une liste triée que sur une liste inversée.""")],
    algorithmes=[dict(titre="Propriétés du tri à bulles",
        texte="Tri {\\bf en place} (mémoire $O(1)$, mais la liste d'entrée est modifiée), {\\bf stable} avec la comparaison stricte \\texttt{>}, complexité $O(n^2)$. Le tri natif \\texttt{sorted} (Timsort) est en $O(n\\log n)$ dans le pire cas : on n'utilise le tri à bulles que pour {\\bf comprendre} l'algorithme.")],
    validation_resultats=[dict(titre="Tests par comparaison avec une référence",
        texte="Comparer à \\texttt{sorted} sur de nombreuses listes aléatoires (longueurs de 0 à 15, valeurs négatives et doublons compris) est plus fiable qu'un seul exemple : \\texttt{assert bubble\\_sort(l.copy()) == sorted(l)}. Penser à \\texttt{.copy()} : le tri modifie son argument.")],
    liens_autres_disciplines=[dict(discipline="Traitement du signal",
        texte="Le filtre médian (suppression du bruit impulsionnel) trie localement une fenêtre de $k$ échantillons : le coût du tri intervient directement dans le coût du filtre.")],
    exercices_approfondissement=[dict(
        niveau="licence",
        titre="Arrêt anticipé et nombre de comparaisons",
        enonce="Ajouter à \\texttt{bubble\\_sort} un indicateur \\texttt{swapped} : si une passe complète n'échange rien, la liste est triée et on s'arrête. (1) Combien de comparaisons sur une liste déjà triée de taille $n$ ? (2) Et sur une liste triée en ordre inverse ? (3) Cette amélioration change-t-elle la complexité dans le pire cas ?",
        correction="""(1) Une seule passe de $n-1$ comparaisons sans échange, puis arrêt : $n-1$ comparaisons (pour $n=10$ : 9, mesuré). (2) Chaque passe échange au moins un couple, aucun arrêt anticipé : $n(n-1)/2$ comparaisons (45 pour $n=10$, mesuré). (3) Non : le pire cas reste $\\Theta(n^2)$ ; seul le {\\bf meilleur cas} passe de $\\Theta(n^2)$ à $\\Theta(n)$."""
    )],
)

# ---------------------------------------------------------------- TD01 / EX04
E["bloc1_td01_ex04"] = dict(
    accroche_point_cours_essentiel=[dict(
        duree_introduction="5 min",
        titre="Un signal à 850 Hz qui disparaît",
        question_d_accroche="On échantillonne une sinusoïde de 850 Hz avec un vecteur temps de 101 points entre 0 et 50 s. Que voit-on ? Pourquoi un programme qui s'exécute sans erreur peut-il afficher un résultat sans aucun sens physique ?",
        texte="{\\bf Échantillonner, c'est ne regarder le signal qu'aux instants $t_k=kT_e$.} Ici $T_e=0{,}5$ s soit $f_e=2$ Hz $\\ll 2\\times 850$ Hz : le critère de Shannon est massivement violé. Comme $850$ est multiple de $f_e$, toutes les valeurs échantillonnées valent $\\sin(850\\pi k)=0$ : le signal « disparaît ».")],
    outils_mathematiques=[
        dict(titre="Critère de Shannon–Nyquist et repliement",
             texte="Un signal de fréquence maximale $f_{\\max}$ est reconstructible si $f_e>2f_{\\max}$ (inégalité {\\bf stricte}). Sinon, une fréquence $f$ apparaît à la fréquence repliée $f_{\\rm app}=|f-n f_e|$ où $n$ est l'entier le plus proche de $f/f_e$ : $\\sin(2\\pi f t_k)=\\sin(2\\pi(f-nf_e)t_k)$ car $e^{2\\pi i n f_e t_k}=e^{2\\pi i nk}=1$."),
        dict(titre="Erreur de phase due à $3{,}14$ au lieu de $\\pi$",
             texte="$\\dfrac{\\pi-3{,}14}{\\pi}\\approx5{,}1\\times10^{-4}$. Cette erreur relative est multipliée par la phase $2\\pi f t$ : pour $t=50$ s et $f=850$ Hz, la phase vaut $\\sim 2{,}7\\times10^5$ rad et l'erreur de phase $\\sim 1{,}4\\times10^2$ rad. Une constante approchée n'est donc pas anodine dès que les phases sont grandes."),
    ],
    outils_informatiques=[dict(titre="\\texttt{np.linspace} : pas et points",
        texte="\\texttt{np.linspace(a, b, N)} renvoie $N$ points, bornes {\\bf incluses}, donc $N-1$ intervalles de largeur $T_e=(b-a)/(N-1)$. Toujours calculer $T_e$ puis $f_e=1/T_e$ avant de choisir $N$, plutôt que d'ajuster $N$ à l'œil.")],
    validation_resultats=[dict(titre="Trois contrôles avant d'interpréter un graphe",
        texte="(i) $f_e>2f$ ? (ii) nombre de points par période $f_e/f\\ge 10$ pour un tracé lisible ; (iii) l'amplitude lue sur le graphe correspond-elle à celle du modèle ($20$ ici) ? Un signal plat alors qu'on attend $\\pm20$ est le symptôme du repliement.")],
    interpretation_physique=[dict(titre="Ce que « 850 Hz » signifie",
        texte="850 Hz est la fréquence de la porteuse ou de la note ; l'échantillonnage correct impose une horloge d'acquisition au moins deux fois plus rapide. En instrumentation, un filtre anti-repliement analogique est placé {\\bf avant} le convertisseur, car le repliement est irréversible après échantillonnage.")],
    liens_autres_disciplines=[
        dict(discipline="Optique et imagerie",
             texte="Le même phénomène sur un capteur : une mire plus fine que deux pixels produit des franges de moiré fausses."),
        dict(discipline="Audio et acquisition",
             texte="Les cartes son échantillonnent à 44,1 kHz parce que l'oreille s'arrête vers 20 kHz."),
    ],
    exercices_approfondissement=[dict(
        niveau="licence",
        titre="Repliement : 1300 Hz échantillonné à 2000 Hz",
        enonce="Une sinusoïde de 1300 Hz est échantillonnée à $f_e=2000$ Hz. (1) À quelle fréquence apparaît-elle ? (2) Le signal replié est-il en phase avec une sinusoïde de cette fréquence ? (3) Vérifier numériquement.",
        correction="""(1) $f/f_e=0{,}65$, l'entier le plus proche est $n=1$ : $f_{\\rm app}=|1300-2000|=700$ Hz. (2) $\\sin(2\\pi\\cdot1300\\,k/2000)=\\sin(2\\pi\\,(0{,}65)k)=\\sin(2\\pi(-0{,}35)k)=-\\sin(2\\pi\\cdot 700\\,k/2000)$ : le signal replié est celui d'une sinusoïde de 700 Hz {\\bf de signe opposé} (phase $\\pi$). (3) On trouve $\\max_k|s_{1300}[k]+s_{700}[k]|\\approx3\\times10^{-14}$ : l'identité est vérifiée à la précision machine."""
    )],
)

# ---------------------------------------------------------------- TD01 / EX05
E["bloc1_td01_ex05"] = dict(
    accroche_point_cours_essentiel=[dict(
        duree_introduction="4 min",
        titre="La droite ajustée dit-elle la vérité ?",
        question_d_accroche="On mesure 20 points $y=2{,}5x-4{,}2$ perturbés par un bruit d'écart-type $\\sigma$. Si on refait l'expérience, la pente ajustée sera-t-elle la même ? De combien fluctue-t-elle ?",
        texte="{\\bf Un ajustement est lui-même une grandeur aléatoire.} Avec des abscisses exactes et un bruit centré indépendant d'écart-type $\\sigma$, la pente estimée est non biaisée et son écart-type vaut $\\sigma/\\sqrt{S_{xx}}$ : pour ce jeu de points, $S_{xx}\\approx184{,}2$, donc $\\sigma_a\\approx0{,}0737\\,\\sigma$.")],
    outils_mathematiques=[dict(titre="Moindres carrés ordinaires",
        texte="""On minimise $S(a,b)=\\sum_i (y_i-ax_i-b)^2$. Annuler les dérivées partielles donne les équations normales, de solution
$$a=\\frac{S_{xy}}{S_{xx}},\\qquad b=\\bar y-a\\bar x,\\qquad S_{xx}=\\sum_i(x_i-\\bar x)^2,\\quad S_{xy}=\\sum_i(x_i-\\bar x)(y_i-\\bar y).$$
Sous les hypothèses (bruit centré, indépendant, de variance $\\sigma^2$, abscisses exactes) : $\\mathrm{Var}(a)=\\sigma^2/S_{xx}$ et $\\mathrm{Var}(b)=\\sigma^2\\big(\\tfrac1n+\\tfrac{\\bar x^2}{S_{xx}}\\big)$.""")],
    outils_informatiques=[dict(titre="Pièges de copie et de bruit",
        texte="\\texttt{y += noise} modifie le tableau {\\bf en place} : si \\texttt{y} est défini hors de la fonction, chaque appel y accumule du bruit. Préférer \\texttt{y\\_noisy = y + noise}. Le tirage \\texttt{np.random.seed(0)} fixe la reproductibilité mais, tiré séquentiellement, le bruit n'est pas le même en {\\bf forme} d'un niveau à l'autre : pour comparer des niveaux, tirer un seul vecteur gaussien standard et le multiplier par $\\sigma$.")],
    validation_resultats=[dict(titre="Contrôles de l'ajustement",
        texte="(i) Les formules fermées donnent les mêmes $a,b$ que \\texttt{LinearRegression} et \\texttt{np.polyfit} (à $10^{-12}$ près) ; (ii) l'écart-type des résidus est proche de $\\sigma$ (au facteur $\\sqrt{(n-2)/n}$ près) ; (iii) \\texttt{np.array\\_equal(y, y\\_avant)} après l'appel : les données ne sont pas modifiées.")],
    interpretation_physique=[dict(titre="Lecture de la pente et de l'ordonnée",
        texte="La pente $a=2{,}5$ est la sensibilité du système (unité de $y$ par unité de $x$), l'ordonnée $b=-4{,}2$ le décalage (offset). L'ordonnée est {\\bf moins bien connue} que la pente quand $\\bar x\\ne0$ : $\\sigma_b>\\sigma_a$ car l'extrapolation vers $x=0$ amplifie l'incertitude ; ici $\\sigma_b\\approx0{,}431\\,\\sigma$ et $\\sigma_a\\approx0{,}0737\\,\\sigma$ (voir approfondissement).")],
    liens_autres_disciplines=[
        dict(discipline="Métrologie et physique expérimentale",
             texte="Étalonnage d'un capteur : la pente est la sensibilité, l'ordonnée l'offset ; l'incertitude de la droite d'étalonnage se propage sur toute mesure ultérieure."),
        dict(discipline="Statistiques",
             texte="Le théorème de Gauss–Markov garantit que les moindres carrés sont le meilleur estimateur linéaire non biaisé sous ces hypothèses."),
    ],
    exercices_approfondissement=[dict(
        niveau="master",
        titre="Vérification Monte-Carlo de $\\sigma_a=\\sigma/\\sqrt{S_{xx}}$",
        enonce="Pour $x=\\texttt{linspace}(0,10,20)$ et $y=2{,}5x-4{,}2+\\mathcal N(0,\\sigma^2)$, (1) calculer $S_{xx}$ ; (2) donner $\\sigma_a$ et $\\sigma_b$ théoriques pour $\\sigma=2$ ; (3) simuler $20\\,000$ tirages avec \\texttt{np.polyfit} et comparer les écarts-types ; (4) la pente est-elle biaisée ?",
        correction="""(1) $S_{xx}=184{,}21$, donc $\\sqrt{S_{xx}}=13{,}572$. (2) $\\sigma_a=2/13{,}572=0{,}1474$ ; $\\sigma_b=2\\sqrt{1/20+5^2/184{,}21}=0{,}862$ (car $\\bar x=5$). (3) Sur $20\\,000$ tirages, on mesure $\\mathrm{std}(a)=0{,}1476$ et $\\mathrm{std}(b)=0{,}8623$ : accord à moins de $0{,}2\\,\\%$. Sur les six niveaux de bruit de l'exercice, l'écart relatif ne dépasse jamais $1\\,\\%$. (4) $\\langle a\\rangle=2{,}5014$ pour $\\sigma=2$ ($2{,}4998$ à $2{,}5014$ selon $\\sigma$) : compatible avec $2{,}5$ à l'erreur statistique ($\\sigma_a/\\sqrt{20000}\\approx0{,}001$) ; l'estimateur est non biaisé. {\\bf Remarque} : $\\sigma_a\\propto\\sigma$ : doubler le bruit double l'incertitude sur la pente ; comme $S_{xx}\\propto n$, diviser $\\sigma_a$ par 2 à $\\sigma$ fixé exige environ 4 fois plus de points."""
    )],
)

# ---------------------------------------------------------------- TD01 / EX06
E["bloc1_td01_ex06"] = dict(
    accroche_point_cours_essentiel=[dict(
        duree_introduction="3 min",
        titre="La fonction est juste, le résultat est faux",
        question_d_accroche="Le programme affiche 10 au lieu de 15. Où chercher en premier : dans la fonction ou dans l'appel ?",
        texte="{\\bf Remonter de l'effet vers la cause.} Un point d'arrêt à l'appel montre que l'argument vaut \\texttt{[1, 2, 3, 4]} : la fonction a bien calculé la somme de ce qu'on lui a donné. Le bug est {\\bf en amont}, dans l'expression \\texttt{sample\\_list[:-1]}.")],
    outils_mathematiques=[dict(titre="Découpage (slicing) et intervalles demi-ouverts",
        texte="\\texttt{l[a:b]} est l'intervalle $[a,b[$ ; \\texttt{l[:-1]} retire le {\\bf dernier} élément (longueur $n-1$). Somme attendue : $1+2+3+4+5=15$ ; sans le dernier élément : $10$.")],
    validation_resultats=[dict(titre="Tests de garde-fou",
        texte="Comparer à la fonction native : \\texttt{assert sum\\_list\\_elements(l) == sum(l)}, plus les cas limites : liste vide ($0$) et liste à un élément. Un test avec une liste dont la somme est connue aurait détecté l'écart immédiatement.")],
    liens_autres_disciplines=[dict(discipline="Métrologie",
        texte="Avant de suspecter l'instrument, on vérifie la chaîne d'entrée (câblage, calibre). De même, avant de suspecter la fonction, on vérifie ce qu'on lui transmet.")],
    exercices_approfondissement=[dict(
        niveau="cpge",
        titre="Somme flottante : l'ordre et la compensation",
        enonce="(1) Calculer $\\sum_{k=1}^{10}0{,}1$ par une boucle \\texttt{total += 0.1}. Obtient-on exactement $1$ ? (2) Comparer à \\texttt{math.fsum}. (3) Pourquoi \\texttt{sum([0.1]*10)} peut-il donner un résultat différent de la boucle ?",
        correction="""(1) La boucle donne $0{,}9999999999999999$ : $0{,}1$ n'est pas représentable exactement en binaire (c'est $0{,}1000000000000000055\\ldots$) et les erreurs d'arrondi s'accumulent. (2) \\texttt{math.fsum([0.1]*10)} renvoie $1{,}0$ : il calcule la somme exacte des flottants puis arrondit une seule fois. (3) Depuis Python 3.12, la fonction native \\texttt{sum} utilise une sommation compensée sur les flottants et renvoie aussi $1{,}0$ (ce que nous avons vérifié) : le résultat de \\texttt{sum} dépend donc de la {\\bf version} de Python. Conclusion : ne jamais comparer des flottants avec \\texttt{==} ; utiliser \\texttt{math.isclose} ou \\texttt{np.allclose}."""
    )],
)
