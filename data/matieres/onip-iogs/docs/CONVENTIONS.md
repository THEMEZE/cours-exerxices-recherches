# Conventions du projet ONIP

## 1. Arborescence

```text
onip-iogs/
├── _matiere.yaml                  (inchangé)
├── td/
│   ├── bloc1/        td01_introduction/  td02_seance2/  td03_seance3/
│   ├── bloc_am/      td01_lecture_donnees/ … td04_generation_et_multiplexage/
│   └── bloc_laser/   td01_image_seule/ … td04_analyse_critique_et_approfondissements/
├── qcm/bloc1/        bloc1_qcm_01_… à 07_….yaml  + pdf/ + html/
├── fichiers/
│   ├── Bloc 1/Data/{a_corriger, corriges, complements, encadrant, _historique}
│   ├── Bloc AM/Data/corriges/       (+ données d'origine, inchangées)
│   └── Bloc Laser/Data/corriges/    (+ Contenu/ d'origine, inchangé)
├── outils/   validate_yaml.py  latex_check.py  qcm_tool.py  run_all_checks.py  _one_shot/
└── docs/
```

## 2. Nommage

| Objet | Convention | Exemple |
|---|---|---|
| Dossier de TD | `td<NN>_<nom>` sous `td/<bloc>/` | `td/bloc1/td02_seance2/` |
| Bloc | `bloc1`, `bloc_am`, `bloc_laser` (dossiers) ; `bloc1`, `blocam`, `bloclaser` (identifiants) | |
| `id` de `_meta.yaml` | `<bloc>_td<NN>` | `bloc1_td02`, `blocam_td03` |
| Fichier d'exercice | `<bloc>_td<NN>_ex<NN>_<sujet>.yaml` (= entrée de `exercices_ordre`) | `bloc1_td03_ex01_fft_1d.yaml` |
| `id` d'exercice | `<bloc>_td<NN>_ex<NN>` | `bloclaser_td03_ex02` |
| Champ `td` | = `id` du `_meta.yaml` du dossier | |
| Questions | identifiants locaux : numéro du sujet (`Q6`, `E3`, `C1`) | |

Comme dans IPSA, **le nom de fichier (sans `.yaml`) est ce que lit `exercices_ordre`** ; l'`id` est
distinct. L'unicité de l'`id` sur tout le projet est vérifiée par `validate_yaml.py`.
*Hypothèse non testée* : le générateur ne dépend que de `exercices_ordre` et du champ `td`
(comportement observé dans IPSA, mais son code n'était pas fourni).

## 3. Rubriques d'un exercice

Les rubriques sont des **clés de premier niveau** (aucun exercice IPSA n'utilise de clé
`organisation:` comme conteneur ; elle n'existe que dans les `_meta` de projets).

**Clés présentes dans les 65 exercices IPSA** (ONIP les utilise toutes, sauf indication) :
`id, intitule, td, facultatif, seance, cours_rattache, metadonnees, enonce_intro, prerequis,
objectifs_pedagogiques_etudiants, objectifs_pedagogiques_enseignants, point_cours,
remarques_pedagogiques_ecueils_classiques, remarques_pedagogiques_conseils_animation, bilan,
aller_plus_loin, accroche_point_cours_essentiel, outils_mathematiques,
liens_autres_disciplines, questions`.

**Extensions ONIP (optionnelles, À CONFIRMER avec le générateur)** :
`outils_informatiques, algorithmes, difficultes_numeriques, validation_resultats,
interpretation_physique, exercices_approfondissement`.
Format commun : liste de `{titre, texte}`. `exercices_approfondissement` : liste de
`{niveau, titre, enonce, correction}` (correction complète obligatoire).
Les démonstrations de niveau ENS / X utilisent `niveau: master` (vocabulaire déjà présent) et le préfixe « [Niveau ENS / X] » dans le titre, pour ne pas introduire de valeur de `niveau` inconnue du générateur.
Rubriques de la liste de départ **non retenues** car sans contenu réel dans ces TD :
`materiel, securite, manipulation, attention, lien_aviation`.

Si le générateur rejette une clé inconnue, la solution la moins risquée est de déplacer le
contenu dans `point_cours` ou `aller_plus_loin` ; un simple script de fusion suffit.

## 4. Fichiers Python (`Data/`)

- `a_corriger/` : code **fourni aux étudiants** (avec ses défauts) — ex-`*_0.py`.
- `corriges/` : version corrigée, **même nom de fichier** (comparaison directe).
- `complements/` : fichiers hors sujet officiel. `encadrant/` : fiches `td_*.yaml` et `td_viewer.py`.
- `_historique/avant_modifications/` : anciens `td_viewer_0.py` et fiche `_0`.
- On a écarté le nom `reference/` : « référence » désigne d'ordinaire la solution correcte.
- Les scripts écrivent leurs figures dans `figures/` à côté d'eux ; Bloc AM : `sorties/` (WAV).
- Chaque corrigé contient un en-tête « Historique des modifications ».

## 5. QCM

`qcm/bloc1/bloc1_qcm_NN_<thème>.yaml`. Une question :
`id, niveau (1–7), niveau_libelle, type (unique|multiple), difficulte (1–5), notion_evaluee,
prerequis[], source, enonce, code?, propositions[{id, texte, correcte, explication,
verification?}], corrige`.
`verification` : code Python définissant `RESULT` (booléen) = vérité de la proposition ;
`python outils/qcm_tool.py check` le rejoue. Niveaux : 1 connaissance, 2 compréhension,
3 application, 4 raisonnement mathématique, 5 analyse de code, 6 débogage, 7 difficile/transversal.

## 6. Références de cours

Les valeurs de `cours_rattache` (`onip.fft`, `onip.moindres_carres`, …) suivent le style des
YAML existants (`onip.numpy_vecteurs`…). **Le projet ne contient aucun dossier `cours/`** : ces
identifiants ne sont donc pas résolubles ici. Identifiants ajoutés : `onip.fichiers_donnees`,
`onip.fft` (réutilisé), `onip.modulation_amplitude`, `onip.filtrage`, `onip.images_numpy`,
`onip.faisceaux_gaussiens`, `onip.moindres_carres`, `onip.algebre_lineaire`.
