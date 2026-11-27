#!/bin/zsh
# Veröffentlichen V4: tools/publish4.sh <site-ordner> <repo-name>  (eigenes Repo je Seite, gh-pages per commit-tree, nie subtree split)
set -e
D="$1"; R="$2"; cd "$D"
touch .nojekyll
[ -d .git ] || { git init -q -b main; }
git remote get-url origin >/dev/null 2>&1 || { gh repo view "Engelstraenen/$R" >/dev/null 2>&1 || gh repo create "Engelstraenen/$R" --public -d "Demo-Webseite (projektex.de)" >/dev/null; git remote add origin "https://github.com/Engelstraenen/$R.git"; }
git add -A; git commit -qm "${3:-Stand $(date +%d.%m.%Y\ %H:%M)}

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" || true
git -c http.postBuffer=524288000 push -q -u origin main
C=$(git commit-tree "$(git rev-parse 'main^{tree}')" -m pages)
[ ${#C} -eq 40 ] || { echo "commit-tree leer – Abbruch"; exit 1; }
git -c http.postBuffer=524288000 push -q -f origin "${C}:refs/heads/gh-pages"
gh api "repos/Engelstraenen/$R/pages" >/dev/null 2>&1 || gh api -X POST "repos/Engelstraenen/$R/pages" -f "source[branch]=gh-pages" -f "source[path]=/" -f build_type=legacy >/dev/null 2>&1 || true
echo "https://github.com/Engelstraenen/$R  ->  https://engelstraenen.github.io/$R/"
