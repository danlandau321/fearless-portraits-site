#!/bin/bash
# Daily job on Dan's Mac: put the latest Substack posts on the home page and push only that change.
# It works in its own copy of the site (~/.fearless-portraits-feed/site), never in ~/fearless-portraits-site.
# Scheduled by ~/Library/LaunchAgents/net.danlandau.substackfeed.plist. Log: ~/.fearless-portraits-feed/log.txt
# (GitHub can't run this: Substack refuses requests from GitHub's servers.)
set -euo pipefail
main() {
  export PATH=/opt/homebrew/bin:/usr/bin:/bin
  local base="$HOME/.fearless-portraits-feed"
  cd "$base/site"
  echo "--- $(date)"
  git fetch -q origin main
  git checkout -q main
  git reset -q --hard origin/main          # this copy exists only for the job, so always start from what is live
  "$base/venv/bin/python" tools/substack_feed.py
  git add index.html images/studio
  if git diff --cached --quiet; then
    echo "no new posts"
  else
    git commit -q -m "Update latest Substack posts"
    git push -q origin main
    echo "pushed new posts"
  fi
}
main "$@"; exit
