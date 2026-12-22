# ONIP — IOGS : projet pédagogique restructuré

Contenu : TD en YAML (Bloc 1, Bloc AM, Bloc Laser), banque de QCM, codes Python corrigés, outils de validation.
Lire d'abord : `docs/CONVENTIONS.md` (organisation), `docs/AUDIT_ET_CORRECTIONS.md` (erreurs et ambiguïtés),
`docs/RAPPORT_FINAL.md` (bilan), `docs/VERIFICATIONS.md` (limites).

## Commandes
```bash
pip install pyyaml numpy scipy matplotlib pillow         # xelatex requis pour latex_check et le PDF des QCM
python outils/run_all_checks.py .                        # tout valider
python outils/validate_yaml.py .                         # schéma et références
python outils/latex_check.py . bloclaser                 # compiler le LaTeX d'un sous-ensemble
python outils/qcm_tool.py check|pdf|html .               # QCM
cd "fichiers/Bloc AM/Data/corriges" && python am_02_spectre_am.py
```
⚠ `outils/_one_shot/` contient les scripts qui ont *produit* les YAML AM, Laser, QCM et l'enrichissement du Bloc 1 :
ne pas les relancer sans sauvegarde si vous avez modifié les YAML à la main.
⚠ Le générateur site/PDF n'étant pas dans l'archive, il n'a pas été testé (voir `docs/VERIFICATIONS.md`).

Dossier prêt pour PyCharm (codes résolus des 3 blocs, autonome) : `python outils/build_pycharm_package.py . ../onip_pycharm`.
