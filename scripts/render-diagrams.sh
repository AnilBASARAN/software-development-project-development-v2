#!/usr/bin/env bash
# Renders every PlantUML (*.puml) file under docs/ to an SVG next to it.
# Requires: plantuml + graphviz (Ubuntu: apt-get install -y plantuml)
set -euo pipefail
cd "$(dirname "$0")/.."
find docs -name '*.puml' -print0 | while IFS= read -r -d '' f; do
  echo "rendering $f"
  plantuml -tsvg "$f"
done
