# Rapport final

## Résultat en chiffres
| | Bloc 1 | Bloc AM | Bloc Laser | QCM |
|---|---|---|---|---|
| TD / exercices YAML | 3 / 17 | 4 / 6 | 4 / 9 | 7 fichiers |
| Questions | 54 | 24 | 19 | **75 questions**, 285 propositions (218 vérifiées par exécution) |
| Approfondissements corrigés | 13 | 9 | 9 | niveaux 1→7 : 10, 15, 14, 11, 7, 11, 7 |
| Scripts Python | 15 corrigés + 5 à corriger + 1 de vérification | 7 + bibliothèque | 6 + bibliothèque | `qcm_tool.py` |

Validation finale : `run_all_checks.py` → 0 erreur, 39/39 YAML compilent, 32/32 scripts OK.

## Fichiers créés / modifiés / déplacés / conservés
Voir `CHANGELOG.md`. Conservés comme références : PDF officiels, QCM PDF d'origine, données AM et Laser, `docs/archive_avant_refonte/`,
`Data/_historique/`. Le projet IPSA n'a pas été modifié.

## Corrections scientifiques
Voir `AUDIT_ET_CORRECTIONS.md` § B (5 corrections sur vos codes, dont une erreur réelle : question 4 de `ex4_signaux_affichage.py`).

## Résultats notables produits (non fournis par les sujets)
- AM : porteuse **supprimée** dans `data_02` (6000,00 Hz) ; désaccord d'horloge 5,6·10⁻⁶ qui éteint la démodulation à phase fixe (niveau 1,00 → 0,09, prédit par |sin(1,58 − 0,21 t)|) ; trois canaux (12/24/36 kHz) dans `data_03`.
- Laser : M² ≈ 1,4 (±0,05, col libre pondéré), **w₀ et M² corrélés à 0,997** avec le col imposé en z = 0 ; waists en x et y décalés de ≈ 2 mm (3σ) ; D4σ très sensible au halo (×3 selon la fenêtre) ; effet d'un fond sur le barycentre (jusqu'à 48 px) et sur w_y (×4,8).
- Relations exactes vérifiées numériquement : modes LG (D4σ = 2w√(2p+|l|+1) ; ⟨r²⟩ = w²(1 − cos φ/2) pour LG₀⁰ + LG₁⁰ ; D4σ_x = 4√(3/8 − cos²φ/8) pour LG₀⁰ + LG₀¹).

## Problèmes non résolus / décisions pour vous
1. **Générateur** : fournir son code pour tester les clés d'extension (`outils_informatiques`, `algorithmes`, `difficultes_numeriques`, `validation_resultats`, `interpretation_physique`, `exercices_approfondissement`) et les identifiants `bloc*_tdNN_exNN`.
2. `cours_rattache` : aucun dossier `cours/` dans ONIP ; identifiants nouveaux listés dans `CONVENTIONS.md`.
3. Écouter `data_02*.wav` et les canaux de `data_03` (dans `sorties/` après exécution de `am_04` / `am_06`) : le contenu n'est pas déchiffré ici.
4. Corriger/confirmer avec l'équipe : formule du barycentre, « 8 bits », colonne « Volt(V) » (entiers), `data_03.txt` tronqué, `Profil16/5ini` hors `data.csv`, valeur attendue de M².
5. Niveau « ENS/X » : **6 démonstrations complètes** ont été ajoutées (propagation des moments et M² ≥ 1 ; moment d'ordre 2 des modes LG pour tout p ; Poisson ; Gauss–Markov ; fenêtrage rectangulaire/Hann ; Bedrosian), chacune vérifiée numériquement. Restent admis : la récurrence et l'orthogonalité des polynômes de Laguerre (résultats classiques), l'auto-réciprocité de Fourier des modes LG (confirmée numériquement), et l'équation paraxiale elle-même. Le reste des approfondissements demeure de niveau licence à master.
6. Banque QCM : niveaux 1–2 portés à 25 questions, niveau 6 à 11 questions ; les niveaux 5 et 7 (7 questions chacun) restent les moins fournis.
