#!/usr/bin/env python3
from html.parser import HTMLParser
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
fails, warns, passes = [], [], []
def check(cond, ok_msg, fail_msg):
    (passes if cond else fails).append(ok_msg if cond else fail_msg)

class IdCollector(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids = set()
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k == "id" and v: self.ids.add(v)

REQ_FILES = [
    ".gitignore", "MASTER_INSTRUCTION.md", "REPO_ARCHITECTURE.md", "repo_bundle.md",
    "wrangler.toml", "worker.js", "master-base/assets_library.json", "reference/Unified_AAPE_v2.1.html",
    "index.html", "master-base/index.html", "scripts/build_bundle.py", "scripts/preflight.sh",
]
for rel in REQ_FILES:
    p = ROOT / rel
    check(p.is_file() and p.stat().st_size > 0, f"Berkas ada: {rel}", f"Berkas hilang/kosong: {rel}")
check(not (ROOT / ".github" / "workflows").exists(), "Tidak ada .github/workflows", ".github/workflows ditemukan sebelum waktunya")
for rel in ["wrangler.toml", "worker.js", "index.html", "master-base/index.html", "master-base/assets_library.json", "scripts/build_bundle.py"]:
    p = ROOT / rel
    txt = p.read_text("utf-8", errors="replace") if p.is_file() else ""
    check("battery1persen" not in txt.lower(), f"Bebas battery1persen: {rel}", f"Rujukan battery1persen di {rel}")
pf = ROOT / "scripts/preflight.sh"
pf_lines = pf.read_text("utf-8", errors="replace").splitlines() if pf.is_file() else []
pf_bad = [ln.strip() for ln in pf_lines if "battery1persen" in ln.lower() and not ln.strip().startswith(("if grep", 'echo "[ERR]'))]
check(not pf_bad, "scripts/preflight.sh hanya memuat guard battery1persen", f"Rujukan battery1persen non-guard di scripts/preflight.sh: {pf_bad}")

idx_html = (ROOT / "index.html").read_text("utf-8")
mb_html = (ROOT / "master-base/index.html").read_text("utf-8")
ref_html = (ROOT / "reference/Unified_AAPE_v2.1.html").read_text("utf-8")
check(idx_html == mb_html, "index.html == master-base/index.html", "index.html dan master-base/index.html tidak identik")
def extract_module(html_text):
    m = re.search(r'<script type="module">(.*?)</script>', html_text, re.S)
    return m.group(1) if m else ""

def check_html_dom_and_js(rel, html_text):
    parser = IdCollector(); parser.feed(html_text); js = extract_module(html_text)
    check(bool(js), f"Modul ES ada: {rel}", f"Modul ES hilang: {rel}")
    used = set(re.findall(r'getElementById\("([^"]+)"\)', js)) | set(re.findall(r"getElementById\('([^']+)'\)", js))
    miss = sorted(used - parser.ids)
    check(not miss, f"Semua {len(used)} DOM ID cocok: {rel}", f"DOM ID hilang di {rel}: {miss}")
    if shutil.which("node") and js:
        with tempfile.NamedTemporaryFile("w", suffix=".mjs", delete=False, encoding="utf-8") as tf:
            tf.write(js); tmp = Path(tf.name)
        try:
            r = subprocess.run(["node", "--check", str(tmp)], capture_output=True, text=True)
            check(r.returncode == 0, f"Sintaks ES module valid: {rel}", f"ES module error di {rel}: {r.stderr.strip()}")
        finally:
            if tmp.exists(): tmp.unlink()
    return js

idx_js = check_html_dom_and_js("index.html", idx_html)
ref_js = check_html_dom_and_js("reference/Unified_AAPE_v2.1.html", ref_html)

def slice_between(text, sm, em):
    s = text.find(sm); e = text.find(em, s + 1) if s != -1 else -1
    return text[s:e] if s != -1 and e != -1 else ""

for name, sm, em in [("pasar_hujan", "const PASAR_HUJAN_PRESET =", "const HAYALAN_PRESET ="), ("hayalan", "const HAYALAN_PRESET =", "const WARUNG_PRESET ="), ("warung", "const WARUNG_PRESET =", "const SCENARIOS =")]:
    blk = slice_between(idx_js, sm, em)
    check(bool(blk), f"Blok preset ada: {name}", f"Blok preset hilang: {name}")
    if not blk: continue
    obj_pins = set(re.findall(r'\bpin\s*:\s*"([^"]+)"', blk))
    seg_pins = set(re.findall(r'\bkey\s*:\s*"([^"]+)"', blk))
    check(not (seg_pins - obj_pins), f"Pin 3D preset {name} cocok ({len(seg_pins)})", f"Pin hilang di {name}: {sorted(seg_pins - obj_pins)}")
    layers = [int(x) for x in re.findall(r'\blayer\s*:\s*(\d+)', blk)]
    check(bool(layers) and all(1 <= v <= 4 for v in layers), f"Layer preset {name} valid (1-4)", f"Layer invalid di {name}: {layers}")
    pcts = [float(x) for x in re.findall(r'\bpct\s*:\s*([0-9.]+)', blk)]
    check(len(pcts) == 5 and abs(sum(pcts) - 1.0) <= 0.01, f"Total pct {name} = {sum(pcts):.2f} (5 babak)", f"pct invalid {name}: {pcts}")
    phases = set(re.findall(r'\bphase\s*:\s*"([^"]+)"', blk))
    check(phases.issubset({"pagi", "siang", "sore", "malam_lampu", "rekap"}), f"Phase {name} valid", f"Phase asing {name}: {sorted(phases)}")
ASPECTS = {
    "A1_viewport_safezone": ["aspect-ratio: 9/16", "safeZoneOverlay"],
    "A2_hybrid_overshoot": ["addOvershootEdges", "btnOvershoot", "btnModeHybrid", "btnModeShaded", "btnModeInk", "btnModeBlueprint"],
    "A3_4_waktu_cahaya": ["LIGHT_PHASES", "pagi:", "siang:", "sore:", "malam_lampu:"],
    "A4_glow_malam": ["glowNight", "PointLight", "emissiveIntensity"],
    "A5_partikel_3d": ["mistPts", "motePts", "nightPts", "rainPts"],
    "A6_orbit_kamera": ["OrbitControls", "st.goal", "controls.target.lerp"],
    "A7_4_lapis_explode": ["explodeSlider", "explodeStepY", "st.grow"],
    "A8_pin_rekap": ["pinSvg", "resolvePinCollisions", "checklistCard"],
    "A9_json_subtitle": ["customJsonInput", "btnApplyCustom", "subtitleBand", "flex-wrap: nowrap"],
}
for lbl, toks in ASPECTS.items():
    miss = [t for t in toks if t not in idx_html]
    check(not miss, f"Aspek OK: {lbl}", f"Aspek kurang {lbl}: {miss}")

assets = json.loads((ROOT / "master-base/assets_library.json").read_text("utf-8"))
for k in ("viewport", "themes", "lighting_phases", "modes"):
    check(k in assets, f"assets_library.json punya {k}", f"assets_library.json kurang {k}")
wrangler = (ROOT / "wrangler.toml").read_text("utf-8")
check('name = "jadikancerita-3d-bot"' in wrangler and 'main = "worker.js"' in wrangler, "wrangler.toml sesuai", "wrangler.toml tidak sesuai")
worker = (ROOT / "worker.js").read_text("utf-8")
for ek in ("TELEGRAM_BOT_TOKEN", "WEBHOOK_SECRET", "GITHUB_PAT", "GITHUB_REPO", "ALLOWED_CHAT_IDS"):
    check(f"env.{ek}" in worker, f"worker.js punya env.{ek}", f"worker.js kurang env.{ek}")
bundle = (ROOT / "repo_bundle.md").read_text("utf-8")
b_lines = {ln.strip() for ln in bundle.splitlines()}
check("## 02jadikancerita-3d/repo_bundle.md" not in b_lines and "## 02jadikancerita-3d/runner.sh" not in b_lines, "repo_bundle.md bebas rekursi/runner", "repo_bundle.md memuat diri sendiri/runner.sh")

if ".ink-mode.night-ui" not in idx_html: warns.append("Kontras Ink+Malam: .ink-mode.night-ui belum di-override di index.html (teks putih/kuning di atas krem #f3eee4 pada babak 4-5).")
if "sg.narration.trim()" in idx_js: warns.append("JSON Kustom: sg.narration.trim() belum memakai fallback (sg.narration || '').")
if "disposeTree" in idx_js and "userData.sMat.dispose" not in idx_js: warns.append("Memori WebGL: disposeTree() belum melepas sMat/iMat/bMat tidak aktif di userData.")
if 'getElementById("subtitleBand").innerHTML' in idx_js: warns.append("Performa Android: innerHTML subtitle/pin ditulis tiap frame; pantau FPS saat uji Chrome Android.")
if "ref=state" in worker: warns.append("Worker /vo: memerlukan branch 'state' saat pipeline diaktifkan nanti.")
if 'addEventListener("resize"' not in ref_js: warns.append("Arsip reference/Unified_AAPE_v2.1.html tanpa listener resize & toggle .act tema (index.html sudah ada).")

lines = ["# VALIDATION REPORT — TAHAP 5 (`02jadikancerita-3d`)\n", f"- **PASS:** {len(passes)} | **WARN:** {len(warns)} | **FAIL:** {len(fails)}", "- **Uji Chrome Android:** Belum dijalankan (dijadwalkan di Tahap 6).\n", "## Peringatan Audit (Tindak Lanjut Tahap 7)"]
lines += ([f"- {w}" for w in warns] or ["- Tidak ada peringatan."]) + ["\n## Gagal"] + ([f"- {f}" for f in fails] or ["- Tidak ada."]) + ["\n## Lulus"] + [f"- {p}" for p in passes]
(ROOT / "VALIDATION_REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"[STAGE5] PASS={len(passes)} WARN={len(warns)} FAIL={len(fails)}")
for w in warns: print(f"[WARN] {w}")
for f in fails: print(f"[FAIL] {f}")
sys.exit(1 if fails else 0)
