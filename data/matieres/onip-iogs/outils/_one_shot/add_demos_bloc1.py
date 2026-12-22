# -*- coding: utf-8 -*-
"""Ajoute 3 démonstrations aux YAML du Bloc 1 (insertion textuelle : le reste du fichier n'est pas réécrit)."""
import re, sys, yaml, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import demos
def lit(dumper, data):
    return dumper.represent_scalar('tag:yaml.org,2002:str', data, style='|' if '\n' in data else None)
yaml.add_representer(str, lit)
root = pathlib.Path(sys.argv[1]) / "td" / "bloc1"
targets = {"td01_introduction/bloc1_td01_ex04_signal_sinusoidal_first_try.yaml": demos.B1_POISSON,
           "td01_introduction/bloc1_td01_ex05_regression_lineaire_bruitee.yaml": demos.B1_GM,
           "td03_seance3/bloc1_td03_ex01_fft_1d.yaml": demos.B1_WINDOWS}
for rel, item in targets.items():
    p = root / rel; txt = p.read_text(encoding="utf-8")
    before = yaml.safe_load(txt)
    if any(a["titre"] == item["titre"] for a in before["exercices_approfondissement"]):
        print("déjà présent :", rel); continue
    m = re.search(r"\n\nquestions:", txt); assert m, rel
    frag = yaml.dump([item], allow_unicode=True, width=10**6, sort_keys=False, default_flow_style=False)
    out = txt[:m.start()] + "\n" + frag.rstrip("\n") + txt[m.start():]
    after = yaml.safe_load(out)
    assert after["exercices_approfondissement"][:-1] == before["exercices_approfondissement"] and after["exercices_approfondissement"][-1] == item
    for k, v in before.items():
        if k != "exercices_approfondissement": assert after[k] == v, k
    p.write_text(out, encoding="utf-8"); print("ajouté :", rel)
