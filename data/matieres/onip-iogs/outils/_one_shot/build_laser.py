# -*- coding: utf-8 -*-
"""Écrit les YAML du Bloc Laser (td/bloc_laser/...)."""
import sys, yaml, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import laser_part1, laser_part2
from build_am import ORDER, lit  # réutilise l'ordre des clés et le représenteur

TDS = {
 "td01_image_seule": ("bloclaser_td01","Image seule — lecture, barycentre (Profil1.tif)",1,
    ["bloclaser_td01_ex01_lecture_donnees_et_image","bloclaser_td01_ex02_barycentre"]),
 "td02_ajustement_gaussien": ("bloclaser_td02","Image seule — profils, gaussienne, moindres carrés",2,
    ["bloclaser_td02_ex01_profils_et_fonction_gaussienne","bloclaser_td02_ex02_moindres_carres_curve_fit"]),
 "td03_serie_et_facteur_M2": ("bloclaser_td03","Ensemble des 15 images — rayons w(z) et facteur M²",3,
    ["bloclaser_td03_ex01_serie_images_et_rayons","bloclaser_td03_ex02_rayon_et_facteur_M2"]),
 "td04_analyse_critique_et_approfondissements": ("bloclaser_td04","Analyse critique, D4σ, modes de Laguerre-Gauss",4,
    ["bloclaser_td04_ex01_analyse_critique_fond_et_ellipse","bloclaser_td04_ex02_methode_d4sigma","bloclaser_td04_ex03_modes_laguerre_gauss"]),
}
EX = {**laser_part1.EX, **laser_part2.EX}
import demos
_e2 = EX["bloclaser_td04_ex02_methode_d4sigma"]
_e2["exercices_approfondissement"].append(demos.LASER_MOMENTS)
for _item in _e2["point_cours"]:
    _item["texte"] = _item["texte"].replace("Admis ici.", "Démontré dans le premier approfondissement ci-dessous (niveau ENS / X).")
_e3 = EX["bloclaser_td04_ex03_modes_laguerre_gauss"]
_e3["exercices_approfondissement"] = [demos.LASER_LG]      # remplace la démonstration partielle (p = 0 seulement)
root = pathlib.Path(sys.argv[1]) / "td" / "bloc_laser"
for folder,(tid,titre,num,order) in TDS.items():
    d = root / folder; d.mkdir(parents=True, exist_ok=True)
    meta = {"id": tid, "titre": titre,
            "chapitre_cours": "Bloc Laser — Faisceaux laser et facteur M² / ONIP, Semestre 5",
            "seance": num, "niveau_public": ["ecole_ingenieur", "S5"], "exercices_ordre": order,
            "bloc": "bloclaser", "titre_bloc": "Bloc Laser — Caractérisation de faisceaux laser", "numero_td_dans_bloc": num}
    (d/"_meta.yaml").write_text(yaml.dump(meta, allow_unicode=True, sort_keys=False, width=10**6), encoding="utf-8")
    for stem in order:
        ex = EX[stem]
        extra = set(ex) - set(ORDER); assert not extra, (stem, extra)
        doc = {k: ex[k] for k in ORDER if k in ex}
        (d/f"{stem}.yaml").write_text(yaml.dump(doc, allow_unicode=True, sort_keys=False, width=10**6, default_flow_style=False), encoding="utf-8")
        print("écrit", d.name, stem)
