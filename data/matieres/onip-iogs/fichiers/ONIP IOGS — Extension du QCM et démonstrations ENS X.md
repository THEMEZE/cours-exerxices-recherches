# ONIP IOGS — Extension du QCM et démonstrations de niveau ENS/X

*Bilan de la seconde passe sur le projet `onip-iogs`, au 2 décembre 2026.*

## Résumé

Les niveaux 1 et 2 du QCM sont étoffés et six démonstrations complètes de niveau ENS/X sont ajoutées. L'archive `onip-iogs-refonte.zip` est mise à jour. Tout passe : validation YAML sans erreur, 39 YAML sur 39 compilent en LaTeX, 32 scripts sur 32 s'exécutent, et les 198 vérifications du QCM sont rejouées sans contradiction.

## QCM

La banque passe de 48 à **68 questions** (257 propositions, dont 198 vérifiées par exécution). Les niveaux 1 et 2 passent de 5 à **25 questions**.

| Niveau | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Questions | 10 | 15 | 14 | 11 | 7 | 4 | 7 |

Les nouvelles questions sont sans réponse évidente par élimination. Exemples : `2^3` vaut 1 (XOR, pas la puissance), `2**3**2` vaut 512, `np.arange(1, 1.3, 0.1)` renvoie 4 éléments. D'autres portent sur les objets immuables, la différence entre résolution spectrale et pas de grille (le zero-padding n'améliore pas la résolution), ou le critère des moindres carrés. Chaque mauvaise réponse correspond à une erreur plausible.

Les questions sont dans `qcm/bloc1/`. Le PDF est régénéré (20 pages de corrigé), ainsi que la page HTML.

Le contrôle automatique a relevé des erreurs de ma part, corrigées. L'une est une vraie découverte : `np.float32(0.1) == 0.1` vaut `False` avec NumPy 1.x mais `True` avec NumPy 2, car un flottant Python est « faible » depuis NumPy 2. La question compare donc `np.float32(0.1)` à `np.float64(0.1)`, et le corrigé signale le piège de version.

## Démonstrations de niveau ENS/X

Chaque énoncé a d'abord été testé numériquement. Les démonstrations portent le préfixe « \[Niveau ENS / X\] » dans leur titre, avec `niveau: master`, pour ne pas introduire de valeur inconnue du générateur.

| Exercice | Démonstration |
| --- | --- |
| Laser, D4σ | Loi quadratique de propagation des moments **pour tout faisceau**, invariance de σ₀σₖ, inégalité de Robertson (M² ≥ 1) et cas d'égalité gaussien |
| Laser, modes LG | ⟨r²⟩ = (w²/2)(2p+\|l\|+1) pour tout p, covariance nulle, M²ₓ = 2p+\|l\|+1 |
| Bloc 1, signal sinusoïdal | Formule de Poisson, théorème de Shannon et repliement |
| Bloc 1, régression | Théorème de Gauss-Markov (identité exacte, estimateur « deux points » 3,68 fois moins précis) |
| Bloc 1, FFT | Perte d'amplitude \|sinc δ\| en rectangulaire et \|sinc δ\|/(1−δ²) en Hann |
| AM, démodulation | Théorème de Bedrosian (enveloppe par signal analytique) |

- **Remplacement :** la démonstration partielle des modes LG (valable pour p = 0 seulement) est remplacée par la version complète.
- **Vérifications croisées :** la propagation des moments est testée par FFT sur HG₂, une super-gaussienne et une gaussienne, avec courbure de phase. Le M² des modes LG est recalculé à partir du spectre 2D, jusqu'à LG₂³.
- **Scripts :** `laser_06_moments_et_M2.py`, `verif_demonstrations_bloc1.py` et `am_07_bedrosian.py` rejouent toutes ces vérifications.

Le projet compte désormais 31 approfondissements, tous avec correction complète.

## Limites

- **Admis dans les démonstrations :** la récurrence et l'orthogonalité des polynômes de Laguerre (résultats classiques), l'auto-réciprocité de Fourier des modes LG (confirmée numériquement) et l'équation paraxiale elle-même.
- **Statut des démonstrations :** ce sont des raisonnements rédigés et relus, pas des preuves formalisées.
- **Niveau global :** les autres approfondissements restent de niveau licence à master.
- **Toujours non testé :** le générateur de site et de PDF.
- **Niveau 6 du QCM :** il ne compte encore que 4 questions.

## Fichiers livrés

- `onip-iogs-refonte.zip` : projet complet mis à jour
- `bloc1_qcm_corrige.pdf` : corrigé du QCM (20 pages)
