# Journal des modifications

Originaux conservés intégralement dans `docs/archive_avant_refonte/` (td/ d'origine et Data du Bloc 1 avec les `*_0.py`)
et dans l'archive ZIP fournie. Les PDF officiels (`Contenu/`, `QCM/`) et les données (CSV, TXT, TIFF) sont intacts.

## Déplacés / renommés
- `td/td1_intro|td2_seance2|td3_seance3/` → `td/bloc1/td01_introduction|td02_seance2|td03_seance3/` ;
  17 fichiers `tdN_exM.yaml` → `bloc1_td0N_ex0M_<sujet>.yaml` ; `id` : `tdN_exM` → `bloc1_td0N_ex0M`.
- `Data/<prog>0.py` → `Data/a_corriger/seance1/<prog>.py` (5 fichiers) ; `Data/<prog>.py` → `Data/corriges/seance1/` (4).
- `Data/ex1..6_*.py` → `corriges/seance2/` ; `ex1..4_*.py` (séance 3) → `corriges/seance3/` ; figures → `figures/`.
- `equation_second_degre.py`, `mires_meshgrid.py`, `main.py`, `code1/`, `montage.png` → `Data/complements/`.
- `td_viewer.py` et `td_bloc_*_remarques_encadrant.yaml` → `Data/encadrant/` ; versions `_0` → `Data/_historique/avant_modifications/`.

## Modifiés
- Les 17 YAML du Bloc 1 : références `tdN_exM` et `*0.py` mises à jour ; **ajout** (sans rien retirer, vérifié par assertion) de
  `accroche_point_cours_essentiel`, `outils_mathematiques` (si pertinent), `outils_informatiques`, `algorithmes`,
  `difficultes_numeriques`, `validation_resultats`, `interpretation_physique`, `liens_autres_disciplines`,
  `exercices_approfondissement` ; corrections de `td02_ex04` (2001 points) et `td03_ex01` (résolution).
- `_meta.yaml` des 3 TD : ajout de `bloc`, `titre_bloc`, `numero_td_dans_bloc`.
- Scripts : voir `AUDIT_ET_CORRECTIONS.md` § B. Fiches d'encadrement : chemins et 3 affirmations FFT.

## Créés
- `td/bloc_am/` : 4 TD, 6 exercices. `td/bloc_laser/` : 4 TD, 9 exercices.
- `Bloc AM/Data/corriges/` : `am_utils.py`, `am_01…am_06`. `Bloc Laser/Data/corriges/` : `laser_utils.py`, `laser_01…laser_05`.
- `Bloc 1/Data/corriges/seance1/sum_list_elements.py`.
- `qcm/bloc1/` : 7 fichiers YAML (48 questions), `pdf/` (questionnaire + corrigé), `html/` (version interactive).
- `outils/` : `validate_yaml.py`, `latex_check.py`, `qcm_tool.py`, `run_all_checks.py`, `_one_shot/` (sources des contenus).
- `docs/`, README de chaque `Data/`.

## Nouveaux exercices d'approfondissement (tous avec correction complète)
Bloc 1 : 10 (dont 3 niveau master). Bloc AM : 8. Bloc Laser : 8. Total **26**, identifiés comme facultatifs.
Les exercices `td04_ex02` et `td04_ex03` du Bloc Laser sont marqués `facultatif: true`.

## Seconde passe : extension du QCM et démonstrations de niveau ENS / X
- **QCM** : 20 questions ajoutées aux niveaux 1–2 (ids `b1q701`–`b1q720`) → banque de **68 questions**, 257 propositions
  (198 vérifiées par exécution) ; niveaux 1→7 : 10, 15, 14, 11, 7, 4, 7. PDF (20 p. de corrigé) et HTML régénérés.
  Trouvaille : `np.float32(0.1) == 0.1` vaut `False` avec NumPy 1.x mais `True` avec NumPy 2 ; la question utilise donc `np.float64(0.1)`.
- **6 démonstrations complètes** (`exercices_approfondissement`, titre « [Niveau ENS / X] … », `niveau: master`) :
  propagation des moments / invariance et minoration de M² (Laser td04 ex02) ; moment d'ordre 2 des modes LG pour tout p
  (Laser td04 ex03, remplace la démonstration partielle p = 0) ; repliement par la formule de Poisson (Bloc 1 td01 ex04) ;
  Gauss–Markov (Bloc 1 td01 ex05) ; fuite spectrale rectangulaire/Hann (Bloc 1 td03 ex01) ; Bedrosian (AM td03 ex01).
- 3 scripts de vérification : `laser_06_moments_et_M2.py`, `verif_demonstrations_bloc1.py`, `am_07_bedrosian.py`.
- Total approfondissements : 13 (Bloc 1) + 9 (AM) + 9 (Laser) = **31**.

## Troisième passe : niveau 6 du QCM et dossier PyCharm
- **QCM** : 7 questions de débogage ajoutées (`b1q801`–`b1q807` : liste modifiée pendant le parcours, fonction native masquée,
  `return` oublié, `rfftfreq` avec fₑ au lieu de Tₑ, pas d'échantillonnage mal estimé, test d'égalité sur flottant, indice hors plage)
  → **75 questions**, 285 propositions (218 vérifiées par exécution) ; niveaux 1→7 : 10, 15, 14, 11, 7, 11, 7.
- **`onip_pycharm/`** (livré à part, archive `onip_pycharm.zip`) : dossier autonome des codes résolus des trois blocs, données incluses,
  chemins relatifs, `run_all.py`, `requirements.txt`, `README_PYCHARM.md`. Produit par `outils/build_pycharm_package.py`.
  Testé : 32/32 scripts OK ; exécution depuis un répertoire de travail quelconque vérifiée.
