# Audit initial, corrections scientifiques et ambiguïtés

## A. Constats sur les archives

| Constat | Conséquence |
|---|---|
| L'archive IPSA ne contient **aucun script Python de génération** (65 exercices YAML + cours + projets) | Le générateur site/PDF n'a pas pu être testé ; remplacé par `latex_check.py` (compilation XeLaTeX du contenu) |
| `qcm/td1_qcm.yaml` d'IPSA fait **0 octet** | Aucun schéma QCM à réutiliser ; schéma ONIP créé (voir CONVENTIONS) |
| Les exercices IPSA n'utilisent pas `organisation:` ; ils ont tous `accroche_point_cours_essentiel`, `outils_mathematiques`, `liens_autres_disciplines` | Ces trois rubriques ont été ajoutées partout à ONIP (Bloc 1) |
| ONIP contient deux systèmes YAML : `td/` (schéma IPSA) et `Data/td_*_remarques_encadrant.yaml` + `td_viewer.py` | Conservés ; chemins mis à jour ; viewer re-testé |
| `sum_list_elements0.py` n'avait **aucune version corrigée** | `corriges/seance1/sum_list_elements.py` créé |
| `Bloc AM/Data` : données seules, aucun script | 6 scripts écrits |
| `Bloc Laser` : seulement un notebook enseignant (`essai-barycentre.ipynb`) | 5 scripts écrits, notebook conservé |

## B. Corrections apportées à vos corrections (Bloc 1)

1. **`ex4_signaux_affichage.py`, question 4 (erreur réelle).** `time_vector_fin = np.linspace(0, 1, 101)` était
   *identique* au vecteur initial (Te = 10 ms, pas 0,5 ms) : la figure « améliorée » n'avait pas changé.
   La sinusoïde de 20 ms (50 Hz) à fe = 100 Hz = 2f est **nulle** (max ≈ 3·10⁻¹⁴) : critère de Shannon strict violé.
   Corrigé en `np.linspace(0, 1, 2001)` (valeur déjà utilisée dans le YAML correspondant) + figure démontrant le piège.
   Génération robuste du nombre de points (`round(...)` au lieu de `np.arange` flottant).
2. **`ex1_fft.py`.** Résolution réelle = 1/(N·Te) = 9,98 Hz (N = 334), pas 1/durée = 10 Hz ; pics à ±199,6 Hz
   (indice 20 ; 200 Hz = indice 20,04), pas « 190, 200 ou 210 Hz » ; `argmax` sur l'axe complet renvoyait −199,6 Hz
   (maintenant recherche sur f > 0) ; TF d'un sinus « dominée » par la partie imaginaire (mesure : max|Re| = 62, max|Im| = 495).
   Mêmes corrections dans `td03_ex01_fft_1d.yaml` et `td_bloc_seance3_remarques_encadrant.yaml`.
3. **`ex6_matrices.py`.** Le commentaire « par chance » était faux : la troncature 2/3 → 0 est visible.
4. **`ex2_fonction_temps_execution.py`.** « L'ordre des paramètres est volontaire » : il est imposé par la syntaxe Python.
5. `first_try.py` : variable résiduelle `numpy_matplotlib` supprimée. `binary_search.py`, `bubble_sort.py` : garde
   `__main__` + tests ; l'algorithme n'a pas changé. `linear_regression_and_noise.py` : **conservé tel quel**
   (corrections jugées justes ; il manque le niveau de bruit 10 de l'original, 6 niveaux au lieu de 7).
   L'accumulation de bruit de l'original (`y += noise`) a été établie **par lecture du code**, non rejouée.

Vérifiées correctes : `binary_search`, `bubble_sort`, `first_try`, `ex6_matrices` (calculs), `ex2/ex3/ex5`.

## C. Anomalies et ambiguïtés des sujets et données

**Bloc 1 / QCM (PDF)** — numéro 41 utilisé deux fois ; section « Calcul et conditions » intitulée « Typage » ;
QCM 31 : le corrigé écrit `a*3+b*3` au lieu de `a*2+b*2` ; QCM 41 : `print(mystere('2','4'))` classé faux
alors qu'il s'exécute (`'24242424'`) ; QCM 42 : « le corps est mal écrit » subjectif ; QCM 02 : guillemets
typographiques (`SyntaxError` en vrai Python) ; QCM 34 : `a = a + ['7']` est aussi correct. Corrigé dans la banque.

**Bloc AM** — « Modulation AM (50 %) » dans le titre n'est pas défini (on ne l'a pas utilisé comme indice) ;
`data_01.csv` : pied de page (`CH2 OFF`…) fait échouer `genfromtxt` ; `data_02_fr.txt` décode en nombre **impair**
d'octets ; `data_03.txt` sans padding Base64 et ne contient que 0,297 s (début exact du CSV de 2 s) ;
colonne « Volt(V) » de `data_03.csv` = entiers int16 ; `data_02` décrit comme « modulante sinusoïdale » mais le
message démodulé est non stationnaire (parole probable) — **non écouté, contenu non déchiffré** ; contenu des canaux de
`data_03` : tons dominants mesurés seulement.

**Bloc Laser** — formule du barycentre appliquée littéralement : `x_bary` = coordonnée de **ligne**, origine à 1
(Profil1 : 266,06 / 241,89 au lieu de 240,89 / 265,06) ; images annoncées 8 bits mais TIFF **uint16** big-endian ;
`data.csv` : 15 lignes alors que `Profil16.tif` et `Profil5ini.tif` existent ; « coupes dans les directions x = x_bary
et y = y_bary » ambigu ; col supposé en z = 0 (non justifié : z₀ ≈ −2,8 mm en x, −4,8 mm en y) ;
`Profils_sans_bruit` contient un halo large et faible (D4σ très sensible) ; **aucune valeur de référence** de M² fournie.

## D. Résultats calculés (pas de corrigé officiel pour comparer)

- AM, `data_01` : fp = 2000,0 Hz, fm = 400,0 Hz, indice m = 0,501 (spectre) et 0,501 (ajustement d'enveloppe) ; extrema → 0,43 / 0,55 (biaisés).
- AM, `data_02` : porteuse supprimée à 6000,00 Hz (réelle 6000,033 Hz) ; démodulation à phase fixe : niveau 1,00 → 0,09 ; cohérente : résidu en quadrature 2,9 %.
- Laser : w_x = 328,5 µm, w_y = 334,9 µm (Profil1) ; M² = 1,25 / 1,29 (col en 0, ±0,23 / ±0,33), 1,33 / 1,40 (col libre), **1,39 ± 0,05 / 1,41 ± 0,05** (col libre pondéré) ; D4σ : 1,53 ± 0,30 / 1,28 ± 0,26 (9 images).
