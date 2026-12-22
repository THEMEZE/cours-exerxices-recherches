# -*- coding: utf-8 -*-
"""Construit qcm/bloc1/*.yaml à partir de qcm_bloc1.py en EXÉCUTANT chaque vérification."""
import sys, io, contextlib, pathlib, yaml, warnings, collections
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import numpy as np, math
from scipy.optimize import curve_fit
import qcm_bloc1 as B
warnings.filterwarnings("ignore")

def lit(dumper, data):
    return dumper.represent_scalar('tag:yaml.org,2002:str', data, style='|' if '\n' in data else None)
yaml.add_representer(str, lit)

def out(code):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, {"np": np})
    return buf.getvalue().strip()

def run(v):
    ns = {"np": np, "math": math, "curve_fit": curve_fit, "out": out}
    exec(v, ns)
    return bool(ns["RESULT"])

LEVELS = {1: "Connaissances fondamentales", 2: "Compréhension conceptuelle", 3: "Application directe",
          4: "Raisonnement mathématique", 5: "Analyse de code Python", 6: "Débogage et identification d'erreurs",
          7: "Question difficile ou transversale"}
THEMES = collections.OrderedDict([
 ("syntaxe_typage", ("01_syntaxe_typage", "Syntaxe, types et conditions")),
 ("listes_fonctions", ("02_listes_fonctions", "Listes, boucles, fonctions et dictionnaires")),
 ("numpy_tableaux", ("03_numpy_tableaux", "Numpy : tableaux, axes, vues et types")),
 ("signal_fft", ("04_signal_fft", "Échantillonnage, repliement et transformée de Fourier")),
 ("algorithmes", ("05_algorithmes", "Algorithmes, complexité et débogage")),
 ("ajustement", ("06_ajustement", "Moindres carrés et ajustement de modèles")),
 ("physique_transversal", ("07_physique_transversal", "Questions transversales : modulation AM et faisceaux laser"))])

ids = [q["id"] for q in B.Q]; assert len(ids) == len(set(ids)), "ids dupliqués"
stats = dict(props=0, verifiees=0); problems = []
for qq in B.Q:
    ok_count = sum(p["ok"] for p in qq["props"])
    if qq["type"] == "unique": assert ok_count == 1, (qq["id"], "unique mais", ok_count)
    else: assert ok_count >= 1, qq["id"]
    for p in qq["props"]:
        stats["props"] += 1
        if p["v"] and p["v"].strip() == "RESULT = False":
            p["v"] = None          # vérification triviale : on ne la compte pas
        if p["v"]:
            try: res = run(p["v"])
            except Exception as e:
                problems.append(f"{qq['id']} : vérification en erreur ({e!r}) pour « {p['texte'][:40]} »"); continue
            if res != p["ok"]:
                problems.append(f"CONTRADICTION {qq['id']} : « {p['texte'][:50]} » : correcte={p['ok']} mais vérification={res}")
            stats["verifiees"] += 1
    for pr in qq["prerequis"]: assert pr in ids, (qq["id"], pr)

if problems:
    print("\n".join(problems)); raise SystemExit(1)
root = pathlib.Path(sys.argv[1]) / "qcm" / "bloc1"; root.mkdir(parents=True, exist_ok=True)
for theme, (fname, titre) in THEMES.items():
    questions = []
    for qq in [x for x in B.Q if x["theme"] == theme]:
        props = []
        for i, p in enumerate(qq["props"]):
            d = {"id": "abcdefgh"[i], "texte": p["texte"], "correcte": p["ok"], "explication": p["explication"]}
            if p["v"]: d["verification"] = p["v"]
            props.append(d)
        item = {"id": qq["id"], "niveau": qq["niveau"], "niveau_libelle": LEVELS[qq["niveau"]], "type": qq["type"],
                "difficulte": qq["difficulte"], "notion_evaluee": qq["notion"], "prerequis": qq["prerequis"],
                "source": qq["source"], "enonce": qq["enonce"]}
        if qq["code"]: item["code"] = qq["code"]
        item["propositions"] = props; item["corrige"] = qq["corrige"]
        questions.append(item)
    doc = {"id": f"bloc1_qcm_{fname}", "intitule": titre, "bloc": "bloc1", "theme": theme, "questions": questions}
    (root / f"bloc1_qcm_{fname}.yaml").write_text(yaml.dump(doc, allow_unicode=True, sort_keys=False, width=10**6), encoding="utf-8")
meta = {"id": "bloc1_qcm", "titre": "Banque de QCM — Bloc 1 (Python scientifique)", "bloc": "bloc1",
        "fichiers": [f"bloc1_qcm_{v[0]}" for v in THEMES.values()], "niveaux": LEVELS,
        "format": "chaque proposition peut contenir un champ 'verification' (code Python définissant RESULT) rejoué par outils/qcm_tool.py check"}
(root / "_meta.yaml").write_text(yaml.dump(meta, allow_unicode=True, sort_keys=False, width=10**6), encoding="utf-8")
by_level = collections.Counter(q["niveau"] for q in B.Q)
print(f"{len(B.Q)} questions, {stats['props']} propositions dont {stats['verifiees']} vérifiées par exécution")
print("par niveau :", dict(sorted(by_level.items())))
