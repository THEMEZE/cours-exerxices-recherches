#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Construit `onip_pycharm/` : dossier autonome (à ouvrir directement dans PyCharm) contenant les codes
RÉSOLUS des trois blocs, leurs données et un lanceur global. Les chemins de données sont rendus
relatifs aux scripts (aucune dépendance au reste du projet ONIP).

    python outils/build_pycharm_package.py <racine_projet> <dossier_sortie>
"""
import re
import shutil
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
out = Path(sys.argv[2]).resolve()
F = root / "fichiers"
if out.exists():
    shutil.rmtree(out)


def copy_py(src_dir, dst_dir, names=None, skip=("__pycache__",)):
    dst_dir.mkdir(parents=True, exist_ok=True)
    for p in sorted(src_dir.glob("*.py")):
        if names is None or p.name in names:
            shutil.copy2(p, dst_dir / p.name)


# ------------------------------------------------------------------ Bloc 1
b1 = F / "Bloc 1" / "Data"
copy_py(b1 / "a_corriger" / "seance1", out / "bloc1" / "seance1_intro" / "a_corriger")
copy_py(b1 / "corriges" / "seance1", out / "bloc1" / "seance1_intro" / "corriges")
copy_py(b1 / "corriges" / "seance2", out / "bloc1" / "seance2")
copy_py(b1 / "corriges" / "seance3", out / "bloc1" / "seance3")
copy_py(b1 / "complements", out / "bloc1" / "complements")
shutil.copytree(b1 / "complements" / "code1_optique_modulaire", out / "bloc1" / "complements" / "code1_optique_modulaire",
                ignore=shutil.ignore_patterns("__pycache__"))

# ------------------------------------------------------------------ Bloc AM
am_src = F / "Bloc AM" / "Data"
copy_py(am_src / "corriges", out / "bloc_am")
(out / "bloc_am" / "data").mkdir(exist_ok=True)
for f in ("data_01.csv", "data_02.txt", "data_02_fr.txt", "data_03.csv", "data_03.txt"):
    shutil.copy2(am_src / f, out / "bloc_am" / "data" / f)
p = out / "bloc_am" / "am_utils.py"
s = p.read_text(encoding="utf-8")
s2 = s.replace('DATA_DIR = Path(__file__).resolve().parents[1]          # .../Bloc AM/Data',
               'DATA_DIR = Path(__file__).resolve().parent / "data"      # dossier data/ à côté du script')
assert s2 != s
p.write_text(s2, encoding="utf-8")

# ------------------------------------------------------------------ Bloc Laser
ls = F / "Bloc Laser"
copy_py(ls / "Data" / "corriges", out / "bloc_laser")
(out / "bloc_laser" / "data").mkdir(exist_ok=True)
shutil.copy2(ls / "Contenu" / "data.csv", out / "bloc_laser" / "data" / "data.csv")
shutil.copytree(ls / "Contenu" / "Profils_sans_bruit", out / "bloc_laser" / "data" / "Profils_sans_bruit",
                ignore=shutil.ignore_patterns("*.ipynb"))
p = out / "bloc_laser" / "laser_utils.py"
s = p.read_text(encoding="utf-8")
s2 = s.replace('CONTENU = Path(__file__).resolve().parents[2] / "Contenu"',
               'CONTENU = Path(__file__).resolve().parent / "data"     # data/data.csv et data/Profils_sans_bruit/')
assert s2 != s
p.write_text(s2, encoding="utf-8")

# nettoyage
for d in out.rglob("__pycache__"):
    shutil.rmtree(d)
print("Dossier construit :", out)
