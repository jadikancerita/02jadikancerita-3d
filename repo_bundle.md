# REPO BUNDLE — 02jadikancerita-3d

Total berkas terindeks: **14** (dihasilkan otomatis oleh `scripts/build_bundle.py`).

## 02jadikancerita-3d/.gitignore

```
node_modules/
__pycache__/
*.pyc
.DS_Store
workspace/
episodes/
```

## 02jadikancerita-3d/BASELINE_LOCK.md

```
# BASELINE LOCK — PROTOTIPE `02jadikancerita-3d` (TAHAP 7)

- **Status:** Baseline prototipe mandiri 9 aspek dikunci (tag Git: `proto-baseline-v1`).
- **Dasar sebelum Tahap 7:** `36eb2c1`
- **Validasi statis (`VALIDATION_REPORT.md`):** **PASS:** 62 | **WARN:** 2 | **FAIL:** 0
- **Uji Chrome Android:** Belum terkonfirmasi (langsung masuk Tahap 7 atas pilihan pengguna).
- **Perbaikan diterapkan (`index.html` & `master-base/index.html`):**
  1. Override CSS `.ink-mode.night-ui` agar judul/kicker kontras gelap di atas krem `#f3eee4` pada babak 4–5.
  2. Fallback `String(sg.narration || "").trim()` agar JSON kustom tanpa `narration` tidak error.
  3. `disposeTree()` melepas `sMat`, `iMat`, dan `bMat` di `userData` tanpa double-dispose.
  4. Cache elemen DOM dan string `innerHTML` untuk subtitle, rekap, dan pin SVG/HTML di `loop()`.
- **Ditunda (di luar baseline prototipe):** `worker.js` branch `state` dan arsip `reference/Unified_AAPE_v2.1.html`.
- **Batasan aktif:** Tanpa `.github/workflows` dan tanpa menyentuh repositori lain di luar `02jadikancerita-3d`.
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

## 02jadikancerita-3d/VALIDATION_REPORT.md

```
# VALIDATION REPORT — TAHAP 5 (`02jadikancerita-3d`)

- **PASS:** 62 | **WARN:** 2 | **FAIL:** 0
- **Uji Chrome Android:** Belum dijalankan (dijadwalkan di Tahap 6).

## Peringatan Audit (Tindak Lanjut Tahap 7)
- Worker /vo: memerlukan branch 'state' saat pipeline diaktifkan nanti.
- Arsip reference/Unified_AAPE_v2.1.html tanpa listener resize & toggle .act tema (index.html sudah ada).

## Gagal
- Tidak ada.

## Lulus
- Berkas ada: .gitignore
- Berkas ada: MASTER_INSTRUCTION.md
- Berkas ada: REPO_ARCHITECTURE.md
- Berkas ada: repo_bundle.md
- Berkas ada: wrangler.toml
- Berkas ada: worker.js
- Berkas ada: master-base/assets_library.json
- Berkas ada: reference/Unified_AAPE_v2.1.html
- Berkas ada: index.html
- Berkas ada: master-base/index.html
- Berkas ada: scripts/build_bundle.py
- Berkas ada: scripts/preflight.sh
- Tidak ada .github/workflows
- Bebas battery1persen: wrangler.toml
- Bebas battery1persen: worker.js
- Bebas battery1persen: index.html
- Bebas battery1persen: master-base/index.html
- Bebas battery1persen: master-base/assets_library.json
- Bebas battery1persen: scripts/build_bundle.py
- scripts/preflight.sh hanya memuat guard battery1persen
- index.html == master-base/index.html
- Modul ES ada: index.html
- Semua 43 DOM ID cocok: index.html
- Sintaks ES module valid: index.html
- Modul ES ada: reference/Unified_AAPE_v2.1.html
- Semua 42 DOM ID cocok: reference/Unified_AAPE_v2.1.html
- Sintaks ES module valid: reference/Unified_AAPE_v2.1.html
- Blok preset ada: pasar_hujan
- Pin 3D preset pasar_hujan cocok (8)
- Layer preset pasar_hujan valid (1-4)
- Total pct pasar_hujan = 1.00 (5 babak)
- Phase pasar_hujan valid
- Blok preset ada: hayalan
- Pin 3D preset hayalan cocok (8)
- Layer preset hayalan valid (1-4)
- Total pct hayalan = 1.00 (5 babak)
- Phase hayalan valid
- Blok preset ada: warung
- Pin 3D preset warung cocok (5)
- Layer preset warung valid (1-4)
- Total pct warung = 1.00 (5 babak)
- Phase warung valid
- Aspek OK: A1_viewport_safezone
- Aspek OK: A2_hybrid_overshoot
- Aspek OK: A3_4_waktu_cahaya
- Aspek OK: A4_glow_malam
- Aspek OK: A5_partikel_3d
- Aspek OK: A6_orbit_kamera
- Aspek OK: A7_4_lapis_explode
- Aspek OK: A8_pin_rekap
- Aspek OK: A9_json_subtitle
- assets_library.json punya viewport
- assets_library.json punya themes
- assets_library.json punya lighting_phases
- assets_library.json punya modes
- wrangler.toml sesuai
- worker.js punya env.TELEGRAM_BOT_TOKEN
- worker.js punya env.WEBHOOK_SECRET
- worker.js punya env.GITHUB_PAT
- worker.js punya env.GITHUB_REPO
- worker.js punya env.ALLOWED_CHAT_IDS
- repo_bundle.md bebas rekursi/runner
```

## 02jadikancerita-3d/index.html

```
<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>02jadikancerita-3d — Prototipe 9 Aspek (Hybrid Ink + Shaded 3D)</title>
  <script type="importmap">
    { "imports": {
      "three": "https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js",
      "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"
    } }
  </script>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; -webkit-tap-highlight-color: transparent; }
    body { background: #141210; color: #f3eee4; font-family: system-ui, -apple-system, sans-serif; min-height: 100dvh; display: flex; justify-content: center; padding: 10px; }
    .mono { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }
    .hidden { display: none !important; }
    .studio-shell { width: 100%; max-width: 900px; display: grid; grid-template-columns: 1fr; gap: 12px; align-items: start; }
    @media (min-width: 820px) { .studio-shell { grid-template-columns: 400px 1fr; } }
    .stage-9-16 { position: relative; width: 100%; max-width: 400px; margin: 0 auto; aspect-ratio: 9/16; border-radius: 22px; overflow: hidden; border: 2px solid #35302a; background: #efe7d6; touch-action: none; transition: border-color 0.35s ease; }
    .stage-9-16.ink-mode { background: #f3eee4 !important; border-color: #1d1b19; }
    .stage-9-16.blueprint-mode { background: radial-gradient(circle at 50% 35%, #132c4e 0%, #091526 100%) !important; border-color: #38bdf8; }
    #glMount, #glMount canvas, #pinSvg, #pinHtmlLayer { position: absolute; inset: 0; width: 100% !important; height: 100% !important; display: block; }
    #pinSvg, #pinHtmlLayer { pointer-events: none; z-index: 6; }
    .atm-header { position: absolute; top: 14px; left: 14px; width: 64%; z-index: 10; pointer-events: none; }
    .atm-kicker { font: 800 9.5px ui-monospace, monospace; letter-spacing: 0.04em; color: #b84422; text-transform: uppercase; }
    .atm-headline { font: 900 16.5px/1.15 system-ui, sans-serif; color: #181614; margin-top: 2px; text-shadow: 0 1px 0 rgba(255,255,255,0.45); }
    .atm-subspec { display: inline-flex; align-items: center; gap: 5px; margin-top: 5px; padding: 2px 7px; border-radius: 6px; font-size: 9.5px; font-weight: 700; background: rgba(255,252,247,0.92); color: #1d1b19; border: 1.5px solid #1d1b19; }
    .night-ui .atm-kicker { color: #facc15; } .night-ui .atm-headline { color: #f8fafc; text-shadow: 0 1px 4px rgba(0,0,0,0.65); }
    .ink-mode.night-ui .atm-kicker { color: #b84422; } .ink-mode.night-ui .atm-headline { color: #181614; text-shadow: 0 1px 0 rgba(255,255,255,0.45); }
    .blueprint-mode .atm-kicker { color: #38bdf8; } .blueprint-mode .atm-headline { color: #f0f9ff; text-shadow: none; }
    .blueprint-mode .atm-subspec { background: rgba(11,25,44,0.92); color: #e0f2fe; border-color: #38bdf8; }
    .atm-status-wrap { position: absolute; top: 14px; right: 12px; z-index: 10; display: flex; flex-direction: column; align-items: flex-end; gap: 4px; pointer-events: none; }
    .atm-pill-dark { background: #181614; color: #facc15; padding: 3px 8px; border-radius: 999px; font: 800 9.5px ui-monospace, monospace; }
    .atm-pill-light { background: rgba(255,252,247,0.92); color: #1d1b19; border: 1.5px solid #1d1b19; padding: 2px 8px; border-radius: 999px; font: 800 9px ui-monospace, monospace; }
    .blueprint-mode .atm-pill-light { background: rgba(11,25,44,0.9); color: #fef08a; border-color: #38bdf8; }
    .comp-pin { position: absolute; transform: translate(-50%, -50%); background: rgba(255,252,247,0.96); color: #1d1b19; border: 1.5px solid #1d1b19; padding: 2px 6px; border-radius: 6px; font: 800 8.5px ui-monospace, monospace; white-space: nowrap; box-shadow: 2px 2px 0 rgba(29,27,25,0.85); }
    .comp-pin.secondary { opacity: 0.88; font-size: 8px; }
    .blueprint-mode .comp-pin { background: rgba(9,21,38,0.94); color: #e0f2fe; border-color: #38bdf8; box-shadow: 2px 2px 0 rgba(56,189,248,0.55); }
    .checklist-card { position: absolute; left: 12px; right: 12px; bottom: 58px; z-index: 11; background: rgba(255,252,247,0.95); color: #1d1b19; border: 1.5px solid #1d1b19; border-radius: 12px; padding: 8px 10px; font-size: 10px; display: none; box-shadow: 3px 3px 0 rgba(29,27,25,0.85); }
    .checklist-card.visible { display: block; }
    .blueprint-mode .checklist-card { background: rgba(9,21,38,0.93); color: #e0f2fe; border-color: #38bdf8; box-shadow: 3px 3px 0 rgba(56,189,248,0.5); }
    .chk-row { display: flex; justify-content: space-between; align-items: center; gap: 6px; padding: 2px 5px; border-radius: 5px; }
    .chk-row.active { background: #facc15; color: #1d1b19; font-weight: 800; }
    .chk-num { display: inline-flex; width: 14px; height: 14px; align-items: center; justify-content: center; border-radius: 99px; background: #1d1b19; color: #facc15; font: 800 8.5px monospace; margin-right: 3px; }
    .safe-zone-overlay { position: absolute; inset: 0; z-index: 14; pointer-events: none; display: none; border: 2px dashed #38bdf8; }
    .safe-zone-overlay.visible { display: block; }
    .sz-top { height: 11%; border-bottom: 1.5px dashed #38bdf8; background: rgba(56,189,248,0.08); }
    .sz-mid { position: absolute; top: 66%; left: 0; right: 0; border-top: 1.5px dashed #ef4444; }
    .sz-right { position: absolute; top: 28%; bottom: 18%; right: 0; width: 14%; border-left: 1.5px dashed #f97316; background: rgba(249,115,22,0.08); }
    .sz-sub { position: absolute; left: 8px; right: 8px; bottom: 8px; height: 44px; border: 1.5px dashed #facc15; border-radius: 8px; background: rgba(250,204,21,0.08); }
    .sz-tag { display: inline-block; font: 800 8px ui-monospace, monospace; background: #091526; color: #38bdf8; padding: 1px 4px; border-radius: 4px; }
    .subtitle-band { position: absolute; left: 8px; right: 8px; bottom: 12px; z-index: 12; display: flex; justify-content: center; pointer-events: none; }
    .sub-line { display: inline-flex; flex-wrap: nowrap; align-items: center; gap: 3px; background: rgba(20,18,16,0.93); padding: 5px 7px; border-radius: 10px; max-width: 100%; overflow: hidden; }
    .sub-pill { color: #f7f3eb; font: 800 11.5px/1.15 system-ui, sans-serif; padding: 2px 5px; border-radius: 5px; white-space: nowrap; }
    .sub-pill.active { background: #facc15; color: #1d1b19; }
    .control-panel { background: #1c1917; border: 1.5px solid #35302a; border-radius: 18px; padding: 12px; display: flex; flex-direction: column; gap: 9px; }
    .row-between { display: flex; align-items: center; justify-content: space-between; gap: 6px; }
    .grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 5px; }
    .grid-5 { display: grid; grid-template-columns: repeat(5, 1fr); gap: 4px; }
    .grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 5px; }
    .grid-2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: 6px; }
    .btn { padding: 6px 7px; border-radius: 9px; border: 1px solid #3d3731; background: #292521; color: #e6dfd5; font-size: 10px; font-weight: 700; cursor: pointer; }
    .btn.act { background: #facc15; color: #1d1b19; border-color: #facc15; font-weight: 800; }
    .btn-accent { background: #d95d39; color: #fff; border-color: #d95d39; font-weight: 800; }
    .box-dark { background: #141210; border: 1px solid #2e2a26; border-radius: 11px; padding: 7px 9px; font-size: 10px; }
    textarea { width: 100%; background: #1f1c19; color: #f3eee4; border: 1px solid #35302a; border-radius: 8px; padding: 6px; font-size: 9.5px; margin: 5px 0; }
    input[type="range"] { accent-color: #d95d39; }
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
      <div class="row-between" style="margin-bottom:4px;border-bottom:1px solid rgba(128,128,128,0.25);padding-bottom:3px;"><span class="mono" id="chkHeaderTitle" style="font-weight:800;font-size:9px;">REKAP 5 BABAK</span><span class="mono" id="chkTotalBadge" style="background:#1d1b19;color:#facc15;padding:1px 6px;border-radius:4px;font-weight:800;">38 DETIK</span></div>
      <div id="checklistRows"></div>
    </aside>
    <div class="safe-zone-overlay" id="safeZoneOverlay"><div class="sz-top"><span class="sz-tag">HEADER &lt;11%</span></div><div class="sz-right"></div><div class="sz-mid"><span class="sz-tag" style="float:right;color:#fca5a5;">LANTAI 66%</span></div><div class="sz-sub"><span class="sz-tag" style="color:#facc15;">SUBTITLE 1 BARIS</span></div></div>
    <div class="subtitle-band" id="subtitleBand"></div>
  </section>
  <aside class="control-panel">
    <div class="row-between"><div><div class="mono" style="font-size:9px;color:#facc15;font-weight:800;">02jadikancerita-3d · Prototipe 9 Aspek</div><div style="font-size:12.5px;font-weight:800;" id="panelScenarioTitle">Cerita Mikro: Sudut Pasar</div></div><button id="btnResetCam" class="btn">Reset Cam</button></div>
    <div class="grid-4" id="scenarioSwitchGroup">
      <button data-scen="pasar_hujan" class="scen-btn btn act">1. Cerita</button>
      <button data-scen="hayalan" class="scen-btn btn">2. Hayalan</button>
      <button data-scen="warung" class="scen-btn btn">3. Budget</button>
      <button id="btnToggleCustom" class="btn" style="color:#facc15;">+ JSON</button>
    </div>
    <div id="customBuilderBox" class="box-dark hidden">
      <div class="row-between"><span class="mono" style="color:#facc15;font-weight:800;">JSON Dinamis</span><div style="display:flex;gap:4px;"><button id="btnLoadSampleStory" class="btn">Cerita</button><button id="btnLoadSampleHayalan" class="btn">Hayalan</button><button id="btnLoadSampleBudget" class="btn">RAB</button></div></div>
      <textarea id="customJsonInput" rows="4" class="mono" placeholder="Tempel JSON skenario..."></textarea>
      <div class="row-between"><span id="customStatusMsg" style="font-size:9.5px;color:#b8afa3;">Story, Hayalan, Budget &amp; Kustom.</span><button id="btnApplyCustom" class="btn act">Render</button></div>
    </div>
    <div><div class="row-between" style="margin-bottom:3px;"><span style="font-size:9.5px;color:#b8afa3;">Durasi / Skala</span><span class="mono" style="font-size:9.5px;color:#facc15;" id="panelPerUnitNote">5 Babak</span></div><div class="grid-3" id="budgetGroup"></div></div>
    <div><div class="row-between" style="margin-bottom:3px;"><span style="font-size:9.5px;color:#b8afa3;">5 Babak &amp; Orbit Kamera</span><span class="mono" style="font-size:9.5px;color:#facc15;" id="segProgressText">Babak 1 / 5</span></div><div class="grid-5" id="segBtnGroup"></div></div>
    <div class="box-dark"><div class="row-between" style="border-bottom:1px solid rgba(255,255,255,0.1);padding-bottom:3px;margin-bottom:3px;"><span id="panelBreakdownTitle" style="font-weight:700;">Rincian 5 Babak</span><span class="mono" style="color:#facc15;font-weight:800;" id="panelTotalBudget">38 Detik</span></div><div id="panelRabRows"></div></div>
    <div class="grid-4"><button id="btnModeHybrid" data-theme="hybrid" class="theme-btn btn act">Hybrid</button><button id="btnModeShaded" data-theme="shaded" class="theme-btn btn">Shaded</button><button id="btnModeInk" data-theme="ink" class="theme-btn btn">Ink</button><button id="btnModeBlueprint" data-theme="blueprint" class="theme-btn btn">Blueprint</button></div>
    <div class="grid-2"><button id="btnOvershoot" class="btn act">Overshoot: On</button><button id="btnSafeZone" class="btn">Safe-Zone: Off</button></div>
    <div id="inkSliderBox" class="box-dark hidden row-between"><label for="inkDrawSlider">Ink Draw</label><input id="inkDrawSlider" type="range" min="0" max="100" value="100" style="flex:1;" /><span id="inkDrawVal" class="mono" style="color:#facc15;">100%</span></div>
    <div class="box-dark row-between"><label for="explodeSlider">Bedah Lapisan</label><input id="explodeSlider" type="range" min="0" max="100" value="0" style="flex:1;" /><span id="explodeVal" class="mono" style="color:#facc15;">0%</span><button id="btnAutoExplode" class="btn">Auto</button></div>
    <div class="grid-2"><button id="btnPlayPause" class="btn btn-accent">⏸ Pause Alur</button><button id="btnResetFlow" class="btn">↺ Ulang Babak 1</button></div>
  </aside>
</main>
<script type="module">
  import * as THREE from "three";
  import { OrbitControls } from "three/addons/controls/OrbitControls.js";

  const LIGHT_PHASES = {
    pagi: { sky: "#efe7d6", sunPos: [9, 7.2, 8], sunCol: "#ffe5b4", sunInt: 1.15, hSky: "#fff8eb", hGnd: "#8d8275", hInt: 0.92, glow: 0.0, atmo: "mist" },
    siang: { sky: "#dde7f0", sunPos: [3, 16, 4], sunCol: "#ffffff", sunInt: 1.45, hSky: "#f0f9ff", hGnd: "#788591", hInt: 0.98, glow: 0.0, atmo: "motes" },
    sore: { sky: "#c9b5a0", sunPos: [-9, 6.2, -5], sunCol: "#ffb06b", sunInt: 0.85, hSky: "#fed7aa", hGnd: "#475569", hInt: 0.72, glow: 0.85, atmo: "rain" },
    malam_lampu: { sky: "#0b192c", sunPos: [-6, 12, 7], sunCol: "#60a5fa", sunInt: 0.36, hSky: "#1e3a5f", hGnd: "#0f172a", hInt: 0.45, glow: 1.65, atmo: "night" },
    rekap: { sky: "#091526", sunPos: [7.5, 11.5, 7.5], sunCol: "#7dd3fc", sunInt: 0.48, hSky: "#1e3a5f", hGnd: "#0b1320", hInt: 0.55, glow: 1.35, atmo: "night" }
  };

  const PASAR_HUJAN_PRESET = {
    id: "pasar_hujan", mode: "story", panelTitle: "Cerita Mikro: Sudut Pasar 4 Waktu", kicker: "CERITA MIKRO · TRANSISI 4 WAKTU", unitNote: "38s · Hybrid Ink + Shaded 3D", frustumSize: 8.4, explodeStepY: [0, 0.28, 0.62, 1.05],
    budgets: [{ val: 30, title: "30 Detik", sub: "Cepat" }, { val: 38, title: "38 Detik", sub: "Standar" }, { val: 45, title: "45 Detik", sub: "Lambat" }], defaultBudget: 38,
    objects: [
      { layer: 1, type: "box", size: [4.0, 0.08, 4.0], pos: [0, -0.04, 0], color: "#475569" },
      { layer: 1, type: "box", size: [2.8, 0.06, 2.8], pos: [-0.45, 0.03, -0.45], color: "#e2dcd0", pin: "trotoar" },
      { layer: 2, type: "box", size: [1.45, 1.35, 1.35], pos: [-0.95, 0.73, -0.95], color: "#d6c7b2", pin: "kedai" },
      { layer: 2, type: "box", size: [0.75, 0.52, 0.06], pos: [-0.95, 0.82, -0.26], color: "#fde047", glowNight: true, pin: "jendela" },
      { layer: 2, type: "box", size: [1.15, 0.48, 0.62], pos: [0.35, 0.30, -0.85], color: "#9c663b", pin: "lapak" },
      { layer: 3, type: "box", size: [1.62, 0.14, 1.52], pos: [-0.95, 1.48, -0.95], color: "#c2593b", rot: [0.06, 0, -0.06] },
      { layer: 3, type: "box", size: [1.32, 0.05, 0.88], pos: [0.35, 1.24, -0.82], color: "#facc15", rot: [0.16, 0, 0], pin: "tenda" },
      { layer: 3, type: "cyl", size: [0.03, 0.045, 1.65], pos: [1.25, 0.84, 0.85], color: "#1e293b" },
      { layer: 3, type: "sph", size: [0.12], pos: [1.25, 1.68, 0.85], color: "#fef08a", glowNight: true, pin: "lampu" },
      { layer: 4, type: "sph", size: [0.38], pos: [-0.35, 2.35, -0.25], color: "#64748b", pin: "awan" },
      { layer: 4, type: "sph", size: [0.1], pos: [-0.95, 1.28, -0.18], color: "#facc15", glowNight: true, pin: "lentera" }
    ],
    segments: [
      { shortBtn: "1. Pagi", phase: "pagi", timeLabel: "06:30 PAGI", headline: "1. Embun Pagi di Sudut Pasar", shortSpec: "Embun pagi · Kedai tenang", pct: 0.2, narration: "Mentari dan embun pagi menyapa trotoar sudut pasar yang tenang.", cam: { pos: [6.5, 5.2, 6.5], target: [0, 0.45, 0], zoom: 1.08 }, explodeAuto: 0, pins: [{ key: "trotoar", text: "TROTOAR PAGI", dx: 56, dy: -34, primary: true }, { key: "kedai", text: "KEDAI SUDUT", dx: -64, dy: -28, primary: false }] },
      { shortBtn: "2. Siang", phase: "siang", timeLabel: "12:30 SIANG", headline: "2. Terik Siang di Bawah Tenda", shortSpec: "Cahaya siang · Partikel debu hangat", pct: 0.2, narration: "Siang terik tenda kuning menaungi lapak buah di persimpangan.", cam: { pos: [6.0, 4.6, -5.8], target: [-0.2, 0.65, -0.5], zoom: 1.18 }, explodeAuto: 0, pins: [{ key: "tenda", text: "TENDA KUNING", dx: 60, dy: -36, primary: true }, { key: "lapak", text: "LAPAK BUAH", dx: -64, dy: -30, primary: false }] },
      { shortBtn: "3. Sore", phase: "sore", timeLabel: "17:30 SORE", headline: "3. Mendung & Hujan Rintik Sore", shortSpec: "Hujan 3D · Lentera mulai berpijar", pct: 0.2, narration: "Awan sore menurunkan hujan rintik dan lentera mulai berpijar hangat.", cam: { pos: [-6.2, 4.8, -5.6], target: [0.1, 0.85, -0.2], zoom: 1.15 }, explodeAuto: 0, pins: [{ key: "awan", text: "AWAN SORE", dx: 62, dy: -26, primary: true }, { key: "lentera", text: "LENTERA KEDAI", dx: -66, dy: -28, primary: false }] },
      { shortBtn: "4. Malam", phase: "malam_lampu", timeLabel: "21:00 MALAM", headline: "4. Malam Lampu & Cahaya Hangat", shortSpec: "Emissive glow · PointLight emas", pct: 0.2, narration: "Malam tiba dengan lampu jalan keemasan menjaga sudut kota tetap hangat.", cam: { pos: [-6.0, 5.0, 6.2], target: [0, 1.0, 0.1], zoom: 1.12 }, explodeAuto: 0, pins: [{ key: "lampu", text: "LAMPU JALAN", dx: 58, dy: -28, primary: true }, { key: "jendela", text: "JENDELA HANGAT", dx: -66, dy: -30, primary: false }] },
      { shortBtn: "5. Rekap", phase: "rekap", timeLabel: "23:00 REKAP", headline: "5. Rekap 4 Waktu & Bedah Lapisan", shortSpec: "Zoom-out penuh · 4 lapis struktur", pct: 0.2, narration: "Empat perubahan waktu menyatu dalam bedah lengkap sudut kota.", cam: { pos: [7.6, 6.6, 7.6], target: [0, 1.15, 0], zoom: 0.9 }, explodeAuto: 0.38, pins: [{ key: "lampu", text: "CAHAYA MALAM", dx: 60, dy: -28, primary: true }] }
    ]
  };
  const HAYALAN_PRESET = {
    id: "hayalan", mode: "hayalan", panelTitle: "Hayalan: Mercusuar Pulau Awan", kicker: "MODE HAYALAN · FIKSI IMAJINATIF", unitNote: "35s · Pulau Terapung 4 Waktu", frustumSize: 8.6, explodeStepY: [0, 0.35, 0.72, 1.18],
    budgets: [{ val: 28, title: "28 Detik", sub: "Cepat" }, { val: 35, title: "35 Detik", sub: "Standar" }, { val: 45, title: "45 Detik", sub: "Sinematik" }], defaultBudget: 35,
    objects: [
      { layer: 1, type: "cyl", size: [1.55, 0.35, 1.15], pos: [0, 0.1, 0], color: "#64748b", pin: "pulau" },
      { layer: 1, type: "cyl", size: [1.62, 1.52, 0.18], pos: [0, 0.76, 0], color: "#4d7c3f", pin: "padang" },
      { layer: 2, type: "box", size: [1.1, 0.78, 0.95], pos: [-0.45, 1.24, 0.25], color: "#d6c7b2", pin: "pondok" },
      { layer: 2, type: "box", size: [0.36, 0.3, 0.06], pos: [-0.45, 1.28, 0.74], color: "#fde047", glowNight: true, pin: "jendela_p" },
      { layer: 2, type: "box", size: [1.26, 0.16, 1.12], pos: [-0.45, 1.68, 0.25], color: "#c2593b", rot: [0.08, 0, -0.08] },
      { layer: 3, type: "cyl", size: [0.28, 0.42, 1.75], pos: [0.68, 1.72, -0.35], color: "#e2e8f0", pin: "menara" },
      { layer: 3, type: "sph", size: [0.24], pos: [0.68, 2.75, -0.35], color: "#fef08a", glowNight: true, pin: "suar" },
      { layer: 4, type: "sph", size: [0.22], pos: [-1.25, 2.25, -0.85], color: "#f8fafc", pin: "awan_h" },
      { layer: 4, type: "cyl", size: [0.06, 0.06, 0.55], pos: [0.1, 2.38, 0.95], color: "#38bdf8", glowNight: true, rot: [0.2, 0.4, 0.3], pin: "kristal" }
    ],
    segments: [
      { shortBtn: "1. Pagi", phase: "pagi", timeLabel: "06:30 PAGI", headline: "1. Pulau Awan Berselimut Embun", shortSpec: "Embun pagi · Hamparan lumut hijau", pct: 0.2, narration: "Di atas samudra kabut, pulau kecil ini terbangun dalam embun pagi.", cam: { pos: [6.8, 5.4, 6.8], target: [0, 1.15, 0], zoom: 1.02 }, explodeAuto: 0, pins: [{ key: "pulau", text: "BATU TERAPUNG", dx: 62, dy: -22, primary: true }, { key: "padang", text: "PADANG LUMUT", dx: -64, dy: -28, primary: false }] },
      { shortBtn: "2. Siang", phase: "siang", timeLabel: "12:30 SIANG", headline: "2. Pondok Kayu di Bawah Cahaya", shortSpec: "Orbit siang · Partikel cahaya hangat", pct: 0.2, narration: "Siang terang menyinari atap pondok tempat penjaga menyimpan peta langit.", cam: { pos: [-6.4, 5.1, 6.2], target: [-0.2, 1.35, 0.1], zoom: 1.14 }, explodeAuto: 0, pins: [{ key: "pondok", text: "PONDOK PENJAGA", dx: -62, dy: -32, primary: true }, { key: "jendela_p", text: "JENDELA KECIL", dx: 60, dy: -24, primary: false }] },
      { shortBtn: "3. Sore", phase: "sore", timeLabel: "17:30 SORE", headline: "3. Hujan Rintik di Atas Menara", shortSpec: "Hujan 3D · Menara siap menyala", pct: 0.2, narration: "Awan sore membawa hujan ringan tepat sebelum lampu menara dinyalakan.", cam: { pos: [6.2, 5.6, -5.8], target: [0.3, 1.85, -0.2], zoom: 1.1 }, explodeAuto: 0, pins: [{ key: "menara", text: "MENARA SUAR", dx: 62, dy: -26, primary: true }, { key: "awan_h", text: "AWAN PERINTIS", dx: -64, dy: -28, primary: false }] },
      { shortBtn: "4. Malam", phase: "malam_lampu", timeLabel: "21:00 MALAM", headline: "4. Mercusuar & Kristal Langit", shortSpec: "Glow malam · Panduan kapal udara", pct: 0.2, narration: "Malam datang dan kristal biru bersama suar emas menuntun pengembara.", cam: { pos: [-6.0, 5.2, -6.2], target: [0.1, 1.95, 0], zoom: 1.08 }, explodeAuto: 0, pins: [{ key: "suar", text: "SUAR EMAS", dx: 58, dy: -30, primary: true }, { key: "kristal", text: "KRISTAL ANGKASA", dx: -66, dy: -28, primary: false }] },
      { shortBtn: "5. Rekap", phase: "rekap", timeLabel: "23:00 REKAP", headline: "5. Rekap Dunia Pulau Awan", shortSpec: "Zoom-out & bedah 4 lapisan", pct: 0.2, narration: "Imajinasi pulau awan terurai rapi dalam empat lapisan cerita.", cam: { pos: [8.0, 7.0, 8.0], target: [0, 1.65, 0], zoom: 0.86 }, explodeAuto: 0.42, pins: [{ key: "suar", text: "TITIK SUAR", dx: 58, dy: -22, primary: true }] }
    ]
  };
  const WARUNG_PRESET = {
    id: "warung", mode: "budget", panelTitle: "Budget: Warung Sosis Bakar", kicker: "BUDGET / RAB · LT 7,5 M²", unitNote: "Lahan 2,5 × 3,0 m", frustumSize: 7.7, explodeStepY: [0, 0.72, 1.48, 2.25],
    budgets: [{ val: 15, title: "Rp 15 Jt", sub: "Gerobak" }, { val: 25, title: "Rp 25 Jt", sub: "Booth" }, { val: 45, title: "Rp 45 Jt", sub: "Kedai" }], defaultBudget: 25,
    objects: [
      { layer: 1, type: "box", size: [2.5, 0.08, 3.0], pos: [0, -0.04, 0], color: "#9e988e", pin: "paving" },
      { layer: 2, type: "box", size: [1.95, 0.84, 1.35], pos: [0, 0.46, -0.35], color: "#a86b3e", pin: "booth" },
      { layer: 3, type: "box", size: [0.92, 0.18, 0.44], pos: [0.18, 1.01, -0.68], color: "#d4d4d8", pin: "grill" },
      { layer: 4, type: "box", size: [1.68, 0.38, 0.07], pos: [0, 2.25, 0.51], color: "#facc15", glowNight: true, pin: "neon" },
      { layer: 4, type: "sph", size: [0.11], pos: [-0.85, 1.98, 0.45], color: "#fef08a", glowNight: true, pin: "lampu_b" }
    ],
    segments: [
      { shortBtn: "1. Tapak", phase: "pagi", headline: "1. Tapak & Lahan Usaha", shortSpec: "Paving blok 2,5×3m", pct: 0.16, narration: "Lahan bersih disiapkan pagi hari dengan paving dan drainase.", cam: { pos: [6.2, 4.9, 6.4], target: [0, 0.35, 0.1], zoom: 1.08 }, explodeAuto: 0, pins: [{ key: "paving", text: "PAVING BLOK", dx: 55, dy: -36, primary: true }] },
      { shortBtn: "2. Booth", phase: "siang", headline: "2. Booth & Etalase", shortSpec: "Rangka hollow & kayu", pct: 0.32, narration: "Booth kayu dan etalase kaca siap memajang menu utama.", cam: { pos: [5.4, 4.5, 6.2], target: [0.1, 0.85, 0.25], zoom: 1.24 }, explodeAuto: 0, pins: [{ key: "booth", text: "BOOTH KAYU", dx: 62, dy: -42, primary: true }] },
      { shortBtn: "3. Grill", phase: "sore", headline: "3. Mesin Panggang", shortSpec: "Grill infrared 4 tungku", pct: 0.26, narration: "Menjelang sore panggangan infrared memanggang sosis merata.", cam: { pos: [5.0, 4.6, 5.5], target: [-0.2, 1.15, -0.3], zoom: 1.32 }, explodeAuto: 0, pins: [{ key: "grill", text: "GRILL 4 TUNGKU", dx: 64, dy: -26, primary: true }] },
      { shortBtn: "4. Neon", phase: "malam_lampu", headline: "4. Kanopi & Neon Sign", shortSpec: "Glow malam menarik pembeli", pct: 0.14, narration: "Neon sign menyala terang menarik pembeli pada malam hari.", cam: { pos: [6.6, 5.4, 6.6], target: [0, 1.35, 0.1], zoom: 1.0 }, explodeAuto: 0, pins: [{ key: "neon", text: "NEON SIGN", dx: 54, dy: -36, primary: true }, { key: "lampu_b", text: "LAMPU BOOTH", dx: -64, dy: -24, primary: false }] },
      { shortBtn: "5. Rekap", phase: "rekap", headline: "5. Rekap Modal & Bedah", shortSpec: "Bedah 4 lapis struktur", pct: 0.12, narration: "Rekap lima pos modal usaha warung siap dijalankan.", cam: { pos: [7.2, 5.9, 7.2], target: [0, 1.45, 0.05], zoom: 0.88 }, explodeAuto: 0.52, pins: [{ key: "neon", text: "SIAP BUKA", dx: 62, dy: -10, primary: true }] }
    ]
  };
  const SCENARIOS = { pasar_hujan: PASAR_HUJAN_PRESET, hayalan: HAYALAN_PRESET, warung: WARUNG_PRESET };
  const st = { scen: "pasar_hujan", bud: 38, seg: 0, el: 0, dur: 6.5, play: true, theme: "hybrid", overshoot: true, sz: false, ink: 1, expM: null, expC: 0, grow: [1, 0, 0, 0], anim: false, atmo: "mist", glowT: 0, glowC: 0, goal: { pos: new THREE.Vector3(6.5, 5.2, 6.5), target: new THREE.Vector3(0, 0.45, 0), zoom: 1.08 }, skyC: new THREE.Color("#efe7d6"), skyT: new THREE.Color("#efe7d6"), sunPosT: new THREE.Vector3(9, 7.2, 8), sunColT: new THREE.Color("#ffe5b4"), sunIntT: 1.15, hSkyT: new THREE.Color("#fff8eb"), hGndT: new THREE.Color("#8d8275"), hIntT: 0.92 };
  const fmtJt = (v) => `Rp ${String(Math.round(v * 10) / 10).replace(".", ",")} Jt`;
  const gl = document.getElementById("glMount"), stageBox = document.getElementById("stageBox"), scene = new THREE.Scene(), camera = new THREE.OrthographicCamera(-2.2, 2.2, 3.8, -3.8, 0.1, 140);
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: "high-performance" }); renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; gl.appendChild(renderer.domElement);
  const controls = new OrbitControls(camera, renderer.domElement); controls.enableDamping = true; controls.dampingFactor = 0.08; controls.addEventListener("start", () => { st.anim = false; });
  const hemiLight = new THREE.HemisphereLight(0xfff8eb, 0x8d8275, 0.92); scene.add(hemiLight);
  const dirLight = new THREE.DirectionalLight(0xffe5b4, 1.15); dirLight.position.set(9, 7.2, 8); dirLight.castShadow = true; dirLight.shadow.mapSize.set(1024, 1024); dirLight.shadow.radius = 3; scene.add(dirLight);
  function updateFrustum() { const w = gl.clientWidth || 400, h = gl.clientHeight || 711, a = w / h, fs = SCENARIOS[st.scen]?.frustumSize || 8.4; renderer.setSize(w, h, false); camera.left = (-fs * a) / 2; camera.right = (fs * a) / 2; camera.top = fs / 2; camera.bottom = -fs / 2; camera.updateProjectionMatrix(); }
  window.addEventListener("resize", updateFrustum);
  function makeSoftDotTex() {
    const c = document.createElement("canvas"); c.width = 32; c.height = 32; const x = c.getContext("2d");
    const g = x.createRadialGradient(16, 16, 2, 16, 16, 16); g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(1, "rgba(255,255,255,0)");
    x.fillStyle = g; x.fillRect(0, 0, 32, 32); return new THREE.CanvasTexture(c);
  }
  const dotTex = makeSoftDotTex();
  function createPointCloud(count, spreadX, minY, maxY, color, size, opacity) {
    const geo = new THREE.BufferGeometry(), arr = new Float32Array(count * 3);
    for (let i = 0; i < count; i++) { arr[i * 3] = (Math.random() - 0.5) * spreadX; arr[i * 3 + 1] = minY + Math.random() * (maxY - minY); arr[i * 3 + 2] = (Math.random() - 0.5) * spreadX; }
    geo.setAttribute("position", new THREE.BufferAttribute(arr, 3));
    const pts = new THREE.Points(geo, new THREE.PointsMaterial({ map: dotTex, color, size, transparent: true, opacity, depthWrite: false })); pts.visible = false; scene.add(pts); return pts;
  }
  const mistPts = createPointCloud(64, 5.8, 0.15, 1.9, 0xf8fafc, 0.22, 0.42);
  const motePts = createPointCloud(50, 5.2, 0.4, 3.6, 0xfef08a, 0.11, 0.65);
  const nightPts = createPointCloud(36, 5.2, 0.4, 3.2, 0xfde047, 0.12, 0.8);
  const rainCount = 120, rainArr = new Float32Array(rainCount * 6);
  for (let i = 0; i < rainCount; i++) {
    const rx = (Math.random() - 0.5) * 5.8, ry = Math.random() * 4.8, rz = (Math.random() - 0.5) * 5.8, k = i * 6;
    rainArr[k] = rx; rainArr[k + 1] = ry; rainArr[k + 2] = rz; rainArr[k + 3] = rx + 0.06; rainArr[k + 4] = ry + 0.34; rainArr[k + 5] = rz;
  }
  const rainGeo = new THREE.BufferGeometry(); rainGeo.setAttribute("position", new THREE.BufferAttribute(rainArr, 3));
  const rainPts = new THREE.LineSegments(rainGeo, new THREE.LineBasicMaterial({ color: 0x7dd3fc, transparent: true, opacity: 0.72 })); rainPts.visible = false; scene.add(rainPts);
  function stepParticles(dt, nowSec) {
    const isInk = st.theme === "ink", isBp = st.theme === "blueprint";
    mistPts.visible = !isInk && !isBp && st.atmo === "mist";
    motePts.visible = !isInk && !isBp && st.atmo === "motes";
    nightPts.visible = !isInk && st.atmo === "night";
    rainPts.visible = !isInk && st.atmo === "rain";
    if (mistPts.visible) { const a = mistPts.geometry.attributes.position.array; for (let i = 0; i < 64; i++) { a[i * 3] += dt * 0.18; if (a[i * 3] > 2.9) a[i * 3] = -2.9; } mistPts.geometry.attributes.position.needsUpdate = true; }
    if (motePts.visible) { const a = motePts.geometry.attributes.position.array; for (let i = 0; i < 50; i++) { a[i * 3 + 1] += dt * 0.24; if (a[i * 3 + 1] > 3.6) a[i * 3 + 1] = 0.4; } motePts.geometry.attributes.position.needsUpdate = true; }
    if (nightPts.visible) { const a = nightPts.geometry.attributes.position.array; for (let i = 0; i < 36; i++) { a[i * 3 + 1] += Math.sin(nowSec * 1.4 + i) * dt * 0.18; } nightPts.geometry.attributes.position.needsUpdate = true; }
    if (rainPts.visible) { const a = rainPts.geometry.attributes.position.array; for (let i = 0; i < rainCount; i++) { const k = i * 6; a[k] -= dt * 0.85; a[k + 1] -= dt * 5.2; if (a[k + 1] < 0) { a[k] = (Math.random() - 0.5) * 5.8; a[k + 1] = 4.8; a[k + 2] = (Math.random() - 0.5) * 5.8; } a[k + 3] = a[k] + 0.06; a[k + 4] = a[k + 1] + 0.34; a[k + 5] = a[k + 2]; } rainPts.geometry.attributes.position.needsUpdate = true; }
  }
  const root = new THREE.Group(); scene.add(root); let layers = [], anchors = {}, meshes = [], glowLights = [];
  function addOvershootEdges(geometry, colorHex, overshoot, threshold) {
    const raw = new THREE.EdgesGeometry(geometry, threshold || 24), src = raw.attributes.position.array, out = new Float32Array(src.length);
    const a = new THREE.Vector3(), b = new THREE.Vector3(), d = new THREE.Vector3();
    for (let i = 0; i < src.length; i += 6) {
      a.set(src[i], src[i + 1], src[i + 2]); b.set(src[i + 3], src[i + 4], src[i + 5]); d.subVectors(b, a);
      const len = d.length(); if (len > 0.0001) { d.multiplyScalar(overshoot / len); a.sub(d); b.add(d); }
      out[i] = a.x; out[i + 1] = a.y; out[i + 2] = a.z; out[i + 3] = b.x; out[i + 4] = b.y; out[i + 5] = b.z;
    }
    raw.dispose(); const ext = new THREE.BufferGeometry(); ext.setAttribute("position", new THREE.BufferAttribute(out, 3));
    return new THREE.LineSegments(ext, new THREE.LineBasicMaterial({ color: colorHex, transparent: true, opacity: 0.78 }));
  }
  function disposeTree(grp) {
    const disposed = new Set();
    grp.traverse((o) => {
      if (o.geometry) o.geometry.dispose();
      if (o.material) { (Array.isArray(o.material) ? o.material : [o.material]).forEach((mt) => { if (mt && !disposed.has(mt)) { disposed.add(mt); mt.dispose(); } }); }
      if (o.userData && o.userData.sMat && !disposed.has(o.userData.sMat)) { disposed.add(o.userData.sMat); o.userData.sMat.dispose(); }
      if (o.userData && o.userData.iMat && !disposed.has(o.userData.iMat)) { disposed.add(o.userData.iMat); o.userData.iMat.dispose(); }
      if (o.userData && o.userData.bMat && !disposed.has(o.userData.bMat)) { disposed.add(o.userData.bMat); o.userData.bMat.dispose(); }
    });
  }
  function buildObjs(list) {
    while (root.children.length) { const ch = root.children[0]; disposeTree(ch); root.remove(ch); }
    layers = [new THREE.Group(), new THREE.Group(), new THREE.Group(), new THREE.Group()]; root.add(...layers); anchors = {}; meshes = []; glowLights = [];
    (list || []).forEach((o, i) => {
      const p = layers[Math.max(0, Math.min(3, (Number(o.layer) || 1) - 1))];
      const g = o.type === "cyl" ? new THREE.CylinderGeometry(...(o.size || [0.2, 0.2, 0.5]), 18) : o.type === "sph" ? new THREE.SphereGeometry(Array.isArray(o.size) ? o.size[0] : (o.size || 0.25), 16, 12) : new THREE.BoxGeometry(...(o.size || [1, 0.5, 1]));
      const po = { polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 };
      const sMat = new THREE.MeshStandardMaterial({ color: o.color || "#d95d39", roughness: 0.58, ...po }), iMat = new THREE.MeshBasicMaterial({ color: 0xf3eee4, ...po }), bMat = new THREE.MeshBasicMaterial({ color: o.glowNight ? 0xfacc15 : 0x0e223d, ...po });
      const m = new THREE.Mesh(g, sMat); m.position.set(...(o.pos || [0, 0.5, 0])); if (o.rot) m.rotation.set(...o.rot); m.castShadow = true; m.receiveShadow = true;
      const edge = new THREE.LineSegments(new THREE.EdgesGeometry(g, 24), new THREE.LineBasicMaterial({ color: 0x1d1b19, transparent: true, opacity: 0.72 }));
      const overEdge = addOvershootEdges(g, 0x1d1b19, 0.065, 24); m.add(edge, overEdge);
      m.userData = { sMat, iMat, bMat, edge, overEdge, glow: Boolean(o.glowNight), ord: 0.08 + (i / Math.max(1, list.length)) * 0.85 }; p.add(m); meshes.push(m);
      if (o.glowNight && glowLights.length < 2) { const pl = new THREE.PointLight(0xffcf6e, 0, 5.2, 1.4); pl.position.set(...(o.pos || [0, 1.2, 0])); p.add(pl); glowLights.push(pl); }
      if (o.pin) { const a = new THREE.Object3D(); a.position.set(...(o.pos || [0, 0.5, 0])); p.add(a); anchors[o.pin] = a; }
    });
  }
  function applyTheme(t) {
    st.theme = t; const isInk = t === "ink", isBp = t === "blueprint", isSh = t === "shaded";
    stageBox.classList.toggle("ink-mode", isInk); stageBox.classList.toggle("blueprint-mode", isBp);
    if (isInk || isBp) stageBox.style.background = "";
    document.getElementById("inkSliderBox").classList.toggle("hidden", !isInk);
    document.querySelectorAll(".theme-btn").forEach((b) => b.classList.toggle("act", b.dataset.theme === t));
    meshes.forEach((m) => {
      m.material = isInk ? m.userData.iMat : isBp ? m.userData.bMat : m.userData.sMat;
      m.visible = !isInk || st.ink >= m.userData.ord * 0.92;
      const showLine = !isSh && m.visible;
      m.userData.edge.visible = showLine && !st.overshoot;
      m.userData.overEdge.visible = showLine && st.overshoot;
      const hex = isBp ? (m.userData.glow ? 0xfef08a : 0x38bdf8) : 0x1d1b19;
      m.userData.edge.material.color.setHex(hex); m.userData.overEdge.material.color.setHex(hex);
    });
  }
  function resolvePinCollisions(items, maxY) {
    const sorted = items.slice().sort((a, b) => a.ly - b.ly);
    for (let pass = 0; pass < 3; pass++) {
      for (let i = 0; i < sorted.length; i++) {
        for (let j = i + 1; j < sorted.length; j++) {
          const a = sorted[i], b = sorted[j];
          if (Math.abs(a.lx - b.lx) < 104 && Math.abs(a.ly - b.ly) < 28) {
            const p = (28 - Math.abs(a.ly - b.ly)) * 0.55;
            a.ly = Math.max(116, a.ly - p); b.ly = Math.min(maxY, b.ly + p);
          }
        }
      }
    }
    return sorted;
  }
  function selectSeg(idx) {
    const sc = SCENARIOS[st.scen], sg = sc.segments[idx], pk = sg.phase || (idx === 4 ? "rekap" : idx === 3 ? "malam_lampu" : idx === 2 ? "sore" : idx === 1 ? "siang" : "pagi"), ph = LIGHT_PHASES[pk] || LIGHT_PHASES.pagi;
    st.seg = idx; st.el = 0; st.expM = null; st.atmo = ph.atmo; st.glowT = ph.glow;
    st.skyT.set(ph.sky); st.sunPosT.set(...ph.sunPos); st.sunColT.set(ph.sunCol); st.sunIntT = ph.sunInt; st.hSkyT.set(ph.hSky); st.hGndT.set(ph.hGnd); st.hIntT = ph.hInt;
    stageBox.classList.toggle("night-ui", pk === "malam_lampu" || pk === "rekap");
    document.getElementById("segProgressText").textContent = `Babak ${idx + 1} / ${sc.segments.length}`; document.getElementById("statusSegPill").textContent = `BABAK ${idx + 1}/${sc.segments.length}`;
    document.getElementById("atmHeadline").textContent = sg.headline; document.getElementById("atmSpecShort").textContent = sg.shortSpec;
    document.getElementById("statusBudgetPill").textContent = sc.mode === "budget" ? fmtJt(st.bud) : (sg.timeLabel || `BABAK ${idx + 1}`);
    document.getElementById("atmPctBadge").textContent = sc.mode === "budget" ? `${Math.round((sg.pct || 0.2) * 100)}% · ${fmtJt(st.bud * (sg.pct || 0.2))}` : (sg.timeLabel || `BABAK ${idx + 1}`);
    applyTheme(st.theme); const c = sg.cam || { pos: [7, 5.5, 7], target: [0, 1, 0], zoom: 1.0 }; st.goal.pos.set(...c.pos); st.goal.target.set(...c.target); st.goal.zoom = c.zoom; st.anim = true;
    document.querySelectorAll(".seg-btn").forEach((b, i) => b.classList.toggle("act", i === idx));
    document.getElementById("panelRabRows").innerHTML = sc.segments.map((s, i) => `<div class="row-between" style="padding:2px 4px;border-radius:4px;${i === idx ? "background:rgba(250,204,21,0.16);color:#facc15;font-weight:700;" : ""}"><span>${s.headline}</span><span class="mono">${sc.mode === "budget" ? fmtJt(st.bud * (s.pct || 0.2)) : (s.timeLabel || "")}</span></div>`).join("");
  }
  function switchScen(k, custom = null) {
    st.scen = k; const sc = SCENARIOS[k]; st.bud = sc.defaultBudget; st.dur = sc.mode === "budget" ? 5.5 : Math.max(4.5, sc.defaultBudget / sc.segments.length); st.grow = [1, 0, 0, 0]; updateFrustum();
    document.querySelectorAll(".scen-btn").forEach((x) => x.classList.toggle("act", x.dataset.scen === k));
    document.getElementById("btnToggleCustom").classList.toggle("act", k === "custom");
    document.getElementById("panelScenarioTitle").textContent = sc.panelTitle; document.getElementById("atmKicker").textContent = sc.kicker; document.getElementById("panelPerUnitNote").textContent = sc.unitNote; document.getElementById("panelTotalBudget").textContent = sc.mode === "budget" ? fmtJt(st.bud) : `${st.bud} Detik`;
    document.getElementById("panelBreakdownTitle").textContent = sc.mode === "budget" ? "Rincian 5 Pos Anggaran" : "Rincian 5 Babak"; document.getElementById("chkHeaderTitle").textContent = sc.mode === "budget" ? "REKAP 5 POS RAB" : "REKAP 5 BABAK ALUR";
    document.getElementById("budgetGroup").innerHTML = sc.budgets.map((b) => `<button data-b="${b.val}" class="bud-btn btn ${b.val === st.bud ? "act" : ""}">${b.title}</button>`).join("");
    document.querySelectorAll(".bud-btn").forEach((b) => b.addEventListener("click", () => { st.bud = Number(b.dataset.b); if (sc.mode !== "budget") st.dur = Math.max(4.5, st.bud / sc.segments.length); document.getElementById("panelTotalBudget").textContent = sc.mode === "budget" ? fmtJt(st.bud) : `${st.bud} Detik`; document.querySelectorAll(".bud-btn").forEach((x) => x.classList.toggle("act", Number(x.dataset.b) === st.bud)); selectSeg(st.seg); }));
    document.getElementById("segBtnGroup").innerHTML = sc.segments.map((s, i) => `<button class="seg-btn btn ${i === 0 ? "act" : ""}">${s.shortBtn}</button>`).join("");
    document.querySelectorAll(".seg-btn").forEach((b, i) => b.addEventListener("click", () => selectSeg(i)));
    buildObjs(custom ? custom.objects : sc.objects); selectSeg(0);
  }
  document.querySelectorAll(".scen-btn").forEach((b) => b.addEventListener("click", () => switchScen(b.dataset.scen)));
  document.getElementById("btnToggleCustom").addEventListener("click", () => document.getElementById("customBuilderBox").classList.toggle("hidden"));
  document.getElementById("btnLoadSampleStory").addEventListener("click", () => { document.getElementById("customJsonInput").value = JSON.stringify(PASAR_HUJAN_PRESET, null, 2); });
  document.getElementById("btnLoadSampleHayalan").addEventListener("click", () => { document.getElementById("customJsonInput").value = JSON.stringify(HAYALAN_PRESET, null, 2); });
  document.getElementById("btnLoadSampleBudget").addEventListener("click", () => { document.getElementById("customJsonInput").value = JSON.stringify(WARUNG_PRESET, null, 2); });
  document.getElementById("btnApplyCustom").addEventListener("click", () => {
    const msg = document.getElementById("customStatusMsg");
    try {
      const p = JSON.parse(document.getElementById("customJsonInput").value);
      if (!p || !Array.isArray(p.objects) || !p.objects.length || !Array.isArray(p.segments) || !p.segments.length) throw new Error("JSON wajib punya objects[] & segments[].");
      SCENARIOS.custom = { id: "custom", mode: p.mode || "story", panelTitle: p.panelTitle || "Skenario Kustom", kicker: p.kicker || "JSON KUSTOM", unitNote: p.unitNote || "Dinamis", frustumSize: p.frustumSize || 8.4, explodeStepY: p.explodeStepY || [0, 0.35, 0.72, 1.15], budgets: p.budgets || [{ val: 30, title: "30s", sub: "Cepat" }], defaultBudget: p.defaultBudget || 30, objects: p.objects, segments: p.segments };
      switchScen("custom", p); msg.textContent = `Aktif: ${p.objects.length} objek, ${p.segments.length} babak.`;
    } catch (e) { msg.textContent = `Error: ${e.message}`; }
  });
  document.querySelectorAll(".theme-btn").forEach((b) => b.addEventListener("click", () => applyTheme(b.dataset.theme)));
  document.getElementById("btnOvershoot").addEventListener("click", (e) => { st.overshoot = !st.overshoot; e.target.classList.toggle("act", st.overshoot); e.target.textContent = `Overshoot: ${st.overshoot ? "On" : "Off"}`; applyTheme(st.theme); });
  document.getElementById("btnSafeZone").addEventListener("click", (e) => { st.sz = !st.sz; e.target.classList.toggle("act", st.sz); e.target.textContent = `Safe-Zone: ${st.sz ? "On" : "Off"}`; document.getElementById("safeZoneOverlay").classList.toggle("visible", st.sz); });
  document.getElementById("inkDrawSlider").addEventListener("input", (e) => { st.ink = Number(e.target.value) / 100; document.getElementById("inkDrawVal").textContent = `${e.target.value}%`; applyTheme("ink"); });
  document.getElementById("explodeSlider").addEventListener("input", (e) => { st.expM = Number(e.target.value) / 100; document.getElementById("explodeVal").textContent = `${e.target.value}%`; });
  document.getElementById("btnAutoExplode").addEventListener("click", () => { st.expM = null; });
  document.getElementById("btnPlayPause").addEventListener("click", (e) => { st.play = !st.play; e.target.textContent = st.play ? "⏸ Pause Alur" : "▶ Play Alur"; });
  document.getElementById("btnResetCam").addEventListener("click", () => selectSeg(st.seg));
  document.getElementById("btnResetFlow").addEventListener("click", () => selectSeg(0));
  const pv = new THREE.Vector3(); let last = performance.now();
  const elSubBand = document.getElementById("subtitleBand"), elChecklist = document.getElementById("checklistCard"), elChkTotal = document.getElementById("chkTotalBadge"), elChkRows = document.getElementById("checklistRows"), elPinSvg = document.getElementById("pinSvg"), elPinHtml = document.getElementById("pinHtmlLayer");
  let lastSub = "", lastChkTotal = "", lastChkRows = "", lastPinSvg = "", lastPinHtml = "", lastRecap = false;
  function loop(now) {
    const dt = Math.min(0.05, (now - last) / 1000); last = now; const sc = SCENARIOS[st.scen], sg = sc.segments[st.seg];
    if (st.play) { st.el += dt; if (st.el >= st.dur) selectSeg((st.seg + 1) % sc.segments.length); }
    const p01 = Math.min(1, st.el / st.dur), narr = String(sg.narration || "").trim(), wds = narr ? narr.split(/\s+/) : [], aw = wds.length ? Math.min(wds.length - 1, Math.floor(p01 * wds.length)) : -1, s0 = aw >= 0 ? Math.floor(aw / 4) * 4 : 0;
    const subHtml = wds.length ? `<div class="sub-line">${wds.slice(s0, s0 + 4).map((w, i) => `<span class="sub-pill ${s0 + i === aw ? "active" : ""}">${w}</span>`).join("")}</div>` : "";
    if (subHtml !== lastSub) { elSubBand.innerHTML = subHtml; lastSub = subHtml; }
    const isRecap = st.seg === sc.segments.length - 1;
    if (isRecap !== lastRecap) { elChecklist.classList.toggle("visible", isRecap); lastRecap = isRecap; }
    if (isRecap) {
      const ar = Math.min(sc.segments.length - 1, Math.floor(p01 * sc.segments.length));
      const totTxt = sc.mode === "budget" ? `TOTAL ${fmtJt(st.bud)}` : `TOTAL ${st.bud} DETIK`;
      if (totTxt !== lastChkTotal) { elChkTotal.textContent = totTxt; lastChkTotal = totTxt; }
      const chkHtml = sc.segments.map((s, i) => `<div class="chk-row ${i === ar ? "active" : ""}"><span><span class="chk-num">${i + 1}</span>${String(s.headline || "").replace(/^\d+\.\s*/, "")}</span><span class="mono">${sc.mode === "budget" ? fmtJt(st.bud * (s.pct || 0.2)) : (s.timeLabel || "")}</span></div>`).join("");
      if (chkHtml !== lastChkRows) { elChkRows.innerHTML = chkHtml; lastChkRows = chkHtml; }
    }
    const k = 1 - Math.exp(-dt * 4.5); st.skyC.lerp(st.skyT, k); dirLight.position.lerp(st.sunPosT, k); dirLight.color.lerp(st.sunColT, k); dirLight.intensity += (st.sunIntT - dirLight.intensity) * k; hemiLight.color.lerp(st.hSkyT, k); hemiLight.groundColor.lerp(st.hGndT, k); hemiLight.intensity += (st.hIntT - hemiLight.intensity) * k;
    if (st.theme === "hybrid" || st.theme === "shaded") stageBox.style.background = "#" + st.skyC.getHexString();
    st.glowC += (st.glowT - st.glowC) * k; meshes.forEach((m) => { if (m.userData.glow) { m.userData.sMat.emissive.setHex(0xffc94d); m.userData.sMat.emissiveIntensity = st.glowC * 1.15; } }); glowLights.forEach((pl) => { pl.intensity = (st.theme === "hybrid" || st.theme === "shaded") ? st.glowC * 2.1 : 0; });
    stepParticles(dt, now * 0.001); if (st.anim) { camera.position.lerp(st.goal.pos, k); controls.target.lerp(st.goal.target, k); camera.zoom += (st.goal.zoom - camera.zoom) * k; camera.updateProjectionMatrix(); } controls.update();
    layers.forEach((g, i) => { st.grow[i] += ((i <= st.seg ? 1 : 0.001) - st.grow[i]) * (1 - Math.exp(-dt * 6.8)); g.visible = st.grow[i] > 0.02; g.scale.y = Math.max(0.001, st.grow[i]); });
    const te = st.expM !== null ? st.expM : (sg.explodeAuto || 0); st.expC += (te - st.expC) * k; layers.forEach((g, i) => { g.position.y = st.expC * ((sc.explodeStepY || [0, 0.5, 1, 1.5])[i] || 0); });
    const rawPins = []; (sg.pins || []).forEach((p) => { const an = anchors[p.key]; if (!an) return; an.getWorldPosition(pv); pv.project(camera); const ax = Math.max(24, Math.min(376, (pv.x * 0.5 + 0.5) * 400)), ay = Math.max(112, Math.min(isRecap ? 465 : 590, (-pv.y * 0.5 + 0.5) * 711)), lx = Math.max(58, Math.min(342, ax + (p.dx || 55))), ly = Math.max(116, Math.min(isRecap ? 465 : 585, ay + (p.dy || -34))); rawPins.push({ ax, ay, lx, ly, text: p.text, primary: p.primary }); });
    const col = st.theme === "blueprint" ? "#38bdf8" : "#1d1b19"; let sm = "", hm = ""; resolvePinCollisions(rawPins, isRecap ? 465 : 585).forEach((q) => { sm += `<circle cx="${q.ax.toFixed(1)}" cy="${q.ay.toFixed(1)}" r="3.2" fill="${col}" /><polyline fill="none" stroke="${col}" stroke-width="1.8" points="${q.ax.toFixed(1)},${q.ay.toFixed(1)} ${((q.ax + q.lx) * 0.5).toFixed(1)},${q.ly.toFixed(1)} ${q.lx.toFixed(1)},${q.ly.toFixed(1)}" />`; hm += `<div class="comp-pin ${q.primary ? "" : "secondary"}" style="left:${((q.lx / 400) * 100).toFixed(1)}%;top:${((q.ly / 711) * 100).toFixed(1)}%;">${q.text}</div>`; });
    if (sm !== lastPinSvg) { elPinSvg.innerHTML = sm; lastPinSvg = sm; }
    if (hm !== lastPinHtml) { elPinHtml.innerHTML = hm; lastPinHtml = hm; }
    renderer.render(scene, camera); requestAnimationFrame(loop);
  }
  switchScen("pasar_hujan"); st.skyC.copy(st.skyT); requestAnimationFrame(loop);
</script>
</body>
</html>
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

## 02jadikancerita-3d/master-base/index.html

```
<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
  <title>02jadikancerita-3d — Prototipe 9 Aspek (Hybrid Ink + Shaded 3D)</title>
  <script type="importmap">
    { "imports": {
      "three": "https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js",
      "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"
    } }
  </script>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; -webkit-tap-highlight-color: transparent; }
    body { background: #141210; color: #f3eee4; font-family: system-ui, -apple-system, sans-serif; min-height: 100dvh; display: flex; justify-content: center; padding: 10px; }
    .mono { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }
    .hidden { display: none !important; }
    .studio-shell { width: 100%; max-width: 900px; display: grid; grid-template-columns: 1fr; gap: 12px; align-items: start; }
    @media (min-width: 820px) { .studio-shell { grid-template-columns: 400px 1fr; } }
    .stage-9-16 { position: relative; width: 100%; max-width: 400px; margin: 0 auto; aspect-ratio: 9/16; border-radius: 22px; overflow: hidden; border: 2px solid #35302a; background: #efe7d6; touch-action: none; transition: border-color 0.35s ease; }
    .stage-9-16.ink-mode { background: #f3eee4 !important; border-color: #1d1b19; }
    .stage-9-16.blueprint-mode { background: radial-gradient(circle at 50% 35%, #132c4e 0%, #091526 100%) !important; border-color: #38bdf8; }
    #glMount, #glMount canvas, #pinSvg, #pinHtmlLayer { position: absolute; inset: 0; width: 100% !important; height: 100% !important; display: block; }
    #pinSvg, #pinHtmlLayer { pointer-events: none; z-index: 6; }
    .atm-header { position: absolute; top: 14px; left: 14px; width: 64%; z-index: 10; pointer-events: none; }
    .atm-kicker { font: 800 9.5px ui-monospace, monospace; letter-spacing: 0.04em; color: #b84422; text-transform: uppercase; }
    .atm-headline { font: 900 16.5px/1.15 system-ui, sans-serif; color: #181614; margin-top: 2px; text-shadow: 0 1px 0 rgba(255,255,255,0.45); }
    .atm-subspec { display: inline-flex; align-items: center; gap: 5px; margin-top: 5px; padding: 2px 7px; border-radius: 6px; font-size: 9.5px; font-weight: 700; background: rgba(255,252,247,0.92); color: #1d1b19; border: 1.5px solid #1d1b19; }
    .night-ui .atm-kicker { color: #facc15; } .night-ui .atm-headline { color: #f8fafc; text-shadow: 0 1px 4px rgba(0,0,0,0.65); }
    .ink-mode.night-ui .atm-kicker { color: #b84422; } .ink-mode.night-ui .atm-headline { color: #181614; text-shadow: 0 1px 0 rgba(255,255,255,0.45); }
    .blueprint-mode .atm-kicker { color: #38bdf8; } .blueprint-mode .atm-headline { color: #f0f9ff; text-shadow: none; }
    .blueprint-mode .atm-subspec { background: rgba(11,25,44,0.92); color: #e0f2fe; border-color: #38bdf8; }
    .atm-status-wrap { position: absolute; top: 14px; right: 12px; z-index: 10; display: flex; flex-direction: column; align-items: flex-end; gap: 4px; pointer-events: none; }
    .atm-pill-dark { background: #181614; color: #facc15; padding: 3px 8px; border-radius: 999px; font: 800 9.5px ui-monospace, monospace; }
    .atm-pill-light { background: rgba(255,252,247,0.92); color: #1d1b19; border: 1.5px solid #1d1b19; padding: 2px 8px; border-radius: 999px; font: 800 9px ui-monospace, monospace; }
    .blueprint-mode .atm-pill-light { background: rgba(11,25,44,0.9); color: #fef08a; border-color: #38bdf8; }
    .comp-pin { position: absolute; transform: translate(-50%, -50%); background: rgba(255,252,247,0.96); color: #1d1b19; border: 1.5px solid #1d1b19; padding: 2px 6px; border-radius: 6px; font: 800 8.5px ui-monospace, monospace; white-space: nowrap; box-shadow: 2px 2px 0 rgba(29,27,25,0.85); }
    .comp-pin.secondary { opacity: 0.88; font-size: 8px; }
    .blueprint-mode .comp-pin { background: rgba(9,21,38,0.94); color: #e0f2fe; border-color: #38bdf8; box-shadow: 2px 2px 0 rgba(56,189,248,0.55); }
    .checklist-card { position: absolute; left: 12px; right: 12px; bottom: 58px; z-index: 11; background: rgba(255,252,247,0.95); color: #1d1b19; border: 1.5px solid #1d1b19; border-radius: 12px; padding: 8px 10px; font-size: 10px; display: none; box-shadow: 3px 3px 0 rgba(29,27,25,0.85); }
    .checklist-card.visible { display: block; }
    .blueprint-mode .checklist-card { background: rgba(9,21,38,0.93); color: #e0f2fe; border-color: #38bdf8; box-shadow: 3px 3px 0 rgba(56,189,248,0.5); }
    .chk-row { display: flex; justify-content: space-between; align-items: center; gap: 6px; padding: 2px 5px; border-radius: 5px; }
    .chk-row.active { background: #facc15; color: #1d1b19; font-weight: 800; }
    .chk-num { display: inline-flex; width: 14px; height: 14px; align-items: center; justify-content: center; border-radius: 99px; background: #1d1b19; color: #facc15; font: 800 8.5px monospace; margin-right: 3px; }
    .safe-zone-overlay { position: absolute; inset: 0; z-index: 14; pointer-events: none; display: none; border: 2px dashed #38bdf8; }
    .safe-zone-overlay.visible { display: block; }
    .sz-top { height: 11%; border-bottom: 1.5px dashed #38bdf8; background: rgba(56,189,248,0.08); }
    .sz-mid { position: absolute; top: 66%; left: 0; right: 0; border-top: 1.5px dashed #ef4444; }
    .sz-right { position: absolute; top: 28%; bottom: 18%; right: 0; width: 14%; border-left: 1.5px dashed #f97316; background: rgba(249,115,22,0.08); }
    .sz-sub { position: absolute; left: 8px; right: 8px; bottom: 8px; height: 44px; border: 1.5px dashed #facc15; border-radius: 8px; background: rgba(250,204,21,0.08); }
    .sz-tag { display: inline-block; font: 800 8px ui-monospace, monospace; background: #091526; color: #38bdf8; padding: 1px 4px; border-radius: 4px; }
    .subtitle-band { position: absolute; left: 8px; right: 8px; bottom: 12px; z-index: 12; display: flex; justify-content: center; pointer-events: none; }
    .sub-line { display: inline-flex; flex-wrap: nowrap; align-items: center; gap: 3px; background: rgba(20,18,16,0.93); padding: 5px 7px; border-radius: 10px; max-width: 100%; overflow: hidden; }
    .sub-pill { color: #f7f3eb; font: 800 11.5px/1.15 system-ui, sans-serif; padding: 2px 5px; border-radius: 5px; white-space: nowrap; }
    .sub-pill.active { background: #facc15; color: #1d1b19; }
    .control-panel { background: #1c1917; border: 1.5px solid #35302a; border-radius: 18px; padding: 12px; display: flex; flex-direction: column; gap: 9px; }
    .row-between { display: flex; align-items: center; justify-content: space-between; gap: 6px; }
    .grid-4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 5px; }
    .grid-5 { display: grid; grid-template-columns: repeat(5, 1fr); gap: 4px; }
    .grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 5px; }
    .grid-2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: 6px; }
    .btn { padding: 6px 7px; border-radius: 9px; border: 1px solid #3d3731; background: #292521; color: #e6dfd5; font-size: 10px; font-weight: 700; cursor: pointer; }
    .btn.act { background: #facc15; color: #1d1b19; border-color: #facc15; font-weight: 800; }
    .btn-accent { background: #d95d39; color: #fff; border-color: #d95d39; font-weight: 800; }
    .box-dark { background: #141210; border: 1px solid #2e2a26; border-radius: 11px; padding: 7px 9px; font-size: 10px; }
    textarea { width: 100%; background: #1f1c19; color: #f3eee4; border: 1px solid #35302a; border-radius: 8px; padding: 6px; font-size: 9.5px; margin: 5px 0; }
    input[type="range"] { accent-color: #d95d39; }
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
      <div class="row-between" style="margin-bottom:4px;border-bottom:1px solid rgba(128,128,128,0.25);padding-bottom:3px;"><span class="mono" id="chkHeaderTitle" style="font-weight:800;font-size:9px;">REKAP 5 BABAK</span><span class="mono" id="chkTotalBadge" style="background:#1d1b19;color:#facc15;padding:1px 6px;border-radius:4px;font-weight:800;">38 DETIK</span></div>
      <div id="checklistRows"></div>
    </aside>
    <div class="safe-zone-overlay" id="safeZoneOverlay"><div class="sz-top"><span class="sz-tag">HEADER &lt;11%</span></div><div class="sz-right"></div><div class="sz-mid"><span class="sz-tag" style="float:right;color:#fca5a5;">LANTAI 66%</span></div><div class="sz-sub"><span class="sz-tag" style="color:#facc15;">SUBTITLE 1 BARIS</span></div></div>
    <div class="subtitle-band" id="subtitleBand"></div>
  </section>
  <aside class="control-panel">
    <div class="row-between"><div><div class="mono" style="font-size:9px;color:#facc15;font-weight:800;">02jadikancerita-3d · Prototipe 9 Aspek</div><div style="font-size:12.5px;font-weight:800;" id="panelScenarioTitle">Cerita Mikro: Sudut Pasar</div></div><button id="btnResetCam" class="btn">Reset Cam</button></div>
    <div class="grid-4" id="scenarioSwitchGroup">
      <button data-scen="pasar_hujan" class="scen-btn btn act">1. Cerita</button>
      <button data-scen="hayalan" class="scen-btn btn">2. Hayalan</button>
      <button data-scen="warung" class="scen-btn btn">3. Budget</button>
      <button id="btnToggleCustom" class="btn" style="color:#facc15;">+ JSON</button>
    </div>
    <div id="customBuilderBox" class="box-dark hidden">
      <div class="row-between"><span class="mono" style="color:#facc15;font-weight:800;">JSON Dinamis</span><div style="display:flex;gap:4px;"><button id="btnLoadSampleStory" class="btn">Cerita</button><button id="btnLoadSampleHayalan" class="btn">Hayalan</button><button id="btnLoadSampleBudget" class="btn">RAB</button></div></div>
      <textarea id="customJsonInput" rows="4" class="mono" placeholder="Tempel JSON skenario..."></textarea>
      <div class="row-between"><span id="customStatusMsg" style="font-size:9.5px;color:#b8afa3;">Story, Hayalan, Budget &amp; Kustom.</span><button id="btnApplyCustom" class="btn act">Render</button></div>
    </div>
    <div><div class="row-between" style="margin-bottom:3px;"><span style="font-size:9.5px;color:#b8afa3;">Durasi / Skala</span><span class="mono" style="font-size:9.5px;color:#facc15;" id="panelPerUnitNote">5 Babak</span></div><div class="grid-3" id="budgetGroup"></div></div>
    <div><div class="row-between" style="margin-bottom:3px;"><span style="font-size:9.5px;color:#b8afa3;">5 Babak &amp; Orbit Kamera</span><span class="mono" style="font-size:9.5px;color:#facc15;" id="segProgressText">Babak 1 / 5</span></div><div class="grid-5" id="segBtnGroup"></div></div>
    <div class="box-dark"><div class="row-between" style="border-bottom:1px solid rgba(255,255,255,0.1);padding-bottom:3px;margin-bottom:3px;"><span id="panelBreakdownTitle" style="font-weight:700;">Rincian 5 Babak</span><span class="mono" style="color:#facc15;font-weight:800;" id="panelTotalBudget">38 Detik</span></div><div id="panelRabRows"></div></div>
    <div class="grid-4"><button id="btnModeHybrid" data-theme="hybrid" class="theme-btn btn act">Hybrid</button><button id="btnModeShaded" data-theme="shaded" class="theme-btn btn">Shaded</button><button id="btnModeInk" data-theme="ink" class="theme-btn btn">Ink</button><button id="btnModeBlueprint" data-theme="blueprint" class="theme-btn btn">Blueprint</button></div>
    <div class="grid-2"><button id="btnOvershoot" class="btn act">Overshoot: On</button><button id="btnSafeZone" class="btn">Safe-Zone: Off</button></div>
    <div id="inkSliderBox" class="box-dark hidden row-between"><label for="inkDrawSlider">Ink Draw</label><input id="inkDrawSlider" type="range" min="0" max="100" value="100" style="flex:1;" /><span id="inkDrawVal" class="mono" style="color:#facc15;">100%</span></div>
    <div class="box-dark row-between"><label for="explodeSlider">Bedah Lapisan</label><input id="explodeSlider" type="range" min="0" max="100" value="0" style="flex:1;" /><span id="explodeVal" class="mono" style="color:#facc15;">0%</span><button id="btnAutoExplode" class="btn">Auto</button></div>
    <div class="grid-2"><button id="btnPlayPause" class="btn btn-accent">⏸ Pause Alur</button><button id="btnResetFlow" class="btn">↺ Ulang Babak 1</button></div>
  </aside>
</main>
<script type="module">
  import * as THREE from "three";
  import { OrbitControls } from "three/addons/controls/OrbitControls.js";

  const LIGHT_PHASES = {
    pagi: { sky: "#efe7d6", sunPos: [9, 7.2, 8], sunCol: "#ffe5b4", sunInt: 1.15, hSky: "#fff8eb", hGnd: "#8d8275", hInt: 0.92, glow: 0.0, atmo: "mist" },
    siang: { sky: "#dde7f0", sunPos: [3, 16, 4], sunCol: "#ffffff", sunInt: 1.45, hSky: "#f0f9ff", hGnd: "#788591", hInt: 0.98, glow: 0.0, atmo: "motes" },
    sore: { sky: "#c9b5a0", sunPos: [-9, 6.2, -5], sunCol: "#ffb06b", sunInt: 0.85, hSky: "#fed7aa", hGnd: "#475569", hInt: 0.72, glow: 0.85, atmo: "rain" },
    malam_lampu: { sky: "#0b192c", sunPos: [-6, 12, 7], sunCol: "#60a5fa", sunInt: 0.36, hSky: "#1e3a5f", hGnd: "#0f172a", hInt: 0.45, glow: 1.65, atmo: "night" },
    rekap: { sky: "#091526", sunPos: [7.5, 11.5, 7.5], sunCol: "#7dd3fc", sunInt: 0.48, hSky: "#1e3a5f", hGnd: "#0b1320", hInt: 0.55, glow: 1.35, atmo: "night" }
  };

  const PASAR_HUJAN_PRESET = {
    id: "pasar_hujan", mode: "story", panelTitle: "Cerita Mikro: Sudut Pasar 4 Waktu", kicker: "CERITA MIKRO · TRANSISI 4 WAKTU", unitNote: "38s · Hybrid Ink + Shaded 3D", frustumSize: 8.4, explodeStepY: [0, 0.28, 0.62, 1.05],
    budgets: [{ val: 30, title: "30 Detik", sub: "Cepat" }, { val: 38, title: "38 Detik", sub: "Standar" }, { val: 45, title: "45 Detik", sub: "Lambat" }], defaultBudget: 38,
    objects: [
      { layer: 1, type: "box", size: [4.0, 0.08, 4.0], pos: [0, -0.04, 0], color: "#475569" },
      { layer: 1, type: "box", size: [2.8, 0.06, 2.8], pos: [-0.45, 0.03, -0.45], color: "#e2dcd0", pin: "trotoar" },
      { layer: 2, type: "box", size: [1.45, 1.35, 1.35], pos: [-0.95, 0.73, -0.95], color: "#d6c7b2", pin: "kedai" },
      { layer: 2, type: "box", size: [0.75, 0.52, 0.06], pos: [-0.95, 0.82, -0.26], color: "#fde047", glowNight: true, pin: "jendela" },
      { layer: 2, type: "box", size: [1.15, 0.48, 0.62], pos: [0.35, 0.30, -0.85], color: "#9c663b", pin: "lapak" },
      { layer: 3, type: "box", size: [1.62, 0.14, 1.52], pos: [-0.95, 1.48, -0.95], color: "#c2593b", rot: [0.06, 0, -0.06] },
      { layer: 3, type: "box", size: [1.32, 0.05, 0.88], pos: [0.35, 1.24, -0.82], color: "#facc15", rot: [0.16, 0, 0], pin: "tenda" },
      { layer: 3, type: "cyl", size: [0.03, 0.045, 1.65], pos: [1.25, 0.84, 0.85], color: "#1e293b" },
      { layer: 3, type: "sph", size: [0.12], pos: [1.25, 1.68, 0.85], color: "#fef08a", glowNight: true, pin: "lampu" },
      { layer: 4, type: "sph", size: [0.38], pos: [-0.35, 2.35, -0.25], color: "#64748b", pin: "awan" },
      { layer: 4, type: "sph", size: [0.1], pos: [-0.95, 1.28, -0.18], color: "#facc15", glowNight: true, pin: "lentera" }
    ],
    segments: [
      { shortBtn: "1. Pagi", phase: "pagi", timeLabel: "06:30 PAGI", headline: "1. Embun Pagi di Sudut Pasar", shortSpec: "Embun pagi · Kedai tenang", pct: 0.2, narration: "Mentari dan embun pagi menyapa trotoar sudut pasar yang tenang.", cam: { pos: [6.5, 5.2, 6.5], target: [0, 0.45, 0], zoom: 1.08 }, explodeAuto: 0, pins: [{ key: "trotoar", text: "TROTOAR PAGI", dx: 56, dy: -34, primary: true }, { key: "kedai", text: "KEDAI SUDUT", dx: -64, dy: -28, primary: false }] },
      { shortBtn: "2. Siang", phase: "siang", timeLabel: "12:30 SIANG", headline: "2. Terik Siang di Bawah Tenda", shortSpec: "Cahaya siang · Partikel debu hangat", pct: 0.2, narration: "Siang terik tenda kuning menaungi lapak buah di persimpangan.", cam: { pos: [6.0, 4.6, -5.8], target: [-0.2, 0.65, -0.5], zoom: 1.18 }, explodeAuto: 0, pins: [{ key: "tenda", text: "TENDA KUNING", dx: 60, dy: -36, primary: true }, { key: "lapak", text: "LAPAK BUAH", dx: -64, dy: -30, primary: false }] },
      { shortBtn: "3. Sore", phase: "sore", timeLabel: "17:30 SORE", headline: "3. Mendung & Hujan Rintik Sore", shortSpec: "Hujan 3D · Lentera mulai berpijar", pct: 0.2, narration: "Awan sore menurunkan hujan rintik dan lentera mulai berpijar hangat.", cam: { pos: [-6.2, 4.8, -5.6], target: [0.1, 0.85, -0.2], zoom: 1.15 }, explodeAuto: 0, pins: [{ key: "awan", text: "AWAN SORE", dx: 62, dy: -26, primary: true }, { key: "lentera", text: "LENTERA KEDAI", dx: -66, dy: -28, primary: false }] },
      { shortBtn: "4. Malam", phase: "malam_lampu", timeLabel: "21:00 MALAM", headline: "4. Malam Lampu & Cahaya Hangat", shortSpec: "Emissive glow · PointLight emas", pct: 0.2, narration: "Malam tiba dengan lampu jalan keemasan menjaga sudut kota tetap hangat.", cam: { pos: [-6.0, 5.0, 6.2], target: [0, 1.0, 0.1], zoom: 1.12 }, explodeAuto: 0, pins: [{ key: "lampu", text: "LAMPU JALAN", dx: 58, dy: -28, primary: true }, { key: "jendela", text: "JENDELA HANGAT", dx: -66, dy: -30, primary: false }] },
      { shortBtn: "5. Rekap", phase: "rekap", timeLabel: "23:00 REKAP", headline: "5. Rekap 4 Waktu & Bedah Lapisan", shortSpec: "Zoom-out penuh · 4 lapis struktur", pct: 0.2, narration: "Empat perubahan waktu menyatu dalam bedah lengkap sudut kota.", cam: { pos: [7.6, 6.6, 7.6], target: [0, 1.15, 0], zoom: 0.9 }, explodeAuto: 0.38, pins: [{ key: "lampu", text: "CAHAYA MALAM", dx: 60, dy: -28, primary: true }] }
    ]
  };
  const HAYALAN_PRESET = {
    id: "hayalan", mode: "hayalan", panelTitle: "Hayalan: Mercusuar Pulau Awan", kicker: "MODE HAYALAN · FIKSI IMAJINATIF", unitNote: "35s · Pulau Terapung 4 Waktu", frustumSize: 8.6, explodeStepY: [0, 0.35, 0.72, 1.18],
    budgets: [{ val: 28, title: "28 Detik", sub: "Cepat" }, { val: 35, title: "35 Detik", sub: "Standar" }, { val: 45, title: "45 Detik", sub: "Sinematik" }], defaultBudget: 35,
    objects: [
      { layer: 1, type: "cyl", size: [1.55, 0.35, 1.15], pos: [0, 0.1, 0], color: "#64748b", pin: "pulau" },
      { layer: 1, type: "cyl", size: [1.62, 1.52, 0.18], pos: [0, 0.76, 0], color: "#4d7c3f", pin: "padang" },
      { layer: 2, type: "box", size: [1.1, 0.78, 0.95], pos: [-0.45, 1.24, 0.25], color: "#d6c7b2", pin: "pondok" },
      { layer: 2, type: "box", size: [0.36, 0.3, 0.06], pos: [-0.45, 1.28, 0.74], color: "#fde047", glowNight: true, pin: "jendela_p" },
      { layer: 2, type: "box", size: [1.26, 0.16, 1.12], pos: [-0.45, 1.68, 0.25], color: "#c2593b", rot: [0.08, 0, -0.08] },
      { layer: 3, type: "cyl", size: [0.28, 0.42, 1.75], pos: [0.68, 1.72, -0.35], color: "#e2e8f0", pin: "menara" },
      { layer: 3, type: "sph", size: [0.24], pos: [0.68, 2.75, -0.35], color: "#fef08a", glowNight: true, pin: "suar" },
      { layer: 4, type: "sph", size: [0.22], pos: [-1.25, 2.25, -0.85], color: "#f8fafc", pin: "awan_h" },
      { layer: 4, type: "cyl", size: [0.06, 0.06, 0.55], pos: [0.1, 2.38, 0.95], color: "#38bdf8", glowNight: true, rot: [0.2, 0.4, 0.3], pin: "kristal" }
    ],
    segments: [
      { shortBtn: "1. Pagi", phase: "pagi", timeLabel: "06:30 PAGI", headline: "1. Pulau Awan Berselimut Embun", shortSpec: "Embun pagi · Hamparan lumut hijau", pct: 0.2, narration: "Di atas samudra kabut, pulau kecil ini terbangun dalam embun pagi.", cam: { pos: [6.8, 5.4, 6.8], target: [0, 1.15, 0], zoom: 1.02 }, explodeAuto: 0, pins: [{ key: "pulau", text: "BATU TERAPUNG", dx: 62, dy: -22, primary: true }, { key: "padang", text: "PADANG LUMUT", dx: -64, dy: -28, primary: false }] },
      { shortBtn: "2. Siang", phase: "siang", timeLabel: "12:30 SIANG", headline: "2. Pondok Kayu di Bawah Cahaya", shortSpec: "Orbit siang · Partikel cahaya hangat", pct: 0.2, narration: "Siang terang menyinari atap pondok tempat penjaga menyimpan peta langit.", cam: { pos: [-6.4, 5.1, 6.2], target: [-0.2, 1.35, 0.1], zoom: 1.14 }, explodeAuto: 0, pins: [{ key: "pondok", text: "PONDOK PENJAGA", dx: -62, dy: -32, primary: true }, { key: "jendela_p", text: "JENDELA KECIL", dx: 60, dy: -24, primary: false }] },
      { shortBtn: "3. Sore", phase: "sore", timeLabel: "17:30 SORE", headline: "3. Hujan Rintik di Atas Menara", shortSpec: "Hujan 3D · Menara siap menyala", pct: 0.2, narration: "Awan sore membawa hujan ringan tepat sebelum lampu menara dinyalakan.", cam: { pos: [6.2, 5.6, -5.8], target: [0.3, 1.85, -0.2], zoom: 1.1 }, explodeAuto: 0, pins: [{ key: "menara", text: "MENARA SUAR", dx: 62, dy: -26, primary: true }, { key: "awan_h", text: "AWAN PERINTIS", dx: -64, dy: -28, primary: false }] },
      { shortBtn: "4. Malam", phase: "malam_lampu", timeLabel: "21:00 MALAM", headline: "4. Mercusuar & Kristal Langit", shortSpec: "Glow malam · Panduan kapal udara", pct: 0.2, narration: "Malam datang dan kristal biru bersama suar emas menuntun pengembara.", cam: { pos: [-6.0, 5.2, -6.2], target: [0.1, 1.95, 0], zoom: 1.08 }, explodeAuto: 0, pins: [{ key: "suar", text: "SUAR EMAS", dx: 58, dy: -30, primary: true }, { key: "kristal", text: "KRISTAL ANGKASA", dx: -66, dy: -28, primary: false }] },
      { shortBtn: "5. Rekap", phase: "rekap", timeLabel: "23:00 REKAP", headline: "5. Rekap Dunia Pulau Awan", shortSpec: "Zoom-out & bedah 4 lapisan", pct: 0.2, narration: "Imajinasi pulau awan terurai rapi dalam empat lapisan cerita.", cam: { pos: [8.0, 7.0, 8.0], target: [0, 1.65, 0], zoom: 0.86 }, explodeAuto: 0.42, pins: [{ key: "suar", text: "TITIK SUAR", dx: 58, dy: -22, primary: true }] }
    ]
  };
  const WARUNG_PRESET = {
    id: "warung", mode: "budget", panelTitle: "Budget: Warung Sosis Bakar", kicker: "BUDGET / RAB · LT 7,5 M²", unitNote: "Lahan 2,5 × 3,0 m", frustumSize: 7.7, explodeStepY: [0, 0.72, 1.48, 2.25],
    budgets: [{ val: 15, title: "Rp 15 Jt", sub: "Gerobak" }, { val: 25, title: "Rp 25 Jt", sub: "Booth" }, { val: 45, title: "Rp 45 Jt", sub: "Kedai" }], defaultBudget: 25,
    objects: [
      { layer: 1, type: "box", size: [2.5, 0.08, 3.0], pos: [0, -0.04, 0], color: "#9e988e", pin: "paving" },
      { layer: 2, type: "box", size: [1.95, 0.84, 1.35], pos: [0, 0.46, -0.35], color: "#a86b3e", pin: "booth" },
      { layer: 3, type: "box", size: [0.92, 0.18, 0.44], pos: [0.18, 1.01, -0.68], color: "#d4d4d8", pin: "grill" },
      { layer: 4, type: "box", size: [1.68, 0.38, 0.07], pos: [0, 2.25, 0.51], color: "#facc15", glowNight: true, pin: "neon" },
      { layer: 4, type: "sph", size: [0.11], pos: [-0.85, 1.98, 0.45], color: "#fef08a", glowNight: true, pin: "lampu_b" }
    ],
    segments: [
      { shortBtn: "1. Tapak", phase: "pagi", headline: "1. Tapak & Lahan Usaha", shortSpec: "Paving blok 2,5×3m", pct: 0.16, narration: "Lahan bersih disiapkan pagi hari dengan paving dan drainase.", cam: { pos: [6.2, 4.9, 6.4], target: [0, 0.35, 0.1], zoom: 1.08 }, explodeAuto: 0, pins: [{ key: "paving", text: "PAVING BLOK", dx: 55, dy: -36, primary: true }] },
      { shortBtn: "2. Booth", phase: "siang", headline: "2. Booth & Etalase", shortSpec: "Rangka hollow & kayu", pct: 0.32, narration: "Booth kayu dan etalase kaca siap memajang menu utama.", cam: { pos: [5.4, 4.5, 6.2], target: [0.1, 0.85, 0.25], zoom: 1.24 }, explodeAuto: 0, pins: [{ key: "booth", text: "BOOTH KAYU", dx: 62, dy: -42, primary: true }] },
      { shortBtn: "3. Grill", phase: "sore", headline: "3. Mesin Panggang", shortSpec: "Grill infrared 4 tungku", pct: 0.26, narration: "Menjelang sore panggangan infrared memanggang sosis merata.", cam: { pos: [5.0, 4.6, 5.5], target: [-0.2, 1.15, -0.3], zoom: 1.32 }, explodeAuto: 0, pins: [{ key: "grill", text: "GRILL 4 TUNGKU", dx: 64, dy: -26, primary: true }] },
      { shortBtn: "4. Neon", phase: "malam_lampu", headline: "4. Kanopi & Neon Sign", shortSpec: "Glow malam menarik pembeli", pct: 0.14, narration: "Neon sign menyala terang menarik pembeli pada malam hari.", cam: { pos: [6.6, 5.4, 6.6], target: [0, 1.35, 0.1], zoom: 1.0 }, explodeAuto: 0, pins: [{ key: "neon", text: "NEON SIGN", dx: 54, dy: -36, primary: true }, { key: "lampu_b", text: "LAMPU BOOTH", dx: -64, dy: -24, primary: false }] },
      { shortBtn: "5. Rekap", phase: "rekap", headline: "5. Rekap Modal & Bedah", shortSpec: "Bedah 4 lapis struktur", pct: 0.12, narration: "Rekap lima pos modal usaha warung siap dijalankan.", cam: { pos: [7.2, 5.9, 7.2], target: [0, 1.45, 0.05], zoom: 0.88 }, explodeAuto: 0.52, pins: [{ key: "neon", text: "SIAP BUKA", dx: 62, dy: -10, primary: true }] }
    ]
  };
  const SCENARIOS = { pasar_hujan: PASAR_HUJAN_PRESET, hayalan: HAYALAN_PRESET, warung: WARUNG_PRESET };
  const st = { scen: "pasar_hujan", bud: 38, seg: 0, el: 0, dur: 6.5, play: true, theme: "hybrid", overshoot: true, sz: false, ink: 1, expM: null, expC: 0, grow: [1, 0, 0, 0], anim: false, atmo: "mist", glowT: 0, glowC: 0, goal: { pos: new THREE.Vector3(6.5, 5.2, 6.5), target: new THREE.Vector3(0, 0.45, 0), zoom: 1.08 }, skyC: new THREE.Color("#efe7d6"), skyT: new THREE.Color("#efe7d6"), sunPosT: new THREE.Vector3(9, 7.2, 8), sunColT: new THREE.Color("#ffe5b4"), sunIntT: 1.15, hSkyT: new THREE.Color("#fff8eb"), hGndT: new THREE.Color("#8d8275"), hIntT: 0.92 };
  const fmtJt = (v) => `Rp ${String(Math.round(v * 10) / 10).replace(".", ",")} Jt`;
  const gl = document.getElementById("glMount"), stageBox = document.getElementById("stageBox"), scene = new THREE.Scene(), camera = new THREE.OrthographicCamera(-2.2, 2.2, 3.8, -3.8, 0.1, 140);
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: "high-performance" }); renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2)); renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; gl.appendChild(renderer.domElement);
  const controls = new OrbitControls(camera, renderer.domElement); controls.enableDamping = true; controls.dampingFactor = 0.08; controls.addEventListener("start", () => { st.anim = false; });
  const hemiLight = new THREE.HemisphereLight(0xfff8eb, 0x8d8275, 0.92); scene.add(hemiLight);
  const dirLight = new THREE.DirectionalLight(0xffe5b4, 1.15); dirLight.position.set(9, 7.2, 8); dirLight.castShadow = true; dirLight.shadow.mapSize.set(1024, 1024); dirLight.shadow.radius = 3; scene.add(dirLight);
  function updateFrustum() { const w = gl.clientWidth || 400, h = gl.clientHeight || 711, a = w / h, fs = SCENARIOS[st.scen]?.frustumSize || 8.4; renderer.setSize(w, h, false); camera.left = (-fs * a) / 2; camera.right = (fs * a) / 2; camera.top = fs / 2; camera.bottom = -fs / 2; camera.updateProjectionMatrix(); }
  window.addEventListener("resize", updateFrustum);
  function makeSoftDotTex() {
    const c = document.createElement("canvas"); c.width = 32; c.height = 32; const x = c.getContext("2d");
    const g = x.createRadialGradient(16, 16, 2, 16, 16, 16); g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(1, "rgba(255,255,255,0)");
    x.fillStyle = g; x.fillRect(0, 0, 32, 32); return new THREE.CanvasTexture(c);
  }
  const dotTex = makeSoftDotTex();
  function createPointCloud(count, spreadX, minY, maxY, color, size, opacity) {
    const geo = new THREE.BufferGeometry(), arr = new Float32Array(count * 3);
    for (let i = 0; i < count; i++) { arr[i * 3] = (Math.random() - 0.5) * spreadX; arr[i * 3 + 1] = minY + Math.random() * (maxY - minY); arr[i * 3 + 2] = (Math.random() - 0.5) * spreadX; }
    geo.setAttribute("position", new THREE.BufferAttribute(arr, 3));
    const pts = new THREE.Points(geo, new THREE.PointsMaterial({ map: dotTex, color, size, transparent: true, opacity, depthWrite: false })); pts.visible = false; scene.add(pts); return pts;
  }
  const mistPts = createPointCloud(64, 5.8, 0.15, 1.9, 0xf8fafc, 0.22, 0.42);
  const motePts = createPointCloud(50, 5.2, 0.4, 3.6, 0xfef08a, 0.11, 0.65);
  const nightPts = createPointCloud(36, 5.2, 0.4, 3.2, 0xfde047, 0.12, 0.8);
  const rainCount = 120, rainArr = new Float32Array(rainCount * 6);
  for (let i = 0; i < rainCount; i++) {
    const rx = (Math.random() - 0.5) * 5.8, ry = Math.random() * 4.8, rz = (Math.random() - 0.5) * 5.8, k = i * 6;
    rainArr[k] = rx; rainArr[k + 1] = ry; rainArr[k + 2] = rz; rainArr[k + 3] = rx + 0.06; rainArr[k + 4] = ry + 0.34; rainArr[k + 5] = rz;
  }
  const rainGeo = new THREE.BufferGeometry(); rainGeo.setAttribute("position", new THREE.BufferAttribute(rainArr, 3));
  const rainPts = new THREE.LineSegments(rainGeo, new THREE.LineBasicMaterial({ color: 0x7dd3fc, transparent: true, opacity: 0.72 })); rainPts.visible = false; scene.add(rainPts);
  function stepParticles(dt, nowSec) {
    const isInk = st.theme === "ink", isBp = st.theme === "blueprint";
    mistPts.visible = !isInk && !isBp && st.atmo === "mist";
    motePts.visible = !isInk && !isBp && st.atmo === "motes";
    nightPts.visible = !isInk && st.atmo === "night";
    rainPts.visible = !isInk && st.atmo === "rain";
    if (mistPts.visible) { const a = mistPts.geometry.attributes.position.array; for (let i = 0; i < 64; i++) { a[i * 3] += dt * 0.18; if (a[i * 3] > 2.9) a[i * 3] = -2.9; } mistPts.geometry.attributes.position.needsUpdate = true; }
    if (motePts.visible) { const a = motePts.geometry.attributes.position.array; for (let i = 0; i < 50; i++) { a[i * 3 + 1] += dt * 0.24; if (a[i * 3 + 1] > 3.6) a[i * 3 + 1] = 0.4; } motePts.geometry.attributes.position.needsUpdate = true; }
    if (nightPts.visible) { const a = nightPts.geometry.attributes.position.array; for (let i = 0; i < 36; i++) { a[i * 3 + 1] += Math.sin(nowSec * 1.4 + i) * dt * 0.18; } nightPts.geometry.attributes.position.needsUpdate = true; }
    if (rainPts.visible) { const a = rainPts.geometry.attributes.position.array; for (let i = 0; i < rainCount; i++) { const k = i * 6; a[k] -= dt * 0.85; a[k + 1] -= dt * 5.2; if (a[k + 1] < 0) { a[k] = (Math.random() - 0.5) * 5.8; a[k + 1] = 4.8; a[k + 2] = (Math.random() - 0.5) * 5.8; } a[k + 3] = a[k] + 0.06; a[k + 4] = a[k + 1] + 0.34; a[k + 5] = a[k + 2]; } rainPts.geometry.attributes.position.needsUpdate = true; }
  }
  const root = new THREE.Group(); scene.add(root); let layers = [], anchors = {}, meshes = [], glowLights = [];
  function addOvershootEdges(geometry, colorHex, overshoot, threshold) {
    const raw = new THREE.EdgesGeometry(geometry, threshold || 24), src = raw.attributes.position.array, out = new Float32Array(src.length);
    const a = new THREE.Vector3(), b = new THREE.Vector3(), d = new THREE.Vector3();
    for (let i = 0; i < src.length; i += 6) {
      a.set(src[i], src[i + 1], src[i + 2]); b.set(src[i + 3], src[i + 4], src[i + 5]); d.subVectors(b, a);
      const len = d.length(); if (len > 0.0001) { d.multiplyScalar(overshoot / len); a.sub(d); b.add(d); }
      out[i] = a.x; out[i + 1] = a.y; out[i + 2] = a.z; out[i + 3] = b.x; out[i + 4] = b.y; out[i + 5] = b.z;
    }
    raw.dispose(); const ext = new THREE.BufferGeometry(); ext.setAttribute("position", new THREE.BufferAttribute(out, 3));
    return new THREE.LineSegments(ext, new THREE.LineBasicMaterial({ color: colorHex, transparent: true, opacity: 0.78 }));
  }
  function disposeTree(grp) {
    const disposed = new Set();
    grp.traverse((o) => {
      if (o.geometry) o.geometry.dispose();
      if (o.material) { (Array.isArray(o.material) ? o.material : [o.material]).forEach((mt) => { if (mt && !disposed.has(mt)) { disposed.add(mt); mt.dispose(); } }); }
      if (o.userData && o.userData.sMat && !disposed.has(o.userData.sMat)) { disposed.add(o.userData.sMat); o.userData.sMat.dispose(); }
      if (o.userData && o.userData.iMat && !disposed.has(o.userData.iMat)) { disposed.add(o.userData.iMat); o.userData.iMat.dispose(); }
      if (o.userData && o.userData.bMat && !disposed.has(o.userData.bMat)) { disposed.add(o.userData.bMat); o.userData.bMat.dispose(); }
    });
  }
  function buildObjs(list) {
    while (root.children.length) { const ch = root.children[0]; disposeTree(ch); root.remove(ch); }
    layers = [new THREE.Group(), new THREE.Group(), new THREE.Group(), new THREE.Group()]; root.add(...layers); anchors = {}; meshes = []; glowLights = [];
    (list || []).forEach((o, i) => {
      const p = layers[Math.max(0, Math.min(3, (Number(o.layer) || 1) - 1))];
      const g = o.type === "cyl" ? new THREE.CylinderGeometry(...(o.size || [0.2, 0.2, 0.5]), 18) : o.type === "sph" ? new THREE.SphereGeometry(Array.isArray(o.size) ? o.size[0] : (o.size || 0.25), 16, 12) : new THREE.BoxGeometry(...(o.size || [1, 0.5, 1]));
      const po = { polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 };
      const sMat = new THREE.MeshStandardMaterial({ color: o.color || "#d95d39", roughness: 0.58, ...po }), iMat = new THREE.MeshBasicMaterial({ color: 0xf3eee4, ...po }), bMat = new THREE.MeshBasicMaterial({ color: o.glowNight ? 0xfacc15 : 0x0e223d, ...po });
      const m = new THREE.Mesh(g, sMat); m.position.set(...(o.pos || [0, 0.5, 0])); if (o.rot) m.rotation.set(...o.rot); m.castShadow = true; m.receiveShadow = true;
      const edge = new THREE.LineSegments(new THREE.EdgesGeometry(g, 24), new THREE.LineBasicMaterial({ color: 0x1d1b19, transparent: true, opacity: 0.72 }));
      const overEdge = addOvershootEdges(g, 0x1d1b19, 0.065, 24); m.add(edge, overEdge);
      m.userData = { sMat, iMat, bMat, edge, overEdge, glow: Boolean(o.glowNight), ord: 0.08 + (i / Math.max(1, list.length)) * 0.85 }; p.add(m); meshes.push(m);
      if (o.glowNight && glowLights.length < 2) { const pl = new THREE.PointLight(0xffcf6e, 0, 5.2, 1.4); pl.position.set(...(o.pos || [0, 1.2, 0])); p.add(pl); glowLights.push(pl); }
      if (o.pin) { const a = new THREE.Object3D(); a.position.set(...(o.pos || [0, 0.5, 0])); p.add(a); anchors[o.pin] = a; }
    });
  }
  function applyTheme(t) {
    st.theme = t; const isInk = t === "ink", isBp = t === "blueprint", isSh = t === "shaded";
    stageBox.classList.toggle("ink-mode", isInk); stageBox.classList.toggle("blueprint-mode", isBp);
    if (isInk || isBp) stageBox.style.background = "";
    document.getElementById("inkSliderBox").classList.toggle("hidden", !isInk);
    document.querySelectorAll(".theme-btn").forEach((b) => b.classList.toggle("act", b.dataset.theme === t));
    meshes.forEach((m) => {
      m.material = isInk ? m.userData.iMat : isBp ? m.userData.bMat : m.userData.sMat;
      m.visible = !isInk || st.ink >= m.userData.ord * 0.92;
      const showLine = !isSh && m.visible;
      m.userData.edge.visible = showLine && !st.overshoot;
      m.userData.overEdge.visible = showLine && st.overshoot;
      const hex = isBp ? (m.userData.glow ? 0xfef08a : 0x38bdf8) : 0x1d1b19;
      m.userData.edge.material.color.setHex(hex); m.userData.overEdge.material.color.setHex(hex);
    });
  }
  function resolvePinCollisions(items, maxY) {
    const sorted = items.slice().sort((a, b) => a.ly - b.ly);
    for (let pass = 0; pass < 3; pass++) {
      for (let i = 0; i < sorted.length; i++) {
        for (let j = i + 1; j < sorted.length; j++) {
          const a = sorted[i], b = sorted[j];
          if (Math.abs(a.lx - b.lx) < 104 && Math.abs(a.ly - b.ly) < 28) {
            const p = (28 - Math.abs(a.ly - b.ly)) * 0.55;
            a.ly = Math.max(116, a.ly - p); b.ly = Math.min(maxY, b.ly + p);
          }
        }
      }
    }
    return sorted;
  }
  function selectSeg(idx) {
    const sc = SCENARIOS[st.scen], sg = sc.segments[idx], pk = sg.phase || (idx === 4 ? "rekap" : idx === 3 ? "malam_lampu" : idx === 2 ? "sore" : idx === 1 ? "siang" : "pagi"), ph = LIGHT_PHASES[pk] || LIGHT_PHASES.pagi;
    st.seg = idx; st.el = 0; st.expM = null; st.atmo = ph.atmo; st.glowT = ph.glow;
    st.skyT.set(ph.sky); st.sunPosT.set(...ph.sunPos); st.sunColT.set(ph.sunCol); st.sunIntT = ph.sunInt; st.hSkyT.set(ph.hSky); st.hGndT.set(ph.hGnd); st.hIntT = ph.hInt;
    stageBox.classList.toggle("night-ui", pk === "malam_lampu" || pk === "rekap");
    document.getElementById("segProgressText").textContent = `Babak ${idx + 1} / ${sc.segments.length}`; document.getElementById("statusSegPill").textContent = `BABAK ${idx + 1}/${sc.segments.length}`;
    document.getElementById("atmHeadline").textContent = sg.headline; document.getElementById("atmSpecShort").textContent = sg.shortSpec;
    document.getElementById("statusBudgetPill").textContent = sc.mode === "budget" ? fmtJt(st.bud) : (sg.timeLabel || `BABAK ${idx + 1}`);
    document.getElementById("atmPctBadge").textContent = sc.mode === "budget" ? `${Math.round((sg.pct || 0.2) * 100)}% · ${fmtJt(st.bud * (sg.pct || 0.2))}` : (sg.timeLabel || `BABAK ${idx + 1}`);
    applyTheme(st.theme); const c = sg.cam || { pos: [7, 5.5, 7], target: [0, 1, 0], zoom: 1.0 }; st.goal.pos.set(...c.pos); st.goal.target.set(...c.target); st.goal.zoom = c.zoom; st.anim = true;
    document.querySelectorAll(".seg-btn").forEach((b, i) => b.classList.toggle("act", i === idx));
    document.getElementById("panelRabRows").innerHTML = sc.segments.map((s, i) => `<div class="row-between" style="padding:2px 4px;border-radius:4px;${i === idx ? "background:rgba(250,204,21,0.16);color:#facc15;font-weight:700;" : ""}"><span>${s.headline}</span><span class="mono">${sc.mode === "budget" ? fmtJt(st.bud * (s.pct || 0.2)) : (s.timeLabel || "")}</span></div>`).join("");
  }
  function switchScen(k, custom = null) {
    st.scen = k; const sc = SCENARIOS[k]; st.bud = sc.defaultBudget; st.dur = sc.mode === "budget" ? 5.5 : Math.max(4.5, sc.defaultBudget / sc.segments.length); st.grow = [1, 0, 0, 0]; updateFrustum();
    document.querySelectorAll(".scen-btn").forEach((x) => x.classList.toggle("act", x.dataset.scen === k));
    document.getElementById("btnToggleCustom").classList.toggle("act", k === "custom");
    document.getElementById("panelScenarioTitle").textContent = sc.panelTitle; document.getElementById("atmKicker").textContent = sc.kicker; document.getElementById("panelPerUnitNote").textContent = sc.unitNote; document.getElementById("panelTotalBudget").textContent = sc.mode === "budget" ? fmtJt(st.bud) : `${st.bud} Detik`;
    document.getElementById("panelBreakdownTitle").textContent = sc.mode === "budget" ? "Rincian 5 Pos Anggaran" : "Rincian 5 Babak"; document.getElementById("chkHeaderTitle").textContent = sc.mode === "budget" ? "REKAP 5 POS RAB" : "REKAP 5 BABAK ALUR";
    document.getElementById("budgetGroup").innerHTML = sc.budgets.map((b) => `<button data-b="${b.val}" class="bud-btn btn ${b.val === st.bud ? "act" : ""}">${b.title}</button>`).join("");
    document.querySelectorAll(".bud-btn").forEach((b) => b.addEventListener("click", () => { st.bud = Number(b.dataset.b); if (sc.mode !== "budget") st.dur = Math.max(4.5, st.bud / sc.segments.length); document.getElementById("panelTotalBudget").textContent = sc.mode === "budget" ? fmtJt(st.bud) : `${st.bud} Detik`; document.querySelectorAll(".bud-btn").forEach((x) => x.classList.toggle("act", Number(x.dataset.b) === st.bud)); selectSeg(st.seg); }));
    document.getElementById("segBtnGroup").innerHTML = sc.segments.map((s, i) => `<button class="seg-btn btn ${i === 0 ? "act" : ""}">${s.shortBtn}</button>`).join("");
    document.querySelectorAll(".seg-btn").forEach((b, i) => b.addEventListener("click", () => selectSeg(i)));
    buildObjs(custom ? custom.objects : sc.objects); selectSeg(0);
  }
  document.querySelectorAll(".scen-btn").forEach((b) => b.addEventListener("click", () => switchScen(b.dataset.scen)));
  document.getElementById("btnToggleCustom").addEventListener("click", () => document.getElementById("customBuilderBox").classList.toggle("hidden"));
  document.getElementById("btnLoadSampleStory").addEventListener("click", () => { document.getElementById("customJsonInput").value = JSON.stringify(PASAR_HUJAN_PRESET, null, 2); });
  document.getElementById("btnLoadSampleHayalan").addEventListener("click", () => { document.getElementById("customJsonInput").value = JSON.stringify(HAYALAN_PRESET, null, 2); });
  document.getElementById("btnLoadSampleBudget").addEventListener("click", () => { document.getElementById("customJsonInput").value = JSON.stringify(WARUNG_PRESET, null, 2); });
  document.getElementById("btnApplyCustom").addEventListener("click", () => {
    const msg = document.getElementById("customStatusMsg");
    try {
      const p = JSON.parse(document.getElementById("customJsonInput").value);
      if (!p || !Array.isArray(p.objects) || !p.objects.length || !Array.isArray(p.segments) || !p.segments.length) throw new Error("JSON wajib punya objects[] & segments[].");
      SCENARIOS.custom = { id: "custom", mode: p.mode || "story", panelTitle: p.panelTitle || "Skenario Kustom", kicker: p.kicker || "JSON KUSTOM", unitNote: p.unitNote || "Dinamis", frustumSize: p.frustumSize || 8.4, explodeStepY: p.explodeStepY || [0, 0.35, 0.72, 1.15], budgets: p.budgets || [{ val: 30, title: "30s", sub: "Cepat" }], defaultBudget: p.defaultBudget || 30, objects: p.objects, segments: p.segments };
      switchScen("custom", p); msg.textContent = `Aktif: ${p.objects.length} objek, ${p.segments.length} babak.`;
    } catch (e) { msg.textContent = `Error: ${e.message}`; }
  });
  document.querySelectorAll(".theme-btn").forEach((b) => b.addEventListener("click", () => applyTheme(b.dataset.theme)));
  document.getElementById("btnOvershoot").addEventListener("click", (e) => { st.overshoot = !st.overshoot; e.target.classList.toggle("act", st.overshoot); e.target.textContent = `Overshoot: ${st.overshoot ? "On" : "Off"}`; applyTheme(st.theme); });
  document.getElementById("btnSafeZone").addEventListener("click", (e) => { st.sz = !st.sz; e.target.classList.toggle("act", st.sz); e.target.textContent = `Safe-Zone: ${st.sz ? "On" : "Off"}`; document.getElementById("safeZoneOverlay").classList.toggle("visible", st.sz); });
  document.getElementById("inkDrawSlider").addEventListener("input", (e) => { st.ink = Number(e.target.value) / 100; document.getElementById("inkDrawVal").textContent = `${e.target.value}%`; applyTheme("ink"); });
  document.getElementById("explodeSlider").addEventListener("input", (e) => { st.expM = Number(e.target.value) / 100; document.getElementById("explodeVal").textContent = `${e.target.value}%`; });
  document.getElementById("btnAutoExplode").addEventListener("click", () => { st.expM = null; });
  document.getElementById("btnPlayPause").addEventListener("click", (e) => { st.play = !st.play; e.target.textContent = st.play ? "⏸ Pause Alur" : "▶ Play Alur"; });
  document.getElementById("btnResetCam").addEventListener("click", () => selectSeg(st.seg));
  document.getElementById("btnResetFlow").addEventListener("click", () => selectSeg(0));
  const pv = new THREE.Vector3(); let last = performance.now();
  const elSubBand = document.getElementById("subtitleBand"), elChecklist = document.getElementById("checklistCard"), elChkTotal = document.getElementById("chkTotalBadge"), elChkRows = document.getElementById("checklistRows"), elPinSvg = document.getElementById("pinSvg"), elPinHtml = document.getElementById("pinHtmlLayer");
  let lastSub = "", lastChkTotal = "", lastChkRows = "", lastPinSvg = "", lastPinHtml = "", lastRecap = false;
  function loop(now) {
    const dt = Math.min(0.05, (now - last) / 1000); last = now; const sc = SCENARIOS[st.scen], sg = sc.segments[st.seg];
    if (st.play) { st.el += dt; if (st.el >= st.dur) selectSeg((st.seg + 1) % sc.segments.length); }
    const p01 = Math.min(1, st.el / st.dur), narr = String(sg.narration || "").trim(), wds = narr ? narr.split(/\s+/) : [], aw = wds.length ? Math.min(wds.length - 1, Math.floor(p01 * wds.length)) : -1, s0 = aw >= 0 ? Math.floor(aw / 4) * 4 : 0;
    const subHtml = wds.length ? `<div class="sub-line">${wds.slice(s0, s0 + 4).map((w, i) => `<span class="sub-pill ${s0 + i === aw ? "active" : ""}">${w}</span>`).join("")}</div>` : "";
    if (subHtml !== lastSub) { elSubBand.innerHTML = subHtml; lastSub = subHtml; }
    const isRecap = st.seg === sc.segments.length - 1;
    if (isRecap !== lastRecap) { elChecklist.classList.toggle("visible", isRecap); lastRecap = isRecap; }
    if (isRecap) {
      const ar = Math.min(sc.segments.length - 1, Math.floor(p01 * sc.segments.length));
      const totTxt = sc.mode === "budget" ? `TOTAL ${fmtJt(st.bud)}` : `TOTAL ${st.bud} DETIK`;
      if (totTxt !== lastChkTotal) { elChkTotal.textContent = totTxt; lastChkTotal = totTxt; }
      const chkHtml = sc.segments.map((s, i) => `<div class="chk-row ${i === ar ? "active" : ""}"><span><span class="chk-num">${i + 1}</span>${String(s.headline || "").replace(/^\d+\.\s*/, "")}</span><span class="mono">${sc.mode === "budget" ? fmtJt(st.bud * (s.pct || 0.2)) : (s.timeLabel || "")}</span></div>`).join("");
      if (chkHtml !== lastChkRows) { elChkRows.innerHTML = chkHtml; lastChkRows = chkHtml; }
    }
    const k = 1 - Math.exp(-dt * 4.5); st.skyC.lerp(st.skyT, k); dirLight.position.lerp(st.sunPosT, k); dirLight.color.lerp(st.sunColT, k); dirLight.intensity += (st.sunIntT - dirLight.intensity) * k; hemiLight.color.lerp(st.hSkyT, k); hemiLight.groundColor.lerp(st.hGndT, k); hemiLight.intensity += (st.hIntT - hemiLight.intensity) * k;
    if (st.theme === "hybrid" || st.theme === "shaded") stageBox.style.background = "#" + st.skyC.getHexString();
    st.glowC += (st.glowT - st.glowC) * k; meshes.forEach((m) => { if (m.userData.glow) { m.userData.sMat.emissive.setHex(0xffc94d); m.userData.sMat.emissiveIntensity = st.glowC * 1.15; } }); glowLights.forEach((pl) => { pl.intensity = (st.theme === "hybrid" || st.theme === "shaded") ? st.glowC * 2.1 : 0; });
    stepParticles(dt, now * 0.001); if (st.anim) { camera.position.lerp(st.goal.pos, k); controls.target.lerp(st.goal.target, k); camera.zoom += (st.goal.zoom - camera.zoom) * k; camera.updateProjectionMatrix(); } controls.update();
    layers.forEach((g, i) => { st.grow[i] += ((i <= st.seg ? 1 : 0.001) - st.grow[i]) * (1 - Math.exp(-dt * 6.8)); g.visible = st.grow[i] > 0.02; g.scale.y = Math.max(0.001, st.grow[i]); });
    const te = st.expM !== null ? st.expM : (sg.explodeAuto || 0); st.expC += (te - st.expC) * k; layers.forEach((g, i) => { g.position.y = st.expC * ((sc.explodeStepY || [0, 0.5, 1, 1.5])[i] || 0); });
    const rawPins = []; (sg.pins || []).forEach((p) => { const an = anchors[p.key]; if (!an) return; an.getWorldPosition(pv); pv.project(camera); const ax = Math.max(24, Math.min(376, (pv.x * 0.5 + 0.5) * 400)), ay = Math.max(112, Math.min(isRecap ? 465 : 590, (-pv.y * 0.5 + 0.5) * 711)), lx = Math.max(58, Math.min(342, ax + (p.dx || 55))), ly = Math.max(116, Math.min(isRecap ? 465 : 585, ay + (p.dy || -34))); rawPins.push({ ax, ay, lx, ly, text: p.text, primary: p.primary }); });
    const col = st.theme === "blueprint" ? "#38bdf8" : "#1d1b19"; let sm = "", hm = ""; resolvePinCollisions(rawPins, isRecap ? 465 : 585).forEach((q) => { sm += `<circle cx="${q.ax.toFixed(1)}" cy="${q.ay.toFixed(1)}" r="3.2" fill="${col}" /><polyline fill="none" stroke="${col}" stroke-width="1.8" points="${q.ax.toFixed(1)},${q.ay.toFixed(1)} ${((q.ax + q.lx) * 0.5).toFixed(1)},${q.ly.toFixed(1)} ${q.lx.toFixed(1)},${q.ly.toFixed(1)}" />`; hm += `<div class="comp-pin ${q.primary ? "" : "secondary"}" style="left:${((q.lx / 400) * 100).toFixed(1)}%;top:${((q.ly / 711) * 100).toFixed(1)}%;">${q.text}</div>`; });
    if (sm !== lastPinSvg) { elPinSvg.innerHTML = sm; lastPinSvg = sm; }
    if (hm !== lastPinHtml) { elPinHtml.innerHTML = hm; lastPinHtml = hm; }
    renderer.render(scene, camera); requestAnimationFrame(loop);
  }
  switchScen("pasar_hujan"); st.skyC.copy(st.skyT); requestAnimationFrame(loop);
</script>
</body>
</html>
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
```

## 02jadikancerita-3d/scripts/validate_stage5.py

```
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
