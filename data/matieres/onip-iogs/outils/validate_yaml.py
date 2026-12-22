#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Validateur du projet ONIP.

Le générateur de site/PDF n'étant pas fourni avec le projet, ce validateur ne
prétend PAS remplacer sa validation : il vérifie le schéma OBSERVÉ dans le
projet de référence ``mecanique-de-point-ipsa`` (65 exercices examinés) et les
conventions de nommage ONIP.

Usage : python outils/validate_yaml.py [racine_du_projet]
Code de sortie : 0 si aucune erreur (les avertissements ne bloquent pas).
"""
import py_compile
import re
import sys
from pathlib import Path

import yaml

# Clés observées dans les 65 exercices IPSA ------------------------------------
KEYS_IPSA = {
    "id", "intitule", "td", "facultatif", "seance", "cours_rattache", "metadonnees",
    "enonce_intro", "prerequis", "objectifs_pedagogiques_etudiants",
    "objectifs_pedagogiques_enseignants", "point_cours",
    "remarques_pedagogiques_ecueils_classiques",
    "remarques_pedagogiques_conseils_animation", "bilan", "aller_plus_loin",
    "accroche_point_cours_essentiel", "outils_mathematiques",
    "liens_autres_disciplines", "questions", "schemas_proposes",
}
# Extensions ONIP : à confirmer avec le générateur (peuvent être ignorées par lui)
KEYS_ONIP = {
    "outils_informatiques", "algorithmes", "difficultes_numeriques",
    "validation_resultats", "interpretation_physique", "exercices_approfondissement",
    "materiel", "securite", "manipulation", "attention",
}
REQUIRED_EX = {"id", "intitule", "td", "questions"}
REQUIRED_META = {"id", "titre", "exercices_ordre"}
ID_RE = re.compile(r"^bloc[a-z0-9]*_td\d{2}_ex\d{2}$")
META_RE = re.compile(r"^bloc[a-z0-9]*_td\d{2}$")


class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def err(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)


def load(path, rep):
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        rep.err(f"{path}: YAML invalide : {exc}")
        return None


def check_td(root, rep):
    ids = {}
    for meta_path in sorted((root / "td").glob("*/*/_meta.yaml")):
        folder = meta_path.parent
        meta = load(meta_path, rep)
        if not isinstance(meta, dict):
            continue
        for k in REQUIRED_META - meta.keys():
            rep.err(f"{meta_path}: clé manquante '{k}'")
        if not META_RE.match(str(meta.get("id", ""))):
            rep.err(f"{meta_path}: id '{meta.get('id')}' ne respecte pas bloc<X>_tdNN")
        if not re.match(r"^td\d{2}_", folder.name):
            rep.warn(f"{folder}: nom de dossier hors convention tdNN_<nom>")
        if not folder.parent.name.startswith("bloc"):
            rep.warn(f"{folder}: dossier parent hors convention bloc*")
        order = meta.get("exercices_ordre", []) or []
        files = {p.stem for p in folder.glob("*.yaml") if p.name != "_meta.yaml"}
        for stem in order:
            if stem not in files:
                rep.err(f"{meta_path}: '{stem}' listé dans exercices_ordre mais fichier absent")
        for stem in files - set(order):
            rep.warn(f"{folder}: {stem}.yaml absent de exercices_ordre (non généré ?)")
        for stem in order:
            p = folder / f"{stem}.yaml"
            if not p.exists():
                continue
            ex = load(p, rep)
            if not isinstance(ex, dict):
                continue
            for k in REQUIRED_EX - ex.keys():
                rep.err(f"{p}: clé obligatoire manquante '{k}'")
            if not ID_RE.match(str(ex.get("id", ""))):
                rep.err(f"{p}: id '{ex.get('id')}' hors convention bloc<X>_tdNN_exNN")
            if not stem.startswith(str(ex.get("id", "")) + "_") and stem != ex.get("id"):
                rep.warn(f"{p}: le nom de fichier ne commence pas par l'id")
            if ex.get("td") != meta.get("id"):
                rep.err(f"{p}: td='{ex.get('td')}' != id du _meta '{meta.get('id')}'")
            if ex.get("id") in ids:
                rep.err(f"{p}: id dupliqué (déjà dans {ids[ex.get('id')]})")
            ids[ex.get("id")] = p
            unknown = set(ex) - KEYS_IPSA - KEYS_ONIP
            if unknown:
                rep.warn(f"{p}: clés inconnues {sorted(unknown)}")
            qs = ex.get("questions") or []
            qids = [q.get("id") for q in qs if isinstance(q, dict)]
            if len(qids) != len(set(qids)):
                rep.err(f"{p}: identifiants de questions dupliqués")
            for q in qs:
                for k in ("id", "enonce"):
                    if k not in q:
                        rep.err(f"{p}: question sans '{k}'")
                for k in ("coup_de_pouce", "correction"):
                    if k not in q:
                        rep.warn(f"{p}: question {q.get('id')} sans '{k}'")
            for k in ("outils_mathematiques", "accroche_point_cours_essentiel",
                      "liens_autres_disciplines"):
                if k not in ex:
                    rep.warn(f"{p.name}: rubrique IPSA '{k}' absente")
            for item in ex.get("exercices_approfondissement", []) or []:
                for k in ("niveau", "titre", "enonce", "correction"):
                    if k not in item:
                        rep.err(f"{p}: approfondissement sans '{k}'")
    return ids


def check_python(root, rep):
    n = 0
    for py in sorted(root.rglob("*.py")):
        if "__pycache__" in py.parts or "_one_shot" in py.parts:
            continue
        try:
            py_compile.compile(str(py), doraise=True, cfile="/tmp/_pyc_check")
            n += 1
        except py_compile.PyCompileError as exc:
            rep.err(f"{py}: erreur de syntaxe : {exc.msg}")
    return n


def check_py_references(root, rep):
    """Chaque \\texttt{nom.py} cité dans un YAML doit exister quelque part."""
    existing = {p.name for p in root.rglob("*.py")}
    pat = re.compile(r"\\texttt\{([A-Za-z0-9_\\]+?\.py)\}")
    for y in sorted((root / "td").rglob("*.yaml")):
        for name in set(pat.findall(y.read_text(encoding="utf-8"))):
            name = name.replace("\\_", "_").replace("\\", "")
            if name not in existing:
                rep.warn(f"{y.name}: fichier Python cité introuvable : {name}")


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    rep = Report()
    ids = check_td(root, rep)
    for yml in sorted(root.glob("qcm/**/*.yaml")):
        load(yml, rep)
    for yml in sorted((root / "fichiers").rglob("*.yaml")):
        load(yml, rep)
    npy = check_python(root, rep)
    check_py_references(root, rep)
    print(f"Exercices validés : {len(ids)} | scripts Python compilés : {npy}")
    for w in rep.warnings:
        print("AVERTISSEMENT", w)
    for e in rep.errors:
        print("ERREUR", e)
    print(f"=> {len(rep.errors)} erreur(s), {len(rep.warnings)} avertissement(s)")
    sys.exit(1 if rep.errors else 0)


if __name__ == "__main__":
    main()
