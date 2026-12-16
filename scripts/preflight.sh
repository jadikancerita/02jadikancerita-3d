#!/usr/bin/env bash
set -euo pipefail
[ ! -d ".github/workflows" ] || { echo "[ERR] .github/workflows belum boleh dibuat"; exit 1; }
for f in MASTER_INSTRUCTION.md REPO_ARCHITECTURE.md repo_bundle.md wrangler.toml worker.js master-base/assets_library.json reference/Unified_AAPE_v2.1.html scripts/build_bundle.py scripts/preflight.sh; do
  [ -s "$f" ] || { echo "[ERR] File kosong/hilang: $f"; exit 1; }
done
for pat in "<!DOCTYPE html>" "</html>" "PASAR_HUJAN_PRESET" "checklistCard" "pinSvg" "safeZoneOverlay" "customJsonInput"; do
  grep -q "$pat" reference/Unified_AAPE_v2.1.html || { echo "[ERR] Pola hilang di AAPE v2.1: $pat"; exit 1; }
done
if grep -qi "battery1persen" wrangler.toml worker.js scripts/build_bundle.py; then
  echo "[ERR] Ditemukan rujukan ke battery1persen"; exit 1
fi
PY_BIN=$(command -v python3 || command -v python || true)
if [ -n "$PY_BIN" ]; then
  "$PY_BIN" -m json.tool master-base/assets_library.json >/dev/null
  "$PY_BIN" -m py_compile scripts/build_bundle.py
fi
command -v node >/dev/null 2>&1 && node --check worker.js
bash -n scripts/preflight.sh
echo "[PASS] Preflight Opsi A (Patch Tahap 1-3 + repo_bundle.md) valid."
