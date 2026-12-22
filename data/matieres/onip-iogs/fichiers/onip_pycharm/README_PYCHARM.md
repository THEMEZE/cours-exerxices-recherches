# ONIP — IOGS : codes Python résolus (Bloc 1, Bloc AM, Bloc Laser)

Dossier **autonome** : données incluses, chemins relatifs. Testé avec Python 3.12, NumPy 2.5, SciPy 1.18,
Matplotlib 3.11, Pillow 13 — **32 scripts sur 32 s'exécutent** (`run_all.py`).

## 1. Ouvrir dans PyCharm
1. Décompresser, puis `File > Open…` et choisir le dossier `onip_pycharm` (« Trust Project »).
2. `File > Settings > Project > Python Interpreter` : créer un environnement virtuel (Python ≥ 3.9) ;
   PyCharm propose d'installer `requirements.txt` (sinon : `pip install -r requirements.txt`).
3. Clic droit sur un script > **Run**. Le répertoire de travail n'a pas d'importance : les données et les
   figures sont repérées par rapport au fichier du script.
4. Pour tout relancer sans fenêtres : clic droit sur `run_all.py` > Run.
Facultatif : `Mark Directory as > Sources Root` sur `bloc_am/` et `bloc_laser/` (les `import am_utils` /
`import laser_utils` fonctionnent déjà, car le dossier du script est dans `sys.path`).

## 2. Contenu

```text
onip_pycharm/
├── run_all.py   requirements.txt   README_PYCHARM.md
├── bloc1/
│   ├── seance1_intro/{a_corriger, corriges}   (même nom de fichier : comparer avant / après)
│   ├── seance2/   seance3/   complements/
├── bloc_am/      am_utils.py  am_01…am_07.py   data/   (figures/ et sorties/*.wav créés à l'exécution)
└── bloc_laser/   laser_utils.py  laser_01…laser_06.py   data/ (data.csv, Profils_sans_bruit/*.tif)
```

## 3. Correspondance avec les sujets

**Bloc 1** (sujet « intro » + séances 2 et 3)
| Exercice | Script résolu |
|---|---|
| Intro : `first_try`, `binary_search`, `bubble_sort`, `linear_regression_and_noise`, `sum_list_elements` | `seance1_intro/corriges/<même nom>.py` (version fautive dans `a_corriger/`) |
| Séance 2 : listes, temps d'exécution, Numpy, signaux, porte, matrices | `seance2/ex1_listes.py` … `ex6_matrices.py` ; équation du 2ᵉ degré : `complements/equation_second_degre.py` |
| Séance 3 : FFT, meshgrid, tramage, bonus | `seance3/ex1_fft.py` … `ex4_bonus_mires_meshgrid.py` |
| Démonstrations ENS/X (Poisson, Gauss–Markov, fenêtres) | `complements/verif_demonstrations_bloc1.py` |

**Bloc AM** (4 étapes du sujet)
| Étape | Script | Résultat principal |
|---|---|---|
| 1. Lire `data_01.csv` (en-tête + pied de page) | `am_01_lecture_oscillo.py` | N = 4000, Tₑ = 40 µs, fₑ = 25 kHz |
| 1. Décoder `data_02.txt` (Base64, int16) | `am_03_audio_decodage.py` | 181 248 échantillons, 7,552 s ; porteuse supprimée à 6000 Hz |
| 2. Spectre, fréquences, indice de modulation | `am_02_spectre_am.py` | fp = 2000 Hz, fm = 400 Hz, m = 0,501 |
| 3. Démodulation → fichier WAV | `am_04_demodulation.py` | `sorties/data_02_demodule.wav`, `data_02_fr_demodule.wav` |
| 4. Génération d'AM, multiplex `data_03` | `am_05_generation_am.py`, `am_06_multiplexage_data03.py` | canaux 12 / 24 / 36 kHz |
| Approfondissements | `am_07_bedrosian.py` | enveloppe par signal analytique |

**Bloc Laser** (14 questions du sujet)
| Questions | Script | Résultat principal |
|---|---|---|
| Image seule 1–5 : lecture, barycentre, extrema, droites | `laser_01_barycentre.py` | barycentre (240,886 ; 265,059) px |
| Image seule 6–8 : profils, gaussienne, `curve_fit`, tailles | `laser_02_ajustement_profil.py` | w_x = 328,5 µm ; w_y = 334,9 µm |
| Ensemble 1–4 : boucle sur 15 images, w(z), M² | `laser_03_serie_M2.py` | M² ≈ 1,25–1,29 (col en 0) ; 1,39 ± 0,05 / 1,41 ± 0,05 (col libre pondéré) |
| Analyse critique 1–2 : fond, ellipse inclinée ; D4σ | `laser_04_critique_et_d4sigma.py` | biais du barycentre jusqu'à 48 px |
| Pour aller plus loin : modes de Laguerre-Gauss | `laser_05_modes_laguerre_gauss.py` | D4σ = 2w√(2p+\|l\|+1) |
| Démonstrations ENS/X (moments, M² ≥ 1) | `laser_06_moments_et_M2.py` | invariant σ₀σₖ, M²(HG₂) = 5 |

## 4. Ce que font les scripts
- Chaque script **affiche ses résultats** dans la console (Run window) et **teste** son propre résultat par des
  `assert` (écarts à la théorie, cas synthétiques de paramètres connus).
- Figures : `figures/*.png` à côté du script ; si `plt.show()` bloque (Bloc 1), fermer la fenêtre pour continuer.
  Avec « Show plots in tool window » (Settings > Tools > Python Scientific), les graphiques s'affichent dans PyCharm.
- Le code est documenté (docstrings numpydoc) et n'utilise que NumPy/SciPy/Matplotlib/Pillow ; les algorithmes
  pédagogiques (barycentre, filtre RIF, démodulation I/Q, Laguerre par récurrence, tri, dichotomie) sont écrits à la main.

## 5. Points d'attention (anomalies des sujets, traitées dans le code)
- `data_01.csv` : pied de page `CH2 OFF`… → `np.genfromtxt` échoue ; `read_oscilloscope_csv` l'ignore.
- `data_02_fr.txt` : nombre d'octets **impair** (dernier octet ignoré) ; `data_03.txt` : padding Base64 absent (rétabli) et
  seulement 0,297 s (début du CSV de 2 s).
- Images laser : TIFF `uint16` (le sujet annonce 8 bits) → conversion en `float64` avant tout calcul ; la formule du
  barycentre de l'énoncé échange `x` et `y` et commence à 1 (`laser_01_barycentre.py` le démontre).
- Les valeurs de M² sont **calculées ici** : le sujet ne fournit pas de corrigé. Le contenu audio démodulé n'a pas été écouté.

## 6. Exécution depuis le terminal (macOS, Linux et Windows)

Il est possible d'exécuter tous les scripts du dossier directement depuis un terminal, sans ouvrir PyCharm.

### 6.1. Prérequis

- Python ≥ 3.9 installé.
- Un terminal (Terminal sur macOS/Linux, PowerShell ou CMD sur Windows).
- Le dossier `onip_pycharm` décompressé sur l'ordinateur.

Pour vérifier l'installation de Python :

**macOS / Linux :**
```bash
python3 --version
```

**Windows (PowerShell ou CMD) :**
```powershell
python --version
```

### 6.2. macOS et Linux

Ouvrir un terminal et se placer dans le dossier du projet :

```bash
cd /chemin/vers/onip_pycharm
```

Créer un environnement virtuel :

```bash
python3 -m venv .venv
```

Activer l'environnement virtuel :

```bash
source .venv/bin/activate
```

Installer les dépendances :

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Lancer l'ensemble des scripts :

```bash
python run_all.py
```

### 6.3. Windows (PowerShell)

Ouvrir PowerShell et se placer dans le dossier du projet :

```powershell
cd "C:\chemin\vers\onip_pycharm"
```

Créer un environnement virtuel :

```powershell
python -m venv .venv
```

Activer l'environnement virtuel :

```powershell
.\.venv\Scripts\Activate.ps1
```

Si PowerShell bloque l'activation des scripts, exécuter :

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Puis relancer :

```powershell
.\.venv\Scripts\Activate.ps1
```

Installer les dépendances :

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Lancer l'ensemble des scripts :

```powershell
python run_all.py
```

### 6.4. Windows (Invite de commandes CMD)

Si vous utilisez l'invite de commandes classique :

```cmd
cd /d "C:\chemin\vers\onip_pycharm"
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
python run_all.py
```

### 6.5. Lancer un script individuellement

Il est également possible de lancer un seul exercice sans exécuter les 32 scripts.

Exemples :

**Bloc 1 :**
```bash
python bloc1/seance2/ex1_listes.py
```

**Bloc AM :**
```bash
python bloc_am/am_02_spectre_am.py
```

**Bloc Laser :**
```bash
python bloc_laser/laser_03_serie_M2.py
```

Les commandes sont identiques sur macOS, Linux et Windows une fois l'environnement virtuel activé.

### 6.6. Réutilisation du projet

Après la première installation, il n'est plus nécessaire de recréer l'environnement virtuel ni de réinstaller les bibliothèques.

À chaque nouvelle session :

**macOS / Linux :**
```bash
cd /chemin/vers/onip_pycharm
source .venv/bin/activate
python run_all.py
```

**Windows (PowerShell) :**
```powershell
cd "C:\chemin\vers\onip_pycharm"
.\.venv\Scripts\Activate.ps1
python run_all.py
```

**Windows (CMD) :**
```cmd
cd /d "C:\chemin\vers\onip_pycharm"
.venv\Scripts\activate.bat
python run_all.py
```

### 6.7. Quitter l'environnement virtuel

Une fois le travail terminé :

```bash
deactivate
```

### 6.8. Remarques

- L'environnement virtuel `.venv` est propre à chaque ordinateur et ne doit pas être transféré d'un système à l'autre.
- Le fichier `requirements.txt` permet de réinstaller automatiquement toutes les bibliothèques nécessaires.
- Les chemins vers les données sont construits relativement aux fichiers Python : il n'est donc pas nécessaire de lancer les scripts depuis un répertoire de travail particulier.
- Les figures et fichiers générés sont enregistrés dans les dossiers prévus par les scripts.
- Le lancement de `run_all.py` exécute les scripts de vérification. Les graphiques interactifs peuvent être désactivés ou enregistrés directement selon la configuration prévue dans chaque script.
