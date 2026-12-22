# -*- coding: utf-8 -*-
"""Enrichissement du Bloc 1, partie 2 : TD02 (séance 2) et TD03 (séance 3)."""

E = {}

# ---------------------------------------------------------------- TD02 / EX01
E["bloc1_td02_ex01"] = dict(
    accroche_point_cours_essentiel=[dict(
        duree_introduction="3 min",
        titre="Un oscilloscope est d'abord une liste de temps régulière",
        question_d_accroche="Pour afficher 101 points entre 0 et 1 s, quelle est la distance entre deux instants consécutifs ? 100 ou 101 intervalles ?",
        texte="{\\bf $N$ points définissent $N-1$ intervalles} : $T_e=(t_{\\rm fin}-t_{\\rm début})/(N-1)$. Pour $N=101$ sur $1$ s : $T_e=10$ ms, $f_e=100$ Hz. L'erreur « $N$ intervalles » (décalage d'une unité) est l'erreur de clôture la plus fréquente.")],
    outils_mathematiques=[dict(titre="Suite arithmétique",
        texte="$t_k=t_0+kT_e$ pour $k=0,\\dots,N-1$ ; $t_{N-1}=t_0+(N-1)T_e$ ; les différences successives $t_{k+1}-t_k$ sont constantes (à l'arrondi flottant près).")],
    validation_resultats=[dict(titre="Contrôles d'un vecteur temps",
        texte="Vérifier : \\texttt{len(t)} $=N$ ; premier et dernier éléments ; $\\max|\\,\\mathrm{diff}(t)-T_e|\\ll T_e$ (régularité). Ne pas tester l'égalité exacte de flottants avec \\texttt{==}.")],
    liens_autres_disciplines=[dict(discipline="Instrumentation",
        texte="C'est le rôle de l'horloge d'acquisition d'un oscilloscope ou d'une carte d'acquisition : la régularité de $T_e$ conditionne la validité de toute analyse spectrale ultérieure.")],
)

# ---------------------------------------------------------------- TD02 / EX02
E["bloc1_td02_ex02"] = dict(
    accroche_point_cours_essentiel=[dict(
        duree_introduction="3 min",
        titre="Combien de temps met mon code ?",
        question_d_accroche="Si je multiplie par 10 le nombre de points, mon programme est-il 10 fois plus lent ? 100 fois ?",
        texte="{\\bf La complexité décrit comment le temps croît avec la taille $N$.} Remplir une liste par une boucle est en $O(N)$ : multiplier $N$ par 10 multiplie le temps par $\\sim10$, à bruit de mesure près.")],
    outils_mathematiques=[dict(titre="Lire une loi de puissance",
        texte="Si $t\\propto N^p$, alors $\\log t=p\\log N+\\text{cste}$ : en échelle log-log, les mesures s'alignent sur une droite de pente $p$ (ici $p\\approx1$).")],
    outils_informatiques=[dict(titre="Mesurer proprement",
        texte="Utiliser \\texttt{time.perf\\_counter()} (horloge monotone haute résolution) plutôt que \\texttt{time.time()}. Répéter la mesure et retenir le {\\bf minimum} (le moins perturbé par le système) ; le module \\texttt{timeit} automatise cela. Ne pas inclure les \\texttt{print} ou l'affichage dans la zone chronométrée.")],
    validation_resultats=[dict(titre="Contrôle de la loi de croissance",
        texte="Mesurer pour $N$, $10N$, $100N$ : le rapport $t(10N)/t(N)$ doit être voisin de 10 pour un algorithme linéaire. Un écart important signale du bruit de mesure (trop peu de répétitions) ou un autre comportement (mémoire, cache).")],
    liens_autres_disciplines=[dict(discipline="Calcul haute performance",
        texte="Choisir un algorithme revient à choisir un exposant $p$ ; l'optimisation du code ne modifie souvent que le préfacteur.")],
)

# ---------------------------------------------------------------- TD02 / EX03
E["bloc1_td02_ex03"] = dict(
    accroche_point_cours_essentiel=[dict(
        duree_introduction="4 min",
        titre="Pourquoi Numpy est-il (beaucoup) plus rapide qu'une boucle ?",
        question_d_accroche="Une boucle Python et \\texttt{np.linspace} produisent le même vecteur. Pourquoi l'un est-il nettement plus rapide ?",
        texte="{\\bf Vectoriser, c'est déléguer la boucle à du code compilé} opérant sur un tableau contigu de nombres de même type, au lieu d'interpréter chaque itération en Python.")],
    outils_mathematiques=[dict(titre="Flottants double précision",
        texte="Un \\texttt{float64} a $\\approx16$ chiffres décimaux significatifs ; le $\\varepsilon$ machine vaut $\\approx2{,}2\\times10^{-16}$. Deux calculs mathématiquement égaux peuvent différer de quelques $\\varepsilon$ : comparer avec \\texttt{np.allclose}.")],
    validation_resultats=[dict(titre="Équivalence liste / tableau",
        texte="\\texttt{np.allclose(np.array(liste), tableau)} doit être vrai ; vérifier aussi \\texttt{tableau.dtype} (\\texttt{float64}) et \\texttt{tableau.shape}.")],
    liens_autres_disciplines=[dict(discipline="Architecture des ordinateurs",
        texte="Les tableaux Numpy sont stockés de façon contiguë en mémoire : le processeur lit des blocs entiers (cache), ce qui explique une partie du gain.")],
    exercices_approfondissement=[dict(
        niveau="cpge",
        titre="Piège de \\texttt{np.arange} avec un pas flottant",
        enonce="(1) Que renvoie \\texttt{np.arange(1, 1.3, 0.1)} ? Combien d'éléments « devrait-on » obtenir ? (2) Expliquer. (3) Quelle fonction utiliser pour garantir le nombre de points ?",
        correction="""(1) On obtient \\texttt{[1., 1.1, 1.2, 1.3]} : {\\bf 4 éléments}, alors que la borne $1{,}3$ est {\\bf exclue} et que l'on attendrait 3 éléments. (2) \\texttt{arange} calcule le nombre d'éléments par $\\lceil(\\text{stop}-\\text{start})/\\text{pas}\\rceil$ ; en flottant, $(1{,}3-1)/0{,}1=3{,}0000000000000004$ et le plafond vaut 4. (3) \\texttt{np.linspace(start, stop, N)} fixe $N$ par un {\\bf entier} ; ou bien \\texttt{np.arange(N) * Te}. Pour des pas flottants, la documentation de Numpy recommande \\texttt{linspace}."""
    )],
)

# ---------------------------------------------------------------- TD02 / EX04
E["bloc1_td02_ex04"] = dict(
    accroche_point_cours_essentiel=[dict(
        duree_introduction="4 min",
        titre="Deux sinusoïdes, une courbe plate",
        question_d_accroche="On trace une sinusoïde de 20 ms de période avec 101 points entre 0 et 1 s. La courbe est plate. Le programme est-il faux ?",
        texte="{\\bf Non : le critère de Shannon est violé à la limite.} $f=50$ Hz et $f_e=100$ Hz : $f_e=2f$ exactement, soit 2 points par période, et $\\sin(2\\pi\\cdot50\\cdot k/100)=\\sin(\\pi k)=0$. Améliorer le tracé impose de {\\bf changer le vecteur temps} (par exemple 2001 points), pas de réécrire la même ligne.")],
    outils_mathematiques=[dict(titre="Pourquoi l'inégalité de Shannon est stricte",
        texte="Pour $f=f_e/2$ et une phase $\\varphi$ quelconque : $x_k=A\\sin(\\pi k+\\varphi)=A(-1)^k\\sin\\varphi$. L'amplitude mesurée vaut $A|\\sin\\varphi|$ : elle dépend de la phase inconnue et peut même être nulle. Exemple vérifié : $\\varphi=0{,}7$ donne $\\pm0{,}6442=A|\\sin0{,}7|$.")],
    validation_resultats=[dict(titre="Compter les points par période",
        texte="Avant de tracer : $n_{\\rm pér}=f_e/f$. Moins de $\\sim10$ points par période donne un tracé anguleux ; $\\le2$ perd l'information. Avec 2001 points sur 1 s ($T_e=0{,}5$ ms) : 100 points par période pour 50 ms, 40 pour 20 ms.")],
    liens_autres_disciplines=[dict(discipline="Électronique",
        texte="Une règle usuelle d'instrumentation est d'échantillonner à 4 à 5 fois la bande passante du signal utile, et non à 2 fois : cela rend la forme d'onde lisible et laisse de la marge au filtre anti-repliement.")],
)

# ---------------------------------------------------------------- TD02 / EX05
E["bloc1_td02_ex05"] = dict(
    accroche_point_cours_essentiel=[dict(
        duree_introduction="3 min",
        titre="Sélectionner sans boucle",
        question_d_accroche="Comment mettre à zéro tous les échantillons d'un signal en dehors d'un intervalle $[a,b]$ sans écrire de boucle ?",
        texte="{\\bf Un masque booléen est un tableau de \\texttt{True/False}} de même forme que les données : \\texttt{s[(t >= a) \\& (t <= b)]} sélectionne, \\texttt{np.where} remplace. L'opérateur \\& est prioritaire sur les comparaisons : les {\\bf parenthèses sont obligatoires}.")],
    outils_mathematiques=[dict(titre="Fonction porte et indicatrice",
        texte="$\\Pi_T(t)=\\mathbf 1_{[-T/2,T/2]}(t)$. Sa transformée de Fourier est $\\widehat{\\Pi}_T(f)=T\\,\\mathrm{sinc}(\\pi fT)$ avec $\\mathrm{sinc}(x)=\\sin x/x$ ; premier zéro en $f=1/T$.")],
    validation_resultats=[dict(titre="Aire et nombre de points",
        texte="L'aire discrète vaut (nombre de points à 1)$\\times T_e$. Avec $T_e=1$ ms et $|t|\\le T/2$ pour $T=0{,}1$ s, on compte {\\bf 101} points (bornes incluses), donc une aire de $0{,}101$ et non $0{,}100$ : l'écart est une conséquence du choix des bornes, pas une erreur de programmation. Simulation de contrôle ($f_e=1$ kHz) : $|X(0)|=0{,}101$.")],
    liens_autres_disciplines=[dict(discipline="Optique",
        texte="La porte modélise une fente ou une pupille ; sa transformée est la figure de diffraction de Fraunhofer en $\\mathrm{sinc}^2$ (en intensité).")],
)

# ---------------------------------------------------------------- TD02 / EX06
E["bloc1_td02_ex06"] = dict(
    accroche_point_cours_essentiel=[dict(
        duree_introduction="3 min",
        titre="Lignes, colonnes, axes : où est le piège ?",
        question_d_accroche="\\texttt{A.mean(axis=0)} moyenne-t-il sur les lignes ou sur les colonnes ?",
        texte="{\\bf \\texttt{axis=k} désigne l'axe qui DISPARAÎT.} Pour $A$ de forme $(3,4)$ : \\texttt{axis=0} contracte les 3 lignes et renvoie 4 valeurs (une par colonne) ; \\texttt{axis=1} renvoie 3 valeurs (une par ligne).")],
    outils_mathematiques=[
        dict(titre="Produits matriciel et terme à terme",
             texte="$(AB)_{ij}=\\sum_k A_{ik}B_{kj}$ exige $A$ de forme $(m,n)$ et $B$ de forme $(n,p)$ ; le produit de Hadamard $A*B$ (terme à terme) exige deux formes identiques. Pour $A,B$ de forme $(3,4)$ : $A*B$ est défini, $A@B$ ne l'est pas, $A@B^{\\!\\top}$ est $(3,3)$ et $A^{\\!\\top}@B$ est $(4,4)$."),
        dict(titre="Promotion de type (dtype)",
             texte="Une affectation dans un tableau d'entiers {\\bf tronque} : \\texttt{A[:,-1] = A[:,-1]/3} range $2/3$ sous la forme $0$. Convertir d'abord : \\texttt{A = A.astype(float)}."),
    ],
    validation_resultats=[dict(titre="Assertions de forme",
        texte="\\texttt{assert (A*B).shape == (3, 4)} ; \\texttt{assert (A @ B.T).shape == (3, 3)}. Vérifier \\texttt{A.dtype} après chaque opération qui divise. Remarque : $-7\\times0$ s'affiche \\texttt{-0.} en flottant (zéro négatif), sans conséquence numérique.")],
    liens_autres_disciplines=[dict(discipline="Algèbre linéaire",
        texte="Une image est une matrice, une transformation linéaire (rotation, mise à l'échelle) est un produit matriciel ; le produit $A@B$ coûte $O(mnp)$ opérations.")],
)

# ---------------------------------------------------------------- TD02 / EX07
E["bloc1_td02_ex07"] = dict(
    accroche_point_cours_essentiel=[dict(
        duree_introduction="4 min",
        titre="Une formule exacte peut donner un mauvais résultat",
        question_d_accroche="Pour $x^2+10^8x+1=0$, la formule du cours donne une petite racine fausse de 25 %. Pourquoi ?",
        texte="{\\bf La soustraction de deux nombres presque égaux détruit les chiffres significatifs} (annulation catastrophique). Quand $b^2\\gg4ac$, $-b+\\sqrt{b^2-4ac}$ soustrait deux quantités voisines.")],
    outils_mathematiques=[dict(titre="Racines et formule stable",
        texte="""Racines de $ax^2+bx+c=0$ : $x_\\pm=\\dfrac{-b\\pm\\sqrt\\Delta}{2a}$, $\\Delta=b^2-4ac$ ; si $\\Delta<0$, racines complexes conjuguées (pour $a,b,c$ réels). Relations de Viète : $x_1+x_2=-b/a$, $x_1x_2=c/a$. Formule stable : $q=-\\tfrac12\\big(b+\\mathrm{sgn}(b)\\sqrt\\Delta\\big)$, $x_1=q/a$, $x_2=c/q$ : on n'additionne que des quantités de même signe.""")],
    algorithmes=[dict(titre="Cas $a=0$, $\\Delta=0$, $\\Delta<0$",
        texte="Un programme robuste traite explicitement : $a=0$ (équation du premier degré, ou aucune solution si $b=0$), $\\Delta>0$, $\\Delta=0$ (racine double), $\\Delta<0$ (utiliser \\texttt{cmath.sqrt}, qui accepte les négatifs).")],
    validation_resultats=[dict(titre="Substitution et Viète",
        texte="Pour chaque racine calculée, évaluer $|ax^2+bx+c|$ et comparer à l'échelle des termes ; vérifier la somme et le produit. Cas test : $b=10^8$ : formule directe $-7{,}45\\times10^{-9}$ contre formule stable $-1{,}00\\times10^{-8}$, soit {\\bf 25 \\%} d'erreur relative (mesuré).")],
    liens_autres_disciplines=[dict(discipline="Physique",
        texte="Les racines complexes décrivent un oscillateur amorti : $\\Delta<0$ pour le régime pseudo-périodique de l'oscillateur harmonique amorti.")],
    exercices_approfondissement=[dict(
        niveau="licence",
        titre="Annulation catastrophique et conditionnement",
        enonce="Pour $a=1$, $b=10^8$, $c=1$ : (1) donner les racines exactes à l'ordre dominant ; (2) expliquer l'erreur de la formule directe ; (3) justifier la formule stable.",
        correction="""(1) $x_1\\approx-b/a=-10^8$ et, par Viète, $x_2=c/(ax_1)\\approx-10^{-8}$. (2) $b^2=10^{16}$ ; $\\sqrt{b^2-4}=10^8\\sqrt{1-4\\times10^{-16}}\\approx10^8-2\\times10^{-8}$ ; or l'espacement des flottants autour de $10^8$ vaut $\\approx1{,}5\\times10^{-8}$ : la différence $-b+\\sqrt\\Delta$ est de l'ordre de l'unité du dernier chiffre, donc quasi entièrement arrondie (on obtient $-7{,}45\\times10^{-9}$ au lieu de $-10^{-8}$). (3) Dans la formule stable, $q=-(b+\\sqrt\\Delta)/2\\approx-10^8$ n'additionne que des termes de même signe (pas d'annulation) et $x_2=c/q$ est une division, opération bien conditionnée."""
    )],
)

# ---------------------------------------------------------------- TD03 / EX01
E["bloc1_td03_ex01"] = dict(
    accroche_point_cours_essentiel=[dict(
        duree_introduction="5 min",
        titre="De quelle fréquence est fait ce signal ?",
        question_d_accroche="On vous donne 334 échantillons d'un signal à 3333 Hz. Comment trouver sa fréquence, et avec quelle précision ?",
        texte="{\\bf La FFT décompose le signal sur des exponentielles de fréquences $f_k=k/(NT_e)$.} La résolution est $\\Delta f=1/(NT_e)$, inverse de la durée {\\bf effectivement} échantillonnée : ici $N=334$ donne $\\Delta f=9{,}98$ Hz et non $10$ Hz.")],
    outils_mathematiques=[dict(titre="Transformée de Fourier discrète",
        texte="""$X_k=\\sum_{n=0}^{N-1}x_n\\,e^{-2\\pi i kn/N}$, $f_k=k/(NT_e)$. Pour $x$ réel : $X_{N-k}=\\overline{X_k}$ (symétrie hermitienne), donc le spectre est symétrique en module. Une sinusoïde d'amplitude $A$ de fréquence exactement sur la grille donne $|X_k|=AN/2$ aux indices $\\pm k$ : l'{\\bf amplitude de raie est proportionnelle à $N$}. Relation de Parseval : $\\sum_n|x_n|^2=\\frac1N\\sum_k|X_k|^2$.""")],
    algorithmes=[dict(titre="Cœur de l'algorithme de FFT",
        texte="La FFT (Cooley–Tukey) calcule la TFD en $O(N\\log N)$ au lieu de $O(N^2)$ en scindant la somme en indices pairs et impairs. \\texttt{np.fft.fft} l'implémente ; pour comprendre, on pourra coder la TFD en $O(N^2)$ avec une matrice $F_{kn}=e^{-2\\pi ikn/N}$ et comparer.")],
    difficultes_numeriques=[dict(titre="Fuite spectrale et fréquence hors grille",
        texte="Si $f$ n'est pas un multiple de $\\Delta f$ (ici $200/9{,}98=20{,}04$ : presque sur la grille), l'énergie se répartit sur les indices voisins et le pic est sous-estimé. Plus la fenêtre contient un nombre entier de périodes, moins la fuite est forte.")],
    validation_resultats=[dict(titre="Contrôles",
        texte="(i) Chercher le pic sur les fréquences {\\bf positives} (\\texttt{argmax} sur tout l'axe peut renvoyer $-f$) ; (ii) l'indice du pic vaut \\texttt{round(f/df)} ; (iii) après \\texttt{fftshift}, vérifier que l'axe fréquentiel est décalé de la même manière que le spectre ; (iv) comparer à une fréquence connue d'un signal synthétique.")],
    interpretation_physique=[dict(titre="Raie à $\\pm f$",
        texte="Un cosinus réel contient $e^{+i\\omega t}$ et $e^{-i\\omega t}$ : deux raies. Pour un sinus, la TF est dominée par sa partie imaginaire ; pour un cosinus centré en $t=0$, par sa partie réelle. Le spectre de module ne distingue pas ces deux signaux ; la {\\bf phase} les distingue.")],
    liens_autres_disciplines=[dict(discipline="Optique de Fourier",
        texte="Le champ lointain d'une ouverture est la TF 2D du champ dans l'ouverture : le même outil sert au traitement du signal et à l'optique ondulatoire.")],
    exercices_approfondissement=[dict(
        niveau="master",
        titre="Fuite spectrale et fenêtrage",
        enonce="Un cosinus d'amplitude 1 est échantillonné sur $N=1000$ points. On place sa fréquence à $100$, $100{,}25$ ou $100{,}5$ bins. (1) Quelle amplitude mesure-t-on sur le pic avec une fenêtre rectangulaire ? avec une fenêtre de Hann (normalisée par $\\sum w/2$) ? (2) Interpréter. (3) Que gagne-t-on, que perd-on avec Hann ?",
        correction="""(1) Valeurs mesurées de l'amplitude du pic : décalage $0$ : $1{,}000$ (rectangulaire et Hann) ; $0{,}25$ bin : $0{,}901$ (rect.) et $0{,}960$ (Hann) ; $0{,}5$ bin : $0{,}638$ (rect.) et $0{,}849$ (Hann). Les valeurs théoriques du pire cas sont $2/\\pi=0{,}637$ (rect.) et $0{,}849$ (Hann). (2) Une fréquence hors grille voit son énergie répartie entre bins voisins (``scalloping''), l'erreur d'amplitude pouvant atteindre $36\\,\\%$ en rectangulaire. (3) Hann réduit la fuite lointaine (lobes secondaires plus bas) et l'erreur d'amplitude, mais élargit le lobe principal : on perd en {\\bf résolution} fréquentielle. On ne peut pas gagner sur les deux fronts : c'est un compromis."""
    )],
)

# ---------------------------------------------------------------- TD03 / EX02
E["bloc1_td03_ex02"] = dict(
    accroche_point_cours_essentiel=[dict(
        duree_introduction="3 min",
        titre="Deux boucles ou un meshgrid ?",
        question_d_accroche="Pour évaluer $f(x,y)$ sur une grille de $N\\times M$ points, vaut-il mieux écrire une double boucle ou construire deux tableaux 2D ?",
        texte="{\\bf \\texttt{np.meshgrid(x, y)} renvoie deux tableaux de forme $(M,N)$} (avec \\texttt{indexing='xy'}) : \\texttt{X[i,j] = x[j]} et \\texttt{Y[i,j] = y[i]}. Toute fonction de $(x,y)$ s'écrit alors comme une opération {\\bf vectorisée} sur \\texttt{X} et \\texttt{Y}.")],
    outils_mathematiques=[dict(titre="Grille cartésienne et convention d'indices",
        texte="Une image $M\\times N$ est indexée \\texttt{I[ligne, colonne]} $=$ \\texttt{I[y, x]} : la {\\bf première} coordonnée est l'ordonnée. \\texttt{indexing='ij'} inverserait cette convention (\\texttt{X[i,j] = x[i]}).")],
    validation_resultats=[dict(titre="Égalité des deux méthodes",
        texte="\\texttt{np.array\\_equal(image\\_boucle, image\\_meshgrid)} ou \\texttt{np.allclose} ; vérifier \\texttt{shape == (M, N)} et non \\texttt{(N, M)}.")],
    liens_autres_disciplines=[dict(discipline="Optique",
        texte="Décrire un front d'onde ou un masque de phase sur une grille de pixels : c'est exactement la structure de données d'une simulation de propagation.")],
    exercices_approfondissement=[dict(
        niveau="licence",
        titre="Mémoire : \\texttt{meshgrid} dense ou creux",
        enonce="Pour une grille $2000\\times2000$, comparer la mémoire de \\texttt{np.meshgrid(x, y)} et de \\texttt{np.meshgrid(x, y, sparse=True)}. Les formules vectorisées fonctionnent-elles encore ?",
        correction="""Dense : deux tableaux de $4\\times10^6$ flottants de 8 octets, soit $64{,}0$ Mo. Creux : deux vecteurs de forme $(1,2000)$ et $(2000,1)$, soit $32\\,000$ octets : $2000$ fois moins. Les opérations vectorisées fonctionnent encore grâce au {\\bf broadcasting} : $X^2+Y^2$ produit un tableau $(2000,2000)$ à partir d'un vecteur ligne et d'un vecteur colonne. Seul le résultat final est dense."""
    )],
)

# ---------------------------------------------------------------- TD03 / EX03
E["bloc1_td03_ex03"] = dict(
    accroche_point_cours_essentiel=[dict(
        duree_introduction="5 min",
        titre="Une trame est une onde plane vue de dessus",
        question_d_accroche="Si l'on tourne une trame sinusoïdale d'un angle $\\theta$, que devient sa transformée de Fourier 2D ?",
        texte="{\\bf La TF 2D d'une trame sinusoïdale a deux pics symétriques} aux fréquences spatiales $\\pm(u,v)$ ; tourner la trame tourne les pics du même angle. Mesuré sur une trame $256\\times256$ avec $(u,v)=(12,5)$ cycles par image : pics en $(k_y,k_x)=(5,12)$ et $(251,244)$, c'est-à-dire $(-5,-12)$ modulo $256$.")],
    outils_mathematiques=[dict(titre="Onde plane orientée",
        texte="$I(x,y)=\\cos\\!\\big(2\\pi f(x\\cos\\theta+y\\sin\\theta)\\big)=\\cos\\!\\big(2\\pi(ux+vy)\\big)$ avec $u=f\\cos\\theta$, $v=f\\sin\\theta$, $f=\\sqrt{u^2+v^2}$. Période spatiale $1/f$ ; frange perpendiculaire à $(u,v)$. Nyquist spatial : $f<1/(2\\,\\text{pas pixel})$ sur chaque axe.")],
    algorithmes=[dict(titre="FFT 2D séparable",
        texte="\\texttt{np.fft.fft2} applique une FFT 1D sur chaque ligne puis sur chaque colonne : coût $O(NM\\log(NM))$. \\texttt{fftshift} amène la fréquence nulle au centre de l'image pour l'affichage.")],
    validation_resultats=[dict(titre="Retrouver $(u,v)$",
        texte="Repérer les deux maxima du module de \\texttt{fft2}, convertir les indices en fréquences ($k/N$ cycles par pixel) et comparer à $(u,v)$ imposés ; le pic en $(-u,-v)$ est le symétrique hermitien.")],
    liens_autres_disciplines=[dict(discipline="Optique et métrologie",
        texte="Projection de franges sinusoïdales pour la mesure de forme (profilométrie) : la phase de la trame, extraite dans l'espace de Fourier, donne le relief.")],
)

# ---------------------------------------------------------------- TD03 / EX04
E["bloc1_td03_ex04"] = dict(
    accroche_point_cours_essentiel=[dict(
        duree_introduction="2 min",
        titre="Des motifs avec une seule formule",
        question_d_accroche="Quelle formule de $(x,y)$ produit des anneaux concentriques ? Une spirale ?",
        texte="{\\bf En coordonnées polaires, $r=\\sqrt{x^2+y^2}$ et $\\theta=\\arctan2(y,x)$} suffisent : $\\cos(kr)$ donne des anneaux, $\\cos(kr+m\\theta)$ une spirale à $m$ bras.")],
    outils_mathematiques=[dict(titre="Coordonnées polaires",
        texte="Utiliser \\texttt{np.arctan2(Y, X)} (angle dans $]-\\pi,\\pi]$, gère les quadrants) plutôt que \\texttt{np.arctan(Y/X)} (division par zéro en $x=0$, quadrant perdu).")],
    liens_autres_disciplines=[dict(discipline="Optique diffractive",
        texte="La lame de Fresnel (zone plate) a une transmission $\\propto\\cos(\\pi r^2/(\\lambda f_0))$ : un motif d'anneaux dont la période diminue avec $r$ focalise la lumière comme une lentille de focale $f_0$.")],
    exercices_approfondissement=[dict(
        niveau="master",
        titre="Zone plate sinusoïdale : motif à fréquence variable",
        enonce="Tracer $t(r)=\\tfrac12\\big[1+\\cos(\\pi r^2/(\\lambda f_0))\\big]$ sur une grille $512\\times512$. (1) Quelle est la fréquence spatiale locale à la distance $r$ ? (2) À quelle condition le motif est-il bien échantillonné ? (3) Quelle conséquence en pratique sur la taille de la zone utilisable ?",
        correction="""(1) La phase est $\\phi(r)=\\pi r^2/(\\lambda f_0)$ ; la fréquence spatiale locale est $\\frac1{2\\pi}\\frac{d\\phi}{dr}=\\dfrac{r}{\\lambda f_0}$ : elle croît {\\bf linéairement} avec $r$. (2) Il faut $\\dfrac{r}{\\lambda f_0}<\\dfrac1{2\\,\\Delta}$ où $\\Delta$ est le pas pixel, c'est-à-dire $r<\\dfrac{\\lambda f_0}{2\\Delta}$. (3) Au-delà de ce rayon, le motif se replie (apparition d'anneaux parasites de type moiré) : c'est l'aliasing spatial déjà rencontré en 1D, qui limite l'ouverture numérique simulable pour une taille de pixel donnée."""
    )],
)
