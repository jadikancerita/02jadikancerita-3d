#!/usr/bin/env bash
set -euo pipefail
[ ! -d ".github/workflows" ] || { echo "[ERR] .github/workflows belum boleh dibuat"; exit 1; }
for f in index.html master-base/index.html MASTER_INSTRUCTION.md REPO_ARCHITECTURE.md repo_bundle.md wrangler.toml worker.js master-base/assets_library.json reference/Unified_AAPE_v2.1.html scripts/build_bundle.py scripts/preflight.sh; do
  [ -s "$f" ] || { echo "[ERR] File kosong/hilang: $f"; exit 1; }
done
cmp -s index.html master-base/index.html || { echo "[ERR] index.html & master-base/index.html tidak sinkron"; exit 1; }
for pat in "<!DOCTYPE html>" "</html>" "LIGHT_PHASES" "PASAR_HUJAN_PRESET" "HAYALAN_PRESET" "WARUNG_PRESET" "addOvershootEdges" "mistPts" "motePts" "nightPts" "rainPts" "resolvePinCollisions" "checklistCard" "safeZoneOverlay" "customJsonInput" "btnModeHybrid" "btnModeShaded" "btnModeInk" "btnModeBlueprint" "subtitleBand"; do
  grep -q "$pat" index.html || { echo "[ERR] Aspek/pola hilang di index.html: $pat"; exit 1; }
done
if grep -qi "battery1persen" wrangler.toml worker.js scripts/build_bundle.py index.html; then
  echo "[ERR] Ditemukan rujukan ke battery1persen"; exit 1
fi
PY_BIN=$(command -v python3 || command -v python || true)
if [ -n "$PY_BIN" ]; then
  "$PY_BIN" -m json.tool master-base/assets_library.json >/dev/null
  "$PY_BIN" -m py_compile scripts/build_bundle.py
  if command -v node >/dev/null 2>&1; then
    TMP_MJS="$(mktemp --suffix=.mjs)"
    "$PY_BIN" -c 'import re,pathlib; m=re.search(r"<script type=\"module\">(.*?)</script>",pathlib.Path("index.html").read_text("utf-8"),re.S); assert m; print(m.group(1))' > "$TMP_MJS"
    node --check "$TMP_MJS" && rm -f "$TMP_MJS"
  fi
fi
command -v node >/dev/null 2>&1 && node --check worker.js
bash -n scripts/preflight.sh
echo "[PASS] Preflight Tahap 4 (Prototipe Mandiri 9 Aspek) valid."
