#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Visionneuse des fiches d'encadrement de TD (fichiers YAML).

Principe : chaque fichier ``td_*.yaml`` = un bloc. Le script les charge tous
(comme une petite base de données) et permet de choisir ce que l'on veut voir.

Installation (une fois) :
    python -m pip install pyyaml

Exemples :
    python td_viewer.py                      # menu interactif
    python td_viewer.py list                 # liste des exercices
    python td_viewer.py show ex4             # tout l'exercice 4
    python td_viewer.py show ex4 -s original,questions
    python td_viewer.py show ex2 ex3 -s debogage
    python td_viewer.py show all -s remarques      # remarques de TOUS les exercices
    python td_viewer.py search aliasing      # recherche plein texte
    python td_viewer.py bloc                 # infos générales + synthèse du bloc
    python td_viewer.py sections             # sections disponibles
"""

from __future__ import annotations

import argparse
import shutil
import sys
import textwrap
import unicodedata
from pathlib import Path
from typing import Any, Iterator

import yaml

# ---------------------------------------------------------------------------
# Sections : nom court -> clés du YAML correspondantes
# ---------------------------------------------------------------------------
SECTION_ALIASES: dict[str, list[str]] = {
    "objectif": ["objectif", "notions", "notions_python"],
    "deroulement": ["deroulement_attendu"],
    "resultat": [
        "resultat_attendu",
        "sortie_attendue_apres_correction",
        "sortie_observee_original",
    ],
    "vigilance": ["points_de_vigilance"],
    "erreurs": ["erreurs_frequentes"],
    "questions": ["questions_a_poser"],
    "remarques": ["remarques_encadrant"],
    "original": ["analyse_original"],
    "modifie": ["analyse_modifie"],
    "debogage": ["demarche_de_debogage_conseillee"],
    "tests": ["cas_de_test_suggeres"],
    "avance": ["pour_aller_plus_loin"],
}

HEADER_KEYS = ["type", "fichiers", "duree_estimee_min"]
NON_SECTION_KEYS = {"id", "titre", *HEADER_KEYS}

USE_COLOR = False


# ---------------------------------------------------------------------------
# Mise en forme
# ---------------------------------------------------------------------------
def color(text: str, code: str) -> str:
    return f"\033[{code}m{text}\033[0m" if USE_COLOR else text


def bold(t: str) -> str:
    return color(t, "1")


def cyan(t: str) -> str:
    return color(t, "36")


def yellow(t: str) -> str:
    return color(t, "33")


def dim(t: str) -> str:
    return color(t, "2")


def term_width() -> int:
    return max(60, min(shutil.get_terminal_size((100, 20)).columns, 110))


def wrap(prefix: str, text: Any, indent: int) -> list[str]:
    """Texte (éventuellement multi-lignes) avec retour à la ligne propre."""
    pad = "  " * indent
    text = str(text)
    if "\n" in text:
        out = [pad + prefix.rstrip()] if prefix else []
        out += [pad + "  " + line for line in text.rstrip().splitlines()]
        return out
    return textwrap.wrap(
        prefix + text,
        width=term_width(),
        initial_indent=pad,
        subsequent_indent=pad + " " * len(prefix),
    ) or [pad + prefix]


def render(value: Any, indent: int = 0) -> list[str]:
    """Convertit récursivement dict / liste / texte en lignes lisibles."""
    pad = "  " * indent
    lines: list[str] = []
    if isinstance(value, dict):
        for key, val in value.items():
            if isinstance(val, (dict, list)):
                lines.append(f"{pad}{cyan(str(key))} :")
                lines += render(val, indent + 1)
            else:
                lines += wrap(f"{cyan(str(key))} : ", val, indent)
    elif isinstance(value, list):
        for item in value:
            if isinstance(item, dict):
                sub = render(item, indent + 1)
                if sub:
                    sub[0] = pad + "• " + sub[0].lstrip()
                lines += sub
            elif isinstance(item, list):
                lines += render(item, indent + 1)
            else:
                lines += wrap("• ", item, indent)
    else:
        lines += wrap("", value, indent)
    return lines


def title(text: str, char: str = "=") -> None:
    print()
    print(bold(text))
    print(char * min(len(text), term_width()))


# ---------------------------------------------------------------------------
# Chargement (la "base de données")
# ---------------------------------------------------------------------------
def load_blocs(directory: Path, pattern: str) -> list[dict[str, Any]]:
    blocs = []
    for path in sorted(directory.glob(pattern)):
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        except yaml.YAMLError as err:
            print(f"[erreur YAML] {path.name} : {err}", file=sys.stderr)
            continue
        bloc = data.get("bloc", {})
        name = bloc.get("nom") or data.get("metadata", {}).get("bloc") or path.stem
        blocs.append({"nom": name, "file": path.name, "meta": data.get("metadata", {}), "bloc": bloc})
    return blocs


def all_exercises(blocs: list[dict[str, Any]], bloc_filter: str | None) -> list[dict[str, Any]]:
    exos = []
    for b in blocs:
        if bloc_filter and norm(bloc_filter) not in norm(b["nom"]):
            continue
        for ex in b["bloc"].get("exercices", []):
            exos.append({"bloc": b["nom"], "ex": ex})
    return exos


def norm(text: str) -> str:
    """Minuscule + sans accents, pour la recherche."""
    text = unicodedata.normalize("NFD", str(text).lower())
    return "".join(c for c in text if unicodedata.category(c) != "Mn")


# ---------------------------------------------------------------------------
# Affichage d'un exercice
# ---------------------------------------------------------------------------
def resolve_keys(ex: dict[str, Any], wanted: list[str] | None) -> list[str]:
    """Traduit les noms de sections demandés en clés présentes dans l'exercice."""
    available = [k for k in ex if k not in NON_SECTION_KEYS]
    if not wanted or "all" in wanted or "tout" in wanted:
        return available
    keys: list[str] = []
    for w in wanted:
        candidates = SECTION_ALIASES.get(w, [w])
        for c in candidates:
            for k in available:
                if (k == c or k.startswith(c)) and k not in keys:
                    keys.append(k)
    return keys


def show_exercise(entry: dict[str, Any], wanted: list[str] | None) -> None:
    ex = entry["ex"]
    title(f"[{entry['bloc']}] {ex.get('id', '?')} - {ex.get('titre', '(sans titre)')}")
    for k in HEADER_KEYS:
        if k in ex:
            print("\n".join(render({k: ex[k]})))
    for key in resolve_keys(ex, wanted):
        print()
        print(yellow(f"--- {key} ---"))
        print("\n".join(render(ex[key])))


def find_exercises(exos: list[dict[str, Any]], ids: list[str]) -> list[dict[str, Any]]:
    if any(i.lower() in ("all", "tout") for i in ids):
        return exos
    found = []
    for i in ids:
        matches = [e for e in exos if norm(e["ex"].get("id", "")) == norm(i)]
        if not matches:
            print(f"Exercice introuvable : {i}", file=sys.stderr)
        found += matches
    return found


# ---------------------------------------------------------------------------
# Commandes
# ---------------------------------------------------------------------------
def cmd_list(exos: list[dict[str, Any]]) -> None:
    title("Exercices disponibles")
    for n, e in enumerate(exos, 1):
        ex = e["ex"]
        duree = f"{ex['duree_estimee_min']} min" if "duree_estimee_min" in ex else "-"
        print(f"{n:>2}. [{e['bloc']}] {bold(ex.get('id', '?')):<12} {ex.get('titre', '')}  ({duree})")


def cmd_sections() -> None:
    title("Sections utilisables avec -s")
    for alias, keys in SECTION_ALIASES.items():
        print(f"  {cyan(alias):<22} -> {', '.join(keys)}")
    print("\n  'all' (par défaut) affiche tout. Vous pouvez aussi donner un nom de clé exact du YAML.")


def cmd_extra(blocs: list[dict[str, Any]], bloc_filter: str | None) -> None:
    """Affiche les 'pour_aller_plus_loin' de chaque exercice + les exercices
    supplémentaires de fin de bloc (élèves ayant fini en avance)."""
    found_any = False
    for b in blocs:
        if bloc_filter and norm(bloc_filter) not in norm(b["nom"]):
            continue
        for ex in b["bloc"].get("exercices", []):
            if ex.get("pour_aller_plus_loin"):
                found_any = True
                title(f"[{b['nom']}] {ex.get('id', '?')} - {ex.get('titre', '')} : pour aller plus loin")
                print("\n".join(render(ex["pour_aller_plus_loin"])))
        extra = b["bloc"].get("exercices_supplementaires_fin_de_bloc")
        if extra:
            found_any = True
            title(f"[{b['nom']}] Exercices supplémentaires de fin de bloc")
            print("\n".join(render(extra)))
    if not found_any:
        print("Aucun exercice supplémentaire trouvé (section 'pour_aller_plus_loin' ou "
              "'exercices_supplementaires_fin_de_bloc' absente des fichiers chargés).")


def cmd_bloc(blocs: list[dict[str, Any]], bloc_filter: str | None) -> None:
    for b in blocs:
        if bloc_filter and norm(bloc_filter) not in norm(b["nom"]):
            continue
        title(f"BLOC : {b['nom']}  ({b['file']})")
        content = {k: v for k, v in b["bloc"].items() if k != "exercices"}
        print("\n".join(render(content)))


def walk(value: Any, path: tuple[str, ...] = ()) -> Iterator[tuple[tuple[str, ...], str]]:
    if isinstance(value, dict):
        for k, v in value.items():
            yield from walk(v, path + (str(k),))
    elif isinstance(value, list):
        for v in value:
            yield from walk(v, path)
    else:
        yield path, str(value)


def cmd_search(exos: list[dict[str, Any]], query: str) -> None:
    q = norm(query)
    hits = 0
    title(f"Recherche : « {query} »")
    for e in exos:
        ex = e["ex"]
        for path, text in walk(ex):
            if q in norm(text) or q in norm(" ".join(path)):
                hits += 1
                snippet = text.replace("\n", " ")
                if len(snippet) > 160:
                    i = max(0, norm(snippet).find(q) - 50)
                    snippet = "..." + snippet[i:i + 150] + "..."
                print(f"{bold(ex.get('id', '?'))} > {cyan(' > '.join(path))}")
                print(f"    {snippet}")
    if not hits:
        print("Aucun résultat.")
    else:
        print(dim(f"\n{hits} résultat(s)."))


def ask(prompt: str) -> str:
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return "q"


def cmd_menu(exos: list[dict[str, Any]]) -> None:
    section_names = list(SECTION_ALIASES)
    while True:
        cmd_list(exos)
        print("\nNuméro(s) d'exercice (ex : 2 ou 2,4), 'a' = tous, 's' = recherche, 'q' = quitter")
        choice = ask("> ")
        if choice.lower() in ("q", "quit", "exit"):
            return
        if choice.lower() == "s":
            cmd_search(exos, ask("Mot à chercher : "))
            continue
        if choice.lower() == "a":
            selected = exos
        else:
            try:
                idx = [int(x) for x in choice.replace(" ", "").split(",") if x]
                selected = [exos[i - 1] for i in idx if 1 <= i <= len(exos)]
            except ValueError:
                print("Entrée non comprise.")
                continue
        if not selected:
            print("Aucun exercice sélectionné.")
            continue

        print("\nSections à afficher :")
        for n, name in enumerate(section_names, 1):
            print(f"  {n:>2}. {name}")
        print("  Numéros séparés par des virgules, ou Entrée = tout")
        sel = ask("> ")
        wanted = None
        if sel and sel.lower() not in ("all", "tout"):
            try:
                wanted = [section_names[int(x) - 1] for x in sel.replace(" ", "").split(",") if x]
            except (ValueError, IndexError):
                print("Entrée non comprise, affichage complet.")
        for e in selected:
            show_exercise(e, wanted)
        print()
        ask("Entrée pour revenir au menu...")


# ---------------------------------------------------------------------------
# Programme principal
# ---------------------------------------------------------------------------
def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Visionneuse de fiches d'encadrement de TD (YAML).")
    p.add_argument("--dir", type=Path, default=Path(__file__).resolve().parent,
                   help="dossier contenant les fichiers YAML (défaut : dossier du script)")
    p.add_argument("--pattern", default="td_*.yaml", help="motif des fichiers (défaut : td_*.yaml)")
    p.add_argument("--bloc", help="ne garder que les blocs dont le nom contient ce texte")
    p.add_argument("--no-color", action="store_true", help="désactiver les couleurs")
    sub = p.add_subparsers(dest="command")

    sub.add_parser("list", help="lister les exercices")
    sub.add_parser("sections", help="lister les sections disponibles")
    sub.add_parser("menu", help="menu interactif (par défaut)")
    sub.add_parser("bloc", help="informations générales et synthèse du bloc")
    sub.add_parser("extra", help="exercices pour les élèves ayant fini en avance")

    s = sub.add_parser("show", help="afficher un ou plusieurs exercices")
    s.add_argument("ids", nargs="+", help="ex : ex4  ex2 ex3  ou  all")
    s.add_argument("-s", "--sections", default="all",
                   help="sections séparées par des virgules (voir la commande 'sections')")

    q = sub.add_parser("search", help="recherche plein texte")
    q.add_argument("query")
    return p


def main() -> None:
    global USE_COLOR
    args = build_parser().parse_args()
    USE_COLOR = sys.stdout.isatty() and not args.no_color

    blocs = load_blocs(args.dir, args.pattern)
    if not blocs:
        sys.exit(f"Aucun fichier '{args.pattern}' trouvé dans {args.dir}")
    exos = all_exercises(blocs, args.bloc)

    command = args.command or "menu"
    if command == "list":
        cmd_list(exos)
    elif command == "sections":
        cmd_sections()
    elif command == "bloc":
        cmd_bloc(blocs, args.bloc)
    elif command == "extra":
        cmd_extra(blocs, args.bloc)
    elif command == "search":
        cmd_search(exos, args.query)
    elif command == "show":
        wanted = [w.strip() for w in args.sections.split(",") if w.strip()]
        for entry in find_exercises(exos, args.ids):
            show_exercise(entry, wanted)
    else:
        cmd_menu(exos)


if __name__ == "__main__":
    main()
