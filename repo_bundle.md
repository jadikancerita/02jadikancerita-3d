# REPO BUNDLE — 02jadikancerita-3d

Total berkas terindeks: **9** (dihasilkan otomatis oleh `scripts/build_bundle.py`).

## 02jadikancerita-3d/.gitignore

```
node_modules/
__pycache__/
*.pyc
.DS_Store
workspace/
episodes/
```

## 02jadikancerita-3d/MASTER_INSTRUCTION.md

```
# MASTER INSTRUCTION — 02JADIKANCERITA-3D (GUARDRAIL)

1. **Zero-Paste & Single Source (`repo_bundle.md`):** Gunakan `repo_bundle.md` sebagai sumber konteks tunggal. Jangan menyuruh pengguna menempel isi file ke chat kecuali terjadi error eksekusi.
2. **Anti-Halusinasi & Isolasi Sistem:** Dilarang menyentuh repositori `battery1persen` atau membuat `.github/workflows` sebelum tahap pipeline disetujui. Pastikan pola target diverifikasi sebelum diubah.
3. **Kontrak Visual AAPE v2.1:** Pertahankan viewport potret `9:16`, tema `hybrid` (Ink + Shaded 3D), `shaded`, `ink`, dan `blueprint`, transisi pencahayaan 4 waktu (`pagi`, `siang`, `sore`, `malam_lampu`), serta skenario JSON dinamis.
4. **Disiplin Runner & Termux:** Semua perubahan wajib melalui `bash runner.sh` dengan rollback otomatis, pengecekan `git diff --cached --quiet` sebelum commit, tanpa `git push` otomatis, dan blok tempel Termux maksimal ±45 baris.
```

## 02jadikancerita-3d/REPO_ARCHITECTURE.md

```
# 02jadikancerita-3d — Arsitektur & Struktur Repositori

- **Root:** `.gitignore`, `MASTER_INSTRUCTION.md`, `REPO_ARCHITECTURE.md`, `repo_bundle.md`, `worker.js`, `wrangler.toml` (`jadikancerita-3d-bot`).
- **Visual Engine:** `reference/Unified_AAPE_v2.1.html` (fondasi AAPE ATM v2.1 9:16), `master-base/assets_library.json`, `master-base/js/`, `master-base/fonts/`.
- **Automation & Guard:** `scripts/build_bundle.py` (generator `repo_bundle.md` anti-rekursi) dan `scripts/preflight.sh`.
- **Artefak:** `pipeline/` dan `episodes/`.
```

## 02jadikancerita-3d/master-base/assets_library.json

```
{
  "version": "1.0-hybrid",
  "engine_base": "AAPE-ATM-v2.1",
  "viewport": { "width": 540, "height": 960, "aspect": "9:16", "fps": 30 },
  "default_theme": "hybrid_ink_shaded",
  "themes": {
    "hybrid_ink_shaded": { "shaded": true, "inkEdges": true, "overshoot": true, "softShadow": true },
    "ink": { "shaded": false, "inkEdges": true, "overshoot": true, "paperBg": "#f3eee4" },
    "shaded": { "shaded": true, "inkEdges": false, "softShadow": true },
    "blueprint": { "shaded": false, "inkEdges": true, "nightGlow": true, "bg": "#091526" }
  },
  "lighting_phases": {
    "pagi": { "label": "06:30 PAGI", "theme": "hybrid_ink_shaded", "sky": "#efe7d6", "sunIntensity": 1.15, "rain": false, "glowNight": false },
    "siang": { "label": "12:30 SIANG", "theme": "hybrid_ink_shaded", "sky": "#e6dfd3", "sunIntensity": 1.35, "rain": false, "glowNight": false },
    "sore": { "label": "17:30 SORE", "theme": "hybrid_ink_shaded", "sky": "#cbd5e1", "sunIntensity": 0.78, "rain": true, "glowNight": true },
    "malam_lampu": { "label": "21:00 MALAM", "theme": "hybrid_ink_shaded", "sky": "#0b192c", "sunIntensity": 0.35, "rain": false, "glowNight": true }
  },
  "modes": ["story", "hayalan", "budget", "custom"]
}
```

## 02jadikancerita-3d/reference/Unified_AAPE_v2.1.html

```
<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>Unified AAPE 3D Isometric Explainer Engine — ATM v2.1</title>
  <script type="importmap">
    { "imports": {
      "three": "https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js",
      "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"
    } }
  </script>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { background: #141210; color: #f3eee4; font-family: system-ui, -apple-system, sans-serif; min-height: 100dvh; display: flex; justify-content: center; padding: 10px; }
    .mono { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }
    .hidden { display: none !important; }
    .studio-shell { width: 100%; max-width: 900px; display: grid; grid-template-columns: 1fr; gap: 12px; align-items: start; }
    @media (min-width: 820px) { .studio-shell { grid-template-columns: 400px 1fr; } }
    .stage-9-16 { position: relative; width: 100%; max-width: 400px; margin: 0 auto; aspect-ratio: 9/16; border-radius: 22px; overflow: hidden; border: 2px solid #35302a; background: #efe7d6; transition: background 0.45s ease, border-color 0.45s ease; }
    .stage-9-16.ink-mode { background: #f3eee4; border-color: #1d1b19; }
    .stage-9-16.blueprint-mode { background: radial-gradient(circle at 50% 35%, #132c4e 0%, #091526 100%); border-color: #38bdf8; }
    #glMount, #glMount canvas, #pinSvg, #pinHtmlLayer { position: absolute; inset: 0; width: 100% !important; height: 100% !important; display: block; }
    #pinSvg, #pinHtmlLayer { pointer-events: none; z-index: 6; }
    .atm-header { position: absolute; top: 14px; left: 14px; width: 64%; z-index: 10; pointer-events: none; }
    .atm-kicker { font: 800 9.5px ui-monospace, monospace; letter-spacing: 0.04em; color: #b84422; text-transform: uppercase; }
    .atm-headline { font: 900 17px/1.15 system-ui, sans-serif; color: #181614; margin-top: 2px; }
    .atm-subspec { display: inline-flex; align-items: center; gap: 5px; margin-top: 5px; padding: 2px 7px; border-radius: 6px; font-size: 10px; font-weight: 700; background: rgba(255,252,247,0.9); color: #1d1b19; border: 1.5px solid #1d1b19; }
    .blueprint-mode .atm-kicker { color: #38bdf8; } .blueprint-mode .atm-headline { color: #f0f9ff; }
    .blueprint-mode .atm-subspec { background: rgba(11,25,44,0.9); color: #e0f2fe; border-color: #38bdf8; }
    .atm-status-wrap { position: absolute; top: 14px; right: 12px; z-index: 10; display: flex; flex-direction: column; align-items: flex-end; gap: 4px; pointer-events: none; }
    .atm-pill-dark { background: #181614; color: #facc15; padding: 3px 8px; border-radius: 999px; font: 800 9.5px ui-monospace, monospace; }
    .atm-pill-light { background: rgba(255,252,247,0.92); color: #1d1b19; border: 1.5px solid #1d1b19; padding: 2px 8px; border-radius: 999px; font: 800 9px ui-monospace, monospace; }
    .comp-pin { position: absolute; transform: translate(-50%, -50%); background: rgba(255,252,247,0.95); color: #1d1b19; border: 1.5px solid #1d1b19; padding: 2px 6px; border-radius: 6px; font: 800 8.5px ui-monospace, monospace; white-space: nowrap; }
    .comp-pin.secondary { opacity: 0.85; font-size: 8px; }
    .blueprint-mode .comp-pin { background: rgba(9,21,38,0.92); color: #e0f2fe; border-color: #38bdf8; }
    .checklist-card { position: absolute; left: 12px; right: 12px; bottom: 56px; z-index: 11; background: rgba(255,252,247,0.94); color: #1d1b19; border: 1.5px solid #1d1b19; border-radius: 12px; padding: 8px 10px; font-size: 10px; display: none; }
    .checklist-card.visible { display: block; }
    .blueprint-mode .checklist-card { background: rgba(9,21,38,0.92); color: #e0f2fe; border-color: #38bdf8; }
    .chk-row { display: flex; justify-content: space-between; align-items: center; gap: 6px; padding: 2px 4px; border-radius: 5px; }
    .chk-row.active { background: #facc15; color: #1d1b19; font-weight: 800; }
    .chk-num { display: inline-flex; width: 14px; height: 14px; align-items: center; justify-content: center; border-radius: 99px; background: #1d1b19; color: #facc15; font: 800 8.5px monospace; }
    .safe-zone-overlay { position: absolute; inset: 0; z-index: 14; pointer-events: none; display: none; border: 2px dashed #38bdf8; }
    .safe-zone-overlay.visible { display: block; }
    .sz-top { height: 11%; border-bottom: 1.5px dashed #38bdf8; }
    .sz-sub { position: absolute; left: 8px; right: 8px; bottom: 10px; height: 42px; border: 1.5px dashed #facc15; border-radius: 8px; }
    .subtitle-band { position: absolute; left: 10px; right: 10px; bottom: 12px; z-index: 12; display: flex; justify-content: center; pointer-events: none; }
    .sub-line { display: inline-flex; gap: 4px; background: rgba(20,18,16,0.92); padding: 5px 8px; border-radius: 10px; }
    .sub-pill { color: #f7f3eb; font: 800 12.5px system-ui, sans-serif; padding: 2px 5px; border-radius: 5px; }
    .sub-pill.active { background: #facc15; color: #1d1b19; }
    .control-panel { background: #1c1917; border: 1.5px solid #35302a; border-radius: 18px; padding: 12px; display: flex; flex-direction: column; gap: 10px; }
    .row-between { display: flex; align-items: center; justify-content: space-between; gap: 6px; }
    .grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 5px; }
    .grid-5 { display: grid; grid-template-columns: repeat(5, 1fr); gap: 4px; }
    .grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 5px; }
    .grid-2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: 6px; }
    .btn { padding: 6px 8px; border-radius: 9px; border: 1px solid #3d3731; background: #292521; color: #e6dfd5; font-size: 10.5px; font-weight: 700; cursor: pointer; }
    .btn.act { background: #facc15; color: #1d1b19; border-color: #facc15; font-weight: 800; }
    .btn-accent { background: #d95d39; color: #fff; border-color: #d95d39; font-weight: 800; }
    .box-dark { background: #141210; border: 1px solid #2e2a26; border-radius: 11px; padding: 8px 10px; font-size: 10.5px; }
    textarea { width: 100%; background: #1f1c19; color: #f3eee4; border: 1px solid #35302a; border-radius: 8px; padding: 6px; font-size: 10px; margin: 6px 0; }
  </style>
</head>
<body>
<main class="studio-shell">
  <section class="stage-9-16" id="stageBox" aria-label="Viewport 3D Isometrik 9:16">
    <div id="glMount"></div>
    <svg id="pinSvg" viewBox="0 0 400 711" preserveAspectRatio="none"></svg>
    <div id="pinHtmlLayer"></div>
    <header class="atm-header">
      <div class="atm-kicker" id="atmKicker">CERITA MIKRO · TRANSISI 4 WAKTU</div>
      <h1 class="atm-headline" id="atmHeadline">1. Embun Pagi di Sudut Pasar</h1>
      <div class="atm-subspec"><span class="mono" id="atmPctBadge">06:30 PAGI</span><span id="atmSpecShort">Hybrid Ink + Shaded 3D</span></div>
    </header>
    <div class="atm-status-wrap"><div class="atm-pill-dark" id="statusSegPill">BABAK 1/5</div><div class="atm-pill-light" id="statusBudgetPill">06:30 PAGI</div></div>
    <aside class="checklist-card" id="checklistCard">
      <div class="row-between" style="margin-bottom:4px;border-bottom:1px solid rgba(128,128,128,0.25);padding-bottom:3px;"><span class="mono" style="font-weight:800;font-size:9.5px;">REKAP 5 BABAK ALUR</span><span class="mono" id="chkTotalBadge" style="background:#1d1b19;color:#facc15;padding:1px 6px;border-radius:4px;font-weight:800;">38 DETIK</span></div>
      <div id="checklistRows"></div>
    </aside>
    <div class="safe-zone-overlay" id="safeZoneOverlay"><div class="sz-top"></div><div class="sz-sub"></div></div>
    <div class="subtitle-band" id="subtitleBand"></div>
  </section>
  <aside class="control-panel">
    <div class="row-between"><div><div class="mono" style="font-size:9.5px;color:#facc15;font-weight:800;">Unified AAPE Engine · ATM v2.1</div><div style="font-size:13px;font-weight:800;" id="panelScenarioTitle">Cerita Mikro: Sudut Pasar</div></div><button id="btnResetCam" class="btn">Reset Cam</button></div>
    <div class="grid-4" id="scenarioSwitchGroup">
      <button data-scen="pasar_hujan" class="scen-btn btn act">1. Cerita</button>
      <button data-scen="warung" class="scen-btn btn">2. Warung</button>
      <button data-scen="rumah" class="scen-btn btn">3. Rumah</button>
      <button id="btnToggleCustom" class="btn" style="color:#facc15;">+ JSON</button>
    </div>
    <div id="customBuilderBox" class="box-dark hidden">
      <div class="row-between"><span class="mono" style="color:#facc15;font-weight:800;">JSON Dinamis</span><div style="display:flex;gap:6px;"><button id="btnLoadSampleStory" class="btn">Contoh Cerita</button><button id="btnLoadSampleJson" class="btn">Contoh RAB</button></div></div>
      <textarea id="customJsonInput" rows="4" class="mono" placeholder="Tempel JSON skenario..."></textarea>
      <div class="row-between"><span id="customStatusMsg" style="font-size:10px;color:#b8afa3;">Mode Cerita, Hayalan &amp; RAB.</span><button id="btnApplyCustom" class="btn act">Render</button></div>
    </div>
    <div><div class="row-between" style="margin-bottom:4px;"><span style="font-size:10px;color:#b8afa3;">Durasi / Skala</span><span class="mono" style="font-size:10px;color:#facc15;" id="panelPerUnitNote">5 Babak</span></div><div class="grid-3" id="budgetGroup"></div></div>
    <div><div class="row-between" style="margin-bottom:4px;"><span style="font-size:10px;color:#b8afa3;">5 Babak Alur &amp; Orbit Kamera</span><span class="mono" style="font-size:10px;color:#facc15;" id="segProgressText">Babak 1 / 5</span></div><div class="grid-5" id="segBtnGroup"></div></div>
    <div class="box-dark"><div class="row-between" style="border-bottom:1px solid rgba(255,255,255,0.1);padding-bottom:4px;margin-bottom:4px;"><span style="font-weight:700;">Rincian 5 Babak / Pos</span><span class="mono" style="color:#facc15;font-weight:800;" id="panelTotalBudget">38 Detik</span></div><div id="panelRabRows"></div></div>
    <div class="grid-4"><button id="btnModeHybrid" class="theme-btn btn act">Hybrid</button><button id="btnModeInk" class="theme-btn btn">Ink</button><button id="btnModeBlueprint" class="theme-btn btn">Blueprint</button><button id="btnSafeZone" class="btn">Safe-Zone</button></div>
    <div id="inkSliderBox" class="box-dark hidden row-between"><label for="inkDrawSlider">Ink Draw</label><input id="inkDrawSlider" type="range" min="0" max="100" value="100" style="flex:1;" /><span id="inkDrawVal" class="mono" style="color:#facc15;">100%</span></div>
    <div class="box-dark row-between"><label for="explodeSlider">Bedah Lapisan</label><input id="explodeSlider" type="range" min="0" max="100" value="0" style="flex:1;" /><span id="explodeVal" class="mono" style="color:#facc15;">0%</span><button id="btnAutoExplode" class="btn">Auto</button></div>
    <div class="grid-2"><button id="btnPlayPause" class="btn btn-accent">⏸ Pause Alur</button><button id="btnResetFlow" class="btn">↺ Ulang Babak 1</button></div>
  </aside>
</main>
<script type="module">
  import * as THREE from "three";
  import { OrbitControls } from "three/addons/controls/OrbitControls.js";

  const PASAR_HUJAN_PRESET = {
    id: "pasar_hujan", mode: "story", panelTitle: "Cerita Mikro: Sudut Pasar Pagi → Malam Lampu", kicker: "CERITA MIKRO · TRANSISI 4 WAKTU", unitNote: "38 Detik · Hybrid Ink + Shaded 3D", frustumSize: 8.4, explodeStepY: [0, 0.28, 0.62, 1.05],
    budgets: [{ val: 30, title: "30 Detik", sub: "Shorts Cepat" }, { val: 38, title: "38 Detik", sub: "Standar" }, { val: 45, title: "45 Detik", sub: "Lambat" }], defaultBudget: 38,
    objects: [
      { layer: 1, type: "box", size: [4.0, 0.08, 4.0], pos: [0, -0.04, 0], color: "#475569" },
      { layer: 1, type: "box", size: [2.8, 0.06, 2.8], pos: [-0.45, 0.03, -0.45], color: "#e2dcd0", pin: "trotoar" },
      { layer: 2, type: "box", size: [1.45, 1.35, 1.35], pos: [-0.95, 0.73, -0.95], color: "#d6c7b2", pin: "kedai" },
      { layer: 2, type: "box", size: [0.75, 0.52, 0.06], pos: [-0.95, 0.82, -0.26], color: "#fde047", glowNight: true, pin: "jendela" },
      { layer: 2, type: "box", size: [1.15, 0.48, 0.62], pos: [0.35, 0.30, -0.85], color: "#9c663b", pin: "lapak" },
      { layer: 3, type: "box", size: [1.62, 0.14, 1.52], pos: [-0.95, 1.48, -0.95], color: "#c2593b", rot: [0.06, 0, -0.06] },
      { layer: 3, type: "box", size: [1.32, 0.05, 0.88], pos: [0.35, 1.24, -0.82], color: "#facc15", rot: [0.16, 0, 0], pin: "tenda" },
      { layer: 3, type: "cyl", size: [0.03, 0.045, 1.65], pos: [1.25, 0.84, 0.85], color: "#1e293b" },
      { layer: 3, type: "sph", size: [0.11], pos: [1.25, 1.68, 0.85], color: "#fef08a", glowNight: true, pin: "lampu" },
      { layer: 4, type: "sph", size: [0.38], pos: [-0.35, 2.35, -0.25], color: "#64748b", pin: "awan" },
      { layer: 4, type: "sph", size: [0.09], pos: [-0.95, 1.28, -0.18], color: "#facc15", glowNight: true, pin: "lentera" }
    ],
    segments: [
      { shortBtn: "1. Pagi", timeLabel: "06:30 PAGI", sky: "#efe7d6", sun: 1.15, rain: false, glow: false, headline: "1. Embun Pagi di Sudut Pasar", shortSpec: "Cahaya pagi · Trotoar & kedai", pct: 0.20, narration: "Mentari pagi menyapa trotoar sudut pasar yang masih tenang.", cam: { pos: [6.5, 5.2, 6.5], target: [0, 0.4, 0], zoom: 1.08 }, explodeAuto: 0, pins: [{ key: "trotoar", text: "TROTOAR PAGI", dx: 56, dy: -34, primary: true }, { key: "kedai", text: "KEDAI SUDUT", dx: -62, dy: -30, primary: false }] },
      { shortBtn: "2. Siang", timeLabel: "12:30 SIANG", sky: "#e6dfd3", sun: 1.38, rain: false, glow: false, headline: "2. Terik Siang di Bawah Tenda", shortSpec: "Cahaya siang · Lapak buah ramai", pct: 0.20, narration: "Siang hari tenda kuning menaungi lapak buah di persimpangan.", cam: { pos: [6.0, 4.6, -5.8], target: [-0.2, 0.65, -0.5], zoom: 1.18 }, explodeAuto: 0, pins: [{ key: "tenda", text: "TENDA KUNING", dx: 60, dy: -36, primary: true }, { key: "lapak", text: "LAPAK BUAH", dx: -64, dy: -32, primary: false }] },
      { shortBtn: "3. Sore", timeLabel: "17:30 SORE", sky: "#cbd5e1", sun: 0.78, rain: true, glow: true, headline: "3. Mendung & Hujan Rintik Sore", shortSpec: "Cahaya sore · Hujan & lampu awal", pct: 0.20, narration: "Awan sore menurunkan hujan rintik dan lentera kedai mulai berpijar.", cam: { pos: [-6.2, 4.8, -5.6], target: [0.1, 0.85, -0.2], zoom: 1.15 }, explodeAuto: 0, pins: [{ key: "awan", text: "AWAN SORE", dx: 62, dy: -26, primary: true }, { key: "lentera", text: "LENTERA KEDAI", dx: -64, dy: -30, primary: false }] },
      { shortBtn: "4. Malam", timeLabel: "21:00 MALAM", sky: "#0b192c", sun: 0.36, rain: false, glow: true, headline: "4. Malam Lampu & Cahaya Hangat", shortSpec: "Malam lampu · Emissive glow", pct: 0.20, narration: "Malam tiba dengan lampu jalan keemasan menjaga sudut kota tetap hangat.", cam: { pos: [-6.0, 5.0, 6.2], target: [0, 1.05, 0.1], zoom: 1.12 }, explodeAuto: 0, pins: [{ key: "lampu", text: "LAMPU JALAN", dx: 58, dy: -28, primary: true }, { key: "jendela", text: "JENDELA HANGAT", dx: -64, dy: -32, primary: false }] },
      { shortBtn: "5. Rekap", timeLabel: "23:00 REKAP", sky: "#091526", sun: 0.32, rain: false, glow: true, headline: "5. Rekap 4 Waktu & Bedah Lapisan", shortSpec: "Zoom-out penuh · 4 lapis struktur", pct: 0.20, narration: "Empat perubahan waktu menyatu dalam bedah lengkap arsitektur sudut kota.", cam: { pos: [7.6, 6.6, 7.6], target: [0, 1.15, 0], zoom: 0.90 }, explodeAuto: 0.38, pins: [{ key: "lampu", text: "CAHAYA MALAM", dx: 60, dy: -32, primary: true }] }
    ]
  };
  const SCENARIOS = {
    pasar_hujan: PASAR_HUJAN_PRESET,
    warung: {
      id: "warung", mode: "budget", panelTitle: "Skenario 2: Warung Sosis Bakar", kicker: "WARUNG SOSIS BAKAR · LT 7,5 M²", unitNote: "Lahan 2,5 × 3,0 m", frustumSize: 7.7, explodeStepY: [0, 0.72, 1.48, 2.25],
      budgets: [{ val: 15, title: "Rp 15 Jt", sub: "Gerobak" }, { val: 25, title: "Rp 25 Jt", sub: "Booth" }, { val: 45, title: "Rp 45 Jt", sub: "Kedai" }], defaultBudget: 25,
      objects: [
        { layer: 1, type: "box", size: [2.5, 0.08, 3.0], pos: [0, -0.04, 0], color: "#9e988e", pin: "paving" },
        { layer: 2, type: "box", size: [1.95, 0.84, 1.35], pos: [0, 0.46, -0.35], color: "#a86b3e", pin: "booth" },
        { layer: 3, type: "box", size: [0.92, 0.18, 0.44], pos: [0.18, 1.01, -0.68], color: "#d4d4d8", pin: "grill" },
        { layer: 4, type: "box", size: [1.68, 0.38, 0.07], pos: [0, 2.4, 0.51], color: "#facc15", glowNight: true, pin: "neon" }
      ],
      segments: [
        { shortBtn: "1. Tapak", headline: "1. Tapak & Lahan Usaha", shortSpec: "Paving blok 2,5×3m", pct: 0.16, narration: "Lahan bersih disiapkan dengan lantai paving dan drainase.", cam: { pos: [6.2, 4.9, 6.4], target: [0, 0.35, 0.1], zoom: 1.08 }, explodeAuto: 0, pins: [{ key: "paving", text: "PAVING BLOK", dx: 55, dy: -36, primary: true }] },
        { shortBtn: "2. Booth", headline: "2. Booth & Etalase", shortSpec: "Rangka hollow & kayu", pct: 0.32, narration: "Booth kayu dan etalase kaca siap memajang menu utama.", cam: { pos: [5.4, 4.5, 6.2], target: [0.1, 0.85, 0.25], zoom: 1.24 }, explodeAuto: 0, pins: [{ key: "booth", text: "BOOTH KAYU", dx: 62, dy: -42, primary: true }] },
        { shortBtn: "3. Grill", headline: "3. Mesin Panggang", shortSpec: "Grill infrared 4 tungku", pct: 0.26, narration: "Panggangan infrared memanggang sosis matang merata.", cam: { pos: [5.0, 4.6, 5.5], target: [-0.2, 1.15, -0.3], zoom: 1.32 }, explodeAuto: 0, pins: [{ key: "grill", text: "GRILL 4 TUNGKU", dx: 64, dy: -26, primary: true }] },
        { shortBtn: "4. Neon", headline: "4. Kanopi & Neon Sign", shortSpec: "Atap spandek & neon", pct: 0.14, narration: "Neon sign menyala terang menarik pembeli di malam hari.", cam: { pos: [6.6, 5.4, 6.6], target: [0, 1.35, 0.1], zoom: 1.0 }, explodeAuto: 0, pins: [{ key: "neon", text: "NEON SIGN", dx: 54, dy: -38, primary: true }] },
        { shortBtn: "5. Rekap", headline: "5. Rekap Modal & Bedah", shortSpec: "Bedah 4 lapis struktur", pct: 0.12, narration: "Rekap lima pos modal usaha warung siap dijalankan.", cam: { pos: [7.2, 5.9, 7.2], target: [0, 1.55, 0.05], zoom: 0.90 }, explodeAuto: 0.6, pins: [{ key: "neon", text: "SIAP BUKA", dx: 65, dy: 12, primary: true }] }
      ]
    },
    rumah: {
      id: "rumah", mode: "budget", panelTitle: "Skenario 3: Rumah Tipe 42/60", kicker: "RUMAH TIPE 42/60 · LT 60 M²", unitNote: "Bangunan 42 m²", frustumSize: 13.5, explodeStepY: [0, 1.3, 2.8, 0.15],
      budgets: [{ val: 350, title: "Rp 350 Jt", sub: "Ekonomis" }, { val: 500, title: "Rp 500 Jt", sub: "Standar" }, { val: 750, title: "Rp 750 Jt", sub: "Premium" }], defaultBudget: 500,
      objects: [
        { layer: 1, type: "box", size: [6.0, 0.14, 9.0], pos: [0, -0.07, 0], color: "#87ab78", pin: "sloof" },
        { layer: 2, type: "box", size: [5.6, 2.6, 6.4], pos: [0, 1.35, -0.8], color: "#f7f4ed", pin: "dinding" },
        { layer: 2, type: "box", size: [0.12, 1.3, 2.6], pos: [2.82, 1.6, -0.8], color: "#93c5fd", glowNight: true, pin: "kusen" },
        { layer: 3, type: "box", size: [6.0, 0.2, 6.8], pos: [0, 2.75, -0.8], color: "#c45b3b", pin: "atap" },
        { layer: 4, type: "box", size: [2.6, 0.08, 2.2], pos: [-1.4, 0.04, 3.3], color: "#c8c2b8", pin: "carport" }
      ],
      segments: [
        { shortBtn: "1. Fondasi", headline: "1. Fondasi & Sloof", shortSpec: "Beton bertulang K-225", pct: 0.18, narration: "Fondasi batu kali dan sloof beton menjadi tumpuan utama.", cam: { pos: [11.2, 8.2, 11.8], target: [0, 0.5, 0.2], zoom: 1.18 }, explodeAuto: 0, pins: [{ key: "sloof", text: "SLOOF K-225", dx: 60, dy: -36, primary: true }] },
        { shortBtn: "2. Dinding", headline: "2. Dinding & Kusen", shortSpec: "Bata plester & kaca", pct: 0.34, narration: "Dinding bata dan jendela kaca terpasang presisi.", cam: { pos: [10.4, 9.0, 12.6], target: [-0.2, 1.5, 0], zoom: 1.16 }, explodeAuto: 0, pins: [{ key: "kusen", text: "KUSEN KACA", dx: 64, dy: -34, primary: true }] },
        { shortBtn: "3. Atap", headline: "3. Rangka & Atap", shortSpec: "Baja ringan & terakota", pct: 0.22, narration: "Rangka atap melindungi seluruh ruang di bawahnya.", cam: { pos: [11.6, 11.4, 11.2], target: [0, 2.5, -0.3], zoom: 1.14 }, explodeAuto: 0, pins: [{ key: "atap", text: "ATAP TERAKOTA", dx: 62, dy: -38, primary: true }] },
        { shortBtn: "4. Carport", headline: "4. Finishing & Carport", shortSpec: "Carport paving & teras", pct: 0.14, narration: "Carport depan melengkapi kenyamanan hunian modern.", cam: { pos: [12.4, 9.6, 13.0], target: [0, 1.4, 0.3], zoom: 1.04 }, explodeAuto: 0, pins: [{ key: "carport", text: "CARPORT", dx: -64, dy: -34, primary: true }] },
        { shortBtn: "5. RAB", headline: "5. Rekap RAB & Bedah", shortSpec: "Bedah 4 lapis bangunan", pct: 0.12, narration: "Bedah lengkap empat lapisan struktur dan estimasi biaya rumah.", cam: { pos: [13.8, 12.2, 13.8], target: [0, 2.5, 0], zoom: 0.88 }, explodeAuto: 0.65, pins: [{ key: "dinding", text: "STRUKTUR UTUH", dx: 64, dy: 8, primary: true }] }
      ]
    }
  };
  const st = { scen: "pasar_hujan", bud: 38, seg: 0, el: 0, dur: 6.5, play: true, theme: "hybrid", sz: false, rain: false, ink: 1, expM: null, expC: 0, grow: [1, 0, 0, 0], anim: false, goal: { pos: new THREE.Vector3(6.5, 5.2, 6.5), target: new THREE.Vector3(0, 0.4, 0), zoom: 1.08 } };
  const fmtJt = (v) => `Rp ${String(Math.round(v * 10) / 10).replace(".", ",")} Jt`;
  const gl = document.getElementById("glMount"), scene = new THREE.Scene(), camera = new THREE.OrthographicCamera(-2.2, 2.2, 3.8, -3.8, 0.1, 140);
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true }); renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; gl.appendChild(renderer.domElement);
  const controls = new OrbitControls(camera, renderer.domElement); controls.enableDamping = true; controls.addEventListener("start", () => { st.anim = false; });
  scene.add(new THREE.HemisphereLight(0xfffdf8, 0x8b8175, 0.9)); const dirLight = new THREE.DirectionalLight(0xfff6e5, 1.2); dirLight.position.set(8, 15, 7); dirLight.castShadow = true; scene.add(dirLight);
  const rainGeo = new THREE.BufferGeometry(), rainPos = new Float32Array(120 * 3); for (let i = 0; i < 120; i++) { rainPos[i*3] = (Math.random()-0.5)*5.4; rainPos[i*3+1] = Math.random()*4.4; rainPos[i*3+2] = (Math.random()-0.5)*5.4; }
  rainGeo.setAttribute("position", new THREE.BufferAttribute(rainPos, 3)); const rainPts = new THREE.Points(rainGeo, new THREE.PointsMaterial({ color: 0x7dd3fc, size: 0.056 })); rainPts.visible = false; scene.add(rainPts);
  const root = new THREE.Group(); scene.add(root); let layers = [], anchors = {}, meshes = [];
  function buildObjs(list) {
    while (root.children.length) root.remove(root.children[0]); layers = [new THREE.Group(), new THREE.Group(), new THREE.Group(), new THREE.Group()]; root.add(...layers); anchors = {}; meshes = [];
    (list || []).forEach((o, i) => {
      const p = layers[Math.max(0, Math.min(3, (o.layer || 1) - 1))], g = o.type === "cyl" ? new THREE.CylinderGeometry(...(o.size || [0.2,0.2,0.5]), 18) : o.type === "sph" ? new THREE.SphereGeometry(Array.isArray(o.size)?o.size[0]:(o.size||0.25), 16, 12) : new THREE.BoxGeometry(...(o.size || [1,0.5,1]));
      const sMat = new THREE.MeshStandardMaterial({ color: o.color || "#d95d39", roughness: 0.55 }), iMat = new THREE.MeshBasicMaterial({ color: 0xf3eee4 }), bMat = new THREE.MeshBasicMaterial({ color: o.glowNight ? 0xfacc15 : 0x0e223d });
      const m = new THREE.Mesh(g, sMat); m.position.set(...(o.pos || [0,0.5,0])); if (o.rot) m.rotation.set(...o.rot); m.castShadow = true; m.receiveShadow = true;
      const edge = new THREE.LineSegments(new THREE.EdgesGeometry(g, 24), new THREE.LineBasicMaterial({ color: 0x1d1b19, transparent: true, opacity: 0.68 })); m.add(edge);
      m.userData = { sMat, iMat, bMat, edge, glow: Boolean(o.glowNight), ord: 0.1 + (i / Math.max(1, list.length)) * 0.85 }; p.add(m); meshes.push(m);
      if (o.pin) { const a = new THREE.Object3D(); a.position.set(...(o.pos || [0,0.5,0])); p.add(a); anchors[o.pin] = a; }
    });
  }
  function applyTheme(t) {
    st.theme = t; const box = document.getElementById("stageBox"), seg = SCENARIOS[st.scen].segments[st.seg];
    box.classList.toggle("ink-mode", t === "ink"); box.classList.toggle("blueprint-mode", t === "blueprint"); box.style.background = (t === "hybrid" && seg?.sky) ? seg.sky : "";
    document.getElementById("inkSliderBox").classList.toggle("hidden", t !== "ink");
    meshes.forEach((m) => {
      m.material = t === "ink" ? m.userData.iMat : t === "blueprint" ? m.userData.bMat : m.userData.sMat;
      m.visible = t !== "ink" || st.ink >= m.userData.ord * 0.92;
      m.userData.edge.material.color.setHex(t === "blueprint" ? 0x38bdf8 : 0x1d1b19);
      if (t === "hybrid" && m.userData.glow) { m.material.emissive = new THREE.Color(seg?.glow ? 0xfacc15 : 0x000000); m.material.emissiveIntensity = seg?.glow ? 1.4 : 0; }
    });
  }
  function selectSeg(idx) {
    const sc = SCENARIOS[st.scen], sg = sc.segments[idx]; st.seg = idx; st.el = 0; st.expM = null; st.rain = Boolean(sg.rain);
    if (sg.sun) dirLight.intensity = sg.sun;
    document.getElementById("segProgressText").textContent = `Babak ${idx + 1} / ${sc.segments.length}`; document.getElementById("statusSegPill").textContent = `BABAK ${idx + 1}/${sc.segments.length}`;
    document.getElementById("atmHeadline").textContent = sg.headline; document.getElementById("atmSpecShort").textContent = sg.shortSpec;
    document.getElementById("statusBudgetPill").textContent = sc.mode === "story" ? (sg.timeLabel || `BABAK ${idx + 1}`) : fmtJt(st.bud);
    document.getElementById("atmPctBadge").textContent = sc.mode === "story" ? (sg.timeLabel || `BABAK ${idx + 1}`) : `${Math.round(sg.pct * 100)}% · ${fmtJt(st.bud * sg.pct)}`;
    applyTheme(st.theme); const c = sg.cam || { pos: [7, 5.5, 7], target: [0, 1, 0], zoom: 1.0 }; st.goal.pos.set(...c.pos); st.goal.target.set(...c.target); st.goal.zoom = c.zoom; st.anim = true;
    document.querySelectorAll(".seg-btn").forEach((b, i) => b.classList.toggle("act", i === idx));
    document.getElementById("panelRabRows").innerHTML = sc.segments.map((s, i) => `<div class="row-between" style="padding:2px 4px;border-radius:4px;${i===idx?'background:rgba(250,204,21,0.16);color:#facc15;font-weight:700;':''}"><span>${s.headline}</span><span class="mono">${sc.mode==="story"?(s.timeLabel||""):fmtJt(st.bud*s.pct)}</span></div>`).join("");
  }
  function switchScen(k, custom = null) {
    st.scen = k; const sc = SCENARIOS[k]; st.bud = sc.defaultBudget; st.dur = sc.mode === "story" ? Math.max(4.5, sc.defaultBudget / sc.segments.length) : 5.5; st.grow = [1, 0, 0, 0];
    const w = gl.clientWidth || 400, h = gl.clientHeight || 711, a = w / h, fs = sc.frustumSize || 8.4; renderer.setSize(w, h, false); camera.left = (-fs*a)/2; camera.right = (fs*a)/2; camera.top = fs/2; camera.bottom = -fs/2; camera.updateProjectionMatrix();
    document.getElementById("panelScenarioTitle").textContent = sc.panelTitle; document.getElementById("atmKicker").textContent = sc.kicker; document.getElementById("panelPerUnitNote").textContent = sc.unitNote; document.getElementById("panelTotalBudget").textContent = sc.mode === "story" ? `${st.bud} Detik` : fmtJt(st.bud);
    document.getElementById("budgetGroup").innerHTML = sc.budgets.map((b) => `<button data-b="${b.val}" class="bud-btn btn ${b.val===st.bud?'act':''}">${b.title}</button>`).join("");
    document.querySelectorAll(".bud-btn").forEach((b) => b.addEventListener("click", () => { st.bud = Number(b.dataset.b); if (sc.mode === "story") st.dur = Math.max(4.5, st.bud / sc.segments.length); document.getElementById("panelTotalBudget").textContent = sc.mode === "story" ? `${st.bud} Detik` : fmtJt(st.bud); selectSeg(st.seg); }));
    document.getElementById("segBtnGroup").innerHTML = sc.segments.map((s, i) => `<button class="seg-btn btn ${i===0?'act':''}">${s.shortBtn}</button>`).join("");
    document.querySelectorAll(".seg-btn").forEach((b, i) => b.addEventListener("click", () => selectSeg(i)));
    buildObjs(custom ? custom.objects : sc.objects); selectSeg(0);
  }
  document.querySelectorAll(".scen-btn").forEach((b) => b.addEventListener("click", () => { document.querySelectorAll(".scen-btn").forEach((x) => x.classList.remove("act")); b.classList.add("act"); switchScen(b.dataset.scen); }));
  document.getElementById("btnToggleCustom").addEventListener("click", () => document.getElementById("customBuilderBox").classList.toggle("hidden"));
  document.getElementById("btnLoadSampleStory").addEventListener("click", () => { document.getElementById("customJsonInput").value = JSON.stringify(PASAR_HUJAN_PRESET, null, 2); });
  document.getElementById("btnLoadSampleJson").addEventListener("click", () => { document.getElementById("customJsonInput").value = JSON.stringify(SCENARIOS.warung, null, 2); });
  document.getElementById("btnApplyCustom").addEventListener("click", () => { try { const p = JSON.parse(document.getElementById("customJsonInput").value); SCENARIOS.custom = { id: "custom", mode: p.mode || "story", panelTitle: p.panelTitle || "Skenario Kustom", kicker: p.kicker || "JSON KUSTOM", unitNote: p.unitNote || "Dinamis", frustumSize: p.frustumSize || 8.4, budgets: p.budgets || [{ val: 30, title: "30s", sub: "Cepat" }], defaultBudget: p.defaultBudget || 30, objects: p.objects || PASAR_HUJAN_PRESET.objects, segments: p.segments || PASAR_HUJAN_PRESET.segments }; switchScen("custom", p); } catch (e) { document.getElementById("customStatusMsg").textContent = e.message; } });
  document.getElementById("btnModeHybrid").addEventListener("click", () => applyTheme("hybrid")); document.getElementById("btnModeInk").addEventListener("click", () => applyTheme("ink")); document.getElementById("btnModeBlueprint").addEventListener("click", () => applyTheme("blueprint"));
  document.getElementById("btnSafeZone").addEventListener("click", () => { st.sz = !st.sz; document.getElementById("safeZoneOverlay").classList.toggle("visible", st.sz); });
  document.getElementById("inkDrawSlider").addEventListener("input", (e) => { st.ink = Number(e.target.value) / 100; document.getElementById("inkDrawVal").textContent = `${e.target.value}%`; applyTheme("ink"); });
  document.getElementById("explodeSlider").addEventListener("input", (e) => { st.expM = Number(e.target.value) / 100; document.getElementById("explodeVal").textContent = `${e.target.value}%`; });
  document.getElementById("btnAutoExplode").addEventListener("click", () => { st.expM = null; });
  document.getElementById("btnPlayPause").addEventListener("click", (e) => { st.play = !st.play; e.target.textContent = st.play ? "⏸ Pause Alur" : "▶ Play Alur"; });
  document.getElementById("btnResetCam").addEventListener("click", () => selectSeg(st.seg));
  document.getElementById("btnResetFlow").addEventListener("click", () => selectSeg(0));
  const pv = new THREE.Vector3(); let last = performance.now();
  function loop(now) {
    const dt = Math.min(0.05, (now - last) / 1000); last = now; const sc = SCENARIOS[st.scen], sg = sc.segments[st.seg];
    if (st.play) { st.el += dt; if (st.el >= st.dur) selectSeg((st.seg + 1) % sc.segments.length); }
    const p01 = Math.min(1, st.el / st.dur), wds = sg.narration.trim().split(/\s+/), aw = Math.min(wds.length - 1, Math.floor(p01 * wds.length)), s0 = Math.floor(aw / 4) * 4;
    document.getElementById("subtitleBand").innerHTML = `<div class="sub-line">${wds.slice(s0, s0 + 4).map((w, i) => `<span class="sub-pill ${s0+i===aw?'active':''}">${w}</span>`).join("")}</div>`;
    const card = document.getElementById("checklistCard"); card.classList.toggle("visible", st.seg === 4);
    if (st.seg === 4) { const ar = Math.min(4, Math.floor(p01 * 5)); document.getElementById("chkTotalBadge").textContent = sc.mode === "story" ? `TOTAL ${st.bud} DETIK` : `TOTAL ${fmtJt(st.bud)}`; document.getElementById("checklistRows").innerHTML = sc.segments.map((s, i) => `<div class="chk-row ${i===ar?'active':''}"><span><span class="chk-num">${i+1}</span> ${s.headline.replace(/^\d+\.\s*/,"")}</span><span class="mono">${sc.mode==="story"?(s.timeLabel||""):fmtJt(st.bud*s.pct)}</span></div>`).join(""); }
    const k = 1 - Math.exp(-dt * 4.8); if (st.anim) { camera.position.lerp(st.goal.pos, k); controls.target.lerp(st.goal.target, k); camera.zoom += (st.goal.zoom - camera.zoom) * k; camera.updateProjectionMatrix(); } controls.update();
    layers.forEach((g, i) => { st.grow[i] += ((i <= st.seg ? 1 : 0.001) - st.grow[i]) * (1 - Math.exp(-dt * 6.8)); g.visible = st.grow[i] > 0.02; g.scale.y = Math.max(0.001, st.grow[i]); });
    rainPts.visible = st.rain && st.theme !== "ink"; if (rainPts.visible) { const a = rainPts.geometry.attributes.position.array; for (let i = 0; i < 120; i++) { a[i*3] -= dt * 0.5; a[i*3+1] -= dt * 4.0; if (a[i*3+1] < 0) { a[i*3] = (Math.random()-0.5)*5.4; a[i*3+1] = 4.4; } } rainPts.geometry.attributes.position.needsUpdate = true; }
    const te = st.expM !== null ? st.expM : (sg.explodeAuto || 0); st.expC += (te - st.expC) * k; layers.forEach((g, i) => { g.position.y = st.expC * ((sc.explodeStepY || [0,0.5,1,1.5])[i] || 0); });
    let sm = "", hm = ""; (sg.pins || []).forEach((p) => { const an = anchors[p.key]; if (!an) return; an.getWorldPosition(pv); pv.project(camera); const ax = Math.max(26, Math.min(374, (pv.x*0.5+0.5)*400)), ay = Math.max(115, Math.min(600, (-pv.y*0.5+0.5)*711)), lx = Math.max(56, Math.min(344, ax + (p.dx||55))), ly = Math.max(115, Math.min(600, ay + (p.dy||-35))); sm += `<polyline fill="none" stroke="${st.theme==='blueprint'?'#38bdf8':'#1d1b19'}" stroke-width="1.8" points="${ax.toFixed(1)},${ay.toFixed(1)} ${((ax+lx)*0.5).toFixed(1)},${ly.toFixed(1)} ${lx.toFixed(1)},${ly.toFixed(1)}" />`; hm += `<div class="comp-pin ${p.primary?'':'secondary'}" style="left:${((lx/400)*100).toFixed(1)}%;top:${((ly/711)*100).toFixed(1)}%;">${p.text}</div>`; });
    document.getElementById("pinSvg").innerHTML = sm; document.getElementById("pinHtmlLayer").innerHTML = hm; renderer.render(scene, camera); requestAnimationFrame(loop);
  }
  switchScen("pasar_hujan"); requestAnimationFrame(loop);
</script>
</body>
</html>
```

## 02jadikancerita-3d/scripts/build_bundle.py

```
#!/usr/bin/env python3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_FILE = ROOT / "repo_bundle.md"
SKIP_DIRS = {".git", "node_modules", "__pycache__", "episodes", "workspace"}
SKIP_FILES = {"repo_bundle.md", "runner.sh", ".gitkeep", ".DS_Store"}
TEXT_EXTS = {".md", ".js", ".json", ".py", ".sh", ".toml", ".html", ".css", ".yml", ".yaml", ".txt"}

def should_include(p: Path) -> bool:
    if any(part in SKIP_DIRS for part in p.parts):
        return False
    if p.name in SKIP_FILES:
        return False
    if p.name == ".gitignore":
        return True
    return p.suffix.lower() in TEXT_EXTS

def main() -> None:
    files = sorted(
        [p for p in ROOT.rglob("*") if p.is_file() and should_include(p.relative_to(ROOT))],
        key=lambda x: x.relative_to(ROOT).as_posix(),
    )
    sections = [
        "# REPO BUNDLE — 02jadikancerita-3d\n",
        f"Total berkas terindeks: **{len(files)}** (dihasilkan otomatis oleh `scripts/build_bundle.py`).\n",
    ]
    for fp in files:
        rel = fp.relative_to(ROOT).as_posix()
        content = fp.read_text(encoding="utf-8", errors="replace").rstrip("\n")
        sections.append(f"## 02jadikancerita-3d/{rel}\n\n```\n{content}\n```\n")
    OUT_FILE.write_text("\n".join(sections), encoding="utf-8")
    print(f"[OK] repo_bundle.md diperbarui ({len(files)} berkas).")

if __name__ == "__main__":
    main()
```

## 02jadikancerita-3d/scripts/preflight.sh

```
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
```

## 02jadikancerita-3d/worker.js

```
export default {
  async fetch(req, env, ctx) {
    if (req.method !== "POST") return new Response("OK");
    if (!env.WEBHOOK_SECRET || req.headers.get("X-Telegram-Bot-Api-Secret-Token") !== env.WEBHOOK_SECRET) {
      return new Response("Forbidden", { status: 403 });
    }
    const update = await req.json();
    ctx.waitUntil(handle(update, env));
    return new Response("OK");
  },
};

const MENU = { inline_keyboard: [[{ text: "📊 Status", callback_data: "status" }, { text: "❓ Bantuan", callback_data: "help" }]] };
const HELP = `Perintah 02jadikancerita-3d:
/status
/produksi 001 | topik: sudut pasar pagi hingga hujan malam
/naskah 001 (isi naskah/JSON di baris berikutnya, atau lampirkan file .md/.json)
/vo 001 (caption pada rekaman audio)`;

async function handle(update, env) {
  const cb = update.callback_query;
  const msg = cb ? cb.message : update.message;
  if (!msg) return;
  const chat = String(msg.chat.id);
  const tg = async (method, body) => (await fetch(`https://api.telegram.org/bot${env.TELEGRAM_BOT_TOKEN}/${method}`, {
    method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body),
  })).json();
  const say = (text) => tg("sendMessage", { chat_id: chat, text, reply_markup: MENU });
  if (cb) await tg("answerCallbackQuery", { callback_query_id: cb.id });
  const allowed = (env.ALLOWED_CHAT_IDS || "").split(",").map((x) => x.trim());
  if (!allowed.includes(chat)) return say(`⛔ Akses ditolak. Chat ID Anda: ${chat}`);
  const gh = async (path, method = "GET", body) => {
    const r = await fetch(`https://api.github.com/repos/${env.GITHUB_REPO}${path}`, {
      method,
      headers: { Authorization: `Bearer ${env.GITHUB_PAT}`, Accept: "application/vnd.github+json", "User-Agent": "tg-worker-jadikancerita-3d" },
      body: body && JSON.stringify(body),
    });
    if (!r.ok && !(method === "GET" && r.status === 404)) throw new Error(`GitHub ${r.status} pada ${method} ${path.split("?")[0]}`);
    return r.status === 204 || r.status === 404 ? null : r.json();
  };
  const download = async (fileId) => {
    const info = await tg("getFile", { file_id: fileId });
    if (!info.ok) throw new Error("File gagal diambil (maksimal 20 MB)");
    return (await fetch(`https://api.telegram.org/file/bot${env.TELEGRAM_BOT_TOKEN}/${info.result.file_path}`)).arrayBuffer();
  };
  try {
    const text = cb ? `/${cb.data}` : (msg.text || msg.caption || "").trim();
    if (/^\/status\b/i.test(text)) {
      const d = await gh("/actions/runs?per_page=5");
      const lines = (d?.workflow_runs || []).map((r) => `${r.conclusion === "success" ? "✅" : r.conclusion === "failure" ? "❌" : "⏳"} ${r.name} #${r.run_number}: ${r.conclusion || r.status}`);
      return say(lines.join("\n") || "Worker jadikancerita-3d-bot aktif (belum ada workflow run).");
    }
    const m = text.match(/^\/(produksi|naskah|vo)(?:@\w+)?\s+(\d+)/i);
    if (!m) return say(HELP);
    const cmd = m[1].toLowerCase(), ep = m[2].padStart(3, "0");
    if (cmd === "vo") {
      const audio = msg.voice || msg.audio || msg.document;
      if (!audio) return say("Lampirkan audio dengan caption /vo " + ep);
      const bytes = new Uint8Array(await download(audio.file_id));
      let bin = "";
      for (let i = 0; i < bytes.length; i += 0x8000) bin += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000));
      const path = `/contents/episodes/ep${ep}/input_vo.bin`, old = await gh(`${path}?ref=state`);
      await gh(path, "PUT", { message: `state(ep${ep}): vo via telegram`, content: btoa(bin), branch: "state", sha: old?.sha });
      await gh("/dispatches", "POST", { event_type: "produce_episode", client_payload: { episode_id: ep, chat_id: chat } });
      return say(`🎙️ Audio Ep. #${ep} tersimpan di state, antrean produksi dikirim.`);
    }
    let body = text.replace(/^\/(\w+)@\w+/, "/$1");
    if (cmd === "naskah" && msg.document) body = `/naskah ${ep}\n${new TextDecoder().decode(await download(msg.document.file_id))}`;
    if (cmd === "naskah" && !body.includes("\n")) return say("Isi naskah di baris berikutnya, atau kirim file .md/.json.");
    const issue = await gh("/issues", "POST", { title: `${cmd} ep${ep}`, body });
    return say(`🚀 Ep. #${ep} diteruskan ke ${env.GITHUB_REPO}: ${issue.html_url}`);
  } catch (e) { return say(`❌ ${e.message}`); }
}
```

## 02jadikancerita-3d/wrangler.toml

```
name = "jadikancerita-3d-bot"
main = "worker.js"
compatibility_date = "2026-01-01"
keep_vars = true
```
