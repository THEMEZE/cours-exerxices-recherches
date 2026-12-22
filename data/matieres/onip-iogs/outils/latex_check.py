#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Contrôle de compilation LaTeX des YAML (td/ et qcm/).

Ce n'est PAS le générateur officiel du projet (non fourni) : c'est un rendu
minimal (XeLaTeX + amsmath/enumitem/listings) qui détecte les erreurs LaTeX
dans les textes : accolades non fermées, mode math non fermé, environnement
non apparié, macro inconnue. Une macro définie dans le préambule du vrai
générateur (non visible ici) apparaîtra comme « Undefined control sequence » :
elle doit alors être comparée au préambule réel.

Usage : python outils/latex_check.py [racine] [filtre_sous_chaine]
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

PREAMBLE = r"""\documentclass[10pt,a4paper]{article}
\usepackage[margin=2cm]{geometry}
\usepackage{fontspec}
\setmainfont{DejaVu Serif}
\setmonofont{DejaVu Sans Mono}
\usepackage{amsmath,amssymb,amsfonts,enumitem,graphicx,xcolor}
% \up{e} : macro déjà présente dans le contenu d'origine (babel-french) ;
% définie ici pour que le contrôle ne la signale pas comme erreur.
\providecommand{\up}[1]{\textsuperscript{#1}}
\begin{document}
"""


def txt(v):
    return v if isinstance(v, str) else str(v)


def render_items(title, items, keys):
    out = [r"\subsection*{%s}" % title]
    for it in items or []:
        if not isinstance(it, dict):
            out.append(txt(it).replace('_', '\\_') + "\n")
            continue
        for k in keys:
            if k in it:
                out.append(r"\par\noindent{\bfseries %s} " % k.replace("_", " ") if k.startswith("question") else "")
                val = txt(it[k])
                if k == "niveau":      # identifiant, pas du LaTeX
                    val = val.replace("_", "\\_")
                out.append(val + "\n")
        out.append(r"\medskip")
    return "\n".join(out)


GENERIC = ["titre", "discipline", "niveau", "question_d_accroche", "texte", "enonce", "correction"]


def render_exercise(ex):
    out = [r"\section*{Exercice \texttt{%s}}" % ex.get("id", "?").replace("_", r"\_")]
    out.append(txt(ex.get("intitule", "")) + "\n")
    out.append(txt(ex.get("enonce_intro", "")) + "\n")
    for key, val in ex.items():
        if key in ("id", "intitule", "td", "facultatif", "seance", "cours_rattache",
                   "metadonnees", "enonce_intro", "questions", "schemas_proposes"):
            continue
        if isinstance(val, list):
            out.append(render_items(key.replace("_", " "), val, GENERIC))
    for q in ex.get("questions", []) or []:
        out.append(r"\subsection*{Question %s}" % txt(q.get("id", "?")))
        for k in ("enonce", "coup_de_pouce", "correction"):
            if k in q:
                out.append(txt(q[k]) + "\n")
        for s in q.get("solution", []) or []:
            out.append(r"\paragraph{%s}" % txt(s.get("titre", "")))
            out.append(txt(s.get("texte", "")) + "\n")
    return "\n".join(out)


def render_qcm(doc):
    out = []
    for q in doc.get("questions", []) or []:
        out.append(r"\section*{QCM %s}" % txt(q.get("id", "?")).replace("_", r"\_"))
        out.append(txt(q.get("enonce", "")) + "\n")
        for p in q.get("propositions", []) or []:
            out.append(txt(p.get("texte", "")) + "\n")
            out.append(txt(p.get("explication", "")) + "\n")
        out.append(txt(q.get("corrige", "")) + "\n")
    return "\n".join(out)


def compile_tex(body, name, workdir):
    tex = workdir / f"{name}.tex"
    tex.write_text(PREAMBLE + body + "\n\\end{document}\n", encoding="utf-8")
    r = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error", tex.name],
                       cwd=workdir, capture_output=True, text=True, timeout=180)
    log = (workdir / f"{name}.log").read_text(encoding="utf-8", errors="replace")
    errs = re.findall(r"^! .*?$(?:\n.*?){0,3}", log, re.M)
    return r.returncode == 0, errs[:3]


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    flt = sys.argv[2] if len(sys.argv) > 2 else ""
    files = sorted(p for p in list((root / "td").rglob("*.yaml")) + list((root / "qcm").rglob("*.yaml"))
                   if p.name != "_meta.yaml" and flt in str(p))
    bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        wd = Path(tmp)
        for p in files:
            doc = yaml.safe_load(p.read_text(encoding="utf-8"))
            if not isinstance(doc, dict):
                continue
            body = render_qcm(doc) if "qcm" in p.parts else render_exercise(doc)
            ok, errs = compile_tex(body, "t", wd)
            print(("OK     " if ok else "ÉCHEC  ") + str(p.relative_to(root)))
            if not ok:
                bad += 1
                for e in errs:
                    print("       " + e.replace("\n", "\n       "))
    print(f"=> {len(files)-bad}/{len(files)} fichiers compilent")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
