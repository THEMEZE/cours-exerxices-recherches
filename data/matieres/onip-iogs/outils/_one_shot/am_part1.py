# -*- coding: utf-8 -*-
"""Contenu YAML du Bloc AM, partie 1 (TD01 lecture, TD02 spectre).
Tous les chiffres proviennent de l'exécution des scripts de
fichiers/Bloc AM/Data/corriges/ (voir docs/VERIFICATIONS.md)."""

COURS = ["onip.fichiers_donnees", "onip.fft", "onip.modulation_amplitude"]
META = lambda d, diff, ind=True: dict(duree_estimee=d, difficulte=diff,
                                      type_exercice="traitement de données instrumentales", indispensable=ind)

EX = {}

# ============================================================== TD01 / EX01
EX["blocam_td01_ex01_lecture_csv_oscilloscope"] = dict(
    id="blocam_td01_ex01", intitule="Lire l'export CSV d'un oscilloscope (data\\_01.csv)",
    td="blocam_td01", facultatif=False, seance=1, cours_rattache=["onip.fichiers_donnees"],
    metadonnees=META("40 min", 2),
    enonce_intro="""Le fichier \\texttt{data\\_01.csv} est l'enregistrement d'un signal modulé en amplitude, acquis par un oscilloscope numérique. Avant toute analyse, il faut le {\\bf lire sans ambiguïté}, déterminer ses paramètres d'acquisition et l'afficher de façon scientifique (axes, unités, titre, légende).""",
    prerequis=[dict(titre="Python de base et Numpy", texte="Boucles, listes, \\texttt{np.array}, \\texttt{np.diff}, \\texttt{np.mean} (Bloc 1, séances 1 et 2). Notion d'échantillonnage : $T_e$, $f_e$ (Bloc 1, séance 2).")],
    objectifs_pedagogiques_etudiants=[
        dict(titre="Lire un fichier réel et imparfait", texte="Identifier l'en-tête et le pied de page d'un export instrumental et ne conserver que les données."),
        dict(titre="Extraire les paramètres d'acquisition", texte="Déduire $T_e$, $f_e$, la durée $NT_e$ et la résolution de quantification à partir des seules données."),
    ],
    objectifs_pedagogiques_enseignants=[dict(titre="Ne pas laisser « ça plante » sans diagnostic", texte="L'erreur de \\texttt{genfromtxt} est instructive : le message désigne la ligne 4006, c'est-à-dire la première ligne du pied de page. Faire lire le message et ouvrir le fichier dans un éditeur avant d'écrire du code.")],
    point_cours=[
        dict(titre="Structure du fichier", texte="3 lignes d'en-tête (\\texttt{\\#CHANNEL:CH1}, \\texttt{\\#SIZE=4000} qui donne le nombre de points, puis \\texttt{Index,Time(s),Volt(V)}), 4000 lignes de données à 3 colonnes (indice, temps en s, tension en V), puis des lignes parasites (\\texttt{CH2 OFF}, \\texttt{CH3 OFF}, \\texttt{CH4 OFF}) séparées par des lignes vides. Les fins de ligne sont de type Windows (\\texttt{CRLF})."),
        dict(titre="Durée d'observation", texte="La durée est $NT_e=4000\\times40\\,\\mu\\text{s}=160$ ms et non $t_{\\rm fin}-t_{\\rm début}=159{,}96$ ms : un point représente un intervalle $T_e$ ; c'est $NT_e$ qui fixe la résolution spectrale $1/(NT_e)=6{,}25$ Hz."),
    ],
    accroche_point_cours_essentiel=[dict(duree_introduction="4 min", titre="Un fichier « propre » n'existe pas",
        question_d_accroche="Votre collègue vous envoie l'export de son oscilloscope. La première commande \\texttt{np.genfromtxt} échoue. Faut-il supprimer les lignes à la main dans le fichier ?",
        texte="{\\bf Non : on ne modifie jamais la donnée brute.} Le code de lecture documente et reproduit le nettoyage ; le fichier d'origine reste la référence. Ici, une fonction qui ne garde que les lignes contenant exactement 3 nombres suffit.")],
    outils_informatiques=[dict(titre="Lecture robuste", texte="""On lit ligne par ligne, on découpe sur la virgule et on ne garde que les lignes à 3 champs convertibles en flottants :
\\begin{verbatim}
rows = []
with open(path) as handle:
    for line in handle:
        fields = line.strip().split(",")
        if len(fields) != 3:
            continue
        try:
            rows.append([float(x) for x in fields])
        except ValueError:
            continue          # ligne d'en-tête
data = np.array(rows)
\\end{verbatim}
Alternative : \\texttt{np.genfromtxt(path, delimiter=',', skip\\_header=3, max\\_rows=4000)}, valable si l'on connaît le nombre de lignes de données.""")],
    validation_resultats=[dict(titre="Contrôles de la lecture", texte="(i) $N=4000$ ; (ii) $T_e$ constant : écart-type de \\texttt{np.diff(t)} de l'ordre de $10^{-17}$ s ; (iii) $f_e=25{,}0$ kHz ; (iv) extrema $-0{,}76$ V et $+0{,}80$ V ; (v) moyenne $0{,}0142$ V (décalage de zéro de l'instrument).")],
    interpretation_physique=[dict(titre="Quantification", texte="Les valeurs de tension sont des multiples de $0{,}04$ V : le convertisseur de l'oscilloscope a une résolution finie (39 niveaux utilisés sur l'excursion de $1{,}56$ V). Toute information en dessous de $\\sim0{,}04$ V est perdue ou bruitée.")],
    liens_autres_disciplines=[dict(discipline="Instrumentation", texte="Un oscilloscope numérique échantillonne puis quantifie : $T_e$ et le pas $q$ sont les deux « grains » de la mesure (temporel et vertical)."),
        dict(discipline="Reproductibilité", texte="Documenter dans le code les particularités du format (en-tête, pied de page) est la seule façon de relire la donnée dans plusieurs années.")],
    remarques_pedagogiques_ecueils_classiques=[
        dict(titre="Supprimer les lignes à la main", texte="Modifier le fichier brut détruit la traçabilité. Insister : on corrige le {\\bf code}, pas la donnée."),
        dict(titre="Lire \\texttt{t[-1]-t[0]} comme durée", texte="Donne $159{,}96$ ms au lieu de $160$ ms ; l'écart devient une erreur de $0{,}025\\,\\%$ sur la résolution fréquentielle, anodine ici mais conceptuellement fausse.")],
    remarques_pedagogiques_conseils_animation=[dict(titre="Faire parler l'erreur", texte="Demander aux binômes de lire à voix haute le message d'erreur et de prédire ce qu'ils trouveront à la ligne 4006 avant d'ouvrir le fichier.")],
    bilan=[dict(titre="À retenir", texte="Lire une donnée réelle = diagnostiquer son format ; les paramètres d'acquisition se {\\bf déduisent} des données ; la durée est $NT_e$.")],
    exercices_approfondissement=[dict(niveau="licence", titre="Résolution verticale et dynamique",
        enonce="Le pas de quantification vaut $q=0{,}04$ V et l'excursion utilisée $1{,}56$ V. (1) Combien de niveaux utilise-t-on ? (2) Si le convertisseur code sur $b$ bits sur une pleine échelle $V_{\\rm pe}$, exprimer $q$. (3) Quel est le rapport signal sur bruit de quantification d'une sinusoïde pleine échelle codée sur $b$ bits ? Ici, qu'obtient-on pour $b=8$ ?",
        correction="""(1) $1{,}56/0{,}04=39$ niveaux. (2) $q=V_{\\rm pe}/2^b$. (3) L'erreur de quantification est uniforme sur $[-q/2,q/2]$ : puissance $q^2/12$. Pour une sinusoïde d'amplitude $V_{\\rm pe}/2$ (puissance $V_{\\rm pe}^2/8$) : $\\mathrm{SNR}=\\dfrac{V_{\\rm pe}^2/8}{q^2/12}=\\dfrac32\\,2^{2b}$, soit $6{,}02\\,b+1{,}76$ dB : pour $b=8$, {\\bf 49,9 dB}. Dans le cas de \\texttt{data\\_01}, $q/\\sqrt{12}=0{,}0115$ V et le signal a une valeur efficace de $0{,}373$ V : le SNR de {\\bf quantification seule} vaut $20\\log_{10}(0{,}373/0{,}0115)=30{,}2$ dB, inférieur aux 49,9 dB d'une sinusoïde pleine échelle car le signal n'exploite que 39 niveaux."""),],
    questions=[
        dict(id="Q1", enonce="Lire \\texttt{data\\_01.csv} avec \\texttt{np.genfromtxt(..., skip\\_header=3)}. Que se passe-t-il ? Expliquer le message d'erreur.",
             coup_de_pouce="Ouvrir le fichier dans un éditeur de texte et aller à la fin. Que contiennent les dernières lignes ?",
             correction="\\texttt{ValueError: Line \\#4006 (got 1 columns instead of 3)} : la ligne 4006 est la première ligne du pied de page (\\texttt{CH2 OFF}).",
             solution=[dict(titre="Diagnostic", texte="Le fichier compte 3 lignes d'en-tête, puis 4000 lignes de données (lignes 4 à 4003), puis des lignes vides et \\texttt{CH2 OFF}, \\texttt{CH3 OFF}, \\texttt{CH4 OFF}. \\texttt{genfromtxt} attend un nombre constant de colonnes ; la première ligne à une seule colonne provoque l'erreur. Les erreurs des lignes 4006, 4008, 4010 sont les trois lignes \\texttt{CHx OFF}.")]),
        dict(id="Q2", enonce="Écrire une fonction \\texttt{read\\_oscilloscope\\_csv(path)} qui renvoie les vecteurs temps et tension. Vérifier $N$.",
             coup_de_pouce="Une ligne de données a exactement 3 champs séparés par des virgules, tous convertibles en nombres. Une ligne d'en-tête a 3 champs mais pas convertibles : quel mécanisme Python permet de les ignorer ?",
             correction="Voir le code ci-dessous : \\texttt{N = 4000}.",
             solution=[dict(titre="Fonction (fichier am\\_utils.py)", texte="""\\begin{verbatim}
def read_oscilloscope_csv(path, n_columns=3):
    rows = []
    with open(path, "r", encoding="utf-8", errors="replace") as handle:
        for line in handle:
            fields = line.strip().split(",")
            if len(fields) != n_columns:
                continue
            try:
                rows.append([float(x) for x in fields])
            except ValueError:
                continue
    data = np.array(rows)
    return data[:, 1], data[:, 2]
\\end{verbatim}
L'en-tête (\\texttt{Index,Time(s),Volt(V)}) a bien 3 champs mais \\texttt{float("Index")} lève \\texttt{ValueError} : la ligne est ignorée. {\\bf Pourquoi pas \\texttt{except:} nu ?} Parce qu'il masquerait aussi des erreurs de programmation ; on n'intercepte que l'exception attendue.""")]),
        dict(id="Q3", enonce="Déterminer $T_e$, $f_e$, la durée d'observation et le pas de quantification. Quelle est la résolution spectrale prévisible ?",
             coup_de_pouce="Que vaut la différence entre deux temps consécutifs ? Est-elle strictement constante ? Pour la quantification, regarder les écarts entre valeurs de tension distinctes.",
             correction="$T_e=40{,}0\\,\\mu$s, $f_e=25{,}0$ kHz, $NT_e=160$ ms, $q=0{,}040$ V, $1/(NT_e)=6{,}25$ Hz.",
             solution=[dict(titre="Calcul et contrôle", texte="""\\begin{verbatim}
Te = np.mean(np.diff(t));  fe = 1 / Te;  duree = t.size * Te
q = np.min(np.diff(np.unique(np.round(v, 6))))
\\end{verbatim}
Exécution : \\texttt{Te = 40.0 us}, \\texttt{fe = 25.0 kHz}, écart-type des $T_e$ = $7{,}2\\times10^{-18}$ s (strictement constant aux arrondis près), $q=0{,}040$ V, 39 niveaux utilisés. On vérifie par \\texttt{assert} : \\texttt{n == 4000} et \\texttt{abs(fe - 25e3) < 1}.""")]),
        dict(id="Q4", enonce="Afficher le signal complet puis un zoom sur les 5 premières millisecondes, avec axes légendés, unités, titre et légende.",
             coup_de_pouce="Utiliser \\texttt{plt.subplots(2, 1)}. Le zoom s'obtient par un masque booléen \\texttt{t < 5e-3} (Bloc 1, séance 2). Afficher des marqueurs pour voir les échantillons individuels.",
             correction="Le zoom montre environ 12,5 points par période de porteuse ($f_e/f_p=25000/2000$).",
             solution=[dict(titre="Lecture du graphe", texte="Sur le signal complet, l'enveloppe oscille à 400 Hz (période $2{,}5$ ms, soit 64 périodes en $160$ ms). Sur le zoom, la porteuse de période $0{,}5$ ms est échantillonnée à $12{,}5$ points par période : assez pour une sinusoïde reconnaissable (critère de Shannon respecté avec marge $f_e/(2f_p)=6{,}25$).")]),
    ],
)

# ============================================================== TD01 / EX02
EX["blocam_td01_ex02_decodage_base64_audio"] = dict(
    id="blocam_td01_ex02", intitule="Décoder un signal sonore encodé en Base64 (data\\_02.txt)",
    td="blocam_td01", facultatif=False, seance=1, cours_rattache=["onip.fichiers_donnees"],
    metadonnees=META("50 min", 3),
    enonce_intro="""Les fichiers \\texttt{data\\_02.txt} et \\texttt{data\\_02\\_fr.txt} contiennent un signal sonore modulé en amplitude, échantillonné à 24 kHz sur 16 bits, {\\bf encodé en Base64}. Il faut retrouver le vecteur d'entiers à partir du texte.""",
    prerequis=[dict(titre="Types Numpy", texte="\\texttt{dtype}, entiers signés, conversion \\texttt{astype} (Bloc 1, séance 2, exercice sur les matrices).")],
    objectifs_pedagogiques_etudiants=[
        dict(titre="Décoder", texte="Passer d'un texte Base64 à un tableau \\texttt{int16} avec \\texttt{base64.b64decode} et \\texttt{np.frombuffer}."),
        dict(titre="Diagnostiquer un fichier corrompu", texte="Reconnaître et traiter un padding manquant et un nombre impair d'octets."),
    ],
    objectifs_pedagogiques_enseignants=[dict(titre="Anomalies des fichiers fournis", texte="\\texttt{data\\_03.txt} n'a pas son padding \\texttt{=} (erreur \\texttt{Incorrect padding}) et \\texttt{data\\_02\\_fr.txt} se décode en un nombre {\\bf impair} d'octets (177\\,879), ce qui est impossible pour de l'\\texttt{int16}. Ce sont des anomalies de {\\bf données}, pas des erreurs d'étudiants : à connaître avant la séance.")],
    point_cours=[
        dict(titre="Principe du Base64", texte="Trois octets (24 bits) sont réécrits en quatre caractères de 6 bits parmi 64 symboles imprimables : le texte est $4/3$ plus long que les données. Si le nombre d'octets n'est pas multiple de 3, on complète par un ou deux \\texttt{=} (padding)."),
        dict(titre="Entiers 16 bits", texte="Chaque échantillon occupe 2 octets, en ordre {\\bf petit-boutiste} (little-endian) dans un fichier WAV : \\texttt{dtype='<i2'}. Plage : $[-32768,32767]$."),
    ],
    accroche_point_cours_essentiel=[dict(duree_introduction="3 min", titre="Du texte… au son",
        question_d_accroche="Un fichier texte de 483 ko peut contenir 7,5 secondes de son. Comment du son tient-il dans un fichier texte ?",
        texte="{\\bf Une donnée binaire peut toujours être transportée sous forme de texte} (courriel, JSON, page web) en la ré-encodant avec un alphabet de 64 caractères : c'est le Base64. Le prix : $+33\\,\\%$ de taille.")],
    outils_informatiques=[dict(titre="Décodage tolérant", texte="""\\begin{verbatim}
raw = Path(path).read_bytes().strip()      # supprime le \\n final
raw += b"=" * ((-len(raw)) % 4)            # rétablit le padding
decoded = base64.b64decode(raw)
if len(decoded) % 2:                       # impossible pour de l'int16
    decoded = decoded[:-1]
samples = np.frombuffer(decoded, dtype="<i2")
\\end{verbatim}""")],
    validation_resultats=[dict(titre="Contrôles", texte="\\texttt{data\\_02.txt} : $N=181\\,248$ échantillons soit $7{,}552$ s à 24 kHz, valeurs entre $-13\\,137$ et $14\\,316$, moyenne $-0{,}1$ (pas de composante continue). \\texttt{data\\_02\\_fr.txt} : $88\\,939$ échantillons soit $3{,}706$ s. Une moyenne proche de zéro et des valeurs dans la plage 16 bits sont de bons indices d'un décodage correct (un mauvais ordre des octets donnerait un bruit blanc plein échelle).")],
    interpretation_physique=[dict(titre="Pourquoi 16 bits", texte="16 bits donnent un rapport signal sur bruit de quantification de $6{,}02\\times16+1{,}76\\approx98$ dB pour une sinusoïde pleine échelle, très supérieur au dynamique de l'oreille en conditions usuelles.")],
    liens_autres_disciplines=[dict(discipline="Informatique", texte="Base64 est omniprésent : pièces jointes de courriels, jetons d'authentification, images intégrées dans les pages web."),
        dict(discipline="Sécurité informatique", texte="Base64 est un {\\bf encodage}, pas un chiffrement : il ne protège rien.")],
    remarques_pedagogiques_ecueils_classiques=[
        dict(titre="Oublier \\texttt{.strip()}", texte="Le saut de ligne final n'est pas un caractère Base64 valide pour certaines versions ; il décale aussi le calcul du padding."),
        dict(titre="Confondre octets et échantillons", texte="Un échantillon int16 = 2 octets : $N_{\\rm éch}=N_{\\rm octets}/2$.")],
    remarques_pedagogiques_conseils_animation=[dict(titre="Un fichier qui « ne devrait pas » exister", texte="Laisser les étudiants découvrir seuls que 177\\,879 est impair, puis leur demander quelle hypothèse expliquerait ce fait (fichier tronqué) et ce qu'ils décident de faire ; l'important est de {\\bf signaler} la décision.")],
    bilan=[dict(titre="À retenir", texte="Décoder = Base64 puis \\texttt{frombuffer} avec le bon \\texttt{dtype} ; contrôler le résultat par sa durée, sa plage et sa moyenne ; signaler toute anomalie de format.")],
    exercices_approfondissement=[dict(niveau="licence", titre="Taille du Base64 et padding",
        enonce="(1) Un fichier binaire de $n$ octets donne combien de caractères Base64 ? (2) \\texttt{data\\_02.txt} fait 483\\,329 octets (saut de ligne compris) : combien d'octets binaires contient-il ? (3) Pourquoi \\texttt{data\\_03.txt} a-t-il perdu son padding et combien de \\texttt{=} faut-il rétablir ?",
        correction="""(1) $4\\lceil n/3\\rceil$ caractères. (2) $483\\,328$ caractères utiles donnent $483\\,328\\times3/4=362\\,496$ octets, soit $181\\,248$ échantillons de 16 bits, ce qui est bien la valeur obtenue par le décodage ($181\\,248/24\\,000=7{,}552$ s). (3) Le fichier fait $126\\,806$ caractères utiles, et $126\\,806\\bmod4=2$ : il manque 2 caractères de padding, c'est-à-dire \\texttt{==}. Le décodage donne $95\\,104$ octets, soit $47\\,552$ échantillons : le fichier a été écrit sans padding (certaines bibliothèques le font)."""),],
    questions=[
        dict(id="Q1", enonce="Décoder \\texttt{data\\_02.txt} en un vecteur d'entiers 16 bits. Quelle est la durée du signal ?",
             coup_de_pouce="L'énoncé donne la fréquence d'échantillonnage (24 kHz) et le format (16 bits). \\texttt{np.frombuffer(octets, np.int16)} interprète des octets comme des entiers.",
             correction="$N=181\\,248$ échantillons, durée $181\\,248/24\\,000=7{,}552$ s.",
             solution=[dict(titre="Code et vérification", texte="""\\begin{verbatim}
x = decode_base64_int16("data_02.txt")      # voir am_utils.py
print(x.size / 24000)                       # 7.552 s
print(x.min(), x.max(), x.mean())           # -13137 14316 -0.1
\\end{verbatim}
La moyenne quasi nulle est attendue : un signal audio modulé n'a pas de composante continue.""")]),
        dict(id="Q2", enonce="Décoder \\texttt{data\\_02\\_fr.txt}. Que constate-t-on sur le nombre d'octets ? Que décider ?",
             coup_de_pouce="Après \\texttt{b64decode}, comparer \\texttt{len(donnees) \\% 2} à zéro. Que peut-on faire d'un octet de trop ?",
             correction="177\\,879 octets (impair) : on ignore le dernier octet, d'où $88\\,939$ échantillons ($3{,}706$ s).",
             solution=[dict(titre="Décision documentée", texte="Un dernier octet isolé ne peut former un échantillon de 16 bits : le fichier est tronqué ou mal écrit. Supprimer ce seul octet perd moins de $1/177\\,879$ des données et n'altère pas le reste (les échantillons précédents sont intacts car on compte depuis le début). {\\bf Il faut le signaler dans le compte rendu}, pas le taire.")]),
        dict(id="Q3", enonce="Décoder \\texttt{data\\_03.txt} : \\texttt{b64decode} lève une erreur. Corriger et comparer au CSV \\texttt{data\\_03.csv}.",
             coup_de_pouce="Message : \\texttt{Incorrect padding}. Combien de caractères y a-t-il modulo 4 ?",
             correction="Rétablir \\texttt{==}. Le décodage donne $47\\,552$ échantillons ($0{,}297$ s), {\\bf identiques} aux $47\\,552$ premiers échantillons du CSV.",
             solution=[dict(titre="Constat", texte="\\texttt{np.array\\_equal(xt, x\\_csv[:xt.size])} renvoie \\texttt{True} : le fichier texte est le {\\bf début} du CSV, dont la durée est 2 s à 160 kHz (320\\,000 points). Le sujet décrit \\texttt{data\\_03.txt} comme « un ensemble de signaux » : si l'on veut les 2 s, il faut utiliser le CSV. À signaler à l'équipe pédagogique.")]),
    ],
)

# ============================================================== TD02 / EX01
EX["blocam_td02_ex01_spectre_signal_am"] = dict(
    id="blocam_td02_ex01", intitule="Spectre d'un signal modulé en amplitude et indice de modulation",
    td="blocam_td02", facultatif=False, seance=2, cours_rattache=["onip.fft", "onip.modulation_amplitude"],
    metadonnees=META("70 min", 3),
    enonce_intro="""On exploite \\texttt{data\\_01.csv}, lu à l'exercice précédent. Le GBF produit $s(t)=(1+K\\,m(t))\\,A_p\\sin(2\\pi f_pt)$. À partir du spectre, déterminer la fréquence de la porteuse, celle de la modulante et l'{\\bf indice de modulation}, puis le confirmer par une seconde méthode indépendante.""",
    prerequis=[dict(titre="FFT", texte="\\texttt{np.fft.fft}, \\texttt{fftfreq}, résolution $1/(NT_e)$, amplitude de raie $\\propto N$ (Bloc 1, séance 3)."),
               dict(titre="Moindres carrés", texte="Régression linéaire (Bloc 1, séance 1).")],
    objectifs_pedagogiques_etudiants=[
        dict(titre="Spectre calibré", texte="Normaliser la FFT pour lire directement l'amplitude des raies en volts."),
        dict(titre="Deux méthodes, un résultat", texte="Obtenir $m$ par le spectre et par l'enveloppe, et expliquer un éventuel désaccord."),
    ],
    objectifs_pedagogiques_enseignants=[dict(titre="Le piège de l'enveloppe", texte="La méthode « lire $V_{\\max}$ et $V_{\\min}$ sur le graphe » est classique mais fragile : avec bruit et quantification de $0{,}04$ V, elle sous- ou sur-estime $m$ de 10 à 15 \\%. Le script présente volontairement trois estimations de l'enveloppe pour que les étudiants voient la différence entre une méthode correcte et une méthode biaisée.")],
    point_cours=[
        dict(titre="Spectre d'un signal AM", texte="Pour $m(t)=\\cos(2\\pi f_mt)$ : $s(t)=A_p\\sin(\\omega_pt)+\\dfrac{KA_p}{2}\\big[\\sin((\\omega_p+\\omega_m)t)+\\sin((\\omega_p-\\omega_m)t)\\big]$. Trois raies : $f_p$ (amplitude $A_p$) et $f_p\\pm f_m$ (amplitude $KA_p/2$ chacune)."),
        dict(titre="Indice de modulation", texte="$m_{\\rm idx}=2A_{\\rm lat}/A_p$ (spectre) $=(E_{\\max}-E_{\\min})/(E_{\\max}+E_{\\min})$ (enveloppe). Si $m_{\\rm idx}>1$ : surmodulation, l'enveloppe change de signe et un détecteur d'enveloppe est faux."),
        dict(titre="Échantillonnage cohérent", texte="Si la fenêtre contient un nombre {\\bf entier} de périodes de chaque composante, chaque raie tombe exactement sur un point de la grille de la FFT et il n'y a pas de fuite. Ici $f_p/\\Delta f=320{,}00$ et $f_m/\\Delta f=64{,}01$ : c'est le cas."),
    ],
    accroche_point_cours_essentiel=[dict(duree_introduction="5 min", titre="Lire un spectre comme un technicien de l'émission",
        question_d_accroche="Sur le spectre, trois raies. Laquelle contient l'information ? Laquelle ne sert qu'à transporter ?",
        texte="{\\bf L'information est dans les raies latérales, la porteuse ne fait que « porter ».} La hauteur relative des raies latérales mesure la profondeur de modulation : $m_{\\rm idx}=2A_{\\rm lat}/A_p$.")],
    outils_mathematiques=[
        dict(titre="Produit de sinusoïdes", texte="$\\sin a\\,\\cos b=\\tfrac12[\\sin(a+b)+\\sin(a-b)]$ : multiplier la porteuse par la modulante {\\bf translate} le spectre de la modulante autour de $\\pm f_p$."),
        dict(titre="Ajustement linéaire d'une enveloppe sinusoïdale", texte="$E(t)=a_0+a_1\\cos\\omega_mt+b_1\\sin\\omega_mt$ est linéaire en $(a_0,a_1,b_1)$ : moindres carrés \\texttt{np.linalg.lstsq}. Alors $A_p=a_0$ et $m_{\\rm idx}=\\sqrt{a_1^2+b_1^2}/a_0$."),
    ],
    outils_informatiques=[dict(titre="Spectre calibré", texte="""\\begin{verbatim}
spectrum = np.fft.rfft(x * w)
amp = np.abs(spectrum) / (w.sum() / 2)    # amplitude d'une sinusoide
amp[0] /= 2                               # continu : pas de facteur 2
f = np.fft.rfftfreq(N, 1 / fe)
\\end{verbatim}
Le facteur $2/N$ vient de ce qu'une sinusoïde réelle se répartit sur $+f$ et $-f$ (amplitude $AN/2$ chacune). La composante continue ($k=0$) n'a pas de partenaire symétrique.""")],
    algorithmes=[dict(titre="Interpolation parabolique d'un pic", texte="Si le pic n'est pas exactement sur un point de la grille, on ajuste une parabole sur le logarithme de l'amplitude aux points $k-1,k,k+1$ : $\\delta=\\tfrac12\\dfrac{a-c}{a-2b+c}$, position $f_k+\\delta\\Delta f$. Cela améliore la précision de position d'un facteur $\\sim10$ par rapport à $\\Delta f$.")],
    validation_resultats=[dict(titre="Contrôles", texte="(i) $f_p=2000{,}0$ Hz, $f_m=400{,}0$ Hz ; (ii) $A_p=0{,}4978$ V, raies latérales $0{,}1249$ et $0{,}1247$ V (égales : modulation symétrique) ; (iii) $m_{\\rm idx}=0{,}501$ par le spectre et $0{,}501$ par l'ajustement de l'enveloppe, soit $0{,}1\\,\\%$ d'écart ; (iv) la composante continue ($0{,}0142$ V) est le décalage de zéro de l'instrument.")],
    interpretation_physique=[dict(titre="Un indice de 0,50", texte="L'amplitude de la porteuse oscille entre $A_p(1-m)=0{,}25$ V et $A_p(1+m)=0{,}75$ V. L'indice trouvé correspond à une modulation de profondeur 50 \\% (la valeur affichée sur un GBF) sans avoir été donné par l'énoncé : c'est une {\\bf mesure}.")],
    difficultes_numeriques=[dict(titre="Les extrema sont biaisés", texte="Le minimum et le maximum d'un signal bruité sont toujours biaisés vers l'extérieur. Avec une enveloppe I/Q, $E_{\\max}=0{,}770$ V et $E_{\\min}=0{,}226$ V donnent $m=0{,}546$ ({\\bf +9 \\%}). Le maximum de blocs de 25 points donne $0{,}429$ ($-14\\,\\%$) car l'enveloppe varie pendant le bloc. Seul l'ajustement moyenne le bruit.")],
    liens_autres_disciplines=[dict(discipline="Radiodiffusion", texte="La radio AM utilise exactement ce schéma (porteuse en kHz ou MHz, voix de bande passante $\\sim5$ kHz)."),
        dict(discipline="Optique", texte="La modulation d'intensité d'un laser par une onde sinusoïdale produit les mêmes raies latérales : c'est la base de la détection hétérodyne.")],
    remarques_pedagogiques_ecueils_classiques=[
        dict(titre="Oublier la normalisation", texte="\\texttt{np.abs(np.fft.fft(x))} donne $AN/2=0{,}4978\\times4000/2=995{,}6$ pour la porteuse et non $0{,}4978$ V : le spectre doit être divisé par $N/2$."),
        dict(titre="Lire $m$ sur le graphe temporel", texte="Faire constater que $V_{\\max}=0{,}80$ V et $V_{\\min}$ à lire sont difficiles à estimer à l'œil sur 4000 points quantifiés."),
        dict(titre="Confondre $f_p\\pm f_m$ avec $f_m$", texte="Les raies sont à $1600$ et $2400$ Hz, la modulante est à $(2400-1600)/2=400$ Hz.")],
    remarques_pedagogiques_conseils_animation=[dict(titre="Demander la prédiction", texte="Avant de calculer la FFT, faire prédire aux binômes le nombre et les positions des raies d'un signal $(1+K\\cos\\omega_mt)\\sin\\omega_pt$.")],
    bilan=[dict(titre="À retenir", texte="Le spectre d'un signal AM contient la porteuse et deux bandes latérales ; l'indice de modulation se lit sur leur rapport d'amplitude, $m_{\\rm idx}=2A_{\\rm lat}/A_p$ ; toute estimation par extrema est biaisée en présence de bruit.")],
    exercices_approfondissement=[
        dict(niveau="master", titre="Bruit de quantification et SNR de data\\_01",
             enonce="On ajuste par moindres carrés le modèle {continu + trois sinusoïdes à $2000$, $1600$ et $2400$ Hz} sur \\texttt{data\\_01}. (1) Que vaut l'écart-type du résidu ? (2) Comparer au bruit de quantification théorique $q/\\sqrt{12}$ avec $q=0{,}04$ V. (3) Le résidu est-il un bruit blanc ? (4) En déduire le rapport signal sur bruit.",
             correction="""(1) Résidu rms $=0{,}0254$ V. (2) $q/\\sqrt{12}=0{,}0115$ V : le résidu est $2{,}2$ fois plus grand ; la quantification seule n'explique donc pas le bruit : il y a du bruit analogique additionnel de rms $\\sqrt{0{,}0254^2-0{,}0115^2}=0{,}0226$ V. (3) L'autocorrélation du résidu au décalage 1 vaut $0{,}03$ : proche de zéro, compatible avec un bruit blanc. (4) La puissance du signal ajusté vaut $0{,}3733^2$ V$^2$ (rms $0{,}3733$ V) : $\\mathrm{SNR}=20\\log_{10}(0{,}3733/0{,}0254)=23{,}4$ dB. {\\bf Réserve} : l'hypothèse d'erreur de quantification uniforme et indépendante du signal est valide quand le signal balaie de nombreux niveaux ; ici 39 niveaux seulement, l'approximation est acceptable mais pas parfaite."""),
        dict(niveau="master", titre="Fuite spectrale si la fenêtre n'est pas cohérente",
             enonce="Si l'oscilloscope avait enregistré 4032 points au lieu de 4000 (durée $0{,}16128$ s), que deviendrait l'amplitude lue pour la porteuse ? Quel remède ?",
             correction="""La fenêtre contiendrait $f_pNT_e=2000\\times0{,}16128=322{,}56$ périodes : la porteuse tombe à $0{,}44$ bin de l'entier le plus proche. Simulation sur une sinusoïde d'amplitude $0{,}5$ V : la raie lue vaut $0{,}71\\times0{,}5$ en fenêtre rectangulaire (perte de $29\\,\\%$) et $0{,}881\\times0{,}5$ en fenêtre de Hann (perte de $12\\,\\%$) ; l'énergie perdue est répartie sur les raies voisines (fuite spectrale). Remèdes : choisir une durée contenant un nombre entier de périodes quand on le peut ; sinon fenêtre de Hann avec normalisation par $\\sum w/2$, et interpolation parabolique du pic (position et amplitude). Compromis : Hann élargit le lobe principal (résolution)."""),
        ],
    questions=[
        dict(id="Q1", enonce="Calculer le spectre d'amplitude de \\texttt{data\\_01} (calibré en volts) et l'afficher entre 0 et 4 kHz avec des axes légendés.",
             coup_de_pouce="\\texttt{np.fft.rfft} pour un signal réel. Pour lire directement l'amplitude, diviser par $N/2$ (sauf la composante continue). L'axe des fréquences : \\texttt{np.fft.rfftfreq(N, Te)}.",
             correction="Trois raies à $2000$, $1600$ et $2400$ Hz de $0{,}498$, $0{,}125$ et $0{,}125$ V ; résolution $6{,}25$ Hz.",
             solution=[dict(titre="Lecture", texte="La porteuse est la plus grande raie hors continu. Les deux raies latérales sont symétriques de part et d'autre : $2000\\pm400$ Hz, donc $f_m=400$ Hz. Pas d'autre raie notable : le fond est à moins de $0{,}005$ V (bruit).")]),
        dict(id="Q2", enonce="Déterminer l'indice de modulation à partir du spectre.",
             coup_de_pouce="Exprimer l'amplitude d'une raie latérale en fonction de $K$ et $A_p$ en développant $(1+K\\cos\\omega_mt)\\sin\\omega_pt$.",
             correction="$m_{\\rm idx}=2\\times\\tfrac12(0{,}1249+0{,}1247)/0{,}4978=0{,}501$.",
             solution=[dict(titre="Démonstration", texte="$\\cos\\omega_mt\\sin\\omega_pt=\\tfrac12[\\sin(\\omega_p+\\omega_m)t+\\sin(\\omega_p-\\omega_m)t]$ donc chaque raie latérale vaut $KA_p/2$ et $m_{\\rm idx}=2A_{\\rm lat}/A_p$. Application numérique avec la moyenne des deux raies : $0{,}501$. {\\bf Précision} : les amplitudes sont lues à $\\pm0{,}003$ V près (plancher de bruit), soit $\\Delta m/m\\approx2\\,\\%$.")]),
        dict(id="Q3", enonce="Retrouver $m_{\\rm idx}$ par l'enveloppe temporelle. Comparer au résultat du spectre et expliquer les écarts éventuels.",
             coup_de_pouce="Trois approches : (a) maximum par bloc ; (b) module de $I+jQ$ après démodulation ; (c) ajustement de $E(t)$ sur $1,\\cos,\\sin$ à $f_m$. Lesquelles sont biaisées par le bruit ?",
             correction="(a) $0{,}429$ ; (b) $0{,}546$ (extrema) ; (c) $0{,}501$ (ajustement).",
             solution=[dict(titre="Interprétation des écarts", texte="""(a) Sur un bloc de 25 points (1 ms) l'enveloppe varie ; le maximum retient le bord haut du bloc, donc surestime le minimum de l'enveloppe : $m$ sous-estimé de 14 \\%. (b) Les extrema d'une enveloppe bruitée sont biaisés vers l'extérieur ($E_{\\max}$ trop grand, $E_{\\min}$ trop petit) : $m$ surestimé de 9 \\%. (c) L'ajustement par moindres carrés utilise les 3500 points de l'enveloppe et moyenne le bruit : $m=0{,}501$, soit $0{,}1\\,\\%$ du résultat spectral. {\\bf Leçon} : pour estimer un paramètre, ajuster un modèle plutôt que lire des extrema.""")]),
        dict(id="Q4", enonce="Vérifier que la fenêtre d'observation contient un nombre entier de périodes de la porteuse et de la modulante. Quelle conséquence sur le spectre ?",
             coup_de_pouce="Calculer $f_p/\\Delta f$ et $f_m/\\Delta f$.",
             correction="$f_p/\\Delta f=320{,}00$ ; $f_m/\\Delta f=64{,}01$ : entiers aux arrondis près.",
             solution=[dict(titre="Conséquence", texte="Chaque raie est une raie fine unique de la FFT : les amplitudes lues sont exactes et il n'y a pas de fuite vers les bins voisins ; on mesure d'ailleurs des voisins à $0{,}004$ V (niveau de bruit). Si ce n'était pas le cas, on perdrait jusqu'à 36 \\% de l'amplitude en fenêtre rectangulaire.")]),
    ],
)
