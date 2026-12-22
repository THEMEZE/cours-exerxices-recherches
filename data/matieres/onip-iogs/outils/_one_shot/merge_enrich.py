# -*- coding: utf-8 -*-
"""Fusionne les rubriques d'enrichissement dans les YAML sans modifier le contenu existant.
Usage : python merge_enrich.py <racine td/bloc1> <module1> [<module2> ...]"""
import sys, re, glob, importlib.util, yaml, os

class Lit(str): pass
def lit(dumper, data):
    return dumper.represent_scalar('tag:yaml.org,2002:str', data, style='|' if '\n' in data else None)
yaml.add_representer(str, lit)

ORDER = ["accroche_point_cours_essentiel","outils_mathematiques","outils_informatiques",
         "algorithmes","difficultes_numeriques","validation_resultats","interpretation_physique",
         "liens_autres_disciplines","exercices_approfondissement"]

def load(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path), path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m.E

def main(root, mods):
    E = {}
    for m in mods: E.update(load(m))
    done = set()
    for f in sorted(glob.glob(os.path.join(root, '*', 'bloc1_td*_ex*.yaml'))):
        txt = open(f, encoding='utf-8').read()
        data = yaml.safe_load(txt)
        eid = data['id']
        if eid not in E: continue
        new = {k: E[eid][k] for k in ORDER if k in E[eid]}
        clash = set(new) & set(data)
        if clash: raise SystemExit(f"{f}: clés déjà présentes {clash}")
        frag = yaml.dump(new, allow_unicode=True, width=10**6, sort_keys=False, default_flow_style=False)
        m = re.search(r'^questions:', txt, re.M)
        assert m, f
        out = txt[:m.start()] + frag + "\n" + txt[m.start():]
        after = yaml.safe_load(out)
        for k, v in data.items():            # invariants : rien d'existant n'a changé
            assert after[k] == v, (f, k)
        for k in new: assert after[k] == new[k], (f, k)
        open(f, 'w', encoding='utf-8').write(out)
        done.add(eid); print('enrichi', os.path.basename(f), sorted(new))
    missing = set(E) - done
    if missing: raise SystemExit(f"non trouvés : {missing}")

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
