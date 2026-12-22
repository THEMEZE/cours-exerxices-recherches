# Mémo — titres, icônes, ouvert/fermé et espacement des encadrés

Un encadré (« callout ») du site s'écrit :

```
> [!note]- 📖 Point de cours        <- type [!note] · repli  - · titre avec icône
> contenu…
```

Repli : **`-` fermé** (flèche, cliquer pour ouvrir) · **`+` ouvert** (repliable) · **rien** = fixe, sans flèche.

**Après toute modification** : `./web/publish_profile.sh auto` (ou `python3 web/export_markdown.py --profile auto`).

## En un coup d'œil : quoi changer, où

| je veux changer… | pour… | je modifie |
|---|---|---|
| titre, icône, type, ouvert/fermé | une **rubrique** (🎣 📚 🎯 🧑‍🏫 📖 🧮 ⚠️ 🏁…) | `build/config.yaml` → `rubriques:` |
| ouvert/fermé | 💡 ✅ 📝 🔭 QCM 💡 Remarque 📦 | `web/export_markdown.py` → dictionnaire `COLLAPSE` |
| titre, icône, type | 💡 ✅ 📝 🔭 QCM 💡 Remarque 📦 ℹ️ 🔗 | `web/export_markdown.py` → les appels `callout("type", "titre", …)` |
| ligne vide avant / après | tous les encadrés | `callout_raw()` et `callout()` (section 3) |
| quelle rubrique apparaît avec quel profil | | `web/visibility_profiles.yaml` → `show_<rubrique>` |
| couleur | | thème de ton Quartz (hors de ce projet) |

## 1. Les RUBRIQUES (🎣 Accroche, 📚 Prérequis, 🎯 Objectifs, 🧑‍🏫 Objectifs enseignant, 📖 Point de cours, 🧮 Outils, ⚠️ Attention, 🏁 Bilan…)

**Fichier : `build/config.yaml` → bloc `rubriques:`** (vers la ligne 121). On n'écrit **que ce qu'on change** ; le reste garde sa valeur par défaut :

```yaml
rubriques:
  prerequis:                        {titre: "À savoir avant", icone: "🧠", repli: "-"}   # fermé
  accroche_point_cours_essentiel:   {icone: "🪝"}
  objectifs_pedagogiques_etudiants: {titre: "Ce que tu sauras faire", icone: "🎯"}
  point_cours:                      {titre: "Rappel de cours", callout: tip, repli: "+"}  # ouvert
  attention:                        {repli: ""}                                           # fixe, sans flèche
```

Champs : `titre` · `icone` · `callout` (note, info, tip, warning, danger, success, question, abstract, example)
· `repli` (`"+"` / `"-"` / `""`) · `public` (eleve | prof) · `position` (debut | fin = avant / après les questions) · `ordre` (tri).
Une surcharge partielle est testée : titre et icône changent, le reste est conservé.
Les valeurs par défaut sont dans `common_data.py` → `DEFAULT_RUBRIQUES` (inutile d'y toucher).

Valeurs par défaut actuelles :

| clé (celle du YAML) | titre affiché | type | repli | public | position |
|---|---|---|---|---|---|
| `organisation` | 🗓️ Organisation | `info` | `+` ouvert | eleve | debut |
| `accroche_point_cours_essentiel` | 🎣 Accroche | `question` | `+` ouvert | eleve | debut |
| `prerequis` | 📚 Prérequis | `abstract` | `+` ouvert | eleve | debut |
| `objectifs_pedagogiques_etudiants` | 🎯 Objectifs | `info` | `+` ouvert | eleve | debut |
| `objectifs_pedagogiques_enseignants` | 🧑‍🏫 Objectifs pédagogiques (enseignant) | `info` | `-` fermé | prof | debut |
| `point_cours` | 📖 Point de cours | `note` | `+` ouvert | eleve | debut |
| `outils_mathematiques` | 🧮 Outils mathématiques | `note` | `-` fermé | eleve | debut |
| `materiel` | 🧰 Matériel | `note` | `+` ouvert | eleve | debut |
| `securite` | 🦺 Sécurité | `danger` | fixe | eleve | debut |
| `manipulation` | 🔬 Manipulation | `note` | `+` ouvert | eleve | debut |
| `attention` | ⚠️ Attention | `warning` | fixe | eleve | debut |
| `remarques_pedagogiques_ecueils_classiques` | 🪤 Écueils classiques | `warning` | `-` fermé | prof | fin |
| `remarques_pedagogiques_conseils_animation` | 🎙️ Conseils d'animation | `tip` | `-` fermé | prof | fin |
| `liens_autres_disciplines` | 🔗 Liens avec d'autres disciplines | `note` | `-` fermé | eleve | fin |
| `lien_aviation` | ✈️ Lien avec l'aviation | `note` | `-` fermé | eleve | fin |
| `bilan` | 🏁 Bilan | `success` | `-` fermé | prof | fin |

Ajouter une **nouvelle** rubrique : un bloc dans ce même `rubriques:` (voir le commentaire du fichier), puis écrire la clé dans un YAML d'exercice.

## 2. Les encadrés « fixes » (💡 Coup de pouce, ✅ Correction, 📝 Solution, 🔭 Aller plus loin, QCM, 💡 Remarque, 📦 encadré, ℹ️, 🔗)

Ils ne sont **pas** dans `config.yaml` : tout est dans **`web/export_markdown.py`**.

**Ouvert / fermé** : dictionnaire `COLLAPSE` (ligne 69, chercher `COLLAPSE = {`). `"-"` fermé · `"+"` ouvert · `""` fixe.
Valeurs actuelles : `coup_de_pouce "-"` · `aller_plus_loin "-"` · `correction "-"` · `solution "-"` · `qcm "-"` · `info_td ""` · `remarque ""` · `encadre "-"`.

**Titre / icône / type** : écrits dans les appels `callout("type", "titre", contenu, "clé_COLLAPSE")`. Retrouver chacun :

| encadré | type | clé `COLLAPSE` | ligne (peut bouger) | pour le retrouver |
|---|---|---|---|---|
| 💡 Coup de pouce (question) | `tip` | `coup_de_pouce` | 290 | `grep -n "Coup de pouce" web/export_markdown.py` |
| 💡 Coup de pouce (exercice) | `tip` | `coup_de_pouce` | 336 | idem |
| 💡 Coup de pouce (document) | `tip` | `coup_de_pouce` | 519 | idem |
| ✅ Correction | `success` | `correction` | 293 | `grep -n "Correction" …` |
| 📝 Solution détaillée | `example` | `solution` | 295 | `grep -n "Solution détaillée" …` |
| 🔭 Aller plus loin | `question` | `aller_plus_loin` | 129 et 134 | `grep -n "Aller plus loin" …` |
| 📦 Encadré de cours | `info` | `encadre` | 278 | `grep -n "📦" …` |
| ℹ️ Chapitre / séance (page du document) | `info` | `info_td` | 512 | `grep -n "ℹ️" …` |
| 🔗 Voir aussi | `note` | `info_td` | 357 | `grep -n "Voir aussi" …` |
| QCM — … | `question` | `qcm` | 386 | `grep -n "QCM —" …` |
| 💡 Remarque (cours) | `info` | `remarque` | 584 | `grep -n "Remarque" …` |

Les rubriques (section 1) sont, elles, fabriquées dans `web/rubriques_md.py`.
Si tu veux un jour tout régler dans `config.yaml`, ces encadrés fixes peuvent y être déplacés.

## 3. Sauter une ligne avant / après un encadré

Il faut une ligne vide **avant** un encadré (sinon Markdown le colle au paragraphe précédent) et **après**
(pour séparer deux encadrés qui se suivent). Deux fonctions fabriquent le texte — même forme, à modifier ensemble :

| fonction | fichier | pour qui |
|---|---|---|
| `callout_raw()` (ligne 34) | `web/rubriques_md.py` | les rubriques (section 1) |
| `callout()` (ligne 117) | `web/export_markdown.py` | les encadrés fixes (section 2) |

Leur dernière ligne est :

```python
return f"> [!{kind}]{collapse} {title}\n{quoted}\n"           # callout_raw
return f"> [!{kind}]{modifier} {title}\n{quoted}\n"           # callout  (la variable s'appelle modifier)
```

Pour une ligne vide **avant ET après** :

```python
return f"\n> [!{kind}]{collapse} {title}\n{quoted}\n\n"          # (modifier dans callout())
```

`\n` au début = ligne vide avant · `\n\n` à la fin = ligne vide après · en mettre plus pour plusieurs lignes.
Dans le contenu, une ligne vide s'écrit `>` seul (déjà géré : `quoted = …`).
Les encadrés sont ensuite assemblés avec `"\n\n".join(...)` dans `export_markdown.py` : l'espace réel = celui de la fonction + celui du `join`.

**État actuel** (vérifié sur une page générée, profil `all_eleve`) : il y a déjà une ligne vide avant un encadré et entre deux encadrés ;
la modification ci-dessus sert donc surtout à ajuster le *nombre* de lignes vides. (Cette modification précise n'a pas été testée.)

## 4. Couleurs

Elles viennent du **type** (`callout:` / `[!note]`) et du thème de ton **Quartz** (hors de ce projet : son fichier SCSS).

## 5. À savoir

- **Titres venant des données** : certains titres sont dans le YAML lui-même, pas dans la config. Par exemple l'accroche affiche
  le `titre:` de l'élément en gras dans son texte, et `liens_autres_disciplines` affiche le champ `discipline:`. Ils se changent dans le fichier de données.
- **ℹ️ Chapitre et 🔗 Voir aussi** partagent la même clé `info_td` : on ne peut pas les replier différemment sans ajouter une clé.
- **Une rubrique n'apparaît que si le profil l'autorise** : `web/visibility_profiles.yaml` (`show_<rubrique>`), voir `GUIDE_EVOLUTIONS.md` §4.
- **Rien ne change sur le site** tant qu'on n'a pas relancé `./web/publish_profile.sh auto` (et reconstruit Quartz).
