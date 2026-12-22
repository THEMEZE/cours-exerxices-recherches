# -*- coding: utf-8 -*-
"""Écrit les YAML du Bloc AM (td/bloc_am/...) à partir de am_part1.py et am_part2.py."""
import sys, yaml, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import am_part1, am_part2

def lit(dumper, data):
    return dumper.represent_scalar('tag:yaml.org,2002:str', data, style='|' if '\n' in data else None)
yaml.add_representer(str, lit)

ORDER = ["id","intitule","td","facultatif","seance","cours_rattache","metadonnees","enonce_intro",
         "accroche_point_cours_essentiel","prerequis","objectifs_pedagogiques_etudiants",
         "objectifs_pedagogiques_enseignants","point_cours","outils_mathematiques","outils_informatiques",
         "algorithmes","difficultes_numeriques","validation_resultats","interpretation_physique",
         "liens_autres_disciplines","remarques_pedagogiques_ecueils_classiques",
         "remarques_pedagogiques_conseils_animation","bilan","exercices_approfondissement","questions"]
TDS = {
 "td01_lecture_donnees": ("blocam_td01","Étape 1 — Lire des fichiers de données (CSV d'oscilloscope, binaire Base64)",1,
    ["blocam_td01_ex01_lecture_csv_oscilloscope","blocam_td01_ex02_decodage_base64_audio"]),
 "td02_spectre_et_modulation": ("blocam_td02","Étape 2 — Spectre d'un signal modulé en amplitude",2,
    ["blocam_td02_ex01_spectre_signal_am"]),
 "td03_demodulation": ("blocam_td03","Étape 3 — Démodulation d'un signal sonore",3,
    ["blocam_td03_ex01_demodulation_audio"]),
 "td04_generation_et_multiplexage": ("blocam_td04","Étape 4 — Générer des signaux modulés ; multiplexage",4,
    ["blocam_td04_ex01_generation_signaux_modules","blocam_td04_ex02_multiplex_data03"]),
}
EX = {**am_part1.EX, **am_part2.EX}
import demos
EX["blocam_td03_ex01_demodulation_audio"]["exercices_approfondissement"].append(demos.AM_BEDROSIAN)
def main():
    root = pathlib.Path(sys.argv[1]) / "td" / "bloc_am"
    for folder,(tid,titre,num,order) in TDS.items():
        d = root / folder; d.mkdir(parents=True, exist_ok=True)
        meta = {"id": tid, "titre": titre,
                "chapitre_cours": "Bloc AM — Modulation d'amplitude / ONIP, Semestre 5",
                "seance": num, "niveau_public": ["ecole_ingenieur", "S5"], "exercices_ordre": order,
                "bloc": "blocam", "titre_bloc": "Bloc AM — Modulation d'amplitude", "numero_td_dans_bloc": num}
        (d/"_meta.yaml").write_text(yaml.dump(meta, allow_unicode=True, sort_keys=False, width=10**6), encoding="utf-8")
        for stem in order:
            ex = EX[stem]
            doc = {k: ex[k] for k in ORDER if k in ex}
            extra = set(ex) - set(ORDER); assert not extra, (stem, extra)
            (d/f"{stem}.yaml").write_text(yaml.dump(doc, allow_unicode=True, sort_keys=False, width=10**6, default_flow_style=False), encoding="utf-8")
            print("écrit", d.name, stem)

if __name__ == "__main__":
    main()
