#!/usr/bin/env bash
# Pull just what you need from github.com/21ar/open-ui (the full repo is ~5 GB).
# Always gets the guides, browse pages, AI.md and APPS.md; add app folders as arguments.
#
#   scripts/fetch_open_ui.sh                      # guides only
#   scripts/fetch_open_ui.sh Dropset Ladder       # + those apps' recordings
#   OPEN_UI_DIR=/tmp/ou scripts/fetch_open_ui.sh "Gentler Streak"
#
# App folder names are exactly as in library/by-app (case and spaces matter).
set -euo pipefail

DIR="${OPEN_UI_DIR:-/tmp/open-ui}"
REPO="https://github.com/21ar/open-ui"

if [ ! -d "$DIR/.git" ]; then
  GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 --filter=blob:none --sparse "$REPO" "$DIR"
fi

paths=(guides browse AI.md APPS.md)
for app in "$@"; do
  paths+=("library/by-app/$app")
done

git -C "$DIR" sparse-checkout set --no-cone "${paths[@]/#//}"
echo "open-ui ready at $DIR"
for app in "$@"; do
  if [ -d "$DIR/library/by-app/$app" ]; then
    echo "  $app: $(find "$DIR/library/by-app/$app" -name video.mp4 | wc -l | tr -d ' ') recordings"
  else
    echo "  $app: not found (check the exact name in $DIR/APPS.md)" >&2
  fi
done
