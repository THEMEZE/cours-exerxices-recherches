#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rejoue toute la chaîne de validation du projet ONIP.

    python outils/run_all_checks.py [racine]

1. validate_yaml.py : schéma observé dans IPSA, références croisées, compilation des .py
2. latex_check.py   : compilation LaTeX (XeLaTeX) du contenu de chaque YAML
3. qcm_tool.py check: schéma des QCM + rejeu des vérifications exécutables
4. exécution de TOUS les scripts Python corrigés (backend matplotlib sans affichage)
   et des scripts « à corriger », dont le comportement fautif est ATTENDU (documenté)
Le générateur de site/PDF du projet n'étant pas fourni, il n'est PAS testé ici.
"""
import os
import subprocess
import sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
here = Path(__file__).resolve().parent
status = {}


def run(cmd, cwd=None, timeout=600, env=None):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout, env=env)


for name, cmd in [("validate_yaml", [sys.executable, str(here / "validate_yaml.py"), str(root)]),
                  ("latex_check", [sys.executable, str(here / "latex_check.py"), str(root)]),
                  ("qcm_tool check", [sys.executable, str(here / "qcm_tool.py"), "check", str(root)])]:
    r = run(cmd)
    last = [l for l in r.stdout.strip().splitlines() if l.startswith("=>")][-1:] or r.stdout.strip().splitlines()[-1:]
    status[name] = (r.returncode == 0, last[0] if last else "")
    print(("OK    " if r.returncode == 0 else "ÉCHEC "), name, "|", status[name][1])

env = dict(os.environ, MPLBACKEND="Agg")
corriges = sorted(p for p in (root / "fichiers").rglob("*.py")
                  if "corriges" in p.parts and p.name != "am_utils.py" and p.name != "laser_utils.py"
                  and not p.name.startswith("_"))
corriges += sorted((root / "fichiers" / "Bloc 1" / "Data" / "complements").glob("*.py"))
bad = 0
print("\nScripts corrigés / compléments (doivent s'exécuter sans erreur) :")
for p in corriges:
    r = run([sys.executable, p.name], cwd=p.parent, env=env, timeout=900)
    ok = r.returncode == 0
    bad += not ok
    print(("  OK    " if ok else "  ÉCHEC "), p.relative_to(root / "fichiers"),
          "" if ok else "| " + (r.stderr.strip().splitlines() or [""])[-1][:120])
print("\nScripts « à corriger » (comportement fautif ATTENDU, voir YAML) :")
for p in sorted((root / "fichiers" / "Bloc 1" / "Data" / "a_corriger").rglob("*.py")):
    r = run([sys.executable, p.name], cwd=p.parent, env=env)
    tail = (r.stderr.strip().splitlines() or r.stdout.strip().splitlines() or ["(aucune sortie)"])[-1][:90]
    print(f"  code={r.returncode}  {p.name:32s} {tail}")
print(f"\n=> scripts corrigés : {len(corriges) - bad}/{len(corriges)} OK")
sys.exit(0 if bad == 0 and all(v[0] for v in status.values()) else 1)
