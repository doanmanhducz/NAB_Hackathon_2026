#!/bin/bash
# Builds dist/index.html: every slide on one scrolling page at 1920x1080, for local preview and review.
# Usage: ./build.sh   (stdlib shell + jq only; no network, no dependencies to install)
set -eu
cd "$(dirname "$0")"
mkdir -p dist
{
  echo '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>ATLAS Scenario 01 deck (local preview)</title>'
  echo '<meta name="claude:search" content="Local preview of the ATLAS Scenario 01 slide deck source.">'
  echo '<style>body{margin:0;background:#888}'; cat project/deck.css
  echo 'section{width:1920px;height:1080px;position:relative;overflow:hidden;margin:0 0 24px}aside{display:block;position:static;background:#fff3c4;color:#222;font:14px/1.4 Arial,sans-serif;padding:8px 16px;margin:0;width:1920px;box-sizing:border-box}</style></head><body>'
  for id in $(jq -r '.order[]' project/deck.json); do cat "project/slides/$id.html"; done
  echo '</body></html>'
} > dist/index.html
echo "built dist/index.html ($(jq '.order|length' project/deck.json) slides)"
