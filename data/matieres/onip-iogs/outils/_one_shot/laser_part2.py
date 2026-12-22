# -*- coding: utf-8 -*-
"""Contenu YAML du Bloc Laser, partie 2 (TD03 série et M2, TD04 analyse critique et approfondissements)."""
from am_part1 import META

EX = {}

# ============================================================== TD03 / EX01
EX["bloclaser_td03_ex01_serie_images_et_rayons"] = dict(
    id="bloclaser_td03_ex01", intitule="Traiter les 15 images : rayons $w_x(z)$ et $w_y(z)$",
    td="bloclaser_td03", facultatif=False, seance=3, cours_rattache=["onip.images_numpy", "onip.moindres_carres"],
    metadonnees=META("60 min", 3),
    enonce_intro="""On répète le traitement d'une image (barycentre, deux coupes, ajustement gaussien) pour les 15 images, avec {\\bf une seule boucle \\texttt{for}}, et on range $w_x$ et $w_y$ dans des tableaux.""",
    prerequis=[dict(titre="TD01 et TD02", texte="Barycentre, coupes, \\texttt{curve\\_fit} avec $p_0$ raisonné.")],
    objectifs_pedagogiques_etudiants=[
        dict(titre="Structurer un traitement répété", texte="Isoler les opérations par image dans une fonction ou un bloc de boucle et stocker les résultats dans des tableaux préalloués."),
        dict(titre="Contrôler une série", texte="Repérer un ajustement raté ou une image aberrante en traçant les résultats avant de les exploiter."),
    ],
    objectifs_pedagogiques_enseignants=[dict(titre="Ce que montrent les données", texte="Le faisceau se déplace sur le capteur ($x_{\\rm bary}$ de $201$ à $380$ px, $y_{\\rm bary}$ de $240$ à $273$ px) : il faut {\\bf recalculer} le barycentre de chaque image et non réutiliser celui de \\texttt{Profil1}. Le fichier \\texttt{Profil5.tif} a un barycentre ($327{,}9$) très différent de ses voisins ($258{,}9$ et $264{,}1$) car le faisceau y est réellement décentré : ce n'est pas un défaut de calcul (centre robuste à $325{,}8$).")],
    point_cours=[
        dict(titre="Une boucle, un tableau", texte="On préalloue \\texttt{wx = np.zeros(15)} ; à chaque image : lire, calculer le barycentre, extraire deux coupes, ajuster, ranger \\texttt{wx[k]}, \\texttt{wy[k]}. Les $15$ barycentres, $30$ ajustements : le temps est dominé par la lecture et par la double boucle du barycentre si on la garde ; avec \\texttt{meshgrid} la série s'exécute en quelques secondes."),
    ],
    accroche_point_cours_essentiel=[dict(duree_introduction="3 min", titre="Automatiser sans se tromper",
        question_d_accroche="Vous répétez 15 fois le traitement de \\texttt{Profil1}. Quelle partie du traitement ne doit surtout pas être « recopiée » depuis la première image ?",
        texte="{\\bf Tout ce qui dépend de l'image : le barycentre, la valeur de départ $p_0$, la taille du faisceau.} Seules les constantes (taille du pixel, fonction \\texttt{gauss}) sont communes.")],
    outils_informatiques=[dict(titre="Squelette de la boucle", texte="""\\begin{verbatim}
wx, wy = np.zeros(15), np.zeros(15)
for k, nom in enumerate(noms):          # l'unique boucle for
    image = read_image(nom)             # float64
    x_bary, y_bary = barycentre(image)  # recalcule pour CHAQUE image
    ix, iy = int(round(x_bary)), int(round(y_bary))
    for profil, w in ((image[iy, :], wx), (image[:, ix], wy)):
        popt, _ = curve_fit(gauss, u, profil,
                            p0=initial_guess_gauss(u, profil))
        w[k] = abs(popt[3])
\\end{verbatim}
La boucle interne parcourt seulement les deux profils : la consigne « une seule boucle » porte sur le parcours des images ; on peut aussi dérouler les deux ajustements explicitement.""")],
    validation_resultats=[dict(titre="Contrôle de la série", texte="Valeurs mesurées ($\\mu$m, $w_x$ puis $w_y$) : $z=-51$ : $328{,}5$ et $334{,}9$ ; $z=0$ : $84{,}1$ et $84{,}5$ (minimum) ; $z=106$ : $775{,}0$ et $794{,}4$. Les erreurs statistiques de $w$ croissent de $0{,}07$ à $3{,}3\\ \\mu$m avec $w$. Le minimum de $w$ est atteint en $z=0$ dans l'échantillon mais la dissymétrie ($w(-10)=104{,}7$ contre $w(+10)=128{,}4$ en $x$) montre que le vrai col est situé à $z<0$.")],
    interpretation_physique=[dict(titre="Divergence", texte="De $z=44$ à $106$ mm, $w_x$ passe de $309$ à $775\\ \\mu$m : pente $(775-309)/(106-44)\\approx7{,}5$ mrad : on est dans le régime de champ lointain où $w\\approx\\theta\\,|z-z_0|$.")],
    liens_autres_disciplines=[dict(discipline="Métrologie", texte="Tracer les résultats d'une série (w en fonction de z) avant tout ajustement est un contrôle élémentaire : un point aberrant se voit immédiatement.")],
    remarques_pedagogiques_ecueils_classiques=[
        dict(titre="Réutiliser le barycentre de Profil1", texte="Le faisceau se déplace de $\\sim180$ px sur la série : la coupe tombe alors hors du faisceau et $w$ est faux."),
        dict(titre="Écraser les résultats", texte="Écrire \\texttt{wx = popt[3]} dans la boucle écrase le tableau : on garde seulement la dernière valeur.")],
    remarques_pedagogiques_conseils_animation=[dict(titre="Tracer avant d'ajuster", texte="Demander le graphe $w_x(z)$ et $w_y(z)$ avant le calcul de $M^2$ et laisser les étudiants commenter sa forme (parabole/hyperbole) et son asymétrie.")],
    bilan=[dict(titre="À retenir", texte="Tout ce qui dépend de l'image se recalcule dans la boucle ; on stocke les résultats dans des tableaux préalloués ; on trace la série avant d'ajuster.")],
    questions=[
        dict(id="E1", enonce="Répéter le traitement pour les 15 images avec une seule boucle \\texttt{for}.",
             coup_de_pouce="Que doit-on recalculer pour chaque image ? Quel est l'ordre : lire, barycentre, coupes, ajustement ?",
             correction="Voir le squelette ci-dessus ; $30$ ajustements convergent avec $p_0$ raisonné.",
             solution=[dict(titre="Remarque", texte="Le fichier \\texttt{data.csv} ne référence que \\texttt{Profil1} à \\texttt{Profil15} ; \\texttt{Profil16.tif} et \\texttt{Profil5ini.tif} sont présents dans le dossier mais hors série. \\texttt{Profil5ini.tif} sert à l'analyse critique (TD04).")]),
        dict(id="E2", enonce="Récupérer $w_x$ et $w_y$ dans des tableaux et les tracer en fonction de $z$.",
             coup_de_pouce="Préallouer deux tableaux de 15 éléments. Convertir $z$ en mètres si les rayons sont en mètres.",
             correction="Tableau des rayons : voir validation ; courbes en forme d'hyperbole, minimum près de $z=0$.",
             solution=[dict(titre="Lecture du graphe", texte="La courbe $w(z)$ est une demi-hyperbole : $w^2=w_0^2+\\theta^2(z-z_0)^2$. L'asymétrie ($w$ à $z=-10$ plus petit qu'à $+10$) est visible à l'œil : première indication que le col n'est pas exactement en $z=0$.")]),
    ],
)

# ============================================================== TD03 / EX02
EX["bloclaser_td03_ex02_rayon_et_facteur_M2"] = dict(
    id="bloclaser_td03_ex02", intitule="La fonction rayon $w(z)$ et le facteur $M^2$ par moindres carrés",
    td="bloclaser_td03", facultatif=False, seance=3, cours_rattache=["onip.faisceaux_gaussiens", "onip.moindres_carres"],
    metadonnees=META("100 min", 4),
    enonce_intro="""On ajuste $w(z)=w_0\\sqrt{1+\\big(zM^2\\lambda/(\\pi w_0^2)\\big)^2}$ sur les mesures de $w_x$ et $w_y$ avec $\\lambda=1{,}3\\ \\mu$m, pour déterminer $w_0$ et $M^2$ dans chaque direction. On s'intéresse aussi à la fiabilité du résultat : corrélation des paramètres, position du col, pondération.""",
    prerequis=[dict(titre="Exercices précédents", texte="Série de rayons, \\texttt{curve\\_fit}."), dict(titre="Optique ondulatoire", texte="Faisceau gaussien, longueur de Rayleigh.")],
    objectifs_pedagogiques_etudiants=[
        dict(titre="Écrire et tester le modèle", texte="Définir \\texttt{rayon(z, w0, M2)} avec exactement deux paramètres ajustables."),
        dict(titre="Interpréter $M^2$", texte="Relier $M^2$, la divergence $\\theta=M^2\\lambda/(\\pi w_0)$ et la longueur de Rayleigh."),
        dict(titre="Juger la qualité d'un ajustement", texte="Lire résidus, corrélations et incertitudes ; identifier un défaut de modèle."),
    ],
    objectifs_pedagogiques_enseignants=[dict(titre="Le résultat n'est pas unique", texte="Le sujet ne fournit pas de valeur de référence. Résultats {\\bf calculés ici} (voir validation) : $M^2\\approx1{,}25$--$1{,}29$ si le col est supposé en $z=0$ ; $1{,}33$--$1{,}40$ avec le col libre ; $1{,}39\\pm0{,}05$ ($x$) et $1{,}41\\pm0{,}05$ ($y$) en col libre pondéré. Accepter toute valeur justifiée entre $1{,}2$ et $1{,}5$ ; ce qui compte est l'{\\bf incertitude annoncée} et la discussion de ses limites. L'énoncé suppose implicitement que le col est en $z=0$ ; \\texttt{data.csv} dit seulement que $z$ est « par rapport au plan du waist ».")],
    point_cours=[
        dict(titre="Faisceau gaussien idéal", texte="$w(z)=w_0\\sqrt{1+(z/z_R)^2}$ avec $z_R=\\pi w_0^2/\\lambda$ (longueur de Rayleigh) ; en champ lointain, $w\\to\\theta z$ avec $\\theta=\\lambda/(\\pi w_0)$. {\\bf Admis ici} (le calcul part de l'équation de Helmholtz paraxiale dont $\\psi\\propto\\exp(-r^2/w^2)$ est solution)."),
        dict(titre="Facteur $M^2$", texte="Un faisceau réel se propage comme un faisceau gaussien de mêmes $w_0$ et $z_0$ mais de divergence multipliée par $M^2$ : $\\theta=M^2\\lambda/(\\pi w_0)$, $z_R=\\pi w_0^2/(M^2\\lambda)$. On a toujours $M^2\\ge1$ ; $M^2=1$ pour un mode gaussien pur. Le produit $w_0\\theta=M^2\\lambda/\\pi$ est le « paramètre de qualité » (produit taille-divergence)."),
        dict(titre="Hyperbole ou parabole", texte="$w^2(z)=w_0^2+\\theta^2(z-z_0)^2$ : $w^2$ est un {\\bf polynôme du second degré} en $z$. Les trois coefficients $(c_0,c_1,c_2)$ de $w^2=c_0+c_1z+c_2z^2$ donnent $z_0=-c_1/(2c_2)$, $w_0^2=c_0-c_1^2/(4c_2)$, $\\theta^2=c_2$ et $M^2=\\pi w_0\\theta/\\lambda$."),
    ],
    accroche_point_cours_essentiel=[dict(duree_introduction="5 min", titre="Un laser « parfait » diverge-t-il ?",
        question_d_accroche="Un faisceau laser de $0{,}5$ mm de diamètre au départ semble parfaitement parallèle. Que devient sa taille après $100$ mm ? Après $10$ m ?",
        texte="{\\bf La diffraction impose une divergence minimale $\\theta=\\lambda/(\\pi w_0)$.} Pour $w_0=80\\ \\mu$m et $\\lambda=1{,}3\\ \\mu$m : $5{,}2$ mrad, soit $\\sim520\\ \\mu$m de plus de rayon par $100$ mm ; $M^2$ mesure de combien le faisceau réel diverge davantage.")],
    outils_mathematiques=[
        dict(titre="Corrélation des paramètres", texte="Pour $|z|\\gg z_R$, $w\\approx\\theta|z|=M^2\\lambda|z|/(\\pi w_0)$ : seule la combinaison $M^2/w_0$ est déterminée par le champ lointain ; $w_0$ et $M^2$ ne sont séparés que par les points proches du col. Avec peu de points près du col, $w_0$ et $M^2$ sont {\\bf quasi parfaitement corrélés} : coefficient de corrélation mesuré $0{,}997$, incertitudes $\\pm14\\ \\mu$m sur $w_0$ et $\\pm0{,}23$ sur $M^2$ alors que $\\theta=7{,}05\\pm0{,}11$ mrad est connu à $1{,}6\\,\\%$."),
        dict(titre="Propagation de l'incertitude", texte="Pour $\\theta=M^2\\lambda/(\\pi w_0)$ : $\\big(\\sigma_\\theta/\\theta\\big)^2=(\\sigma_M/M)^2+(\\sigma_{w_0}/w_0)^2-2\\,\\mathrm{cov}(w_0,M)/(w_0M)$. La covariance {\\bf positive} annule presque les deux premiers termes : il faut la prendre en compte (\\texttt{pcov}), sinon on surestime $\\sigma_\\theta$ de plus d'un ordre de grandeur."),
        dict(titre="Pondération", texte="Si l'erreur relative sur $w$ est à peu près constante, $\\sigma(w^2)=2w\\,\\sigma_w\\propto w^2$ : en moindres carrés linéaires sur $w^2$, chaque équation doit être divisée par $w_i^2$ (poids $1/w^4$). Sans pondération, les grandes valeurs de $z$ dominent."),
    ],
    outils_informatiques=[dict(titre="Deux paramètres, pas trois", texte="""\\begin{verbatim}
def rayon(z, w0, M2):                       # lambda est une constante du module
    return w0 * np.sqrt(1 + (z * M2 * LAMBDA / (np.pi * w0**2))**2)
popt, pcov = curve_fit(rayon, z, w, p0=[w.min(), 1.0])
\\end{verbatim}
{\\bf Piège} : écrire \\texttt{def rayon(z, w0, M2, lam)} avec une valeur par défaut pour \\texttt{lam} fait que \\texttt{curve\\_fit} sans \\texttt{p0} compte {\\bf trois} paramètres (il inspecte la signature) et ajuste aussi $\\lambda$, strictement redondant avec $M^2$ ($M^2\\lambda$ est le seul produit qui apparaît) : le résultat est dégénéré. Toujours passer $p_0$ ou garder $\\lambda$ hors de la signature.""")],
    algorithmes=[dict(titre="Ajustement non linéaire et forme close", texte="Trois façons de déterminer $(w_0,M^2)$ : (i) \\texttt{curve\\_fit} sur $w(z)$ ; (ii) \\texttt{curve\\_fit} avec le col $z_0$ libre ; (iii) régression {\\bf linéaire} de $w^2$ sur $(1,z,z^2)$, sans valeur de départ ni itération. Les résultats de (ii) et (iii) pondérés concordent à moins de $1\\,\\%$ sur $M^2$ ($1{,}390$ contre $1{,}381$ en $x$ ; $1{,}410$ contre $1{,}397$ en $y$).")],
    difficultes_numeriques=[dict(titre="Linéarisation non pondérée", texte="La régression sur $w^2$ sans pondération donne $w_0^2=-9{,}2\\times10^{-10}$ m$^2<0$ (impossible) pour l'axe $x$ : les points à grand $z$ ($w^2\\sim6\\times10^{-7}$) écrasent le col ($w_0^2\\sim7\\times10^{-9}$), rapport $\\sim100$. Pondérer par $1/w^2$ corrige le défaut.")],
    validation_resultats=[dict(titre="Résultats mesurés", texte="\\begin{tabular}{lcc}Méthode & axe $x$ & axe $y$\\\\ \\hline col en $z=0$ (énoncé) : $w_0$ ($\\mu$m) & $73{,}3\\pm13{,}7$ & $72{,}7\\pm19{,}3$\\\\ \\quad $M^2$ & $1{,}248\\pm0{,}228$ & $1{,}292\\pm0{,}334$\\\\ \\quad résidu rms ($\\mu$m) & $19{,}9$ & $27{,}5$\\\\ col libre : $M^2$ & $1{,}328\\pm0{,}146$ & $1{,}401\\pm0{,}099$\\\\ \\quad $z_0$ (mm) & $-2{,}79\\pm0{,}72$ & $-4{,}67\\pm0{,}48$\\\\ col libre pondéré : $w_0$ ($\\mu$m) & $85{,}4\\pm2{,}9$ & $82{,}9\\pm2{,}9$\\\\ \\quad $M^2$ & $1{,}390\\pm0{,}045$ & $1{,}410\\pm0{,}047$\\\\ \\quad $z_0$ (mm) & $-2{,}76\\pm0{,}47$ & $-4{,}81\\pm0{,}45$\\\\ \\end{tabular} Test sur données synthétiques ($w_0=80\\ \\mu$m, $M^2=1{,}30$, bruit $1\\,\\%$) : retrouvés $80{,}9\\ \\mu$m et $1{,}31$. Le $\\chi^2$ réduit du modèle pondéré à $1\\,\\%$ vaut $19{,}9$ : la dispersion réelle est $\\approx4{,}5\\,\\%$ de $w$, ce qui justifie la mise à l'échelle des incertitudes.")],
    interpretation_physique=[dict(titre="Lecture physique", texte="$M^2\\approx1{,}4$ : le faisceau diverge environ $40\\,\\%$ plus qu'un faisceau gaussien de même col ; la divergence mesurée est $\\theta\\approx7$ mrad ; la longueur de Rayleigh vaut $z_R=\\pi w_0^2/(M^2\\lambda)\\approx10$ mm. {\\bf Les cols de $x$ et de $y$ ne sont pas au même $z$} ($-2{,}76\\pm0{,}47$ et $-4{,}81\\pm0{,}45$ mm : écart de $2{,}05$ mm, soit environ $3\\sigma$) : indice d'un léger astigmatisme, à confirmer par une mesure dédiée.")],
    liens_autres_disciplines=[dict(discipline="Lasers et optique", texte="$M^2$ est le paramètre de qualité de faisceau normalisé (ISO 11146) ; un laser à fibre ou diode fortement multimode a $M^2\\gg1$."),
        dict(discipline="Statistiques", texte="Le $\\chi^2$ réduit proche de 1 valide à la fois le modèle et les erreurs annoncées ; $\\chi^2_{\\rm red}\\gg1$ indique des erreurs sous-estimées ou un défaut de modèle.")],
    remarques_pedagogiques_ecueils_classiques=[
        dict(titre="Annoncer $M^2=1{,}25$ sans incertitude", texte="Avec $\\pm0{,}23$ et une corrélation de $0{,}997$, la valeur est compatible avec $1{,}0$ à $1{,}1\\sigma$ : on ne peut pas affirmer que le faisceau n'est pas parfait."),
        dict(titre="Oublier de convertir z", texte="$z$ en mm dans le calcul de $zM^2\\lambda/(\\pi w_0^2)$ avec $\\lambda$ et $w_0$ en mètres : erreur d'un facteur 1000 sur $M^2$."),
        dict(titre="Se contenter de $\\sigma_{\\rm stat}$", texte="Les erreurs statistiques de $w$ (0,07 à 3,3 $\\mu$m) sont très inférieures à la dispersion réelle ($\\sim4{,}5\\,\\%$, soit $4$ à $35\\ \\mu$m) : un ajustement pondéré par ces seules erreurs sous-estime fortement l'incertitude.")],
    remarques_pedagogiques_conseils_animation=[dict(titre="Question-test", texte="« Si je vous dis $M^2=1{,}25\\pm0{,}23$, le faisceau est-il gaussien ? » Réponse attendue : on ne peut pas trancher avec ces données ; il faut des points près du col ou une position de col libre.")],
    bilan=[dict(titre="À retenir", texte="$M^2$ se déduit de $w(z)$ par moindres carrés ; $w_0$ et $M^2$ sont très corrélés si peu de points sont près du col ; la position du col doit être un paramètre libre ; toute valeur de $M^2$ s'accompagne d'une incertitude et d'une discussion du modèle.")],
    exercices_approfondissement=[
        dict(niveau="master", titre="Régression quadratique pondérée en forme close",
             enonce="On pose $W_i=w_i^2$ et on ajuste $W=c_0+c_1z+c_2z^2$ par moindres carrés pondérés (lignes divisées par $W_i$). (1) Exprimer $z_0$, $w_0$, $\\theta$ et $M^2$. (2) Pourquoi la régression est-elle linéaire en $c$ ? (3) Appliquer aux deux axes et comparer à \\texttt{curve\\_fit}.",
             correction="""(1) $w^2=w_0^2+\\theta^2(z-z_0)^2=(w_0^2+\\theta^2z_0^2)-2\\theta^2z_0\\,z+\\theta^2z^2$, donc $c_2=\\theta^2$, $c_1=-2\\theta^2z_0$, $c_0=w_0^2+\\theta^2z_0^2$ ; $z_0=-c_1/(2c_2)$, $w_0^2=c_0-c_1^2/(4c_2)$, $M^2=\\pi w_0\\theta/\\lambda$. (2) $W$ est une combinaison linéaire des fonctions de base $1,z,z^2$ : les équations normales $J^{\\!\\top}J\\,c=J^{\\!\\top}W$ donnent $c$ en une résolution de système $3\\times3$, sans valeur de départ ni itération. (3) Axe $x$ : $w_0=85{,}1\\ \\mu$m, $M^2=1{,}381$, $z_0=-2{,}74$ mm, $\\theta=6{,}72$ mrad. Axe $y$ : $82{,}2\\ \\mu$m, $1{,}397$, $-4{,}78$ mm, $7{,}03$ mrad. \\texttt{curve\\_fit} pondéré : $1{,}390$, $1{,}410$ : écart $\\le0{,}9\\,\\%$. {\\bf Précaution} : cette concordance suppose le même modèle d'erreur ($\\sigma_w\\propto w$) ; le résultat de la régression sur $w^2$ sans pondération est faux (voir difficultés numériques)."""),
        dict(niveau="master", titre="Pourquoi $w_0$ et $M^2$ sont presque indissociables",
             enonce="Montrer que si toutes les mesures sont telles que $|z-z_0|\\gg z_R$, $w_0$ et $M^2$ ne peuvent pas être déterminés séparément. Quantifier avec les données : $\\theta=7{,}05\\pm0{,}11$ mrad en $x$ (col en 0), $w_0=73\\pm14\\ \\mu$m, $M^2=1{,}25\\pm0{,}23$.",
             correction="""Pour $|z|\\gg z_R$ : $w\\approx\\theta|z|$ ne dépend que de $\\theta=M^2\\lambda/(\\pi w_0)$ ; toute paire $(w_0,M^2)$ avec le même rapport $M^2/w_0$ donne la même courbe : une direction de $\\chi^2$ presque plate dans l'espace $(w_0,M^2)$, d'où une corrélation de $0{,}997$. Seules les mesures proches du col ($|z|\\lesssim z_R\\approx10$ mm : 3 points sur 15, à $z=-10$, $0$ et $+10$ mm) lèvent partiellement la dégénérescence. L'incertitude propagée sur $\\theta$ avec la covariance vaut $0{,}11$ mrad ($1{,}6\\,\\%$) alors que celles de $w_0$ ($19\\,\\%$) et de $M^2$ ($18\\,\\%$) sont de l'ordre de $20\\,\\%$ : l'information est dans le {\\bf produit} $M^2/w_0$, pas dans chacun. Remède expérimental : ajouter des points à $|z|\\lesssim z_R$ ou mesurer directement $w_0$ avec un système d'imagerie."""),
    ],
    questions=[
        dict(id="E3", enonce="Écrire la fonction \\texttt{rayon(z, w0, M2)} et la tracer pour plusieurs valeurs de $M^2$.",
             coup_de_pouce="Que vaut $w$ en $z=0$ ? et pour $z\\to\\infty$ ? Quelle est l'influence de $M^2$ sur la pente asymptotique ?",
             correction="$w(0)=w_0$ ; pente asymptotique $\\theta=M^2\\lambda/(\\pi w_0)$ ; $M^2=1$ donne le minimum de divergence.",
             solution=[dict(titre="Tests", texte="Pour $w_0=80\\ \\mu$m et $M^2=1{,}3$ : $z_R=\\pi w_0^2/(M^2\\lambda)=11{,}9$ mm et $w(z_R)=\\sqrt2\\,w_0=113{,}1\\ \\mu$m. À $z=106$ mm : $w=0{,}717$ mm. Vérification de $w(z_R)=\\sqrt2w_0$ par \\texttt{assert} (écart $<10^{-12}$).")]),
        dict(id="E4", enonce="Déterminer $w_0$ et $M^2$ dans les deux directions avec \\texttt{curve\\_fit} ($\\lambda=1{,}3\\ \\mu$m). Valider le résultat.",
             coup_de_pouce="Quels $p_0$ pour $w_0$ et $M^2$ ? $w_0\\approx\\min(w)$, $M^2\\approx1$. Que vaut le résidu ? Les points s'alignent-ils sur la courbe ?",
             correction="Col fixé en $z=0$ : $M^2=1{,}25\\pm0{,}23$ ($x$) et $1{,}29\\pm0{,}33$ ($y$) ; avec col libre pondéré : $1{,}39\\pm0{,}05$ et $1{,}41\\pm0{,}05$.",
             solution=[dict(titre="Discussion", texte="Le modèle de l'énoncé (col en $z=0$) laisse un résidu rms de $19{,}9$ ($x$) et $27{,}5\\ \\mu$m ($y$), très supérieur aux erreurs statistiques : le modèle est {\\bf incomplet}. Avec le col libre, le résidu tombe à $13{,}1$ et $8{,}7\\ \\mu$m et $M^2$ augmente de $\\sim0{,}1$. Réponse recommandée aux étudiants : annoncer les deux, avec leurs incertitudes, et indiquer que le résultat dépend de la position du col.")]),
    ],
)

# ============================================================== TD04 / EX01
EX["bloclaser_td04_ex01_analyse_critique_fond_et_ellipse"] = dict(
    id="bloclaser_td04_ex01", intitule="Analyse critique : fond non nul et faisceau elliptique incliné",
    td="bloclaser_td04", facultatif=False, seance=4, cours_rattache=["onip.images_numpy", "onip.faisceaux_gaussiens"],
    metadonnees=META("80 min", 4),
    enonce_intro="""Deux questions d'analyse critique : (1) que se passe-t-il quand le fond des images n'est pas nul ? (2) que se passe-t-il quand le faisceau est elliptique avec des axes différents de $x$ et $y$ ? On les traite sur des cas {\\bf mesurés} et sur un cas synthétique de paramètres connus.""",
    prerequis=[dict(titre="TD01 à TD03", texte="Barycentre, coupes, ajustement."), dict(titre="Algèbre linéaire", texte="Matrice de covariance, valeurs propres.")],
    objectifs_pedagogiques_etudiants=[
        dict(titre="Prévoir avant de mesurer", texte="Établir l'effet d'un fond sur le barycentre et sur l'ajustement, puis le vérifier."),
        dict(titre="Comprendre un biais d'orientation", texte="Calculer la largeur d'une coupe d'une ellipse inclinée et la comparer aux axes principaux."),
    ],
    objectifs_pedagogiques_enseignants=[dict(titre="Cas réel à exploiter", texte="\\texttt{Profil5ini.tif} et \\texttt{Profil5.tif} montrent le même faisceau avec des fonds différents (fond $\\approx1{,}4$ partout pour l'original). Le barycentre passe de $278{,}2$ (biaisé) à $327{,}9$, alors que le centre robuste (zone $\\ge50\\,\\%$ du maximum) vaut $325{,}8$ pour les deux. Conséquence sur la mesure : avec la colonne du barycentre biaisé ($x=278$), l'ajustement vertical donne $w_y=617{,}7\\ \\mu$m au lieu de $128{,}5\\ \\mu$m ({\\bf facteur 4,8}). À la différence de $w_y$, $w_x$ reste stable ($136{,}8$ contre $137{,}3\\ \\mu$m) grâce au paramètre $A$.")],
    point_cours=[
        dict(titre="Fond et moyennes", texte="Un fond $c$ ajoute $c$ à chaque pixel : le barycentre est tiré vers le centre de l'image avec un poids $cN/(S+cN)$. Un ajustement avec un paramètre de fond $A$ n'est pas affecté ($A$ absorbe $c$)."),
        dict(titre="Ellipse inclinée", texte="Pour $I\\propto\\exp\\!\\big(-2(x'^2/a^2+y'^2/b^2)\\big)$ avec $(x',y')$ tournés de $\\theta$ par rapport à $(x,y)$, la coupe par le centre le long de $x$ est une gaussienne de rayon $w_x=\\big(\\cos^2\\theta/a^2+\\sin^2\\theta/b^2\\big)^{-1/2}$, ni $a$ ni $b$ ; de même pour $y$ en échangeant $\\cos$ et $\\sin$."),
    ],
    accroche_point_cours_essentiel=[dict(duree_introduction="4 min", titre="Mesurer correctement ou mesurer vite ?",
        question_d_accroche="Une caméra renvoie $1{,}4$ niveau de bruit de fond sur tout le capteur. Sur un faisceau de crête $170$, est-ce négligeable ?",
        texte="{\\bf Pas pour le barycentre.} Un fond de $5$ niveaux sur un faisceau de crête $171$ déplace le barycentre de $8$ px ; de $20$ niveaux, de $13{,}7$ px : le défaut croît avec la surface du capteur, pas avec l'intensité du faisceau.")],
    outils_mathematiques=[
        dict(titre="Largeur d'une coupe d'ellipse", texte="Dans le repère tourné, $2(x'^2/a^2+y'^2/b^2)$ avec $x'=x\\cos\\theta+y\\sin\\theta$, $y'=-x\\sin\\theta+y\\cos\\theta$. Sur la droite $y=0$ : $x'=x\\cos\\theta$, $y'=-x\\sin\\theta$ et l'exposant vaut $-2x^2(\\cos^2\\theta/a^2+\\sin^2\\theta/b^2)$ ; d'où $w_x^{-2}=\\cos^2\\theta/a^2+\\sin^2\\theta/b^2$. Vérifié numériquement : $a=60$ px, $b=90$ px, $\\theta=30^\\circ$ : $w_x=64{,}66$ px et $w_y=78{,}56$ px (ajustement et formule identiques à $10^{-2}$ px)."),
        dict(titre="Tenseur de covariance", texte="La matrice $\\Sigma=\\begin{pmatrix}\\sigma_{xx}&\\sigma_{xy}\\\\\\sigma_{xy}&\\sigma_{yy}\\end{pmatrix}$ des moments centrés d'ordre 2 est symétrique réelle : ses valeurs propres $\\sigma_{\\pm}^2$ sont les variances le long des axes principaux, dont l'angle vérifie $\\tan2\\theta=2\\sigma_{xy}/(\\sigma_{xx}-\\sigma_{yy})$."),
    ],
    validation_resultats=[dict(titre="Mesures", texte="(i) Fond constant sur \\texttt{Profil1} : offset $0$, $5$, $20$ $\\to$ barycentre $(240{,}89;\\,265{,}06)$, $(244{,}81;\\,257{,}97)$, $(247{,}52;\\,253{,}08)$ ; modèle $x'=(Sx+cN\\,249{,}5)/(S+cN)$ : $244{,}81$ et $247{,}52$ (accord à $0{,}01$ px) ; $w_x$ ajusté inchangé ($328{,}54\\ \\mu$m), $A=0{,}95\\to5{,}95\\to20{,}95$. (ii) Ellipse synthétique $a=60$, $b=90$, $\\theta=30^\\circ$ : largeurs de coupes $64{,}66$ et $78{,}56$ px, rayons principaux retrouvés $90{,}00$ et $60{,}00$ px par les moments, angle $-60{,}0^\\circ$ (axe long à $120^\\circ$ modulo $180^\\circ$).")],
    interpretation_physique=[dict(titre="Ce qu'il faut répondre", texte="(1) Un fond non nul {\\bf décale le barycentre vers le centre de l'image} ; si les coupes sont prises à ce faux barycentre, elles peuvent traverser le faisceau loin de son sommet et fausser $w$ (jusqu'à $\\times4{,}8$ ici). Remèdes : soustraire le fond (moyenne d'une zone sans faisceau), ou localiser le centre par le maximum de l'image lissée, ou ajuster la position de la coupe. (2) Les coupes selon $x$ et $y$ ne donnent ni le grand axe ni le petit axe ; l'ellipticité est {\\bf sous-estimée} et $w_x$, $w_y$ mélangent les deux axes. Remède : calculer les moments d'ordre 2 et diagonaliser (D4$\\sigma$) ou ajuster une gaussienne 2D inclinée.")],
    liens_autres_disciplines=[dict(discipline="Métrologie", texte="Le biais de fond est un exemple d'erreur systématique : il ne diminue pas avec le nombre de mesures."),
        dict(discipline="Algèbre linéaire", texte="Les axes d'une ellipse sont les vecteurs propres de la matrice de covariance.")],
    remarques_pedagogiques_ecueils_classiques=[
        dict(titre="Croire que $A$ règle tout", texte="Le paramètre $A$ protège l'ajustement du fond mais pas le choix de la coupe, qui dépend du barycentre."),
        dict(titre="Confondre largeur de coupe et rayon principal", texte="Pour $\\theta=30^\\circ$, $a=60$ et $b=90$ px, la coupe en $x$ donne $64{,}7$ px, la coupe en $y$ $78{,}6$ px : l'ellipticité apparente est $0{,}82$ au lieu de $0{,}67$.")],
    remarques_pedagogiques_conseils_animation=[dict(titre="Produire l'ellipse eux-mêmes", texte="Faire générer une ellipse inclinée avec \\texttt{meshgrid}, tracer les coupes et vérifier la formule ; l'étudiant comprend ainsi le biais avant de le chercher dans les données.")],
    bilan=[dict(titre="À retenir", texte="Un fond décale le barycentre ; l'ajustement avec $A$ y est insensible mais pas le choix de la coupe ; une ellipse inclinée fausse les rayons $w_x$ et $w_y$ ; la matrice de covariance et ses vecteurs propres donnent les axes.")],
    exercices_approfondissement=[dict(niveau="licence", titre="Prévoir l'ellipticité apparente",
        enonce="Une ellipse de rayons $a=60$ et $b=90$ px est inclinée de $\\theta=30^\\circ$. (1) Calculer $w_x$ et $w_y$ des coupes par le centre. (2) Quelle est l'ellipticité apparente $w_x/w_y$ ? (3) Pour quel angle $w_x=w_y$ ?",
        correction="""(1) $w_x=(\\cos^230^\\circ/60^2+\\sin^230^\\circ/90^2)^{-1/2}=(0{,}75/3600+0{,}25/8100)^{-1/2}=(2{,}0833\\times10^{-4}+3{,}0864\\times10^{-5})^{-1/2}=64{,}66$ px ; $w_y=(\\sin^230^\\circ/60^2+\\cos^230^\\circ/90^2)^{-1/2}=(6{,}944\\times10^{-5}+9{,}259\\times10^{-5})^{-1/2}=78{,}56$ px. (2) $64{,}66/78{,}56=0{,}823$ pour une ellipticité réelle $a/b=0{,}667$ : sous-estimation de l'écart à la symétrie circulaire. (3) $w_x=w_y\\iff\\cos^2\\theta/a^2+\\sin^2\\theta/b^2=\\sin^2\\theta/a^2+\\cos^2\\theta/b^2\\iff(\\cos^2\\theta-\\sin^2\\theta)(1/a^2-1/b^2)=0\\iff\\theta=45^\\circ$ : à $45^\\circ$ les coupes en $x$ et $y$ sont identiques et le faisceau paraît circulaire alors qu'il ne l'est pas."""),],
    questions=[
        dict(id="C1", enonce="Que pourrait-il se passer lorsque le fond des images n'est globalement pas égal à zéro ?",
             coup_de_pouce="Ajouter un fond constant à \\texttt{Profil1}. Que devient le barycentre ? l'ajustement ? Comparer \\texttt{Profil5ini.tif} et \\texttt{Profil5.tif}.",
             correction="Le barycentre est tiré vers le centre de l'image ; $A$ absorbe le fond dans l'ajustement mais la coupe peut être mal placée.",
             solution=[dict(titre="Résultat chiffré", texte="Fond $5$ : barycentre déplacé de $8{,}1$ px ; fond $20$ : de $13{,}7$ px ; $w_x$ ajusté inchangé. Sur \\texttt{Profil5ini} : barycentre $(278{,}2;\\,259{,}6)$ contre centre robuste $(325{,}8;\\,258{,}8)$, soit $47{,}6$ px d'écart ; coupe verticale à $x=278$ : $w_y=617{,}7\\ \\mu$m ; à $x=326$ : $128{,}5\\ \\mu$m. Ces mesures sont reproductibles avec \\texttt{laser\\_04\\_critique\\_et\\_d4sigma.py}.")]),
        dict(id="C2", enonce="Le faisceau est légèrement elliptique avec des axes non alignés sur $x$ et $y$. Quelle influence ? Comment améliorer la méthode ?",
             coup_de_pouce="Que vaut la largeur d'une coupe selon $x$ d'une ellipse inclinée ? Comment trouver les axes sans les connaître ?",
             correction="Les coupes mélangent les axes : $w_x^{-2}=\\cos^2\\theta/a^2+\\sin^2\\theta/b^2$. Améliorer : moments d'ordre 2 et diagonalisation (D4$\\sigma$) ou gaussienne 2D inclinée.",
             solution=[dict(titre="Application", texte="Sur la série, l'ellipticité mesurée par D4$\\sigma$ est de $0{,}89$ à $0{,}97$ (voir exercice suivant) ; l'effet sur $M^2$ est donc de quelques pour cent, mais il fait varier $w_x$ et $w_y$ de façon corrélée avec l'angle, qui varie fortement d'une image à l'autre ($-34{,}5^\\circ$ à $z=0$, $+75{,}8^\\circ$ à $z=10$ mm, $+68{,}8^\\circ$ à $z=44$ mm) : il est mal défini parce que l'ellipticité est proche de 1.")]),
    ],
)

# ============================================================== TD04 / EX02
EX["bloclaser_td04_ex02_methode_d4sigma"] = dict(
    id="bloclaser_td04_ex02", intitule="Pour aller plus loin : la méthode D4$\\sigma$ avec orientation de l'ellipse",
    td="bloclaser_td04", facultatif=True, seance=4, cours_rattache=["onip.faisceaux_gaussiens", "onip.images_numpy"],
    metadonnees=META("120 min", 5, False),
    enonce_intro="""On implémente la méthode D4$\\sigma$ (second moment) : le diamètre du faisceau est $D=4\\sigma$ où $\\sigma$ est l'écart-type de la distribution d'intensité. On prend en compte l'orientation de l'ellipse, on évalue les tailles le long des axes principaux et on en déduit l'ellipticité. L'exercice est facultatif.""",
    prerequis=[dict(titre="TD04 ex.1", texte="Biais d'orientation."), dict(titre="Algèbre linéaire", texte="\\texttt{np.linalg.eigh}, diagonalisation d'une matrice symétrique.")],
    objectifs_pedagogiques_etudiants=[
        dict(titre="Implémenter un estimateur par moments", texte="Calculer centroïde et matrice de covariance d'une image, en déduire axes et angle."),
        dict(titre="Mesurer la sensibilité à la fenêtre", texte="Montrer que le D4$\\sigma$ dépend du protocole de traitement (fond, fenêtre) et justifier un protocole.")],
    objectifs_pedagogiques_enseignants=[dict(titre="Résultat important et délicat", texte="Sur ces données le D4$\\sigma$ est {\\bf très sensible à la fenêtre}, à cause d'un halo large et faible. Exemple mesuré sur \\texttt{Profil7} ($z=0$, ajustement gaussien : $w=84\\ \\mu$m) : fenêtre $\\pm30$ px : $87{,}1\\ \\mu$m ; $\\pm60$ px : $123{,}0$ ; $\\pm90$ px : $167{,}1$ ; $\\pm200$ px : $252{,}3$ ; la procédure itérative « $3\\times$D4$\\sigma$ » {\\bf diverge} vers $252{,}3$. Profil radial de l'intensité moyenne (niveaux) : $87$ pour $r<18$ px, $5{,}2$ pour $18$--$36$, $0{,}61$ pour $36$--$54$, $0{,}36$ pour $54$--$90$, $0{,}10$ pour $100$--$150$, puis $0$ : un faisceau gaussien donnerait moins de $10^{-3}$ au-delà de $36$ px.")],
    point_cours=[
        dict(titre="Définition (ISO 11146)", texte="Pour une intensité $I(x,y)$ : $\\bar x=\\iint xI/\\iint I$, $\\sigma_{xx}=\\iint(x-\\bar x)^2I/\\iint I$, $\\sigma_{xy}=\\iint(x-\\bar x)(y-\\bar y)I/\\iint I$. Le D4$\\sigma$ selon les axes principaux vaut $4\\sqrt{\\lambda_\\pm}$ ($\\lambda_\\pm$ valeurs propres de $\\Sigma$). Pour un faisceau gaussien $I\\propto e^{-2r^2/w^2}$ : $\\sigma=w/2$ et D4$\\sigma=2w$."),
        dict(titre="Propriété utile", texte="La largeur de second moment $W=D4\\sigma/2$ obéit en espace libre à $W^2(z)=W_0^2+\\Theta^2(z-z_0)^2$ {\\bf pour tout faisceau}, gaussien ou non (loi de propagation des moments, Siegman), avec $M^2=\\pi W_0\\Theta/\\lambda$ : c'est la définition ISO du $M^2$. Admis ici."),
    ],
    accroche_point_cours_essentiel=[dict(duree_introduction="4 min", titre="Mesurer la taille d'un faisceau sans modèle",
        question_d_accroche="Un faisceau n'est pas gaussien. Comment définir sa taille ? Faut-il ajuster quand même une gaussienne ?",
        texte="{\\bf On peut définir la taille par la dispersion de l'intensité elle-même : l'écart-type $\\sigma$ ; D4$\\sigma$ $=4\\sigma$.} Aucun modèle n'est requis, mais la méthode pèse fortement les ailes (poids $r^2$), donc le bruit et le halo.")],
    outils_mathematiques=[dict(titre="Diagonalisation", texte="$\\Sigma\\,v_\\pm=\\lambda_\\pm v_\\pm$ ; l'angle du grand axe avec $x$ est $\\theta=\\tfrac12\\arctan2(2\\sigma_{xy},\\sigma_{xx}-\\sigma_{yy})$ ; l'ellipticité $\\epsilon=\\sqrt{\\lambda_-/\\lambda_+}\\in]0,1]$. L'angle n'est défini qu'à $180^\\circ$ près et devient instable quand $\\epsilon\\to1$.")],
    algorithmes=[dict(titre="Protocole reproductible retenu", texte="""\\begin{enumerate}[label=\\arabic*.]
\\item $w_{\\rm fit}$ = plus grand rayon gaussien ajusté (TD02) ;
\\item fenêtre carrée fixe de demi-côté $2{,}5\\,w_{\\rm fit}$ ($=5\\sigma$) centrée sur le centre robuste ;
\\item fond = moyenne des pixels d'une couronne de $15$ px juste à l'extérieur ;
\\item moments d'ordre 2 dans la fenêtre, diagonalisation ;
\\item si la fenêtre sort du capteur : mesure déclarée {\\bf non applicable}.
\\end{enumerate}""")],
    difficultes_numeriques=[dict(titre="Sensibilité au bruit et au halo", texte="Chaque pixel contribue par $I\\,r^2$ : un halo de niveau moyen $0{,}1$ sur une couronne de rayon $100$--$150$ px apporte $\\sim6\\times10^7$ à $\\iint I r^2$ contre $\\sim10^7$ pour le cœur du faisceau. Remède : fenêtre limitée et soustraction du fond local ; la procédure itérative ISO suppose un fond stable, ce qui n'est pas le cas ici.")],
    validation_resultats=[dict(titre="Validation sur ellipse synthétique et résultats", texte="Ellipse $a=60$, $b=90$ px, $\\theta=30^\\circ$ (fenêtre complète, sans fond) : $\\mathrm{D4}\\sigma/2=90{,}00$ et $60{,}00$ px (exacts), angle du grand axe $-60{,}0^\\circ$ ($\\equiv120^\\circ$), centroïde $(250{,}00;\\,250{,}00)$. Sur la série, $9$ images sur $15$ sont exploitables (fenêtre dans le capteur) : ellipticité $0{,}89$ à $0{,}97$ ; $\\mathrm{D4}\\sigma/2$ du grand axe de $434{,}9\\ \\mu$m ($z=-51$) à $91{,}9\\ \\mu$m ($z=0$) puis $339{,}5\\ \\mu$m ($z=44$). Les images de $z\\ge56$ mm ou décentrées ($z=26$) ne sont pas utilisables. $M^2$ (col libre, $9$ points) : $1{,}53\\pm0{,}30$ (grand axe), $1{,}28\\pm0{,}26$ (petit axe).")],
    interpretation_physique=[dict(titre="Ce que disent les résultats", texte="D4$\\sigma/2$ est systématiquement un peu supérieur à $w_{\\rm fit}$ (par exemple $91{,}9$ contre $84{,}1$ à $z=0$) : le second moment inclut les ailes, l'ajustement gaussien non. Les deux $M^2$ sont compatibles ($1{,}39\\pm0{,}05$ contre $1{,}53\\pm0{,}30$ et $1{,}28\\pm0{,}26$) mais l'incertitude du D4$\\sigma$ est ici cinq à six fois plus grande, faute de points ($9$ au lieu de $15$). L'angle n'est pas fiable : il varie de $-34{,}5^\\circ$ à $+75{,}8^\\circ$ pour une ellipticité de $0{,}89$--$0{,}97$ (quasi circulaire).")],
    liens_autres_disciplines=[dict(discipline="Probabilités", texte="Une image normalisée est une densité de probabilité 2D ; D4$\\sigma$ $=4\\times$ écart-type ; la matrice de covariance est la même que celle de l'analyse en composantes principales (ACP)."),
        dict(discipline="Normes", texte="ISO 11146 définit $M^2$ par les moments d'ordre 2 : c'est la méthode normative, contrairement à l'ajustement gaussien.")],
    remarques_pedagogiques_ecueils_classiques=[
        dict(titre="Intégrer sur toute l'image", texte="Donne $252\\ \\mu$m au lieu de $\\sim90\\ \\mu$m sur \\texttt{Profil7} : le halo fausse tout."),
        dict(titre="Confondre D4$\\sigma$ et $w$", texte="D4$\\sigma=2w$ pour une gaussienne : comparer le {\\bf rayon} D4$\\sigma/2$ à $w$."),
        dict(titre="Oublier de centrer", texte="Les moments centrés exigent le centroïde ; des moments non centrés mélangent position et taille.")],
    remarques_pedagogiques_conseils_animation=[dict(titre="Tracer la sensibilité", texte="Faire tracer D4$\\sigma$ en fonction de la taille de la fenêtre : le plateau (quand il existe) donne la valeur ; ici il n'existe pas et la discussion porte sur le protocole.")],
    bilan=[dict(titre="À retenir", texte="D4$\\sigma$ $=4\\sigma$ se calcule par les moments et la diagonalisation de $\\Sigma$ ; il est exact pour une ellipse synthétique ; il est très sensible aux ailes et au fond : le protocole (fenêtre, fond) fait partie du résultat.")],
    exercices_approfondissement=[dict(niveau="master", titre="D4$\\sigma$ d'une gaussienne tronquée par une fenêtre",
        enonce="Une gaussienne 1D d'écart-type $\\sigma$ est intégrée sur $[-L,L]$. Quelle est la variance tronquée ? Pour quelle valeur de $L/\\sigma$ l'erreur relative sur D4$\\sigma$ est-elle inférieure à $10^{-3}$ ?",
        correction="""$\\sigma_L^2=\\dfrac{\\int_{-L}^Lx^2e^{-x^2/2\\sigma^2}dx}{\\int_{-L}^Le^{-x^2/2\\sigma^2}dx}=\\sigma^2\\Big[1-\\dfrac{2(L/\\sigma)\\,\\varphi(L/\\sigma)}{2\\Phi(L/\\sigma)-1}\\Big]$ où $\\varphi,\\Phi$ sont la densité et la fonction de répartition de la loi normale centrée réduite. Pour $L=5\\sigma$ ($=2{,}5w$) : $\\varphi(5)=1{,}49\\times10^{-6}$, d'où un biais relatif sur $\\sigma^2$ de l'ordre de $10^{-5}$ : négligeable. Pour $L=3\\sigma$ : $2\\cdot3\\cdot\\varphi(3)=2{,}66\\times10^{-2}$, biais $\\approx2{,}7\\,\\%$ sur $\\sigma^2$, $1{,}3\\,\\%$ sur D4$\\sigma$. Il suffit donc de $L\\gtrsim4\\sigma$ ($=2w$) pour $10^{-3}$ ; le choix $2{,}5\\,w$ est prudent. Cette troncature est un biais {\\bf à la baisse} ; les ailes non gaussiennes (halo) donnent un biais à la hausse."""),],
    questions=[
        dict(id="P1", enonce="Implémenter le D4$\\sigma$ : centroïde, matrice de covariance, axes principaux, angle, ellipticité. Valider sur une ellipse synthétique.",
             coup_de_pouce="Avec \\texttt{meshgrid}, écrire $\\sum(X-\\bar x)^2I/\\sum I$, $\\sum(X-\\bar x)(Y-\\bar y)I/\\sum I$, puis \\texttt{np.linalg.eigvalsh}.",
             correction="Rayons $90{,}00$ et $60{,}00$ px retrouvés exactement, angle $-60^\\circ$ ($\\equiv120^\\circ$ mod $180^\\circ$).",
             solution=[dict(titre="Code essentiel", texte="""\\begin{verbatim}
xc = (X * I).sum() / I.sum();  yc = (Y * I).sum() / I.sum()
vxx = ((X - xc)**2 * I).sum() / I.sum()
vyy = ((Y - yc)**2 * I).sum() / I.sum()
vxy = ((X - xc) * (Y - yc) * I).sum() / I.sum()
val = np.linalg.eigvalsh([[vxx, vxy], [vxy, vyy]])
w_grand, w_petit = 2*np.sqrt(val.max()), 2*np.sqrt(val.min())
theta = 0.5 * np.arctan2(2*vxy, vxx - vyy)
\\end{verbatim}""")]),
        dict(id="P2", enonce="Appliquer le D4$\\sigma$ à la série, évaluer l'ellipticité et la sensibilité au protocole.",
             coup_de_pouce="Intégrer d'abord sur toute l'image : que constate-t-on pour \\texttt{Profil7} ? Réduire la fenêtre et tracer le résultat.",
             correction="Intégré sur toute l'image : $252{,}3\\ \\mu$m ; fenêtre fixe de $2{,}5\\,w_{\\rm fit}$ : $91{,}9\\ \\mu$m ; $w_{\\rm fit}=84{,}1\\ \\mu$m. Ellipticité $0{,}89$ à $0{,}97$.",
             solution=[dict(titre="Conclusion", texte="Le protocole fait partie du résultat : le D4$\\sigma$ « sans protocole » est faux d'un facteur $3$ ; avec le protocole fixe il est cohérent avec l'ajustement (écart de $9\\,\\%$ dû aux ailes). L'ellipticité est faible ; le faisceau est quasi circulaire. Les images de $z\\ge56$ mm sont trop grandes pour le capteur : on les exclut au lieu de les tronquer.")]),
    ],
)

# ============================================================== TD04 / EX03
EX["bloclaser_td04_ex03_modes_laguerre_gauss"] = dict(
    id="bloclaser_td04_ex03", intitule="Pour aller encore plus loin : somme de modes de Laguerre-Gauss et D4$\\sigma$",
    td="bloclaser_td04", facultatif=True, seance=4, cours_rattache=["onip.faisceaux_gaussiens", "onip.algebre_lineaire"],
    metadonnees=META("120 min", 5, False),
    enonce_intro="""En partant de l'expression des modes de Laguerre-Gauss, on calcule l'intensité d'une somme de modes avec des amplitudes et des phases relatives différentes, et on évalue le diamètre D4$\\sigma$ dans plusieurs cas. L'exercice est facultatif et théorique : tout est vérifié contre des formules analytiques.""",
    prerequis=[dict(titre="Exercice D4$\\sigma$", texte="Moments d'ordre 2."), dict(titre="Optique ondulatoire", texte="Modes d'un faisceau paraxial ; polynômes de Laguerre.")],
    objectifs_pedagogiques_etudiants=[
        dict(titre="Superposer des champs", texte="Sommer des {\\bf amplitudes complexes} avant de prendre le module au carré."),
        dict(titre="Comprendre l'effet de la phase", texte="Savoir quand la phase relative modifie le D4$\\sigma$ et quand elle ne le modifie pas."),
    ],
    objectifs_pedagogiques_enseignants=[dict(titre="Rigueur sur les modes", texte="La formule est celle du plan du waist ($z=0$) ; en $z\\ne0$ s'ajoutent une phase de Gouy $(2p+|l|+1)\\psi(z)$ et le facteur $w(z)$. La phase de Gouy dépend du mode : une superposition de modes d'ordres différents {\\bf change de forme} en se propageant. Tout le calcul ici est donc relatif à $z=0$.")],
    point_cours=[
        dict(titre="Modes de Laguerre-Gauss", texte="Dans le plan du col, $E_p^l(r,\\varphi)=C_p^l\\Big(\\dfrac{\\sqrt2r}{w}\\Big)^{|l|}L_p^{|l|}\\!\\Big(\\dfrac{2r^2}{w^2}\\Big)e^{-r^2/w^2}e^{il\\varphi}$ avec $C_p^l$ constante de normalisation ($\\iint|E|^2=1$) et $L_p^\\alpha$ les polynômes de Laguerre généralisés. Orthogonalité : $\\iint E_p^{l*}E_{p'}^{l'}dA=\\delta_{pp'}\\delta_{ll'}$."),
        dict(titre="Second moment d'un mode", texte="$\\langle r^2\\rangle=\\dfrac{w^2}{2}(2p+|l|+1)$, donc $\\mathrm{D4}\\sigma_x=\\mathrm{D4}\\sigma_y=2w\\sqrt{2p+|l|+1}$ et $M^2=2p+|l|+1$. Pour $\\mathrm{HG}_{10}\\propto x\\,e^{-r^2/w^2}$ : $\\mathrm{D4}\\sigma_x=2w\\sqrt3$, $\\mathrm{D4}\\sigma_y=2w$."),
    ],
    accroche_point_cours_essentiel=[dict(duree_introduction="4 min", titre="Un faisceau en anneau : de quelle taille ?",
        question_d_accroche="Un faisceau « donut » (LG$_0^1$) a un trou noir au centre. Est-il plus grand ou plus petit qu'un faisceau gaussien de même $w$ ?",
        texte="{\\bf Plus grand : $\\mathrm{D4}\\sigma=2w\\sqrt2=2{,}83\\,w$ contre $2w$.} L'énergie est repoussée vers l'extérieur ; $M^2=2$ pour LG$_0^{\\pm1}$.")],
    outils_mathematiques=[
        dict(titre="Superposition cohérente", texte="Pour $E=\\sum_kc_kE_k$ : $I=|E|^2=\\sum_k|c_k|^2|E_k|^2+2\\mathrm{Re}\\sum_{k<k'}c_k^*c_{k'}E_k^*E_{k'}$. Les termes d'interférence dépendent de la {\\bf phase relative}. Pour $l\\ne l'$ ils contiennent $e^{i(l'-l)\\varphi}$ : après intégration azimutale, ils ne contribuent à $\\langle r^2\\rangle$ que si $|l'-l|=0$, donc $\\langle r^2\\rangle$ {\\bf autour de l'origine} ne dépend pas de la phase. Mais ils contribuent au {\\bf centroïde} (terme en $e^{\\pm i\\varphi}$ pour $|l'-l|=1$) : le D4$\\sigma$, calculé autour du centroïde, dépend donc de la phase par $\\mathrm{D4}\\sigma_x^2=16(\\langle x^2\\rangle-\\bar x^2)$."),
        dict(titre="Cas de même $l$", texte="Pour $E=(E_0^0+e^{i\\phi}E_1^0)/\\sqrt2$, avec $\\langle E_0^0|r^2|E_1^0\\rangle=-w^2/2$ (valeur numérique $-0{,}50000\\,w^2$) : $\\langle r^2\\rangle=\\tfrac{w^2}{2}\\big(\\tfrac12+\\tfrac32\\big)+2\\cdot\\tfrac12\\cos\\phi\\cdot\\big(-\\tfrac{w^2}{2}\\big)=w^2\\big(1-\\tfrac12\\cos\\phi\\big)$. D'où $\\mathrm{D4}\\sigma=4\\sqrt{\\langle r^2\\rangle/2}$ : $\\phi=0$ : $2{,}000\\,w$ ; $\\phi=\\pi/2$ : $2{,}828\\,w$ ; $\\phi=\\pi$ : $3{,}464\\,w$. Valeurs {\\bf mesurées} identiques ; le produit scalaire $\\langle\\mathrm{LG}_0^0|r^2|\\mathrm{LG}_1^0\\rangle$ vaut $-0{,}50000$ (en $w=1$)."),
        dict(titre="Cas $l=0$ et $l'=1$", texte="Pour $E=(E_0^0+e^{i\\phi}E_0^1)/\\sqrt2$ : $\\bar x=\\cos\\phi/(2\\sqrt2)$, $\\bar y=-\\sin\\phi/(2\\sqrt2)$ (en unités de $w$), $\\langle x^2\\rangle=\\langle y^2\\rangle=3/8$, d'où $\\mathrm{D4}\\sigma_x=4\\sqrt{3/8-\\cos^2\\phi/8}$ et $\\mathrm{D4}\\sigma_y=4\\sqrt{3/8-\\sin^2\\phi/8}$. Vérifié numériquement pour $\\phi=0$, $0{,}7$, $\\pi/2$, $2{,}0$ et $\\pi$ (écart $<10^{-4}$)."),
    ],
    algorithmes=[dict(titre="Polynômes de Laguerre par récurrence", texte="$L_0^\\alpha=1$, $L_1^\\alpha(t)=1+\\alpha-t$, $(k+1)L_{k+1}^\\alpha=(2k+1+\\alpha-t)L_k^\\alpha-(k+\\alpha)L_{k-1}^\\alpha$. Implémentation écrite à la main puis comparée à \\texttt{scipy.special.eval\\_genlaguerre} ($n\\le4$, $\\alpha\\le2$) : accord à $10^{-10}$.")],
    difficultes_numeriques=[dict(titre="Grille et normalisation", texte="La grille ($801\\times801$ points sur $\\pm8w$) doit couvrir les ailes ($e^{-2\\cdot64}$ à $8w$) et résoudre les oscillations ; l'écart au résultat analytique est $<10^{-5}$ en relatif pour les modes testés. La normalisation se fait numériquement : $\\sum|E|^2\\,\\Delta A=1$.")],
    validation_resultats=[dict(titre="Mesures (w = 1)", texte="Modes purs, D4$\\sigma_x=$ D4$\\sigma_y$ : LG$_0^0$ $2{,}00000$ ; LG$_0^{\\pm1}$ $2{,}82843$ ; LG$_0^{2}$ $3{,}46410$ ; LG$_1^0$ $3{,}46410$ ; LG$_1^1$ $4{,}00000$ ; LG$_2^0$ $4{,}47214$ : tous égaux à $2\\sqrt{2p+|l|+1}$. $(\\mathrm{LG}_0^1+\\mathrm{LG}_0^{-1})/\\sqrt2$ : $3{,}4641$ et $2{,}0000$ ($=2\\sqrt3$ et $2$). LG$_0^0$ + LG$_0^1e^{i\\phi}$ : D4$\\sigma$ $(2{,}000;\\,2{,}449)$ pour $\\phi=0$, $(2{,}449;\\,2{,}000)$ pour $\\phi=\\pi/2$ et $(2{,}000;\\,2{,}449)$ pour $\\phi=\\pi$ ; le centroïde est décalé de $0{,}354\\,w$ selon l'axe correspondant ; l'axe de plus grand D4$\\sigma$ tourne avec $\\phi$. LG$_0^0$ + LG$_1^0e^{i\\phi}$ : $2{,}000$, $2{,}828$, $3{,}464$ pour $\\phi=0,\\pi/2,\\pi$ (formule ci-dessus).")],
    interpretation_physique=[dict(titre="Ce que montre le calcul", texte="Le $M^2$ d'une superposition n'est pas la moyenne des $M^2$ des modes : il dépend de la phase relative quand les modes ont le même $l$. En pratique, un laser multimode dont les phases relatives fluctuent présente un $M^2$ moyen (moyenne incohérente) ; un faisceau cohérent à phases fixes peut avoir un D4$\\sigma$ très différent : le D4$\\sigma$ mesure une distribution, pas un « nombre de modes ».")],
    liens_autres_disciplines=[dict(discipline="Optique quantique", texte="Les modes LG portent un moment cinétique orbital $l\\hbar$ par photon."),
        dict(discipline="Algèbre linéaire", texte="Les modes LG forment une base orthonormée de l'espace des champs paraxiaux ; la décomposition d'un faisceau sur cette base est un produit scalaire (projection).")],
    remarques_pedagogiques_ecueils_classiques=[
        dict(titre="Sommer les intensités au lieu des amplitudes", texte="$|E_1|^2+|E_2|^2$ supprime les interférences : le résultat ne dépend plus de la phase. Il faut sommer les champs {\\bf complexes} puis prendre $|E|^2$."),
        dict(titre="Oublier la normalisation", texte="Sans $C_p^l$, les poids relatifs ne correspondent pas aux amplitudes affichées."),
        dict(titre="Croire que D4$\\sigma$ mesure $M^2$ seul", texte="Il faut le D4$\\sigma$ à plusieurs $z$ pour obtenir $M^2$ (loi de propagation des moments).")],
    remarques_pedagogiques_conseils_animation=[dict(titre="Exercice de recherche guidée", texte="Demander une prédiction analytique avant chaque simulation ; les trois cas ($l=l'$, $l\\ne l'$, mode unique) donnent des comportements distincts à l'œil.")],
    bilan=[dict(titre="À retenir", texte="On somme les amplitudes complexes ; les moments d'ordre 2 d'un mode LG valent $(2p+|l|+1)w^2/2$ ; la phase relative modifie le D4$\\sigma$ pour des modes de même $l$ (et le centroïde dans les autres cas) ; toute simulation se valide contre un cas analytique.")],
    exercices_approfondissement=[dict(niveau="master", titre="Second moment d'un mode LG : démonstration partielle",
        enonce="Montrer que $\\langle r^2\\rangle=\\dfrac{w^2}2(2p+|l|+1)$ pour $p=0$ et $l$ quelconque.",
        correction="""Pour $p=0$, $|E|^2\\propto(2r^2/w^2)^{|l|}e^{-2r^2/w^2}$. Avec $u=2r^2/w^2$, $r\\,dr=\\dfrac{w^2}{4}du$, $\\langle r^2\\rangle=\\dfrac{w^2}{2}\\,\\dfrac{\\int_0^\\infty u^{|l|+1}e^{-u}du}{\\int_0^\\infty u^{|l|}e^{-u}du}=\\dfrac{w^2}{2}\\,\\dfrac{\\Gamma(|l|+2)}{\\Gamma(|l|+1)}=\\dfrac{w^2}{2}(|l|+1)$ : c'est la formule pour $p=0$. Pour $p\\ge1$ la formule $2p+|l|+1$ s'établit avec les relations de récurrence des polynômes de Laguerre ; nous l'avons {\\bf vérifiée numériquement} pour $(p,l)\\in\\{(1,0),(1,1),(2,0)\\}$ à $10^{-5}$ près, sans la démontrer ici."""),],
    questions=[
        dict(id="PP1", enonce="Écrire un code qui calcule l'intensité d'une somme de modes LG avec amplitudes et phases relatives. Valider chaque brique.",
             coup_de_pouce="Implémenter la récurrence de Laguerre, comparer à \\texttt{scipy}. Normaliser numériquement. Sommer les champs complexes.",
             correction="Récurrence validée ; modes purs : $\\mathrm{D4}\\sigma=2w\\sqrt{2p+|l|+1}$ à $10^{-5}$.",
             solution=[dict(titre="Script", texte="Voir \\texttt{laser\\_05\\_modes\\_laguerre\\_gauss.py} : fonctions \\texttt{laguerre}, \\texttt{lg\\_mode}, \\texttt{d4sigma\\_xy}, avec assertions sur les formules analytiques.")]),
        dict(id="PP2", enonce="Évaluer le D4$\\sigma$ dans plusieurs cas de superposition et interpréter.",
             coup_de_pouce="Prédire avant de calculer : le cas $l\\ne l'$ dépend-il de la phase ? le cas $l=l'$ ?",
             correction="Voir tableau de validation : les trois comportements sont retrouvés et comparés aux prévisions analytiques.",
             solution=[dict(titre="Interprétation", texte="LG$_0^0$ + LG$_0^1$ : le moment d'ordre 2 autour de l'origine est indépendant de $\\phi$, mais le centroïde se déplace de $0{,}354\\,w$ dans une direction qui tourne avec $\\phi$ ; le D4$\\sigma$ centré varie de $2{,}000$ à $2{,}449$ selon l'axe (formule $4\\sqrt{3/8-\\cos^2\\phi/8}$). LG$_0^0$ + LG$_1^0$ : D4$\\sigma$ varie de $2{,}000$ à $3{,}464$ avec la phase (interférence directe sur $\\langle r^2\\rangle$).")]),
    ],
)
