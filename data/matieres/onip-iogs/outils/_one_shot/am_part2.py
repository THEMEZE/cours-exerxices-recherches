# -*- coding: utf-8 -*-
"""Contenu YAML du Bloc AM, partie 2 (TD03 démodulation, TD04 génération et multiplex)."""
from am_part1 import META

EX = {}

# ============================================================== TD03 / EX01
EX["blocam_td03_ex01_demodulation_audio"] = dict(
    id="blocam_td03_ex01", intitule="Démoduler un signal sonore (data\\_02) : produit, filtrage et problème de phase",
    td="blocam_td03", facultatif=False, seance=3, cours_rattache=["onip.modulation_amplitude", "onip.fft", "onip.filtrage"],
    metadonnees=META("100 min", 4),
    enonce_intro="""Le signal de \\texttt{data\\_02.txt} est un message sonore modulé en amplitude sur une porteuse. Le démoduler consiste à le multiplier par la porteuse puis à filtrer la partie haute du spectre. On cherche d'abord la fréquence de la porteuse, puis on réalise la démodulation, on vérifie son résultat et on fabrique un fichier WAV.""",
    prerequis=[dict(titre="Exercices précédents", texte="Décodage (TD01), spectre calibré (TD02). Produit de sinusoïdes : $\\sin a\\sin b=\\tfrac12[\\cos(a-b)-\\cos(a+b)]$."),
               dict(titre="Filtrage", texte="Notion de filtre passe-bas, de fréquence de coupure et de réponse impulsionnelle (cours de signal).")],
    objectifs_pedagogiques_etudiants=[
        dict(titre="Trouver la porteuse", texte="La repérer même quand sa raie est absente (porteuse supprimée), grâce à la symétrie du spectre."),
        dict(titre="Démoduler et valider", texte="Multiplier, filtrer, contrôler le spectre avant et après, écrire un WAV."),
        dict(titre="Comprendre l'effet de la phase", texte="Expliquer pourquoi une démodulation à phase fixe fait « s'évanouir » le message et comment y remédier."),
    ],
    objectifs_pedagogiques_enseignants=[dict(titre="Mesures à connaître avant la séance", texte="Porteuse : $6000{,}00$ Hz (symétrie) ; fréquence réelle $6000{,}033$ Hz (écart relatif $5{,}6\\times10^{-6}$) ; dérive de phase $+1{,}59$ rad sur $7{,}55$ s. Avec la méthode à phase fixe, le niveau démodulé est correct au début (rapport $1{,}00$ avec la méthode cohérente) puis {\\bf décroît régulièrement} jusqu'à $0{,}09$ dans la dernière fenêtre de $0{,}5$ s. La majorité des binômes obtiendra un son qui s'éteint progressivement : {\\bf ce n'est pas une erreur de code}. Je ne peux pas écouter le contenu du message ; l'enseignant doit l'écouter lui-même avant la séance.")],
    point_cours=[
        dict(titre="Démodulation synchrone", texte="Pour $s(t)=m(t)\\sin(\\omega_pt)$ : $s(t)\\cdot2\\sin(\\omega_pt)=m(t)[1-\\cos(2\\omega_pt)]$. Le terme en $2f_p$ est éliminé par un passe-bas de coupure $f_c$ avec $B<f_c<2f_p-B$ ($B$ = largeur du message) ; il reste $m(t)$."),
        dict(titre="Erreur de phase", texte="Si la porteuse locale est déphasée de $\\varphi$ : $s\\cdot2\\sin(\\omega_pt+\\varphi)\\to m(t)\\cos\\varphi$. Pour $\\varphi=\\pi/2$ le message disparaît. Si la fréquence est décalée de $\\Delta f$, $\\varphi(t)=\\varphi_0+2\\pi\\Delta ft$ : le niveau fluctue comme $\\cos\\varphi(t)$."),
        dict(titre="Voies I et Q", texte="En mélangeant avec $\\cos$ et avec $\\sin$ on obtient $z=I+jQ=m(t)e^{-j\\varphi(t)}$. L'enveloppe $|z|=|m|$ ne dépend pas de la phase, mais perd le {\\bf signe} de $m$."),
    ],
    accroche_point_cours_essentiel=[dict(duree_introduction="5 min", titre="Pourquoi mon son disparaît-il ?",
        question_d_accroche="Vous multipliez par $\\sin(2\\pi\\cdot6000\\,t)$ puis vous filtrez : le son est correct au début puis s'éteint peu à peu. Avez-vous fait une erreur ?",
        texte="{\\bf Non, mais votre oscillateur local n'est pas synchronisé avec l'émetteur.} L'amplitude démodulée est multipliée par $\\cos\\varphi(t)$, et $\\varphi(t)$ dérive lentement ($+1{,}59$ rad sur la durée du fichier) : le message passe du plein niveau à un niveau quasi nul.")],
    outils_mathematiques=[
        dict(titre="Produit-somme", texte="$\\sin a\\sin b=\\tfrac12[\\cos(a-b)-\\cos(a+b)]$ : le produit de deux sinusoïdes donne un terme à la différence (basse fréquence) et un terme à la somme ($2f_p$)."),
        dict(titre="Filtre passe-bas RIF à fenêtre", texte="Réponse idéale $h[n]=\\dfrac{2f_c}{f_e}\\mathrm{sinc}\\!\\Big(\\dfrac{2f_c(n-M)}{f_e}\\Big)$, tronquée à $2M+1$ points et pondérée par une fenêtre de Hann. La fréquence \\texttt{f\\_cut} est le point à $-6$ dB (gain $1/2$). Réponse {\\bf mesurée} de \\texttt{lowpass\\_fir} avec $401$ coefficients à $24$ kHz et $f_{\\rm cut}=1{,}5$ kHz : $-3$ dB à $1474$ Hz, $-6$ dB à $1500$ Hz, $-40$ dB à $1591$ Hz, $-60$ dB à $1700$ Hz, $-110$ dB à $3$ kHz."),
        dict(titre="Estimation de la phase par le carré", texte="$z^2=m^2e^{-2j\\varphi}$ : l'amplitude $m^2\\ge0$ ne change jamais de signe, donc la moyenne glissante de $z^2$ ne s'annule pas et son argument vaut $-2\\varphi(t)$. L'estimation est ambiguë à $\\pi$ près : le signe global du message est indéterminé (sans conséquence pour l'écoute)."),
    ],
    outils_informatiques=[dict(titre="Bibliothèque fournie", texte="Les fonctions \\texttt{lowpass\\_fir}, \\texttt{synchronous\\_demodulation}, \\texttt{iq\\_demodulation} et \\texttt{coherent\\_demodulation} de \\texttt{am\\_utils.py} sont écrites avec Numpy seul : \\texttt{np.convolve} pour le filtre. On peut les comparer à \\texttt{scipy.signal.butter} + \\texttt{filtfilt}, plus pratique mais moins transparent.")],
    algorithmes=[dict(titre="Démodulation cohérente avec suivi de phase", texte="""\\begin{enumerate}[label=\\arabic*.]
\\item $I=\\mathrm{LP}(2s\\cos\\omega_0t)$, $Q=\\mathrm{LP}(2s\\sin\\omega_0t)$, $z=I+jQ$ ;
\\item $\\hat\\delta(t)=-\\tfrac12\\arg\\big(\\langle z^2\\rangle_{0{,}5\\,\\mathrm s}\\big)$ (déroulé) ;
\\item $m(t)=\\mathrm{Re}\\big(z\\,e^{j\\hat\\delta(t)}\\big)$ ; la pente de $\\hat\\delta$ donne l'écart de fréquence.
\\end{enumerate}
Complexité : un filtre RIF de $M$ coefficients coûte $O(NM)$ ; la moyenne glissante est une convolution aussi.""")],
    difficultes_numeriques=[dict(titre="Coupure du filtre et bords", texte="Coupure à $1{,}5$ kHz : supérieure à la demi-bande du message ($95\\,\\%$ de l'énergie entre $4843$ et $7168$ Hz, soit $\\pm1{,}2$ kHz) et très inférieure à $2f_p=12$ kHz. Les $M=200$ premiers et derniers points (demi-longueur du filtre) sont affectés par les effets de bord du filtre (convolution avec zéros implicites) : on peut les ignorer pour l'analyse.")],
    validation_resultats=[dict(titre="Contrôles de la démodulation", texte="(i) $95\\,\\%$ de l'énergie du signal modulé entre $4843$ et $7168$ Hz ; spectre symétrique autour de $6000$ Hz (corrélation miroir $0{,}965$) ; (ii) raie en $f_p$ : $5{,}0$ contre un maximum de $111{,}8$ : porteuse supprimée ; (iii) après démodulation cohérente, le résidu en quadrature est de $2{,}9\\,\\%$ (valeur rms) : le message est essentiellement dans la voie réelle ; (iv) le spectre démodulé est concentré en dessous de $1{,}5$ kHz.")],
    interpretation_physique=[dict(titre="Désaccord d'horloges", texte="Un écart de $5{,}6\\times10^{-6}$ entre la fréquence de la porteuse ($6000{,}033$ Hz) et la fréquence nominale de $6000$ Hz est typique de deux oscillateurs à quartz indépendants ($\\sim5$ ppm). Pour \\texttt{data\\_02\\_fr} l'écart est de $-0{,}232$ Hz ($3{,}9\\times10^{-5}$) : l'enregistrement a probablement été produit avec un autre générateur. Une radio réelle verrouille son oscillateur local par une boucle à verrouillage de phase (PLL / Costas).")],
    liens_autres_disciplines=[dict(discipline="Radiocommunications", texte="Les récepteurs AM à porteuse supprimée (BLU/SSB) reconstruisent localement la porteuse : l'erreur de phase et de fréquence est le principal défaut."),
        dict(discipline="Optique", texte="Un détecteur synchrone (lock-in) mesure l'amplitude d'un signal faible en le multipliant par une référence : même principe, filtre passe-bas très étroit.")],
    remarques_pedagogiques_ecueils_classiques=[
        dict(titre="Oublier le facteur 2", texte="$s\\cdot\\sin(\\omega t)=\\tfrac12m(1-\\cos2\\omega t)$ : sans le facteur 2 le niveau est divisé par 2. Sans conséquence pour l'écoute, mais faux pour une mesure."),
        dict(titre="Croire que l'enveloppe suffit", texte="L'enveloppe $|z|$ est $|m|$ : redressement double alternance, donc distorsion (doublement apparent des fréquences du message)."),
        dict(titre="Filtre trop étroit", texte="Une coupure à $500$ Hz amputerait le message (bande occupée $\\pm1{,}2$ kHz) : le son serait étouffé.")],
    remarques_pedagogiques_conseils_animation=[dict(titre="Faire comparer", texte="Faire tracer sur un même graphe le résultat (A) à phase fixe, (B) enveloppe, (C) cohérent, puis demander laquelle est correcte et pourquoi. Sur \\texttt{data\\_02}, (A) est correct en {\\bf forme} (corrélation locale $+1{,}00$) mais son niveau varie.")],
    bilan=[dict(titre="À retenir", texte="Démoduler = multiplier par une porteuse {\\bf synchrone} puis filtrer ; une erreur de phase multiplie le message par $\\cos\\varphi$ ; une erreur de fréquence rend ce facteur variable dans le temps ; la voie en quadrature et le suivi de phase résolvent le problème.")],
    exercices_approfondissement=[
        dict(niveau="master", titre="Loi d'évanouissement et vérification",
             enonce="Avec la porteuse locale à $6000{,}000$ Hz, l'angle de $z=I+jQ$ vaut $\\theta(t)=1{,}58-0{,}210\\,t$ rad (estimé par la méthode du carré). La méthode à phase fixe utilise la voie $Q$ (mélange par $\\sin$), de niveau $\\propto|\\sin\\theta|$. (1) Prédire le rapport de niveaux naïf/cohérent aux fenêtres de $0{,}5$ s centrées à $3{,}25$, $5{,}25$ et $7{,}25$ s. (2) À quel instant le niveau s'annule-t-il ? (3) Interpréter la phase relative $\\varphi=\\pi/2-\\theta$.",
             correction="""(1) $|\\sin(1{,}58-0{,}210\\times3{,}25)|=0{,}78$, $|\\sin(1{,}58-0{,}210\\times5{,}25)|=0{,}46$, $|\\sin(1{,}58-0{,}210\\times7{,}25)|=0{,}06$. Rapports {\\bf mesurés} (rms par fenêtre de $0{,}5$ s) : $0{,}75$, $0{,}49$, $0{,}09$ : l'accord est bon (le rms d'une fenêtre moyenne le carré du sinus sur $0{,}5$ s, d'où de petits écarts). Sur les $14$ fenêtres exploitables, l'écart maximal entre prédiction et mesure est de $0{,}05$. (2) $\\theta=0$ pour $t=1{,}58/0{,}210=7{,}5$ s, soit juste avant la fin du fichier ($7{,}55$ s). (3) $\\varphi(t)=\\pi/2-\\theta=0{,}210\\,t-0{,}01$ rad : à $t=0$ la porteuse locale en sinus est {\\bf en phase} avec l'émetteur ($\\varphi_0\\approx0$), puis la dérive de $2\\pi\\Delta f=0{,}210$ rad/s ($\\Delta f=+0{,}0334$ Hz) l'amène à $\\pi/2$ (quadrature) vers $7{,}5$ s. La période complète de la dérive serait $1/\\Delta f=30$ s ; le fichier n'en couvre qu'un quart."""),
        dict(niveau="master", titre="Pourquoi le carré de $z$ suffit",
             enonce="Montrer que $\\langle z^2\\rangle$ a pour argument $-2\\varphi$ quel que soit le signe de $m(t)$, et expliquer pourquoi on ne peut pas utiliser directement $\\langle z\\rangle$.",
             correction="""$z=m\\,e^{-j\\varphi}$ avec $m$ réel de signe variable. $z^2=m^2e^{-2j\\varphi}$ et $m^2\\ge0$ : en moyennant sur une durée où $\\varphi$ varie peu, $\\langle z^2\\rangle\\approx\\langle m^2\\rangle e^{-2j\\varphi}$, de module non nul et d'argument $-2\\varphi$. Au contraire $\\langle z\\rangle\\approx\\langle m\\rangle e^{-j\\varphi}$ et $\\langle m\\rangle\\approx0$ pour un signal audio (moyenne nulle) : l'argument est indéterminé. Le prix du carré est l'ambiguïté $\\varphi\\to\\varphi+\\pi$ : le signe global de $m$ est perdu. La fenêtre de moyennage ($0{,}5$ s ici) doit être courte devant $1/\\Delta f$ et longue devant les périodes du message."""),
    ],
    questions=[
        dict(id="Q1", enonce="Afficher le spectre de \\texttt{data\\_02}. Où est la porteuse ? Voit-on une raie à cette fréquence ?",
             coup_de_pouce="Le spectre est-il symétrique autour d'une fréquence ? Mesurer la corrélation entre le spectre et son image miroir autour d'un $f_c$ candidat.",
             correction="Spectre symétrique autour de $6000{,}00$ Hz ; pas de raie à $6000$ Hz : porteuse supprimée.",
             solution=[dict(titre="Méthode", texte="Pour $s=m\\cos(\\omega_ct)$ avec $m$ réel, $|S(f_c+u)|=|S(f_c-u)|$. On balaie $f_c$ de $5800$ à $6200$ Hz par pas de $0{,}05$ Hz et on retient le maximum de corrélation normalisée entre $|S(f_c+u)|$ et $|S(f_c-u)|$ : $f_c=6000{,}00$ Hz, corrélation $0{,}965$. La raie en $6000$ Hz vaut $5{,}0$ contre $111{,}8$ pour le maximum : le signal est de type $m(t)p(t)$ (comme dans le rappel du sujet), sans terme « $+1$ ».")]),
        dict(id="Q2", enonce="Multiplier \\texttt{data\\_02} par une porteuse locale, tracer le spectre du produit et identifier les deux zones.",
             coup_de_pouce="Où se trouvent les composantes après multiplication par $\\sin(2\\pi f_pt)$ ? Utiliser le produit-somme.",
             correction="Une zone en bande de base ($0$–$1{,}2$ kHz) et une zone autour de $12$ kHz.",
             solution=[dict(titre="Lecture", texte="Chaque bande latérale est translatée de $\\pm f_p$ : l'énergie initialement à $f_p\\pm B$ va à $0\\pm B$ (bande de base) et à $2f_p\\pm B$ autour de $12$ kHz. {\\bf Attention} : $2f_p=12$ kHz est exactement la fréquence de Nyquist $f_e/2$ ; la composante à $12$ kHz se replie donc sur elle-même (les fréquences $12+u$ apparaissent à $12-u$) mais reste dans la zone $10$–$12$ kHz, très loin de la bande de base : le passe-bas la rejette de la même façon. Entre les deux zones ($1{,}5$ à $10$ kHz), le spectre est quasi vide.")]),
        dict(id="Q3", enonce="Filtrer le produit par un passe-bas. Choisir la fréquence de coupure et justifier.",
             coup_de_pouce="La coupure doit laisser passer toute la bande du message et rejeter la zone à $2f_p$. Quelle est la demi-largeur du message ?",
             correction="$f_c=1{,}5$ kHz : $1{,}2<1{,}5\\ll10{,}8$.",
             solution=[dict(titre="Justification et réalisation", texte="La demi-bande du message est $1{,}2$ kHz ($95\\,\\%$ de l'énergie), la zone indésirable commence à $\\sim10{,}8$ kHz ; toute coupure entre $1{,}3$ et $\\sim9$ kHz convient. On prend $1{,}5$ kHz pour garder une marge sur la transition : le gain est de $-3$ dB à $1474$ Hz et de $-40$ dB dès $1591$ Hz (401 coefficients, mesure de la réponse en fréquence). Réalisation : \\texttt{lowpass\\_fir(x, 24000, 1500, numtaps=401)}.")]),
        dict(id="Q4", enonce="Écouter le résultat. Qu'observe-t-on sur le niveau au cours du temps ? Interpréter.",
             coup_de_pouce="Calculer la valeur efficace par fenêtres de $0{,}5$ s. La porteuse locale est-elle en phase avec l'émetteur ?",
             correction="Le niveau est plein au début (rapport $1{,}00$) puis décroît jusqu'à $0{,}09$ en fin de fichier : erreur de phase dérivante.",
             solution=[dict(titre="Mesures", texte="Rapport rms(méthode à phase fixe)/rms(méthode cohérente) par fenêtre de $0{,}5$ s : $1{,}00$, $1{,}00$, $0{,}96$, $0{,}92$, $0{,}89$, $0{,}86$, $0{,}75$, $0{,}70$, $0{,}63$, $0{,}55$, $0{,}49$, $0{,}36$, $0{,}31$, $0{,}13$, $0{,}09$ (une fenêtre silencieuse exclue : $14$ sur $15$ exploitables). Corrélation locale avec la référence cohérente : $+1{,}00$ partout (même forme d'onde) sauf une fenêtre silencieuse. Interprétation : $\\varphi(t)\\approx2\\pi\\Delta ft$ avec $\\Delta f=+0{,}033$ Hz (porteuse locale initialement en phase puis qui dérive vers la quadrature), voir approfondissement.")]),
        dict(id="Q5", enonce="Corriger le problème de phase et écrire le fichier WAV de sortie. Comparer \\texttt{data\\_02} et \\texttt{data\\_02\\_fr}.",
             coup_de_pouce="Mélanger avec $\\cos$ ET $\\sin$ pour obtenir $I$ et $Q$ ; que vaut $\\arg(z^2)$ ? Écrire le WAV avec \\texttt{scipy.io.wavfile.write} en \\texttt{int16}.",
             correction="Fréquences réelles : $6000{,}033$ Hz ($+1{,}59$ rad sur $7{,}55$ s) et $5999{,}768$ Hz ($-5{,}41$ rad sur $3{,}71$ s) ; résidus en quadrature $2{,}9\\,\\%$ et $0{,}6\\,\\%$.",
             solution=[dict(titre="Résultats", texte="""\\begin{verbatim}
message, df, residu = coherent_demodulation(s, 24000, 6000.0, 1500.0)
write_wav("data_02_demodule.wav", message, 24000)
\\end{verbatim}
\\texttt{data\\_02} : $\\Delta f=+0{,}0334$ Hz. \\texttt{data\\_02\\_fr} : $\\Delta f=-0{,}2324$ Hz et la méthode à phase fixe donne des corrélations locales $+1{,}00$, $+1{,}00$ puis $-1{,}00$, $-1{,}00$ : la forme d'onde est correcte mais la {\\bf polarité s'inverse} quand $\\cos\\varphi$ change de signe (inaudible en soi, mais fatal pour un signal numérique). Écriture du WAV : normalisation à $0{,}9$ de la pleine échelle pour éviter l'écrêtage.""")]),
    ],
)

# ============================================================== TD04 / EX01
EX["blocam_td04_ex01_generation_signaux_modules"] = dict(
    id="blocam_td04_ex01", intitule="Générer des signaux modulés et vérifier leur spectre",
    td="blocam_td04", facultatif=False, seance=4, cours_rattache=["onip.modulation_amplitude", "onip.fft"],
    metadonnees=META("60 min", 3),
    enonce_intro="""On génère des signaux AM (avec porteuse puis à porteuse supprimée), on prédit leur spectre analytiquement et on le compare à la FFT, on étudie la surmodulation et le repliement.""",
    prerequis=[dict(titre="Spectre calibré", texte="TD02 : amplitude de raie lue en volts, échantillonnage cohérent.")],
    objectifs_pedagogiques_etudiants=[
        dict(titre="Prédire avant de calculer", texte="Écrire le spectre attendu et le comparer à la mesure, avec un critère numérique."),
        dict(titre="Choisir $f_e$ et $N$", texte="Rendre la fenêtre cohérente et respecter Shannon."),
    ],
    objectifs_pedagogiques_enseignants=[dict(titre="Critère de réussite", texte="Les étudiants doivent obtenir des écarts de l'ordre de $10^{-15}$ V entre théorie et mesure avec une fenêtre cohérente (c'est une conséquence de l'arithmétique flottante, pas un hasard). Un écart de l'ordre de $10^{-2}$ signale une fenêtre non cohérente.")],
    point_cours=[
        dict(titre="AM avec porteuse", texte="$s=(1+K\\cos\\omega_mt)A_p\\sin\\omega_pt$ : raies en $f_p$ ($A_p$) et $f_p\\pm f_m$ ($KA_p/2$). Condition de non-surmodulation : $K\\le1$."),
        dict(titre="Porteuse supprimée (DSB-SC)", texte="$s=\\cos\\omega_mt\\cdot A_p\\sin\\omega_pt$ : deux raies de hauteur $A_p/2$ en $f_p\\pm f_m$ et {\\bf aucune} en $f_p$. Même largeur de bande, mais toute la puissance est dans l'information."),
        dict(titre="Repliement", texte="Si $f_p+f_m>f_e/2$ les raies se replient : $f_p=20$ kHz échantillonné à $30$ kHz apparaît à $10$ kHz."),
    ],
    accroche_point_cours_essentiel=[dict(duree_introduction="3 min", titre="Prédire un spectre sans calculer de FFT",
        question_d_accroche="Je module une porteuse de $20$ kHz par un ton de $500$ Hz à $60\\,\\%$. Combien de raies, où, de quelle hauteur ?",
        texte="{\\bf Trois raies : $20{,}0$ kHz ($A_p$) et $19{,}5$ et $20{,}5$ kHz ($0{,}3A_p$).} La FFT doit retrouver exactement ces valeurs : c'est le test de validité du code de génération.")],
    outils_mathematiques=[dict(titre="Modulante à deux tons", texte="$m=a_1\\cos\\omega_1t+a_2\\cos\\omega_2t$ donne cinq raies : $f_p$ et $f_p\\pm f_1$, $f_p\\pm f_2$ de hauteurs $A_p$, $KA_pa_1/2$, $KA_pa_2/2$. Par linéarité en $m$.")],
    outils_informatiques=[dict(titre="Choix de $f_e$ et $N$", texte="Prendre $f_e=160$ kHz et $N=16\\,000$ points ($0{,}1$ s) donne $\\Delta f=10$ Hz : tout $f_p$ et $f_m$ multiple de $10$ Hz sont sur la grille. Toujours fixer $N$ par un entier (\\texttt{np.arange(N)/fe}) plutôt que par \\texttt{np.arange(0, T, 1/fe)}.")],
    validation_resultats=[dict(titre="Tests automatiques", texte="Écarts mesurés entre théorie et FFT : $9\\times10^{-16}$ V pour la porteuse, $2\\times10^{-15}$ V pour la raie basse, $4\\times10^{-15}$ V pour la raie haute ; porteuse du DSB-SC à $7\\times10^{-16}$ V (attendu $0$) ; cinq raies de la modulante à deux tons à moins de $10^{-9}$ V. Le script se termine par \\texttt{assert} sur chaque valeur.")],
    interpretation_physique=[dict(titre="Surmodulation", texte="Pour $K=1{,}5$, $(1+K\\cos\\omega_mt)A_p$ prend des valeurs négatives jusqu'à $-1$ V : la porteuse est inversée en phase ; un détecteur d'enveloppe lirait $|{1+Km}|$ et rendrait un signal distordu. $K=1{,}0$ est la limite (min $=0$ V).")],
    liens_autres_disciplines=[dict(discipline="Électronique", texte="Le multiplieur analogique (mélangeur) réalise exactement le produit $m(t)p(t)$ ; son défaut principal est la fuite de la porteuse (isolation finie)."),
        dict(discipline="Acoustique", texte="Les battements entre deux notes proches ont le même spectre à deux raies qu'une modulation d'amplitude.")],
    remarques_pedagogiques_ecueils_classiques=[
        dict(titre="Fenêtre non cohérente", texte="Avec $N=15\\,000$ points ($\\Delta f=10{,}67$ Hz) et $f_p=20\\,000$ Hz, la raie tombe entre deux bins et sa hauteur est sous-estimée ; l'étudiant croit alors son code faux."),
        dict(titre="Confondre $K$ et $m_{\\rm idx}$", texte="Si l'amplitude de $m(t)$ n'est pas 1, l'indice est $K\\times$ amplitude de $m$.")],
    remarques_pedagogiques_conseils_animation=[dict(titre="Rendre l'échec visible", texte="Faire générer le cas $f_p=20$ kHz, $f_e=30$ kHz et demander où est la raie avant de la tracer.")],
    bilan=[dict(titre="À retenir", texte="On valide un générateur de signal en comparant son spectre à la prédiction ; une fenêtre cohérente rend la comparaison exacte ; la surmodulation et le repliement sont deux limites de validité du modèle.")],
    exercices_approfondissement=[dict(niveau="licence", titre="Puissance dans les raies : rendement de l'AM",
        enonce="Pour $K=0{,}6$ et $A_p=2$ V, quelle fraction de la puissance est portée par les bandes latérales ? Même question pour $K=1$. Comparer au DSB-SC.",
        correction="""Puissances (sinusoïde d'amplitude $A$ : $A^2/2$) : porteuse $A_p^2/2=2$ W/$\\Omega$ ; deux raies latérales de $KA_p/2$ : $2\\times(KA_p/2)^2/2=K^2A_p^2/4=0{,}36$ pour $K=0{,}6$ ; fraction $=\\dfrac{K^2/2}{1+K^2/2}=\\dfrac{0{,}18}{1{,}18}=15{,}3\\,\\%$. Pour $K=1$ : $\\dfrac{0{,}5}{1{,}5}=33{,}3\\,\\%$, maximum de l'AM à modulante sinusoïdale. Dans le DSB-SC, 100 \\% de la puissance est dans les bandes latérales. C'est la raison d'être de la porteuse supprimée, au prix de la complexité du récepteur (problème de phase du TD03)."""),],
    questions=[
        dict(id="Q1", enonce="Écrire une fonction \\texttt{generate\\_am(t, fp, Ap, fm, K, with\\_carrier)}. Choisir $f_e$ et $N$ pour $f_p=20$ kHz, $f_m=500$ Hz.",
             coup_de_pouce="Shannon impose $f_e>2(f_p+f_m)$. Pour une fenêtre cohérente, $N/f_e$ doit être un multiple de $1/f_p$ et de $1/f_m$.",
             correction="$f_e=160$ kHz, $N=16\\,000$, $\\Delta f=10$ Hz.",
             solution=[dict(titre="Fonction", texte="""\\begin{verbatim}
def generate_am(t, fp, Ap, fm, K, with_carrier=True):
    message = np.cos(2 * np.pi * fm * t)
    carrier = Ap * np.sin(2 * np.pi * fp * t)
    return ((1 + K * message) if with_carrier else message) * carrier
\\end{verbatim}""")]),
        dict(id="Q2", enonce="Prédire puis mesurer le spectre pour $A_p=2$ V, $K=0{,}6$. Comparer.",
             coup_de_pouce="Développer le produit pour trouver les trois raies ; mesurer avec \\texttt{amplitude\\_spectrum}.",
             correction="Théorie : $2{,}0000$, $0{,}6000$, $0{,}6000$ V ; mesure identique à $10^{-15}$ V près.",
             solution=[dict(titre="Comparaison", texte="Écarts : $8{,}9\\times10^{-16}$, $2{,}0\\times10^{-15}$ et $4{,}3\\times10^{-15}$ V. Ces valeurs sont de l'ordre de l'erreur d'arrondi de la FFT ($\\varepsilon\\sqrt{\\log_2N}\\,\\|x\\|\\sim10^{-15}$), ce qui prouve que le modèle et le code sont exacts.")]),
        dict(id="Q3", enonce="Générer le même signal sans porteuse. Que devient le spectre ?",
             coup_de_pouce="Comparer le produit à celui de la question précédente en supprimant le terme $1$.",
             correction="Deux raies de $1{,}0000$ V ($A_p/2$) en $19{,}5$ et $20{,}5$ kHz ; raie en $20$ kHz $\\approx7\\times10^{-16}$ V.",
             solution=[dict(titre="Interprétation", texte="$\\cos\\omega_mt\\cdot A_p\\sin\\omega_pt=\\tfrac{A_p}2[\\sin(\\omega_p+\\omega_m)t+\\sin(\\omega_p-\\omega_m)t]$ : plus de porteuse. Pour le récepteur, c'est le type de signal de \\texttt{data\\_02} et \\texttt{data\\_03}.")]),
        dict(id="Q4", enonce="Étudier $K=0{,}5$, $1{,}0$, $1{,}5$ : valeur minimale de $(1+Km)A_p$ et conséquences.",
             coup_de_pouce="Le minimum de $\\cos$ vaut $-1$.",
             correction="$+1{,}00$ V, $0{,}00$ V, $-1{,}00$ V : surmodulation pour $K>1$.",
             solution=[dict(titre="Conséquence", texte="Pour $K>1$ l'enveloppe $(1+Km)A_p$ devient négative : la porteuse est inversée en phase, l'enveloppe visible est $|1+Km|A_p$ et ne reproduit plus $m(t)$ (distorsion : redressement sur la partie négative).")]),
        dict(id="Q5", enonce="Que se passe-t-il pour $f_p=20$ kHz échantillonné à $30$ kHz ?",
             coup_de_pouce="Appliquer la formule de repliement $|f-nf_e|$.",
             correction="Pic à $10$ kHz $=|20-30|$ kHz.",
             solution=[dict(titre="Repliement", texte="La FFT donne un pic à $10\\,000$ Hz au lieu de $20\\,000$ Hz : $f_p\\to|f_p-f_e|$. Ni le code ni la FFT n'indiquent d'erreur : seul le raisonnement sur $f_e>2(f_p+f_m)$ protège.")]),
    ],
)

# ============================================================== TD04 / EX02
EX["blocam_td04_ex02_multiplex_data03"] = dict(
    id="blocam_td04_ex02", intitule="Un multiplex de plusieurs porteuses (data\\_03)",
    td="blocam_td04", facultatif=False, seance=4, cours_rattache=["onip.modulation_amplitude", "onip.fft", "onip.filtrage"],
    metadonnees=META("90 min", 4, False),
    enonce_intro="""\\texttt{data\\_03.csv} contient plusieurs signaux modulés en amplitude par des porteuses différentes, échantillonnés à $160$ kHz et transmis simultanément sur le même canal (multiplexage fréquentiel). Identifier les porteuses, démoduler chaque canal et décrire les messages.""",
    prerequis=[dict(titre="Démodulation cohérente", texte="TD03."),],
    objectifs_pedagogiques_etudiants=[
        dict(titre="Repérer les canaux", texte="Trouver les bandes occupées et les porteuses supprimées."),
        dict(titre="Séparer sans diaphonie", texte="Choisir fréquences de coupure et de sous-échantillonnage cohérentes."),
    ],
    objectifs_pedagogiques_enseignants=[dict(titre="Données à connaître", texte="\\texttt{data\\_03.txt} est le {\\bf début} ($0{,}297$ s, vérifié échantillon par échantillon) du CSV de $2$ s ; les messages sont non stationnaires et je ne peux pas les écouter : seuls les tons dominants mesurés sont donnés. La colonne \\texttt{Volt(V)} contient des {\\bf entiers} (échantillons int16) : l'étiquette est trompeuse.")],
    point_cours=[
        dict(titre="Multiplexage fréquentiel (FDM)", texte="Chaque message occupe une bande autour de sa porteuse ; il n'y a pas de recouvrement si l'espacement des porteuses dépasse la largeur d'une bande : ici $12$ kHz d'espacement pour $\\sim3$ kHz de bande utile."),
        dict(titre="Choix de $f_e$", texte="Avec $f_{\\max}\\approx36$ kHz $+$ demi-bande, $f_e=160$ kHz $>2\\times38$ kHz respecte Shannon avec large marge."),
    ],
    accroche_point_cours_essentiel=[dict(duree_introduction="4 min", titre="Trois radios sur un seul fil",
        question_d_accroche="Un seul câble transporte trois messages. Comment les retrouver sans qu'ils se mélangent ?",
        texte="{\\bf Chacun est translaté vers sa propre bande de fréquences.} Un filtrage (ici implicite dans le passe-bas après démodulation) sélectionne le canal voulu parmi les autres.")],
    outils_mathematiques=[dict(titre="Linéarité", texte="Le multiplex est une somme $s=\\sum_k m_k(t)\\cos(\\omega_kt+\\theta_k)$. Démoduler à $\\omega_j$ donne $m_j/2$ plus des termes à $\\omega_k\\pm\\omega_j$ ($\\ge12$ kHz) éliminés par le passe-bas, tant que les bandes ne se recouvrent pas.")],
    outils_informatiques=[dict(titre="Coût et décimation", texte="Un passe-bas RIF à 1601 coefficients appliqué à 320\\,000 points coûte $\\approx5\\times10^8$ opérations : quelques secondes avec \\texttt{np.convolve}. On réduit ensuite à $16$ kHz (facteur $10$) après un filtre anti-repliement pour écrire des WAV audibles.")],
    algorithmes=[dict(titre="Chaîne de traitement", texte="\\begin{enumerate}[label=\\arabic*.]\\item spectre bilatéral, bandes de $1$ kHz ; \\item porteuse par symétrie dans chaque bande ; \\item démodulation cohérente (coupure $1{,}5$ kHz, 1601 coefficients) ; \\item décimation par $10$ ; \\item tons dominants du spectre de chaque canal.\\end{enumerate}")],
    validation_resultats=[dict(titre="Mesures", texte="Bandes de $1$ kHz portant plus de $0{,}5\\,\\%$ de l'énergie : $11$–$13$ kHz ($10{,}6\\,\\%$), $22$–$26$ kHz ($40{,}8\\,\\%$ au total, dont $39{,}4\\,\\%$ pour $23$–$25$ kHz), $35$–$37$ kHz ($47\\,\\%$). Porteuses (symétrie, corrélation miroir $\\ge0{,}999$) : $12\\,000{,}00$, $24\\,000{,}00$ et $36\\,000{,}00$ Hz. Résidu en quadrature : $0{,}8$, $1{,}3$ et $2{,}3\\,\\%$. Écarts de fréquence : $-0{,}24$, $+0{,}65$, $+0{,}19$ Hz.")],
    interpretation_physique=[dict(titre="Contenu des canaux", texte="Tons dominants de chaque canal en bande de base (amplitudes en unités arbitraires) : canal $12$ kHz : $502$ ($24$), $244$ ($22$), $471$ ($17$) Hz ; canal $24$ kHz : $291$ ($121$), $256$ ($62$), $224$ ($35$) Hz ; canal $36$ kHz : $288$ ($101$), $250$ ($71$), $220$ ($25$) Hz. Les fréquences voisines dans un même canal révèlent un message qui varie dans le temps ; le sujet annonce des « modulantes sinusoïdales » : il peut s'agir de notes successives. {\\bf Ceci n'a pas été vérifié par écoute} ; une analyse temps-fréquence (spectrogramme) est nécessaire pour reconstituer la suite des notes.")],
    liens_autres_disciplines=[dict(discipline="Télécommunications", texte="FDM : radiodiffusion, télévision par câble, ADSL (OFDM)."),
        dict(discipline="Optique", texte="Le multiplexage en longueur d'onde (WDM) des fibres optiques applique le même principe à des porteuses optiques.")],
    remarques_pedagogiques_ecueils_classiques=[
        dict(titre="Chercher les porteuses sur le spectre", texte="Il n'y a pas de raie : les porteuses sont supprimées ; on les trouve par la symétrie."),
        dict(titre="Écrire un WAV à $160$ kHz", texte="Beaucoup de lecteurs refusent cette fréquence : on sous-échantillonne à $16$ kHz après filtre anti-repliement.")],
    remarques_pedagogiques_conseils_animation=[dict(titre="Exercice facultatif", texte="Réservé aux binômes en avance ; à traiter après le TD03. Le spectrogramme (\\texttt{plt.specgram}) est un bon prolongement.")],
    bilan=[dict(titre="À retenir", texte="Un multiplexage fréquentiel se démultiplexe par démodulation à la porteuse de chaque canal suivie d'un passe-bas ; l'écart des porteuses et la largeur des messages déterminent la diaphonie.")],
    exercices_approfondissement=[dict(niveau="master", titre="Diaphonie entre canaux adjacents",
        enonce="Les canaux à $24$ et $36$ kHz sont espacés de $12$ kHz et le passe-bas coupe à $1{,}5$ kHz. (1) Quelle est la fréquence d'un message du canal $36$ kHz vu après démodulation à $24$ kHz ? (2) Quel est le gain du filtre à cette fréquence ? (3) Quelle séparation minimale faut-il pour un message de largeur $B$ ?",
        correction="""(1) Un message du canal $36$ kHz de fréquence $u$ apparaît après mélange à $|36-24|\\pm u=12\\pm u$ kHz, soit au minimum $12-B$ kHz. (2) Avec $B\\approx2$ kHz il reste $\\ge10$ kHz, très loin de la coupure ($1{,}5$ kHz) : la réponse du filtre de $1601$ coefficients à $160$ kHz, mesurée, vaut $-6$ dB à $1{,}5$ kHz, $-55$ dB à $1{,}8$ kHz, $-97$ dB à $3$ kHz et $-146$ dB à $10$ kHz : la diaphonie est négligeable. (3) Condition de non-recouvrement des bandes : $\\Delta f_{\\rm porteuses}>2B$ ; condition de filtrabilité : coupure $f_c$ avec $B<f_c<\\Delta f_{\\rm porteuses}-B$. Ici $B=2$ kHz donne $2<f_c<10$ kHz."""),],
    questions=[
        dict(id="Q1", enonce="Charger \\texttt{data\\_03.csv} et \\texttt{data\\_03.txt}. Quelle relation entre les deux ?",
             coup_de_pouce="Décoder le texte (attention au padding) et comparer au début du CSV avec \\texttt{np.array\\_equal}.",
             correction="Le TXT donne $47\\,552$ échantillons identiques aux $47\\,552$ premiers du CSV ($320\\,000$ points, $2$ s).",
             solution=[dict(titre="Conséquence", texte="On travaille sur le CSV, plus long et donc de meilleure résolution fréquentielle ($0{,}5$ Hz contre $3{,}4$ Hz). Le fichier TXT seul ne contient que $0{,}297$ s de signal.")]),
        dict(id="Q2", enonce="Combien de canaux, autour de quelles fréquences ?",
             coup_de_pouce="Calculer la part d'énergie par bande de $1$ kHz ; il n'y a pas de raie de porteuse.",
             correction="Trois canaux centrés à $12$, $24$ et $36$ kHz.",
             solution=[dict(titre="Résultats", texte="Bandes d'énergie notable : $11$–$13$ kHz, $22$–$26$ kHz, $35$–$37$ kHz. Centres par symétrie : $12\\,000{,}00$, $24\\,000{,}00$, $36\\,000{,}00$ Hz (corrélations miroir $1{,}000$, $0{,}999$, $1{,}000$).")]),
        dict(id="Q3", enonce="Démoduler chaque canal, écrire un WAV par canal et lister les tons dominants.",
             coup_de_pouce="Appliquer \\texttt{coherent\\_demodulation} avec coupure $1{,}5$ kHz, puis décimer par $10$.",
             correction="Voir le tableau d'interprétation physique ci-dessus.",
             solution=[dict(titre="Réserve", texte="Les tons dominants sont des {\\bf mesures} ; ni la nature des messages (notes, parole) ni leur succession ne sont établies par la seule FFT globale. Proposer un spectrogramme pour la suite.")]),
    ],
)
