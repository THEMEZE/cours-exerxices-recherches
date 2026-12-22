#!/usr/bin/env bash
# Nettoie les fichiers parasites de macOS : « ._nom » (copies AppleDouble créées sur une clé USB / un disque
# exFAT / un partage réseau : NON textuels, ils font planter les lectures « .md » / « .yaml ») et « .DS_Store ».
#
#   ./tools/clean_mac_junk.sh                    # MONTRE seulement ce qui serait supprimé (rien n'est effacé)
#   ./tools/clean_mac_junk.sh --delete           # supprime
#   ./tools/clean_mac_junk.sh --delete /chemin/vers/quartz/content    # un autre dossier (ex. ton Quartz)
#
# Évite d'en recréer : copier avec  COPYFILE_DISABLE=1 tar ...  ou  rsync -a --exclude='._*' ... ;
# ou lancer  dot_clean -m <dossier>  (macOS) qui fusionne puis supprime les ._*
set -euo pipefail
cd "$(dirname "$0")/.."
DELETE=0; DIRS=()
for a in "$@"; do [ "$a" = "--delete" ] && DELETE=1 || DIRS+=("$a"); done
[ ${#DIRS[@]} -eq 0 ] && DIRS=(.)
n=0
while IFS= read -r -d '' f; do
  n=$((n+1)); echo "  $f"
  [ "$DELETE" = 1 ] && rm -f -- "$f"
done < <(find "${DIRS[@]}" \( -path '*/.git' -o -path '*/.venv' -o -path '*/node_modules' \) -prune -o \
              -type f \( -name '._*' -o -name '.DS_Store' \) -print0)
if [ "$DELETE" = 1 ]; then echo "→ $n fichier(s) supprimé(s)."; else echo "→ $n fichier(s) trouvé(s). Relance avec --delete pour les supprimer."; fi
