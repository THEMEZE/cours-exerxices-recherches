#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lance TOUS les scripts résolus (sans ouvrir de fenêtre : backend matplotlib « Agg ») et affiche OK / ÉCHEC.
Les figures sont écrites dans le dossier figures/ de chaque script, les fichiers audio dans bloc_am/sorties/.

    Clic droit sur run_all.py > Run    (ou : python run_all.py)

Les scripts de bloc1/seance1_intro/a_corriger/ contiennent des défauts VOLONTAIRES : ils sont lancés
à titre d'information et ne comptent pas dans le bilan.
"""
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
env = dict(os.environ, MPLBACKEND="Agg")
LIBS = {"am_utils.py", "laser_utils.py"}


def run(p, timeout=900):
    t0 = time.time()
    r = subprocess.run([sys.executable, p.name], cwd=p.parent, env=env, capture_output=True, text=True, timeout=timeout)
    return r.returncode, time.time() - t0, (r.stderr.strip().splitlines() or r.stdout.strip().splitlines() or [""])[-1]


scripts = sorted(p for p in ROOT.rglob("*.py")
                 if p.name not in LIBS and p.name != "run_all.py" and "a_corriger" not in p.parts
                 and "code1_optique_modulaire" not in p.parts and p.parent.name != "__pycache__")
ok = 0
print("Scripts résolus :")
for p in scripts:
    code, dt, last = run(p)
    ok += code == 0
    print(f"  {'OK    ' if code == 0 else 'ÉCHEC '} {str(p.relative_to(ROOT)):58s} {dt:5.1f} s" + ("" if code == 0 else f"  | {last[:90]}"))
print("\nScripts « à corriger » (défauts volontaires, à titre d'information) :")
for p in sorted((ROOT / "bloc1" / "seance1_intro" / "a_corriger").glob("*.py")):
    code, dt, last = run(p)
    print(f"  code={code}  {p.name:32s} {last[:80]}")
print(f"\n=> {ok}/{len(scripts)} scripts résolus OK")
sys.exit(0 if ok == len(scripts) else 1)
