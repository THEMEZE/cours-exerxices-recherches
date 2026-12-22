# -*- coding: utf-8 -*-
"""
Banque de QCM du Bloc 1 (ONIP, IOGS).

Chaque proposition peut porter ``v`` : un fragment de code Python qui doit définir ``RESULT``
(booléen) = vérité de la proposition. Le constructeur EXÉCUTE ces fragments et refuse d'écrire
le YAML si l'un d'eux contredit le champ ``ok`` : la vérité d'une réponse n'est donc pas
seulement affirmée, elle est contrôlée. Les propositions conceptuelles sans code ont ``v=None``.

Niveaux : 1 connaissance, 2 compréhension, 3 application directe, 4 raisonnement mathématique,
5 analyse de code, 6 débogage, 7 difficile / transversal.
"""
Q = []


def q(id_, theme, niveau, typ, notion, prereq, source, enonce, props, corrige, code=None, diff=None):
    Q.append(dict(id=id_, theme=theme, niveau=niveau, type=typ, notion=notion, prerequis=prereq,
                  source=source, enonce=enonce, code=code, props=props, corrige=corrige,
                  difficulte=diff or min(niveau, 5)))


def P(texte, ok, expl, v=None):
    return dict(texte=texte, ok=ok, explication=expl, v=v)


T1, T2, T3, T4, T5, T6, T7 = ("syntaxe_typage", "listes_fonctions", "numpy_tableaux",
                             "signal_fft", "algorithmes", "ajustement", "physique_transversal")
ORIG = "QCM officiel IOGS (PDF), "

# ================================================================== SYNTAXE / TYPAGE
q("b1q001", T1, 1, "unique", "Affectation et multiplication", [], ORIG + "QCM 01",
  r"Que vaut \texttt{p} à la fin de l'exécution de ce code ?",
  [P("27", False, "Juxtapose les chiffres de a et de b : confusion avec l'écriture décimale ; Python n'a pas de concaténation numérique.", "a=2;b=7;p=a*b\nRESULT = (p == 27)"),
   P("14", True, r"L'opérateur \texttt{*} multiplie : $2\times7=14$.", "a=2;b=7;p=a*b\nRESULT = (p == 14)"),
   P("9", False, "C'est la somme a + b : confusion d'opérateur.", "a=2;b=7;p=a*b\nRESULT = (p == 9)")],
  r"\texttt{p = a * b} calcule le produit des deux entiers : \texttt{p} vaut 14.",
  code="a = 2\nb = 7\np = a * b")

q("b1q002", T1, 2, "multiple", "Affichage d'une variable", ["b1q001"], ORIG + "QCM 02 (guillemets typographiques remplacés par des guillemets droits)",
  r"Avec \texttt{p = 14}, quelle(s) syntaxe(s) permettent d'afficher la {\bf valeur} de la variable \texttt{p} ?",
  [P("print('p')", False, "Affiche le caractère p : un texte entre guillemets est une chaîne littérale, pas la variable.", "RESULT = (out(\"p=14\\nprint('p')\") == '14')"),
   P("print(f'p = {p}')", True, "Chaîne formatée : ce qui est entre accolades est remplacé par la valeur de la variable ; affiche p = 14.", "RESULT = (out(\"p=14\\nprint(f'p = {p}')\") == 'p = 14')"),
   P("print(p)", True, "Affichage standard de la valeur : 14.", "RESULT = (out('p=14\\nprint(p)') == '14')")],
  r"Seul le nom de variable, sans guillemets (\texttt{print(p)}) ou dans une chaîne formatée avec \texttt{f'...\{p\}'}, donne accès à la valeur. Remarque : le PDF d'origine utilisait des guillemets typographiques, qui provoqueraient une \texttt{SyntaxError}.",
  code="p = 14")

q("b1q003", T7, 5, "unique", "Échantillonnage insuffisant (repliement) et lisibilité du code", ["b1q001"], ORIG + "QCM 03",
  r"Que peut-on dire de ce code ? (Le signal doit être une sinusoïde de fréquence 3000 Hz et d'amplitude 10.)",
  [P("Ce code ne s'exécute pas", False, "Il s'exécute sans erreur : toutes les fonctions existent et les tailles sont compatibles.", "import numpy as np\nA=np.linspace(0,1,101);b=3000;C=10;d=C*np.sin(b*2*np.pi*A)\nRESULT = False"),
   P("Les noms des variables sont bien choisis", False, "A, b, C, d ne disent rien (PEP 8 : noms explicites, en minuscules) ; \\texttt{time}, \\texttt{frequency}, \\texttt{amplitude} seraient bien plus lisibles.", None),
   P("Ce code donne un résultat faux", True, "Le vecteur temps a 101 points sur 1 s : $f_e=100$ Hz, très inférieure à $2\\times3000$ Hz. Comme 3000 est multiple de $f_e$, tous les échantillons valent $\\sin(60\\pi k)=0$ : le signal est nul à $3\\times10^{-11}$ près au lieu d'avoir pour amplitude 10.", "import numpy as np\nA=np.linspace(0,1,101);d=10*np.sin(3000*2*np.pi*A)\nRESULT = bool(np.abs(d).max() < 1e-9)")],
  r"Le critère de Shannon ($f_e>2f$) est violé : $f_e=100$ Hz pour un signal de 3000 Hz. Aucune erreur n'est signalée : c'est un {\bf résultat faux silencieux}. Les noms de variables sont par ailleurs mal choisis.",
  code="A = np.linspace(0, 1, 101)\nb = 3000\nC = 10\nd = C * np.sin(b * 2 * np.pi * A)", diff=4)

q("b1q004", T1, 2, "unique", "Types et promotion", [], ORIG + "QCM 11",
  r"Quel est le type de la variable \texttt{z} ?",
  [P("Entier", False, "Le résultat d'un produit d'un entier et d'un flottant est un flottant.", "a='6';n=4;c=1.6;z=c*n\nRESULT = isinstance(z, int)"),
   P("Réel (flottant)", True, "$1{,}6\\times4=6{,}4$ : un flottant (\\texttt{float}). La chaîne \\texttt{a} n'intervient pas.", "a='6';n=4;c=1.6;z=c*n\nRESULT = isinstance(z, float)"),
   P("Caractère", False, "z n'est pas calculé à partir de la chaîne a.", "a='6';n=4;c=1.6;z=c*n\nRESULT = isinstance(z, str)")],
  r"\texttt{z = c * n} avec \texttt{c = 1.6} (\texttt{float}) et \texttt{n = 4} (\texttt{int}) donne un \texttt{float} : \texttt{6.4}.",
  code='a = "6"\nn = 4\nc = 1.6\nz = c * n')

q("b1q005", T1, 3, "unique", "Répétition d'une chaîne", ["b1q004"], ORIG + "QCM 12 (propositions reformulées)",
  r"Que donne l'affichage de \texttt{res} ?",
  [P("6666", True, "\\texttt{n * a} avec une chaîne répète la chaîne 4 fois : '6666'.", "a='6';n=4;res=n*a\nRESULT = (res == '6666')"),
   P("24", False, "Calcul numérique $6\\times4$ : faux, \\texttt{a} est une chaîne, pas un nombre.", "a='6';n=4;res=n*a\nRESULT = (res == 24)"),
   P("Une erreur de type (TypeError)", False, "Multiplier une chaîne par un entier est légal en Python (répétition).", "a='6';n=4\ntry:\n    res=n*a\n    RESULT = False\nexcept TypeError:\n    RESULT = True")],
  r"L'opérateur \texttt{*} entre un entier et une chaîne est la répétition : \texttt{4 * '6'} vaut \texttt{'6666'}, de type \texttt{str}.",
  code='a = "6"\nn = 4\nres = n * a')

q("b1q006", T1, 3, "unique", "Division entière et division réelle", [], ORIG + "QCM 21",
  r"Quelle est la réponse correcte ?",
  [P("c = 0 / d = 0", False, "d = a / 5 est une division réelle : 0.8, pas 0.", "a=4;c=a//5;d=a/5\nRESULT = (c==0 and d==0)"),
   P("c = 0.8 / d = 0.8", False, "c = a // 5 est la division entière (quotient) : 0.", "a=4;c=a//5;d=a/5\nRESULT = (c==0.8 and d==0.8)"),
   P("c = 0 / d = 0.8", True, "\\texttt{//} : quotient entier, \\texttt{/} : division réelle.", "a=4;c=a//5;d=a/5\nRESULT = (c==0 and d==0.8)")],
  r"\texttt{4 // 5 = 0} (quotient de la division euclidienne) et \texttt{4 / 5 = 0.8}.",
  code="a = 4\nc = a // 5\nd = a / 5")

q("b1q007", T1, 3, "unique", "Structure conditionnelle et indentation", [], ORIG + "QCM 22",
  r"Quelle affirmation est correcte ?",
  [P("Les indentations sont inutiles", False, "En Python l'indentation {\\bf délimite} les blocs : sans elle, erreur de syntaxe ou logique différente.", None),
   P("Ce code affiche : 21", True, "$a=7$ : \\texttt{a <= 3} faux, \\texttt{a <= 10} vrai : \\texttt{print(3*a)} affiche 21.", "a=7\nif a<=3:\n    r=2*a\nelif a<=10:\n    r=3*a\nelse:\n    r=4*a\nRESULT = (r == 21)"),
   P("Les nombres négatifs ne sont pas traités", False, "Un nombre négatif est $\\le3$ : il est traité par la première branche (\\texttt{2*a}).", "a=-5\nif a<=3:\n    r=2*a\nelif a<=10:\n    r=3*a\nelse:\n    r=4*a\nRESULT = not (r == -10)   # 'les négatifs ne sont pas traités' est vrai ssi ce n'est PAS la branche 2*a")],
  r"Les conditions sont évaluées dans l'ordre : 7 est $>3$ et $\le10$, donc 21.",
  code="a = 7\nif a <= 3:\n    print(2 * a)\nelif a <= 10:\n    print(3 * a)\nelse:\n    print(4 * a)")

q("b1q008", T1, 3, "multiple", "Booléens", ["b1q006"], ORIG + "QCM 23",
  r"Quelles affirmations sont correctes ?",
  [P("c = False", True, "49 != 49 est faux : \\texttt{c} vaut \\texttt{False}.", "a=49;b=49;c=(a!=b)\nRESULT = (c is False)"),
   P("c est une variable entière", False, "C'est un booléen (\\texttt{bool}). Piège : \\texttt{bool} est une sous-classe de \\texttt{int} en Python, mais son type est bien \\texttt{bool}.", "a=49;b=49;c=(a!=b)\nRESULT = (type(c) is int)"),
   P("c = not True", True, "\\texttt{not True} vaut \\texttt{False} : même valeur que \\texttt{c}.", "a=49;b=49;c=(a!=b)\nRESULT = (c == (not True))")],
  r"\texttt{(a != b)} est un booléen valant \texttt{False} ; \texttt{False} et \texttt{not True} sont égaux.",
  code="a = 49\nb = 49\nc = (a != b)")

# ================================================================== LISTES / FONCTIONS / DICTIONNAIRES
q("b1q009", T2, 3, "unique", "Opérations sur les listes : * et +, découpage", [], ORIG + "QCM 31",
  r"Quel est le type de la variable \texttt{c} ?",
  [P("Une chaîne de caractères", False, "Chaque élément est une chaîne, mais le conteneur est une liste.", "a=['7','8','2','0'];b=['V','P','A','C'];c=(a*2+b*2)[1:-1]\nRESULT = isinstance(c, str)"),
   P("Une liste", True, "\\texttt{*} et \\texttt{+} répètent et concatènent des listes, le découpage \\texttt{[1:-1]} renvoie une liste.", "a=['7','8','2','0'];b=['V','P','A','C'];c=(a*2+b*2)[1:-1]\nRESULT = isinstance(c, list)"),
   P("Un entier", False, "Aucune opération ne produit un entier.", "a=['7','8','2','0'];b=['V','P','A','C'];c=(a*2+b*2)[1:-1]\nRESULT = isinstance(c, int)")],
  r"Le corrigé d'origine affichait \texttt{a*3+b*3} par erreur ; avec \texttt{a*2+b*2} comme dans l'énoncé, le type reste \texttt{list}.",
  code="a = ['7', '8', '2', '0']\nb = ['V', 'P', 'A', 'C']\nc = (a * 2 + b * 2)[1:-1]")

q("b1q010", T2, 4, "unique", "Longueur après découpage", ["b1q009"], ORIG + "QCM 32",
  r"Quelle est la taille de la liste \texttt{c} ?",
  [P("1 élément", False, "Confusion avec une liste contenant elle-même une liste.", "a=['7','8','2','0'];b=['V','P','A','C'];c=(a*2+b*2)[1:-1]\nRESULT = (len(c)==1)"),
   P("16 éléments", False, "C'est la taille de \\texttt{a*2+b*2} avant découpage ($8+8$) ; le découpage retire le premier et le dernier.", "a=['7','8','2','0'];b=['V','P','A','C'];c=(a*2+b*2)[1:-1]\nRESULT = (len(c)==16)"),
   P("14 éléments", True, "$8+8=16$ éléments, moins le premier et le dernier.", "a=['7','8','2','0'];b=['V','P','A','C'];c=(a*2+b*2)[1:-1]\nRESULT = (len(c)==14)")],
  r"\texttt{[1:-1]} retire le premier et le dernier élément : $16-2=14$.", code="a = ['7', '8', '2', '0']\nb = ['V', 'P', 'A', 'C']\nc = (a * 2 + b * 2)[1:-1]")

q("b1q011", T2, 1, "unique", "Longueur d'une liste", [], ORIG + "QCM 33",
  r"Comment obtenir la longueur de la liste \texttt{c} ?",
  [P("print(c.len())", False, "Les listes n'ont pas de méthode \\texttt{len} : \\texttt{AttributeError}.", "c=[1,2]\ntry:\n    c.len()\n    RESULT=True\nexcept AttributeError:\n    RESULT=False"),
   P("print(len(c))", True, "\\texttt{len} est une fonction native qui prend l'objet en argument.", "c=[1,2]\nRESULT = (len(c)==2)"),
   P("print(c.len)", False, "\\texttt{c.len} n'existe pas non plus (\\texttt{AttributeError}).", "c=[1,2]\ntry:\n    c.len\n    RESULT=True\nexcept AttributeError:\n    RESULT=False")],
  r"Longueur d'un conteneur : \texttt{len(objet)}.")

q("b1q012", T2, 3, "multiple", "Ajout d'un élément à une liste", ["b1q011"], ORIG + "QCM 34 (4\\up{e} proposition ajoutée)",
  r"\texttt{a = ['7', '8', '2', '0']}. Quelles instructions ajoutent un nouvel élément \texttt{'7'} après le dernier de la liste ?",
  [P("a.append('7')", True, "\\texttt{append} modifie la liste en place.", "a=['7','8','2','0'];a.append('7')\nRESULT = (a==['7','8','2','0','7'])"),
   P("a[4] = '7'", False, "\\texttt{IndexError} : on ne peut affecter qu'un indice existant (0 à 3).", "a=['7','8','2','0']\ntry:\n    a[4]='7'\n    RESULT=True\nexcept IndexError:\n    RESULT=False"),
   P("a = a + '7'", False, "\\texttt{TypeError} : on ne concatène pas une liste et une chaîne.", "a=['7','8','2','0']\ntry:\n    a=a+'7'\n    RESULT=True\nexcept TypeError:\n    RESULT=False"),
   P("a = a + ['7']", True, "Concaténation de deux listes : crée une {\\bf nouvelle} liste (l'objet initial n'est pas modifié).", "a=['7','8','2','0'];a=a+['7']\nRESULT = (a==['7','8','2','0','7'])")],
  r"Pour ajouter : \texttt{append}, ou concaténer deux {\bf listes}. Le corrigé d'origine ne retenait que \texttt{append}, alors que \texttt{a = a + ['7']} est aussi correct.")

q("b1q013", T2, 3, "unique", "Boucle for et range", [], ORIG + "QCM 35",
  r"Quelle suite de nombres affiche ce code ?",
  [P("0 1 2 3", False, "\\texttt{range(n)} s'arrête à $n-1$ : la borne est exclue.", "RESULT = (list(range(3))==[0,1,2,3])"),
   P("0 1 2", True, "\\texttt{range(3)} produit 0, 1, 2.", "RESULT = (list(range(3))==[0,1,2])"),
   P("Aucune", False, "La boucle s'exécute 3 fois.", "RESULT = (len(list(range(3)))==0)")],
  r"\texttt{range(3)} : trois valeurs, de 0 à 2.", code="for k in range(3):\n    print(k)")

q("b1q014", T2, 3, "unique", "range avec pas", ["b1q013"], ORIG + "QCM 36",
  r"Quelle suite affiche ce code ?",
  [P("1 4 7 10", False, "La borne 10 est exclue.", "RESULT = (list(range(1,10,3))==[1,4,7,10])"),
   P("1 2 3 4 5 6 7 8 9", False, "Ignore le pas de 3.", "RESULT = (list(range(1,10,3))==list(range(1,10)))"),
   P("1 4 7", True, "On part de 1, on ajoute 3 tant que la valeur est $<10$ : 1, 4, 7 (le suivant, 10, est exclu).", "RESULT = (list(range(1,10,3))==[1,4,7])")],
  r"\texttt{range(début, fin, pas)} : $1,4,7$ ; la borne de fin est exclue.", code="for k in range(1, 10, 3):\n    print(k)")

q("b1q015", T2, 5, "multiple", "Appels de fonction : arguments et types", ["b1q004"], ORIG + "QCM 41 (question reformulée : « sans erreur » au lieu de « correctement »)",
  r"Quels appels s'exécutent {\bf sans erreur} ?",
  [P("mystere(2, 5)", True, "Deux arguments numériques : renvoie $4(2+5)=28$.", "def mystere(a,b):\n    return 4*(a+b)\nRESULT = (mystere(2,5)==28)"),
   P("print(mystere('2', '4'))", True, "Les chaînes se concatènent ('24') puis sont répétées 4 fois : '24242424'. L'appel s'exécute ; seul le {\\bf sens} est inattendu. Le corrigé d'origine le classait faux : c'est ambigu.", "def mystere(a,b):\n    return 4*(a+b)\nRESULT = (mystere('2','4')=='24242424')"),
   P("mystere()", False, "\\texttt{TypeError} : deux arguments obligatoires, aucun fourni.", "def mystere(a,b):\n    return 4*(a+b)\ntry:\n    mystere()\n    RESULT=True\nexcept TypeError:\n    RESULT=False")],
  r"Python n'impose pas de type aux arguments : une fonction écrite pour des nombres s'exécute aussi sur des chaînes, avec un résultat sans rapport. Ce type d'erreur est silencieux. Seul \texttt{mystere()}, avec des arguments manquants, lève une exception.",
  code="def mystere(a, b):\n    return 4 * (a + b)", diff=4)

q("b1q016", T2, 4, "multiple", "Qualité d'une fonction", ["b1q007"], ORIG + "QCM 42 (numérotée 41 dans le PDF ; propositions reformulées)",
  r"Une fonction doit renvoyer \texttt{True} si l'entier \texttt{n} est pair et \texttt{False} s'il est impair. Quelles remarques sont fondées ?",
  [P("Le nom \\texttt{f} n'est pas explicite", True, "Un nom comme \\texttt{est\\_pair} documente l'intention (PEP 8).", None),
   P("Il manque une documentation (docstring)", True, "Une docstring précise l'argument, la valeur renvoyée et des exemples.", None),
   P("Le corps se réduit à \\texttt{return n \\% 2 == 0}, de façon équivalente", True, "\\texttt{n \\% 2 == 0} est déjà un booléen : le \\texttt{if/else} est redondant.", "def f(n):\n    if n%2==0:\n        return True\n    else:\n        return False\ndef g(n):\n    return n%2==0\nRESULT = all(f(n)==g(n) for n in range(-50,51))"),
   P("La fonction donne un résultat faux pour les entiers négatifs", False, "En Python, $-3\\%2=1$ : le reste est toujours dans $[0,2[$ ; la fonction est correcte pour tous les entiers.", "def f(n):\n    if n%2==0:\n        return True\n    else:\n        return False\nRESULT = all(f(n)==(n%2==0) for n in range(-10,11)) is False")],
  r"Les trois premières remarques portent sur la lisibilité et la concision, pas sur la justesse. La dernière est un {\bf piège} : en C, $-3\%2=-1$, mais en Python le reste a le signe du diviseur. Le PDF d'origine jugeait « le corps est mal écrit » : formulation subjective, remplacée ici par une propriété vérifiable (équivalence).",
  code="def f(n):\n    if n % 2 == 0:\n        return True\n    else:\n        return False")

q("b1q017", T2, 3, "unique", "Dictionnaires", [], ORIG + "QCM 51",
  r"Que vaut la variable \texttt{c} ?",
  [P("'g'", False, "\\texttt{d1['r']} vaut 'u' et non 'w' : on lit la valeur associée à la clef 'r'.", "d1={'x':'w','k':'s','j':'k','r':'u'};d2={'k':'n','u':'y','s':'f','w':'g'};c=d2[d1['r']]\nRESULT = (c=='g')"),
   P("'r'", False, "'r' est la clef utilisée dans \\texttt{d1}, pas une valeur de \\texttt{d2}.", "d1={'x':'w','k':'s','j':'k','r':'u'};d2={'k':'n','u':'y','s':'f','w':'g'};c=d2[d1['r']]\nRESULT = (c=='r')"),
   P("'y'", True, "\\texttt{d1['r']} $=$ 'u', puis \\texttt{d2['u']} $=$ 'y'.", "d1={'x':'w','k':'s','j':'k','r':'u'};d2={'k':'n','u':'y','s':'f','w':'g'};c=d2[d1['r']]\nRESULT = (c=='y')")],
  r"Évaluer de l'intérieur vers l'extérieur : \texttt{d1['r']} puis \texttt{d2[...]}.",
  code="d1 = {'x': 'w', 'k': 's', 'j': 'k', 'r': 'u'}\nd2 = {'k': 'n', 'u': 'y', 's': 'f', 'w': 'g'}\nc = d2[d1['r']]")

# ================================================================== NOUVELLES QUESTIONS : PYTHON PIÈGES
q("b1q101", T1, 2, "multiple", "Flottants : égalité et tolérance", ["b1q006"], "Nouvelle question",
  r"Quelles expressions valent \texttt{True} en Python ?",
  [P("0.1 + 0.2 == 0.3", False, "$0{,}1$ et $0{,}2$ ne sont pas représentables exactement en binaire : la somme vaut $0{,}30000000000000004$.", "RESULT = (0.1+0.2==0.3)"),
   P("abs(0.1 + 0.2 - 0.3) < 1e-12", True, "Comparaison avec une tolérance : la bonne pratique.", "RESULT = (abs(0.1+0.2-0.3)<1e-12)"),
   P("0.5 + 0.25 == 0.75", True, "$0{,}5=2^{-1}$, $0{,}25=2^{-2}$, $0{,}75$ sont des puissances de 2 sommées : exacts en binaire, aucune erreur d'arrondi.", "RESULT = (0.5+0.25==0.75)"),
   P("np.isclose(0.1 + 0.2, 0.3)", True, "\\texttt{isclose} teste l'égalité à des tolérances relative et absolue.", "import numpy as np\nRESULT = bool(np.isclose(0.1+0.2,0.3))")],
  r"On ne teste pas l'égalité de flottants avec \texttt{==} sauf si les valeurs sont exactement représentables. On utilise une tolérance (\texttt{abs(a-b) < eps}, \texttt{np.isclose}).", diff=3)

q("b1q102", T1, 3, "unique", "Division entière et modulo avec négatifs", ["b1q006"], "Nouvelle question",
  r"Que vaut \texttt{-7 // 2} en Python ?",
  [P("-4", True, "Python utilise la division {\\bf par défaut} (floor) : $\\lfloor-3{,}5\\rfloor=-4$, de sorte que $a=(a//b)b+a\\%b$ avec $a\\%b\\ge0$ pour $b>0$.", "RESULT = (-7//2 == -4)"),
   P("-3", False, "Résultat d'une troncature vers zéro (comportement de C) ; ce n'est pas celui de Python.", "RESULT = (-7//2 == -3)"),
   P("-3.5", False, "\\texttt{//} renvoie toujours la partie entière ; $-3{,}5$ serait \\texttt{/}.", "RESULT = (-7//2 == -3.5)"),
   P("Une erreur", False, "L'opération est définie pour tous les entiers.", "RESULT = False")],
  r"$\lfloor-3{,}5\rfloor=-4$. Cela explique pourquoi $-3\%2=1$ en Python.", diff=3)

q("b1q103", T2, 5, "multiple", "Alias et copie de listes", ["b1q012"], "Nouvelle question",
  r"Après \texttt{a = [1, 2, 3]}, \texttt{b = a}, \texttt{b.append(4)}, \texttt{c = a.copy()}, quelles expressions valent \texttt{True} ?",
  [P("a is b", True, "\\texttt{b = a} ne copie pas : \\texttt{b} et \\texttt{a} sont deux noms du {\\bf même} objet.", "a=[1,2,3];b=a;b.append(4);c=a.copy()\nRESULT = (a is b)"),
   P("len(a) == 4", True, "L'ajout via \\texttt{b} modifie l'objet partagé.", "a=[1,2,3];b=a;b.append(4);c=a.copy()\nRESULT = (len(a)==4)"),
   P("a is c", False, "\\texttt{copy()} crée un nouvel objet.", "a=[1,2,3];b=a;b.append(4);c=a.copy()\nRESULT = (a is c)"),
   P("a == c", True, "Même contenu (copie faite après l'ajout) : l'égalité de valeur est vraie bien que les objets diffèrent.", "a=[1,2,3];b=a;b.append(4);c=a.copy()\nRESULT = (a==c)")],
  r"Distinguer {\bf identité} (\texttt{is}) et {\bf égalité} (\texttt{==}). Cette confusion cause des effets de bord : c'est le défaut de \texttt{y += noise} appliqué à un tableau partagé dans l'exercice de régression.", diff=4)

q("b1q104", T2, 6, "unique", "Argument par défaut mutable", ["b1q103"], "Nouvelle question",
  r"Qu'affiche ce code ?",
  [P("[2]", False, "Suppose que la liste par défaut est recréée à chaque appel : ce n'est pas le cas.", "def add(x, l=[]):\n    l.append(x)\n    return l\nadd(1)\nRESULT = (add(2)==[2])"),
   P("[1, 2]", True, "La valeur par défaut est évaluée {\\bf une seule fois}, à la définition : la même liste sert à tous les appels.", "def add(x, l=[]):\n    l.append(x)\n    return l\nadd(1)\nRESULT = (add(2)==[1,2])"),
   P("Une erreur", False, "Syntaxe valide.", "RESULT = False"),
   P("[1]", False, "Ne tient pas compte du second appel.", "def add(x, l=[]):\n    l.append(x)\n    return l\nadd(1)\nRESULT = (add(2)==[1])")],
  r"Remède classique : \texttt{def add(x, l=None): if l is None: l = []}. Piège rencontré dans l'exercice « générer un signal » (valeur par défaut \texttt{[]}).",
  code="def add(x, l=[]):\n    l.append(x)\n    return l\n\nadd(1)\nprint(add(2))", diff=4)

# ================================================================== NUMPY / TABLEAUX
q("b1q201", T3, 3, "unique", "Axes d'un tableau", [], "Nouvelle question",
  r"Pour \texttt{A = np.array([[1, 2, 3], [4, 5, 6]])}, que vaut \texttt{A.sum(axis=0)} ?",
  [P("[5 7 9]", True, "\\texttt{axis=0} {\\bf supprime} l'axe 0 (les lignes) : on somme chaque colonne.", "import numpy as np\nA=np.array([[1,2,3],[4,5,6]])\nRESULT = bool(np.array_equal(A.sum(axis=0),[5,7,9]))"),
   P("[ 6 15]", False, "Somme des lignes : c'est \\texttt{axis=1}.", "import numpy as np\nA=np.array([[1,2,3],[4,5,6]])\nRESULT = bool(np.array_equal(A.sum(axis=0),[6,15]))"),
   P("21", False, "Somme de tous les éléments : \\texttt{A.sum()} sans argument.", "import numpy as np\nA=np.array([[1,2,3],[4,5,6]])\nRESULT = (A.sum(axis=0)==21).all()"),
   P("[[1 2 3] [4 5 6]]", False, "Le tableau lui-même.", "RESULT = False")],
  r"\texttt{axis=k} désigne l'axe qui disparaît. Forme $(2,3)\to(3,)$.", diff=3)

q("b1q202", T3, 5, "unique", "Vues et copies", ["b1q103"], "Nouvelle question",
  r"Qu'affiche ce code ?",
  [P("[0 1 2 3 4 5]", False, "Suppose que \\texttt{b} est une copie. Un découpage simple renvoie une {\\bf vue}.", "import numpy as np\na=np.arange(6);b=a[1:4];b[0]=99\nRESULT = bool(np.array_equal(a,[0,1,2,3,4,5]))"),
   P("[ 0 99  2  3  4  5]", True, "\\texttt{a[1:4]} partage la mémoire de \\texttt{a} : modifier \\texttt{b} modifie \\texttt{a}.", "import numpy as np\na=np.arange(6);b=a[1:4];b[0]=99\nRESULT = bool(np.array_equal(a,[0,99,2,3,4,5]))"),
   P("[ 0 99 99 99  4  5]", False, "Une seule case est modifiée.", "import numpy as np\na=np.arange(6);b=a[1:4];b[0]=99\nRESULT = bool(np.array_equal(a,[0,99,99,99,4,5]))"),
   P("Une erreur", False, "Aucune erreur.", "RESULT = False")],
  r"Découpage simple $\Rightarrow$ vue ; indexation par liste ou masque $\Rightarrow$ copie ; \texttt{.copy()} force une copie. Même mécanisme d'effet de bord que \texttt{y += noise}.",
  code="a = np.arange(6)\nb = a[1:4]\nb[0] = 99\nprint(a)", diff=4)

q("b1q203", T3, 4, "unique", "Diffusion (broadcasting)", ["b1q201"], "Nouvelle question",
  r"\texttt{x} est de forme $(3,1)$ et \texttt{y} de forme $(1,4)$. Quelle est la forme de \texttt{x + y} ?",
  [P("(3, 4)", True, "Chaque axe de taille 1 est dupliqué : $3\\times4$ (c'est le principe de \\texttt{meshgrid} implicite).", "import numpy as np\nRESULT = ((np.zeros((3,1))+np.zeros((1,4))).shape==(3,4))"),
   P("(4, 3)", False, "Inverse l'ordre des axes.", "import numpy as np\nRESULT = ((np.zeros((3,1))+np.zeros((1,4))).shape==(4,3))"),
   P("(3, 1)", False, "La forme de \\texttt{x} seulement.", "RESULT = False"),
   P("Une erreur de dimensions", False, "Les formes sont compatibles : chaque axe est égal ou vaut 1.", "import numpy as np\ntry:\n    np.zeros((3,1))+np.zeros((1,4))\n    RESULT = False\nexcept ValueError:\n    RESULT = True")],
  r"Règle : on aligne les formes par la droite ; deux axes sont compatibles s'ils sont égaux ou si l'un vaut 1.", diff=4)

q("b1q204", T3, 5, "unique", "Conversion de type à l'affectation", ["b1q004"], "Nouvelle question",
  r"Qu'affiche ce code ?",
  [P("[2.7 2.  3. ]", False, "Un tableau d'entiers ne devient pas flottant à l'affectation.", "import numpy as np\na=np.array([1,2,3]);a[0]=2.7\nRESULT = (a[0]==2.7)"),
   P("[2 2 3]", True, "Le \\texttt{dtype} du tableau reste \\texttt{int} : \\texttt{2.7} est {\\bf tronqué} à 2.", "import numpy as np\na=np.array([1,2,3]);a[0]=2.7\nRESULT = bool(np.array_equal(a,[2,2,3]))"),
   P("[3 2 3]", False, "Pas d'arrondi au plus proche : troncature vers zéro.", "import numpy as np\na=np.array([1,2,3]);a[0]=2.7\nRESULT = (a[0]==3)"),
   P("Une erreur", False, "Aucune erreur n'est levée : le piège est silencieux.", "RESULT = False")],
  r"Même mécanisme que \texttt{A[:, -1] = A[:, -1] / 3} sur un tableau d'entiers dans l'exercice sur les matrices : la valeur $2/3$ devient 0. Remède : \texttt{A = A.astype(float)} avant l'opération.",
  code="a = np.array([1, 2, 3])\na[0] = 2.7\nprint(a)", diff=4)

q("b1q205", T3, 3, "unique", "Meshgrid", ["b1q203"], "Nouvelle question",
  r"Avec \texttt{X, Y = np.meshgrid(np.arange(3), np.arange(2))}, que valent la forme de \texttt{X} et \texttt{X[1, 2]} ?",
  [P("(2, 3) et 2", True, "$n_y=2$ lignes, $n_x=3$ colonnes : \\texttt{X[i, j] = j}, donc \\texttt{X[1, 2] = 2}.", "import numpy as np\nX,Y=np.meshgrid(np.arange(3),np.arange(2))\nRESULT = (X.shape==(2,3) and X[1,2]==2)"),
   P("(3, 2) et 1", False, "Inverse lignes et colonnes (ce serait \\texttt{indexing='ij'}).", "import numpy as np\nX,Y=np.meshgrid(np.arange(3),np.arange(2))\nRESULT = (X.shape==(3,2))"),
   P("(2, 3) et 1", False, "Bonne forme, mais \\texttt{X[i, j]} contient l'abscisse $j=2$, pas $i=1$.", "import numpy as np\nX,Y=np.meshgrid(np.arange(3),np.arange(2))\nRESULT = (X.shape==(2,3) and X[1,2]==1)"),
   P("(6,) et 2", False, "Les tableaux gardent leur structure 2D.", "RESULT = False")],
  r"Par défaut (\texttt{indexing='xy'}) : \texttt{X} varie le long des colonnes, \texttt{Y} le long des lignes ; forme $(n_y,n_x)$.", diff=3)

q("b1q206", T3, 7, "unique", "Entiers non signés dans les images", ["b1q204"], "Nouvelle question (Bloc Laser)",
  r"Une image est stockée en \texttt{uint16} (valeurs de 0 à 222). On souhaite retrancher un fond de 5. Que donne \texttt{np.array([3], dtype=np.uint16) - np.array([5], dtype=np.uint16)} ?",
  [P("[-2]", False, "Un entier non signé ne peut pas représenter de nombre négatif.", "import numpy as np\nr=np.array([3],dtype=np.uint16)-np.array([5],dtype=np.uint16)\nRESULT = (int(r[0])==-2)"),
   P("[65534]", True, "Arithmétique modulo $2^{16}$ : $3-5\\equiv65534$. Aucune erreur n'est levée.", "import numpy as np\nr=np.array([3],dtype=np.uint16)-np.array([5],dtype=np.uint16)\nRESULT = (int(r[0])==65534)"),
   P("[0]", False, "Pas de saturation : \\texttt{numpy} enroule.", "import numpy as np\nr=np.array([3],dtype=np.uint16)-np.array([5],dtype=np.uint16)\nRESULT = (int(r[0])==0)"),
   P("Une erreur", False, "Silencieux.", "RESULT = False")],
  r"Un pixel sombre devient presque blanc : le barycentre et l'ajustement sont fausssés. On convertit d'abord (\texttt{image.astype(float)}).", diff=5)

# ================================================================== SIGNAL / FFT
q("b1q301", T4, 3, "unique", "Pas d'échantillonnage", ["b1q101"], "Nouvelle question",
  r"\texttt{t = np.linspace(0, 1, 101)}. Quelle est la fréquence d'échantillonnage ?",
  [P("100 Hz", True, "101 points définissent 100 intervalles : $T_e=0{,}01$ s.", "import numpy as np\nt=np.linspace(0,1,101)\nRESULT = (abs(1/(t[1]-t[0])-100)<1e-9)"),
   P("101 Hz", False, "Confond nombre de points et nombre d'intervalles.", "import numpy as np\nt=np.linspace(0,1,101)\nRESULT = (abs(1/(t[1]-t[0])-101)<1e-9)"),
   P("10 Hz", False, "Confond $T_e$ en dixièmes de seconde.", "RESULT = False"),
   P("1 Hz", False, "C'est $1/\\text{durée}$.", "RESULT = False")],
  r"$T_e=(t_{\rm fin}-t_{\rm début})/(N-1)=0{,}01$ s donc $f_e=100$ Hz : l'erreur d'une unité sur le nombre d'intervalles est classique.", diff=3)

q("b1q302", T4, 4, "unique", "Repliement spectral", ["b1q301"], "Nouvelle question",
  r"Un signal sinusoïdal de 200 Hz est échantillonné à $f_e=300$ Hz. À quelle fréquence apparaît-il sur le spectre ?",
  [P("200 Hz", False, "Vrai seulement si $f_e>2\\times200$ Hz.", "import numpy as np\nt=np.arange(0,1,1/300);f=np.fft.rfftfreq(len(t),1/300);X=abs(np.fft.rfft(np.sin(2*np.pi*200*t)))\nRESULT = (f[X.argmax()]==200)"),
   P("100 Hz", True, "$|200-300|=100$ Hz : le signal se replie ($f>f_e/2=150$ Hz).", "import numpy as np\nt=np.arange(0,1,1/300);f=np.fft.rfftfreq(len(t),1/300);X=abs(np.fft.rfft(np.sin(2*np.pi*200*t)))\nRESULT = (f[X.argmax()]==100)"),
   P("150 Hz", False, "C'est la fréquence de Nyquist, pas une fréquence de repliement.", "import numpy as np\nt=np.arange(0,1,1/300);f=np.fft.rfftfreq(len(t),1/300);X=abs(np.fft.rfft(np.sin(2*np.pi*200*t)))\nRESULT = (f[X.argmax()]==150)"),
   P("500 Hz", False, "La somme $200+300$ ne correspond à aucune fréquence d'un spectre limité à 150 Hz.", "RESULT = False")],
  r"$f_{\rm app}=|f-nf_e|$ avec $n$ l'entier le plus proche de $f/f_e$ : $|200-300|=100$ Hz.", diff=4)

q("b1q303", T4, 7, "multiple", "Alias exact et signe", ["b1q302"], "Nouvelle question",
  r"$f_e=1000$ Hz. On compare $s_1[k]=\sin(2\pi\,300\,k/f_e)$ et $s_2[k]=\sin(2\pi\,700\,k/f_e)$. Quelles affirmations sont vraies ?",
  [P("$s_2[k]=-s_1[k]$ pour tout $k$", True, "$700=1000-300$ : $\\sin(2\\pi\\,0{,}7k)=\\sin(2\\pi k-2\\pi\\,0{,}3k)=-\\sin(2\\pi\\,0{,}3k)$.", "import numpy as np\nk=np.arange(60)\nRESULT = bool(np.allclose(np.sin(2*np.pi*700*k/1000),-np.sin(2*np.pi*300*k/1000)))"),
   P("$s_2[k]=s_1[k]$ pour tout $k$", False, "Il y a une inversion de signe (phase $\\pi$).", "import numpy as np\nk=np.arange(60)\nRESULT = bool(np.allclose(np.sin(2*np.pi*700*k/1000),np.sin(2*np.pi*300*k/1000)))"),
   P("Les deux spectres de module sont identiques", True, "Le signe change la phase, pas le module.", "import numpy as np\nk=np.arange(1000)\nA=abs(np.fft.rfft(np.sin(2*np.pi*700*k/1000)));B=abs(np.fft.rfft(np.sin(2*np.pi*300*k/1000)))\nRESULT = bool(np.allclose(A,B,atol=1e-8))"),
   P("On peut distinguer 300 Hz de 700 Hz à partir des échantillons", False, "Impossible sans connaissance a priori : d'où le filtre anti-repliement placé avant le convertisseur.", None)],
  r"Après échantillonnage, 300 et 700 Hz sont indiscernables à $f_e=1$ kHz : seul un filtre analogique {\bf avant} l'échantillonnage peut empêcher la confusion.", diff=5)

q("b1q304", T4, 3, "unique", "Résolution spectrale", ["b1q301"], "Nouvelle question",
  r"On enregistre $N=1000$ points à $f_e=5$ kHz. Quelle est la résolution fréquentielle de la FFT ?",
  [P("5 Hz", True, "$\\Delta f=f_e/N=1/(NT_e)=1/0{,}2\\ \\text{s}=5$ Hz.", "import numpy as np\nf=np.fft.rfftfreq(1000,1/5000)\nRESULT = (f[1]==5.0)"),
   P("1 Hz", False, "Il faudrait 5000 points.", "import numpy as np\nf=np.fft.rfftfreq(1000,1/5000)\nRESULT = (f[1]==1.0)"),
   P("5 kHz", False, "C'est la fréquence d'échantillonnage.", "RESULT = False"),
   P("2,5 kHz", False, "C'est la fréquence maximale, $f_e/2$.", "RESULT = False")],
  r"La résolution est l'inverse de la {\bf durée} d'observation : pour la raffiner, il faut observer plus longtemps (et non échantillonner plus vite).", diff=3)

q("b1q305", T4, 5, "unique", "Lecture d'un spectre calculé", ["b1q304"], "Nouvelle question",
  r"Qu'affiche ce code ?",
  [P("50.0", True, "Un seul pic, à la fréquence du signal (50 Hz est un multiple de la résolution 1 Hz).", "import numpy as np\nt=np.arange(0,1,1/1000);x=np.sin(2*np.pi*50*t);f=np.fft.rfftfreq(len(t),1/1000);X=abs(np.fft.rfft(x))\nRESULT = (f[X.argmax()]==50.0)"),
   P("0.0", False, "Le continu est nul : un sinus a une moyenne nulle.", "import numpy as np\nt=np.arange(0,1,1/1000);x=np.sin(2*np.pi*50*t);f=np.fft.rfftfreq(len(t),1/1000);X=abs(np.fft.rfft(x))\nRESULT = (f[X.argmax()]==0.0)"),
   P("100.0", False, "Confusion avec $2f$ (harmoniques d'un signal non sinusoïdal).", "import numpy as np\nt=np.arange(0,1,1/1000);x=np.sin(2*np.pi*50*t);f=np.fft.rfftfreq(len(t),1/1000);X=abs(np.fft.rfft(x))\nRESULT = (f[X.argmax()]==100.0)"),
   P("1000.0", False, "C'est $f_e$.", "RESULT = False")],
  r"\texttt{rfftfreq} donne les fréquences de 0 à $f_e/2$ ; \texttt{argmax} de l'amplitude repère la raie.",
  code="t = np.arange(0, 1, 1/1000)\nx = np.sin(2 * np.pi * 50 * t)\nf = np.fft.rfftfreq(len(t), 1/1000)\nX = np.abs(np.fft.rfft(x))\nprint(f[X.argmax()])", diff=4)

q("b1q306", T4, 4, "unique", "Amplitude d'une raie non normalisée", ["b1q305"], "Nouvelle question",
  r"Un signal $x[n]=3\sin(2\pi\,50\,n/f_e)$ avec $f_e=1000$ Hz et $N=200$ échantillons (50 Hz tombe sur la grille). Que vaut $\max|X_k|$ pour \texttt{X = np.fft.fft(x)} ?",
  [P("3", False, "L'amplitude du signal n'est lue directement qu'après division par $N/2$.", "import numpy as np\nn=np.arange(200);x=3*np.sin(2*np.pi*50*n/1000)\nRESULT = bool(abs(abs(np.fft.fft(x)).max()-3)<1e-6)"),
   P("300", True, "$|X_k|=AN/2=3\\times200/2=300$ aux indices $\\pm k$.", "import numpy as np\nn=np.arange(200);x=3*np.sin(2*np.pi*50*n/1000)\nRESULT = bool(abs(abs(np.fft.fft(x)).max()-300)<1e-6)"),
   P("600", False, "Oublie que la sinusoïde se répartit sur $+f$ et $-f$ (facteur 2).", "import numpy as np\nn=np.arange(200);x=3*np.sin(2*np.pi*50*n/1000)\nRESULT = bool(abs(abs(np.fft.fft(x)).max()-600)<1e-6)"),
   P("1.5", False, "Confond avec $A/2$ sans le facteur $N$.", "RESULT = False")],
  r"Un sinus réel d'amplitude $A$ donne deux raies de module $AN/2$ ; le spectre calibré s'obtient par $2|X_k|/N$.", diff=4)

q("b1q307", T4, 7, "unique", "Symétrie hermitienne et Parseval", ["b1q306"], "Nouvelle question",
  r"Pour un signal réel $x$ de $N$ points, \texttt{X = np.fft.fft(x)}. Quelle relation est toujours vraie ?",
  [P("$\\sum_n|x_n|^2=\\frac1N\\sum_k|X_k|^2$ et $X_{N-k}=\\overline{X_k}$", True, "Parseval (avec la convention de \\texttt{numpy}) et symétrie hermitienne d'un signal réel.", "import numpy as np\nx=np.random.default_rng(0).normal(size=64);X=np.fft.fft(x)\nRESULT = bool(np.isclose((x**2).sum(),(abs(X)**2).sum()/64) and np.allclose(X[1:][::-1],np.conj(X[1:])))"),
   P("$\\sum_n|x_n|^2=\\sum_k|X_k|^2$ et $X_{N-k}=X_k$", False, "Ni la normalisation ni la symétrie ne sont correctes ($X_{N-k}=X_k$ seulement pour un signal réel {\\bf pair}).", "import numpy as np\nx=np.random.default_rng(0).normal(size=64);X=np.fft.fft(x)\nRESULT = bool(np.isclose((x**2).sum(),(abs(X)**2).sum()) )"),
   P("$\\sum_n|x_n|^2=N\\sum_k|X_k|^2$ et $X_{N-k}=-X_k$", False, "Facteur $N$ inversé et symétrie impaire (propre aux signaux impairs).", "import numpy as np\nx=np.random.default_rng(0).normal(size=64);X=np.fft.fft(x)\nRESULT = bool(np.isclose((x**2).sum(),64*(abs(X)**2).sum()))"),
   P("$\\sum_n|x_n|^2=\\frac1{\\sqrt N}\\sum_k|X_k|^2$ et $X_{N-k}=\\overline{X_k}$", False, "La convention unitaire (\\texttt{norm='ortho'}) donne $\\sum|x|^2=\\sum|X|^2$ ; ici la normalisation par $1/\\sqrt N$ est fausse.", "import numpy as np\nx=np.random.default_rng(0).normal(size=64);X=np.fft.fft(x)\nRESULT = bool(np.isclose((x**2).sum(),(abs(X)**2).sum()/np.sqrt(64)))")],
  r"La symétrie hermitienne ($x$ réel) explique que l'on ne regarde que la moitié du spectre (\texttt{rfft}) ; Parseval relie énergie temporelle et spectrale.", diff=5)

q("b1q308", T4, 6, "unique", "np.arange avec pas flottant", ["b1q301"], "Nouvelle question",
  r"Combien d'éléments contient \texttt{np.arange(1, 1.3, 0.1)} ?",
  [P("3", False, "Attendu mathématiquement ($1,\\,1{,}1,\\,1{,}2$) mais pas ce que calcule Numpy.", "import numpy as np\nRESULT = (len(np.arange(1,1.3,0.1))==3)"),
   P("4", True, "\\texttt{arange} utilise $\\lceil(1{,}3-1)/0{,}1\\rceil$ ; en flottant le rapport vaut $3{,}0000000000000004$, le plafond est 4 : la borne exclue apparaît dans le résultat.", "import numpy as np\nRESULT = (len(np.arange(1,1.3,0.1))==4)"),
   P("2", False, "Aucun raisonnement n'y conduit.", "RESULT = False"),
   P("Une erreur", False, "Aucune erreur.", "RESULT = False")],
  r"Avec des pas flottants, fixer plutôt le nombre de points (\texttt{linspace}, ou \texttt{np.arange(N)*Te}).", diff=5)

# ================================================================== ALGORITHMES / COMPLEXITÉ
q("b1q401", T5, 5, "unique", "Recherche dichotomique : exécution à la main", ["b1q013"], "Dérivée du bug de binary_search (Bloc 1)",
  r"Voici une recherche dichotomique {\bf bugguée}. Que renvoie \texttt{binary\_search([2, 3, 4, 10, 40], 0, 4, 10)} ?",
  [P("3", False, "C'est la réponse attendue d'une version correcte ; la version bugguée ne l'atteint jamais.", "def bs(a,lo,hi,x):\n    if hi>=lo:\n        m=(hi+lo)//2\n        if a[m]==x: return m\n        elif a[m]>x: return bs(a,lo,m-1,x)\n        else: return bs(a,0,m-1,x)\n    return -1\nRESULT = (bs([2,3,4,10,40],0,4,10)==3)"),
   P("-1", True, "$m=2$, $a[2]=4<10$ : on devrait chercher à droite, mais l'appel \\texttt{bs(a, 0, m-1, x)} cherche à gauche ; la zone $[0,1]$ ne contient pas 10 : $-1$.", "def bs(a,lo,hi,x):\n    if hi>=lo:\n        m=(hi+lo)//2\n        if a[m]==x: return m\n        elif a[m]>x: return bs(a,lo,m-1,x)\n        else: return bs(a,0,m-1,x)\n    return -1\nRESULT = (bs([2,3,4,10,40],0,4,10)==-1)"),
   P("Une erreur de récursion infinie", False, "La zone diminue toujours : la récursion s'arrête.", "RESULT = False"),
   P("4", False, "Indice de 40, pas de 10.", "RESULT = False")],
  r"Bug silencieux : le programme répond $-1$ (valeur absente) pour une valeur présente. Si $a[m]<x$, la cible est dans $[m+1,\text{hi}]$.",
  code="def binary_search(arr, low, high, x):\n    if high >= low:\n        mid = (high + low) // 2\n        if arr[mid] == x:\n            return mid\n        elif arr[mid] > x:\n            return binary_search(arr, low, mid - 1, x)\n        else:\n            return binary_search(arr, 0, mid - 1, x)   # <-- ?\n    return -1", diff=4)

q("b1q402", T5, 4, "unique", "Complexité du tri à bulles", ["b1q013"], "Nouvelle question",
  r"Combien de comparaisons le tri à bulles (sans arrêt anticipé) effectue-t-il pour une liste de $n=100$ éléments ?",
  [P("100", False, "Complexité linéaire : fausse pour deux boucles imbriquées.", "RESULT = False"),
   P("4950", True, "$\\sum_{i=0}^{98}(99-i)=n(n-1)/2=4950$, quelle que soit la liste.", "n=100;c=0\nv=list(range(n,0,-1))\nfor i in range(n-1):\n    for j in range(n-1-i):\n        c+=1\n        if v[j]>v[j+1]: v[j],v[j+1]=v[j+1],v[j]\nRESULT = (c==4950)"),
   P("10000", False, "$n^2$ : oublie que la borne de la boucle interne diminue.", "RESULT = False"),
   P("9900", False, "$n(n-1)$ : oublie le facteur $1/2$.", "RESULT = False")],
  r"$\sum_{i=0}^{n-2}(n-1-i)=n(n-1)/2=\Theta(n^2)$ comparaisons.", diff=4)

q("b1q403", T5, 4, "unique", "Pire cas de la dichotomie", ["b1q401"], "Nouvelle question",
  r"Au pire, combien de comparaisons \texttt{arr[mid] == x} pour chercher dans une liste triée de 1000 éléments par dichotomie ?",
  [P("10", True, "$\\lfloor\\log_2 1000\\rfloor+1=9+1=10$ (la taille est au plus divisée par 2 à chaque étape).", "n=1000;lo,hi,c=0,n-1,0\nwhile lo<=hi:\n    mid=(lo+hi)//2;c+=1;lo=mid+1\nRESULT = (c==10)"),
   P("9", False, "Oublie le $+1$ : $\\lfloor\\log_2n\\rfloor$ est le nombre de divisions, pas de comparaisons.", "RESULT = False"),
   P("500", False, "Un parcours qui divise par 2 une seule fois.", "RESULT = False"),
   P("1000", False, "Recherche linéaire.", "RESULT = False")],
  r"Dichotomie : $O(\log n)$. Pour $n=10^6$ : 20 comparaisons.", diff=4)

q("b1q404", T5, 6, "unique", "Détecter l'erreur d'un tri", ["b1q402"], "Dérivée du bug de bubble_sort (Bloc 1)",
  r"Ce tri à bulles produit une liste triée {\bf dans le mauvais ordre}. Que renvoie-t-il pour \texttt{[64, 34, 25, 12]} ?",
  [P("[12, 25, 34, 64]", False, "C'est l'ordre croissant attendu : le code ne le produit pas.", "def bs(v):\n    n=len(v)\n    for i in range(n):\n        for j in range(n-i-1):\n            if v[j]<v[j+1]:\n                v[j],v[j+1]=v[j+1],v[j]\n    return v\nRESULT = (bs([64,34,25,12])==[12,25,34,64])"),
   P("[64, 34, 25, 12]", True, "La comparaison \\texttt{<} échange les couples {\\bf croissants} : la liste, déjà décroissante, ne change pas ; sur une autre liste elle serait triée par ordre décroissant.", "def bs(v):\n    n=len(v)\n    for i in range(n):\n        for j in range(n-i-1):\n            if v[j]<v[j+1]:\n                v[j],v[j+1]=v[j+1],v[j]\n    return v\nRESULT = (bs([64,34,25,12])==[64,34,25,12])"),
   P("Une erreur d'indice", False, "Les indices restent dans la plage \\texttt{[0, n-1]}.", "RESULT = False"),
   P("[]", False, "Le tri ne vide pas la liste.", "RESULT = False")],
  r"Pour trier par ordre croissant on échange quand \texttt{v[j] > v[j+1]}. Test à écrire : comparer à \texttt{sorted}.",
  code="def bubble_sort(v):\n    n = len(v)\n    for i in range(n):\n        for j in range(n - i - 1):\n            if v[j] < v[j + 1]:\n                v[j], v[j + 1] = v[j + 1], v[j]\n    return v", diff=4)

# ================================================================== AJUSTEMENT / MOINDRES CARRÉS
q("b1q501", T6, 4, "unique", "Régression linéaire exacte", ["b1q201"], "Nouvelle question",
  r"Pour les points $(0,1),(1,3),(2,5),(3,7)$, que renvoie \texttt{np.polyfit(x, y, 1)} ?",
  [P("[2. 1.]", True, "Les points sont exactement sur $y=2x+1$ : pente 2, ordonnée 1 (la pente est renvoyée en premier).", "import numpy as np\np=np.polyfit([0,1,2,3],[1,3,5,7],1)\nRESULT = bool(np.allclose(p,[2,1]))"),
   P("[1. 2.]", False, "Ordre inversé : \\texttt{polyfit} renvoie les coefficients par degré décroissant.", "import numpy as np\np=np.polyfit([0,1,2,3],[1,3,5,7],1)\nRESULT = bool(np.allclose(p,[1,2]))"),
   P("[3. 0.]", False, "Aucun calcul n'y conduit.", "RESULT = False"),
   P("[2. 0.]", False, "Oublie l'ordonnée à l'origine.", "import numpy as np\np=np.polyfit([0,1,2,3],[1,3,5,7],1)\nRESULT = bool(np.allclose(p,[2,0]))")],
  r"Moindres carrés : $a=S_{xy}/S_{xx}=10/5=2$, $b=\bar y-a\bar x=4-3=1$.", diff=4)

q("b1q502", T6, 7, "unique", "Incertitude sur la pente", ["b1q501"], "Nouvelle question (Bloc 1 régression)",
  r"20 points $x_k=\texttt{linspace}(0,10,20)$, bruit gaussien d'écart-type $\sigma=1$ sur $y$. Quel est l'écart-type de la pente ajustée ? ($S_{xx}=\sum(x_k-\bar x)^2$)",
  [P("$\\approx0{,}074$", True, "$\\sigma/\\sqrt{S_{xx}}=1/\\sqrt{184{,}2}=0{,}0737$ (vérifié par simulation : $0{,}0735$).", "import numpy as np\nx=np.linspace(0,10,20);r=1/np.sqrt(((x-x.mean())**2).sum())\nrng=np.random.default_rng(1);s=[np.polyfit(x,2.5*x-4.2+rng.normal(0,1,20),1)[0] for _ in range(20000)]\nRESULT = bool(abs(np.std(s)-r)/r<0.03 and abs(r-0.0737)<1e-3)"),
   P("$\\approx0{,}22$", False, "$\\sigma/\\sqrt n=0{,}22$ : oublie que la dispersion des $x$ ($S_{xx}$) intervient, pas le nombre de points seul.", "import numpy as np\nx=np.linspace(0,10,20);r=1/np.sqrt(((x-x.mean())**2).sum())\nRESULT = bool(abs(1/np.sqrt(20)-r)<1e-3)   # sigma/sqrt(n) n'est PAS l'écart-type de la pente"),
   P("$\\approx1$", False, "C'est l'écart-type du bruit sur chaque point, pas sur la pente.", "RESULT = False"),
   P("$\\approx0{,}0037$", False, "Divise par $S_{xx}$ au lieu de $\\sqrt{S_{xx}}$ : $1/184\\times$ ... trop petit.", "RESULT = False")],
  r"$\mathrm{Var}(a)=\sigma^2/S_{xx}$ : plus les $x$ sont dispersés, mieux la pente est connue ; doubler la plage des $x$ divise $\sigma_a$ par 2 (à nombre de points fixé).", diff=5)

q("b1q503", T6, 6, "unique", "Nombre de paramètres vu par curve_fit", ["b1q015"], "Nouvelle question (Bloc Laser)",
  r"\texttt{def f(x, a, b, c=2): return a*x + b}. On appelle \texttt{popt, pcov = curve\_fit(f, x, y)} sans \texttt{p0}. Combien de paramètres sont ajustés ?",
  [P("2", False, "Suppose que \\texttt{c}, ayant une valeur par défaut, est fixé.", "import numpy as np\nfrom scipy.optimize import curve_fit\ndef f(x,a,b,c=2): return a*x+b\npo,_=curve_fit(f,np.arange(5.),2*np.arange(5.)+1)\nRESULT = (len(po)==2)"),
   P("3", True, "\\texttt{curve\\_fit} déduit le nombre de paramètres de la {\\bf signature} : \\texttt{a}, \\texttt{b}, \\texttt{c}. Ici \\texttt{c} n'agit pas sur le résultat : la matrice de covariance est dégénérée.", "import numpy as np\nfrom scipy.optimize import curve_fit\ndef f(x,a,b,c=2): return a*x+b\npo,_=curve_fit(f,np.arange(5.),2*np.arange(5.)+1)\nRESULT = (len(po)==3)"),
   P("1", False, "Aucune règle n'y conduit.", "RESULT = False"),
   P("4", False, "\\texttt{x} est la variable, pas un paramètre.", "import numpy as np\nfrom scipy.optimize import curve_fit\ndef f(x,a,b,c=2): return a*x+b\npo,_=curve_fit(f,np.arange(5.),2*np.arange(5.)+1)\nRESULT = (len(po)==4)")],
  r"Même piège que \texttt{rayon(z, w0, M2, lam=1.3e-6)} : $\lambda$ serait ajusté en plus de $M^2$ (redondants). Solution : garder la constante hors de la signature ou fournir \texttt{p0} de la bonne longueur.", diff=5)

q("b1q504", T6, 4, "unique", "Fonction gaussienne : rayon à $1/e^2$", ["b1q201"], "Nouvelle question (Bloc Laser)",
  r"Pour $I(x)=\exp(-2x^2/w^2)$, que vaut $I(w)/I(0)$ ?",
  [P("$e^{-2}\\approx0{,}135$", True, "$-2w^2/w^2=-2$ : c'est la définition du rayon à $1/e^2$.", "import numpy as np\nRESULT = bool(abs(np.exp(-2)-0.1353)<1e-3)"),
   P("$e^{-1}\\approx0{,}368$", False, "Valeur pour $\\exp(-x^2/w^2)$ (amplitude du champ) : confusion champ/intensité.", "import numpy as np\nRESULT = bool(abs(np.exp(-1)-0.1353)<1e-3)"),
   P("$0{,}5$", False, "C'est la hauteur à mi-largeur, atteinte en $x=w\\sqrt{\\ln2/2}\\approx0{,}59w$.", "RESULT = False"),
   P("$e^{-4}\\approx0{,}018$", False, "Valeur en $x=\\sqrt2\\,w$.", "import numpy as np\nRESULT = bool(abs(np.exp(-4)-0.1353)<1e-3)")],
  r"Le facteur 2 de l'exposant vient du carré de l'amplitude $\exp(-x^2/w^2)$.", diff=4)

q("b1q505", T6, 7, "unique", "Largeur à mi-hauteur d'une gaussienne d'intensité", ["b1q504"], "Nouvelle question (Bloc Laser)",
  r"Pour $I(x)=\exp(-2x^2/w^2)$, quelle est la largeur à mi-hauteur (FWHM) ?",
  [P("$w\\sqrt{2\\ln2}\\approx1{,}177\\,w$", True, "$I=1/2\\iff2x^2/w^2=\\ln2\\iff x=w\\sqrt{\\ln2/2}$ ; la largeur totale est $2x=w\\sqrt{2\\ln2}$.", "import numpy as np\nw=1.0;x=np.linspace(0,2,200001);y=np.exp(-2*x**2/w**2)\nRESULT = bool(abs(2*x[np.argmin(abs(y-0.5))]-np.sqrt(2*np.log(2)))<1e-4)"),
   P("$2w$", False, "C'est le diamètre à $1/e^2$, pas à mi-hauteur.", "import numpy as np\nRESULT = bool(abs(2-np.sqrt(2*np.log(2)))<1e-4)"),
   P("$2w\\sqrt{\\ln2}\\approx1{,}665\\,w$", False, "FWHM de $\\exp(-x^2/w^2)$ (profil d'amplitude) : confusion champ/intensité.", "import numpy as np\nRESULT = bool(abs(2*np.sqrt(np.log(2))-np.sqrt(2*np.log(2)))<1e-4)"),
   P("$w/2$", False, "Aucun raisonnement n'y conduit.", "RESULT = False")],
  r"Utile pour initialiser $p_0$ : $w_0=\mathrm{FWHM}/\sqrt{2\ln2}$.", diff=5)

# ================================================================== PHYSIQUE TRANSVERSAL (AM, LASER)
q("b1q601", T7, 4, "unique", "Spectre d'un signal AM", ["b1q302"], "Nouvelle question (Bloc AM)",
  r"On module en amplitude une porteuse de 10 kHz par un signal de 1 kHz avec un indice $K=0{,}5$ : $s=(1+K\cos2\pi f_mt)\sin2\pi f_pt$. Où sont les raies ?",
  [P("9, 10 et 11 kHz", True, "Porteuse en $f_p$, raies latérales en $f_p\\pm f_m$.", "import numpy as np\nfe=100000;N=100000;t=np.arange(N)/fe\ns=(1+0.5*np.cos(2*np.pi*1000*t))*np.sin(2*np.pi*10000*t)\nf=np.fft.rfftfreq(N,1/fe);A=2*abs(np.fft.rfft(s))/N\nk=sorted(f[A>0.05])\nRESULT = (k==[9000.0,10000.0,11000.0])"),
   P("1 et 10 kHz", False, "Confond avec la somme de deux signaux ; la modulation n'ajoute pas de raie à $f_m$.", "import numpy as np\nfe=100000;N=100000;t=np.arange(N)/fe\ns=(1+0.5*np.cos(2*np.pi*1000*t))*np.sin(2*np.pi*10000*t)\nf=np.fft.rfftfreq(N,1/fe);A=2*abs(np.fft.rfft(s))/N\nRESULT = bool(A[1000]>0.05)"),
   P("10, 20 et 30 kHz", False, "Harmoniques de la porteuse : propres à une distorsion, pas à la modulation.", "RESULT = False"),
   P("10 kHz seulement", False, "C'est le spectre d'une porteuse non modulée.", "RESULT = False")],
  r"$\cos\omega_mt\sin\omega_pt=\tfrac12[\sin(\omega_p+\omega_m)t+\sin(\omega_p-\omega_m)t]$ : la modulation translate le spectre de la modulante autour de $\pm f_p$.", diff=4)

q("b1q602", T7, 4, "unique", "Indice de modulation", ["b1q601"], "Nouvelle question (Bloc AM)",
  r"Le spectre d'un signal AM montre une porteuse de 2 V et deux raies latérales de 0{,}5 V chacune. Quel est l'indice de modulation $m$ ?",
  [P("0{,}5", True, "Chaque raie latérale vaut $mA_p/2$, d'où $m=2\\times0{,}5/2=0{,}5$.", "import numpy as np\nfe=100000;N=100000;t=np.arange(N)/fe\ns=2*(1+0.5*np.cos(2*np.pi*1000*t))*np.sin(2*np.pi*10000*t)\nf=np.fft.rfftfreq(N,1/fe);A=2*abs(np.fft.rfft(s))/N\nRESULT = bool(abs(A[10000]-2)<1e-6 and abs(A[9000]-0.5)<1e-6)"),
   P("0{,}25", False, "Rapport raie/porteuse, sans le facteur 2.", "RESULT = False"),
   P("0{,}125", False, "Divise encore par 2 : oublie que les deux raies ont une amplitude égale à $mA_p/2$.", "RESULT = False"),
   P("1", False, "Surmodulation : l'amplitude des raies serait égale à celle de la porteuse divisée par 2 (1 V).", "RESULT = False")],
  r"$m=2A_{\rm lat}/A_p$ ; $m>1$ est une surmodulation (inversion de phase de l'enveloppe).", diff=4)

q("b1q603", T7, 7, "unique", "Démodulation synchrone et erreur de phase", ["b1q602"], "Nouvelle question (Bloc AM)",
  r"On démodule $s(t)=m(t)\sin(\omega_pt)$ en le multipliant par $2\sin(\omega_pt+\varphi)$ puis en filtrant les hautes fréquences. Pour $\varphi=\pi/3$, par quel facteur le message est-il multiplié ?",
  [P("$\\cos(\\pi/3)=0{,}5$", True, "$s\\cdot2\\sin(\\omega_pt+\\varphi)=m[\\cos\\varphi-\\cos(2\\omega_pt+\\varphi)]$ : le terme basse fréquence est $m\\cos\\varphi$.", "import numpy as np\nfs=24000;t=np.arange(24000)/fs;fc=3000\nm=np.cos(2*np.pi*5*t);s=m*np.sin(2*np.pi*fc*t)\nph=np.pi/3\nd=s*2*np.sin(2*np.pi*fc*t+ph)\nh=np.ones(240)/240\ny=np.convolve(d,h,'same')\nseg=slice(2000,-2000)\ng=np.dot(y[seg],m[seg])/np.dot(m[seg],m[seg])\nRESULT = bool(abs(g-0.5)<0.02)"),
   P("$\\sin(\\pi/3)\\approx0{,}87$", False, "Facteur de la voie en quadrature (mélange par $\\cos$).", "import numpy as np\nRESULT = bool(abs(np.sin(np.pi/3)-0.5)<0.02)"),
   P("1", False, "Valable seulement si $\\varphi=0$.", "RESULT = False"),
   P("$0$", False, "Valable pour $\\varphi=\\pi/2$ (quadrature) : le message disparaît.", "RESULT = False")],
  r"Une dérive $\varphi(t)=2\pi\,\Delta f\,t$ fait fluctuer le niveau comme $\cos\varphi(t)$ : sur \texttt{data\_02}, $\Delta f=0{,}033$ Hz suffit à éteindre progressivement le signal.", diff=5)

q("b1q604", T7, 7, "unique", "Biais du barycentre en présence d'un fond", ["b1q201"], "Nouvelle question (Bloc Laser)",
  r"Une tache gaussienne centrée en $x=100$ sur un capteur de $N=200$ colonnes (centre du capteur : $99{,}5$) reçoit un fond uniforme non nul. Le barycentre en $x$ est alors :",
  [P("tiré vers le centre du capteur (99,5)", True, "$x'=(Sx_0+cN_px\\,x_c)/(S+cN_{px})$ : le fond ajoute une moyenne pondérée vers le centre du capteur.", "import numpy as np\nx=np.arange(200);I=100*np.exp(-2*(x-100.0)**2/10**2)\nb0=(x*I).sum()/I.sum();b1=(x*(I+1)).sum()/(I+1).sum()\nRESULT = bool(abs(b1-99.5)<abs(b0-99.5))"),
   P("inchangé, car le fond est uniforme", False, "Un fond uniforme n'a pas de raison d'être inoffensif : il ajoute un poids $c$ à chaque pixel, y compris loin du faisceau.", "import numpy as np\nx=np.arange(200);I=100*np.exp(-2*(x-100.0)**2/10**2)\nb0=(x*I).sum()/I.sum();b1=(x*(I+1)).sum()/(I+1).sum()\nRESULT = bool(abs(b1-b0)<1e-9)"),
   P("tiré vers les grandes valeurs de $x$", False, "Le décalage dépend de la position relative du faisceau et du centre du capteur ; ici le centre est à gauche du faisceau.", "import numpy as np\nx=np.arange(200);I=100*np.exp(-2*(x-100.0)**2/10**2)\nb0=(x*I).sum()/I.sum();b1=(x*(I+1)).sum()/(I+1).sum()\nRESULT = bool(b1>b0)"),
   P("décalé de $c\\times N_{px}$ pixels", False, "Dimensionnellement faux : le décalage est une moyenne pondérée, pas une somme.", None)],
  r"Un fond de seulement 5 niveaux sur un faisceau de crête 171 a décalé de $8{,}1$ px le barycentre de \texttt{Profil1} ; sur \texttt{Profil5ini} (fond $\approx1{,}4$) l'erreur est de $47{,}6$ px.", diff=5)


# ================================================================== EXTENSION : NIVEAUX 1 ET 2
NEW = "Nouvelle question (extension niveaux 1-2)"

# ---------------------------------------------------------------- niveau 1 : connaissances
q("b1q701", T1, 1, "unique", "Type d'un littéral flottant", [], NEW,
  r"Quel est le type de la valeur \texttt{3.0} ?",
  [P("int", False, "Le point décimal suffit à faire un flottant, même si la partie fractionnaire est nulle.", "RESULT = (type(3.0) is int)"),
   P("float", True, "Tout littéral contenant un point décimal est un \\texttt{float}.", "RESULT = (type(3.0) is float)"),
   P("str", False, "Une chaîne s'écrit entre guillemets.", "RESULT = (type(3.0) is str)"),
   P("bool", False, "Seuls \\texttt{True} et \\texttt{False} sont des booléens.", "RESULT = (type(3.0) is bool)")],
  r"\texttt{3} est un \texttt{int}, \texttt{3.0} un \texttt{float} : ils sont égaux (\texttt{3 == 3.0}) mais de types différents.", diff=1)

q("b1q702", T2, 1, "unique", "Indexation à partir de 0", [], NEW,
  r"Avec \texttt{a = [10, 20, 30]}, que vaut \texttt{a[1]} ?",
  [P("10", False, "C'est \\texttt{a[0]} : l'indexation commence à 0, pas à 1.", "a=[10,20,30]\nRESULT = (a[1]==10)"),
   P("20", True, "L'indice 1 désigne le deuxième élément.", "a=[10,20,30]\nRESULT = (a[1]==20)"),
   P("30", False, "C'est \\texttt{a[2]} ou \\texttt{a[-1]}.", "a=[10,20,30]\nRESULT = (a[1]==30)"),
   P("Une erreur d'indice", False, "Les indices valides sont 0, 1 et 2 : \\texttt{a[1]} existe.", "a=[10,20,30]\ntry:\n    a[1]\n    RESULT = False\nexcept IndexError:\n    RESULT = True")],
  r"Un indice $i$ désigne le $(i+1)$-ième élément. Cette convention est à l'origine de l'erreur d'une unité entre $N$ points et $N-1$ intervalles.", diff=1)

q("b1q703", T1, 1, "unique", "Syntaxe d'un commentaire", [], NEW,
  r"Quel caractère introduit un commentaire en Python ?",
  [P("//", False, "Syntaxe de C, C++ ou Java ; en Python, \\texttt{//} est la division entière.", "try:\n    exec('x = 1 // texte_inconnu')\n    RESULT = True\nexcept Exception:\n    RESULT = False"),
   P(r"\#", True, "Tout ce qui suit \\texttt{\\#} sur la ligne est ignoré.", "try:\n    exec('x = 1  # texte_inconnu')\n    RESULT = True\nexcept Exception:\n    RESULT = False"),
   P("/* ... */", False, "Commentaire de C : n'existe pas en Python.", "try:\n    exec('x = 1 /* texte_inconnu */')\n    RESULT = True\nexcept Exception:\n    RESULT = False"),
   P("--", False, "Syntaxe de SQL ou de Lua ; en Python, \\texttt{--} est une double négation.", "try:\n    exec('x = 1 -- texte_inconnu')\n    RESULT = True\nexcept Exception:\n    RESULT = False")],
  r"Seul \texttt{\#} est valide ; les docstrings (\texttt{\"\"\"...\"\"\"}) documentent fonctions et modules mais ne sont pas des commentaires.", diff=1)

q("b1q704", T1, 1, "unique", "Longueur d'une chaîne", [], NEW,
  r"Que vaut \texttt{len('Python')} ?",
  [P("5", False, "Oublie une lettre : \\texttt{P, y, t, h, o, n} fait 6 caractères.", "RESULT = (len('Python')==5)"),
   P("6", True, "\\texttt{len} compte les éléments d'une chaîne comme ceux d'une liste.", "RESULT = (len('Python')==6)"),
   P("7", False, "Confond avec l'indice maximal $+2$.", "RESULT = (len('Python')==7)"),
   P("'Python'", False, "\\texttt{len} renvoie un entier, pas la chaîne.", "RESULT = (len('Python')=='Python')")],
  r"Une chaîne est une séquence de caractères : \texttt{len}, l'indexation et le découpage fonctionnent comme pour une liste.", diff=1)

q("b1q705", T3, 1, "multiple", "Accès à la constante pi", [], NEW,
  r"Après \texttt{import numpy as np}, quelles expressions valent $\pi$ à la précision machine ($\approx16$ chiffres) ?",
  [P("np.pi", True, "Constante flottante de Numpy : $3{,}141592653589793$.", "import numpy as np\nRESULT = (np.pi == 3.141592653589793)"),
   P("3.14", False, "Approximation à $5\\times10^{-4}$ près : désastreuse quand $2\\pi ft$ est grand (erreur de phase de plusieurs rad).", "import numpy as np\nRESULT = bool(abs(3.14-np.pi) < 1e-12)"),
   P("np.PI", False, "Python est sensible à la casse : \\texttt{AttributeError}.", "import numpy as np\nRESULT = hasattr(np, 'PI')"),
   P("np.pi()", False, "\\texttt{np.pi} est un nombre, pas une fonction : \\texttt{TypeError} (on ne peut pas appeler un flottant).", "import numpy as np\ntry:\n    np.pi()\n    RESULT = True\nexcept TypeError:\n    RESULT = False")],
  r"L'erreur de $3{,}14$ au lieu de $\pi$ est le défaut n°2 de \texttt{first\_try.py} : une erreur relative de $5\times10^{-4}$ multipliée par une phase de $2\times10^5$ rad donne $\sim100$ rad d'erreur.", diff=1)

q("b1q706", T1, 2, "unique", "Opérateur ^ en Python", [], NEW,
  r"Que vaut \texttt{2 \^{} 3} en Python ?",
  [P("8", False, "C'est \\texttt{2 ** 3}. Le symbole \\texttt{\\^{}} n'est pas la puissance en Python.", "RESULT = ((2 ^ 3) == 8)"),
   P("1", True, "\\texttt{\\^{}} est le OU exclusif bit à bit : $010\\ \\oplus\\ 011=001$.", "RESULT = ((2 ^ 3) == 1)"),
   P("6", False, "C'est $2\\times3$.", "RESULT = ((2 ^ 3) == 6)"),
   P("Une erreur de syntaxe", False, "L'expression est valide.", "try:\n    compile('2 ^ 3', 's', 'eval')\n    RESULT = False\nexcept SyntaxError:\n    RESULT = True")],
  r"Puissance : \texttt{**}. Écrire \texttt{x\^{}2} au lieu de \texttt{x**2} ne produit {\bf aucune erreur} sur des entiers : c'est un résultat faux silencieux (et une \texttt{TypeError} sur des flottants).", diff=2)

q("b1q707", T2, 1, "unique", "Type tuple", [], NEW,
  r"Quel est le type de \texttt{(1, 2)} ?",
  [P("list", False, "Une liste s'écrit entre crochets.", "RESULT = (type((1,2)) is list)"),
   P("tuple", True, "Les parenthèses avec virgule définissent un tuple : séquence {\\bf immuable}.", "RESULT = (type((1,2)) is tuple)"),
   P("set", False, "Un ensemble s'écrit entre accolades.", "RESULT = (type((1,2)) is set)"),
   P("dict", False, "Un dictionnaire associe des clefs à des valeurs avec \\texttt{\\{clef: valeur\\}}.", "RESULT = (type((1,2)) is dict)")],
  r"\texttt{[...]} liste, \texttt{(...)} tuple, \texttt{\{...\}} dictionnaire ou ensemble.", diff=1)

q("b1q708", T1, 1, "unique", "Sensibilité à la casse", [], NEW,
  r"Que se passe-t-il à l'exécution de \texttt{Print('a')} ?",
  [P("Affiche a", False, "Python distingue majuscules et minuscules : \\texttt{Print} n'est pas \\texttt{print}.", "RESULT = (out(\"print('a')\") == 'a' and False)"),
   P("Une \\texttt{NameError} : le nom n'est pas défini", True, "\\texttt{Print} n'existe pas ; seule \\texttt{print} est une fonction native.", "try:\n    Print('a')\n    RESULT = False\nexcept NameError:\n    RESULT = True"),
   P("Une \\texttt{SyntaxError}", False, "La syntaxe est valide ; c'est le nom qui est inconnu à l'exécution.", "try:\n    compile(\"Print('a')\", 's', 'exec')\n    RESULT = False\nexcept SyntaxError:\n    RESULT = True"),
   P("Rien, la ligne est ignorée", False, "Une erreur est levée : aucune ligne n'est ignorée.", "RESULT = False")],
  r"Distinguer {\bf erreur de syntaxe} (détectée avant exécution) et {\bf erreur d'exécution} (\texttt{NameError}, \texttt{TypeError}, \texttt{IndexError}...).", diff=1)

q("b1q709", T3, 1, "unique", "Bornes de linspace", [], NEW,
  r"Quel est le dernier élément de \texttt{np.linspace(0, 1, 5)} ?",
  [P("0.8", False, "Ce serait \\texttt{np.arange(0, 1, 0.2)[-1]} : la borne n'est pas atteinte.", "import numpy as np\nRESULT = (np.linspace(0,1,5)[-1]==0.8)"),
   P("1.0", True, "\\texttt{linspace} inclut les deux bornes (\\texttt{endpoint=True}) : $0,\\,0{,}25,\\,0{,}5,\\,0{,}75,\\,1$.", "import numpy as np\nRESULT = (np.linspace(0,1,5)[-1]==1.0)"),
   P("0.9", False, "Aucun raisonnement n'y conduit.", "import numpy as np\nRESULT = (np.linspace(0,1,5)[-1]==0.9)"),
   P("0.0", False, "C'est le premier élément.", "import numpy as np\nRESULT = (np.linspace(0,1,5)[-1]==0.0)")],
  r"$N$ points, bornes incluses, donc $N-1$ intervalles de largeur $(b-a)/(N-1)=0{,}25$ ici.", diff=1)

q("b1q710", T1, 2, "unique", "Priorité des opérateurs", [], NEW,
  r"Que vaut \texttt{2 ** 3 ** 2} ?",
  [P("64", False, "Évalue de gauche à droite : $(2^3)^2$. La puissance est associative {\\bf à droite}.", "RESULT = (2**3**2 == 64)"),
   P("512", True, "$2^{(3^2)}=2^9=512$ : \\texttt{**} s'évalue de droite à gauche.", "RESULT = (2**3**2 == 512)"),
   P("36", False, "Confond avec $(2+... )$ : aucun calcul ne conduit à 36.", "RESULT = (2**3**2 == 36)"),
   P("18", False, "$2\\times3^2$ : confond puissance et produit.", "RESULT = (2**3**2 == 18)")],
  r"Dans le doute, parenthéser : \texttt{(2**3)**2} ou \texttt{2**(3**2)}.", diff=2)

# ---------------------------------------------------------------- niveau 2 : compréhension conceptuelle
q("b1q711", T2, 2, "multiple", "Objets immuables", ["b1q707"], NEW,
  r"Quels objets sont {\bf immuables} (on ne peut pas modifier un élément en place) ?",
  [P("Une chaîne de caractères", True, "\\texttt{s[0] = 'x'} lève une \\texttt{TypeError}.", "s='abc'\ntry:\n    s[0]='x'\n    RESULT = False\nexcept TypeError:\n    RESULT = True"),
   P("Un tuple", True, "Même comportement : \\texttt{t[0] = ...} est impossible.", "t=(1,2)\ntry:\n    t[0]=9\n    RESULT = False\nexcept TypeError:\n    RESULT = True"),
   P("Une liste", False, "Les listes sont modifiables : c'est la source des effets de bord par alias.", "l=[1,2]\ntry:\n    l[0]=9\n    RESULT = False\nexcept TypeError:\n    RESULT = True"),
   P("Un dictionnaire", False, "On peut modifier ou ajouter une valeur : \\texttt{d['k'] = v}.", "d={'a':1}\ntry:\n    d['a']=2\n    RESULT = False\nexcept TypeError:\n    RESULT = True")],
  r"Immuables : \texttt{int}, \texttt{float}, \texttt{str}, \texttt{tuple}. Modifiables : \texttt{list}, \texttt{dict}, \texttt{set}, \texttt{ndarray}. Un argument par défaut doit être immuable (voir QCM sur \texttt{l=[]}).", diff=2)

q("b1q712", T1, 2, "unique", "Affectation et comparaison", ["b1q701"], NEW,
  r"Laquelle de ces lignes provoque une \texttt{SyntaxError} ?",
  [P("a = 3", False, "Affectation correcte.", "try:\n    compile('a = 3', 's', 'exec')\n    RESULT = False\nexcept SyntaxError:\n    RESULT = True"),
   P("if a = 3: print(a)", True, "Dans une condition on compare avec \\texttt{==} ; \\texttt{=} est une affectation, qui n'est pas une expression.", "try:\n    compile('if a = 3: print(a)', 's', 'exec')\n    RESULT = False\nexcept SyntaxError:\n    RESULT = True"),
   P("if a == 3: print(a)", False, "Comparaison correcte.", "try:\n    compile('if a == 3: print(a)', 's', 'exec')\n    RESULT = False\nexcept SyntaxError:\n    RESULT = True"),
   P("a == 3", False, "Une comparaison seule est une expression valide (qui renvoie un booléen).", "try:\n    compile('a == 3', 's', 'eval')\n    RESULT = False\nexcept SyntaxError:\n    RESULT = True")],
  r"\texttt{=} affecte, \texttt{==} compare. Contrairement à C, l'affectation dans une condition est refusée (sauf l'opérateur \texttt{:=}).", diff=2)

q("b1q713", T4, 2, "unique", "Pourquoi un filtre anti-repliement avant l'échantillonnage", ["b1q302"], NEW,
  r"Pourquoi place-t-on un filtre passe-bas {\bf avant} le convertisseur analogique-numérique plutôt que de filtrer {\bf après} ?",
  [P("Après l'échantillonnage, le repliement est irréversible : une fréquence repliée est indiscernable d'une fréquence réelle", True, "À $f_e=1$ kHz, 700 Hz et 300 Hz donnent des échantillons identiques au signe près ; aucun traitement numérique ne peut les séparer.", "import numpy as np\nk=np.arange(60)\nRESULT = bool(np.allclose(np.sin(2*np.pi*700*k/1000),-np.sin(2*np.pi*300*k/1000)))"),
   P("Un filtre numérique est toujours moins précis qu'un filtre analogique", False, "Faux : un filtre numérique est souvent plus précis et plus reproductible. Le problème est l'ordre des opérations, pas la qualité du filtre.", None),
   P("Le convertisseur ne peut pas mesurer les basses fréquences", False, "Il les mesure sans difficulté : c'est le contenu {\\bf au-dessus} de $f_e/2$ qui pose problème.", None),
   P("Cela évite de dépasser la plage de tension du convertisseur", False, "Rôle d'un atténuateur ou de l'étendue de mesure, pas du filtre passe-bas.", None)],
  r"Le filtre anti-repliement coupe au-dessus de $f_e/2$ avant que l'information ne soit confondue. C'est l'objet de la discussion sur \texttt{data\_01} ($f_e=25$ kHz pour une porteuse de 2 kHz : marge de 6,25).", diff=3)

q("b1q714", T4, 2, "multiple", "Résolution spectrale : durée contre fréquence d'échantillonnage", ["b1q304"], NEW,
  r"On veut {\bf réduire} l'écart $\Delta f$ entre deux points consécutifs du spectre de la FFT. Quelles actions y parviennent ?",
  [P("Enregistrer plus longtemps (à fréquence d'échantillonnage fixée)", True, "$\\Delta f=1/(NT_e)$ : doubler la durée divise $\\Delta f$ par 2.", "import numpy as np\nd1=np.fft.rfftfreq(1000,1/1000)[1];d2=np.fft.rfftfreq(2000,1/1000)[1]\nRESULT = (d2==d1/2)"),
   P("Augmenter $f_e$ en gardant la même durée", False, "À durée fixée, $N=f_eT$ augmente mais $\\Delta f=1/T$ est inchangé : on ajoute des hautes fréquences, pas de finesse.", "import numpy as np\nT=1.0\nd1=np.fft.rfftfreq(int(1000*T),1/1000)[1];d2=np.fft.rfftfreq(int(2000*T),1/2000)[1]\nRESULT = (d2<d1)"),
   P("Compléter le signal par des zéros (zero-padding) avant la FFT", False, "Interpole le spectre (points plus rapprochés) sans améliorer la capacité à {\\bf séparer} deux raies voisines ; la résolution réelle reste $1/T$.", None),
   P("Choisir une fréquence d'échantillonnage qui divise la fréquence du signal", False, "Aucun lien avec $\\Delta f$.", None)],
  r"Distinguer {\bf pas de grille} ($\Delta f=f_e/N$, modifiable par zero-padding) et {\bf résolution} (largeur du lobe principal $\approx1/T$, fixée par la durée). Seule la durée améliore la seconde.", diff=3)

q("b1q715", T5, 2, "unique", "Effet d'un doublement de la taille sur un algorithme quadratique", ["b1q402"], NEW,
  r"Un algorithme en $O(n^2)$ met 2 s pour $n=1000$. Quel temps attendre pour $n=2000$ ?",
  [P("4 s", True, "$(2n)^2=4n^2$ : le temps est multiplié par $\\approx4$ (mesuré sur le tri à bulles : $4950\\to19\\,900$ comparaisons pour $n$ de 100 à 200).", "def c(n):\n    return n*(n-1)//2\nRESULT = bool(abs(c(200)/c(100)-4) < 0.05)"),
   P("2 s", False, "Ce serait le cas d'un algorithme en $O(1)$.", None),
   P("4,4 s", False, "Correspond à une croissance en $O(n\\log n)$ : $\\frac{2000\\log2000}{1000\\log1000}\\approx2{,}2$ donc $2\\times2{,}2$. Valeur proche de 4 mais d'un autre régime asymptotique.", "import math\nq=(2000**2)/(1000**2)\nnl=(2000*math.log(2000))/(1000*math.log(1000))\nRESULT = bool(abs(2*q-2*nl) < 0.05)"),
   P("8 s", False, "Correspond à $O(n^3)$.", "def c(n):\n    return n*(n-1)//2\nRESULT = bool(abs(c(200)/c(100)-8) < 0.05)")],
  r"$O(n)$ : $\times2$ ; $O(n\log n)$ : $\times2{,}1$ ; $O(n^2)$ : $\times4$ ; $O(n^3)$ : $\times8$. On compare des {\bf rapports}, pas des durées absolues.", diff=2)

q("b1q716", T6, 2, "unique", "Moyenne de mesures indépendantes", [], NEW,
  r"On moyenne $N=100$ mesures indépendantes, chacune affectée d'un bruit d'écart-type $\sigma$. Quel est l'écart-type de la moyenne ?",
  [P("$\\sigma/10$", True, "$\\sigma/\\sqrt N=\\sigma/10$ (vérifié par simulation : $0{,}1\\sigma$).", "import numpy as np\nrng=np.random.default_rng(0)\nm=rng.normal(0,1,(20000,100)).mean(axis=1)\nRESULT = bool(abs(m.std()-0.1) < 0.005)"),
   P("$\\sigma/100$", False, "Diviser par $N$ vaudrait pour un bruit totalement corrélé inversé ; pour un bruit indépendant, la réduction n'est que $\\sqrt N$.", "import numpy as np\nrng=np.random.default_rng(0)\nm=rng.normal(0,1,(20000,100)).mean(axis=1)\nRESULT = bool(abs(m.std()-0.01) < 0.002)"),
   P("$\\sigma$", False, "La moyenne réduit le bruit : conserver $\\sigma$ serait vrai pour une erreur systématique commune à toutes les mesures.", "import numpy as np\nrng=np.random.default_rng(0)\nm=rng.normal(0,1,(20000,100)).mean(axis=1)\nRESULT = bool(abs(m.std()-1.0) < 0.05)"),
   P("$10\\sigma$", False, "La moyenne ne peut pas augmenter le bruit.", "RESULT = False")],
  r"Bruit aléatoire : $\sigma/\sqrt N$. Un {\bf biais} (décalage de zéro, fond) n'est pas réduit par la moyenne.", diff=2)

q("b1q717", T6, 2, "unique", "Critère des moindres carrés", [], NEW,
  r"Que minimise la droite des moindres carrés ordinaires ?",
  [P("La somme des carrés des écarts verticaux $y_k-(ax_k+b)$", True, "C'est la définition : $\\chi^2=\\sum_k(y_k-ax_k-b)^2$.", "import numpy as np\nfrom scipy.optimize import minimize\nx=np.array([0,1,2,3,4,5.]);y=np.array([0.1,0.9,2.2,2.9,4.1,9.0])\no=np.polyfit(x,y,1)\nl1=minimize(lambda p:np.abs(y-(p[0]*x+p[1])).sum(),o,method='Nelder-Mead').x\nssr=lambda p:((y-(p[0]*x+p[1]))**2).sum()\nRESULT = bool(ssr(o)<=ssr(l1))"),
   P("La somme des valeurs absolues des écarts", False, "C'est la régression $L^1$ (médiane), plus robuste aux points aberrants : sur un jeu avec un point aberrant, elle donne une autre droite, de somme d'écarts absolus {\\bf strictement plus faible}.", "import numpy as np\nfrom scipy.optimize import minimize\nx=np.array([0,1,2,3,4,5.]);y=np.array([0.1,0.9,2.2,2.9,4.1,9.0])\no=np.polyfit(x,y,1)\nl1=minimize(lambda p:np.abs(y-(p[0]*x+p[1])).sum(),o,method='Nelder-Mead').x\nsa=lambda p:np.abs(y-(p[0]*x+p[1])).sum()\nRESULT = bool(sa(o)<=sa(l1)+1e-9)"),
   P("La plus grande distance entre un point et la droite", False, "C'est la régression minimax (Tchebychev).", None),
   P("La somme des distances perpendiculaires à la droite", False, "C'est la régression orthogonale (totale), qui suppose du bruit sur $x$ aussi.", None)],
  r"Les écarts sont mesurés {\bf verticalement} (bruit sur $y$ seulement, $x$ exact) et {\bf élevés au carré} : ce choix donne des équations normales linéaires et le meilleur estimateur linéaire sans biais (théorème de Gauss--Markov).", diff=3)

q("b1q718", T3, 2, "unique", "Liste et tableau Numpy : le même opérateur, deux sens", ["b1q012"], NEW,
  r"Avec \texttt{A = [1, 2]} et \texttt{B = np.array([1, 2])}, quelle expression produit {\bf un tableau} où 3 est ajouté à chaque élément ?",
  [P("A + 3", False, "\\texttt{TypeError} : on ne peut pas additionner une liste et un entier.", "import numpy as np\nA=[1,2]\ntry:\n    A+3\n    RESULT = True\nexcept TypeError:\n    RESULT = False"),
   P("B + 3", True, "Opération terme à terme avec diffusion : \\texttt{[4 5]}.", "import numpy as np\nB=np.array([1,2])\nRESULT = bool(np.array_equal(B+3,[4,5]))"),
   P("A + [3]", False, "Concatène : \\texttt{[1, 2, 3]}.", "A=[1,2]\nRESULT = ((A+[3])==[4,5])"),
   P("A * 3", False, "Répète : \\texttt{[1, 2, 1, 2, 1, 2]}.", "A=[1,2]\nRESULT = ((A*3)==[4,5])")],
  r"Sur les listes, \texttt{+} concatène et \texttt{*} répète ; sur les tableaux Numpy ils opèrent terme à terme. C'est la raison pour laquelle \texttt{np.array(liste)} précède tout calcul numérique.", diff=2)

q("b1q719", T3, 2, "unique", "Précision simple contre double", ["b1q101"], NEW,
  r"Que vaut \texttt{np.float32(0.1) == np.float64(0.1)} ?",
  [P("True", False, "La conversion en simple précision (24 bits de mantisse) arrondit $0{,}1$ à $\\approx0{,}10000000149$ : différent de la double précision.", "import numpy as np\nRESULT = bool(np.float32(0.1) == np.float64(0.1))"),
   P("False", True, "\\texttt{float32} a $\\approx7$ chiffres significatifs (erreur relative $\\sim6\\times10^{-8}$), \\texttt{float64} $\\approx16$ : les deux valeurs diffèrent.", "import numpy as np\nRESULT = (not bool(np.float32(0.1) == np.float64(0.1)))"),
   P("Une erreur de type", False, "La comparaison entre types numériques est permise.", "import numpy as np\ntry:\n    np.float32(0.1) == np.float64(0.1)\n    RESULT = False\nexcept TypeError:\n    RESULT = True"),
   P("Cela dépend de la machine", False, "Le standard IEEE 754 impose le résultat pour deux types explicites.", None)],
  r"{\bf Piège de version} : \texttt{np.float32(0.1) == 0.1} (avec un flottant Python) vaut \texttt{False} avec NumPy 1.x mais \texttt{True} avec NumPy 2 (le littéral Python est « faible » et la comparaison se fait en simple précision). Pour comparer sans ambiguïté, typer explicitement les deux opérandes. Les images de caméra peuvent être en \texttt{uint8}, \texttt{uint16} ou \texttt{float32} : on convertit en \texttt{float64} avant calcul.", diff=3)

q("b1q720", T3, 2, "unique", "Pourquoi la vectorisation est rapide", ["b1q718"], NEW,
  r"Pourquoi \texttt{np.sum(x)} est-il en général beaucoup plus rapide qu'une boucle Python \texttt{for} sur les éléments de \texttt{x} ?",
  [P("La boucle est exécutée dans du code compilé, sur des nombres de même type stockés de façon contiguë en mémoire", True, "Python interprété paie à chaque itération le coût de la création et du test des objets ; Numpy opère directement sur le tampon mémoire.", None),
   P("Numpy utilise automatiquement tous les cœurs du processeur", False, "Faux en général : la plupart des opérations élémentaires de Numpy sont mono-cœur.", None),
   P("Numpy calcule avec une précision plus faible", False, "Faux : \\texttt{float64} par défaut. Le résultat est même souvent plus précis (sommation par paires).", "import numpy as np, math\nx=np.full(10**5,0.1)\nref=math.fsum(x)\nloop=0.0\nfor v in x:\n    loop+=v\nRESULT = bool(abs(np.sum(x)-ref) > abs(loop-ref))   # 'precision plus faible' : vrai ssi numpy est PLUS loin de la valeur exacte"),
   P("Numpy saute les vérifications d'indices et peut donc lire hors du tableau", False, "Faux : l'accès hors bornes lève \\texttt{IndexError}.", "import numpy as np\ntry:\n    np.zeros(3)[5]\n    RESULT = True\nexcept IndexError:\n    RESULT = False")],
  r"Règle pratique : tout calcul sur un tableau entier s'écrit comme une expression sur le tableau (pas de boucle élément par élément). Voir l'exercice sur le temps d'exécution.", diff=2)


# ================================================================== EXTENSION : NIVEAU 6 (DÉBOGAGE)
DBG = "Nouvelle question (extension niveau 6)"

q("b1q801", T2, 6, "unique", "Modifier une liste pendant qu'on la parcourt", ["b1q103"], DBG,
  r"On veut supprimer les nombres pairs de \texttt{l = [2, 4, 6, 1]}. Que contient \texttt{l} après ce code ?",
  [P("[1]", False, "Résultat attendu, mais pas celui obtenu : l'itérateur avance par {\\bf indice} pendant que la liste raccourcit.", "l=[2,4,6,1]\nfor x in l:\n    if x%2==0:\n        l.remove(x)\nRESULT = (l==[1])"),
   P("[4, 1]", True, "Après suppression de 2, la liste devient [4, 6, 1] et l'itérateur passe à l'indice 1 : il {\\bf saute} le 4. Il supprime ensuite 6 ; 4 reste.", "l=[2,4,6,1]\nfor x in l:\n    if x%2==0:\n        l.remove(x)\nRESULT = (l==[4,1])"),
   P("Une erreur d'indice", False, "Aucune exception n'est levée : le bug est silencieux.", "l=[2,4,6,1]\ntry:\n    for x in l:\n        if x%2==0:\n            l.remove(x)\n    RESULT = False\nexcept IndexError:\n    RESULT = True"),
   P("[2, 4, 6, 1]", False, "La liste est bien modifiée.", "l=[2,4,6,1]\nfor x in l:\n    if x%2==0:\n        l.remove(x)\nRESULT = (l==[2,4,6,1])")],
  r"Ne jamais modifier une liste qu'on parcourt. Remèdes : \texttt{l = [x for x in l if x \% 2 != 0]} ou parcourir une copie (\texttt{for x in l.copy()}).",
  code="l = [2, 4, 6, 1]\nfor x in l:\n    if x % 2 == 0:\n        l.remove(x)\nprint(l)", diff=5)

q("b1q802", T2, 6, "unique", "Masquer une fonction native", ["b1q011"], DBG,
  r"Après \texttt{sum = 0} (pour accumuler un total), que provoque l'appel \texttt{sum([1, 2, 3])} ?",
  [P("6", False, "La fonction native \\texttt{sum} n'est plus accessible sous ce nom : la variable l'a {\\bf remplacée}.", "sum=0\ntry:\n    r=sum([1,2,3])\n    RESULT = (r==6)\nexcept TypeError:\n    RESULT = False"),
   P("Une \\texttt{TypeError} : 'int' object is not callable", True, "\\texttt{sum} désigne maintenant l'entier 0 ; on ne peut pas appeler un entier.", "sum=0\ntry:\n    sum([1,2,3])\n    RESULT = False\nexcept TypeError:\n    RESULT = True"),
   P("Une \\texttt{NameError}", False, "Le nom existe (il vaut 0) : l'erreur est de type.", "sum=0\ntry:\n    sum([1,2,3])\n    RESULT = False\nexcept NameError:\n    RESULT = True\nexcept TypeError:\n    RESULT = False"),
   P("0", False, "Python n'ignore pas l'appel.", "sum=0\ntry:\n    r=sum([1,2,3])\n    RESULT = (r==0)\nexcept TypeError:\n    RESULT = False")],
  r"Ne pas nommer une variable \texttt{sum}, \texttt{max}, \texttt{min}, \texttt{list}, \texttt{id}, \texttt{input}... : utiliser \texttt{total}, \texttt{valeur\_max}. C'est un défaut de lisibilité sanctionné par PEP 8 et par l'IDE.",
  code="sum = 0\nfor v in [1, 2, 3]:\n    sum += v\nprint(sum([1, 2, 3]))", diff=4)

q("b1q803", T2, 6, "unique", "Fonction sans return", ["b1q015"], DBG,
  r"\texttt{def carre(x): print(x * x)}. Que provoque \texttt{y = carre(3) + 1} ?",
  [P("y vaut 10", False, "La fonction affiche 9 mais ne {\\bf renvoie} rien.", "def carre(x):\n    print(x*x)\nimport io,contextlib\nwith contextlib.redirect_stdout(io.StringIO()):\n    try:\n        y=carre(3)+1\n        RESULT = (y==10)\n    except TypeError:\n        RESULT = False"),
   P("Une \\texttt{TypeError} : None + int", True, "Sans \\texttt{return}, la fonction renvoie \\texttt{None} ; \\texttt{None + 1} est impossible.", "def carre(x):\n    print(x*x)\nimport io,contextlib\nwith contextlib.redirect_stdout(io.StringIO()):\n    try:\n        carre(3)+1\n        RESULT = False\n    except TypeError:\n        RESULT = True"),
   P("y vaut 1", False, "\\texttt{None} n'est pas converti en 0.", "def carre(x):\n    print(x*x)\nimport io,contextlib\nwith contextlib.redirect_stdout(io.StringIO()):\n    try:\n        y=carre(3)+1\n        RESULT = (y==1)\n    except TypeError:\n        RESULT = False"),
   P("Une \\texttt{SyntaxError}", False, "La syntaxe est valide.", "RESULT = False")],
  r"\texttt{print} {\bf affiche} une valeur, \texttt{return} la {\bf renvoie} à l'appelant. Confusion fréquente chez les débutants qui testent la fonction à l'écran.",
  code="def carre(x):\n    print(x * x)\n\ny = carre(3) + 1", diff=4)

q("b1q804", T4, 6, "unique", "Axe des fréquences erroné", ["b1q305"], DBG,
  r"Un signal de 50 Hz est échantillonné à $f_e=1000$ Hz ($N=1000$ points). Le code ci-dessous affiche une fréquence de pic de $5\times10^{-5}$ Hz. Quelle est l'erreur ?",
  [P("Le second argument de \\texttt{rfftfreq} doit être $T_e=1/f_e$, pas $f_e$", True, "\\texttt{rfftfreq(n, d)} attend le {\\bf pas d'échantillonnage} $d=T_e$. Avec $d=1000$, les fréquences sont divisées par $f_e^2$ : $50/10^6=5\\times10^{-5}$.", "import numpy as np\nfe=1000;t=np.arange(1000)/fe;x=np.sin(2*np.pi*50*t)\nf=np.fft.rfftfreq(len(t),fe);X=abs(np.fft.rfft(x))\nbad=f[X.argmax()]\nf2=np.fft.rfftfreq(len(t),1/fe)\nRESULT = bool(abs(bad-5e-5)<1e-9 and f2[X.argmax()]==50.0)"),
   P("Le signal est mal généré : il faut \\texttt{np.sin(50 * t)}", False, "$\\sin(2\\pi\\cdot50\\,t)$ est correct pour une fréquence de 50 Hz.", None),
   P("Il faut utiliser \\texttt{np.fft.fft} et non \\texttt{rfft}", False, "\\texttt{rfft} est adaptée au signal réel ; l'axe fréquentiel reste le problème.", None),
   P("Le nombre de points $N$ doit être une puissance de 2", False, "Pas nécessaire : \\texttt{numpy} accepte tout $N$.", "import numpy as np\nx=np.sin(2*np.pi*50*np.arange(1000)/1000)\nf=np.fft.rfftfreq(1000,1/1000)\nRESULT = bool(f[abs(np.fft.rfft(x)).argmax()]==50.0) is False   # N=1000 (non puissance de 2) donne pourtant 50 Hz : la proposition est FAUSSE")],
  r"Toujours confronter la fréquence détectée à une valeur attendue (ici 50 Hz). Une valeur aberrante ($10^{-5}$) signale une erreur d'unité ou d'argument. Le même piège affecte \texttt{fftfreq}.",
  code="fe = 1000\nt = np.arange(1000) / fe\nx = np.sin(2 * np.pi * 50 * t)\nf = np.fft.rfftfreq(len(t), fe)          # <-- ?\nX = np.abs(np.fft.rfft(x))\nprint(f[X.argmax()])", diff=5)

q("b1q805", T4, 6, "unique", "Estimation erronée du pas d'échantillonnage", ["b1q301"], DBG,
  r"\texttt{t = np.linspace(0, 1, 101)}. Un étudiant écrit \texttt{Te = (t[-1] - t[0]) / len(t)}. Quelle fréquence d'échantillonnage en déduit-il ?",
  [P("100 Hz", False, "Valeur exacte, mais pas celle du calcul fautif.", "import numpy as np\nt=np.linspace(0,1,101)\nTe=(t[-1]-t[0])/len(t)\nRESULT = bool(abs(1/Te-100)<1e-9)"),
   P("101 Hz", True, "Il divise par $N=101$ au lieu de $N-1=100$ intervalles : $T_e=1/101$, $f_e=101$ Hz (erreur de 1 \\%).", "import numpy as np\nt=np.linspace(0,1,101)\nTe=(t[-1]-t[0])/len(t)\nRESULT = bool(abs(1/Te-101)<1e-9)"),
   P("99 Hz", False, "Erreur en sens inverse.", "import numpy as np\nt=np.linspace(0,1,101)\nTe=(t[-1]-t[0])/len(t)\nRESULT = bool(abs(1/Te-99)<1e-9)"),
   P("1 Hz", False, "C'est $1/\\text{durée}$.", "RESULT = False")],
  r"Le pas se calcule par \texttt{t[1] - t[0]} ou \texttt{np.mean(np.diff(t))}, qui ne dépendent pas d'un décompte de points. Cette erreur d'une unité décale aussi la résolution spectrale $1/(NT_e)$.",
  code="t = np.linspace(0, 1, 101)\nTe = (t[-1] - t[0]) / len(t)\nfe = 1 / Te", diff=5)

q("b1q806", T1, 6, "unique", "Test d'arrêt sur un flottant", ["b1q101"], DBG,
  r"Ce programme ne se termine jamais. Pourquoi ?",
  [P("\\texttt{x} n'atteint jamais exactement 1.0 : $10\\times0{,}1$ vaut $0{,}9999999999999999$ par accumulation d'erreurs d'arrondi", True, "Le test \\texttt{x != 1.0} reste vrai : \\texttt{x} passe de $0{,}9999999999999999$ à $1{,}0999999999999999$ sans jamais valoir 1.", "x=0.0;n=0\nwhile x != 1.0 and n<50:\n    x+=0.1;n+=1\nRESULT = (n==50)"),
   P("La boucle \\texttt{while} n'a pas de condition d'arrêt", False, "Elle en a une, mais elle n'est jamais satisfaite.", None),
   P("L'opérateur \\texttt{+=} est incorrect pour les flottants", False, "\\texttt{+=} est correct ; c'est le test d'égalité qui ne l'est pas.", None),
   P("Il faut utiliser un entier pour \\texttt{x}", False, "Remède possible, mais pas la cause.", None)],
  r"Condition d'arrêt robuste : \texttt{while x < 1.0 - 1e-12}, ou boucle \texttt{for k in range(10)} avec $x=0{,}1\,k$ (dérive nulle).",
  code="x = 0.0\nwhile x != 1.0:\n    x += 0.1", diff=5)

q("b1q807", T2, 6, "unique", "Erreur d'indice au dernier tour", ["b1q013"], DBG,
  r"Ce code doit sommer les éléments de \texttt{a = [1, 2, 3]}. Que provoque-t-il ?",
  [P("6", False, "Le calcul serait correct sans l'indice \\texttt{i + 1}.", "a=[1,2,3];t=0\ntry:\n    for i in range(len(a)):\n        t+=a[i+1]\n    RESULT = (t==6)\nexcept IndexError:\n    RESULT = False"),
   P("5", False, "Somme de 2 et 3 seulement : l'exécution n'arrive pas à son terme.", "a=[1,2,3];t=0\ntry:\n    for i in range(len(a)):\n        t+=a[i+1]\n    RESULT = (t==5)\nexcept IndexError:\n    RESULT = False"),
   P("Une \\texttt{IndexError} au dernier tour de boucle", True, "Pour $i=2$, \\texttt{a[3]} n'existe pas (indices 0 à 2).", "a=[1,2,3];t=0\ntry:\n    for i in range(len(a)):\n        t+=a[i+1]\n    RESULT = False\nexcept IndexError:\n    RESULT = True"),
   P("Une \\texttt{NameError}", False, "Toutes les variables sont définies.", "RESULT = False")],
  r"Erreur « de clôture » classique : vérifier la plage de l'indice au premier et au dernier tour (valeurs aux bornes). Mieux : \texttt{for v in a:}.",
  code="a = [1, 2, 3]\ntotal = 0\nfor i in range(len(a)):\n    total += a[i + 1]", diff=4)
