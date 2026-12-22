#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Outil de la banque de QCM ONIP.

    python outils/qcm_tool.py check [racine]   # schéma + REJEU des vérifications exécutables
    python outils/qcm_tool.py pdf   [racine]   # questionnaire.pdf et corrige.pdf (xelatex)
    python outils/qcm_tool.py html  [racine]   # page HTML interactive autonome

Le format YAML est propre à ONIP (le fichier QCM du projet de référence IPSA est vide :
aucun schéma n'a pu être réutilisé). Chaque proposition peut porter ``verification`` :
code Python qui définit ``RESULT`` (booléen) = vérité de la proposition.
"""
import contextlib
import html as htmllib
import io
import re
import subprocess
import sys
import tempfile
import warnings
from pathlib import Path

import numpy as np
import yaml

warnings.filterwarnings("ignore")
REQUIRED_Q = {"id", "niveau", "type", "enonce", "propositions", "corrige", "notion_evaluee", "difficulte"}


def load_bank(root):
    files = sorted((root / "qcm" / "bloc1").glob("bloc1_qcm_*.yaml"))
    return [(f, yaml.safe_load(f.read_text(encoding="utf-8"))) for f in files]


def _out(code):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(code, {"np": np})
    return buf.getvalue().strip()


def run_verification(code):
    from scipy.optimize import curve_fit
    import math
    ns = {"np": np, "math": math, "curve_fit": curve_fit, "out": _out}
    exec(code, ns)
    return bool(ns["RESULT"])


def check(root):
    errors, n_q, n_p, n_v = [], 0, 0, 0
    all_ids = set()
    bank = load_bank(root)
    for _, doc in bank:
        all_ids |= {q["id"] for q in doc["questions"]}
    for f, doc in bank:
        for q in doc["questions"]:
            n_q += 1
            miss = REQUIRED_Q - q.keys()
            if miss:
                errors.append(f"{q.get('id')}: clés manquantes {sorted(miss)}")
            props = q["propositions"]
            n_ok = sum(p["correcte"] for p in props)
            if q["type"] == "unique" and n_ok != 1:
                errors.append(f"{q['id']}: type unique mais {n_ok} bonnes réponses")
            if q["type"] == "multiple" and n_ok < 1:
                errors.append(f"{q['id']}: aucune bonne réponse")
            if not 2 <= len(props) <= 6:
                errors.append(f"{q['id']}: {len(props)} propositions")
            for pr in q.get("prerequis", []):
                if pr not in all_ids:
                    errors.append(f"{q['id']}: prérequis inconnu {pr}")
            for p in props:
                n_p += 1
                if not p.get("explication"):
                    errors.append(f"{q['id']}/{p['id']}: explication manquante")
                if "verification" in p:
                    n_v += 1
                    try:
                        if run_verification(p["verification"]) != p["correcte"]:
                            errors.append(f"{q['id']}/{p['id']}: CONTRADICTION entre 'correcte' et la vérification")
                    except Exception as exc:  # noqa: BLE001
                        errors.append(f"{q['id']}/{p['id']}: vérification en erreur : {exc!r}")
    print(f"{n_q} questions, {n_p} propositions, {n_v} vérifications rejouées")
    for e in errors:
        print("ERREUR", e)
    print(f"=> {len(errors)} erreur(s)")
    return 1 if errors else 0


# ----------------------------------------------------------------------------- PDF
PREAMBLE = r"""\documentclass[10pt,a4paper]{article}
\usepackage[margin=1.8cm]{geometry}
\usepackage{fontspec}
\setmainfont{DejaVu Serif}\setmonofont{DejaVu Sans Mono}
\usepackage{amsmath,amssymb,enumitem,xcolor,fancyvrb}
\providecommand{\up}[1]{\textsuperscript{#1}}
\setlength{\parindent}{0pt}
\begin{document}
"""


def build_tex(bank, corrige):
    out = [r"\section*{Banque de QCM --- Bloc 1 (ONIP, IOGS)%s}" % (" --- Corrigé" if corrige else "")]
    for _, doc in bank:
        out.append(r"\subsection*{%s}" % doc["intitule"].replace("&", r"\&"))
        for q in doc["questions"]:
            ident = q["id"].replace("_", r"\_")
            out.append(r"\bigskip\noindent{\bfseries %s} \hfill {\small niveau %d --- %s --- %s}\\" % (
                ident, q["niveau"], q["niveau_libelle"], "plusieurs réponses" if q["type"] == "multiple" else "une réponse"))
            out.append(q["enonce"] + "\n")
            if q.get("code"):
                out.append("\\begin{Verbatim}[frame=single,fontsize=\\small]\n" + q["code"] + "\n\\end{Verbatim}\n")
            out.append(r"\begin{itemize}[leftmargin=1.2cm,itemsep=2pt]")
            for p in q["propositions"]:
                mark = ("$\\boxtimes$" if p["correcte"] else "$\\square$") if corrige else "$\\square$"
                body = "%s %s" % (mark, p["texte"])
                if corrige:
                    body += r" \par{\small\color{gray}%s}" % p["explication"]
                out.append(r"\item[] " + body)
            out.append(r"\end{itemize}")
            if corrige:
                out.append(r"{\small\textbf{Corrigé.} %s\\ \textit{Notion : %s. Source : %s.}}" % (
                    q["corrige"], q["notion_evaluee"], q["source"].replace("_", r"\_")))
    return PREAMBLE + "\n".join(out) + "\n\\end{document}\n"


def make_pdf(root):
    bank = load_bank(root)
    dest = root / "qcm" / "bloc1" / "pdf"
    dest.mkdir(exist_ok=True)
    for corrige, name in ((False, "bloc1_qcm_questionnaire"), (True, "bloc1_qcm_corrige")):
        with tempfile.TemporaryDirectory() as tmp:
            tex = Path(tmp) / f"{name}.tex"
            tex.write_text(build_tex(bank, corrige), encoding="utf-8")
            for _ in range(2):
                r = subprocess.run(["xelatex", "-interaction=nonstopmode", tex.name], cwd=tmp,
                                   capture_output=True, text=True, timeout=300)
            pdf = Path(tmp) / f"{name}.pdf"
            if not pdf.exists():
                log = (Path(tmp) / f"{name}.log").read_text(errors="replace")
                i = log.find("! ")
                print("ÉCHEC", name, log[i:i + 300])
                return 1
            (dest / pdf.name).write_bytes(pdf.read_bytes())
            print("PDF écrit :", dest / pdf.name)
    return 0


# ---------------------------------------------------------------------------- HTML
def tex2html(s):
    s = htmllib.escape(s, quote=False)
    s = re.sub(r"\\texttt\{(.*?)\}", r"<code>\1</code>", s)
    s = re.sub(r"\{\\bf (.*?)\}", r"<b>\1</b>", s)
    s = re.sub(r"\\up\{(.*?)\}", r"<sup>\1</sup>", s)
    s = s.replace("\\_", "_").replace("\\%", "%").replace("\\&", "&amp;").replace("\\#", "#")
    return s


def make_html(root):
    bank = load_bank(root)
    parts = ["""<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>QCM ONIP — Bloc 1</title>
<script>window.MathJax={tex:{inlineMath:[['$','$']]}};</script>
<script async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
<style>:root{color-scheme:light dark;--bg:#fff;--fg:#1a1a1a;--ok:#1b7f3b;--ko:#b3261e;--bd:#999}
@media(prefers-color-scheme:dark){:root{--bg:#161616;--fg:#eee;--ok:#5fd98a;--ko:#ff8a80;--bd:#666}}
body{background:var(--bg);color:var(--fg);font:16px/1.5 system-ui,sans-serif;max-width:820px;margin:auto;padding:1rem}
.q{border:1px solid var(--bd);border-radius:8px;padding:.8rem 1rem;margin:1rem 0}
pre{overflow-x:auto;background:rgba(128,128,128,.15);padding:.5rem;border-radius:6px}
label{display:block;margin:.3rem 0;cursor:pointer}.ok{color:var(--ok)}.ko{color:var(--ko)}.expl{font-size:.9em;margin-left:1.6rem;display:none}
button{margin:.4rem .4rem 0 0}small{opacity:.75}</style></head><body><h1>QCM ONIP — Bloc 1</h1>
<p><small>Questions générées depuis le YAML du projet. Cochez, puis « Corriger ».</small></p>"""]
    for _, doc in bank:
        parts.append("<h2>%s</h2>" % htmllib.escape(doc["intitule"]))
        for q in doc["questions"]:
            qid = q["id"]
            parts.append('<div class="q" id="%s"><b>%s</b> <small>niveau %d — %s — %s</small><p>%s</p>' % (
                qid, qid, q["niveau"], htmllib.escape(q["niveau_libelle"]),
                "plusieurs réponses" if q["type"] == "multiple" else "une réponse", tex2html(q["enonce"])))
            if q.get("code"):
                parts.append("<pre>%s</pre>" % htmllib.escape(q["code"]))
            kind = "checkbox" if q["type"] == "multiple" else "radio"
            for p in q["propositions"]:
                parts.append('<label data-ok="%d"><input type="%s" name="%s"> %s<div class="expl">%s</div></label>' % (
                    1 if p["correcte"] else 0, kind, qid, tex2html(p["texte"]), tex2html(p["explication"])))
            parts.append('<button onclick="corr(\'%s\')">Corriger</button><div class="expl corrige" style="margin-left:0">%s</div></div>'
                         % (qid, "<b>Corrigé.</b> " + tex2html(q["corrige"])))
    parts.append("""<script>function corr(id){const q=document.getElementById(id);let all=true;
q.querySelectorAll('label').forEach(l=>{const c=l.querySelector('input').checked,ok=l.dataset.ok==='1';
l.classList.toggle('ok',ok);l.classList.toggle('ko',c&&!ok);if(c!==ok)all=false;l.querySelector('.expl').style.display='block'});
q.querySelector('.corrige').style.display='block';
if(window.MathJax&&MathJax.typesetPromise)MathJax.typesetPromise([q])}</script></body></html>""")
    dest = root / "qcm" / "bloc1" / "html"
    dest.mkdir(exist_ok=True)
    (dest / "bloc1_qcm_interactif.html").write_text("\n".join(parts), encoding="utf-8")
    print("HTML écrit :", dest / "bloc1_qcm_interactif.html")
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    root = Path(sys.argv[2] if len(sys.argv) > 2 else ".").resolve()
    sys.exit({"check": check, "pdf": make_pdf, "html": make_html}[cmd](root))
