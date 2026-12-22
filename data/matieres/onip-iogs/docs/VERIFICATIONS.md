# Vérifications réalisées — et limites

Commande unique : `python outils/run_all_checks.py .` (dernier résultat : 0 erreur ; 39/39 YAML compilent ;
32/32 scripts s'exécutent ; 5/5 scripts « à corriger » reproduisent leur défaut documenté).

## Ce qui a été vérifié
| Objet | Méthode |
|---|---|
| Syntaxe et schéma des 32 YAML de TD | `validate_yaml.py` (schéma observé dans IPSA, ids uniques, `exercices_ordre`, champ `td`) |
| Contenu LaTeX de 39 YAML | compilation XeLaTeX individuelle (`latex_check.py`). Macro `\up` déclarée (déjà utilisée dans le contenu d'origine) |
| Fusion Bloc 1 | assertion : chaque clé existante identique avant/après ; seules des clés nouvelles ajoutées |
| Scripts Python | exécution réelle (matplotlib sans affichage) |
| Chiffres cités dans les YAML AM/Laser | produits par l'exécution des scripts ; plusieurs ont été **recalculés indépendamment** (barycentre vs notebook enseignant ; formule σ_a = σ/√Sxx par Monte-Carlo ; D4σ d'une ellipse synthétique ; modes LG vs formules analytiques ; réponse du filtre FIR mesurée) |
| QCM | 218 propositions sur 285 rejouées par exécution ; 67 conceptuelles non exécutables |
| Régressions | `td_viewer.py` relancé après déplacement des fichiers |

Erreurs que la vérification a **détectées dans mon propre travail** (corrigées) : démodulation « faible au début » (c'était
l'inverse), largeur de transition du filtre estimée sans mesure, scénario de fuite spectrale faux, polarités de
vérifications QCM, code de cours inventé, fonction `rayon` à 3 paramètres pour `curve_fit`.

Démonstrations ENS/X : chaque énoncé démontré a été testé numériquement avant rédaction (propagation exacte par FFT, simulation Monte-Carlo, identités algébriques) ; les démonstrations elles-mêmes sont des raisonnements rédigés, relus mais non formalisés.

## Ce qui n'a PAS été vérifié
- **Le générateur de site/PDF d'IPSA/ONIP** (code absent) : compatibilité des clés d'extension et des identifiants non testée.
- Le contenu **audio** (je ne peux pas écouter) : message de `data_02`, canaux de `data_03`.
- Absence de corrigé officiel AM/Laser : mes valeurs ne sont pas comparées à une référence.
- Relecture ligne à ligne des 17 YAML Bloc 1 d'origine : seules les affirmations liées aux scripts ont été contrôlées.
- `complements/code1/` : non audité (seul `main.py` a été exécuté).
- Rendu navigateur de la page HTML (générée et lisible, MathJax en ligne requis pour les formules).
- Le comportement de `linear_regression_and_noise0.py` (accumulation du bruit) : constaté à la lecture.
