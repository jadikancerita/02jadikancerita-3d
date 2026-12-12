#!/usr/bin/env bash
set -euo pipefail
[ ! -d ".github/workflows" ] || { echo "[ERR] .github/workflows belum boleh dibuat"; exit 1; }
for f in wrangler.toml worker.js master-base/assets_library.json REPO_ARCHITECTURE.md MASTER_INSTRUCTION.md scripts/preflight.sh; do
  [ -s "$f" ] || { echo "[ERR] File kosong/hilang: $f"; exit 1; }
done
if command -v python3 >/dev/null 2>&1; then python3 -m json.tool master-base/assets_library.json >/dev/null
elif command -v python >/dev/null 2>&1; then python -m json.tool master-base/assets_library.json >/dev/null; fi
if command -v node >/dev/null 2>&1; then
  node --check worker.js
  find master-base -maxdepth 3 -name "*.js" -exec node --check {} +
fi
bash -n scripts/preflight.sh
echo "[PASS] Preflight 02jadikancerita-3d valid."
