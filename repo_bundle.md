# REPO BUNDLE — 02jadikancerita-3d

Total berkas terindeks: **16** (dihasilkan otomatis oleh `scripts/build_bundle.py`).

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

## 02jadikancerita-3d/PARITY_REPORT.md

```
# PARITY REPORT — 02jadikancerita-3d

- **Referensi:** `reference/Unified_AAPE_v2.1.html` (113231 B | 2735 baris | 113174 kar)
- **SHA-256 Referensi:** `4351d62f618e02b88b12260d8cd1c44fa1e3d3f463a46ef949bea030ff6334e7`
- **Prototipe:** `index.html` (48149 B | 382 baris | 48119 kar)
- **SHA-256 Prototipe:** `8ad007e023ee5c634d4bae382f8d3b5a4f8f711aa5d6ec347dbd5f4b26b586c7`
- **Exact match (raw):** `TIDAK` | **LF-norm:** `TIDAK`
- **Sinkron `index.html` vs `master-base/index.html`:** `IDENTIK`
- **Kemiripan baris (`SequenceMatcher`, autojunk=False):** **3.14%**
- **Kemiripan karakter (SequenceMatcher, autojunk=True):** **11.28%**
- **Kemiripan token kode (multiset Jaccard):** **37.72%**
- **Unified diff baris:** `+338` / `-2691` (file: `/data/data/com.termux/files/usr/tmp/jc3d_parity.diff`)
- **DOM ID:** bersama `43` | hanya ref `4` | hanya proto `5`
- **Hanya di ref:** `atmSubspec`, `btnLoadSampleJson`, `btnVoice`, `panelScaleLabel`
- **Hanya di proto:** `btnLoadSampleBudget`, `btnLoadSampleHayalan`, `btnModeHybrid`, `btnOvershoot`, `btnResetFlow`

## Marker Kunci (Kata Utuh)
| Marker | Ref | Proto |
| :--- | :---: | :---: |
| `PRESET_V21` | 0 | 0 |
| `PASAR_HUJAN_PRESET` | 4 | 3 |
| `buildWarungScenario` | 2 | 0 |
| `buildRumahScenario` | 2 | 0 |
| `addInkOvershootBox` | 3 | 0 |
| `updateMultiPins` | 2 | 0 |
| `speakIndonesian` | 4 | 0 |
| `CanvasTexture` | 2 | 1 |
| `MeshPhysicalMaterial` | 1 | 0 |
| `EdgesGeometry` | 3 | 2 |
| `LIGHT_PHASES` | 0 | 3 |
| `disposeTree` | 0 | 2 |
| `resolvePinCollisions` | 0 | 2 |
| `speechSynthesis` | 7 | 0 |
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

- **PASS:** 62 | **WARN:** 3 | **FAIL:** 0
- **Uji Chrome Android:** Belum dijalankan (dijadwalkan di Tahap 6).

## Peringatan Audit (Tindak Lanjut Tahap 7)
- Memori WebGL: disposeTree() belum melepas sMat/iMat/bMat tidak aktif di userData.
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
- Semua 50 DOM ID cocok: index.html
- Sintaks ES module valid: index.html
- Modul ES ada: reference/Unified_AAPE_v2.1.html
- Semua 45 DOM ID cocok: reference/Unified_AAPE_v2.1.html
- Sintaks ES module valid: reference/Unified_AAPE_v2.1.html
- Blok preset ada: pasar_hujan
- Pin 3D preset pasar_hujan cocok (10)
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
  <title>AAPE 3D Isometrik Studio — Unified ATM Explainer Engine v2.1</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600;700;800;900&family=JetBrains+Mono:wght@600;700;800&display=swap" rel="stylesheet" />

  <script type="importmap">
    {
      "imports": {
        "three": "https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js",
        "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"
      }
    }
  </script>

  <style>
    * {
      box-sizing: border-box;
      -webkit-tap-highlight-color: transparent;
    }

    body {
      margin: 0;
      padding: 14px;
      min-height: 100dvh;
      background: #121110;
      color: #f3eee4;
      font-family: 'Inter', system-ui, -apple-system, sans-serif;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .mono {
      font-family: 'JetBrains Mono', ui-monospace, monospace;
    }

    .studio-shell {
      width: 100%;
      max-width: 1000px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 16px;
    }

    @media (min-width: 900px) {
      .studio-shell {
        flex-direction: row;
        align-items: stretch;
        gap: 22px;
      }
    }

    /* Panggung Potret 9:16 (Shaded / Ink Paper / Blueprint Malam) */
    .stage-9-16 {
      position: relative;
      width: 100%;
      max-width: 410px;
      aspect-ratio: 9/16;
      border-radius: 22px;
      overflow: hidden;
      border: 2px solid #2e2a26;
      background: #e6dfd3;
      box-shadow: 0 28px 65px rgba(0, 0, 0, 0.78);
      touch-action: none;
      flex-shrink: 0;
      transition: background 0.45s ease, border-color 0.35s ease;
    }

    .stage-9-16.ink-mode {
      background: #f3eee4;
      border-color: #1d1b19;
    }

    .stage-9-16.blueprint-mode {
      background: radial-gradient(circle at 50% 35%, #132c4e 0%, #091526 100%);
      border-color: #38bdf8;
    }

    #glMount, #glMount canvas {
      position: absolute;
      inset: 0;
      width: 100% !important;
      height: 100% !important;
      display: block;
    }

    #pinSvg {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: 9;
    }

    /* 1. Borderless Top-Left Editorial Header */
    .atm-header {
      position: absolute;
      top: 14px;
      left: 14px;
      width: 64%;
      z-index: 15;
      pointer-events: none;
      color: #1d1b19;
    }

    .atm-kicker {
      font-family: 'JetBrains Mono', monospace;
      font-size: 9.5px;
      font-weight: 800;
      letter-spacing: 0.04em;
      text-transform: uppercase;
      color: #b84422;
      line-height: 1.2;
      text-shadow: 0 1px 0 rgba(255, 255, 255, 0.65);
      transition: color 0.3s ease;
    }

    .ink-mode .atm-kicker {
      color: #1d1b19;
    }

    .blueprint-mode .atm-kicker {
      color: #38bdf8;
      text-shadow: none;
    }

    .atm-headline {
      font-size: 17px;
      font-weight: 900;
      line-height: 1.12;
      letter-spacing: -0.025em;
      color: #181614;
      margin-top: 2px;
      text-shadow: 0 1px 0 rgba(255, 255, 255, 0.7);
      transition: color 0.3s ease;
    }

    .blueprint-mode .atm-headline {
      color: #f0f9ff;
      text-shadow: 0 2px 10px rgba(56, 189, 248, 0.35);
    }

    .atm-subspec {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      margin-top: 5px;
      background: rgba(255, 252, 247, 0.86);
      backdrop-filter: blur(6px);
      border: 1.5px solid #1d1b19;
      border-radius: 7px;
      padding: 2.5px 7px;
      font-size: 10px;
      font-weight: 700;
      color: #1d1b19;
      box-shadow: 2px 2px 0 rgba(29, 27, 25, 0.16);
      transition: all 0.3s ease;
    }

    .blueprint-mode .atm-subspec {
      background: rgba(11, 25, 44, 0.88);
      border-color: #38bdf8;
      color: #e0f2fe;
      box-shadow: 2px 2px 0 rgba(56, 189, 248, 0.25);
    }
    .night-ui .atm-kicker { color: #facc15; text-shadow: 0 1px 4px rgba(0, 0, 0, 0.65); }
    .night-ui .atm-headline { color: #f8fafc; text-shadow: 0 1px 4px rgba(0, 0, 0, 0.65); }
    .ink-mode.night-ui .atm-kicker { color: #1d1b19; text-shadow: none; }
    .ink-mode.night-ui .atm-headline { color: #181614; text-shadow: 0 1px 0 rgba(255, 255, 255, 0.7); }

    /* 2. Top-Right Status Capsule */
    .atm-status-wrap {
      position: absolute;
      top: 14px;
      right: 12px;
      z-index: 15;
      display: flex;
      flex-direction: column;
      align-items: flex-end;
      gap: 4px;
      pointer-events: none;
    }

    .atm-pill-dark {
      background: #181614;
      color: #facc15;
      border: 1.5px solid #181614;
      border-radius: 999px;
      padding: 3px 9px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 9.5px;
      font-weight: 800;
      letter-spacing: 0.03em;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.18);
    }

    .blueprint-mode .atm-pill-dark {
      background: #0f294a;
      color: #38bdf8;
      border-color: #38bdf8;
    }

    .atm-pill-light {
      background: rgba(255, 252, 247, 0.92);
      color: #1d1b19;
      border: 1.5px solid #1d1b19;
      border-radius: 999px;
      padding: 2px 8px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 9px;
      font-weight: 800;
    }

    .blueprint-mode .atm-pill-light {
      background: rgba(11, 25, 44, 0.9);
      color: #fef08a;
      border-color: #38bdf8;
    }

    /* 3. Floating 3D Component Pins */
    #pinHtmlLayer {
      position: absolute;
      inset: 0;
      z-index: 11;
      pointer-events: none;
    }

    .comp-pin {
      position: absolute;
      transform: translate(-50%, -50%);
      background: #facc15;
      color: #1d1b19;
      border: 1.5px solid #1d1b19;
      border-radius: 6px;
      padding: 2.5px 7px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 9.5px;
      font-weight: 800;
      letter-spacing: 0.02em;
      white-space: nowrap;
      box-shadow: 2px 2px 0 #1d1b19;
      transition: opacity 0.2s ease, transform 0.15s ease;
    }

    .comp-pin.secondary {
      background: #fffdf8;
      color: #1d1b19;
    }

    .blueprint-mode .comp-pin {
      background: #0f294a;
      color: #7dd3fc;
      border-color: #38bdf8;
      box-shadow: 2px 2px 0 #38bdf8;
    }

    .blueprint-mode .comp-pin.secondary {
      background: #091526;
      color: #fef08a;
      border-color: #fef08a;
      box-shadow: 2px 2px 0 #fef08a;
    }

    /* 4. Segmen 5 Closing Checklist Card (1 - 5 Sequential Highlight) */
    .checklist-card {
      position: absolute;
      top: 84px;
      left: 12px;
      right: 12px;
      z-index: 14;
      background: rgba(255, 252, 247, 0.96);
      backdrop-filter: blur(8px);
      color: #1d1b19;
      border: 2px solid #1d1b19;
      border-radius: 14px;
      padding: 8px 10px;
      box-shadow: 4px 4px 0 #1d1b19;
      pointer-events: none;
      display: none;
    }

    .blueprint-mode .checklist-card {
      background: rgba(11, 25, 44, 0.94);
      color: #e0f2fe;
      border-color: #38bdf8;
      box-shadow: 4px 4px 0 #38bdf8;
    }

    .checklist-card.visible {
      display: block;
      animation: popIn 0.24s cubic-bezier(0.2, 0.9, 0.3, 1);
    }

    @keyframes popIn {
      from { opacity: 0; transform: translateY(-8px) scale(0.97); }
      to { opacity: 1; transform: translateY(0) scale(1); }
    }

    .chk-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      padding: 3.5px 6px;
      border-radius: 7px;
      font-size: 10.5px;
      font-weight: 700;
      transition: background-color 0.15s ease, transform 0.15s ease;
    }

    .chk-row.active {
      background: #facc15;
      color: #1d1b19;
      font-weight: 800;
      box-shadow: 1.5px 1.5px 0 #1d1b19;
      transform: scale(1.015);
    }

    .blueprint-mode .chk-row.active {
      background: #38bdf8;
      color: #091526;
      box-shadow: 1.5px 1.5px 0 #fef08a;
    }

    .chk-num {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 16px;
      height: 16px;
      border-radius: 4px;
      background: #1d1b19;
      color: #facc15;
      font-family: 'JetBrains Mono', monospace;
      font-size: 9.5px;
      font-weight: 800;
      flex-shrink: 0;
    }

    /* 5. Bottom 1-Line Karaoke Subtitle (Safe-Zone 9:16) */
    .subtitle-band {
      position: absolute;
      left: 10px;
      right: 10px;
      bottom: 30px;
      z-index: 15;
      display: flex;
      justify-content: center;
      pointer-events: none;
    }

    .sub-line {
      display: inline-flex;
      flex-wrap: nowrap;
      align-items: center;
      justify-content: center;
      gap: 4px;
      background: rgba(20, 18, 16, 0.93);
      border: 1.5px solid rgba(255, 255, 255, 0.16);
      border-radius: 11px;
      padding: 5px 7px;
      box-shadow: 0 8px 20px rgba(0, 0, 0, 0.32);
      max-width: 100%;
    }

    .sub-pill {
      color: #f7f3eb;
      border-radius: 6px;
      padding: 2.5px 6px;
      font-size: 13.5px;
      font-weight: 800;
      line-height: 1.15;
      letter-spacing: -0.01em;
      white-space: nowrap;
      transition: transform 0.1s ease, background-color 0.1s ease, color 0.1s ease;
    }

    .sub-pill.active {
      background: #facc15;
      color: #1d1b19;
      transform: scale(1.06);
      box-shadow: 1.5px 1.5px 0 #1d1b19;
    }

    /* 6. Safe-Zone 9:16 Overlay */
    .safe-zone-overlay {
      position: absolute;
      inset: 0;
      z-index: 16;
      pointer-events: none;
      display: none;
    }
    .safe-zone-overlay.visible {
      display: block;
    }
    .sz-top {
      position: absolute;
      top: 0; left: 0; right: 0; height: 11%;
      border-bottom: 1.5px dashed #0284c7;
      background: rgba(2, 132, 199, 0.08);
    }
    .sz-cam-limit {
      position: absolute;
      top: 64%; left: 0; right: 0;
      border-top: 1.5px dashed #dc2626;
    }
    .sz-sub-area {
      position: absolute;
      top: 82%; bottom: 3%; left: 3%; right: 3%;
      border: 2px dashed #eab308;
      background: rgba(250, 204, 21, 0.1);
      border-radius: 10px;
    }

    /* Panel Kontrol Eksternal */
    .control-panel {
      width: 100%;
      max-width: 410px;
      background: #1b1917;
      border: 1.5px solid #2e2a26;
      border-radius: 22px;
      padding: 15px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 10px;
    }

    @media (min-width: 900px) {
      .control-panel {
        max-width: 470px;
      }
    }

    input[type="range"] {
      accent-color: #d95d39;
    }
  </style>
</head>
<body>

<main class="studio-shell">
  <!-- Panggung Potret 9:16 -->
  <section class="stage-9-16" id="stageBox" aria-label="Viewport 3D Isometrik 9:16">
    <div id="glMount"></div>
    <svg id="pinSvg" viewBox="0 0 410 729" preserveAspectRatio="none"></svg>
    <div id="pinHtmlLayer"></div>

    <!-- Top-Left Borderless Editorial Header -->
    <header class="atm-header">
      <div class="atm-kicker" id="atmKicker">WARUNG SOSIS BAKAR · LT 7,5 M²</div>
      <h1 class="atm-headline" id="atmHeadline">1. Tapak &amp; Lahan Usaha</h1>
      <div class="atm-subspec" id="atmSubspec">
        <span class="mono font-extrabold text-[#b84422]" id="atmPctBadge">16% · Rp 4,0 Jt</span>
        <span class="truncate max-w-[155px]" id="atmSpecShort">Paving blok &amp; drainase</span>
      </div>
    </header>

    <!-- Top-Right Status Capsule -->
    <div class="atm-status-wrap">
      <div class="atm-pill-dark" id="statusSegPill">BABAK 1/5</div>
      <div class="atm-pill-light" id="statusBudgetPill">Rp 25,0 Jt</div>
    </div>

    <!-- Segmen 5 Closing Checklist Card -->
    <aside class="checklist-card" id="checklistCard">
      <div class="flex items-center justify-between mb-1.5 pb-1 border-b border-current/15">
        <span class="mono text-[9.5px] font-extrabold uppercase tracking-wider text-[#b84422]" id="chkHeaderTitle">
          REKAP 5 POS ANGGARAN
        </span>
        <span class="mono text-[10.5px] font-black bg-[#1d1b19] text-[#facc15] px-2 py-0.5 rounded" id="chkTotalBadge">
          TOTAL Rp 25,0 Jt
        </span>
      </div>
      <div class="space-y-1" id="checklistRows"></div>
    </aside>

    <!-- Safe-Zone 9:16 Guide -->
    <div class="safe-zone-overlay" id="safeZoneOverlay">
      <div class="sz-top"><span class="mono text-[8.5px] font-bold bg-sky-500 text-black px-1.5 py-0.5 rounded-br">HEADER &lt; 11%</span></div>
      <div class="sz-cam-limit"><span class="mono float-right text-[8.5px] font-bold bg-red-600 text-white px-1.5 py-0.5 rounded-bl">BATAS SUBJEK y &lt; 0.64</span></div>
      <div class="sz-sub-area"><span class="mono ml-2 mt-1 inline-block text-[8.5px] font-extrabold bg-[#facc15] text-black px-1.5 py-0.5 rounded">ZONA AMAN SUBTITLE 1 BARIS</span></div>
    </div>

    <!-- Bottom 1-Line Karaoke Subtitle -->
    <div class="subtitle-band" id="subtitleBand"></div>
  </section>

  <!-- Panel Kontrol Produksi -->
  <aside class="control-panel">
    <div class="space-y-2">
      <div class="flex items-center justify-between gap-2">
        <div>
          <span class="mono text-[9.5px] font-extrabold uppercase tracking-wider text-[#facc15]">Unified AAPE Engine · ATM v2.1</span>
          <h2 class="text-sm font-extrabold text-[#f7f3eb]" id="panelScenarioTitle">Skenario 1: Warung Sosis Bakar</h2>
        </div>
        <button id="btnResetCam" class="px-2.5 py-1.5 rounded-lg bg-[#292521] hover:bg-[#36302b] text-[10.5px] font-bold text-[#e6dfd5] border border-[#3d3731] cursor-pointer">
          Reset Kamera
        </button>
      </div>

      <!-- Pilihan Skenario (5 Tombol) -->
      <div class="grid grid-cols-3 sm:grid-cols-5 gap-1.5" id="scenarioSwitchGroup">
        <button data-scen="warung" class="scen-btn py-2 px-1 rounded-xl bg-[#facc15] text-[#1d1b19] font-extrabold text-[10px] border border-[#facc15] cursor-pointer">1. Warung</button>
        <button data-scen="rumah" class="scen-btn py-2 px-1 rounded-xl bg-[#292521] text-[#d6cfc4] font-bold text-[10px] border border-[#3d3731] cursor-pointer">2. Rumah 42</button>
        <button data-scen="pasar_hujan" class="scen-btn py-2 px-1 rounded-xl bg-[#292521] text-[#38bdf8] font-bold text-[10px] border border-[#3d3731] cursor-pointer">3. Cerita</button>
        <button data-scen="hayalan" class="scen-btn py-2 px-1 rounded-xl bg-[#292521] text-[#38bdf8] font-bold text-[10px] border border-[#3d3731] cursor-pointer">4. Hayalan</button>
        <button id="btnToggleCustom" class="py-2 px-1 rounded-xl bg-[#292521] text-[#facc15] font-bold text-[10px] border border-[#3d3731] cursor-pointer">+ JSON</button>
      </div>
    </div>
    <!-- Editor Skenario Kustom (JSON / Instruksi) -->
    <div id="customBuilderBox" class="hidden bg-[#141210] rounded-xl p-2.5 border border-[#facc15]/40 space-y-2">
      <div class="flex items-center justify-between">
        <span class="mono text-[10px] font-bold text-[#facc15]">Editor Skenario Kustom (JSON / Instruksi)</span>
        <div class="flex flex-wrap gap-1.5">
          <button id="btnLoadSampleStory" class="mono text-[9px] underline text-[#38bdf8] cursor-pointer">Cerita</button>
          <button id="btnLoadSampleHayalan" class="mono text-[9px] underline text-[#38bdf8] cursor-pointer">Hayalan</button>
          <button id="btnLoadSampleBudget" class="mono text-[9px] underline text-[#facc15] cursor-pointer">Warung</button>
          <button id="btnLoadSampleJson" class="mono text-[9px] underline text-[#d6cfc4] cursor-pointer">Contoh RAB</button>
        </div>
      </div>
      <textarea id="customJsonInput" rows="5" class="w-full bg-[#1f1c19] text-[#f3eee4] mono text-[10px] p-2 rounded-lg border border-[#35302a] focus:outline-none focus:border-[#facc15]" placeholder="Tempel JSON skenario di sini..."></textarea>
      <div class="flex items-center justify-between gap-2">
        <span id="customStatusMsg" class="text-[10px] text-[#b8afa3] truncate">Mendukung mode RAB &amp; Cerita Mikro.</span>
        <button id="btnApplyCustom" class="px-3 py-1.5 rounded-lg bg-[#facc15] text-[#1d1b19] font-extrabold text-[10.5px] cursor-pointer shrink-0">
          Render Skenario
        </button>
      </div>
    </div>

    <!-- Preset Skala Anggaran / Durasi Cerita -->
    <div>
      <div class="flex items-center justify-between mb-1">
        <span class="text-[10.5px] font-bold text-[#b8afa3]" id="panelScaleLabel">Skala Anggaran / RAB Dinamis</span>
        <span class="mono text-[10px] text-[#facc15]" id="panelPerUnitNote">LT 7,5 m²</span>
      </div>
      <div class="grid grid-cols-3 gap-1.5" id="budgetGroup"></div>
    </div>

    <!-- Navigasi 5 Segmen -->
    <div class="space-y-1">
      <div class="flex items-center justify-between">
        <span class="text-[10.5px] font-bold text-[#b8afa3]">5 Babak Alur Bedah &amp; Orbit Kamera</span>
        <span class="mono text-[10px] text-[#facc15]" id="segProgressText">Babak 1 / 5</span>
      </div>
      <div class="grid grid-cols-5 gap-1.5" id="segBtnGroup"></div>
    </div>

    <!-- Rincian 5 Pos / Alur Cerita -->
    <div class="bg-[#141210] rounded-xl p-2.5 border border-[#2e2a26] space-y-1 text-[10.5px]">
      <div class="flex items-center justify-between pb-1 border-b border-white/10">
        <span class="font-bold text-[#d6cfc4]" id="panelBreakdownTitle">Rincian 5 Pos Anggaran</span>
        <span class="mono font-extrabold text-[#facc15]" id="panelTotalBudget">Rp 25,0 Jt</span>
      </div>
      <div id="panelRabRows" class="space-y-0.5"></div>
    </div>

    <!-- Kontrol Mode Visual (4 Tombol: Shaded, Ink Paper, Blueprint, Safe-Zone) & Explode -->
    <div class="space-y-2">
      <div class="grid grid-cols-4 gap-1.5">
        <button id="btnModeHybrid" class="py-1.5 px-1 rounded-xl bg-[#facc15] text-[#1d1b19] font-extrabold text-[10px] border border-[#facc15] cursor-pointer">Hybrid</button>
        <button id="btnModeShaded" class="py-1.5 px-1 rounded-xl bg-[#292521] text-[#d6cfc4] font-bold text-[10px] border border-[#3d3731] cursor-pointer">Shaded</button>
        <button id="btnModeInk" class="py-1.5 px-1 rounded-xl bg-[#292521] text-[#d6cfc4] font-bold text-[10px] border border-[#3d3731] cursor-pointer">Ink Paper</button>
        <button id="btnModeBlueprint" class="py-1.5 px-1 rounded-xl bg-[#292521] text-[#38bdf8] font-bold text-[10px] border border-[#3d3731] cursor-pointer">Blueprint</button>
      </div>
      <div class="grid grid-cols-2 gap-1.5">
        <button id="btnOvershoot" class="py-1.5 px-2 rounded-xl bg-[#facc15] text-[#1d1b19] font-extrabold text-[10px] border border-[#facc15] cursor-pointer">Overshoot: On</button>
        <button id="btnSafeZone" class="py-1.5 px-2 rounded-xl bg-[#292521] text-[#d6cfc4] font-bold text-[10px] border border-[#3d3731] cursor-pointer">Safe-Zone</button>
      </div>
      <div id="inkSliderBox" class="hidden items-center gap-2 bg-[#141210] px-3 py-1.5 rounded-xl border border-[#2e2a26]">
        <label for="inkDrawSlider" class="text-[10.5px] font-bold text-[#d6cfc4] whitespace-nowrap">Ink Draw</label>
        <input id="inkDrawSlider" type="range" min="0" max="100" value="100" class="flex-1 cursor-pointer" />
        <span id="inkDrawVal" class="mono text-[10.5px] font-extrabold text-[#facc15] w-9 text-right">100%</span>
      </div>

      <div class="flex items-center gap-2 bg-[#141210] px-3 py-1.5 rounded-xl border border-[#2e2a26]">
        <label for="explodeSlider" class="text-[10.5px] font-bold text-[#d6cfc4] whitespace-nowrap">Bedah Lapisan</label>
        <input id="explodeSlider" type="range" min="0" max="100" value="0" class="flex-1 cursor-pointer" />
        <span id="explodeVal" class="mono text-[10.5px] font-extrabold text-[#facc15] w-8 text-right">0%</span>
        <button id="btnAutoExplode" class="mono text-[9.5px] px-1.5 py-0.5 rounded bg-[#292521] text-[#facc15] border border-[#3d3731] cursor-pointer" title="Kembalikan ke mode otomatis per babak">
          Auto
        </button>
      </div>
    </div>

    <!-- Pemutar & Narasi Suara -->
    <div class="grid grid-cols-3 gap-1.5">
      <button id="btnPlayPause" class="py-2 px-1.5 rounded-xl bg-[#d95d39] text-white font-extrabold text-[10.5px] cursor-pointer">⏸ Pause</button>
      <button id="btnVoice" class="py-2 px-1.5 rounded-xl bg-[#292521] text-[#f3eee4] font-bold text-[10.5px] border border-[#3d3731] cursor-pointer">🔇 Suara: Off</button>
      <button id="btnResetFlow" class="py-2 px-1.5 rounded-xl bg-[#292521] text-[#facc15] font-bold text-[10.5px] border border-[#3d3731] cursor-pointer">↺ Ulang 1</button>
    </div>
  </aside>
</main>

<script type="module">
  import * as THREE from 'three';
  import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

  // =========================================================
  // 1. DEFINISI SKENARIO (WARUNG, RUMAH & CERITA MIKRO v2.1)
  // =========================================================
  const LIGHT_PHASES = {
    pagi: { sky: "#efe7d6", sunPos: [9, 7.2, 8], sunCol: "#ffe5b4", sunInt: 1.15, hSky: "#fff8eb", hGnd: "#8d8275", hInt: 0.92, glow: 0.0, atmo: "mist" },
    siang: { sky: "#dde7f0", sunPos: [3, 16, 4], sunCol: "#ffffff", sunInt: 1.45, hSky: "#f0f9ff", hGnd: "#788591", hInt: 0.98, glow: 0.0, atmo: "motes" },
    sore: { sky: "#c9b5a0", sunPos: [-9, 6.2, -5], sunCol: "#ffb06b", sunInt: 0.85, hSky: "#fed7aa", hGnd: "#475569", hInt: 0.72, glow: 0.85, atmo: "rain" },
    malam_lampu: { sky: "#0b192c", sunPos: [-6, 12, 7], sunCol: "#60a5fa", sunInt: 0.36, hSky: "#1e3a5f", hGnd: "#0f172a", hInt: 0.45, glow: 1.65, atmo: "night" },
    rekap: { sky: "#091526", sunPos: [7.5, 11.5, 7.5], sunCol: "#7dd3fc", sunInt: 0.48, hSky: "#1e3a5f", hGnd: "#0b1320", hInt: 0.55, glow: 1.35, atmo: "night" }
  };

  
  const PASAR_HUJAN_PRESET = {
    id: 'pasar_hujan',
    mode: 'story',
    panelTitle: 'Cerita Mikro: Sudut Pasar Pagi → Hujan Malam',
    kicker: 'CERITA FIKSI MIKRO · BLOK SUDUT KOTA',
    unitNote: 'Durasi ~38 Detik · 5 Babak Orbit_Step',
    frustumSize: 8.4,
    shadowBound: 5.5,
    explodeStepY: [0, 0.28, 0.62, 1.05],
    budgets: [
      { val: 30, title: '30 Detik', sub: 'Shorts Cepat' },
      { val: 38, title: '38 Detik', sub: 'Standar Reels' },
      { val: 45, title: '45 Detik', sub: 'Narasi Lambat' }
    ],
    defaultBudget: 38,
    objects: [
      { layer: 1, type: 'box', size: [4.0, 0.08, 4.0], pos: [0, -0.04, 0], color: '#475569' },
      { layer: 1, type: 'box', size: [2.8, 0.06, 2.8], pos: [-0.45, 0.03, -0.45], color: '#e2dcd0', pin: "trotoar" },
      { layer: 1, type: 'box', size: [2.85, 0.04, 0.14], pos: [-0.45, 0.02, 1.02], color: '#334155', pin: "selokan" },
      { layer: 1, type: 'box', size: [0.55, 0.015, 0.16], pos: [0.2, 0.01, 1.38], color: '#f8fafc' },
      { layer: 1, type: 'box', size: [0.55, 0.015, 0.16], pos: [0.9, 0.01, 1.38], color: '#f8fafc' },

      { layer: 2, type: 'box', size: [1.45, 1.35, 1.35], pos: [-0.95, 0.73, -0.95], color: '#d6c7b2', pin: "kedai" },
      { layer: 2, type: 'box', size: [0.75, 0.52, 0.06], pos: [-0.95, 0.82, -0.26], color: '#fde047', glowNight: true, pin: "jendela" },
      { layer: 2, type: 'box', size: [1.15, 0.48, 0.62], pos: [0.35, 0.30, -0.85], color: '#9c663b', pin: "lapak" },
      { layer: 2, type: 'sph', size: [0.14], pos: [0.12, 0.62, -0.85], color: '#f97316' },
      { layer: 2, type: 'sph', size: [0.14], pos: [0.55, 0.62, -0.85], color: '#22c55e' },
      { layer: 2, type: 'box', size: [0.75, 0.26, 0.28], pos: [-0.95, 0.19, 0.22], color: '#b87a4b' },

      { layer: 3, type: 'box', size: [1.62, 0.14, 1.52], pos: [-0.95, 1.48, -0.95], color: '#c2593b', rot: [0.06, 0, -0.06] },
      { layer: 3, type: 'box', size: [1.32, 0.05, 0.88], pos: [0.35, 1.24, -0.82], color: '#facc15', rot: [0.16, 0, 0], pin: "tenda" },
      { layer: 3, type: 'cyl', size: [0.025, 0.025, 1.18], pos: [-0.22, 0.65, -0.45], color: '#334155' },
      { layer: 3, type: 'cyl', size: [0.025, 0.025, 1.18], pos: [0.92, 0.65, -0.45], color: '#334155' },
      { layer: 3, type: 'cyl', size: [0.08, 0.11, 0.85], pos: [0.68, 0.48, 0.48], color: '#78350f' },
      { layer: 3, type: 'sph', size: [0.42], pos: [0.68, 1.05, 0.48], color: '#4d7c3f', pin: "pohon" },
      { layer: 3, type: 'cyl', size: [0.03, 0.045, 1.65], pos: [1.25, 0.84, 0.85], color: '#1e293b' },
      { layer: 3, type: 'sph', size: [0.11], pos: [1.25, 1.68, 0.85], color: '#fef08a', glowNight: true, pin: "lampu" },

      { layer: 4, type: 'cyl', size: [0.015, 0.015, 0.72], pos: [-0.25, 0.42, 0.45], color: '#1e293b' },
      { layer: 4, type: 'cyl', size: [0.04, 0.34, 0.16], pos: [-0.25, 0.78, 0.45], color: '#38bdf8', pin: "payung" },
      { layer: 4, type: 'sph', size: [0.38], pos: [-0.35, 2.35, -0.25], color: '#64748b', pin: "awan" },
      { layer: 4, type: 'sph', size: [0.32], pos: [0.12, 2.30, -0.15], color: '#94a3b8' },
      { layer: 4, type: 'sph', size: [0.30], pos: [-0.75, 2.28, -0.35], color: '#475569' },
      { layer: 4, type: 'sph', size: [0.09], pos: [-0.95, 1.28, -0.18], color: '#facc15', glowNight: true, pin: "lentera" }
    ],
    segments: [
      {
        shortBtn: '1. Subuh',
        timeLabel: '05:30 SUBUH',
        phase: "pagi",
        rain: false,
        headline: '1. Sunyi Subuh di Sudut Jalan',
        shortSpec: 'Sketsa kertas krem · Kabut tipis',
        pct: 0.15,
        narration: 'Pukul lima pagi, trotoar sudut kota masih sunyi bagai sketsa di atas kertas krem.',
        cam: { pos: [6.5, 5.2, 6.5], target: [0.0, 0.3, 0.0], zoom: 1.08 },
        explodeAuto: 0.0,
        pins: [
          { key: "trotoar", text: 'TROTOAR SUDUT', dx: 56, dy: -34, primary: true },
          { key: "selokan", text: 'DRAINASE KOTA', dx: -62, dy: -30, primary: false }
        ]
      },
      {
        shortBtn: '2. Pagi',
        timeLabel: '08:00 PAGI',
        phase: "pagi",
        rain: false,
        headline: '2. Kedai & Lapak Pagi Terbuka',
        shortSpec: 'Orbit Timur Laut · Aroma kopi & buah',
        pct: 0.25,
        narration: 'Mentari pagi menghangatkan kedai sudut, sementara lapak sayur dan buah mulai ditata.',
        cam: { pos: [6.0, 4.6, -5.8], target: [-0.2, 0.65, -0.5], zoom: 1.18 },
        explodeAuto: 0.0,
        pins: [
          { key: "kedai", text: 'KEDAI SUDUT', dx: 60, dy: -36, primary: true },
          { key: "lapak", text: 'LAPAK BUAH', dx: -64, dy: -32, primary: false }
        ]
      },
      {
        shortBtn: '3. Siang',
        timeLabel: '13:00 SIANG',
        phase: "siang",
        rain: false,
        headline: '3. Terik Siang di Bawah Tenda',
        shortSpec: 'Orbit Barat Laut · Pohon peneduh',
        pct: 0.25,
        narration: 'Menjelang siang, tenda kuning dan pohon rindang menaungi hiruk pikuk pembeli di persimpangan.',
        cam: { pos: [-6.2, 4.8, -5.6], target: [0.1, 0.85, -0.2], zoom: 1.15 },
        explodeAuto: 0.0,
        pins: [
          { key: "tenda", text: 'TENDA PASAR', dx: 62, dy: -34, primary: true },
          { key: "pohon", text: 'POHON PENEDUH', dx: -64, dy: -30, primary: false }
        ]
      },
      {
        shortBtn: '4. Sore',
        timeLabel: '17:30 SORE',
        phase: "sore",
        rain: true,
        headline: '4. Awan Gelap & Hujan Sore',
        shortSpec: 'Orbit Barat Daya · Rintik hujan turun',
        pct: 0.20,
        narration: 'Awan mendung menggantung rendah dan hujan sore mengubah suasana menjadi biru temaram.',
        cam: { pos: [-6.0, 5.0, 6.2], target: [0.0, 1.05, 0.1], zoom: 1.12 },
        explodeAuto: 0.0,
        pins: [
          { key: "awan", text: 'AWAN HUJAN', dx: 58, dy: -24, primary: true },
          { key: "payung", text: 'PAYUNG TEDUH', dx: -64, dy: -32, primary: false }
        ]
      },
      {
        shortBtn: '5. Malam',
        timeLabel: '21:00 MALAM',
        phase: "malam_lampu",
        rain: true,
        headline: '5. Blueprint Malam & Cahaya Hangat',
        shortSpec: 'Zoom-Out Penuh · Lampu jalan menyala',
        pct: 0.15,
        narration: 'Di bawah blueprint malam yang tenang, lampu jalan dan jendela kedai menjaga hangatnya sudut kota.',
        cam: { pos: [7.6, 6.6, 7.6], target: [0.0, 1.15, 0.0], zoom: 0.90 },
        explodeAuto: 0.35,
        pins: [
          { key: "lampu", text: 'LAMPU JALAN', dx: 60, dy: -32, primary: true },
          { key: "lentera", text: 'LENTERA KEDAI', dx: -64, dy: -24, primary: false }
        ]
      }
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
  
  const RUMAH_45_PRESET = {
    id: 'rumah45', mode: 'story',
    panelTitle: 'Rumah Minimalis 1 Lantai (Uji 7 Bagian)',
    kicker: 'CONTOH OPSI A · TAMPAK DEPAN',
    unitNote: 'Acuan foto 45-min-1024x1024.jpg · LT/KT/KM contoh',
    frustumSize: 8.6, shadowBound: 6.5, explodeStepY: [0, 0.35, 0.72, 1.15],
    budgets: [{ val: 78, title: '78s', sub: 'Santai 7 Bagian' }], defaultBudget: 78,
    objects: [
      { layer: 1, type: 'box', size: [4.6, 0.14, 3.6], pos: [0, -0.07, 0], color: '#c8c3ba', pin: 'utama' },
      { layer: 1, type: 'box', size: [2.1, 0.08, 1.3], pos: [-1.15, 0.04, 1.1], color: '#5c8248' },
      { layer: 1, type: 'box', size: [1.9, 0.05, 2.2], pos: [1.25, 0.03, 0.65], color: '#d4cfc5', pin: 'carport' },
      { layer: 2, type: 'box', size: [2.5, 1.65, 2.1], pos: [-0.95, 0.88, -0.55], color: '#d7cfc2' },
      { layer: 2, type: 'box', size: [1.85, 1.45, 1.85], pos: [1.22, 0.78, -0.68], color: '#cfc6b8' },
      { layer: 2, type: 'box', size: [0.58, 1.18, 0.06], pos: [-0.35, 0.66, 0.51], color: '#242220' },
      { layer: 2, type: 'box', size: [1.05, 1.12, 0.05], pos: [-1.35, 0.66, 0.51], color: '#fde047', glowNight: true },
      { layer: 2, type: 'box', size: [0.34, 0.82, 0.05], pos: [0.85, 0.78, 0.26], color: '#fde047', glowNight: true },
      { layer: 2, type: 'box', size: [0.34, 0.82, 0.05], pos: [1.58, 0.78, 0.26], color: '#fde047', glowNight: true },
      { layer: 3, type: 'box', size: [2.72, 0.34, 2.32], pos: [-0.95, 1.82, -0.55], color: '#3b3733' },
      { layer: 3, type: 'box', size: [2.75, 0.14, 1.65], pos: [-0.95, 2.16, -0.55], color: '#475569', rot: [0.22, 0, 0] },
      { layer: 3, type: 'box', size: [2.05, 0.12, 1.45], pos: [1.22, 1.72, -0.68], color: '#475569', rot: [0.18, 0, 0] },
      { layer: 4, type: 'box', size: [2.05, 0.08, 1.65], pos: [1.22, 1.38, 0.78], color: '#262320' },
      { layer: 4, type: 'sph', size: [0.07], pos: [-1.45, 1.56, 0.62], color: '#fef08a', glowNight: true },
      { layer: 4, type: 'sph', size: [0.07], pos: [-0.95, 1.56, 0.62], color: '#fef08a', glowNight: true },
      { layer: 4, type: 'sph', size: [0.07], pos: [-0.45, 1.56, 0.62], color: '#fef08a', glowNight: true }
    ],
    segments: [
      { shortBtn: '1. Lega', headline: '1. Depan Bersih, Pulang Jadi Lega', shortSpec: '1 Lantai · Minimalis Modern', timeLabel: '0–7 dtk', phase: 'pagi', smartTags: '{{SHOT:UTUH_DEPAN}} {{WAKTU:PAGI}}', narration: 'Kalau depan rumah sebersih ini... pulang kerja capek, rasanya langsung lega, ya?', pins: [{ key: 'utama', text: '1 Lantai', dx: -48, dy: -36, primary: true }] },
      { shortBtn: '2. Ukuran', headline: '2. Ukuran Lahan & Posisi', shortSpec: 'LT 72 m² · 6×12 m (contoh)', timeLabel: '7–19 dtk', phase: 'pagi', smartTags: '{{SHOT:ATAS_SERONG}}', narration: 'Coba lihat ukurannya. Model satu lantai begini pas di lahan kecil, kira-kira enam kali dua belas meter. Parkir mobil beratap di kanan, pijakan taman di kiri.', pins: [{ key: 'utama', text: 'LT 72 m² · 6×12 m*', dx: -48, dy: -36, primary: true }] },
      { shortBtn: '3. Teras', headline: '3. Teras Kayu yang Teduh', shortSpec: 'Menjorok · 3 lampu plafon', timeLabel: '19–33 dtk', phase: 'siang', smartTags: '{{SHOT:GESER_KIRI}}', narration: 'Masuk ke teras kayu ini. Bagian teras dibuat agak menjorok ke dalam, jadi teduh waktu panas dan nggak gampang tempias hujan. Tiga lampu kecil di atasnya bikin suasana hangat.', pins: [{ key: 'utama', text: 'Teras Teduh', dx: -48, dy: -32, primary: true }] },
      { shortBtn: '4. Kaca', headline: '4. Pintu Kaca 3 Panel', shortSpec: 'Cahaya alami siang hari', timeLabel: '33–43 dtk', phase: 'siang', smartTags: '{{SHOT:GESER_KIRI}}', narration: 'Di sebelahnya ada pintu kaca besar... biar cahaya luar masuk lega tanpa harus terus menyalakan lampu di siang hari.', pins: [{ key: 'utama', text: 'Pintu Kaca Besar', dx: -48, dy: -32, primary: true }] },
      { shortBtn: '5. Atap', headline: '5. Atap 2 Tingkat Miring', shortSpec: 'Air hujan turun lebih cepat', timeLabel: '43–55 dtk', phase: 'sore', smartTags: '{{SHOT:ATAS_SERONG}}', narration: 'Kalau kita intip sedikit dari atas... atapnya dua tingkat miring. Air hujan turun lebih cepat, dan bentuk rumah nggak terlihat datar seperti kotak.', pins: [{ key: 'utama', text: 'Atap 2 Tingkat', dx: -48, dy: -36, primary: true }] },
      { shortBtn: '6. Malam', headline: '6. Lampu Hangat Sore ke Malam', shortSpec: 'Adem di mata saat malam', timeLabel: '55–66 dtk', phase: 'malam_lampu', smartTags: '{{WAKTU:MALAM}} {{LAMPU:ON}}', narration: 'Pas sore berganti malam... tinggal nyalakan lampu teras dan cahaya dari dalam jendela. Warna dinding kremnya terasa adem di mata.', pins: [{ key: 'utama', text: 'Lampu Hangat', dx: -48, dy: -34, primary: true }] },
      { shortBtn: '7. Rekap', headline: '7. 2 KT · 1 KM · 1 Carport', shortSpec: 'Taman depan tetap lega', timeLabel: '66–78 dtk', phase: 'rekap', smartTags: '{{SHOT:MUNDUR_UTUH}}', narration: 'Rumah begini muat dua kamar, satu kamar mandi, satu parkir mobil, dan masih ada taman hijau di depan. Menurut kamu... teras kayunya atau area parkirnya yang paling enak?', pins: [{ key: 'utama', text: '2 KT · 1 KM*', dx: -52, dy: -34, primary: true }, { key: 'carport', text: '1 Carport', dx: 54, dy: -22 }] }
    ]
  };

  const SCENARIOS = {
    warung: {
      id: 'warung',
      mode: 'budget',
      panelTitle: 'Skenario 1: Warung Sosis Bakar',
      kicker: 'WARUNG SOSIS BAKAR · LT 7,5 M²',
      unitNote: 'Lahan 2,5 × 3,0 m (7,5 m²)',
      frustumSize: 7.7,
      shadowBound: 4.8,
      explodeStepY: [0, 0.72, 1.48, 2.25],
      budgets: [
        { val: 15, title: 'Rp 15 Jt', sub: 'Gerobak' },
        { val: 25, title: 'Rp 25 Jt', sub: 'Booth Mini' },
        { val: 45, title: 'Rp 45 Jt', sub: 'Kedai' }
      ],
      defaultBudget: 25,
      segments: [
        {
          shortBtn: '1. Tapak', phase: "pagi",
          headline: '1. Tapak & Lahan Usaha',
          shortSpec: 'Paving blok 2,5×3m & drainase',
          pct: 0.16,
          narration: 'Lahan dua setengah kali tiga meter disiapkan dengan lantai paving bersih dan saluran air.',
          cam: { pos: [6.2, 4.9, 6.4], target: [0.0, 0.35, 0.1], zoom: 1.08 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'paving', text: 'PAVING BLOK', dx: 55, dy: -36, primary: true },
            { key: 'drain', text: 'DRAINASE', dx: -64, dy: -34, primary: false }
          ]
        },
        {
          shortBtn: '2. Booth', phase: "siang",
          headline: '2. Booth & Etalase Kaca',
          shortSpec: 'Rangka hollow, kayu & etalase',
          pct: 0.32,
          narration: 'Booth kayu berangka hollow dan etalase kaca menampilkan deretan sosis jumbo siap bakar.',
          cam: { pos: [5.4, 4.5, 6.2], target: [0.1, 0.85, 0.25], zoom: 1.24 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'etalase', text: 'ETALASE SOSIS', dx: 62, dy: -42, primary: true },
            { key: 'saus', text: '4 BOTOL SAUS', dx: -68, dy: -32, primary: false }
          ]
        },
        {
          shortBtn: '3. Grill', phase: "sore",
          headline: '3. Mesin Panggang & Dapur',
          shortSpec: 'Grill infrared 4 tungku & exhaust',
          pct: 0.26,
          narration: 'Panggangan infrared empat tungku memanggang sosis merata di bawah cerobong asap stainless.',
          cam: { pos: [5.0, 4.6, 5.5], target: [-0.2, 1.15, -0.3], zoom: 1.32 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'grill', text: 'GRILL 4 TUNGKU', dx: 64, dy: -26, primary: true },
            { key: 'hood', text: 'EXHAUST HOOD', dx: -58, dy: -38, primary: false }
          ]
        },
        {
          shortBtn: '4. Kanopi', phase: "malam_lampu",
          headline: '4. Kanopi, Branding & Seating',
          shortSpec: 'Atap spandek, neon sign & kursi',
          pct: 0.14,
          narration: 'Kanopi spandek, papan neon sosis bakar jumbo, dan meja kursi menarik pembeli datang.',
          cam: { pos: [6.6, 5.4, 6.6], target: [0.0, 1.35, 0.1], zoom: 1.0 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'neon', text: 'NEON SIGN JUMBO', dx: 54, dy: -38, primary: true },
            { key: 'seating', text: 'MEJA BISTRO', dx: -64, dy: -28, primary: false }
          ]
        },
        {
          shortBtn: '5. Stok', phase: "rekap",
          headline: '5. Stok Awal & Rekap Modal',
          shortSpec: '300 tusuk sosis + bedah 4 lapis',
          pct: 0.12,
          narration: 'Stok tiga ratus sosis jumbo dan aneka saus melengkapi kesiapan buka warung sosis bakar.',
          cam: { pos: [7.2, 5.9, 7.2], target: [0.0, 1.55, 0.05], zoom: 0.90 },
          explodeAuto: 0.65,
          cutaway: true,
          pins: [
            { key: 'lpg', text: 'TABUNG LPG', dx: 65, dy: 12, primary: true }
          ]
        }
      ]
    },

    rumah: {
      id: 'rumah',
      mode: 'budget',
      panelTitle: 'Skenario 2: Rumah Tipe 42/60',
      kicker: 'RUMAH TIPE 42/60 · LT 60 M²',
      unitNote: 'Lahan 6×10 m · Bangunan 42 m²',
      frustumSize: 14.8,
      shadowBound: 9.2,
      explodeStepY: [0, 1.45, 3.15, 0.15],
      budgets: [
        { val: 350, title: 'Rp 350 Jt', sub: 'Ekonomis' },
        { val: 500, title: 'Rp 500 Jt', sub: 'Standar' },
        { val: 750, title: 'Rp 750 Jt', sub: 'Premium' }
      ],
      defaultBudget: 500,
      segments: [
        {
          shortBtn: '1. Fondasi', phase: "pagi",
          headline: '1. Fondasi Batu Kali & Sloof',
          shortSpec: 'Batu kali menerus & beton K-225',
          pct: 0.18,
          narration: 'Lahan enam kali sepuluh meter diawali fondasi batu kali dan sloof beton bertulang K-225.',
          cam: { pos: [11.2, 8.2, 11.8], target: [0.0, 0.5, 0.2], zoom: 1.18 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'sloof', text: 'SLOOF K-225', dx: 60, dy: -36, primary: true },
            { key: 'lantai', text: 'PELAT LANTAI', dx: -64, dy: -30, primary: false }
          ]
        },
        {
          shortBtn: '2. Dinding', phase: "siang",
          headline: '2. Struktur, Dinding & Kusen',
          shortSpec: 'Bata merah, plester aci & kusen',
          pct: 0.34,
          narration: 'Kolom struktur, dinding bata merah plester aci, dan kusen kaca terpasang presisi.',
          cam: { pos: [10.4, 9.0, 12.6], target: [-0.2, 1.5, 0.0], zoom: 1.16 },
          explodeAuto: 0.0,
          cutaway: true,
          pins: [
            { key: 'kusen', text: 'KUSEN RECESSED', dx: 64, dy: -34, primary: true },
            { key: 'bata', text: 'BATA EKSPOSE', dx: -66, dy: -34, primary: false }
          ]
        },
        {
          shortBtn: '3. Atap', phase: "sore",
          headline: '3. Rangka & Genteng Terakota',
          shortSpec: 'Baja ringan C75 & genteng 28°',
          pct: 0.22,
          narration: 'Ring balok dan kuda-kuda baja ringan menopang susunan genteng terakota anti bocor.',
          cam: { pos: [11.6, 11.4, 11.2], target: [0.0, 2.5, -0.3], zoom: 1.14 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'genteng', text: 'GENTENG TERAKOTA', dx: 62, dy: -38, primary: true },
            { key: 'truss', text: 'BAJA RINGAN C75', dx: -64, dy: -26, primary: false }
          ]
        },
        {
          shortBtn: '4. Finish', phase: "malam_lampu",
          headline: '4. Finishing, Carport & Taman',
          shortSpec: 'Granit 60×60, carport & taman',
          pct: 0.14,
          narration: 'Teras depan, carport batu alam, dan taman hijau melengkapi rumah siap huni.',
          cam: { pos: [12.4, 9.6, 13.0], target: [0.0, 1.4, 0.3], zoom: 1.04 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'carport', text: 'CARPORT PAVING', dx: -64, dy: -34, primary: true },
            { key: 'teras', text: 'TERAS UTAMA', dx: 62, dy: -28, primary: false }
          ]
        },
        {
          shortBtn: '5. RAB', phase: "rekap",
          headline: '5. MEP & Bedah Total RAB',
          shortSpec: 'Instalasi listrik/air + bedah 4 lapis',
          pct: 0.12,
          narration: 'Bedah lengkap empat lapisan struktur dan estimasi biaya pembangunan rumah tipe empat dua.',
          cam: { pos: [13.8, 12.2, 13.8], target: [0.0, 2.5, 0.0], zoom: 0.88 },
          explodeAuto: 0.72,
          cutaway: true,
          pins: [
            { key: 'interior', text: 'DENAH INTERIOR', dx: 64, dy: 8, primary: true }
          ]
        }
      ]
    },

    pasar_hujan: PASAR_HUJAN_PRESET,
    hayalan: HAYALAN_PRESET,
    rumah45: RUMAH_45_PRESET
  };

  // =========================================================
  // 2. STATE APLIKASI & HELPER FORMAT
  // =========================================================
  const state = {
    scenarioKey: 'warung',
    budgetJuta: 25,
    segIdx: 0,
    segElapsed: 0,
    segDuration: 5.5,
    playing: true,
    voiceOn: false,
    visualTheme: 'hybrid',
    overshoot: true,
    atmo: 'mist',
    glowT: 0,
    glowC: 0,
    skyC: new THREE.Color('#efe7d6'),
    skyT: new THREE.Color('#efe7d6'),
    sunPosT: new THREE.Vector3(9, 7.2, 8),
    sunColT: new THREE.Color('#ffe5b4'),
    sunIntT: 1.15,
    hSkyT: new THREE.Color('#fff8eb'),
    hGndT: new THREE.Color('#8d8275'),
    hIntT: 0.92,
    safeZone: false,
    rainActive: false,
    inkDrawProgress: 1.0,
    manualExplode: null,
    currentExplode: 0,
    cutawayProgress: 0,
    layerGrow: [1, 0, 0, 0],
    camAnimating: false,
    camGoal: {
      pos: new THREE.Vector3(6.2, 4.9, 6.4),
      target: new THREE.Vector3(0.0, 0.35, 0.1),
      zoom: 1.08
    },
    speechWordIdx: -1
  };

  const st = { goal: state.camGoal, grow: state.layerGrow };
  const stageBox = document.getElementById('stageBox');
  const elSubBand = document.getElementById('subtitleBand');
  const elChecklist = document.getElementById('checklistCard');
  const elChkTotal = document.getElementById('chkTotalBadge');
  const elChkRows = document.getElementById('checklistRows');
  const elPinSvg = document.getElementById('pinSvg');
  const elPinHtml = document.getElementById('pinHtmlLayer');
  let lastSub = '', lastChkTotal = '', lastChkRows = '', lastPinSvg = '', lastPinHtml = '', lastRecap = false;
  function fmtRupiahJt(val) {
    const rounded = Math.round(val * 10) / 10;
    return `Rp ${String(rounded).replace('.', ',')} Jt`;
  }

  // =========================================================
  // 3. INISIALISASI WEBGL, KAMERA, PENCAHAYAAN & HUJAN
  // =========================================================
  const glMount = document.getElementById('glMount');
  const scene = new THREE.Scene();

  const camera = new THREE.OrthographicCamera(-2.2, 2.2, 3.8, -3.8, 0.1, 140);
  camera.position.set(6.2, 4.9, 6.4);

  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.07;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  glMount.appendChild(renderer.domElement);

  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;
  controls.dampingFactor = 0.07;
  controls.minZoom = 0.62;
  controls.maxZoom = 2.1;
  controls.minPolarAngle = 0.3;
  controls.maxPolarAngle = 1.35;

  controls.addEventListener('start', () => {
    state.camAnimating = false;
  });

  function updateCameraFrustum() {
    const w = glMount.clientWidth || 410;
    const h = glMount.clientHeight || 729;
    renderer.setSize(w, h, false);
    const aspect = w / h;
    const fs = SCENARIOS[state.scenarioKey]?.frustumSize || 8.0;
    camera.left = (-fs * aspect) / 2;
    camera.right = (fs * aspect) / 2;
    camera.top = fs / 2;
    camera.bottom = -fs / 2;
    camera.updateProjectionMatrix();
  }
  window.addEventListener('resize', updateCameraFrustum);

  const hemiLight = new THREE.HemisphereLight(0xfffdf8, 0x8b8175, 0.88);
  scene.add(hemiLight);

  const dirLight = new THREE.DirectionalLight(0xfff6e5, 1.22);
  dirLight.position.set(8, 15, 7);
  dirLight.castShadow = true;
  dirLight.shadow.mapSize.set(1024, 1024);
  dirLight.shadow.camera.near = 1;
  dirLight.shadow.camera.far = 45;
  dirLight.shadow.bias = -0.0006;
  scene.add(dirLight);

  const fillLight = new THREE.DirectionalLight(0xdbeafe, 0.44);
  fillLight.position.set(-9, 7, -8);
  scene.add(fillLight);

  const atmoGroup = new THREE.Group(); scene.add(atmoGroup);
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
    const pts = new THREE.Points(geo, new THREE.PointsMaterial({ map: dotTex, color, size, transparent: true, opacity, depthWrite: false })); pts.visible = false; atmoGroup.add(pts); return pts;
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
  const rainPts = new THREE.LineSegments(rainGeo, new THREE.LineBasicMaterial({ color: 0x7dd3fc, transparent: true, opacity: 0.72 })); rainPts.visible = false; atmoGroup.add(rainPts);
  function stepParticles(dt, nowSec) {
    const isInk = state.visualTheme === "ink", isBp = state.visualTheme === "blueprint";
    mistPts.visible = !isInk && !isBp && state.atmo === "mist";
    motePts.visible = !isInk && !isBp && state.atmo === "motes";
    nightPts.visible = !isInk && state.atmo === "night";
    rainPts.visible = !isInk && (state.atmo === "rain" || state.rainActive);
    if (mistPts.visible) { const a = mistPts.geometry.attributes.position.array; for (let i = 0; i < 64; i++) { a[i * 3] += dt * 0.18; if (a[i * 3] > 2.9) a[i * 3] = -2.9; } mistPts.geometry.attributes.position.needsUpdate = true; }
    if (motePts.visible) { const a = motePts.geometry.attributes.position.array; for (let i = 0; i < 50; i++) { a[i * 3 + 1] += dt * 0.24; if (a[i * 3 + 1] > 3.6) a[i * 3 + 1] = 0.4; } motePts.geometry.attributes.position.needsUpdate = true; }
    if (nightPts.visible) { const a = nightPts.geometry.attributes.position.array; for (let i = 0; i < 36; i++) { a[i * 3 + 1] += Math.sin(nowSec * 1.4 + i) * dt * 0.18; } nightPts.geometry.attributes.position.needsUpdate = true; }
    if (rainPts.visible) { const a = rainPts.geometry.attributes.position.array; for (let i = 0; i < rainCount; i++) { const k = i * 6; a[k] -= dt * 0.85; a[k + 1] -= dt * 5.2; if (a[k + 1] < 0) { a[k] = (Math.random() - 0.5) * 5.8; a[k + 1] = 4.8; a[k + 2] = (Math.random() - 0.5) * 5.8; } a[k + 3] = a[k] + 0.06; a[k + 4] = a[k + 1] + 0.34; a[k + 5] = a[k + 2]; } rainPts.geometry.attributes.position.needsUpdate = true; }
  }

  // =========================================================
  // 4. TEKSTUR PROSEDURAL & PRIMITIF DUAL-MATERIAL + BLUEPRINT
  // =========================================================
  function makeCanvasTexture(type) {
    const c = document.createElement('canvas');
    c.width = type === 'sign' ? 512 : 256;
    c.height = type === 'sign' ? 128 : 256;
    const g = c.getContext('2d');

    if (type === 'paving') {
      g.fillStyle = '#c8c2b8';
      g.fillRect(0, 0, 256, 256);
      g.strokeStyle = 'rgba(29, 27, 25, 0.25)';
      g.lineWidth = 2;
      for (let y = 0; y < 256; y += 32) {
        const off = (y / 32) % 2 === 0 ? 0 : 32;
        for (let x = -32; x < 256; x += 64) {
          g.fillStyle = ((x + y) / 32) % 2 === 0 ? '#cfc9bf' : '#bfb9ae';
          g.fillRect(x + off + 2, y + 2, 60, 28);
          g.strokeRect(x + off + 1, y + 1, 62, 30);
        }
      }
    } else if (type === 'wood') {
      g.fillStyle = '#a86b3e';
      g.fillRect(0, 0, 256, 256);
      for (let y = 0; y < 256; y += 24) {
        g.fillStyle = y % 48 === 0 ? '#9c6035' : '#b57647';
        g.fillRect(0, y, 256, 22);
        g.fillStyle = 'rgba(29, 27, 25, 0.32)';
        g.fillRect(0, y + 22, 256, 2);
      }
    } else if (type === 'corrugated') {
      g.fillStyle = '#2d3138';
      g.fillRect(0, 0, 256, 256);
      for (let x = 0; x < 256; x += 16) {
        g.fillStyle = 'rgba(255,255,255,0.08)';
        g.fillRect(x, 0, 7, 256);
        g.fillStyle = 'rgba(0,0,0,0.35)';
        g.fillRect(x + 8, 0, 6, 256);
      }
    } else if (type === 'sign') {
      g.fillStyle = '#181615';
      g.fillRect(0, 0, 512, 128);
      g.strokeStyle = '#facc15';
      g.lineWidth = 6;
      g.strokeRect(8, 8, 496, 112);
      g.fillStyle = '#facc15';
      g.font = '900 38px "Inter", sans-serif';
      g.textAlign = 'center';
      g.textBaseline = 'middle';
      g.fillText('SOSIS BAKAR JUMBO', 256, 48);
      g.fillStyle = '#fb7185';
      g.font = '800 22px "JetBrains Mono", monospace';
      g.fillText('ORIGINAL · KEJU · BBQ · PEDAS', 256, 92);
    } else if (type === 'menu') {
      g.fillStyle = '#1f1d1b';
      g.fillRect(0, 0, 256, 256);
      g.strokeStyle = '#facc15';
      g.lineWidth = 6;
      g.strokeRect(10, 10, 236, 236);
      g.fillStyle = '#facc15';
      g.font = '900 28px "Inter", sans-serif';
      g.textAlign = 'center';
      g.fillText('MENU HARGA', 128, 48);
      g.fillStyle = '#f7f3eb';
      g.font = '700 20px "JetBrains Mono", monospace';
      g.fillText('Mini ..... 10K', 128, 102);
      g.fillText('Jumbo .... 15K', 128, 144);
      g.fillText('Keju ..... 18K', 128, 186);
      g.fillText('Paket .... 25K', 128, 224);
    } else if (type === 'terracotta') {
      g.fillStyle = '#c45b3b';
      g.fillRect(0, 0, 256, 256);
      for (let y = 0; y < 256; y += 32) {
        g.fillStyle = y % 64 === 0 ? '#b85032' : '#cc6443';
        g.fillRect(0, y, 256, 30);
        g.fillStyle = 'rgba(29,27,25,0.28)';
        g.fillRect(0, y + 30, 256, 2);
        for (let x = 0; x < 256; x += 32) {
          g.fillStyle = 'rgba(255,255,255,0.08)';
          g.fillRect(x + 2, y + 2, 14, 26);
          g.fillStyle = 'rgba(29,27,25,0.22)';
          g.fillRect(x + 30, y, 2, 32);
        }
      }
    } else if (type === 'brick') {
      g.fillStyle = '#d6cfc4';
      g.fillRect(0, 0, 256, 256);
      const bh = 22, bw = 48;
      for (let row = 0; row < 12; row++) {
        const offset = (row % 2) * (bw / 2);
        for (let col = -1; col < 7; col++) {
          g.fillStyle = (row + col) % 2 === 0 ? '#b85338' : '#a8472e';
          g.fillRect(col * bw + offset + 2, row * bh + 2, bw - 4, bh - 4);
        }
      }
    } else if (type === 'grass') {
      g.fillStyle = '#87ab78';
      g.fillRect(0, 0, 256, 256);
      for (let i = 0; i < 900; i++) {
        g.fillStyle = i % 2 === 0 ? 'rgba(105,142,91,0.45)' : 'rgba(164,196,146,0.4)';
        g.fillRect((i * 73) % 256, (i * 137) % 256, 3, 6);
      }
    } else if (type === 'stone') {
      g.fillStyle = '#8f8b84';
      g.fillRect(0, 0, 256, 256);
      for (let i = 0; i < 65; i++) {
        g.fillStyle = i % 3 === 0 ? '#7c7871' : i % 3 === 1 ? '#9f9b93' : '#6e6a64';
        g.beginPath();
        g.arc((i * 53) % 256, (i * 97) % 256, 14 + (i % 9), 0, Math.PI * 2);
        g.fill();
        g.strokeStyle = 'rgba(29,27,25,0.35)';
        g.lineWidth = 1.5;
        g.stroke();
      }
    }

    const tex = new THREE.CanvasTexture(c);
    tex.wrapS = THREE.RepeatWrapping;
    tex.wrapT = THREE.RepeatWrapping;
    tex.colorSpace = THREE.SRGBColorSpace;
    return tex;
  }

  const TEX = {
    paving: makeCanvasTexture('paving'),
    wood: makeCanvasTexture('wood'),
    spandek: makeCanvasTexture('corrugated'),
    sign: makeCanvasTexture('sign'),
    menu: makeCanvasTexture('menu'),
    terracotta: makeCanvasTexture('terracotta'),
    brick: makeCanvasTexture('brick'),
    grass: makeCanvasTexture('grass'),
    stone: makeCanvasTexture('stone')
  };

  const SHARED_TEX = new Set(Object.values(TEX));
  const scenarioRoot = new THREE.Group(); scene.add(scenarioRoot);
  let layers = [], anchors = {}, dualMeshes = [], shadedEdgeMats = [], inkLinesList = [], cadLineMats = [], cadSprites = [], frameHooks = [], glowLights = [];
  function addOvershootEdges(geometry, colorHex, overshoot, threshold) {
    const raw = new THREE.EdgesGeometry(geometry, threshold || 24), arr = raw.attributes.position.array, out = new Float32Array(arr.length);
    const a = new THREE.Vector3(), b = new THREE.Vector3(), d = new THREE.Vector3();
    for (let i = 0; i < arr.length; i += 6) {
      a.set(arr[i], arr[i + 1], arr[i + 2]); b.set(arr[i + 3], arr[i + 4], arr[i + 5]); d.subVectors(b, a);
      const len = d.length(); if (len > 0.0001) { d.multiplyScalar(overshoot / len); a.sub(d); b.add(d); }
      out[i] = a.x; out[i + 1] = a.y; out[i + 2] = a.z; out[i + 3] = b.x; out[i + 4] = b.y; out[i + 5] = b.z;
    }
    raw.dispose(); const ext = new THREE.BufferGeometry(); ext.setAttribute('position', new THREE.BufferAttribute(out, 3));
    return new THREE.LineSegments(ext, new THREE.LineBasicMaterial({ color: colorHex, transparent: true, opacity: 0.72 }));
  }
  function disposeTree(grp) {
    const seen = new Set();
    const drop = (x) => { if (x && !seen.has(x) && typeof x.dispose === 'function') { seen.add(x); x.dispose(); } };
    grp.traverse((o) => {
      drop(o.geometry);
      const mats = o.material ? (Array.isArray(o.material) ? o.material : [o.material]) : [];
      mats.forEach((mt) => { if (mt) { if (mt.map && !SHARED_TEX.has(mt.map)) drop(mt.map); if (mt.emissiveMap && !SHARED_TEX.has(mt.emissiveMap)) drop(mt.emissiveMap); drop(mt); } });
      const u = o.userData;
      if (u) { if (u.sMat) drop(u.sMat); if (u.iMat) drop(u.iMat); if (u.bMat) drop(u.bMat); if (u.shadedTex && !SHARED_TEX.has(u.shadedTex)) drop(u.shadedTex); if (u.inkTex && !SHARED_TEX.has(u.inkTex)) drop(u.inkTex); }
    });
  }
  function resetSceneRegistry() {
    while (scenarioRoot.children.length > 0) { const ch = scenarioRoot.children[0]; disposeTree(ch); scenarioRoot.remove(ch); }
    layers = [new THREE.Group(), new THREE.Group(), new THREE.Group(), new THREE.Group()]; scenarioRoot.add(...layers);
    anchors = {}; dualMeshes = []; shadedEdgeMats = []; inkLinesList = []; cadLineMats = []; cadSprites = []; frameHooks = []; glowLights = [];
  }
  function registerDualMesh(mesh, shadedMat, inkShade = 'paper', drawOrder = 0.5, addInkEdgeThreshold = null, glowNight = false, hasBoxOvershoot = false) {
    const cols = { paper: 0xf3eee4, shade: 0xe4ddd0, accent: 0xebd7c3, dark: 0xd6cdc0, ground: 0xeae2d3 };
    const inkMat = new THREE.MeshBasicMaterial({ color: cols[inkShade] || 0xf3eee4, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 });
    const blueprintMat = new THREE.MeshBasicMaterial({ color: glowNight ? 0xfacc15 : 0x0e223d, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 });
    mesh.castShadow = true; mesh.receiveShadow = true;
    const edgeMat = new THREE.LineBasicMaterial({ color: 0x1d1b19, transparent: true, opacity: state.visualTheme === 'hybrid' ? 0.65 : 0.23 });
    shadedEdgeMats.push(edgeMat); const edge = new THREE.LineSegments(new THREE.EdgesGeometry(mesh.geometry, 25), edgeMat); mesh.add(edge);
    mesh.geometry.computeBoundingBox(); const sz = new THREE.Vector3(); if (mesh.geometry.boundingBox) mesh.geometry.boundingBox.getSize(sz);
    const ov = Math.min(0.045, Math.max(0.009, Math.max(sz.x, sz.y, sz.z) * 0.04));
    const overEdge = addOvershootEdges(mesh.geometry, 0x1d1b19, ov, 24); mesh.add(overEdge);
    const bpLines = new THREE.LineSegments(new THREE.EdgesGeometry(mesh.geometry, 22), new THREE.LineBasicMaterial({ color: glowNight ? 0xfef08a : 0x38bdf8, transparent: true, opacity: 0.92 }));
    mesh.add(bpLines); let inkSeg = null;
    if (addInkEdgeThreshold !== null) { inkSeg = new THREE.LineSegments(new THREE.EdgesGeometry(mesh.geometry, addInkEdgeThreshold), new THREE.LineBasicMaterial({ color: 0x1d1b19 })); inkSeg.userData = { drawOrder }; mesh.add(inkSeg); inkLinesList.push(inkSeg); }
    mesh.userData = { shadedMat, inkMat, blueprintMat, sMat: shadedMat, iMat: inkMat, bMat: blueprintMat, edge, overEdge, bpLines, inkSeg, drawOrder, glowNight, hasBoxOvershoot, baseEmissiveIntensity: shadedMat.emissiveIntensity || 0 };
    dualMeshes.push(mesh);
    if (glowNight && glowLights.length < 2 && mesh.parent) { const pl = new THREE.PointLight(0xffcf6e, 0, 5.8, 1.4); pl.position.copy(mesh.position); mesh.parent.add(pl); glowLights.push(pl); }
    return mesh;
  }

  function addInkOvershootBox(parent, w, h, d, pos, drawOrder = 0.5, rot = [0, 0, 0]) {
    const hw = w / 2, hh = h / 2, hd = d / 2;
    const ov = Math.min(0.024, Math.max(0.012, Math.min(w, h, d) * 0.08));
    const corners = [
      new THREE.Vector3(-hw, -hh, -hd),
      new THREE.Vector3( hw, -hh, -hd),
      new THREE.Vector3( hw, -hh,  hd),
      new THREE.Vector3(-hw, -hh,  hd),
      new THREE.Vector3(-hw,  hh, -hd),
      new THREE.Vector3( hw,  hh, -hd),
      new THREE.Vector3( hw,  hh,  hd),
      new THREE.Vector3(-hw,  hh,  hd)
    ];
    const pairs = [
      [0, 1], [1, 2], [2, 3], [3, 0],
      [4, 5], [5, 6], [6, 7], [7, 4],
      [0, 4], [1, 5], [2, 6], [3, 7]
    ];
    const pts = [];
    for (const [ia, ib] of pairs) {
      const a = corners[ia].clone();
      const b = corners[ib].clone();
      const dir = b.clone().sub(a).normalize().multiplyScalar(ov);
      pts.push(a.sub(dir), b.add(dir));
    }
    const geo = new THREE.BufferGeometry().setFromPoints(pts);
    const mat = new THREE.LineBasicMaterial({ color: 0x1d1b19 });
    const lines = new THREE.LineSegments(geo, mat);
    lines.position.set(pos[0], pos[1], pos[2]);
    if (rot[0] || rot[1] || rot[2]) lines.rotation.set(rot[0], rot[1], rot[2]);
    lines.visible = state.visualTheme === 'ink';
    lines.userData = { drawOrder };
    parent.add(lines);
    inkLinesList.push(lines);
    return lines;
  }

  function addBox(parent, w, h, d, pos, shadedOpts, inkShade = 'paper', drawOrder = 0.5, rot = [0, 0, 0], glowNight = false) {
    const geo = new THREE.BoxGeometry(w, h, d);
    const mat = new THREE.MeshStandardMaterial({
      polygonOffset: true,
      polygonOffsetFactor: 1,
      polygonOffsetUnits: 1,
      ...shadedOpts
    });
    const m = new THREE.Mesh(geo, mat);
    m.position.set(pos[0], pos[1], pos[2]);
    if (rot[0] || rot[1] || rot[2]) m.rotation.set(rot[0], rot[1], rot[2]);
    parent.add(m);
    registerDualMesh(m, mat, inkShade, drawOrder, null, glowNight, true);
    addInkOvershootBox(parent, w, h, d, pos, drawOrder, rot);
    return m;
  }

  function addCyl(parent, rT, rB, h, pos, shadedOpts, inkShade = 'paper', drawOrder = 0.5, rot = [0, 0, 0], segs = 18, glowNight = false) {
    const geo = new THREE.CylinderGeometry(rT, rB, h, segs);
    const mat = new THREE.MeshStandardMaterial({
      polygonOffset: true,
      polygonOffsetFactor: 1,
      polygonOffsetUnits: 1,
      ...shadedOpts
    });
    const m = new THREE.Mesh(geo, mat);
    m.position.set(pos[0], pos[1], pos[2]);
    if (rot[0] || rot[1] || rot[2]) m.rotation.set(rot[0], rot[1], rot[2]);
    parent.add(m);
    registerDualMesh(m, mat, inkShade, drawOrder, 24, glowNight);
    return m;
  }

  function addSph(parent, r, pos, shadedOpts, inkShade = 'paper', drawOrder = 0.5, scale = [1, 1, 1], glowNight = false) {
    const geo = new THREE.SphereGeometry(r, 16, 12);
    const mat = new THREE.MeshStandardMaterial({
      polygonOffset: true,
      polygonOffsetFactor: 1,
      polygonOffsetUnits: 1,
      ...shadedOpts
    });
    const m = new THREE.Mesh(geo, mat);
    m.position.set(pos[0], pos[1], pos[2]);
    m.scale.set(scale[0], scale[1], scale[2]);
    parent.add(m);
    registerDualMesh(m, mat, inkShade, drawOrder, 20, glowNight);
    return m;
  }

  function buildCadSpriteTexture(text, isAreaBadge, isInk) {
    const c = document.createElement('canvas');
    c.width = isAreaBadge ? 280 : 220;
    c.height = 64;
    const g = c.getContext('2d');

    if (isInk) {
      g.fillStyle = isAreaBadge ? '#1d1b19' : '#f3eee4';
      g.strokeStyle = '#1d1b19';
    } else {
      g.fillStyle = isAreaBadge ? '#1d1b19' : 'rgba(243, 238, 228, 0.96)';
      g.strokeStyle = isAreaBadge ? '#facc15' : '#1d1b19';
    }
    g.lineWidth = 4;
    g.beginPath();
    g.roundRect(6, 8, c.width - 12, 48, 10);
    g.fill();
    g.stroke();

    if (!isAreaBadge) {
      g.fillStyle = isInk ? '#1d1b19' : '#d95d39';
      g.fillRect(6, 8, 9, 48);
    }

    g.fillStyle = isAreaBadge ? (isInk ? '#f3eee4' : '#facc15') : '#1d1b19';
    g.font = '800 25px "JetBrains Mono", monospace';
    g.textAlign = 'center';
    g.textBaseline = 'middle';
    g.fillText(text, c.width / 2 + (isAreaBadge ? 0 : 4), 33);

    const tex = new THREE.CanvasTexture(c);
    tex.colorSpace = THREE.SRGBColorSpace;
    return tex;
  }

  function makeCadLabelSprite(text, isAreaBadge = false, scaleW = 0.85, scaleH = 0.26) {
    const shadedTex = buildCadSpriteTexture(text, isAreaBadge, false);
    const inkTex = buildCadSpriteTexture(text, isAreaBadge, true);
    const mat = new THREE.SpriteMaterial({
      map: state.visualTheme === 'ink' ? inkTex : shadedTex,
      depthTest: false
    });
    const sp = new THREE.Sprite(mat);
    sp.scale.set(scaleW, scaleH, 1);
    sp.userData = { shadedTex, inkTex };
    cadSprites.push(sp);
    return sp;
  }

  function addCadDimLine(parent, pA, pB, tickDir, labelText, offset, tickLen = 0.12, scaleW = 0.85, scaleH = 0.26) {
    const lineMat = new THREE.LineBasicMaterial({
      color: state.visualTheme === 'ink' ? 0x1d1b19 : 0xd95d39
    });
    cadLineMats.push(lineMat);

    const tk = tickDir.clone().normalize().multiplyScalar(tickLen);
    const pts = [
      pA, pB,
      pA.clone().sub(tk), pA.clone().add(tk),
      pB.clone().sub(tk), pB.clone().add(tk)
    ];
    const geo = new THREE.BufferGeometry().setFromPoints(pts);
    parent.add(new THREE.LineSegments(geo, lineMat));

    const sp = makeCadLabelSprite(labelText, false, scaleW, scaleH);
    sp.position.copy(pA.clone().lerp(pB, 0.5).add(offset));
    parent.add(sp);
  }

  // =========================================================
  // 5. PEMBANGUN SKENARIO 1: WARUNG SOSIS BAKAR
  // =========================================================
  function buildWarungScenario() {
    resetSceneRegistry();
    const [layer1, layer2, layer3, layer4] = layers;

    const PLOT_W = 2.5;
    const PLOT_L = 3.0;

    const texPaving = TEX.paving.clone();
    texPaving.repeat.set(3, 3.6);
    texPaving.needsUpdate = true;

    const texSpandek = TEX.spandek.clone();
    texSpandek.repeat.set(4, 1);
    texSpandek.needsUpdate = true;

    addBox(layer1, PLOT_W, 0.08, PLOT_L, [0, -0.04, 0], { color: 0x9e988e, roughness: 0.9 }, 'shade', 0.05);
    addBox(layer1, PLOT_W - 0.14, 0.04, PLOT_L - 0.14, [0, 0.02, 0], { map: texPaving, roughness: 0.85 }, 'paper', 0.08);

    const curbOpt = { color: 0x87827a, roughness: 0.85 };
    addBox(layer1, PLOT_W, 0.07, 0.08, [0, 0.035, -PLOT_L / 2 + 0.04], curbOpt, 'shade', 0.1);
    addBox(layer1, PLOT_W, 0.07, 0.08, [0, 0.035,  PLOT_L / 2 - 0.04], curbOpt, 'shade', 0.1);
    addBox(layer1, 0.08, 0.07, PLOT_L - 0.16, [-PLOT_W / 2 + 0.04, 0.035, 0], curbOpt, 'shade', 0.1);
    addBox(layer1, 0.08, 0.07, PLOT_L - 0.16, [ PLOT_W / 2 - 0.04, 0.035, 0], curbOpt, 'shade', 0.1);

    const drainX = -PLOT_W / 2 + 0.22;
    addBox(layer1, 0.18, 0.045, PLOT_L - 0.3, [drainX, 0.022, 0], { color: 0x3f3d3b, roughness: 0.7 }, 'dark', 0.12);
    for (let gz = -1.2; gz <= 1.2; gz += 0.14) {
      addBox(layer1, 0.15, 0.05, 0.03, [drainX, 0.025, gz], { color: 0x71717a, metalness: 0.6, roughness: 0.4 }, 'shade', 0.13);
    }

    addCadDimLine(
      layer1,
      new THREE.Vector3(-PLOT_W / 2, 0.03, PLOT_L / 2 + 0.28),
      new THREE.Vector3( PLOT_W / 2, 0.03, PLOT_L / 2 + 0.28),
      new THREE.Vector3(0, 0, 1),
      '2.5 m',
      new THREE.Vector3(0, 0.12, 0.16)
    );
    addCadDimLine(
      layer1,
      new THREE.Vector3(PLOT_W / 2 + 0.28, 0.03, -PLOT_L / 2),
      new THREE.Vector3(PLOT_W / 2 + 0.28, 0.03,  PLOT_L / 2),
      new THREE.Vector3(1, 0, 0),
      '3.0 m',
      new THREE.Vector3(0.22, 0.12, 0)
    );
    const areaBadge = makeCadLabelSprite('LT 7,5 m²', true, 1.05, 0.25);
    areaBadge.position.set(0.68, 0.16, 1.16);
    layer1.add(areaBadge);

    const BOOTH_W = 1.95;
    const BOOTH_D = 1.35;
    const BOOTH_Z = -0.35;
    const COUNTER_H = 0.88;
    const BASE_Y = 0.04;
    const POST_H = 2.22;

    const steelDarkOpt = { color: 0x262629, roughness: 0.45, metalness: 0.65 };
    const steelBrushedOpt = { color: 0xd4d4d8, roughness: 0.28, metalness: 0.85 };
    const woodSlatOpt = { map: TEX.wood, roughness: 0.68 };
    const spandekWallOpt = { map: texSpandek, roughness: 0.55, metalness: 0.3 };

    const postCorners = [
      [-BOOTH_W / 2 + 0.04, BOOTH_Z - BOOTH_D / 2 + 0.04],
      [ BOOTH_W / 2 - 0.04, BOOTH_Z - BOOTH_D / 2 + 0.04],
      [-BOOTH_W / 2 + 0.04, BOOTH_Z + BOOTH_D / 2 - 0.04],
      [ BOOTH_W / 2 - 0.04, BOOTH_Z + BOOTH_D / 2 - 0.04]
    ];
    for (const [px, pz] of postCorners) {
      addBox(layer2, 0.06, POST_H, 0.06, [px, BASE_Y + POST_H / 2, pz], steelDarkOpt, 'dark', 0.22);
    }

    const bodyH = COUNTER_H - 0.04;
    const frontCutawayGroup = new THREE.Group();
    layer2.add(frontCutawayGroup);
    addBox(frontCutawayGroup, BOOTH_W - 0.08, bodyH, 0.05, [0, BASE_Y + bodyH / 2, BOOTH_Z + BOOTH_D / 2 - 0.04], woodSlatOpt, 'accent', 0.26);

    addBox(layer2, BOOTH_W - 0.08, bodyH, 0.05, [0, BASE_Y + bodyH / 2, BOOTH_Z - BOOTH_D / 2 + 0.04], spandekWallOpt, 'shade', 0.26);
    addBox(layer2, 0.05, bodyH, BOOTH_D - 0.12, [BOOTH_W / 2 - 0.04, BASE_Y + bodyH / 2, BOOTH_Z], spandekWallOpt, 'shade', 0.28);
    addBox(layer2, 0.05, bodyH, BOOTH_D * 0.45, [-BOOTH_W / 2 + 0.04, BASE_Y + bodyH / 2, BOOTH_Z + BOOTH_D * 0.24], woodSlatOpt, 'accent', 0.28);

    addBox(layer2, BOOTH_W - 0.14, 0.03, BOOTH_D - 0.14, [0, BASE_Y + 0.42, BOOTH_Z], { color: 0x78716c, roughness: 0.7 }, 'paper', 0.3);
    addBox(layer2, 0.56, 0.28, 0.42, [-0.45, BASE_Y + 0.18, BOOTH_Z + 0.1], { color: 0x38bdf8, roughness: 0.4 }, 'accent', 0.31);
    addBox(layer2, 0.48, 0.22, 0.38, [-0.45, BASE_Y + 0.56, BOOTH_Z + 0.08], { color: 0xd97706, roughness: 0.7 }, 'paper', 0.32);

    const topY = BASE_Y + COUNTER_H;
    addBox(layer2, BOOTH_W + 0.08, 0.045, 0.56, [0, topY, BOOTH_Z + BOOTH_D / 2 - 0.24], { color: 0xb87a4b, roughness: 0.48 }, 'accent', 0.34);
    addBox(layer2, BOOTH_W - 0.04, 0.04, 0.68, [0, topY, BOOTH_Z - BOOTH_D / 2 + 0.34], steelBrushedOpt, 'paper', 0.34);

    const caseW = 0.82, caseH = 0.44, caseD = 0.42;
    const caseX = 0.46;
    const caseZ = BOOTH_Z + BOOTH_D / 2 - 0.24;
    const caseY0 = topY + 0.022;

    const glassMat = new THREE.MeshPhysicalMaterial({
      color: 0xdbeafe,
      roughness: 0.08,
      metalness: 0.05,
      transmission: 0.62,
      transparent: true,
      opacity: 0.45,
      depthWrite: false
    });
    const glassBox = new THREE.Mesh(new THREE.BoxGeometry(caseW, caseH, caseD), glassMat);
    glassBox.position.set(caseX, caseY0 + caseH / 2, caseZ);
    layer2.add(glassBox);
    registerDualMesh(glassBox, glassMat, 'paper', 0.4, null, false);
    addInkOvershootBox(layer2, caseW, caseH, caseD, [caseX, caseY0 + caseH / 2, caseZ], 0.4);

    addBox(layer2, caseW + 0.02, 0.02, caseD + 0.02, [caseX, caseY0 + caseH + 0.01, caseZ], steelBrushedOpt, 'shade', 0.42);
    addBox(layer2, caseW - 0.04, 0.015, caseD - 0.04, [caseX, caseY0 + caseH * 0.48, caseZ], steelBrushedOpt, 'paper', 0.42);

    const trayPositionsY = [caseY0 + 0.025, caseY0 + caseH * 0.48 + 0.02];
    const sausageColors = [0xd9534f, 0xc84b31, 0xe06d53];
    trayPositionsY.forEach((ty, rowIdx) => {
      addBox(layer2, caseW - 0.12, 0.015, caseD - 0.1, [caseX, ty, caseZ], steelBrushedOpt, 'paper', 0.44);
      for (let i = -3; i <= 3; i++) {
        const sx = caseX + i * 0.095;
        addCyl(layer2, 0.026, 0.026, 0.22, [sx, ty + 0.032, caseZ - 0.01], { color: sausageColors[(i + rowIdx + 4) % 3], roughness: 0.35 }, 'accent', 0.46, [Math.PI / 2, 0, 0], 12);
        addCyl(layer2, 0.004, 0.004, 0.31, [sx, ty + 0.032, caseZ + 0.02], { color: 0xe6c79c, roughness: 0.7 }, 'paper', 0.47, [Math.PI / 2, 0, 0], 8);
      }
    });

    const sauceData = [
      { x: -0.78, z: caseZ + 0.06, col: 0xfef9c3 },
      { x: -0.66, z: caseZ + 0.06, col: 0xdc2626 },
      { x: -0.54, z: caseZ + 0.06, col: 0x5c2d16 },
      { x: -0.42, z: caseZ + 0.06, col: 0xfacc15 }
    ];
    for (const sb of sauceData) {
      addCyl(layer2, 0.036, 0.036, 0.16, [sb.x, topY + 0.10, sb.z], { color: sb.col, roughness: 0.35 }, 'accent', 0.48, [0, 0, 0], 14);
      addCyl(layer2, 0.006, 0.032, 0.045, [sb.x, topY + 0.20, sb.z], { color: sb.col, roughness: 0.35 }, 'accent', 0.49, [0, 0, 0], 12);
    }
    addBox(layer2, 0.22, 0.08, 0.14, [-0.14, topY + 0.06, caseZ + 0.04], { color: 0xd6b485, roughness: 0.8 }, 'paper', 0.48);

    const grillX = 0.18;
    const grillZ = BOOTH_Z - BOOTH_D / 2 + 0.34;
    const grillY0 = topY + 0.02;
    const GRILL_W = 0.92, GRILL_D = 0.44, GRILL_H = 0.18;

    addBox(layer3, GRILL_W, GRILL_H, GRILL_D, [grillX, grillY0 + GRILL_H / 2, grillZ], steelBrushedOpt, 'shade', 0.54);
    for (let k = -1.5; k <= 1.5; k += 1) {
      addCyl(layer3, 0.02, 0.02, 0.025, [grillX + k * 0.2, grillY0 + 0.09, grillZ - GRILL_D / 2 - 0.012], { color: 0xef4444, roughness: 0.4 }, 'dark', 0.56, [Math.PI / 2, 0, 0], 12);
    }

    const burnerGlowMats = [];
    for (let b = -1.5; b <= 1.5; b += 1) {
      const bx = grillX + b * 0.21;
      const glowMat = new THREE.MeshStandardMaterial({
        color: 0xff5500,
        emissive: 0xff4500,
        emissiveIntensity: 1.4,
        roughness: 0.4
      });
      burnerGlowMats.push(glowMat);
      const burnerMesh = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.015, GRILL_D - 0.08), glowMat);
      burnerMesh.position.set(bx, grillY0 + GRILL_H + 0.005, grillZ);
      layer3.add(burnerMesh);
      registerDualMesh(burnerMesh, glowMat, 'accent', 0.57, null, true);
    }

    for (let r = -5; r <= 5; r++) {
      addCyl(layer3, 0.005, 0.005, GRILL_D - 0.04, [grillX + r * 0.08, grillY0 + GRILL_H + 0.022, grillZ], { color: 0x1f2937, metalness: 0.8 }, 'dark', 0.58, [Math.PI / 2, 0, 0], 8);
    }

    for (let s = -2.5; s <= 2.5; s += 1) {
      const sx = grillX + s * 0.145;
      const sy = grillY0 + GRILL_H + 0.045;
      addCyl(layer3, 0.028, 0.028, 0.24, [sx, sy, grillZ], { color: 0xb83b27, roughness: 0.32 }, 'accent', 0.6, [Math.PI / 2, 0, 0], 14);
      for (const cz of [-0.06, 0, 0.06]) {
        addCyl(layer3, 0.0295, 0.0295, 0.014, [sx, sy, grillZ + cz], { color: 0x2b140e, roughness: 0.8 }, 'dark', 0.61, [Math.PI / 2, 0, 0], 12);
      }
      addCyl(layer3, 0.004, 0.004, 0.34, [sx, sy, grillZ - 0.02], { color: 0xe6c79c, roughness: 0.7 }, 'paper', 0.61, [Math.PI / 2, 0, 0], 8);
    }

    const lpgX = grillX + 0.25;
    const lpgY = BASE_Y + 0.21;
    addCyl(layer3, 0.13, 0.13, 0.34, [lpgX, lpgY, grillZ + 0.15], { color: 0x4ade80, roughness: 0.45, metalness: 0.2 }, 'shade', 0.55, [0, 0, 0], 18);
    addCyl(layer3, 0.08, 0.08, 0.08, [lpgX, lpgY + 0.20, grillZ + 0.15], { color: 0x22c55e, roughness: 0.45 }, 'shade', 0.56, [0, 0, 0], 16);

    const hoodY = BASE_Y + 1.68;
    addBox(layer3, GRILL_W + 0.16, 0.24, GRILL_D + 0.16, [grillX, hoodY, grillZ], steelBrushedOpt, 'paper', 0.64);
    addBox(layer3, GRILL_W * 0.62, 0.16, GRILL_D * 0.62, [grillX, hoodY + 0.20, grillZ], steelBrushedOpt, 'shade', 0.65);
    addCyl(layer3, 0.09, 0.09, 0.72, [grillX, hoodY + 0.62, grillZ], steelBrushedOpt, 'paper', 0.66, [0, 0, 0], 16);

    const smokeParticles = [];
    const smokeMat = new THREE.MeshBasicMaterial({ color: 0xf8fafc, transparent: true, opacity: 0.36, depthWrite: false });
    for (let i = 0; i < 14; i++) {
      const sp = new THREE.Mesh(new THREE.SphereGeometry(0.035 + (i % 3) * 0.012, 10, 8), smokeMat.clone());
      sp.userData = {
        phase: (i / 14) * Math.PI * 2,
        baseX: grillX + ((i % 5) - 2) * 0.15,
        baseZ: grillZ + ((i % 3) - 1) * 0.08,
        speed: 0.35 + (i % 4) * 0.07
      };
      layer3.add(sp);
      smokeParticles.push(sp);
    }

    const vendorGroup = new THREE.Group();
    vendorGroup.position.set(-0.52, BASE_Y, grillZ + 0.08);
    layer3.add(vendorGroup);

    const skinOpt = { color: 0xf1c29b, roughness: 0.65 };
    const shirtOpt = { color: 0x1e293b, roughness: 0.75 };
    const apronOpt = { color: 0xd95d39, roughness: 0.7 };
    const capOpt = { color: 0xfacc15, roughness: 0.6 };

    addCyl(vendorGroup, 0.055, 0.048, 0.68, [-0.08, 0.34, 0], { color: 0x334155, roughness: 0.8 }, 'dark', 0.62, [0, 0, 0], 12);
    addCyl(vendorGroup, 0.055, 0.048, 0.68, [ 0.08, 0.34, 0], { color: 0x334155, roughness: 0.8 }, 'dark', 0.62, [0, 0, 0], 12);

    const vendorTorso = new THREE.Group();
    vendorTorso.position.set(0, 0.96, 0);
    vendorGroup.add(vendorTorso);

    addCyl(vendorTorso, 0.16, 0.14, 0.54, [0, 0, 0], shirtOpt, 'shade', 0.64, [0, 0, 0], 16);
    addBox(vendorTorso, 0.04, 0.58, 0.25, [0.15, -0.04, 0], apronOpt, 'accent', 0.65);

    const vendorHead = new THREE.Group();
    vendorHead.position.set(0, 0.42, 0);
    vendorTorso.add(vendorHead);
    addSph(vendorHead, 0.135, [0, 0, 0], skinOpt, 'paper', 0.66, [0.95, 1.05, 0.95]);
    addSph(vendorHead, 0.015, [0.125, 0.02, -0.045], { color: 0x1d1b19 }, 'dark', 0.67);
    addSph(vendorHead, 0.015, [0.125, 0.02,  0.045], { color: 0x1d1b19 }, 'dark', 0.67);
    addSph(vendorHead, 0.142, [0, 0.045, 0], capOpt, 'accent', 0.68, [1, 0.72, 1]);
    addBox(vendorHead, 0.14, 0.018, 0.18, [0.13, 0.05, 0], capOpt, 'accent', 0.68, [0, 0, -0.15]);

    const vendorRightArm = new THREE.Group();
    vendorRightArm.position.set(0.04, 0.18, 0.18);
    vendorTorso.add(vendorRightArm);
    addCyl(vendorRightArm, 0.042, 0.036, 0.34, [0.14, -0.06, -0.06], skinOpt, 'paper', 0.66, [0.25, 0, 1.15], 12);
    addBox(vendorRightArm, 0.24, 0.012, 0.018, [0.36, -0.14, -0.10], steelBrushedOpt, 'dark', 0.67, [0, 0.2, -0.15]);
    addCyl(vendorTorso, 0.042, 0.036, 0.34, [0.02, 0.02, -0.19], skinOpt, 'paper', 0.66, [-0.15, 0, 0.15], 12);

    const ROOF_Y = BASE_Y + POST_H;
    const ROOF_W = 2.32, ROOF_D = 1.88, ROOF_SLOPE = 0.14;

    addBox(layer4, ROOF_W - 0.08, 0.06, 0.06, [0, ROOF_Y + 0.06, BOOTH_Z + ROOF_D / 2 - 0.12], steelDarkOpt, 'dark', 0.72);
    addBox(layer4, ROOF_W - 0.08, 0.06, 0.06, [0, ROOF_Y - 0.16, BOOTH_Z - ROOF_D / 2 + 0.12], steelDarkOpt, 'dark', 0.72);
    for (const tx of [-0.95, 0, 0.95]) {
      addBox(layer4, 0.05, 0.06, ROOF_D, [tx, ROOF_Y - 0.05, BOOTH_Z], steelDarkOpt, 'dark', 0.73, [ROOF_SLOPE, 0, 0]);
    }

    addBox(layer4, ROOF_W, 0.045, ROOF_D, [0, ROOF_Y + 0.01, BOOTH_Z], spandekWallOpt, 'shade', 0.76, [ROOF_SLOPE, 0, 0]);
    addBox(layer4, ROOF_W + 0.02, 0.11, 0.03, [0, ROOF_Y + 0.11, BOOTH_Z + ROOF_D / 2 - 0.01], { color: 0xfacc15, roughness: 0.4 }, 'accent', 0.78);

    addBox(layer4, 1.68, 0.38, 0.07, [0, ROOF_Y + 0.34, BOOTH_Z + ROOF_D / 2 - 0.08], {
      map: TEX.sign,
      emissive: 0xffffff,
      emissiveMap: TEX.sign,
      emissiveIntensity: 0.65,
      roughness: 0.3
    }, 'accent', 0.82, [0, 0, 0], true);

    addBox(layer4, 0.04, 0.56, 0.46, [BOOTH_W / 2 + 0.04, BASE_Y + 1.48, BOOTH_Z + BOOTH_D / 2 - 0.25], {
      map: TEX.menu,
      roughness: 0.4
    }, 'paper', 0.8);

    const bulbZ = BOOTH_Z + ROOF_D / 2 - 0.16;
    for (const bx of [-0.75, -0.25, 0.25, 0.75]) {
      addCyl(layer4, 0.005, 0.005, 0.16, [bx, ROOF_Y + 0.02, bulbZ], steelDarkOpt, 'dark', 0.79, [0, 0, 0], 6);
      const bulbMat = new THREE.MeshStandardMaterial({ color: 0xfef08a, emissive: 0xfacc15, emissiveIntensity: 1.6, roughness: 0.2 });
      const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.038, 12, 10), bulbMat);
      bulb.position.set(bx, ROOF_Y - 0.08, bulbZ);
      layer4.add(bulb);
      registerDualMesh(bulb, bulbMat, 'accent', 0.8, 22, true);
    }

    const seatBaseX = -0.58, seatBaseZ = 0.92;
    addCyl(layer4, 0.28, 0.28, 0.035, [seatBaseX, BASE_Y + 0.66, seatBaseZ], { color: 0xb87a4b, roughness: 0.5 }, 'accent', 0.85, [0, 0, 0], 20);
    addCyl(layer4, 0.03, 0.03, 0.64, [seatBaseX, BASE_Y + 0.33, seatBaseZ], steelDarkOpt, 'dark', 0.84, [0, 0, 0], 12);
    addCyl(layer4, 0.18, 0.20, 0.025, [seatBaseX, BASE_Y + 0.012, seatBaseZ], steelDarkOpt, 'dark', 0.83, [0, 0, 0], 16);

    for (const [sx, sz] of [[seatBaseX - 0.42, seatBaseZ - 0.08], [seatBaseX + 0.38, seatBaseZ + 0.18]]) {
      addCyl(layer4, 0.15, 0.15, 0.035, [sx, BASE_Y + 0.44, sz], { color: 0xc28554, roughness: 0.55 }, 'accent', 0.87, [0, 0, 0], 16);
      addCyl(layer4, 0.022, 0.022, 0.43, [sx, BASE_Y + 0.22, sz], steelDarkOpt, 'dark', 0.86, [0, 0, 0], 10);
      addCyl(layer4, 0.12, 0.13, 0.02, [sx, BASE_Y + 0.01, sz], steelDarkOpt, 'dark', 0.85, [0, 0, 0], 14);
    }

    const potX = 0.98, potZ = 0.98;
    addCyl(layer4, 0.15, 0.11, 0.26, [potX, BASE_Y + 0.13, potZ], { color: 0xc26d48, roughness: 0.75 }, 'shade', 0.88, [0, 0, 0], 14);
    addSph(layer4, 0.17, [potX, BASE_Y + 0.34, potZ], { color: 0x4d7c3f, roughness: 0.85 }, 'paper', 0.9, [1, 1.25, 1]);
    addSph(layer4, 0.12, [potX - 0.08, BASE_Y + 0.29, potZ + 0.06], { color: 0x659954, roughness: 0.85 }, 'paper', 0.9);

    const pinDefs = [
      { key: 'paving', layer: layer1, pos: [0.45, 0.05, 0.95] },
      { key: 'drain', layer: layer1, pos: [drainX, 0.05, 0.25] },
      { key: 'etalase', layer: layer2, pos: [caseX, caseY0 + 0.24, caseZ + 0.1] },
      { key: 'saus', layer: layer2, pos: [-0.6, topY + 0.15, caseZ + 0.06] },
      { key: 'grill', layer: layer3, pos: [grillX, grillY0 + GRILL_H + 0.06, grillZ] },
      { key: 'hood', layer: layer3, pos: [grillX - 0.25, hoodY, grillZ] },
      { key: 'neon', layer: layer4, pos: [0.3, ROOF_Y + 0.34, BOOTH_Z + ROOF_D / 2 - 0.08] },
      { key: 'seating', layer: layer4, pos: [seatBaseX, BASE_Y + 0.68, seatBaseZ] },
      { key: 'lpg', layer: layer3, pos: [lpgX, lpgY + 0.05, grillZ + 0.25] }
    ];
    for (const pd of pinDefs) {
      const obj = new THREE.Object3D();
      obj.position.set(...pd.pos);
      pd.layer.add(obj);
      anchors[pd.key] = obj;
    }

    frameHooks.push((elapsedSec) => {
      for (let i = 0; i < burnerGlowMats.length; i++) {
        burnerGlowMats[i].emissiveIntensity = 1.25 + Math.sin(elapsedSec * 5 + i) * 0.25;
      }
      for (const sp of smokeParticles) {
        const cycle = (elapsedSec * sp.userData.speed + sp.userData.phase) % 1;
        const yStart = grillY0 + GRILL_H + 0.06;
        const yEnd = hoodY - 0.04;
        sp.position.y = yStart + cycle * (yEnd - yStart);
        sp.position.x = sp.userData.baseX + Math.sin(elapsedSec * 2.5 + sp.userData.phase) * 0.03;
        sp.position.z = sp.userData.baseZ + Math.cos(elapsedSec * 2.2 + sp.userData.phase) * 0.03;
        sp.scale.setScalar(0.7 + cycle * 0.9);
        sp.material.opacity = state.visualTheme === 'ink' ? 0 : Math.sin(cycle * Math.PI) * 0.34;
      }
      vendorTorso.rotation.y = Math.sin(elapsedSec * 1.8) * 0.08;
      vendorRightArm.rotation.z = Math.sin(elapsedSec * 3.4) * 0.12;
      vendorHead.rotation.z = Math.sin(elapsedSec * 1.5) * 0.04;

      frontCutawayGroup.position.x = -state.cutawayProgress * 1.45;
      frontCutawayGroup.position.z = state.cutawayProgress * 0.25;
    });
  }

  // =========================================================
  // 6. PEMBANGUN SKENARIO 2: RUMAH TIPE 42/60
  // =========================================================
  function buildRumahScenario() {
    resetSceneRegistry();
    const [layer1, layer2, layer3, layer4] = layers;

    const PLOT_W = 6.0, PLOT_L = 10.0;
    const HOUSE_W = 6.0, HOUSE_L = 7.0, HOUSE_Z = -1.1;

    const grassTex = TEX.grass.clone();
    grassTex.repeat.set(3, 5);
    grassTex.needsUpdate = true;

    const stoneTex = TEX.stone.clone();
    stoneTex.repeat.set(6, 1);
    stoneTex.needsUpdate = true;

    const brickTex = TEX.brick.clone();
    brickTex.repeat.set(3, 2);
    brickTex.needsUpdate = true;

    const tileTex = TEX.terracotta.clone();
    tileTex.repeat.set(6, 2);
    tileTex.needsUpdate = true;

    const pavingTex = TEX.paving.clone();
    pavingTex.repeat.set(2, 3);
    pavingTex.needsUpdate = true;

    addBox(layer1, PLOT_W, 0.14, PLOT_L, [0, -0.07, 0], { map: grassTex, roughness: 0.92 }, 'ground', 0.05);
    addBox(layer1, HOUSE_W + 0.16, 0.34, HOUSE_L + 0.16, [0, 0.17, HOUSE_Z], { map: stoneTex, roughness: 0.9 }, 'stone', 0.08);

    const concreteOpt = { color: 0xbab6ae, roughness: 0.85 };
    addBox(layer1, HOUSE_W, 0.22, 0.2, [0, 0.45, HOUSE_Z - HOUSE_L / 2 + 0.1], concreteOpt, 'shade', 0.11);
    addBox(layer1, HOUSE_W, 0.22, 0.2, [0, 0.45, HOUSE_Z + HOUSE_L / 2 - 0.1], concreteOpt, 'shade', 0.11);
    addBox(layer1, 0.2, 0.22, HOUSE_L, [-HOUSE_W / 2 + 0.1, 0.45, HOUSE_Z], concreteOpt, 'shade', 0.11);
    addBox(layer1, 0.2, 0.22, HOUSE_L, [ HOUSE_W / 2 - 0.1, 0.45, HOUSE_Z], concreteOpt, 'shade', 0.11);

    addBox(layer1, HOUSE_W - 0.1, 0.03, HOUSE_L - 0.1, [0, 0.52, HOUSE_Z], { color: 0x2b2b2e, roughness: 0.6 }, 'stone', 0.13);
    addBox(layer1, HOUSE_W - 0.08, 0.1, HOUSE_L - 0.08, [0, 0.585, HOUSE_Z], { color: 0xe6e1d8, roughness: 0.7 }, 'paper', 0.15);

    const floorY = 0.642;
    addBox(layer1, 3.1, 0.015, 4.2, [1.35, floorY, HOUSE_Z + 1.3], { color: 0xf4efe6, roughness: 0.45 }, 'paper', 0.17);
    addBox(layer1, 2.7, 0.015, 3.4, [-1.55, floorY, HOUSE_Z + 1.7], { color: 0xe8d5bc, roughness: 0.6 }, 'shade', 0.17);
    addBox(layer1, 2.7, 0.015, 3.2, [-1.55, floorY, HOUSE_Z - 1.75], { color: 0xe8d5bc, roughness: 0.6 }, 'shade', 0.17);
    addBox(layer1, 3.1, 0.015, 2.5, [1.35, floorY, HOUSE_Z - 2.1], { color: 0xd5e3e8, roughness: 0.5 }, 'shade', 0.17);

    addCadDimLine(
      layer1,
      new THREE.Vector3(-PLOT_W / 2, 0.04, PLOT_L / 2 + 0.65),
      new THREE.Vector3( PLOT_W / 2, 0.04, PLOT_L / 2 + 0.65),
      new THREE.Vector3(0, 0, 1),
      '6.0 m',
      new THREE.Vector3(0, 0.22, 0.35),
      0.24, 1.9, 0.48
    );
    addCadDimLine(
      layer1,
      new THREE.Vector3(PLOT_W / 2 + 0.65, 0.04, -PLOT_L / 2),
      new THREE.Vector3(PLOT_W / 2 + 0.65, 0.04,  PLOT_L / 2),
      new THREE.Vector3(1, 0, 0),
      '10.0 m',
      new THREE.Vector3(0.45, 0.22, 0),
      0.24, 1.9, 0.48
    );
    const lbBadge = makeCadLabelSprite('LB 42 m²', true, 2.0, 0.5);
    lbBadge.position.set(-1.5, 0.72, HOUSE_Z + 0.2);
    layer1.add(lbBadge);

    const WALL_BASE = 0.64, WALL_H = 3.0, WALL_T = 0.15;
    const plasterOpt = { color: 0xf7f4ed, roughness: 0.85 };
    const wallAccentOpt = { color: 0xe6dfd3, roughness: 0.85 };
    const brickOpt = { map: brickTex, roughness: 0.88 };
    const frameOpt = { color: 0x2c2a29, roughness: 0.45, metalness: 0.3 };
    const woodOpt = { color: 0x9c663b, roughness: 0.65 };
    const glassOpt = { color: 0x93c5fd, roughness: 0.12, metalness: 0.15, transparent: true, opacity: 0.58 };

    const colCoords = [
      [-HOUSE_W / 2 + 0.09, HOUSE_Z - HOUSE_L / 2 + 0.09],
      [ HOUSE_W / 2 - 0.09, HOUSE_Z - HOUSE_L / 2 + 0.09],
      [-HOUSE_W / 2 + 0.09, HOUSE_Z + HOUSE_L / 2 - 0.09],
      [ HOUSE_W / 2 - 0.09, HOUSE_Z + HOUSE_L / 2 - 0.09],
      [-HOUSE_W / 2 + 0.09, HOUSE_Z],
      [ HOUSE_W / 2 - 0.09, HOUSE_Z]
    ];
    for (const [cx, cz] of colCoords) {
      addBox(layer2, 0.18, WALL_H, 0.18, [cx, WALL_BASE + WALL_H / 2, cz], concreteOpt, 'shade', 0.25);
    }

    addBox(layer2, HOUSE_W - 0.36, WALL_H, WALL_T, [0, WALL_BASE + WALL_H / 2, HOUSE_Z - HOUSE_L / 2 + 0.08], plasterOpt, 'paper', 0.28);
    addBox(layer2, WALL_T, WALL_H, HOUSE_L * 0.48, [-HOUSE_W / 2 + 0.08, WALL_BASE + WALL_H / 2, HOUSE_Z - HOUSE_L * 0.24], plasterOpt, 'shade', 0.28);
    addBox(layer2, WALL_T * 0.92, WALL_H * 0.68, HOUSE_L * 0.46, [-HOUSE_W / 2 + 0.08, WALL_BASE + (WALL_H * 0.68) / 2, HOUSE_Z + HOUSE_L * 0.23], brickOpt, 'accent', 0.3);
    addBox(layer2, WALL_T, WALL_H * 0.32, HOUSE_L * 0.46, [-HOUSE_W / 2 + 0.08, WALL_BASE + WALL_H * 0.84, HOUSE_Z + HOUSE_L * 0.23], plasterOpt, 'shade', 0.31);

    const rightWallCutaway = new THREE.Group();
    layer2.add(rightWallCutaway);

    const rwX = HOUSE_W / 2 - 0.08;
    addBox(rightWallCutaway, WALL_T, 0.95, HOUSE_L - 0.36, [rwX, WALL_BASE + 0.475, HOUSE_Z], wallAccentOpt, 'shade', 0.32);
    addBox(rightWallCutaway, WALL_T, 0.65, HOUSE_L - 0.36, [rwX, WALL_BASE + WALL_H - 0.325, HOUSE_Z], wallAccentOpt, 'shade', 0.32);
    addBox(rightWallCutaway, WALL_T, 1.4, 1.5, [rwX, WALL_BASE + 1.65, HOUSE_Z - 2.55], wallAccentOpt, 'shade', 0.32);
    addBox(rightWallCutaway, WALL_T, 1.4, 1.5, [rwX, WALL_BASE + 1.65, HOUSE_Z + 2.55], wallAccentOpt, 'shade', 0.32);
    addBox(rightWallCutaway, WALL_T, 1.4, 0.7, [rwX, WALL_BASE + 1.65, HOUSE_Z], wallAccentOpt, 'shade', 0.32);

    for (const wz of [HOUSE_Z - 1.15, HOUSE_Z + 1.15]) {
      addBox(rightWallCutaway, 0.11, 0.06, 1.45, [rwX, WALL_BASE + 0.98, wz], frameOpt, 'stone', 0.35);
      addBox(rightWallCutaway, 0.11, 0.06, 1.45, [rwX, WALL_BASE + 2.32, wz], frameOpt, 'stone', 0.35);
      addBox(rightWallCutaway, 0.11, 1.4, 0.06, [rwX, WALL_BASE + 1.65, wz - 0.7], frameOpt, 'stone', 0.35);
      addBox(rightWallCutaway, 0.11, 1.4, 0.06, [rwX, WALL_BASE + 1.65, wz + 0.7], frameOpt, 'stone', 0.35);
      addBox(rightWallCutaway, 0.08, 1.32, 0.05, [rwX, WALL_BASE + 1.65, wz], frameOpt, 'stone', 0.35);
      addBox(rightWallCutaway, 0.02, 1.3, 1.36, [rwX - 0.02, WALL_BASE + 1.65, wz], glassOpt, 'paper', 0.36, [0, 0, 0], true);
    }

    const fwZ = HOUSE_Z + HOUSE_L / 2 - 0.08;
    addBox(layer2, HOUSE_W - 0.36, 0.65, WALL_T, [0, WALL_BASE + WALL_H - 0.325, fwZ], plasterOpt, 'paper', 0.34);
    addBox(layer2, 0.65, 2.35, WALL_T, [-HOUSE_W / 2 + 0.5, WALL_BASE + 1.175, fwZ], plasterOpt, 'paper', 0.34);
    addBox(layer2, 0.85, 2.35, WALL_T, [0.15, WALL_BASE + 1.175, fwZ], plasterOpt, 'paper', 0.34);
    addBox(layer2, 0.55, 2.35, WALL_T, [HOUSE_W / 2 - 0.45, WALL_BASE + 1.175, fwZ], plasterOpt, 'paper', 0.34);

    const winFX = -1.42;
    addBox(layer2, 1.85, 0.95, WALL_T, [winFX, WALL_BASE + 0.475, fwZ], plasterOpt, 'paper', 0.36);
    addBox(layer2, 1.85, 0.06, 0.11, [winFX, WALL_BASE + 0.98, fwZ], frameOpt, 'stone', 0.37);
    addBox(layer2, 1.85, 0.06, 0.11, [winFX, WALL_BASE + 2.32, fwZ], frameOpt, 'stone', 0.37);
    addBox(layer2, 0.06, 1.4, 0.11, [winFX - 0.9, WALL_BASE + 1.65, fwZ], frameOpt, 'stone', 0.37);
    addBox(layer2, 0.06, 1.4, 0.11, [winFX + 0.9, WALL_BASE + 1.65, fwZ], frameOpt, 'stone', 0.37);
    addBox(layer2, 0.05, 1.32, 0.08, [winFX, WALL_BASE + 1.65, fwZ], frameOpt, 'stone', 0.37);
    addBox(layer2, 1.76, 1.3, 0.02, [winFX, WALL_BASE + 1.65, fwZ - 0.02], glassOpt, 'paper', 0.38, [0, 0, 0], true);

    const doorX = 1.42;
    addBox(layer2, 1.12, 0.06, 0.12, [doorX, WALL_BASE + 2.32, fwZ], frameOpt, 'stone', 0.38);
    addBox(layer2, 0.06, 2.35, 0.12, [doorX - 0.53, WALL_BASE + 1.175, fwZ], frameOpt, 'stone', 0.38);
    addBox(layer2, 0.06, 2.35, 0.12, [doorX + 0.53, WALL_BASE + 1.175, fwZ], frameOpt, 'stone', 0.38);
    addBox(layer2, 1.0, 2.26, 0.06, [doorX, WALL_BASE + 1.13, fwZ - 0.02], woodOpt, 'accent', 0.39);
    addBox(layer2, 0.72, 0.85, 0.08, [doorX, WALL_BASE + 1.65, fwZ - 0.02], { color: 0x87542d, roughness: 0.6 }, 'accent', 0.4);
    addBox(layer2, 0.72, 0.75, 0.08, [doorX, WALL_BASE + 0.65, fwZ - 0.02], { color: 0x87542d, roughness: 0.6 }, 'accent', 0.4);

    const partH = 2.45;
    addBox(layer2, 0.11, partH, HOUSE_L - 0.4, [-0.15, WALL_BASE + partH / 2, HOUSE_Z], { color: 0xede8de, roughness: 0.85 }, 'paper', 0.42);
    addBox(layer2, 2.7, partH, 0.11, [-1.55, WALL_BASE + partH / 2, HOUSE_Z - 0.1], { color: 0xede8de, roughness: 0.85 }, 'paper', 0.42);
    addBox(layer2, 3.0, partH, 0.11, [1.35, WALL_BASE + partH / 2, HOUSE_Z - 0.85], { color: 0xede8de, roughness: 0.85 }, 'paper', 0.42);
    addBox(layer2, 1.9, 0.82, 0.6, [1.8, WALL_BASE + 0.41, HOUSE_Z - HOUSE_L / 2 + 0.5], { color: 0xd6d1c7, roughness: 0.5 }, 'shade', 0.44);
    addBox(layer2, 1.5, 0.45, 1.9, [-1.6, WALL_BASE + 0.225, HOUSE_Z + 1.6], { color: 0xcbd5e1, roughness: 0.8 }, 'shade', 0.44);

    const ROOF_BASE = WALL_BASE + WALL_H;
    const EAVES = 0.55;
    const ROOF_W = HOUSE_W + EAVES * 2;
    const ROOF_L = HOUSE_L + EAVES * 2;
    const PITCH = 0.48;
    const HALF_SPAN = ROOF_W / 2;
    const RIDGE_RISE = Math.tan(PITCH) * HALF_SPAN;
    const SLOPE_LEN = HALF_SPAN / Math.cos(PITCH);

    addBox(layer3, HOUSE_W, 0.18, 0.18, [0, ROOF_BASE + 0.09, HOUSE_Z - HOUSE_L / 2 + 0.09], concreteOpt, 'shade', 0.52);
    addBox(layer3, HOUSE_W, 0.18, 0.18, [0, ROOF_BASE + 0.09, HOUSE_Z + HOUSE_L / 2 - 0.09], concreteOpt, 'shade', 0.52);
    addBox(layer3, 0.18, 0.18, HOUSE_L, [-HOUSE_W / 2 + 0.09, ROOF_BASE + 0.09, HOUSE_Z], concreteOpt, 'shade', 0.52);
    addBox(layer3, 0.18, 0.18, HOUSE_L, [ HOUSE_W / 2 - 0.09, ROOF_BASE + 0.09, HOUSE_Z], concreteOpt, 'shade', 0.52);

    const steelOpt = { color: 0x94a3b8, roughness: 0.35, metalness: 0.65 };
    const trussY0 = ROOF_BASE + 0.22;
    for (let tz = HOUSE_Z - HOUSE_L / 2 + 0.2; tz <= HOUSE_Z + HOUSE_L / 2 - 0.1; tz += 1.32) {
      addBox(layer3, HOUSE_W - 0.1, 0.07, 0.05, [0, trussY0, tz], steelOpt, 'stone', 0.56);
      addBox(layer3, 0.05, RIDGE_RISE - 0.1, 0.05, [0, trussY0 + (RIDGE_RISE - 0.1) / 2, tz], steelOpt, 'stone', 0.57);
      addBox(layer3, 0.04, RIDGE_RISE * 0.72, 0.04, [-1.1, trussY0 + RIDGE_RISE * 0.34, tz], steelOpt, 'stone', 0.58, [0, 0, -0.55]);
      addBox(layer3, 0.04, RIDGE_RISE * 0.72, 0.04, [ 1.1, trussY0 + RIDGE_RISE * 0.34, tz], steelOpt, 'stone', 0.58, [0, 0,  0.55]);
      addBox(layer3, SLOPE_LEN, 0.08, 0.05, [-HALF_SPAN / 2, trussY0 + RIDGE_RISE / 2, tz], steelOpt, 'stone', 0.59, [0, 0, PITCH]);
      addBox(layer3, SLOPE_LEN, 0.08, 0.05, [ HALF_SPAN / 2, trussY0 + RIDGE_RISE / 2, tz], steelOpt, 'stone', 0.59, [0, 0, -PITCH]);
    }

    const tileOpt1 = { map: tileTex, roughness: 0.72 };
    const tileOpt2 = { color: 0xb85235, roughness: 0.75 };
    const fasciaOpt = { color: 0xf8f5ee, roughness: 0.7 };

    const roofCenterY = trussY0 + RIDGE_RISE / 2 + 0.07;
    addBox(layer3, SLOPE_LEN + 0.08, 0.05, ROOF_L, [-HALF_SPAN / 2, roofCenterY, HOUSE_Z], tileOpt1, 'accent', 0.64, [0, 0, PITCH]);
    addBox(layer3, SLOPE_LEN + 0.08, 0.05, ROOF_L, [ HALF_SPAN / 2, roofCenterY, HOUSE_Z], tileOpt1, 'accent', 0.64, [0, 0, -PITCH]);

    for (let r = 0; r < 6; r++) {
      const frac = (r + 0.5) / 6;
      const dx = HALF_SPAN * frac;
      const dy = RIDGE_RISE * (1 - frac);
      addBox(layer3, 0.56, 0.045, ROOF_L + 0.04, [-dx, trussY0 + dy + 0.11, HOUSE_Z], r % 2 === 0 ? tileOpt1 : tileOpt2, 'accent', 0.66, [0, 0, PITCH + 0.04]);
      addBox(layer3, 0.56, 0.045, ROOF_L + 0.04, [ dx, trussY0 + dy + 0.11, HOUSE_Z], r % 2 === 0 ? tileOpt1 : tileOpt2, 'accent', 0.66, [0, 0, -PITCH - 0.04]);
    }

    addBox(layer3, 0.28, 0.16, ROOF_L + 0.1, [0, trussY0 + RIDGE_RISE + 0.12, HOUSE_Z], { color: 0xa6462b, roughness: 0.65 }, 'accent', 0.68);
    addBox(layer3, 0.06, 0.24, ROOF_L + 0.06, [-HALF_SPAN, trussY0 - 0.04, HOUSE_Z], fasciaOpt, 'paper', 0.68);
    addBox(layer3, 0.06, 0.24, ROOF_L + 0.06, [ HALF_SPAN, trussY0 - 0.04, HOUSE_Z], fasciaOpt, 'paper', 0.68);

    const frontYardZ0 = HOUSE_Z + HOUSE_L / 2;
    addBox(layer4, 2.7, 0.22, 1.1, [1.35, 0.11, frontYardZ0 + 0.55], { color: 0xe6e0d4, roughness: 0.6 }, 'paper', 0.74);
    addBox(layer4, 1.6, 0.11, 0.35, [1.4, 0.055, frontYardZ0 + 1.25], { color: 0xd4cec2, roughness: 0.7 }, 'shade', 0.75);

    const cpW = 2.75;
    const cpL = PLOT_L / 2 - frontYardZ0 - 0.15;
    const cpZ = frontYardZ0 + cpL / 2 + 0.05;
    addBox(layer4, cpW, 0.06, cpL, [-PLOT_W / 2 + cpW / 2 + 0.12, 0.03, cpZ], { map: pavingTex, roughness: 0.85 }, 'shade', 0.76);

    const carX = -PLOT_W / 2 + cpW / 2 + 0.12;
    const carMat = { color: 0xf8fafc, roughness: 0.35, metalness: 0.2 };
    addBox(layer4, 1.48, 0.46, 2.15, [carX, 0.34, cpZ], carMat, 'paper', 0.8);
    addBox(layer4, 1.32, 0.38, 1.15, [carX, 0.74, cpZ - 0.12], carMat, 'paper', 0.82);
    addBox(layer4, 1.34, 0.3, 1.17, [carX, 0.73, cpZ - 0.12], glassOpt, 'stone', 0.83);

    addBox(layer4, 0.12, 0.55, PLOT_L, [-PLOT_W / 2 + 0.06, 0.275, 0], plasterOpt, 'shade', 0.85);
    addBox(layer4, 0.12, 0.55, PLOT_L, [ PLOT_W / 2 - 0.06, 0.275, 0], plasterOpt, 'shade', 0.85);

    const treeX = 2.25, treeZ = 4.25;
    addBox(layer4, 0.14, 1.15, 0.14, [treeX, 0.575, treeZ], woodOpt, 'stone', 0.86);
    const foliageOpt1 = { color: 0x628c54, roughness: 0.85 };
    const foliageOpt2 = { color: 0x76a366, roughness: 0.85 };
    for (const [fx, fy, fz, rad, opt] of [
      [treeX, 1.35, treeZ, 0.62, foliageOpt1],
      [treeX - 0.32, 1.18, treeZ + 0.2, 0.46, foliageOpt2],
      [treeX + 0.28, 1.22, treeZ - 0.18, 0.42, foliageOpt2]
    ]) {
      const m = new THREE.Mesh(
        new THREE.DodecahedronGeometry(rad, 0),
        new THREE.MeshStandardMaterial({ polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1, ...opt })
      );
      m.position.set(fx, fy, fz);
      layer4.add(m);
      registerDualMesh(m, m.material, 'ground', 0.9, 18, false);
    }

    const pinDefs = [
      { key: 'sloof', layer: layer1, pos: [2.2, 0.5, HOUSE_Z + 2.8] },
      { key: 'lantai', layer: layer1, pos: [-1.4, 0.66, HOUSE_Z + 1.5] },
      { key: 'kusen', layer: layer2, pos: [2.8, 1.8, HOUSE_Z + 1.15] },
      { key: 'bata', layer: layer2, pos: [-2.8, 1.6, HOUSE_Z + 1.4] },
      { key: 'genteng', layer: layer3, pos: [1.4, trussY0 + RIDGE_RISE * 0.55, HOUSE_Z + 0.6] },
      { key: 'truss', layer: layer3, pos: [-1.2, trussY0 + 0.25, HOUSE_Z + 2.4] },
      { key: 'carport', layer: layer4, pos: [carX, 0.85, cpZ] },
      { key: 'teras', layer: layer4, pos: [1.4, 0.3, frontYardZ0 + 0.7] },
      { key: 'interior', layer: layer2, pos: [1.5, WALL_BASE + 0.8, HOUSE_Z - 1.5] }
    ];
    for (const pd of pinDefs) {
      const obj = new THREE.Object3D();
      obj.position.set(...pd.pos);
      pd.layer.add(obj);
      anchors[pd.key] = obj;
    }

    frameHooks.push(() => {
      rightWallCutaway.position.x = state.cutawayProgress * 1.65;
    });
  }

  // =========================================================
  // 7. PEMBANGUN SKENARIO KUSTOM / CERITA MIKRO (JSON)
  // =========================================================
  const SAMPLE_CUSTOM_JSON = {
    mode: 'budget',
    panelTitle: 'Skenario Kustom: Booth Kopi Keliling',
    kicker: 'BOOTH KOPI ESPRESSO · LT 4,0 M²',
    unitNote: 'Lahan 2,0 × 2,0 m (4,0 m²)',
    budgets: [
      { val: 12, title: 'Rp 12 Jt', sub: 'Gerobak' },
      { val: 20, title: 'Rp 20 Jt', sub: 'Booth Mini' },
      { val: 35, title: 'Rp 35 Jt', sub: 'Kios' }
    ],
    defaultBudget: 20,
    objects: [
      { layer: 1, type: 'box', size: [2.0, 0.08, 2.0], pos: [0, 0, 0], color: '#bdb7ad', pin: 'tapak' },
      { layer: 2, type: 'box', size: [1.4, 0.85, 0.9], pos: [0, 0.46, -0.2], color: '#8b5a2b', pin: 'meja' },
      { layer: 3, type: 'box', size: [0.45, 0.42, 0.38], pos: [0.25, 1.1, -0.2], color: '#d4d4d8', pin: 'mesin' },
      { layer: 3, type: 'cyl', size: [0.11, 0.11, 0.35], pos: [-0.35, 1.06, -0.2], color: '#38bdf8', pin: 'grinder' },
      { layer: 4, type: 'box', size: [1.8, 0.06, 1.4], pos: [0, 2.05, -0.15], color: '#facc15', rot: [0.12, 0, 0], pin: 'kanopi' }
    ],
    segments: [
      { shortBtn: '1. Tapak', headline: '1. Lantai & Titik Jual', shortSpec: 'Sewa & lantai kerja 2×2m', pct: 0.15, narration: 'Titik jual strategis dua kali dua meter siap digunakan.', pins: [{ key: 'tapak', text: 'TAPAK 2×2M', dx: 55, dy: -35, primary: true }] },
      { shortBtn: '2. Booth', headline: '2. Meja Bar Kayu', shortSpec: 'Meja bar & rak penyimpanan', pct: 0.30, narration: 'Meja bar kayu kokoh menopang peralatan seduh kopi.', pins: [{ key: 'meja', text: 'MEJA BAR KAYU', dx: 60, dy: -35, primary: true }] },
      { shortBtn: '3. Mesin', headline: '3. Mesin Espresso & Grinder', shortSpec: 'Mesin 15 bar & grinder elektrik', pct: 0.33, narration: 'Mesin espresso dan grinder menjadi jantung kualitas rasa kopi.', pins: [{ key: 'mesin', text: 'MESIN ESPRESSO', dx: 62, dy: -32, primary: true }, { key: 'grinder', text: 'GRINDER', dx: -58, dy: -30, primary: false }] },
      { shortBtn: '4. Kanopi', headline: '4. Kanopi & Branding', shortSpec: 'Atap pelindung & papan menu', pct: 0.12, narration: 'Kanopi kuning cerah menarik perhatian pelanggan dari jauh.', pins: [{ key: 'kanopi', text: 'KANOPI KUNING', dx: 55, dy: -35, primary: true }] },
      { shortBtn: '5. Bahan', headline: '5. Biji Kopi & Rekap Modal', shortSpec: 'Stok biji arabika, susu & cup', pct: 0.10, narration: 'Stok biji kopi dan bahan baku lengkap siap melayani pelanggan.', pins: [{ key: 'mesin', text: 'SIAP SEDUH', dx: 60, dy: 10, primary: true }] }
    ]
  };

  function buildCustomScenario(cfg) {
    resetSceneRegistry();
    const objects = Array.isArray(cfg.objects) ? cfg.objects : [];
    objects.forEach((obj, idx) => {
      const lIdx = Math.max(0, Math.min(3, (Number(obj.layer) || 1) - 1));
      const parent = layers[lIdx];
      const pos = obj.pos || [0, 0.5, 0];
      const rot = obj.rot || [0, 0, 0];
      const col = obj.color || '#d95d39';
      const glow = Boolean(obj.glowNight);
      const order = 0.1 + (idx / Math.max(1, objects.length)) * 0.8;

      if (obj.type === 'cyl') {
        const [rT, rB, h] = obj.size || [0.2, 0.2, 0.5];
        addCyl(parent, rT, rB, h, pos, { color: col, roughness: 0.5 }, 'accent', order, rot, 18, glow);
      } else if (obj.type === 'sph') {
        const r = Array.isArray(obj.size) ? obj.size[0] : (obj.size || 0.25);
        addSph(parent, r, pos, { color: col, roughness: 0.5 }, 'paper', order, [1, 1, 1], glow);
      } else {
        const [w, h, d] = obj.size || [1, 0.5, 1];
        addBox(parent, w, h, d, pos, { color: col, roughness: 0.55 }, lIdx === 0 ? 'shade' : 'paper', order, rot, glow);
      }

      if (obj.pin) {
        const anc = new THREE.Object3D();
        anc.position.set(pos[0], pos[1], pos[2]);
        parent.add(anc);
        anchors[obj.pin] = anc;
      }
    });
  }

  // =========================================================
  // 8. SINKRONISASI UI, RAB / CERITA, CHECKLIST & KARAOKE
  // =========================================================
  function rebuildScenarioControlUI() {
    const scen = SCENARIOS[state.scenarioKey];
    const isStory = scen.mode !== 'budget';

    document.getElementById('panelScenarioTitle').textContent = scen.panelTitle;
    document.getElementById('atmKicker').textContent = scen.kicker;
    document.getElementById('panelPerUnitNote').textContent = scen.unitNote;
    document.getElementById('panelScaleLabel').textContent = isStory
      ? 'Target Durasi Video Vertikal'
      : 'Skala Anggaran / RAB Dinamis';
    document.getElementById('panelBreakdownTitle').textContent = isStory
      ? 'Alur Waktu & Atmosfer (5 Babak)'
      : 'Rincian 5 Pos Anggaran';
    document.getElementById('chkHeaderTitle').textContent = isStory
      ? 'RINGKASAN ALUR 5 BABAK'
      : 'REKAP 5 POS ANGGARAN';

    const budGroup = document.getElementById('budgetGroup');
    budGroup.innerHTML = scen.budgets
      .map((b) => {
        const act = b.val === state.budgetJuta;
        return `
          <button data-budget="${b.val}" class="bud-btn py-1.5 px-2 rounded-xl ${
            act ? 'bg-[#facc15] text-[#1d1b19] border-[#facc15]' : 'bg-[#292521] text-[#d6cfc4] border-[#3d3731]'
          } border text-center cursor-pointer transition">
            <div class="mono text-[10.5px] font-extrabold">${b.title}</div>
            <div class="text-[9px] opacity-85">${b.sub}</div>
          </button>
        `;
      })
      .join('');

    budGroup.querySelectorAll('.bud-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        state.budgetJuta = Number(btn.dataset.budget);
        if (isStory) {
          state.segDuration = Math.max(4.0, state.budgetJuta / scen.segments.length);
        }
        rebuildScenarioControlUI();
        updateAllRabUI();
      });
    });

    const segGroup = document.getElementById('segBtnGroup');
    segGroup.innerHTML = scen.segments
      .map((s, idx) => {
        const act = idx === state.segIdx;
        return `
          <button data-seg="${idx}" class="seg-btn py-1.5 px-1 rounded-xl ${
            act
              ? 'bg-[#facc15] text-[#1d1b19] font-extrabold border-[#facc15]'
              : 'bg-[#292521] text-[#d6cfc4] font-bold border-[#3d3731]'
          } text-[9.5px] leading-tight border cursor-pointer">
            ${s.shortBtn}
          </button>
        `;
      })
      .join('');

    segGroup.querySelectorAll('.seg-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        selectSegment(Number(btn.dataset.seg), true);
      });
    });
  }

  function updateAllRabUI() {
    const scen = SCENARIOS[state.scenarioKey];
    const seg = scen.segments[state.segIdx];
    const b = state.budgetJuta;
    const isStory = scen.mode !== 'budget';

    if (isStory) {
      const timeBadge = seg.timeLabel || `BABAK ${state.segIdx + 1}`;
      document.getElementById('statusBudgetPill').textContent = timeBadge;
      document.getElementById('panelTotalBudget').textContent = `${b} Detik`;
      document.getElementById('chkTotalBadge').textContent = `TOTAL ${b} DETIK`;
      document.getElementById('atmPctBadge').textContent = timeBadge;
    } else {
      document.getElementById('statusBudgetPill').textContent = fmtRupiahJt(b);
      document.getElementById('panelTotalBudget').textContent = fmtRupiahJt(b);
      document.getElementById('chkTotalBadge').textContent = `TOTAL ${fmtRupiahJt(b)}`;
      const pctInt = Math.round(seg.pct * 100);
      document.getElementById('atmPctBadge').textContent = `${pctInt}% · ${fmtRupiahJt(b * seg.pct)}`;
    }

    const panelRows = document.getElementById('panelRabRows');
    panelRows.innerHTML = scen.segments
      .map((s, idx) => {
        const isAct = idx === state.segIdx;
        const rightText = isStory
          ? (s.timeLabel || `${Math.round(b * s.pct)}s`)
          : fmtRupiahJt(b * s.pct);
        const leftText = isStory
          ? s.headline
          : `${s.headline} (${Math.round(s.pct * 100)}%)`;

        return `
          <div class="flex justify-between items-center py-0.5 ${isAct ? 'bg-white/10 rounded px-1.5 font-bold text-[#facc15]' : 'text-[#c9c1b6]'}">
            <span class="truncate pr-2">${leftText}</span>
            <span class="mono font-bold shrink-0">${rightText}</span>
          </div>
        `;
      })
      .join('');
  }

  function renderChecklistCard(progress01) {
    const scen = SCENARIOS[state.scenarioKey]; const isLast = state.segIdx === scen.segments.length - 1;
    if (isLast !== lastRecap) { elChecklist.classList.toggle('visible', isLast); lastRecap = isLast; }
    if (!isLast) return;
    const b = state.budgetJuta; const isStory = scen.mode !== 'budget';
    const totTxt = isStory ? `TOTAL ${b} DETIK` : `TOTAL ${fmtRupiahJt(b)}`;
    if (totTxt !== lastChkTotal) { elChkTotal.textContent = totTxt; lastChkTotal = totTxt; }
    const activeRow = Math.min(scen.segments.length - 1, Math.floor(progress01 * scen.segments.length));
    const html = scen.segments.map((sg, idx) => {
      const cleanName = String(sg.headline || '').replace(/^\d+\.\s*/, '');
      const rightBadge = isStory ? (sg.timeLabel || `${Math.round(b * (sg.pct || 0.2))} Detik`) : `${Math.round((sg.pct || 0.2) * 100)}% · ${fmtRupiahJt(b * (sg.pct || 0.2))}`;
      return `<div class="chk-row ${idx === activeRow ? 'active' : ''}"><div class="flex items-center gap-1.5 min-w-0"><span class="chk-num">${idx + 1}</span><span class="truncate">${cleanName}</span></div><span class="mono shrink-0">${rightBadge}</span></div>`;
    }).join('');
    if (html !== lastChkRows) { elChkRows.innerHTML = html; lastChkRows = html; }
  }
  function renderKaraokeSubtitle(narrationText, progress01) {
    const words = String(narrationText || '').trim().split(/\s+/).filter(Boolean);
    if (!words.length) { if (lastSub !== '') { elSubBand.innerHTML = ''; lastSub = ''; } return; }
    const activeIdx = state.voiceOn && state.speechWordIdx >= 0 ? Math.min(words.length - 1, state.speechWordIdx) : Math.min(words.length - 1, Math.floor(progress01 * words.length));
    const start = Math.floor(activeIdx / 4) * 4;
    const html = `<div class="sub-line">${words.slice(start, start + 4).map((w, i) => `<span class="sub-pill ${start + i === activeIdx ? 'active' : ''}">${w}</span>`).join('')}</div>`;
    if (html !== lastSub) { elSubBand.innerHTML = html; lastSub = html; }
  }
  function resolvePinCollisions(items, minY, maxY) {
    const sorted = items.slice().sort((a, b) => a.ly - b.ly);
    for (let pass = 0; pass < 3; pass++) {
      for (let i = 0; i < sorted.length; i++) for (let j = i + 1; j < sorted.length; j++) {
        const a = sorted[i], b = sorted[j];
        if (Math.abs(a.lx - b.lx) < 104 && Math.abs(a.ly - b.ly) < 28) {
          const push = (28 - Math.abs(a.ly - b.ly)) * 0.55;
          a.ly = Math.max(minY, a.ly - push); b.ly = Math.min(maxY, b.ly + push);
        }
      }
    }
    return sorted;
  }
  const projVec = new THREE.Vector3();
  function updateMultiPins() {
    const scen = SCENARIOS[state.scenarioKey]; const seg = scen.segments[state.segIdx]; const pins = seg.pins || [];
    if (!pins.length) { if (lastPinSvg) { elPinSvg.innerHTML = ''; lastPinSvg = ''; } if (lastPinHtml) { elPinHtml.innerHTML = ''; lastPinHtml = ''; } return; }
    const svgW = 410, svgH = 729, minTopY = state.segIdx === scen.segments.length - 1 ? 268 : 118, maxBotY = 615;
    const isBp = state.visualTheme === 'blueprint', strokeCol = isBp ? '#38bdf8' : '#1d1b19', dotFill = isBp ? '#38bdf8' : '#facc15', raw = [];
    pins.forEach((pn) => {
      const anc = anchors[pn.key]; if (!anc) return; anc.getWorldPosition(projVec); projVec.project(camera);
      const ax = Math.max(26, Math.min(svgW - 26, (projVec.x * 0.5 + 0.5) * svgW)), ay = Math.max(minTopY, Math.min(maxBotY, (-projVec.y * 0.5 + 0.5) * svgH));
      raw.push({ ax, ay, lx: Math.max(58, Math.min(svgW - 58, ax + (pn.dx || 55))), ly: Math.max(minTopY, Math.min(maxBotY, ay + (pn.dy || -35))), text: pn.text, primary: pn.primary });
    });
    let sm = '', hm = '';
    resolvePinCollisions(raw, minTopY, maxBotY).forEach((q) => {
      sm += `<polyline fill="none" stroke="${strokeCol}" stroke-width="1.8" points="${q.ax.toFixed(1)},${q.ay.toFixed(1)} ${((q.ax + q.lx) * 0.5).toFixed(1)},${q.ly.toFixed(1)} ${q.lx.toFixed(1)},${q.ly.toFixed(1)}" /><circle cx="${q.ax.toFixed(1)}" cy="${q.ay.toFixed(1)}" r="6" fill="rgba(56, 189, 248, 0.32)" stroke="${strokeCol}" stroke-width="1.3" /><circle cx="${q.ax.toFixed(1)}" cy="${q.ay.toFixed(1)}" r="3" fill="${dotFill}" stroke="${strokeCol}" stroke-width="1.3" />`;
      hm += `<div class="comp-pin ${q.primary ? '' : 'secondary'}" style="left:${((q.lx / svgW) * 100).toFixed(2)}%; top:${((q.ly / svgH) * 100).toFixed(2)}%;">${q.text}</div>`;
    });
    if (sm !== lastPinSvg) { elPinSvg.innerHTML = sm; lastPinSvg = sm; }
    if (hm !== lastPinHtml) { elPinHtml.innerHTML = hm; lastPinHtml = hm; }
  }

  // =========================================================
  // 10. NARASI SUARA (id-ID) & KONTROL SEGMEN
  // =========================================================
  let fallbackEndTimer = null;

  function speakIndonesian(text, segIndexAtStart) {
    if (fallbackEndTimer) {
      clearTimeout(fallbackEndTimer);
      fallbackEndTimer = null;
    }
    state.speechWordIdx = -1;

    const safeText = String(text || '').trim();
    if (!safeText || !state.voiceOn || !('speechSynthesis' in window)) return;
    try {
      window.speechSynthesis.cancel();
      const utter = new SpeechSynthesisUtterance(safeText);
      utter.lang = 'id-ID';
      utter.rate = 1.03;

      utter.onboundary = (ev) => {
        if (ev.name === 'word') {
          const spokenSoFar = safeText.slice(0, ev.charIndex).trim();
          state.speechWordIdx = spokenSoFar ? spokenSoFar.split(/\s+/).length : 0;
        }
      };

      const advanceAfterSpeech = () => {
        if (state.playing && state.voiceOn && state.segIdx === segIndexAtStart) {
          const totalSegs = SCENARIOS[state.scenarioKey].segments.length;
          selectSegment((state.segIdx + 1) % totalSegs, true);
        }
      };

      utter.onend = () => {
        if (fallbackEndTimer) clearTimeout(fallbackEndTimer);
        fallbackEndTimer = setTimeout(advanceAfterSpeech, 420);
      };

      window.speechSynthesis.speak(utter);

      const wordCount = safeText.split(/\s+/).length;
      const safeMs = Math.max(5500, wordCount * 680 + 1800);
      fallbackEndTimer = setTimeout(advanceAfterSpeech, safeMs);
    } catch (e) {}
  }

  function parseSmartTags(rawText) {
    const out = { text: String(rawText || ''), phase: null, cam: null, explodeAuto: null, pins: [], glowBoost: null };
    const re = /\{\{([^}]+)\}\}/g;
    let m;
    while ((m = re.exec(out.text)) !== null) {
      const tok = m[1].trim();
      const parts = tok.split(':');
      const key = (parts[0] || '').toUpperCase();
      const val = (parts[1] || '').toUpperCase();
      const arg = parts.slice(2).join(':').replace(/^["']|["']$/g, '').trim();
      if (key === 'WAKTU') {
        const map = { PAGI: 'pagi', SIANG: 'siang', SORE: 'sore', MALAM: 'malam_lampu', REKAP: 'rekap' };
        if (map[val]) out.phase = map[val];
      } else if (key === 'LAMPU') {
        out.glowBoost = (val === 'ON' ? 1.5 : 0.0);
      } else if (key === 'BEDAH') {
        out.explodeAuto = (val === 'LAPIS' ? 0.45 : val === 'ATAP' ? 0.28 : 0.0);
      } else if (key === 'SHOT') {
        const cams = {
          UTUH_DEPAN:  { pos: [4.2, 3.6, 8.2], target: [0, 0.85, 0], zoom: 1.04 },
          ATAS_SERONG: { pos: [5.6, 5.4, 7.6], target: [0, 0.7, 0], zoom: 0.98 },
          GESER_KIRI:  { pos: [-2.8, 3.2, 7.8], target: [-0.9, 0.85, 0.2], zoom: 1.18 },
          GESER_KANAN: { pos: [5.2, 3.4, 7.2], target: [0.9, 0.85, 0.2], zoom: 1.15 },
          MUNDUR_UTUH: { pos: [5.8, 4.8, 8.8], target: [0, 0.85, 0], zoom: 0.92 }
        };
        if (cams[val]) out.cam = cams[val];
      } else if (key === 'PIN' && arg) {
        out.pins.push({ key: val === 'DUKUNG' ? 'carport' : 'utama', text: arg, dx: val === 'DUKUNG' ? 54 : -48, dy: val === 'DUKUNG' ? -22 : -34, primary: val !== 'DUKUNG' });
      }
    }
    out.text = out.text.replace(re, '').replace(/\s{2,}/g, ' ').trim();
    return out;
  }

  function selectSegment(idx, shouldSpeak = true) {
    const scen = SCENARIOS[state.scenarioKey]; state.segIdx = idx; state.segElapsed = 0; state.speechWordIdx = -1; state.manualExplode = null;
    const seg = scen.segments[idx], smart = parseSmartTags(seg.smartTags || seg.narration || '');
    const pk = smart.phase || seg.phase || (idx === scen.segments.length - 1 ? 'rekap' : idx === scen.segments.length - 2 ? 'malam_lampu' : idx === 2 ? 'sore' : idx === 1 ? 'siang' : 'pagi');
    const ph = LIGHT_PHASES[pk] || LIGHT_PHASES.pagi;
    state.atmo = ph.atmo; state.glowT = ph.glow; state.skyT.set(ph.sky); state.sunPosT.set(...ph.sunPos); state.sunColT.set(ph.sunCol); state.sunIntT = ph.sunInt; state.hSkyT.set(ph.hSky); state.hGndT.set(ph.hGnd); state.hIntT = ph.hInt;
    stageBox.classList.toggle('night-ui', pk === 'malam_lampu' || pk === 'rekap');
    document.getElementById('segProgressText').textContent = `Babak ${idx + 1} / ${scen.segments.length}`;
    document.getElementById('statusSegPill').textContent = `BABAK ${idx + 1}/${scen.segments.length}`;
    document.getElementById('atmHeadline').textContent = seg.headline || '';
    document.getElementById('atmSpecShort').textContent = seg.shortSpec || '';
    if (seg.theme) applyVisualTheme(seg.theme);
    state.rainActive = Boolean(seg.rain);
    document.querySelectorAll('.seg-btn').forEach((btn, i) => {
      const act = i === idx;
      btn.className = `seg-btn py-1.5 px-1 rounded-xl text-[9.5px] leading-tight border cursor-pointer ${act ? 'bg-[#facc15] text-[#1d1b19] font-extrabold border-[#facc15]' : 'bg-[#292521] text-[#d6cfc4] font-bold border-[#3d3731]'}`;
    });
    updateAllRabUI();
    const c = smart.cam || seg.cam || { pos: [7, 5.5, 7], target: [0, 1, 0], zoom: 1.0 };
    if (smart.glowBoost !== null) state.glowT = smart.glowBoost;
    st.goal.pos.set(...c.pos); st.goal.target.set(...c.target); st.goal.zoom = c.zoom; state.camAnimating = true;
    if (shouldSpeak) speakIndonesian(smart.text || seg.narration || seg.headline || '', idx);
  }
  function applyVisualTheme(theme) {
    state.visualTheme = theme; const isHyb = theme === 'hybrid', isSh = theme === 'shaded', isInk = theme === 'ink', isBp = theme === 'blueprint';
    stageBox.classList.toggle('ink-mode', isInk); stageBox.classList.toggle('blueprint-mode', isBp);
    if (isInk || isBp) stageBox.style.background = '';
    const mk = (on, bp) => `py-1.5 px-1 rounded-xl text-[10px] border cursor-pointer ${on ? (bp ? 'bg-[#38bdf8] text-[#091526] font-extrabold border-[#38bdf8]' : 'bg-[#facc15] text-[#1d1b19] font-extrabold border-[#facc15]') : (bp ? 'bg-[#292521] text-[#38bdf8] font-bold border-[#3d3731]' : 'bg-[#292521] text-[#d6cfc4] font-bold border-[#3d3731]')}`;
    document.getElementById('btnModeHybrid').className = mk(isHyb, false);
    document.getElementById('btnModeShaded').className = mk(isSh, false);
    document.getElementById('btnModeInk').className = mk(isInk, false);
    document.getElementById('btnModeBlueprint').className = mk(isBp, true);
    const inkSliderBox = document.getElementById('inkSliderBox'); inkSliderBox.classList.toggle('hidden', !isInk); inkSliderBox.classList.toggle('flex', isInk);
    dualMeshes.forEach((m) => {
      const u = m.userData; m.material = isInk ? u.inkMat : isBp ? u.blueprintMat : u.shadedMat;
      if (u.bpLines) u.bpLines.visible = isBp && !state.overshoot;
      if (u.edge) { u.edge.material.color.setHex(0x1d1b19); u.edge.material.opacity = isHyb ? 0.65 : 0.23; u.edge.visible = isSh || ((isHyb || isInk) && !state.overshoot); }
      if (u.overEdge) { u.overEdge.material.color.setHex(isBp ? (u.glowNight ? 0xfef08a : 0x38bdf8) : 0x1d1b19); u.overEdge.material.opacity = isBp ? 0.92 : 0.72; u.overEdge.visible = state.overshoot && (isHyb || isBp || (isInk && !u.hasBoxOvershoot)); }
    });
    cadLineMats.forEach((lm) => lm.color.setHex(isInk ? 0x1d1b19 : isBp ? 0x38bdf8 : 0xd95d39));
    cadSprites.forEach((sp) => { sp.material.map = isInk ? sp.userData.inkTex : sp.userData.shadedTex; sp.material.needsUpdate = true; });
    lastPinSvg = ''; lastPinHtml = ''; updateInkDrawVisibility();
  }
  function updateInkDrawVisibility() {
    const p = state.inkDrawProgress, isInk = state.visualTheme === 'ink';
    inkLinesList.forEach((ln) => { ln.visible = isInk && state.overshoot && p >= (ln.userData.drawOrder || 0); });
    dualMeshes.forEach((m) => {
      const u = m.userData; m.visible = !isInk || p >= (u.drawOrder || 0) * 0.95;
      if (isInk) { if (u.edge) u.edge.visible = m.visible && !state.overshoot; if (u.overEdge) u.overEdge.visible = m.visible && state.overshoot && !u.hasBoxOvershoot; }
    });
  }

  // =========================================================
  // 12. PERGANTIAN SKENARIO & EVENT HANDLER
  // =========================================================
  function switchScenario(key, customPayload = null) {
    state.scenarioKey = key;
    const scen = SCENARIOS[key];
    state.budgetJuta = scen.defaultBudget;
    state.segDuration = scen.mode === 'story' ? Math.max(4.0, scen.defaultBudget / scen.segments.length) : 5.5;
    st.grow[0] = 1; st.grow[1] = 0; st.grow[2] = 0; st.grow[3] = 0;
    lastSub = ''; lastChkTotal = ''; lastChkRows = ''; lastPinSvg = ''; lastPinHtml = '';
    state.manualExplode = null;
    state.currentExplode = 0;
    state.cutawayProgress = 0;
    state.rainActive = false;

    const sb = scen.shadowBound || 6.0;
    dirLight.shadow.camera.left = -sb;
    dirLight.shadow.camera.right = sb;
    dirLight.shadow.camera.top = sb;
    dirLight.shadow.camera.bottom = -sb;
    dirLight.shadow.camera.updateProjectionMatrix();
    updateCameraFrustum();
    atmoGroup.scale.setScalar((scen.frustumSize || 8.4) / 8.4);

    document.querySelectorAll('.scen-btn').forEach((btn) => {
      const act = btn.dataset.scen === key;
      const isStoryBtn = btn.dataset.scen === 'pasar_hujan' || btn.dataset.scen === 'hayalan';
      btn.classList.toggle('bg-[#facc15]', act);
      btn.classList.toggle('text-[#1d1b19]', act);
      btn.classList.toggle('border-[#facc15]', act);
      btn.classList.toggle('font-extrabold', act);
      btn.classList.toggle('bg-[#292521]', !act);
      btn.classList.toggle('text-[#d6cfc4]', !act && !isStoryBtn);
      btn.classList.toggle('text-[#38bdf8]', !act && isStoryBtn);
      btn.classList.toggle('border-[#3d3731]', !act);
    });

    if (key === 'warung') {
      buildWarungScenario();
    } else if (key === 'rumah') {
      buildRumahScenario();
    } else if (key === 'pasar_hujan') {
      buildCustomScenario(PASAR_HUJAN_PRESET);
    } else if (key === 'hayalan') {
      buildCustomScenario(HAYALAN_PRESET);
    } else if (key === 'rumah45') {
      buildCustomScenario(RUMAH_45_PRESET);
    } else if (key === 'custom' && customPayload) {
      buildCustomScenario(customPayload);
    }

    document.getElementById('btnToggleCustom').className = `py-2 px-1 rounded-xl text-[10px] border cursor-pointer ${key === 'custom' ? 'bg-[#facc15] text-[#1d1b19] font-extrabold border-[#facc15]' : 'bg-[#292521] text-[#facc15] font-bold border-[#3d3731]'}`;
    const firstTheme = scen.segments[0]?.theme || state.visualTheme || 'hybrid';
    applyVisualTheme(firstTheme);
    rebuildScenarioControlUI();
    selectSegment(0, state.voiceOn);
  }

  document.querySelectorAll('.scen-btn').forEach((btn) => {
    btn.addEventListener('click', () => switchScenario(btn.dataset.scen));
  });

  document.getElementById('btnToggleCustom').addEventListener('click', () => {
    document.getElementById('customBuilderBox').classList.toggle('hidden');
  });

  document.getElementById('btnLoadSampleJson').addEventListener('click', () => {
    document.getElementById('customJsonInput').value = JSON.stringify(SAMPLE_CUSTOM_JSON, null, 2);
    document.getElementById('customStatusMsg').textContent = 'Contoh JSON RAB siap dirender!';
  });

  document.getElementById('btnLoadSampleStory').addEventListener('click', () => { document.getElementById('customJsonInput').value = JSON.stringify(PASAR_HUJAN_PRESET, null, 2); document.getElementById('customStatusMsg').textContent = 'Contoh Cerita siap dirender!'; });
  document.getElementById('btnLoadSampleHayalan').addEventListener('click', () => { document.getElementById('customJsonInput').value = JSON.stringify(HAYALAN_PRESET, null, 2); document.getElementById('customStatusMsg').textContent = 'Contoh Hayalan siap dirender!'; });
  document.getElementById('btnLoadSampleBudget').addEventListener('click', () => { document.getElementById('customJsonInput').value = JSON.stringify(WARUNG_PRESET, null, 2); document.getElementById('customStatusMsg').textContent = 'Contoh Warung siap dirender!'; });

  document.getElementById('btnApplyCustom').addEventListener('click', () => {
    const raw = document.getElementById('customJsonInput').value.trim();
    const statusEl = document.getElementById('customStatusMsg');
    if (!raw) {
      statusEl.textContent = 'Isi JSON terlebih dahulu atau klik Contoh Cerita / RAB.';
      return;
    }
    try {
      const parsed = JSON.parse(raw);
      if (!parsed || !Array.isArray(parsed.objects) || !parsed.objects.length || !Array.isArray(parsed.segments) || !parsed.segments.length) throw new Error('JSON wajib punya objects[] & segments[].');
      SCENARIOS.custom = {
        id: 'custom',
        mode: parsed.mode || 'budget',
        panelTitle: parsed.panelTitle || 'Skenario Kustom',
        kicker: parsed.kicker || 'SKENARIO KUSTOM · 3D ISOMETRIK',
        unitNote: parsed.unitNote || 'Skala Parametrik',
        frustumSize: parsed.frustumSize || 7.2,
        shadowBound: parsed.shadowBound || 4.8,
        explodeStepY: parsed.explodeStepY || [0, 0.55, 1.15, 1.85],
        budgets: parsed.budgets || [
          { val: 10, title: 'Rp 10 Jt', sub: 'Paket A' },
          { val: 20, title: 'Rp 20 Jt', sub: 'Paket B' },
          { val: 35, title: 'Rp 35 Jt', sub: 'Paket C' }
        ],
        defaultBudget: parsed.defaultBudget || 20,
        segments: (parsed.segments || SAMPLE_CUSTOM_JSON.segments).map((s, idx) => ({
          shortBtn: s.shortBtn || `${idx + 1}. Tahap`,
          timeLabel: s.timeLabel || null,
          phase: s.phase || null,
          theme: s.theme || null,
          rain: Boolean(s.rain),
          headline: s.headline || `${idx + 1}. Tahap Skenario`,
          shortSpec: s.shortSpec || 'Detail komponen 3D',
          pct: typeof s.pct === 'number' ? s.pct : 0.2,
          narration: s.narration || s.headline || 'Tahap berikutnya.',
          cam: s.cam || { pos: [5.5, 4.4, 5.5], target: [0, 0.9, 0], zoom: idx === 4 ? 0.92 : 1.12 },
          explodeAuto: s.explodeAuto !== undefined ? s.explodeAuto : idx === 4 ? 0.55 : 0.0,
          cutaway: Boolean(s.cutaway),
          pins: s.pins || []
        }))
      };
      switchScenario('custom', parsed);
      statusEl.textContent = 'Berhasil memuat skenario kustom!';
    } catch (err) {
      statusEl.textContent = `Format JSON tidak valid: ${err.message}`;
    }
  });

  document.getElementById('btnModeShaded').addEventListener('click', () => applyVisualTheme('shaded'));
  document.getElementById('btnModeInk').addEventListener('click', () => applyVisualTheme('ink'));
  document.getElementById('btnModeHybrid').addEventListener('click', () => applyVisualTheme('hybrid'));
  document.getElementById('btnModeBlueprint').addEventListener('click', () => applyVisualTheme('blueprint'));
  document.getElementById('btnOvershoot').addEventListener('click', (e) => { state.overshoot = !state.overshoot; e.target.textContent = `Overshoot: ${state.overshoot ? 'On' : 'Off'}`; e.target.className = `py-1.5 px-2 rounded-xl text-[10px] border cursor-pointer ${state.overshoot ? 'bg-[#facc15] text-[#1d1b19] font-extrabold border-[#facc15]' : 'bg-[#292521] text-[#d6cfc4] font-bold border-[#3d3731]'}`; applyVisualTheme(state.visualTheme); });

  document.getElementById('btnSafeZone').addEventListener('click', (e) => {
    state.safeZone = !state.safeZone;
    document.getElementById('safeZoneOverlay').classList.toggle('visible', state.safeZone);
    e.target.classList.toggle('bg-[#facc15]', state.safeZone);
    e.target.classList.toggle('text-[#1d1b19]', state.safeZone);
  });

  const inkDrawSlider = document.getElementById('inkDrawSlider');
  const inkDrawVal = document.getElementById('inkDrawVal');
  inkDrawSlider.addEventListener('input', (e) => {
    const v = Number(e.target.value);
    state.inkDrawProgress = v / 100;
    inkDrawVal.textContent = `${v}%`;
    updateInkDrawVisibility();
  });

  const explodeSlider = document.getElementById('explodeSlider');
  const explodeVal = document.getElementById('explodeVal');
  explodeSlider.addEventListener('input', (e) => {
    const v = Number(e.target.value);
    state.manualExplode = v / 100;
    explodeVal.textContent = `${v}%`;
  });

  document.getElementById('btnAutoExplode').addEventListener('click', () => {
    state.manualExplode = null;
  });

  document.getElementById('btnPlayPause').addEventListener('click', (e) => {
    state.playing = !state.playing;
    e.target.textContent = state.playing ? '⏸ Pause Alur' : '▶ Play Alur';
    if (!state.playing && 'speechSynthesis' in window) {
      window.speechSynthesis.cancel();
    } else if (state.playing && state.voiceOn) {
      speakIndonesian(SCENARIOS[state.scenarioKey].segments[state.segIdx].narration, state.segIdx);
    }
  });

  document.getElementById('btnVoice').addEventListener('click', (e) => {
    state.voiceOn = !state.voiceOn;
    e.target.textContent = state.voiceOn ? '🔊 Suara ID: On' : '🔇 Suara ID: Off';
    e.target.classList.toggle('bg-[#facc15]', state.voiceOn);
    e.target.classList.toggle('text-[#1d1b19]', state.voiceOn);
    if (state.voiceOn) {
      speakIndonesian(SCENARIOS[state.scenarioKey].segments[state.segIdx].narration, state.segIdx);
    } else if ('speechSynthesis' in window) {
      window.speechSynthesis.cancel();
    }
  });
  document.getElementById('btnResetFlow').addEventListener('click', () => selectSegment(0, state.voiceOn));

  document.getElementById('btnResetCam').addEventListener('click', () => {
    const seg = SCENARIOS[state.scenarioKey].segments[state.segIdx];
    const camCfg = seg.cam || { pos: [6.2, 4.9, 6.4], target: [0, 0.5, 0], zoom: 1.08 };
    st.goal.pos.set(...camCfg.pos);
    st.goal.target.set(...camCfg.target);
    st.goal.zoom = camCfg.zoom;
    state.camAnimating = true;
  });

  // =========================================================
  // 13. LOOP ANIMASI 60 FPS (KAMERA, HUJAN, CUTAWAY, PIN)
  // =========================================================
  let lastTime = performance.now();
  function animate(now) {
    const dt = Math.min(0.05, (now - lastTime) / 1000);
    lastTime = now;
    const elapsedSec = now / 1000;

    const scen = SCENARIOS[state.scenarioKey];
    const seg = scen.segments[state.segIdx];

    if (state.playing) {
      state.segElapsed += dt;
      if (!state.voiceOn && state.segElapsed >= state.segDuration) {
        selectSegment((state.segIdx + 1) % scen.segments.length, false);
      }
    }

    const progress01 = Math.min(1, state.segElapsed / state.segDuration);
    renderKaraokeSubtitle(parseSmartTags(seg.narration || '').text, progress01);
    renderChecklistCard(progress01);

    const lerpK = 1 - Math.exp(-dt * 4.8);
    if (state.camAnimating) {
      camera.position.lerp(st.goal.pos, lerpK);
      controls.target.lerp(st.goal.target, lerpK);
      camera.zoom += (st.goal.zoom - camera.zoom) * lerpK;
      camera.updateProjectionMatrix();
    }
    controls.update();

    // Pertumbuhan 4 Lapisan
    layers.forEach((grp, idx) => {
      const targetGrow = idx <= state.segIdx ? 1.0 : 0.001;
      st.grow[idx] += (targetGrow - st.grow[idx]) * (1 - Math.exp(-dt * 6.8));
      const g = st.grow[idx];
      grp.visible = g > 0.02;
      grp.scale.y = Math.max(0.001, g);
    });

    // Cahaya 4 Waktu, Glow Malam & Partikel Atmosfer
    state.skyC.lerp(state.skyT, lerpK);
    dirLight.position.lerp(state.sunPosT, lerpK); dirLight.color.lerp(state.sunColT, lerpK); dirLight.intensity += (state.sunIntT - dirLight.intensity) * lerpK;
    hemiLight.color.lerp(state.hSkyT, lerpK); hemiLight.groundColor.lerp(state.hGndT, lerpK); hemiLight.intensity += (state.hIntT - hemiLight.intensity) * lerpK;
    fillLight.intensity += ((state.atmo === 'night' ? 0.16 : 0.44) - fillLight.intensity) * lerpK;
    if (state.visualTheme === 'hybrid' || state.visualTheme === 'shaded') stageBox.style.background = '#' + state.skyC.getHexString();
    state.glowC += (state.glowT - state.glowC) * lerpK;
    dualMeshes.forEach((m) => {
      const u = m.userData; if (!u.glowNight) return;
      if (u.shadedMat.emissiveMap) { u.shadedMat.emissiveIntensity = u.baseEmissiveIntensity * 0.55 + state.glowC * 0.85; }
      else if (u.baseEmissiveIntensity > 0) { u.shadedMat.emissiveIntensity = u.baseEmissiveIntensity * 0.45 + state.glowC * 0.95; }
      else { u.shadedMat.emissive.setHex(0xffc94d); u.shadedMat.emissiveIntensity = state.glowC * 1.15; }
    });
    glowLights.forEach((pl) => { pl.intensity = (state.visualTheme === 'hybrid' || state.visualTheme === 'shaded') ? state.glowC * 2.1 : 0; });
    stepParticles(dt, elapsedSec);

    // Explode Lapisan
    const targetExplode = state.manualExplode !== null ? state.manualExplode : (seg.explodeAuto || 0);
    state.currentExplode += (targetExplode - state.currentExplode) * lerpK;

    if (state.manualExplode === null) {
      const pct = Math.round(state.currentExplode * 100);
      explodeSlider.value = String(pct);
      explodeVal.textContent = `${pct}%`;
    }

    const stepY = scen.explodeStepY || [0, 0.72, 1.48, 2.25];
    layers.forEach((grp, idx) => {
      grp.position.y = state.currentExplode * (stepY[idx] || 0);
    });

    // Sliding Cutaway
    const targetCutaway = seg.cutaway ? 1.0 : 0.0;
    state.cutawayProgress += (targetCutaway - state.cutawayProgress) * lerpK;

    for (const hook of frameHooks) {
      hook(elapsedSec);
    }

    updateMultiPins();
    renderer.render(scene, camera);
    requestAnimationFrame(animate);
  }

  switchScenario('warung');
  state.skyC.copy(state.skyT);
  requestAnimationFrame(animate);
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
  <title>AAPE 3D Isometrik Studio — Unified ATM Explainer Engine v2.1</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600;700;800;900&family=JetBrains+Mono:wght@600;700;800&display=swap" rel="stylesheet" />

  <script type="importmap">
    {
      "imports": {
        "three": "https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js",
        "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"
      }
    }
  </script>

  <style>
    * {
      box-sizing: border-box;
      -webkit-tap-highlight-color: transparent;
    }

    body {
      margin: 0;
      padding: 14px;
      min-height: 100dvh;
      background: #121110;
      color: #f3eee4;
      font-family: 'Inter', system-ui, -apple-system, sans-serif;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .mono {
      font-family: 'JetBrains Mono', ui-monospace, monospace;
    }

    .studio-shell {
      width: 100%;
      max-width: 1000px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 16px;
    }

    @media (min-width: 900px) {
      .studio-shell {
        flex-direction: row;
        align-items: stretch;
        gap: 22px;
      }
    }

    /* Panggung Potret 9:16 (Shaded / Ink Paper / Blueprint Malam) */
    .stage-9-16 {
      position: relative;
      width: 100%;
      max-width: 410px;
      aspect-ratio: 9/16;
      border-radius: 22px;
      overflow: hidden;
      border: 2px solid #2e2a26;
      background: #e6dfd3;
      box-shadow: 0 28px 65px rgba(0, 0, 0, 0.78);
      touch-action: none;
      flex-shrink: 0;
      transition: background 0.45s ease, border-color 0.35s ease;
    }

    .stage-9-16.ink-mode {
      background: #f3eee4;
      border-color: #1d1b19;
    }

    .stage-9-16.blueprint-mode {
      background: radial-gradient(circle at 50% 35%, #132c4e 0%, #091526 100%);
      border-color: #38bdf8;
    }

    #glMount, #glMount canvas {
      position: absolute;
      inset: 0;
      width: 100% !important;
      height: 100% !important;
      display: block;
    }

    #pinSvg {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: 9;
    }

    /* 1. Borderless Top-Left Editorial Header */
    .atm-header {
      position: absolute;
      top: 14px;
      left: 14px;
      width: 64%;
      z-index: 15;
      pointer-events: none;
      color: #1d1b19;
    }

    .atm-kicker {
      font-family: 'JetBrains Mono', monospace;
      font-size: 9.5px;
      font-weight: 800;
      letter-spacing: 0.04em;
      text-transform: uppercase;
      color: #b84422;
      line-height: 1.2;
      text-shadow: 0 1px 0 rgba(255, 255, 255, 0.65);
      transition: color 0.3s ease;
    }

    .ink-mode .atm-kicker {
      color: #1d1b19;
    }

    .blueprint-mode .atm-kicker {
      color: #38bdf8;
      text-shadow: none;
    }

    .atm-headline {
      font-size: 17px;
      font-weight: 900;
      line-height: 1.12;
      letter-spacing: -0.025em;
      color: #181614;
      margin-top: 2px;
      text-shadow: 0 1px 0 rgba(255, 255, 255, 0.7);
      transition: color 0.3s ease;
    }

    .blueprint-mode .atm-headline {
      color: #f0f9ff;
      text-shadow: 0 2px 10px rgba(56, 189, 248, 0.35);
    }

    .atm-subspec {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      margin-top: 5px;
      background: rgba(255, 252, 247, 0.86);
      backdrop-filter: blur(6px);
      border: 1.5px solid #1d1b19;
      border-radius: 7px;
      padding: 2.5px 7px;
      font-size: 10px;
      font-weight: 700;
      color: #1d1b19;
      box-shadow: 2px 2px 0 rgba(29, 27, 25, 0.16);
      transition: all 0.3s ease;
    }

    .blueprint-mode .atm-subspec {
      background: rgba(11, 25, 44, 0.88);
      border-color: #38bdf8;
      color: #e0f2fe;
      box-shadow: 2px 2px 0 rgba(56, 189, 248, 0.25);
    }
    .night-ui .atm-kicker { color: #facc15; text-shadow: 0 1px 4px rgba(0, 0, 0, 0.65); }
    .night-ui .atm-headline { color: #f8fafc; text-shadow: 0 1px 4px rgba(0, 0, 0, 0.65); }
    .ink-mode.night-ui .atm-kicker { color: #1d1b19; text-shadow: none; }
    .ink-mode.night-ui .atm-headline { color: #181614; text-shadow: 0 1px 0 rgba(255, 255, 255, 0.7); }

    /* 2. Top-Right Status Capsule */
    .atm-status-wrap {
      position: absolute;
      top: 14px;
      right: 12px;
      z-index: 15;
      display: flex;
      flex-direction: column;
      align-items: flex-end;
      gap: 4px;
      pointer-events: none;
    }

    .atm-pill-dark {
      background: #181614;
      color: #facc15;
      border: 1.5px solid #181614;
      border-radius: 999px;
      padding: 3px 9px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 9.5px;
      font-weight: 800;
      letter-spacing: 0.03em;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.18);
    }

    .blueprint-mode .atm-pill-dark {
      background: #0f294a;
      color: #38bdf8;
      border-color: #38bdf8;
    }

    .atm-pill-light {
      background: rgba(255, 252, 247, 0.92);
      color: #1d1b19;
      border: 1.5px solid #1d1b19;
      border-radius: 999px;
      padding: 2px 8px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 9px;
      font-weight: 800;
    }

    .blueprint-mode .atm-pill-light {
      background: rgba(11, 25, 44, 0.9);
      color: #fef08a;
      border-color: #38bdf8;
    }

    /* 3. Floating 3D Component Pins */
    #pinHtmlLayer {
      position: absolute;
      inset: 0;
      z-index: 11;
      pointer-events: none;
    }

    .comp-pin {
      position: absolute;
      transform: translate(-50%, -50%);
      background: #facc15;
      color: #1d1b19;
      border: 1.5px solid #1d1b19;
      border-radius: 6px;
      padding: 2.5px 7px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 9.5px;
      font-weight: 800;
      letter-spacing: 0.02em;
      white-space: nowrap;
      box-shadow: 2px 2px 0 #1d1b19;
      transition: opacity 0.2s ease, transform 0.15s ease;
    }

    .comp-pin.secondary {
      background: #fffdf8;
      color: #1d1b19;
    }

    .blueprint-mode .comp-pin {
      background: #0f294a;
      color: #7dd3fc;
      border-color: #38bdf8;
      box-shadow: 2px 2px 0 #38bdf8;
    }

    .blueprint-mode .comp-pin.secondary {
      background: #091526;
      color: #fef08a;
      border-color: #fef08a;
      box-shadow: 2px 2px 0 #fef08a;
    }

    /* 4. Segmen 5 Closing Checklist Card (1 - 5 Sequential Highlight) */
    .checklist-card {
      position: absolute;
      top: 84px;
      left: 12px;
      right: 12px;
      z-index: 14;
      background: rgba(255, 252, 247, 0.96);
      backdrop-filter: blur(8px);
      color: #1d1b19;
      border: 2px solid #1d1b19;
      border-radius: 14px;
      padding: 8px 10px;
      box-shadow: 4px 4px 0 #1d1b19;
      pointer-events: none;
      display: none;
    }

    .blueprint-mode .checklist-card {
      background: rgba(11, 25, 44, 0.94);
      color: #e0f2fe;
      border-color: #38bdf8;
      box-shadow: 4px 4px 0 #38bdf8;
    }

    .checklist-card.visible {
      display: block;
      animation: popIn 0.24s cubic-bezier(0.2, 0.9, 0.3, 1);
    }

    @keyframes popIn {
      from { opacity: 0; transform: translateY(-8px) scale(0.97); }
      to { opacity: 1; transform: translateY(0) scale(1); }
    }

    .chk-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      padding: 3.5px 6px;
      border-radius: 7px;
      font-size: 10.5px;
      font-weight: 700;
      transition: background-color 0.15s ease, transform 0.15s ease;
    }

    .chk-row.active {
      background: #facc15;
      color: #1d1b19;
      font-weight: 800;
      box-shadow: 1.5px 1.5px 0 #1d1b19;
      transform: scale(1.015);
    }

    .blueprint-mode .chk-row.active {
      background: #38bdf8;
      color: #091526;
      box-shadow: 1.5px 1.5px 0 #fef08a;
    }

    .chk-num {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 16px;
      height: 16px;
      border-radius: 4px;
      background: #1d1b19;
      color: #facc15;
      font-family: 'JetBrains Mono', monospace;
      font-size: 9.5px;
      font-weight: 800;
      flex-shrink: 0;
    }

    /* 5. Bottom 1-Line Karaoke Subtitle (Safe-Zone 9:16) */
    .subtitle-band {
      position: absolute;
      left: 10px;
      right: 10px;
      bottom: 30px;
      z-index: 15;
      display: flex;
      justify-content: center;
      pointer-events: none;
    }

    .sub-line {
      display: inline-flex;
      flex-wrap: nowrap;
      align-items: center;
      justify-content: center;
      gap: 4px;
      background: rgba(20, 18, 16, 0.93);
      border: 1.5px solid rgba(255, 255, 255, 0.16);
      border-radius: 11px;
      padding: 5px 7px;
      box-shadow: 0 8px 20px rgba(0, 0, 0, 0.32);
      max-width: 100%;
    }

    .sub-pill {
      color: #f7f3eb;
      border-radius: 6px;
      padding: 2.5px 6px;
      font-size: 13.5px;
      font-weight: 800;
      line-height: 1.15;
      letter-spacing: -0.01em;
      white-space: nowrap;
      transition: transform 0.1s ease, background-color 0.1s ease, color 0.1s ease;
    }

    .sub-pill.active {
      background: #facc15;
      color: #1d1b19;
      transform: scale(1.06);
      box-shadow: 1.5px 1.5px 0 #1d1b19;
    }

    /* 6. Safe-Zone 9:16 Overlay */
    .safe-zone-overlay {
      position: absolute;
      inset: 0;
      z-index: 16;
      pointer-events: none;
      display: none;
    }
    .safe-zone-overlay.visible {
      display: block;
    }
    .sz-top {
      position: absolute;
      top: 0; left: 0; right: 0; height: 11%;
      border-bottom: 1.5px dashed #0284c7;
      background: rgba(2, 132, 199, 0.08);
    }
    .sz-cam-limit {
      position: absolute;
      top: 64%; left: 0; right: 0;
      border-top: 1.5px dashed #dc2626;
    }
    .sz-sub-area {
      position: absolute;
      top: 82%; bottom: 3%; left: 3%; right: 3%;
      border: 2px dashed #eab308;
      background: rgba(250, 204, 21, 0.1);
      border-radius: 10px;
    }

    /* Panel Kontrol Eksternal */
    .control-panel {
      width: 100%;
      max-width: 410px;
      background: #1b1917;
      border: 1.5px solid #2e2a26;
      border-radius: 22px;
      padding: 15px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 10px;
    }

    @media (min-width: 900px) {
      .control-panel {
        max-width: 470px;
      }
    }

    input[type="range"] {
      accent-color: #d95d39;
    }
  </style>
</head>
<body>

<main class="studio-shell">
  <!-- Panggung Potret 9:16 -->
  <section class="stage-9-16" id="stageBox" aria-label="Viewport 3D Isometrik 9:16">
    <div id="glMount"></div>
    <svg id="pinSvg" viewBox="0 0 410 729" preserveAspectRatio="none"></svg>
    <div id="pinHtmlLayer"></div>

    <!-- Top-Left Borderless Editorial Header -->
    <header class="atm-header">
      <div class="atm-kicker" id="atmKicker">WARUNG SOSIS BAKAR · LT 7,5 M²</div>
      <h1 class="atm-headline" id="atmHeadline">1. Tapak &amp; Lahan Usaha</h1>
      <div class="atm-subspec" id="atmSubspec">
        <span class="mono font-extrabold text-[#b84422]" id="atmPctBadge">16% · Rp 4,0 Jt</span>
        <span class="truncate max-w-[155px]" id="atmSpecShort">Paving blok &amp; drainase</span>
      </div>
    </header>

    <!-- Top-Right Status Capsule -->
    <div class="atm-status-wrap">
      <div class="atm-pill-dark" id="statusSegPill">BABAK 1/5</div>
      <div class="atm-pill-light" id="statusBudgetPill">Rp 25,0 Jt</div>
    </div>

    <!-- Segmen 5 Closing Checklist Card -->
    <aside class="checklist-card" id="checklistCard">
      <div class="flex items-center justify-between mb-1.5 pb-1 border-b border-current/15">
        <span class="mono text-[9.5px] font-extrabold uppercase tracking-wider text-[#b84422]" id="chkHeaderTitle">
          REKAP 5 POS ANGGARAN
        </span>
        <span class="mono text-[10.5px] font-black bg-[#1d1b19] text-[#facc15] px-2 py-0.5 rounded" id="chkTotalBadge">
          TOTAL Rp 25,0 Jt
        </span>
      </div>
      <div class="space-y-1" id="checklistRows"></div>
    </aside>

    <!-- Safe-Zone 9:16 Guide -->
    <div class="safe-zone-overlay" id="safeZoneOverlay">
      <div class="sz-top"><span class="mono text-[8.5px] font-bold bg-sky-500 text-black px-1.5 py-0.5 rounded-br">HEADER &lt; 11%</span></div>
      <div class="sz-cam-limit"><span class="mono float-right text-[8.5px] font-bold bg-red-600 text-white px-1.5 py-0.5 rounded-bl">BATAS SUBJEK y &lt; 0.64</span></div>
      <div class="sz-sub-area"><span class="mono ml-2 mt-1 inline-block text-[8.5px] font-extrabold bg-[#facc15] text-black px-1.5 py-0.5 rounded">ZONA AMAN SUBTITLE 1 BARIS</span></div>
    </div>

    <!-- Bottom 1-Line Karaoke Subtitle -->
    <div class="subtitle-band" id="subtitleBand"></div>
  </section>

  <!-- Panel Kontrol Produksi -->
  <aside class="control-panel">
    <div class="space-y-2">
      <div class="flex items-center justify-between gap-2">
        <div>
          <span class="mono text-[9.5px] font-extrabold uppercase tracking-wider text-[#facc15]">Unified AAPE Engine · ATM v2.1</span>
          <h2 class="text-sm font-extrabold text-[#f7f3eb]" id="panelScenarioTitle">Skenario 1: Warung Sosis Bakar</h2>
        </div>
        <button id="btnResetCam" class="px-2.5 py-1.5 rounded-lg bg-[#292521] hover:bg-[#36302b] text-[10.5px] font-bold text-[#e6dfd5] border border-[#3d3731] cursor-pointer">
          Reset Kamera
        </button>
      </div>

      <!-- Pilihan Skenario (5 Tombol) -->
      <div class="grid grid-cols-3 sm:grid-cols-5 gap-1.5" id="scenarioSwitchGroup">
        <button data-scen="warung" class="scen-btn py-2 px-1 rounded-xl bg-[#facc15] text-[#1d1b19] font-extrabold text-[10px] border border-[#facc15] cursor-pointer">1. Warung</button>
        <button data-scen="rumah" class="scen-btn py-2 px-1 rounded-xl bg-[#292521] text-[#d6cfc4] font-bold text-[10px] border border-[#3d3731] cursor-pointer">2. Rumah 42</button>
        <button data-scen="pasar_hujan" class="scen-btn py-2 px-1 rounded-xl bg-[#292521] text-[#38bdf8] font-bold text-[10px] border border-[#3d3731] cursor-pointer">3. Cerita</button>
        <button data-scen="hayalan" class="scen-btn py-2 px-1 rounded-xl bg-[#292521] text-[#38bdf8] font-bold text-[10px] border border-[#3d3731] cursor-pointer">4. Hayalan</button>
        <button id="btnToggleCustom" class="py-2 px-1 rounded-xl bg-[#292521] text-[#facc15] font-bold text-[10px] border border-[#3d3731] cursor-pointer">+ JSON</button>
      </div>
    </div>
    <!-- Editor Skenario Kustom (JSON / Instruksi) -->
    <div id="customBuilderBox" class="hidden bg-[#141210] rounded-xl p-2.5 border border-[#facc15]/40 space-y-2">
      <div class="flex items-center justify-between">
        <span class="mono text-[10px] font-bold text-[#facc15]">Editor Skenario Kustom (JSON / Instruksi)</span>
        <div class="flex flex-wrap gap-1.5">
          <button id="btnLoadSampleStory" class="mono text-[9px] underline text-[#38bdf8] cursor-pointer">Cerita</button>
          <button id="btnLoadSampleHayalan" class="mono text-[9px] underline text-[#38bdf8] cursor-pointer">Hayalan</button>
          <button id="btnLoadSampleBudget" class="mono text-[9px] underline text-[#facc15] cursor-pointer">Warung</button>
          <button id="btnLoadSampleJson" class="mono text-[9px] underline text-[#d6cfc4] cursor-pointer">Contoh RAB</button>
        </div>
      </div>
      <textarea id="customJsonInput" rows="5" class="w-full bg-[#1f1c19] text-[#f3eee4] mono text-[10px] p-2 rounded-lg border border-[#35302a] focus:outline-none focus:border-[#facc15]" placeholder="Tempel JSON skenario di sini..."></textarea>
      <div class="flex items-center justify-between gap-2">
        <span id="customStatusMsg" class="text-[10px] text-[#b8afa3] truncate">Mendukung mode RAB &amp; Cerita Mikro.</span>
        <button id="btnApplyCustom" class="px-3 py-1.5 rounded-lg bg-[#facc15] text-[#1d1b19] font-extrabold text-[10.5px] cursor-pointer shrink-0">
          Render Skenario
        </button>
      </div>
    </div>

    <!-- Preset Skala Anggaran / Durasi Cerita -->
    <div>
      <div class="flex items-center justify-between mb-1">
        <span class="text-[10.5px] font-bold text-[#b8afa3]" id="panelScaleLabel">Skala Anggaran / RAB Dinamis</span>
        <span class="mono text-[10px] text-[#facc15]" id="panelPerUnitNote">LT 7,5 m²</span>
      </div>
      <div class="grid grid-cols-3 gap-1.5" id="budgetGroup"></div>
    </div>

    <!-- Navigasi 5 Segmen -->
    <div class="space-y-1">
      <div class="flex items-center justify-between">
        <span class="text-[10.5px] font-bold text-[#b8afa3]">5 Babak Alur Bedah &amp; Orbit Kamera</span>
        <span class="mono text-[10px] text-[#facc15]" id="segProgressText">Babak 1 / 5</span>
      </div>
      <div class="grid grid-cols-5 gap-1.5" id="segBtnGroup"></div>
    </div>

    <!-- Rincian 5 Pos / Alur Cerita -->
    <div class="bg-[#141210] rounded-xl p-2.5 border border-[#2e2a26] space-y-1 text-[10.5px]">
      <div class="flex items-center justify-between pb-1 border-b border-white/10">
        <span class="font-bold text-[#d6cfc4]" id="panelBreakdownTitle">Rincian 5 Pos Anggaran</span>
        <span class="mono font-extrabold text-[#facc15]" id="panelTotalBudget">Rp 25,0 Jt</span>
      </div>
      <div id="panelRabRows" class="space-y-0.5"></div>
    </div>

    <!-- Kontrol Mode Visual (4 Tombol: Shaded, Ink Paper, Blueprint, Safe-Zone) & Explode -->
    <div class="space-y-2">
      <div class="grid grid-cols-4 gap-1.5">
        <button id="btnModeHybrid" class="py-1.5 px-1 rounded-xl bg-[#facc15] text-[#1d1b19] font-extrabold text-[10px] border border-[#facc15] cursor-pointer">Hybrid</button>
        <button id="btnModeShaded" class="py-1.5 px-1 rounded-xl bg-[#292521] text-[#d6cfc4] font-bold text-[10px] border border-[#3d3731] cursor-pointer">Shaded</button>
        <button id="btnModeInk" class="py-1.5 px-1 rounded-xl bg-[#292521] text-[#d6cfc4] font-bold text-[10px] border border-[#3d3731] cursor-pointer">Ink Paper</button>
        <button id="btnModeBlueprint" class="py-1.5 px-1 rounded-xl bg-[#292521] text-[#38bdf8] font-bold text-[10px] border border-[#3d3731] cursor-pointer">Blueprint</button>
      </div>
      <div class="grid grid-cols-2 gap-1.5">
        <button id="btnOvershoot" class="py-1.5 px-2 rounded-xl bg-[#facc15] text-[#1d1b19] font-extrabold text-[10px] border border-[#facc15] cursor-pointer">Overshoot: On</button>
        <button id="btnSafeZone" class="py-1.5 px-2 rounded-xl bg-[#292521] text-[#d6cfc4] font-bold text-[10px] border border-[#3d3731] cursor-pointer">Safe-Zone</button>
      </div>
      <div id="inkSliderBox" class="hidden items-center gap-2 bg-[#141210] px-3 py-1.5 rounded-xl border border-[#2e2a26]">
        <label for="inkDrawSlider" class="text-[10.5px] font-bold text-[#d6cfc4] whitespace-nowrap">Ink Draw</label>
        <input id="inkDrawSlider" type="range" min="0" max="100" value="100" class="flex-1 cursor-pointer" />
        <span id="inkDrawVal" class="mono text-[10.5px] font-extrabold text-[#facc15] w-9 text-right">100%</span>
      </div>

      <div class="flex items-center gap-2 bg-[#141210] px-3 py-1.5 rounded-xl border border-[#2e2a26]">
        <label for="explodeSlider" class="text-[10.5px] font-bold text-[#d6cfc4] whitespace-nowrap">Bedah Lapisan</label>
        <input id="explodeSlider" type="range" min="0" max="100" value="0" class="flex-1 cursor-pointer" />
        <span id="explodeVal" class="mono text-[10.5px] font-extrabold text-[#facc15] w-8 text-right">0%</span>
        <button id="btnAutoExplode" class="mono text-[9.5px] px-1.5 py-0.5 rounded bg-[#292521] text-[#facc15] border border-[#3d3731] cursor-pointer" title="Kembalikan ke mode otomatis per babak">
          Auto
        </button>
      </div>
    </div>

    <!-- Pemutar & Narasi Suara -->
    <div class="grid grid-cols-3 gap-1.5">
      <button id="btnPlayPause" class="py-2 px-1.5 rounded-xl bg-[#d95d39] text-white font-extrabold text-[10.5px] cursor-pointer">⏸ Pause</button>
      <button id="btnVoice" class="py-2 px-1.5 rounded-xl bg-[#292521] text-[#f3eee4] font-bold text-[10.5px] border border-[#3d3731] cursor-pointer">🔇 Suara: Off</button>
      <button id="btnResetFlow" class="py-2 px-1.5 rounded-xl bg-[#292521] text-[#facc15] font-bold text-[10.5px] border border-[#3d3731] cursor-pointer">↺ Ulang 1</button>
    </div>
  </aside>
</main>

<script type="module">
  import * as THREE from 'three';
  import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

  // =========================================================
  // 1. DEFINISI SKENARIO (WARUNG, RUMAH & CERITA MIKRO v2.1)
  // =========================================================
  const LIGHT_PHASES = {
    pagi: { sky: "#efe7d6", sunPos: [9, 7.2, 8], sunCol: "#ffe5b4", sunInt: 1.15, hSky: "#fff8eb", hGnd: "#8d8275", hInt: 0.92, glow: 0.0, atmo: "mist" },
    siang: { sky: "#dde7f0", sunPos: [3, 16, 4], sunCol: "#ffffff", sunInt: 1.45, hSky: "#f0f9ff", hGnd: "#788591", hInt: 0.98, glow: 0.0, atmo: "motes" },
    sore: { sky: "#c9b5a0", sunPos: [-9, 6.2, -5], sunCol: "#ffb06b", sunInt: 0.85, hSky: "#fed7aa", hGnd: "#475569", hInt: 0.72, glow: 0.85, atmo: "rain" },
    malam_lampu: { sky: "#0b192c", sunPos: [-6, 12, 7], sunCol: "#60a5fa", sunInt: 0.36, hSky: "#1e3a5f", hGnd: "#0f172a", hInt: 0.45, glow: 1.65, atmo: "night" },
    rekap: { sky: "#091526", sunPos: [7.5, 11.5, 7.5], sunCol: "#7dd3fc", sunInt: 0.48, hSky: "#1e3a5f", hGnd: "#0b1320", hInt: 0.55, glow: 1.35, atmo: "night" }
  };

  
  const PASAR_HUJAN_PRESET = {
    id: 'pasar_hujan',
    mode: 'story',
    panelTitle: 'Cerita Mikro: Sudut Pasar Pagi → Hujan Malam',
    kicker: 'CERITA FIKSI MIKRO · BLOK SUDUT KOTA',
    unitNote: 'Durasi ~38 Detik · 5 Babak Orbit_Step',
    frustumSize: 8.4,
    shadowBound: 5.5,
    explodeStepY: [0, 0.28, 0.62, 1.05],
    budgets: [
      { val: 30, title: '30 Detik', sub: 'Shorts Cepat' },
      { val: 38, title: '38 Detik', sub: 'Standar Reels' },
      { val: 45, title: '45 Detik', sub: 'Narasi Lambat' }
    ],
    defaultBudget: 38,
    objects: [
      { layer: 1, type: 'box', size: [4.0, 0.08, 4.0], pos: [0, -0.04, 0], color: '#475569' },
      { layer: 1, type: 'box', size: [2.8, 0.06, 2.8], pos: [-0.45, 0.03, -0.45], color: '#e2dcd0', pin: "trotoar" },
      { layer: 1, type: 'box', size: [2.85, 0.04, 0.14], pos: [-0.45, 0.02, 1.02], color: '#334155', pin: "selokan" },
      { layer: 1, type: 'box', size: [0.55, 0.015, 0.16], pos: [0.2, 0.01, 1.38], color: '#f8fafc' },
      { layer: 1, type: 'box', size: [0.55, 0.015, 0.16], pos: [0.9, 0.01, 1.38], color: '#f8fafc' },

      { layer: 2, type: 'box', size: [1.45, 1.35, 1.35], pos: [-0.95, 0.73, -0.95], color: '#d6c7b2', pin: "kedai" },
      { layer: 2, type: 'box', size: [0.75, 0.52, 0.06], pos: [-0.95, 0.82, -0.26], color: '#fde047', glowNight: true, pin: "jendela" },
      { layer: 2, type: 'box', size: [1.15, 0.48, 0.62], pos: [0.35, 0.30, -0.85], color: '#9c663b', pin: "lapak" },
      { layer: 2, type: 'sph', size: [0.14], pos: [0.12, 0.62, -0.85], color: '#f97316' },
      { layer: 2, type: 'sph', size: [0.14], pos: [0.55, 0.62, -0.85], color: '#22c55e' },
      { layer: 2, type: 'box', size: [0.75, 0.26, 0.28], pos: [-0.95, 0.19, 0.22], color: '#b87a4b' },

      { layer: 3, type: 'box', size: [1.62, 0.14, 1.52], pos: [-0.95, 1.48, -0.95], color: '#c2593b', rot: [0.06, 0, -0.06] },
      { layer: 3, type: 'box', size: [1.32, 0.05, 0.88], pos: [0.35, 1.24, -0.82], color: '#facc15', rot: [0.16, 0, 0], pin: "tenda" },
      { layer: 3, type: 'cyl', size: [0.025, 0.025, 1.18], pos: [-0.22, 0.65, -0.45], color: '#334155' },
      { layer: 3, type: 'cyl', size: [0.025, 0.025, 1.18], pos: [0.92, 0.65, -0.45], color: '#334155' },
      { layer: 3, type: 'cyl', size: [0.08, 0.11, 0.85], pos: [0.68, 0.48, 0.48], color: '#78350f' },
      { layer: 3, type: 'sph', size: [0.42], pos: [0.68, 1.05, 0.48], color: '#4d7c3f', pin: "pohon" },
      { layer: 3, type: 'cyl', size: [0.03, 0.045, 1.65], pos: [1.25, 0.84, 0.85], color: '#1e293b' },
      { layer: 3, type: 'sph', size: [0.11], pos: [1.25, 1.68, 0.85], color: '#fef08a', glowNight: true, pin: "lampu" },

      { layer: 4, type: 'cyl', size: [0.015, 0.015, 0.72], pos: [-0.25, 0.42, 0.45], color: '#1e293b' },
      { layer: 4, type: 'cyl', size: [0.04, 0.34, 0.16], pos: [-0.25, 0.78, 0.45], color: '#38bdf8', pin: "payung" },
      { layer: 4, type: 'sph', size: [0.38], pos: [-0.35, 2.35, -0.25], color: '#64748b', pin: "awan" },
      { layer: 4, type: 'sph', size: [0.32], pos: [0.12, 2.30, -0.15], color: '#94a3b8' },
      { layer: 4, type: 'sph', size: [0.30], pos: [-0.75, 2.28, -0.35], color: '#475569' },
      { layer: 4, type: 'sph', size: [0.09], pos: [-0.95, 1.28, -0.18], color: '#facc15', glowNight: true, pin: "lentera" }
    ],
    segments: [
      {
        shortBtn: '1. Subuh',
        timeLabel: '05:30 SUBUH',
        phase: "pagi",
        rain: false,
        headline: '1. Sunyi Subuh di Sudut Jalan',
        shortSpec: 'Sketsa kertas krem · Kabut tipis',
        pct: 0.15,
        narration: 'Pukul lima pagi, trotoar sudut kota masih sunyi bagai sketsa di atas kertas krem.',
        cam: { pos: [6.5, 5.2, 6.5], target: [0.0, 0.3, 0.0], zoom: 1.08 },
        explodeAuto: 0.0,
        pins: [
          { key: "trotoar", text: 'TROTOAR SUDUT', dx: 56, dy: -34, primary: true },
          { key: "selokan", text: 'DRAINASE KOTA', dx: -62, dy: -30, primary: false }
        ]
      },
      {
        shortBtn: '2. Pagi',
        timeLabel: '08:00 PAGI',
        phase: "pagi",
        rain: false,
        headline: '2. Kedai & Lapak Pagi Terbuka',
        shortSpec: 'Orbit Timur Laut · Aroma kopi & buah',
        pct: 0.25,
        narration: 'Mentari pagi menghangatkan kedai sudut, sementara lapak sayur dan buah mulai ditata.',
        cam: { pos: [6.0, 4.6, -5.8], target: [-0.2, 0.65, -0.5], zoom: 1.18 },
        explodeAuto: 0.0,
        pins: [
          { key: "kedai", text: 'KEDAI SUDUT', dx: 60, dy: -36, primary: true },
          { key: "lapak", text: 'LAPAK BUAH', dx: -64, dy: -32, primary: false }
        ]
      },
      {
        shortBtn: '3. Siang',
        timeLabel: '13:00 SIANG',
        phase: "siang",
        rain: false,
        headline: '3. Terik Siang di Bawah Tenda',
        shortSpec: 'Orbit Barat Laut · Pohon peneduh',
        pct: 0.25,
        narration: 'Menjelang siang, tenda kuning dan pohon rindang menaungi hiruk pikuk pembeli di persimpangan.',
        cam: { pos: [-6.2, 4.8, -5.6], target: [0.1, 0.85, -0.2], zoom: 1.15 },
        explodeAuto: 0.0,
        pins: [
          { key: "tenda", text: 'TENDA PASAR', dx: 62, dy: -34, primary: true },
          { key: "pohon", text: 'POHON PENEDUH', dx: -64, dy: -30, primary: false }
        ]
      },
      {
        shortBtn: '4. Sore',
        timeLabel: '17:30 SORE',
        phase: "sore",
        rain: true,
        headline: '4. Awan Gelap & Hujan Sore',
        shortSpec: 'Orbit Barat Daya · Rintik hujan turun',
        pct: 0.20,
        narration: 'Awan mendung menggantung rendah dan hujan sore mengubah suasana menjadi biru temaram.',
        cam: { pos: [-6.0, 5.0, 6.2], target: [0.0, 1.05, 0.1], zoom: 1.12 },
        explodeAuto: 0.0,
        pins: [
          { key: "awan", text: 'AWAN HUJAN', dx: 58, dy: -24, primary: true },
          { key: "payung", text: 'PAYUNG TEDUH', dx: -64, dy: -32, primary: false }
        ]
      },
      {
        shortBtn: '5. Malam',
        timeLabel: '21:00 MALAM',
        phase: "malam_lampu",
        rain: true,
        headline: '5. Blueprint Malam & Cahaya Hangat',
        shortSpec: 'Zoom-Out Penuh · Lampu jalan menyala',
        pct: 0.15,
        narration: 'Di bawah blueprint malam yang tenang, lampu jalan dan jendela kedai menjaga hangatnya sudut kota.',
        cam: { pos: [7.6, 6.6, 7.6], target: [0.0, 1.15, 0.0], zoom: 0.90 },
        explodeAuto: 0.35,
        pins: [
          { key: "lampu", text: 'LAMPU JALAN', dx: 60, dy: -32, primary: true },
          { key: "lentera", text: 'LENTERA KEDAI', dx: -64, dy: -24, primary: false }
        ]
      }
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
  
  const RUMAH_45_PRESET = {
    id: 'rumah45', mode: 'story',
    panelTitle: 'Rumah Minimalis 1 Lantai (Uji 7 Bagian)',
    kicker: 'CONTOH OPSI A · TAMPAK DEPAN',
    unitNote: 'Acuan foto 45-min-1024x1024.jpg · LT/KT/KM contoh',
    frustumSize: 8.6, shadowBound: 6.5, explodeStepY: [0, 0.35, 0.72, 1.15],
    budgets: [{ val: 78, title: '78s', sub: 'Santai 7 Bagian' }], defaultBudget: 78,
    objects: [
      { layer: 1, type: 'box', size: [4.6, 0.14, 3.6], pos: [0, -0.07, 0], color: '#c8c3ba', pin: 'utama' },
      { layer: 1, type: 'box', size: [2.1, 0.08, 1.3], pos: [-1.15, 0.04, 1.1], color: '#5c8248' },
      { layer: 1, type: 'box', size: [1.9, 0.05, 2.2], pos: [1.25, 0.03, 0.65], color: '#d4cfc5', pin: 'carport' },
      { layer: 2, type: 'box', size: [2.5, 1.65, 2.1], pos: [-0.95, 0.88, -0.55], color: '#d7cfc2' },
      { layer: 2, type: 'box', size: [1.85, 1.45, 1.85], pos: [1.22, 0.78, -0.68], color: '#cfc6b8' },
      { layer: 2, type: 'box', size: [0.58, 1.18, 0.06], pos: [-0.35, 0.66, 0.51], color: '#242220' },
      { layer: 2, type: 'box', size: [1.05, 1.12, 0.05], pos: [-1.35, 0.66, 0.51], color: '#fde047', glowNight: true },
      { layer: 2, type: 'box', size: [0.34, 0.82, 0.05], pos: [0.85, 0.78, 0.26], color: '#fde047', glowNight: true },
      { layer: 2, type: 'box', size: [0.34, 0.82, 0.05], pos: [1.58, 0.78, 0.26], color: '#fde047', glowNight: true },
      { layer: 3, type: 'box', size: [2.72, 0.34, 2.32], pos: [-0.95, 1.82, -0.55], color: '#3b3733' },
      { layer: 3, type: 'box', size: [2.75, 0.14, 1.65], pos: [-0.95, 2.16, -0.55], color: '#475569', rot: [0.22, 0, 0] },
      { layer: 3, type: 'box', size: [2.05, 0.12, 1.45], pos: [1.22, 1.72, -0.68], color: '#475569', rot: [0.18, 0, 0] },
      { layer: 4, type: 'box', size: [2.05, 0.08, 1.65], pos: [1.22, 1.38, 0.78], color: '#262320' },
      { layer: 4, type: 'sph', size: [0.07], pos: [-1.45, 1.56, 0.62], color: '#fef08a', glowNight: true },
      { layer: 4, type: 'sph', size: [0.07], pos: [-0.95, 1.56, 0.62], color: '#fef08a', glowNight: true },
      { layer: 4, type: 'sph', size: [0.07], pos: [-0.45, 1.56, 0.62], color: '#fef08a', glowNight: true }
    ],
    segments: [
      { shortBtn: '1. Lega', headline: '1. Depan Bersih, Pulang Jadi Lega', shortSpec: '1 Lantai · Minimalis Modern', timeLabel: '0–7 dtk', phase: 'pagi', smartTags: '{{SHOT:UTUH_DEPAN}} {{WAKTU:PAGI}}', narration: 'Kalau depan rumah sebersih ini... pulang kerja capek, rasanya langsung lega, ya?', pins: [{ key: 'utama', text: '1 Lantai', dx: -48, dy: -36, primary: true }] },
      { shortBtn: '2. Ukuran', headline: '2. Ukuran Lahan & Posisi', shortSpec: 'LT 72 m² · 6×12 m (contoh)', timeLabel: '7–19 dtk', phase: 'pagi', smartTags: '{{SHOT:ATAS_SERONG}}', narration: 'Coba lihat ukurannya. Model satu lantai begini pas di lahan kecil, kira-kira enam kali dua belas meter. Parkir mobil beratap di kanan, pijakan taman di kiri.', pins: [{ key: 'utama', text: 'LT 72 m² · 6×12 m*', dx: -48, dy: -36, primary: true }] },
      { shortBtn: '3. Teras', headline: '3. Teras Kayu yang Teduh', shortSpec: 'Menjorok · 3 lampu plafon', timeLabel: '19–33 dtk', phase: 'siang', smartTags: '{{SHOT:GESER_KIRI}}', narration: 'Masuk ke teras kayu ini. Bagian teras dibuat agak menjorok ke dalam, jadi teduh waktu panas dan nggak gampang tempias hujan. Tiga lampu kecil di atasnya bikin suasana hangat.', pins: [{ key: 'utama', text: 'Teras Teduh', dx: -48, dy: -32, primary: true }] },
      { shortBtn: '4. Kaca', headline: '4. Pintu Kaca 3 Panel', shortSpec: 'Cahaya alami siang hari', timeLabel: '33–43 dtk', phase: 'siang', smartTags: '{{SHOT:GESER_KIRI}}', narration: 'Di sebelahnya ada pintu kaca besar... biar cahaya luar masuk lega tanpa harus terus menyalakan lampu di siang hari.', pins: [{ key: 'utama', text: 'Pintu Kaca Besar', dx: -48, dy: -32, primary: true }] },
      { shortBtn: '5. Atap', headline: '5. Atap 2 Tingkat Miring', shortSpec: 'Air hujan turun lebih cepat', timeLabel: '43–55 dtk', phase: 'sore', smartTags: '{{SHOT:ATAS_SERONG}}', narration: 'Kalau kita intip sedikit dari atas... atapnya dua tingkat miring. Air hujan turun lebih cepat, dan bentuk rumah nggak terlihat datar seperti kotak.', pins: [{ key: 'utama', text: 'Atap 2 Tingkat', dx: -48, dy: -36, primary: true }] },
      { shortBtn: '6. Malam', headline: '6. Lampu Hangat Sore ke Malam', shortSpec: 'Adem di mata saat malam', timeLabel: '55–66 dtk', phase: 'malam_lampu', smartTags: '{{WAKTU:MALAM}} {{LAMPU:ON}}', narration: 'Pas sore berganti malam... tinggal nyalakan lampu teras dan cahaya dari dalam jendela. Warna dinding kremnya terasa adem di mata.', pins: [{ key: 'utama', text: 'Lampu Hangat', dx: -48, dy: -34, primary: true }] },
      { shortBtn: '7. Rekap', headline: '7. 2 KT · 1 KM · 1 Carport', shortSpec: 'Taman depan tetap lega', timeLabel: '66–78 dtk', phase: 'rekap', smartTags: '{{SHOT:MUNDUR_UTUH}}', narration: 'Rumah begini muat dua kamar, satu kamar mandi, satu parkir mobil, dan masih ada taman hijau di depan. Menurut kamu... teras kayunya atau area parkirnya yang paling enak?', pins: [{ key: 'utama', text: '2 KT · 1 KM*', dx: -52, dy: -34, primary: true }, { key: 'carport', text: '1 Carport', dx: 54, dy: -22 }] }
    ]
  };

  const SCENARIOS = {
    warung: {
      id: 'warung',
      mode: 'budget',
      panelTitle: 'Skenario 1: Warung Sosis Bakar',
      kicker: 'WARUNG SOSIS BAKAR · LT 7,5 M²',
      unitNote: 'Lahan 2,5 × 3,0 m (7,5 m²)',
      frustumSize: 7.7,
      shadowBound: 4.8,
      explodeStepY: [0, 0.72, 1.48, 2.25],
      budgets: [
        { val: 15, title: 'Rp 15 Jt', sub: 'Gerobak' },
        { val: 25, title: 'Rp 25 Jt', sub: 'Booth Mini' },
        { val: 45, title: 'Rp 45 Jt', sub: 'Kedai' }
      ],
      defaultBudget: 25,
      segments: [
        {
          shortBtn: '1. Tapak', phase: "pagi",
          headline: '1. Tapak & Lahan Usaha',
          shortSpec: 'Paving blok 2,5×3m & drainase',
          pct: 0.16,
          narration: 'Lahan dua setengah kali tiga meter disiapkan dengan lantai paving bersih dan saluran air.',
          cam: { pos: [6.2, 4.9, 6.4], target: [0.0, 0.35, 0.1], zoom: 1.08 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'paving', text: 'PAVING BLOK', dx: 55, dy: -36, primary: true },
            { key: 'drain', text: 'DRAINASE', dx: -64, dy: -34, primary: false }
          ]
        },
        {
          shortBtn: '2. Booth', phase: "siang",
          headline: '2. Booth & Etalase Kaca',
          shortSpec: 'Rangka hollow, kayu & etalase',
          pct: 0.32,
          narration: 'Booth kayu berangka hollow dan etalase kaca menampilkan deretan sosis jumbo siap bakar.',
          cam: { pos: [5.4, 4.5, 6.2], target: [0.1, 0.85, 0.25], zoom: 1.24 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'etalase', text: 'ETALASE SOSIS', dx: 62, dy: -42, primary: true },
            { key: 'saus', text: '4 BOTOL SAUS', dx: -68, dy: -32, primary: false }
          ]
        },
        {
          shortBtn: '3. Grill', phase: "sore",
          headline: '3. Mesin Panggang & Dapur',
          shortSpec: 'Grill infrared 4 tungku & exhaust',
          pct: 0.26,
          narration: 'Panggangan infrared empat tungku memanggang sosis merata di bawah cerobong asap stainless.',
          cam: { pos: [5.0, 4.6, 5.5], target: [-0.2, 1.15, -0.3], zoom: 1.32 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'grill', text: 'GRILL 4 TUNGKU', dx: 64, dy: -26, primary: true },
            { key: 'hood', text: 'EXHAUST HOOD', dx: -58, dy: -38, primary: false }
          ]
        },
        {
          shortBtn: '4. Kanopi', phase: "malam_lampu",
          headline: '4. Kanopi, Branding & Seating',
          shortSpec: 'Atap spandek, neon sign & kursi',
          pct: 0.14,
          narration: 'Kanopi spandek, papan neon sosis bakar jumbo, dan meja kursi menarik pembeli datang.',
          cam: { pos: [6.6, 5.4, 6.6], target: [0.0, 1.35, 0.1], zoom: 1.0 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'neon', text: 'NEON SIGN JUMBO', dx: 54, dy: -38, primary: true },
            { key: 'seating', text: 'MEJA BISTRO', dx: -64, dy: -28, primary: false }
          ]
        },
        {
          shortBtn: '5. Stok', phase: "rekap",
          headline: '5. Stok Awal & Rekap Modal',
          shortSpec: '300 tusuk sosis + bedah 4 lapis',
          pct: 0.12,
          narration: 'Stok tiga ratus sosis jumbo dan aneka saus melengkapi kesiapan buka warung sosis bakar.',
          cam: { pos: [7.2, 5.9, 7.2], target: [0.0, 1.55, 0.05], zoom: 0.90 },
          explodeAuto: 0.65,
          cutaway: true,
          pins: [
            { key: 'lpg', text: 'TABUNG LPG', dx: 65, dy: 12, primary: true }
          ]
        }
      ]
    },

    rumah: {
      id: 'rumah',
      mode: 'budget',
      panelTitle: 'Skenario 2: Rumah Tipe 42/60',
      kicker: 'RUMAH TIPE 42/60 · LT 60 M²',
      unitNote: 'Lahan 6×10 m · Bangunan 42 m²',
      frustumSize: 14.8,
      shadowBound: 9.2,
      explodeStepY: [0, 1.45, 3.15, 0.15],
      budgets: [
        { val: 350, title: 'Rp 350 Jt', sub: 'Ekonomis' },
        { val: 500, title: 'Rp 500 Jt', sub: 'Standar' },
        { val: 750, title: 'Rp 750 Jt', sub: 'Premium' }
      ],
      defaultBudget: 500,
      segments: [
        {
          shortBtn: '1. Fondasi', phase: "pagi",
          headline: '1. Fondasi Batu Kali & Sloof',
          shortSpec: 'Batu kali menerus & beton K-225',
          pct: 0.18,
          narration: 'Lahan enam kali sepuluh meter diawali fondasi batu kali dan sloof beton bertulang K-225.',
          cam: { pos: [11.2, 8.2, 11.8], target: [0.0, 0.5, 0.2], zoom: 1.18 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'sloof', text: 'SLOOF K-225', dx: 60, dy: -36, primary: true },
            { key: 'lantai', text: 'PELAT LANTAI', dx: -64, dy: -30, primary: false }
          ]
        },
        {
          shortBtn: '2. Dinding', phase: "siang",
          headline: '2. Struktur, Dinding & Kusen',
          shortSpec: 'Bata merah, plester aci & kusen',
          pct: 0.34,
          narration: 'Kolom struktur, dinding bata merah plester aci, dan kusen kaca terpasang presisi.',
          cam: { pos: [10.4, 9.0, 12.6], target: [-0.2, 1.5, 0.0], zoom: 1.16 },
          explodeAuto: 0.0,
          cutaway: true,
          pins: [
            { key: 'kusen', text: 'KUSEN RECESSED', dx: 64, dy: -34, primary: true },
            { key: 'bata', text: 'BATA EKSPOSE', dx: -66, dy: -34, primary: false }
          ]
        },
        {
          shortBtn: '3. Atap', phase: "sore",
          headline: '3. Rangka & Genteng Terakota',
          shortSpec: 'Baja ringan C75 & genteng 28°',
          pct: 0.22,
          narration: 'Ring balok dan kuda-kuda baja ringan menopang susunan genteng terakota anti bocor.',
          cam: { pos: [11.6, 11.4, 11.2], target: [0.0, 2.5, -0.3], zoom: 1.14 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'genteng', text: 'GENTENG TERAKOTA', dx: 62, dy: -38, primary: true },
            { key: 'truss', text: 'BAJA RINGAN C75', dx: -64, dy: -26, primary: false }
          ]
        },
        {
          shortBtn: '4. Finish', phase: "malam_lampu",
          headline: '4. Finishing, Carport & Taman',
          shortSpec: 'Granit 60×60, carport & taman',
          pct: 0.14,
          narration: 'Teras depan, carport batu alam, dan taman hijau melengkapi rumah siap huni.',
          cam: { pos: [12.4, 9.6, 13.0], target: [0.0, 1.4, 0.3], zoom: 1.04 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'carport', text: 'CARPORT PAVING', dx: -64, dy: -34, primary: true },
            { key: 'teras', text: 'TERAS UTAMA', dx: 62, dy: -28, primary: false }
          ]
        },
        {
          shortBtn: '5. RAB', phase: "rekap",
          headline: '5. MEP & Bedah Total RAB',
          shortSpec: 'Instalasi listrik/air + bedah 4 lapis',
          pct: 0.12,
          narration: 'Bedah lengkap empat lapisan struktur dan estimasi biaya pembangunan rumah tipe empat dua.',
          cam: { pos: [13.8, 12.2, 13.8], target: [0.0, 2.5, 0.0], zoom: 0.88 },
          explodeAuto: 0.72,
          cutaway: true,
          pins: [
            { key: 'interior', text: 'DENAH INTERIOR', dx: 64, dy: 8, primary: true }
          ]
        }
      ]
    },

    pasar_hujan: PASAR_HUJAN_PRESET,
    hayalan: HAYALAN_PRESET,
    rumah45: RUMAH_45_PRESET
  };

  // =========================================================
  // 2. STATE APLIKASI & HELPER FORMAT
  // =========================================================
  const state = {
    scenarioKey: 'warung',
    budgetJuta: 25,
    segIdx: 0,
    segElapsed: 0,
    segDuration: 5.5,
    playing: true,
    voiceOn: false,
    visualTheme: 'hybrid',
    overshoot: true,
    atmo: 'mist',
    glowT: 0,
    glowC: 0,
    skyC: new THREE.Color('#efe7d6'),
    skyT: new THREE.Color('#efe7d6'),
    sunPosT: new THREE.Vector3(9, 7.2, 8),
    sunColT: new THREE.Color('#ffe5b4'),
    sunIntT: 1.15,
    hSkyT: new THREE.Color('#fff8eb'),
    hGndT: new THREE.Color('#8d8275'),
    hIntT: 0.92,
    safeZone: false,
    rainActive: false,
    inkDrawProgress: 1.0,
    manualExplode: null,
    currentExplode: 0,
    cutawayProgress: 0,
    layerGrow: [1, 0, 0, 0],
    camAnimating: false,
    camGoal: {
      pos: new THREE.Vector3(6.2, 4.9, 6.4),
      target: new THREE.Vector3(0.0, 0.35, 0.1),
      zoom: 1.08
    },
    speechWordIdx: -1
  };

  const st = { goal: state.camGoal, grow: state.layerGrow };
  const stageBox = document.getElementById('stageBox');
  const elSubBand = document.getElementById('subtitleBand');
  const elChecklist = document.getElementById('checklistCard');
  const elChkTotal = document.getElementById('chkTotalBadge');
  const elChkRows = document.getElementById('checklistRows');
  const elPinSvg = document.getElementById('pinSvg');
  const elPinHtml = document.getElementById('pinHtmlLayer');
  let lastSub = '', lastChkTotal = '', lastChkRows = '', lastPinSvg = '', lastPinHtml = '', lastRecap = false;
  function fmtRupiahJt(val) {
    const rounded = Math.round(val * 10) / 10;
    return `Rp ${String(rounded).replace('.', ',')} Jt`;
  }

  // =========================================================
  // 3. INISIALISASI WEBGL, KAMERA, PENCAHAYAAN & HUJAN
  // =========================================================
  const glMount = document.getElementById('glMount');
  const scene = new THREE.Scene();

  const camera = new THREE.OrthographicCamera(-2.2, 2.2, 3.8, -3.8, 0.1, 140);
  camera.position.set(6.2, 4.9, 6.4);

  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.07;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  glMount.appendChild(renderer.domElement);

  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;
  controls.dampingFactor = 0.07;
  controls.minZoom = 0.62;
  controls.maxZoom = 2.1;
  controls.minPolarAngle = 0.3;
  controls.maxPolarAngle = 1.35;

  controls.addEventListener('start', () => {
    state.camAnimating = false;
  });

  function updateCameraFrustum() {
    const w = glMount.clientWidth || 410;
    const h = glMount.clientHeight || 729;
    renderer.setSize(w, h, false);
    const aspect = w / h;
    const fs = SCENARIOS[state.scenarioKey]?.frustumSize || 8.0;
    camera.left = (-fs * aspect) / 2;
    camera.right = (fs * aspect) / 2;
    camera.top = fs / 2;
    camera.bottom = -fs / 2;
    camera.updateProjectionMatrix();
  }
  window.addEventListener('resize', updateCameraFrustum);

  const hemiLight = new THREE.HemisphereLight(0xfffdf8, 0x8b8175, 0.88);
  scene.add(hemiLight);

  const dirLight = new THREE.DirectionalLight(0xfff6e5, 1.22);
  dirLight.position.set(8, 15, 7);
  dirLight.castShadow = true;
  dirLight.shadow.mapSize.set(1024, 1024);
  dirLight.shadow.camera.near = 1;
  dirLight.shadow.camera.far = 45;
  dirLight.shadow.bias = -0.0006;
  scene.add(dirLight);

  const fillLight = new THREE.DirectionalLight(0xdbeafe, 0.44);
  fillLight.position.set(-9, 7, -8);
  scene.add(fillLight);

  const atmoGroup = new THREE.Group(); scene.add(atmoGroup);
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
    const pts = new THREE.Points(geo, new THREE.PointsMaterial({ map: dotTex, color, size, transparent: true, opacity, depthWrite: false })); pts.visible = false; atmoGroup.add(pts); return pts;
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
  const rainPts = new THREE.LineSegments(rainGeo, new THREE.LineBasicMaterial({ color: 0x7dd3fc, transparent: true, opacity: 0.72 })); rainPts.visible = false; atmoGroup.add(rainPts);
  function stepParticles(dt, nowSec) {
    const isInk = state.visualTheme === "ink", isBp = state.visualTheme === "blueprint";
    mistPts.visible = !isInk && !isBp && state.atmo === "mist";
    motePts.visible = !isInk && !isBp && state.atmo === "motes";
    nightPts.visible = !isInk && state.atmo === "night";
    rainPts.visible = !isInk && (state.atmo === "rain" || state.rainActive);
    if (mistPts.visible) { const a = mistPts.geometry.attributes.position.array; for (let i = 0; i < 64; i++) { a[i * 3] += dt * 0.18; if (a[i * 3] > 2.9) a[i * 3] = -2.9; } mistPts.geometry.attributes.position.needsUpdate = true; }
    if (motePts.visible) { const a = motePts.geometry.attributes.position.array; for (let i = 0; i < 50; i++) { a[i * 3 + 1] += dt * 0.24; if (a[i * 3 + 1] > 3.6) a[i * 3 + 1] = 0.4; } motePts.geometry.attributes.position.needsUpdate = true; }
    if (nightPts.visible) { const a = nightPts.geometry.attributes.position.array; for (let i = 0; i < 36; i++) { a[i * 3 + 1] += Math.sin(nowSec * 1.4 + i) * dt * 0.18; } nightPts.geometry.attributes.position.needsUpdate = true; }
    if (rainPts.visible) { const a = rainPts.geometry.attributes.position.array; for (let i = 0; i < rainCount; i++) { const k = i * 6; a[k] -= dt * 0.85; a[k + 1] -= dt * 5.2; if (a[k + 1] < 0) { a[k] = (Math.random() - 0.5) * 5.8; a[k + 1] = 4.8; a[k + 2] = (Math.random() - 0.5) * 5.8; } a[k + 3] = a[k] + 0.06; a[k + 4] = a[k + 1] + 0.34; a[k + 5] = a[k + 2]; } rainPts.geometry.attributes.position.needsUpdate = true; }
  }

  // =========================================================
  // 4. TEKSTUR PROSEDURAL & PRIMITIF DUAL-MATERIAL + BLUEPRINT
  // =========================================================
  function makeCanvasTexture(type) {
    const c = document.createElement('canvas');
    c.width = type === 'sign' ? 512 : 256;
    c.height = type === 'sign' ? 128 : 256;
    const g = c.getContext('2d');

    if (type === 'paving') {
      g.fillStyle = '#c8c2b8';
      g.fillRect(0, 0, 256, 256);
      g.strokeStyle = 'rgba(29, 27, 25, 0.25)';
      g.lineWidth = 2;
      for (let y = 0; y < 256; y += 32) {
        const off = (y / 32) % 2 === 0 ? 0 : 32;
        for (let x = -32; x < 256; x += 64) {
          g.fillStyle = ((x + y) / 32) % 2 === 0 ? '#cfc9bf' : '#bfb9ae';
          g.fillRect(x + off + 2, y + 2, 60, 28);
          g.strokeRect(x + off + 1, y + 1, 62, 30);
        }
      }
    } else if (type === 'wood') {
      g.fillStyle = '#a86b3e';
      g.fillRect(0, 0, 256, 256);
      for (let y = 0; y < 256; y += 24) {
        g.fillStyle = y % 48 === 0 ? '#9c6035' : '#b57647';
        g.fillRect(0, y, 256, 22);
        g.fillStyle = 'rgba(29, 27, 25, 0.32)';
        g.fillRect(0, y + 22, 256, 2);
      }
    } else if (type === 'corrugated') {
      g.fillStyle = '#2d3138';
      g.fillRect(0, 0, 256, 256);
      for (let x = 0; x < 256; x += 16) {
        g.fillStyle = 'rgba(255,255,255,0.08)';
        g.fillRect(x, 0, 7, 256);
        g.fillStyle = 'rgba(0,0,0,0.35)';
        g.fillRect(x + 8, 0, 6, 256);
      }
    } else if (type === 'sign') {
      g.fillStyle = '#181615';
      g.fillRect(0, 0, 512, 128);
      g.strokeStyle = '#facc15';
      g.lineWidth = 6;
      g.strokeRect(8, 8, 496, 112);
      g.fillStyle = '#facc15';
      g.font = '900 38px "Inter", sans-serif';
      g.textAlign = 'center';
      g.textBaseline = 'middle';
      g.fillText('SOSIS BAKAR JUMBO', 256, 48);
      g.fillStyle = '#fb7185';
      g.font = '800 22px "JetBrains Mono", monospace';
      g.fillText('ORIGINAL · KEJU · BBQ · PEDAS', 256, 92);
    } else if (type === 'menu') {
      g.fillStyle = '#1f1d1b';
      g.fillRect(0, 0, 256, 256);
      g.strokeStyle = '#facc15';
      g.lineWidth = 6;
      g.strokeRect(10, 10, 236, 236);
      g.fillStyle = '#facc15';
      g.font = '900 28px "Inter", sans-serif';
      g.textAlign = 'center';
      g.fillText('MENU HARGA', 128, 48);
      g.fillStyle = '#f7f3eb';
      g.font = '700 20px "JetBrains Mono", monospace';
      g.fillText('Mini ..... 10K', 128, 102);
      g.fillText('Jumbo .... 15K', 128, 144);
      g.fillText('Keju ..... 18K', 128, 186);
      g.fillText('Paket .... 25K', 128, 224);
    } else if (type === 'terracotta') {
      g.fillStyle = '#c45b3b';
      g.fillRect(0, 0, 256, 256);
      for (let y = 0; y < 256; y += 32) {
        g.fillStyle = y % 64 === 0 ? '#b85032' : '#cc6443';
        g.fillRect(0, y, 256, 30);
        g.fillStyle = 'rgba(29,27,25,0.28)';
        g.fillRect(0, y + 30, 256, 2);
        for (let x = 0; x < 256; x += 32) {
          g.fillStyle = 'rgba(255,255,255,0.08)';
          g.fillRect(x + 2, y + 2, 14, 26);
          g.fillStyle = 'rgba(29,27,25,0.22)';
          g.fillRect(x + 30, y, 2, 32);
        }
      }
    } else if (type === 'brick') {
      g.fillStyle = '#d6cfc4';
      g.fillRect(0, 0, 256, 256);
      const bh = 22, bw = 48;
      for (let row = 0; row < 12; row++) {
        const offset = (row % 2) * (bw / 2);
        for (let col = -1; col < 7; col++) {
          g.fillStyle = (row + col) % 2 === 0 ? '#b85338' : '#a8472e';
          g.fillRect(col * bw + offset + 2, row * bh + 2, bw - 4, bh - 4);
        }
      }
    } else if (type === 'grass') {
      g.fillStyle = '#87ab78';
      g.fillRect(0, 0, 256, 256);
      for (let i = 0; i < 900; i++) {
        g.fillStyle = i % 2 === 0 ? 'rgba(105,142,91,0.45)' : 'rgba(164,196,146,0.4)';
        g.fillRect((i * 73) % 256, (i * 137) % 256, 3, 6);
      }
    } else if (type === 'stone') {
      g.fillStyle = '#8f8b84';
      g.fillRect(0, 0, 256, 256);
      for (let i = 0; i < 65; i++) {
        g.fillStyle = i % 3 === 0 ? '#7c7871' : i % 3 === 1 ? '#9f9b93' : '#6e6a64';
        g.beginPath();
        g.arc((i * 53) % 256, (i * 97) % 256, 14 + (i % 9), 0, Math.PI * 2);
        g.fill();
        g.strokeStyle = 'rgba(29,27,25,0.35)';
        g.lineWidth = 1.5;
        g.stroke();
      }
    }

    const tex = new THREE.CanvasTexture(c);
    tex.wrapS = THREE.RepeatWrapping;
    tex.wrapT = THREE.RepeatWrapping;
    tex.colorSpace = THREE.SRGBColorSpace;
    return tex;
  }

  const TEX = {
    paving: makeCanvasTexture('paving'),
    wood: makeCanvasTexture('wood'),
    spandek: makeCanvasTexture('corrugated'),
    sign: makeCanvasTexture('sign'),
    menu: makeCanvasTexture('menu'),
    terracotta: makeCanvasTexture('terracotta'),
    brick: makeCanvasTexture('brick'),
    grass: makeCanvasTexture('grass'),
    stone: makeCanvasTexture('stone')
  };

  const SHARED_TEX = new Set(Object.values(TEX));
  const scenarioRoot = new THREE.Group(); scene.add(scenarioRoot);
  let layers = [], anchors = {}, dualMeshes = [], shadedEdgeMats = [], inkLinesList = [], cadLineMats = [], cadSprites = [], frameHooks = [], glowLights = [];
  function addOvershootEdges(geometry, colorHex, overshoot, threshold) {
    const raw = new THREE.EdgesGeometry(geometry, threshold || 24), arr = raw.attributes.position.array, out = new Float32Array(arr.length);
    const a = new THREE.Vector3(), b = new THREE.Vector3(), d = new THREE.Vector3();
    for (let i = 0; i < arr.length; i += 6) {
      a.set(arr[i], arr[i + 1], arr[i + 2]); b.set(arr[i + 3], arr[i + 4], arr[i + 5]); d.subVectors(b, a);
      const len = d.length(); if (len > 0.0001) { d.multiplyScalar(overshoot / len); a.sub(d); b.add(d); }
      out[i] = a.x; out[i + 1] = a.y; out[i + 2] = a.z; out[i + 3] = b.x; out[i + 4] = b.y; out[i + 5] = b.z;
    }
    raw.dispose(); const ext = new THREE.BufferGeometry(); ext.setAttribute('position', new THREE.BufferAttribute(out, 3));
    return new THREE.LineSegments(ext, new THREE.LineBasicMaterial({ color: colorHex, transparent: true, opacity: 0.72 }));
  }
  function disposeTree(grp) {
    const seen = new Set();
    const drop = (x) => { if (x && !seen.has(x) && typeof x.dispose === 'function') { seen.add(x); x.dispose(); } };
    grp.traverse((o) => {
      drop(o.geometry);
      const mats = o.material ? (Array.isArray(o.material) ? o.material : [o.material]) : [];
      mats.forEach((mt) => { if (mt) { if (mt.map && !SHARED_TEX.has(mt.map)) drop(mt.map); if (mt.emissiveMap && !SHARED_TEX.has(mt.emissiveMap)) drop(mt.emissiveMap); drop(mt); } });
      const u = o.userData;
      if (u) { if (u.sMat) drop(u.sMat); if (u.iMat) drop(u.iMat); if (u.bMat) drop(u.bMat); if (u.shadedTex && !SHARED_TEX.has(u.shadedTex)) drop(u.shadedTex); if (u.inkTex && !SHARED_TEX.has(u.inkTex)) drop(u.inkTex); }
    });
  }
  function resetSceneRegistry() {
    while (scenarioRoot.children.length > 0) { const ch = scenarioRoot.children[0]; disposeTree(ch); scenarioRoot.remove(ch); }
    layers = [new THREE.Group(), new THREE.Group(), new THREE.Group(), new THREE.Group()]; scenarioRoot.add(...layers);
    anchors = {}; dualMeshes = []; shadedEdgeMats = []; inkLinesList = []; cadLineMats = []; cadSprites = []; frameHooks = []; glowLights = [];
  }
  function registerDualMesh(mesh, shadedMat, inkShade = 'paper', drawOrder = 0.5, addInkEdgeThreshold = null, glowNight = false, hasBoxOvershoot = false) {
    const cols = { paper: 0xf3eee4, shade: 0xe4ddd0, accent: 0xebd7c3, dark: 0xd6cdc0, ground: 0xeae2d3 };
    const inkMat = new THREE.MeshBasicMaterial({ color: cols[inkShade] || 0xf3eee4, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 });
    const blueprintMat = new THREE.MeshBasicMaterial({ color: glowNight ? 0xfacc15 : 0x0e223d, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 });
    mesh.castShadow = true; mesh.receiveShadow = true;
    const edgeMat = new THREE.LineBasicMaterial({ color: 0x1d1b19, transparent: true, opacity: state.visualTheme === 'hybrid' ? 0.65 : 0.23 });
    shadedEdgeMats.push(edgeMat); const edge = new THREE.LineSegments(new THREE.EdgesGeometry(mesh.geometry, 25), edgeMat); mesh.add(edge);
    mesh.geometry.computeBoundingBox(); const sz = new THREE.Vector3(); if (mesh.geometry.boundingBox) mesh.geometry.boundingBox.getSize(sz);
    const ov = Math.min(0.045, Math.max(0.009, Math.max(sz.x, sz.y, sz.z) * 0.04));
    const overEdge = addOvershootEdges(mesh.geometry, 0x1d1b19, ov, 24); mesh.add(overEdge);
    const bpLines = new THREE.LineSegments(new THREE.EdgesGeometry(mesh.geometry, 22), new THREE.LineBasicMaterial({ color: glowNight ? 0xfef08a : 0x38bdf8, transparent: true, opacity: 0.92 }));
    mesh.add(bpLines); let inkSeg = null;
    if (addInkEdgeThreshold !== null) { inkSeg = new THREE.LineSegments(new THREE.EdgesGeometry(mesh.geometry, addInkEdgeThreshold), new THREE.LineBasicMaterial({ color: 0x1d1b19 })); inkSeg.userData = { drawOrder }; mesh.add(inkSeg); inkLinesList.push(inkSeg); }
    mesh.userData = { shadedMat, inkMat, blueprintMat, sMat: shadedMat, iMat: inkMat, bMat: blueprintMat, edge, overEdge, bpLines, inkSeg, drawOrder, glowNight, hasBoxOvershoot, baseEmissiveIntensity: shadedMat.emissiveIntensity || 0 };
    dualMeshes.push(mesh);
    if (glowNight && glowLights.length < 2 && mesh.parent) { const pl = new THREE.PointLight(0xffcf6e, 0, 5.8, 1.4); pl.position.copy(mesh.position); mesh.parent.add(pl); glowLights.push(pl); }
    return mesh;
  }

  function addInkOvershootBox(parent, w, h, d, pos, drawOrder = 0.5, rot = [0, 0, 0]) {
    const hw = w / 2, hh = h / 2, hd = d / 2;
    const ov = Math.min(0.024, Math.max(0.012, Math.min(w, h, d) * 0.08));
    const corners = [
      new THREE.Vector3(-hw, -hh, -hd),
      new THREE.Vector3( hw, -hh, -hd),
      new THREE.Vector3( hw, -hh,  hd),
      new THREE.Vector3(-hw, -hh,  hd),
      new THREE.Vector3(-hw,  hh, -hd),
      new THREE.Vector3( hw,  hh, -hd),
      new THREE.Vector3( hw,  hh,  hd),
      new THREE.Vector3(-hw,  hh,  hd)
    ];
    const pairs = [
      [0, 1], [1, 2], [2, 3], [3, 0],
      [4, 5], [5, 6], [6, 7], [7, 4],
      [0, 4], [1, 5], [2, 6], [3, 7]
    ];
    const pts = [];
    for (const [ia, ib] of pairs) {
      const a = corners[ia].clone();
      const b = corners[ib].clone();
      const dir = b.clone().sub(a).normalize().multiplyScalar(ov);
      pts.push(a.sub(dir), b.add(dir));
    }
    const geo = new THREE.BufferGeometry().setFromPoints(pts);
    const mat = new THREE.LineBasicMaterial({ color: 0x1d1b19 });
    const lines = new THREE.LineSegments(geo, mat);
    lines.position.set(pos[0], pos[1], pos[2]);
    if (rot[0] || rot[1] || rot[2]) lines.rotation.set(rot[0], rot[1], rot[2]);
    lines.visible = state.visualTheme === 'ink';
    lines.userData = { drawOrder };
    parent.add(lines);
    inkLinesList.push(lines);
    return lines;
  }

  function addBox(parent, w, h, d, pos, shadedOpts, inkShade = 'paper', drawOrder = 0.5, rot = [0, 0, 0], glowNight = false) {
    const geo = new THREE.BoxGeometry(w, h, d);
    const mat = new THREE.MeshStandardMaterial({
      polygonOffset: true,
      polygonOffsetFactor: 1,
      polygonOffsetUnits: 1,
      ...shadedOpts
    });
    const m = new THREE.Mesh(geo, mat);
    m.position.set(pos[0], pos[1], pos[2]);
    if (rot[0] || rot[1] || rot[2]) m.rotation.set(rot[0], rot[1], rot[2]);
    parent.add(m);
    registerDualMesh(m, mat, inkShade, drawOrder, null, glowNight, true);
    addInkOvershootBox(parent, w, h, d, pos, drawOrder, rot);
    return m;
  }

  function addCyl(parent, rT, rB, h, pos, shadedOpts, inkShade = 'paper', drawOrder = 0.5, rot = [0, 0, 0], segs = 18, glowNight = false) {
    const geo = new THREE.CylinderGeometry(rT, rB, h, segs);
    const mat = new THREE.MeshStandardMaterial({
      polygonOffset: true,
      polygonOffsetFactor: 1,
      polygonOffsetUnits: 1,
      ...shadedOpts
    });
    const m = new THREE.Mesh(geo, mat);
    m.position.set(pos[0], pos[1], pos[2]);
    if (rot[0] || rot[1] || rot[2]) m.rotation.set(rot[0], rot[1], rot[2]);
    parent.add(m);
    registerDualMesh(m, mat, inkShade, drawOrder, 24, glowNight);
    return m;
  }

  function addSph(parent, r, pos, shadedOpts, inkShade = 'paper', drawOrder = 0.5, scale = [1, 1, 1], glowNight = false) {
    const geo = new THREE.SphereGeometry(r, 16, 12);
    const mat = new THREE.MeshStandardMaterial({
      polygonOffset: true,
      polygonOffsetFactor: 1,
      polygonOffsetUnits: 1,
      ...shadedOpts
    });
    const m = new THREE.Mesh(geo, mat);
    m.position.set(pos[0], pos[1], pos[2]);
    m.scale.set(scale[0], scale[1], scale[2]);
    parent.add(m);
    registerDualMesh(m, mat, inkShade, drawOrder, 20, glowNight);
    return m;
  }

  function buildCadSpriteTexture(text, isAreaBadge, isInk) {
    const c = document.createElement('canvas');
    c.width = isAreaBadge ? 280 : 220;
    c.height = 64;
    const g = c.getContext('2d');

    if (isInk) {
      g.fillStyle = isAreaBadge ? '#1d1b19' : '#f3eee4';
      g.strokeStyle = '#1d1b19';
    } else {
      g.fillStyle = isAreaBadge ? '#1d1b19' : 'rgba(243, 238, 228, 0.96)';
      g.strokeStyle = isAreaBadge ? '#facc15' : '#1d1b19';
    }
    g.lineWidth = 4;
    g.beginPath();
    g.roundRect(6, 8, c.width - 12, 48, 10);
    g.fill();
    g.stroke();

    if (!isAreaBadge) {
      g.fillStyle = isInk ? '#1d1b19' : '#d95d39';
      g.fillRect(6, 8, 9, 48);
    }

    g.fillStyle = isAreaBadge ? (isInk ? '#f3eee4' : '#facc15') : '#1d1b19';
    g.font = '800 25px "JetBrains Mono", monospace';
    g.textAlign = 'center';
    g.textBaseline = 'middle';
    g.fillText(text, c.width / 2 + (isAreaBadge ? 0 : 4), 33);

    const tex = new THREE.CanvasTexture(c);
    tex.colorSpace = THREE.SRGBColorSpace;
    return tex;
  }

  function makeCadLabelSprite(text, isAreaBadge = false, scaleW = 0.85, scaleH = 0.26) {
    const shadedTex = buildCadSpriteTexture(text, isAreaBadge, false);
    const inkTex = buildCadSpriteTexture(text, isAreaBadge, true);
    const mat = new THREE.SpriteMaterial({
      map: state.visualTheme === 'ink' ? inkTex : shadedTex,
      depthTest: false
    });
    const sp = new THREE.Sprite(mat);
    sp.scale.set(scaleW, scaleH, 1);
    sp.userData = { shadedTex, inkTex };
    cadSprites.push(sp);
    return sp;
  }

  function addCadDimLine(parent, pA, pB, tickDir, labelText, offset, tickLen = 0.12, scaleW = 0.85, scaleH = 0.26) {
    const lineMat = new THREE.LineBasicMaterial({
      color: state.visualTheme === 'ink' ? 0x1d1b19 : 0xd95d39
    });
    cadLineMats.push(lineMat);

    const tk = tickDir.clone().normalize().multiplyScalar(tickLen);
    const pts = [
      pA, pB,
      pA.clone().sub(tk), pA.clone().add(tk),
      pB.clone().sub(tk), pB.clone().add(tk)
    ];
    const geo = new THREE.BufferGeometry().setFromPoints(pts);
    parent.add(new THREE.LineSegments(geo, lineMat));

    const sp = makeCadLabelSprite(labelText, false, scaleW, scaleH);
    sp.position.copy(pA.clone().lerp(pB, 0.5).add(offset));
    parent.add(sp);
  }

  // =========================================================
  // 5. PEMBANGUN SKENARIO 1: WARUNG SOSIS BAKAR
  // =========================================================
  function buildWarungScenario() {
    resetSceneRegistry();
    const [layer1, layer2, layer3, layer4] = layers;

    const PLOT_W = 2.5;
    const PLOT_L = 3.0;

    const texPaving = TEX.paving.clone();
    texPaving.repeat.set(3, 3.6);
    texPaving.needsUpdate = true;

    const texSpandek = TEX.spandek.clone();
    texSpandek.repeat.set(4, 1);
    texSpandek.needsUpdate = true;

    addBox(layer1, PLOT_W, 0.08, PLOT_L, [0, -0.04, 0], { color: 0x9e988e, roughness: 0.9 }, 'shade', 0.05);
    addBox(layer1, PLOT_W - 0.14, 0.04, PLOT_L - 0.14, [0, 0.02, 0], { map: texPaving, roughness: 0.85 }, 'paper', 0.08);

    const curbOpt = { color: 0x87827a, roughness: 0.85 };
    addBox(layer1, PLOT_W, 0.07, 0.08, [0, 0.035, -PLOT_L / 2 + 0.04], curbOpt, 'shade', 0.1);
    addBox(layer1, PLOT_W, 0.07, 0.08, [0, 0.035,  PLOT_L / 2 - 0.04], curbOpt, 'shade', 0.1);
    addBox(layer1, 0.08, 0.07, PLOT_L - 0.16, [-PLOT_W / 2 + 0.04, 0.035, 0], curbOpt, 'shade', 0.1);
    addBox(layer1, 0.08, 0.07, PLOT_L - 0.16, [ PLOT_W / 2 - 0.04, 0.035, 0], curbOpt, 'shade', 0.1);

    const drainX = -PLOT_W / 2 + 0.22;
    addBox(layer1, 0.18, 0.045, PLOT_L - 0.3, [drainX, 0.022, 0], { color: 0x3f3d3b, roughness: 0.7 }, 'dark', 0.12);
    for (let gz = -1.2; gz <= 1.2; gz += 0.14) {
      addBox(layer1, 0.15, 0.05, 0.03, [drainX, 0.025, gz], { color: 0x71717a, metalness: 0.6, roughness: 0.4 }, 'shade', 0.13);
    }

    addCadDimLine(
      layer1,
      new THREE.Vector3(-PLOT_W / 2, 0.03, PLOT_L / 2 + 0.28),
      new THREE.Vector3( PLOT_W / 2, 0.03, PLOT_L / 2 + 0.28),
      new THREE.Vector3(0, 0, 1),
      '2.5 m',
      new THREE.Vector3(0, 0.12, 0.16)
    );
    addCadDimLine(
      layer1,
      new THREE.Vector3(PLOT_W / 2 + 0.28, 0.03, -PLOT_L / 2),
      new THREE.Vector3(PLOT_W / 2 + 0.28, 0.03,  PLOT_L / 2),
      new THREE.Vector3(1, 0, 0),
      '3.0 m',
      new THREE.Vector3(0.22, 0.12, 0)
    );
    const areaBadge = makeCadLabelSprite('LT 7,5 m²', true, 1.05, 0.25);
    areaBadge.position.set(0.68, 0.16, 1.16);
    layer1.add(areaBadge);

    const BOOTH_W = 1.95;
    const BOOTH_D = 1.35;
    const BOOTH_Z = -0.35;
    const COUNTER_H = 0.88;
    const BASE_Y = 0.04;
    const POST_H = 2.22;

    const steelDarkOpt = { color: 0x262629, roughness: 0.45, metalness: 0.65 };
    const steelBrushedOpt = { color: 0xd4d4d8, roughness: 0.28, metalness: 0.85 };
    const woodSlatOpt = { map: TEX.wood, roughness: 0.68 };
    const spandekWallOpt = { map: texSpandek, roughness: 0.55, metalness: 0.3 };

    const postCorners = [
      [-BOOTH_W / 2 + 0.04, BOOTH_Z - BOOTH_D / 2 + 0.04],
      [ BOOTH_W / 2 - 0.04, BOOTH_Z - BOOTH_D / 2 + 0.04],
      [-BOOTH_W / 2 + 0.04, BOOTH_Z + BOOTH_D / 2 - 0.04],
      [ BOOTH_W / 2 - 0.04, BOOTH_Z + BOOTH_D / 2 - 0.04]
    ];
    for (const [px, pz] of postCorners) {
      addBox(layer2, 0.06, POST_H, 0.06, [px, BASE_Y + POST_H / 2, pz], steelDarkOpt, 'dark', 0.22);
    }

    const bodyH = COUNTER_H - 0.04;
    const frontCutawayGroup = new THREE.Group();
    layer2.add(frontCutawayGroup);
    addBox(frontCutawayGroup, BOOTH_W - 0.08, bodyH, 0.05, [0, BASE_Y + bodyH / 2, BOOTH_Z + BOOTH_D / 2 - 0.04], woodSlatOpt, 'accent', 0.26);

    addBox(layer2, BOOTH_W - 0.08, bodyH, 0.05, [0, BASE_Y + bodyH / 2, BOOTH_Z - BOOTH_D / 2 + 0.04], spandekWallOpt, 'shade', 0.26);
    addBox(layer2, 0.05, bodyH, BOOTH_D - 0.12, [BOOTH_W / 2 - 0.04, BASE_Y + bodyH / 2, BOOTH_Z], spandekWallOpt, 'shade', 0.28);
    addBox(layer2, 0.05, bodyH, BOOTH_D * 0.45, [-BOOTH_W / 2 + 0.04, BASE_Y + bodyH / 2, BOOTH_Z + BOOTH_D * 0.24], woodSlatOpt, 'accent', 0.28);

    addBox(layer2, BOOTH_W - 0.14, 0.03, BOOTH_D - 0.14, [0, BASE_Y + 0.42, BOOTH_Z], { color: 0x78716c, roughness: 0.7 }, 'paper', 0.3);
    addBox(layer2, 0.56, 0.28, 0.42, [-0.45, BASE_Y + 0.18, BOOTH_Z + 0.1], { color: 0x38bdf8, roughness: 0.4 }, 'accent', 0.31);
    addBox(layer2, 0.48, 0.22, 0.38, [-0.45, BASE_Y + 0.56, BOOTH_Z + 0.08], { color: 0xd97706, roughness: 0.7 }, 'paper', 0.32);

    const topY = BASE_Y + COUNTER_H;
    addBox(layer2, BOOTH_W + 0.08, 0.045, 0.56, [0, topY, BOOTH_Z + BOOTH_D / 2 - 0.24], { color: 0xb87a4b, roughness: 0.48 }, 'accent', 0.34);
    addBox(layer2, BOOTH_W - 0.04, 0.04, 0.68, [0, topY, BOOTH_Z - BOOTH_D / 2 + 0.34], steelBrushedOpt, 'paper', 0.34);

    const caseW = 0.82, caseH = 0.44, caseD = 0.42;
    const caseX = 0.46;
    const caseZ = BOOTH_Z + BOOTH_D / 2 - 0.24;
    const caseY0 = topY + 0.022;

    const glassMat = new THREE.MeshPhysicalMaterial({
      color: 0xdbeafe,
      roughness: 0.08,
      metalness: 0.05,
      transmission: 0.62,
      transparent: true,
      opacity: 0.45,
      depthWrite: false
    });
    const glassBox = new THREE.Mesh(new THREE.BoxGeometry(caseW, caseH, caseD), glassMat);
    glassBox.position.set(caseX, caseY0 + caseH / 2, caseZ);
    layer2.add(glassBox);
    registerDualMesh(glassBox, glassMat, 'paper', 0.4, null, false);
    addInkOvershootBox(layer2, caseW, caseH, caseD, [caseX, caseY0 + caseH / 2, caseZ], 0.4);

    addBox(layer2, caseW + 0.02, 0.02, caseD + 0.02, [caseX, caseY0 + caseH + 0.01, caseZ], steelBrushedOpt, 'shade', 0.42);
    addBox(layer2, caseW - 0.04, 0.015, caseD - 0.04, [caseX, caseY0 + caseH * 0.48, caseZ], steelBrushedOpt, 'paper', 0.42);

    const trayPositionsY = [caseY0 + 0.025, caseY0 + caseH * 0.48 + 0.02];
    const sausageColors = [0xd9534f, 0xc84b31, 0xe06d53];
    trayPositionsY.forEach((ty, rowIdx) => {
      addBox(layer2, caseW - 0.12, 0.015, caseD - 0.1, [caseX, ty, caseZ], steelBrushedOpt, 'paper', 0.44);
      for (let i = -3; i <= 3; i++) {
        const sx = caseX + i * 0.095;
        addCyl(layer2, 0.026, 0.026, 0.22, [sx, ty + 0.032, caseZ - 0.01], { color: sausageColors[(i + rowIdx + 4) % 3], roughness: 0.35 }, 'accent', 0.46, [Math.PI / 2, 0, 0], 12);
        addCyl(layer2, 0.004, 0.004, 0.31, [sx, ty + 0.032, caseZ + 0.02], { color: 0xe6c79c, roughness: 0.7 }, 'paper', 0.47, [Math.PI / 2, 0, 0], 8);
      }
    });

    const sauceData = [
      { x: -0.78, z: caseZ + 0.06, col: 0xfef9c3 },
      { x: -0.66, z: caseZ + 0.06, col: 0xdc2626 },
      { x: -0.54, z: caseZ + 0.06, col: 0x5c2d16 },
      { x: -0.42, z: caseZ + 0.06, col: 0xfacc15 }
    ];
    for (const sb of sauceData) {
      addCyl(layer2, 0.036, 0.036, 0.16, [sb.x, topY + 0.10, sb.z], { color: sb.col, roughness: 0.35 }, 'accent', 0.48, [0, 0, 0], 14);
      addCyl(layer2, 0.006, 0.032, 0.045, [sb.x, topY + 0.20, sb.z], { color: sb.col, roughness: 0.35 }, 'accent', 0.49, [0, 0, 0], 12);
    }
    addBox(layer2, 0.22, 0.08, 0.14, [-0.14, topY + 0.06, caseZ + 0.04], { color: 0xd6b485, roughness: 0.8 }, 'paper', 0.48);

    const grillX = 0.18;
    const grillZ = BOOTH_Z - BOOTH_D / 2 + 0.34;
    const grillY0 = topY + 0.02;
    const GRILL_W = 0.92, GRILL_D = 0.44, GRILL_H = 0.18;

    addBox(layer3, GRILL_W, GRILL_H, GRILL_D, [grillX, grillY0 + GRILL_H / 2, grillZ], steelBrushedOpt, 'shade', 0.54);
    for (let k = -1.5; k <= 1.5; k += 1) {
      addCyl(layer3, 0.02, 0.02, 0.025, [grillX + k * 0.2, grillY0 + 0.09, grillZ - GRILL_D / 2 - 0.012], { color: 0xef4444, roughness: 0.4 }, 'dark', 0.56, [Math.PI / 2, 0, 0], 12);
    }

    const burnerGlowMats = [];
    for (let b = -1.5; b <= 1.5; b += 1) {
      const bx = grillX + b * 0.21;
      const glowMat = new THREE.MeshStandardMaterial({
        color: 0xff5500,
        emissive: 0xff4500,
        emissiveIntensity: 1.4,
        roughness: 0.4
      });
      burnerGlowMats.push(glowMat);
      const burnerMesh = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.015, GRILL_D - 0.08), glowMat);
      burnerMesh.position.set(bx, grillY0 + GRILL_H + 0.005, grillZ);
      layer3.add(burnerMesh);
      registerDualMesh(burnerMesh, glowMat, 'accent', 0.57, null, true);
    }

    for (let r = -5; r <= 5; r++) {
      addCyl(layer3, 0.005, 0.005, GRILL_D - 0.04, [grillX + r * 0.08, grillY0 + GRILL_H + 0.022, grillZ], { color: 0x1f2937, metalness: 0.8 }, 'dark', 0.58, [Math.PI / 2, 0, 0], 8);
    }

    for (let s = -2.5; s <= 2.5; s += 1) {
      const sx = grillX + s * 0.145;
      const sy = grillY0 + GRILL_H + 0.045;
      addCyl(layer3, 0.028, 0.028, 0.24, [sx, sy, grillZ], { color: 0xb83b27, roughness: 0.32 }, 'accent', 0.6, [Math.PI / 2, 0, 0], 14);
      for (const cz of [-0.06, 0, 0.06]) {
        addCyl(layer3, 0.0295, 0.0295, 0.014, [sx, sy, grillZ + cz], { color: 0x2b140e, roughness: 0.8 }, 'dark', 0.61, [Math.PI / 2, 0, 0], 12);
      }
      addCyl(layer3, 0.004, 0.004, 0.34, [sx, sy, grillZ - 0.02], { color: 0xe6c79c, roughness: 0.7 }, 'paper', 0.61, [Math.PI / 2, 0, 0], 8);
    }

    const lpgX = grillX + 0.25;
    const lpgY = BASE_Y + 0.21;
    addCyl(layer3, 0.13, 0.13, 0.34, [lpgX, lpgY, grillZ + 0.15], { color: 0x4ade80, roughness: 0.45, metalness: 0.2 }, 'shade', 0.55, [0, 0, 0], 18);
    addCyl(layer3, 0.08, 0.08, 0.08, [lpgX, lpgY + 0.20, grillZ + 0.15], { color: 0x22c55e, roughness: 0.45 }, 'shade', 0.56, [0, 0, 0], 16);

    const hoodY = BASE_Y + 1.68;
    addBox(layer3, GRILL_W + 0.16, 0.24, GRILL_D + 0.16, [grillX, hoodY, grillZ], steelBrushedOpt, 'paper', 0.64);
    addBox(layer3, GRILL_W * 0.62, 0.16, GRILL_D * 0.62, [grillX, hoodY + 0.20, grillZ], steelBrushedOpt, 'shade', 0.65);
    addCyl(layer3, 0.09, 0.09, 0.72, [grillX, hoodY + 0.62, grillZ], steelBrushedOpt, 'paper', 0.66, [0, 0, 0], 16);

    const smokeParticles = [];
    const smokeMat = new THREE.MeshBasicMaterial({ color: 0xf8fafc, transparent: true, opacity: 0.36, depthWrite: false });
    for (let i = 0; i < 14; i++) {
      const sp = new THREE.Mesh(new THREE.SphereGeometry(0.035 + (i % 3) * 0.012, 10, 8), smokeMat.clone());
      sp.userData = {
        phase: (i / 14) * Math.PI * 2,
        baseX: grillX + ((i % 5) - 2) * 0.15,
        baseZ: grillZ + ((i % 3) - 1) * 0.08,
        speed: 0.35 + (i % 4) * 0.07
      };
      layer3.add(sp);
      smokeParticles.push(sp);
    }

    const vendorGroup = new THREE.Group();
    vendorGroup.position.set(-0.52, BASE_Y, grillZ + 0.08);
    layer3.add(vendorGroup);

    const skinOpt = { color: 0xf1c29b, roughness: 0.65 };
    const shirtOpt = { color: 0x1e293b, roughness: 0.75 };
    const apronOpt = { color: 0xd95d39, roughness: 0.7 };
    const capOpt = { color: 0xfacc15, roughness: 0.6 };

    addCyl(vendorGroup, 0.055, 0.048, 0.68, [-0.08, 0.34, 0], { color: 0x334155, roughness: 0.8 }, 'dark', 0.62, [0, 0, 0], 12);
    addCyl(vendorGroup, 0.055, 0.048, 0.68, [ 0.08, 0.34, 0], { color: 0x334155, roughness: 0.8 }, 'dark', 0.62, [0, 0, 0], 12);

    const vendorTorso = new THREE.Group();
    vendorTorso.position.set(0, 0.96, 0);
    vendorGroup.add(vendorTorso);

    addCyl(vendorTorso, 0.16, 0.14, 0.54, [0, 0, 0], shirtOpt, 'shade', 0.64, [0, 0, 0], 16);
    addBox(vendorTorso, 0.04, 0.58, 0.25, [0.15, -0.04, 0], apronOpt, 'accent', 0.65);

    const vendorHead = new THREE.Group();
    vendorHead.position.set(0, 0.42, 0);
    vendorTorso.add(vendorHead);
    addSph(vendorHead, 0.135, [0, 0, 0], skinOpt, 'paper', 0.66, [0.95, 1.05, 0.95]);
    addSph(vendorHead, 0.015, [0.125, 0.02, -0.045], { color: 0x1d1b19 }, 'dark', 0.67);
    addSph(vendorHead, 0.015, [0.125, 0.02,  0.045], { color: 0x1d1b19 }, 'dark', 0.67);
    addSph(vendorHead, 0.142, [0, 0.045, 0], capOpt, 'accent', 0.68, [1, 0.72, 1]);
    addBox(vendorHead, 0.14, 0.018, 0.18, [0.13, 0.05, 0], capOpt, 'accent', 0.68, [0, 0, -0.15]);

    const vendorRightArm = new THREE.Group();
    vendorRightArm.position.set(0.04, 0.18, 0.18);
    vendorTorso.add(vendorRightArm);
    addCyl(vendorRightArm, 0.042, 0.036, 0.34, [0.14, -0.06, -0.06], skinOpt, 'paper', 0.66, [0.25, 0, 1.15], 12);
    addBox(vendorRightArm, 0.24, 0.012, 0.018, [0.36, -0.14, -0.10], steelBrushedOpt, 'dark', 0.67, [0, 0.2, -0.15]);
    addCyl(vendorTorso, 0.042, 0.036, 0.34, [0.02, 0.02, -0.19], skinOpt, 'paper', 0.66, [-0.15, 0, 0.15], 12);

    const ROOF_Y = BASE_Y + POST_H;
    const ROOF_W = 2.32, ROOF_D = 1.88, ROOF_SLOPE = 0.14;

    addBox(layer4, ROOF_W - 0.08, 0.06, 0.06, [0, ROOF_Y + 0.06, BOOTH_Z + ROOF_D / 2 - 0.12], steelDarkOpt, 'dark', 0.72);
    addBox(layer4, ROOF_W - 0.08, 0.06, 0.06, [0, ROOF_Y - 0.16, BOOTH_Z - ROOF_D / 2 + 0.12], steelDarkOpt, 'dark', 0.72);
    for (const tx of [-0.95, 0, 0.95]) {
      addBox(layer4, 0.05, 0.06, ROOF_D, [tx, ROOF_Y - 0.05, BOOTH_Z], steelDarkOpt, 'dark', 0.73, [ROOF_SLOPE, 0, 0]);
    }

    addBox(layer4, ROOF_W, 0.045, ROOF_D, [0, ROOF_Y + 0.01, BOOTH_Z], spandekWallOpt, 'shade', 0.76, [ROOF_SLOPE, 0, 0]);
    addBox(layer4, ROOF_W + 0.02, 0.11, 0.03, [0, ROOF_Y + 0.11, BOOTH_Z + ROOF_D / 2 - 0.01], { color: 0xfacc15, roughness: 0.4 }, 'accent', 0.78);

    addBox(layer4, 1.68, 0.38, 0.07, [0, ROOF_Y + 0.34, BOOTH_Z + ROOF_D / 2 - 0.08], {
      map: TEX.sign,
      emissive: 0xffffff,
      emissiveMap: TEX.sign,
      emissiveIntensity: 0.65,
      roughness: 0.3
    }, 'accent', 0.82, [0, 0, 0], true);

    addBox(layer4, 0.04, 0.56, 0.46, [BOOTH_W / 2 + 0.04, BASE_Y + 1.48, BOOTH_Z + BOOTH_D / 2 - 0.25], {
      map: TEX.menu,
      roughness: 0.4
    }, 'paper', 0.8);

    const bulbZ = BOOTH_Z + ROOF_D / 2 - 0.16;
    for (const bx of [-0.75, -0.25, 0.25, 0.75]) {
      addCyl(layer4, 0.005, 0.005, 0.16, [bx, ROOF_Y + 0.02, bulbZ], steelDarkOpt, 'dark', 0.79, [0, 0, 0], 6);
      const bulbMat = new THREE.MeshStandardMaterial({ color: 0xfef08a, emissive: 0xfacc15, emissiveIntensity: 1.6, roughness: 0.2 });
      const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.038, 12, 10), bulbMat);
      bulb.position.set(bx, ROOF_Y - 0.08, bulbZ);
      layer4.add(bulb);
      registerDualMesh(bulb, bulbMat, 'accent', 0.8, 22, true);
    }

    const seatBaseX = -0.58, seatBaseZ = 0.92;
    addCyl(layer4, 0.28, 0.28, 0.035, [seatBaseX, BASE_Y + 0.66, seatBaseZ], { color: 0xb87a4b, roughness: 0.5 }, 'accent', 0.85, [0, 0, 0], 20);
    addCyl(layer4, 0.03, 0.03, 0.64, [seatBaseX, BASE_Y + 0.33, seatBaseZ], steelDarkOpt, 'dark', 0.84, [0, 0, 0], 12);
    addCyl(layer4, 0.18, 0.20, 0.025, [seatBaseX, BASE_Y + 0.012, seatBaseZ], steelDarkOpt, 'dark', 0.83, [0, 0, 0], 16);

    for (const [sx, sz] of [[seatBaseX - 0.42, seatBaseZ - 0.08], [seatBaseX + 0.38, seatBaseZ + 0.18]]) {
      addCyl(layer4, 0.15, 0.15, 0.035, [sx, BASE_Y + 0.44, sz], { color: 0xc28554, roughness: 0.55 }, 'accent', 0.87, [0, 0, 0], 16);
      addCyl(layer4, 0.022, 0.022, 0.43, [sx, BASE_Y + 0.22, sz], steelDarkOpt, 'dark', 0.86, [0, 0, 0], 10);
      addCyl(layer4, 0.12, 0.13, 0.02, [sx, BASE_Y + 0.01, sz], steelDarkOpt, 'dark', 0.85, [0, 0, 0], 14);
    }

    const potX = 0.98, potZ = 0.98;
    addCyl(layer4, 0.15, 0.11, 0.26, [potX, BASE_Y + 0.13, potZ], { color: 0xc26d48, roughness: 0.75 }, 'shade', 0.88, [0, 0, 0], 14);
    addSph(layer4, 0.17, [potX, BASE_Y + 0.34, potZ], { color: 0x4d7c3f, roughness: 0.85 }, 'paper', 0.9, [1, 1.25, 1]);
    addSph(layer4, 0.12, [potX - 0.08, BASE_Y + 0.29, potZ + 0.06], { color: 0x659954, roughness: 0.85 }, 'paper', 0.9);

    const pinDefs = [
      { key: 'paving', layer: layer1, pos: [0.45, 0.05, 0.95] },
      { key: 'drain', layer: layer1, pos: [drainX, 0.05, 0.25] },
      { key: 'etalase', layer: layer2, pos: [caseX, caseY0 + 0.24, caseZ + 0.1] },
      { key: 'saus', layer: layer2, pos: [-0.6, topY + 0.15, caseZ + 0.06] },
      { key: 'grill', layer: layer3, pos: [grillX, grillY0 + GRILL_H + 0.06, grillZ] },
      { key: 'hood', layer: layer3, pos: [grillX - 0.25, hoodY, grillZ] },
      { key: 'neon', layer: layer4, pos: [0.3, ROOF_Y + 0.34, BOOTH_Z + ROOF_D / 2 - 0.08] },
      { key: 'seating', layer: layer4, pos: [seatBaseX, BASE_Y + 0.68, seatBaseZ] },
      { key: 'lpg', layer: layer3, pos: [lpgX, lpgY + 0.05, grillZ + 0.25] }
    ];
    for (const pd of pinDefs) {
      const obj = new THREE.Object3D();
      obj.position.set(...pd.pos);
      pd.layer.add(obj);
      anchors[pd.key] = obj;
    }

    frameHooks.push((elapsedSec) => {
      for (let i = 0; i < burnerGlowMats.length; i++) {
        burnerGlowMats[i].emissiveIntensity = 1.25 + Math.sin(elapsedSec * 5 + i) * 0.25;
      }
      for (const sp of smokeParticles) {
        const cycle = (elapsedSec * sp.userData.speed + sp.userData.phase) % 1;
        const yStart = grillY0 + GRILL_H + 0.06;
        const yEnd = hoodY - 0.04;
        sp.position.y = yStart + cycle * (yEnd - yStart);
        sp.position.x = sp.userData.baseX + Math.sin(elapsedSec * 2.5 + sp.userData.phase) * 0.03;
        sp.position.z = sp.userData.baseZ + Math.cos(elapsedSec * 2.2 + sp.userData.phase) * 0.03;
        sp.scale.setScalar(0.7 + cycle * 0.9);
        sp.material.opacity = state.visualTheme === 'ink' ? 0 : Math.sin(cycle * Math.PI) * 0.34;
      }
      vendorTorso.rotation.y = Math.sin(elapsedSec * 1.8) * 0.08;
      vendorRightArm.rotation.z = Math.sin(elapsedSec * 3.4) * 0.12;
      vendorHead.rotation.z = Math.sin(elapsedSec * 1.5) * 0.04;

      frontCutawayGroup.position.x = -state.cutawayProgress * 1.45;
      frontCutawayGroup.position.z = state.cutawayProgress * 0.25;
    });
  }

  // =========================================================
  // 6. PEMBANGUN SKENARIO 2: RUMAH TIPE 42/60
  // =========================================================
  function buildRumahScenario() {
    resetSceneRegistry();
    const [layer1, layer2, layer3, layer4] = layers;

    const PLOT_W = 6.0, PLOT_L = 10.0;
    const HOUSE_W = 6.0, HOUSE_L = 7.0, HOUSE_Z = -1.1;

    const grassTex = TEX.grass.clone();
    grassTex.repeat.set(3, 5);
    grassTex.needsUpdate = true;

    const stoneTex = TEX.stone.clone();
    stoneTex.repeat.set(6, 1);
    stoneTex.needsUpdate = true;

    const brickTex = TEX.brick.clone();
    brickTex.repeat.set(3, 2);
    brickTex.needsUpdate = true;

    const tileTex = TEX.terracotta.clone();
    tileTex.repeat.set(6, 2);
    tileTex.needsUpdate = true;

    const pavingTex = TEX.paving.clone();
    pavingTex.repeat.set(2, 3);
    pavingTex.needsUpdate = true;

    addBox(layer1, PLOT_W, 0.14, PLOT_L, [0, -0.07, 0], { map: grassTex, roughness: 0.92 }, 'ground', 0.05);
    addBox(layer1, HOUSE_W + 0.16, 0.34, HOUSE_L + 0.16, [0, 0.17, HOUSE_Z], { map: stoneTex, roughness: 0.9 }, 'stone', 0.08);

    const concreteOpt = { color: 0xbab6ae, roughness: 0.85 };
    addBox(layer1, HOUSE_W, 0.22, 0.2, [0, 0.45, HOUSE_Z - HOUSE_L / 2 + 0.1], concreteOpt, 'shade', 0.11);
    addBox(layer1, HOUSE_W, 0.22, 0.2, [0, 0.45, HOUSE_Z + HOUSE_L / 2 - 0.1], concreteOpt, 'shade', 0.11);
    addBox(layer1, 0.2, 0.22, HOUSE_L, [-HOUSE_W / 2 + 0.1, 0.45, HOUSE_Z], concreteOpt, 'shade', 0.11);
    addBox(layer1, 0.2, 0.22, HOUSE_L, [ HOUSE_W / 2 - 0.1, 0.45, HOUSE_Z], concreteOpt, 'shade', 0.11);

    addBox(layer1, HOUSE_W - 0.1, 0.03, HOUSE_L - 0.1, [0, 0.52, HOUSE_Z], { color: 0x2b2b2e, roughness: 0.6 }, 'stone', 0.13);
    addBox(layer1, HOUSE_W - 0.08, 0.1, HOUSE_L - 0.08, [0, 0.585, HOUSE_Z], { color: 0xe6e1d8, roughness: 0.7 }, 'paper', 0.15);

    const floorY = 0.642;
    addBox(layer1, 3.1, 0.015, 4.2, [1.35, floorY, HOUSE_Z + 1.3], { color: 0xf4efe6, roughness: 0.45 }, 'paper', 0.17);
    addBox(layer1, 2.7, 0.015, 3.4, [-1.55, floorY, HOUSE_Z + 1.7], { color: 0xe8d5bc, roughness: 0.6 }, 'shade', 0.17);
    addBox(layer1, 2.7, 0.015, 3.2, [-1.55, floorY, HOUSE_Z - 1.75], { color: 0xe8d5bc, roughness: 0.6 }, 'shade', 0.17);
    addBox(layer1, 3.1, 0.015, 2.5, [1.35, floorY, HOUSE_Z - 2.1], { color: 0xd5e3e8, roughness: 0.5 }, 'shade', 0.17);

    addCadDimLine(
      layer1,
      new THREE.Vector3(-PLOT_W / 2, 0.04, PLOT_L / 2 + 0.65),
      new THREE.Vector3( PLOT_W / 2, 0.04, PLOT_L / 2 + 0.65),
      new THREE.Vector3(0, 0, 1),
      '6.0 m',
      new THREE.Vector3(0, 0.22, 0.35),
      0.24, 1.9, 0.48
    );
    addCadDimLine(
      layer1,
      new THREE.Vector3(PLOT_W / 2 + 0.65, 0.04, -PLOT_L / 2),
      new THREE.Vector3(PLOT_W / 2 + 0.65, 0.04,  PLOT_L / 2),
      new THREE.Vector3(1, 0, 0),
      '10.0 m',
      new THREE.Vector3(0.45, 0.22, 0),
      0.24, 1.9, 0.48
    );
    const lbBadge = makeCadLabelSprite('LB 42 m²', true, 2.0, 0.5);
    lbBadge.position.set(-1.5, 0.72, HOUSE_Z + 0.2);
    layer1.add(lbBadge);

    const WALL_BASE = 0.64, WALL_H = 3.0, WALL_T = 0.15;
    const plasterOpt = { color: 0xf7f4ed, roughness: 0.85 };
    const wallAccentOpt = { color: 0xe6dfd3, roughness: 0.85 };
    const brickOpt = { map: brickTex, roughness: 0.88 };
    const frameOpt = { color: 0x2c2a29, roughness: 0.45, metalness: 0.3 };
    const woodOpt = { color: 0x9c663b, roughness: 0.65 };
    const glassOpt = { color: 0x93c5fd, roughness: 0.12, metalness: 0.15, transparent: true, opacity: 0.58 };

    const colCoords = [
      [-HOUSE_W / 2 + 0.09, HOUSE_Z - HOUSE_L / 2 + 0.09],
      [ HOUSE_W / 2 - 0.09, HOUSE_Z - HOUSE_L / 2 + 0.09],
      [-HOUSE_W / 2 + 0.09, HOUSE_Z + HOUSE_L / 2 - 0.09],
      [ HOUSE_W / 2 - 0.09, HOUSE_Z + HOUSE_L / 2 - 0.09],
      [-HOUSE_W / 2 + 0.09, HOUSE_Z],
      [ HOUSE_W / 2 - 0.09, HOUSE_Z]
    ];
    for (const [cx, cz] of colCoords) {
      addBox(layer2, 0.18, WALL_H, 0.18, [cx, WALL_BASE + WALL_H / 2, cz], concreteOpt, 'shade', 0.25);
    }

    addBox(layer2, HOUSE_W - 0.36, WALL_H, WALL_T, [0, WALL_BASE + WALL_H / 2, HOUSE_Z - HOUSE_L / 2 + 0.08], plasterOpt, 'paper', 0.28);
    addBox(layer2, WALL_T, WALL_H, HOUSE_L * 0.48, [-HOUSE_W / 2 + 0.08, WALL_BASE + WALL_H / 2, HOUSE_Z - HOUSE_L * 0.24], plasterOpt, 'shade', 0.28);
    addBox(layer2, WALL_T * 0.92, WALL_H * 0.68, HOUSE_L * 0.46, [-HOUSE_W / 2 + 0.08, WALL_BASE + (WALL_H * 0.68) / 2, HOUSE_Z + HOUSE_L * 0.23], brickOpt, 'accent', 0.3);
    addBox(layer2, WALL_T, WALL_H * 0.32, HOUSE_L * 0.46, [-HOUSE_W / 2 + 0.08, WALL_BASE + WALL_H * 0.84, HOUSE_Z + HOUSE_L * 0.23], plasterOpt, 'shade', 0.31);

    const rightWallCutaway = new THREE.Group();
    layer2.add(rightWallCutaway);

    const rwX = HOUSE_W / 2 - 0.08;
    addBox(rightWallCutaway, WALL_T, 0.95, HOUSE_L - 0.36, [rwX, WALL_BASE + 0.475, HOUSE_Z], wallAccentOpt, 'shade', 0.32);
    addBox(rightWallCutaway, WALL_T, 0.65, HOUSE_L - 0.36, [rwX, WALL_BASE + WALL_H - 0.325, HOUSE_Z], wallAccentOpt, 'shade', 0.32);
    addBox(rightWallCutaway, WALL_T, 1.4, 1.5, [rwX, WALL_BASE + 1.65, HOUSE_Z - 2.55], wallAccentOpt, 'shade', 0.32);
    addBox(rightWallCutaway, WALL_T, 1.4, 1.5, [rwX, WALL_BASE + 1.65, HOUSE_Z + 2.55], wallAccentOpt, 'shade', 0.32);
    addBox(rightWallCutaway, WALL_T, 1.4, 0.7, [rwX, WALL_BASE + 1.65, HOUSE_Z], wallAccentOpt, 'shade', 0.32);

    for (const wz of [HOUSE_Z - 1.15, HOUSE_Z + 1.15]) {
      addBox(rightWallCutaway, 0.11, 0.06, 1.45, [rwX, WALL_BASE + 0.98, wz], frameOpt, 'stone', 0.35);
      addBox(rightWallCutaway, 0.11, 0.06, 1.45, [rwX, WALL_BASE + 2.32, wz], frameOpt, 'stone', 0.35);
      addBox(rightWallCutaway, 0.11, 1.4, 0.06, [rwX, WALL_BASE + 1.65, wz - 0.7], frameOpt, 'stone', 0.35);
      addBox(rightWallCutaway, 0.11, 1.4, 0.06, [rwX, WALL_BASE + 1.65, wz + 0.7], frameOpt, 'stone', 0.35);
      addBox(rightWallCutaway, 0.08, 1.32, 0.05, [rwX, WALL_BASE + 1.65, wz], frameOpt, 'stone', 0.35);
      addBox(rightWallCutaway, 0.02, 1.3, 1.36, [rwX - 0.02, WALL_BASE + 1.65, wz], glassOpt, 'paper', 0.36, [0, 0, 0], true);
    }

    const fwZ = HOUSE_Z + HOUSE_L / 2 - 0.08;
    addBox(layer2, HOUSE_W - 0.36, 0.65, WALL_T, [0, WALL_BASE + WALL_H - 0.325, fwZ], plasterOpt, 'paper', 0.34);
    addBox(layer2, 0.65, 2.35, WALL_T, [-HOUSE_W / 2 + 0.5, WALL_BASE + 1.175, fwZ], plasterOpt, 'paper', 0.34);
    addBox(layer2, 0.85, 2.35, WALL_T, [0.15, WALL_BASE + 1.175, fwZ], plasterOpt, 'paper', 0.34);
    addBox(layer2, 0.55, 2.35, WALL_T, [HOUSE_W / 2 - 0.45, WALL_BASE + 1.175, fwZ], plasterOpt, 'paper', 0.34);

    const winFX = -1.42;
    addBox(layer2, 1.85, 0.95, WALL_T, [winFX, WALL_BASE + 0.475, fwZ], plasterOpt, 'paper', 0.36);
    addBox(layer2, 1.85, 0.06, 0.11, [winFX, WALL_BASE + 0.98, fwZ], frameOpt, 'stone', 0.37);
    addBox(layer2, 1.85, 0.06, 0.11, [winFX, WALL_BASE + 2.32, fwZ], frameOpt, 'stone', 0.37);
    addBox(layer2, 0.06, 1.4, 0.11, [winFX - 0.9, WALL_BASE + 1.65, fwZ], frameOpt, 'stone', 0.37);
    addBox(layer2, 0.06, 1.4, 0.11, [winFX + 0.9, WALL_BASE + 1.65, fwZ], frameOpt, 'stone', 0.37);
    addBox(layer2, 0.05, 1.32, 0.08, [winFX, WALL_BASE + 1.65, fwZ], frameOpt, 'stone', 0.37);
    addBox(layer2, 1.76, 1.3, 0.02, [winFX, WALL_BASE + 1.65, fwZ - 0.02], glassOpt, 'paper', 0.38, [0, 0, 0], true);

    const doorX = 1.42;
    addBox(layer2, 1.12, 0.06, 0.12, [doorX, WALL_BASE + 2.32, fwZ], frameOpt, 'stone', 0.38);
    addBox(layer2, 0.06, 2.35, 0.12, [doorX - 0.53, WALL_BASE + 1.175, fwZ], frameOpt, 'stone', 0.38);
    addBox(layer2, 0.06, 2.35, 0.12, [doorX + 0.53, WALL_BASE + 1.175, fwZ], frameOpt, 'stone', 0.38);
    addBox(layer2, 1.0, 2.26, 0.06, [doorX, WALL_BASE + 1.13, fwZ - 0.02], woodOpt, 'accent', 0.39);
    addBox(layer2, 0.72, 0.85, 0.08, [doorX, WALL_BASE + 1.65, fwZ - 0.02], { color: 0x87542d, roughness: 0.6 }, 'accent', 0.4);
    addBox(layer2, 0.72, 0.75, 0.08, [doorX, WALL_BASE + 0.65, fwZ - 0.02], { color: 0x87542d, roughness: 0.6 }, 'accent', 0.4);

    const partH = 2.45;
    addBox(layer2, 0.11, partH, HOUSE_L - 0.4, [-0.15, WALL_BASE + partH / 2, HOUSE_Z], { color: 0xede8de, roughness: 0.85 }, 'paper', 0.42);
    addBox(layer2, 2.7, partH, 0.11, [-1.55, WALL_BASE + partH / 2, HOUSE_Z - 0.1], { color: 0xede8de, roughness: 0.85 }, 'paper', 0.42);
    addBox(layer2, 3.0, partH, 0.11, [1.35, WALL_BASE + partH / 2, HOUSE_Z - 0.85], { color: 0xede8de, roughness: 0.85 }, 'paper', 0.42);
    addBox(layer2, 1.9, 0.82, 0.6, [1.8, WALL_BASE + 0.41, HOUSE_Z - HOUSE_L / 2 + 0.5], { color: 0xd6d1c7, roughness: 0.5 }, 'shade', 0.44);
    addBox(layer2, 1.5, 0.45, 1.9, [-1.6, WALL_BASE + 0.225, HOUSE_Z + 1.6], { color: 0xcbd5e1, roughness: 0.8 }, 'shade', 0.44);

    const ROOF_BASE = WALL_BASE + WALL_H;
    const EAVES = 0.55;
    const ROOF_W = HOUSE_W + EAVES * 2;
    const ROOF_L = HOUSE_L + EAVES * 2;
    const PITCH = 0.48;
    const HALF_SPAN = ROOF_W / 2;
    const RIDGE_RISE = Math.tan(PITCH) * HALF_SPAN;
    const SLOPE_LEN = HALF_SPAN / Math.cos(PITCH);

    addBox(layer3, HOUSE_W, 0.18, 0.18, [0, ROOF_BASE + 0.09, HOUSE_Z - HOUSE_L / 2 + 0.09], concreteOpt, 'shade', 0.52);
    addBox(layer3, HOUSE_W, 0.18, 0.18, [0, ROOF_BASE + 0.09, HOUSE_Z + HOUSE_L / 2 - 0.09], concreteOpt, 'shade', 0.52);
    addBox(layer3, 0.18, 0.18, HOUSE_L, [-HOUSE_W / 2 + 0.09, ROOF_BASE + 0.09, HOUSE_Z], concreteOpt, 'shade', 0.52);
    addBox(layer3, 0.18, 0.18, HOUSE_L, [ HOUSE_W / 2 - 0.09, ROOF_BASE + 0.09, HOUSE_Z], concreteOpt, 'shade', 0.52);

    const steelOpt = { color: 0x94a3b8, roughness: 0.35, metalness: 0.65 };
    const trussY0 = ROOF_BASE + 0.22;
    for (let tz = HOUSE_Z - HOUSE_L / 2 + 0.2; tz <= HOUSE_Z + HOUSE_L / 2 - 0.1; tz += 1.32) {
      addBox(layer3, HOUSE_W - 0.1, 0.07, 0.05, [0, trussY0, tz], steelOpt, 'stone', 0.56);
      addBox(layer3, 0.05, RIDGE_RISE - 0.1, 0.05, [0, trussY0 + (RIDGE_RISE - 0.1) / 2, tz], steelOpt, 'stone', 0.57);
      addBox(layer3, 0.04, RIDGE_RISE * 0.72, 0.04, [-1.1, trussY0 + RIDGE_RISE * 0.34, tz], steelOpt, 'stone', 0.58, [0, 0, -0.55]);
      addBox(layer3, 0.04, RIDGE_RISE * 0.72, 0.04, [ 1.1, trussY0 + RIDGE_RISE * 0.34, tz], steelOpt, 'stone', 0.58, [0, 0,  0.55]);
      addBox(layer3, SLOPE_LEN, 0.08, 0.05, [-HALF_SPAN / 2, trussY0 + RIDGE_RISE / 2, tz], steelOpt, 'stone', 0.59, [0, 0, PITCH]);
      addBox(layer3, SLOPE_LEN, 0.08, 0.05, [ HALF_SPAN / 2, trussY0 + RIDGE_RISE / 2, tz], steelOpt, 'stone', 0.59, [0, 0, -PITCH]);
    }

    const tileOpt1 = { map: tileTex, roughness: 0.72 };
    const tileOpt2 = { color: 0xb85235, roughness: 0.75 };
    const fasciaOpt = { color: 0xf8f5ee, roughness: 0.7 };

    const roofCenterY = trussY0 + RIDGE_RISE / 2 + 0.07;
    addBox(layer3, SLOPE_LEN + 0.08, 0.05, ROOF_L, [-HALF_SPAN / 2, roofCenterY, HOUSE_Z], tileOpt1, 'accent', 0.64, [0, 0, PITCH]);
    addBox(layer3, SLOPE_LEN + 0.08, 0.05, ROOF_L, [ HALF_SPAN / 2, roofCenterY, HOUSE_Z], tileOpt1, 'accent', 0.64, [0, 0, -PITCH]);

    for (let r = 0; r < 6; r++) {
      const frac = (r + 0.5) / 6;
      const dx = HALF_SPAN * frac;
      const dy = RIDGE_RISE * (1 - frac);
      addBox(layer3, 0.56, 0.045, ROOF_L + 0.04, [-dx, trussY0 + dy + 0.11, HOUSE_Z], r % 2 === 0 ? tileOpt1 : tileOpt2, 'accent', 0.66, [0, 0, PITCH + 0.04]);
      addBox(layer3, 0.56, 0.045, ROOF_L + 0.04, [ dx, trussY0 + dy + 0.11, HOUSE_Z], r % 2 === 0 ? tileOpt1 : tileOpt2, 'accent', 0.66, [0, 0, -PITCH - 0.04]);
    }

    addBox(layer3, 0.28, 0.16, ROOF_L + 0.1, [0, trussY0 + RIDGE_RISE + 0.12, HOUSE_Z], { color: 0xa6462b, roughness: 0.65 }, 'accent', 0.68);
    addBox(layer3, 0.06, 0.24, ROOF_L + 0.06, [-HALF_SPAN, trussY0 - 0.04, HOUSE_Z], fasciaOpt, 'paper', 0.68);
    addBox(layer3, 0.06, 0.24, ROOF_L + 0.06, [ HALF_SPAN, trussY0 - 0.04, HOUSE_Z], fasciaOpt, 'paper', 0.68);

    const frontYardZ0 = HOUSE_Z + HOUSE_L / 2;
    addBox(layer4, 2.7, 0.22, 1.1, [1.35, 0.11, frontYardZ0 + 0.55], { color: 0xe6e0d4, roughness: 0.6 }, 'paper', 0.74);
    addBox(layer4, 1.6, 0.11, 0.35, [1.4, 0.055, frontYardZ0 + 1.25], { color: 0xd4cec2, roughness: 0.7 }, 'shade', 0.75);

    const cpW = 2.75;
    const cpL = PLOT_L / 2 - frontYardZ0 - 0.15;
    const cpZ = frontYardZ0 + cpL / 2 + 0.05;
    addBox(layer4, cpW, 0.06, cpL, [-PLOT_W / 2 + cpW / 2 + 0.12, 0.03, cpZ], { map: pavingTex, roughness: 0.85 }, 'shade', 0.76);

    const carX = -PLOT_W / 2 + cpW / 2 + 0.12;
    const carMat = { color: 0xf8fafc, roughness: 0.35, metalness: 0.2 };
    addBox(layer4, 1.48, 0.46, 2.15, [carX, 0.34, cpZ], carMat, 'paper', 0.8);
    addBox(layer4, 1.32, 0.38, 1.15, [carX, 0.74, cpZ - 0.12], carMat, 'paper', 0.82);
    addBox(layer4, 1.34, 0.3, 1.17, [carX, 0.73, cpZ - 0.12], glassOpt, 'stone', 0.83);

    addBox(layer4, 0.12, 0.55, PLOT_L, [-PLOT_W / 2 + 0.06, 0.275, 0], plasterOpt, 'shade', 0.85);
    addBox(layer4, 0.12, 0.55, PLOT_L, [ PLOT_W / 2 - 0.06, 0.275, 0], plasterOpt, 'shade', 0.85);

    const treeX = 2.25, treeZ = 4.25;
    addBox(layer4, 0.14, 1.15, 0.14, [treeX, 0.575, treeZ], woodOpt, 'stone', 0.86);
    const foliageOpt1 = { color: 0x628c54, roughness: 0.85 };
    const foliageOpt2 = { color: 0x76a366, roughness: 0.85 };
    for (const [fx, fy, fz, rad, opt] of [
      [treeX, 1.35, treeZ, 0.62, foliageOpt1],
      [treeX - 0.32, 1.18, treeZ + 0.2, 0.46, foliageOpt2],
      [treeX + 0.28, 1.22, treeZ - 0.18, 0.42, foliageOpt2]
    ]) {
      const m = new THREE.Mesh(
        new THREE.DodecahedronGeometry(rad, 0),
        new THREE.MeshStandardMaterial({ polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1, ...opt })
      );
      m.position.set(fx, fy, fz);
      layer4.add(m);
      registerDualMesh(m, m.material, 'ground', 0.9, 18, false);
    }

    const pinDefs = [
      { key: 'sloof', layer: layer1, pos: [2.2, 0.5, HOUSE_Z + 2.8] },
      { key: 'lantai', layer: layer1, pos: [-1.4, 0.66, HOUSE_Z + 1.5] },
      { key: 'kusen', layer: layer2, pos: [2.8, 1.8, HOUSE_Z + 1.15] },
      { key: 'bata', layer: layer2, pos: [-2.8, 1.6, HOUSE_Z + 1.4] },
      { key: 'genteng', layer: layer3, pos: [1.4, trussY0 + RIDGE_RISE * 0.55, HOUSE_Z + 0.6] },
      { key: 'truss', layer: layer3, pos: [-1.2, trussY0 + 0.25, HOUSE_Z + 2.4] },
      { key: 'carport', layer: layer4, pos: [carX, 0.85, cpZ] },
      { key: 'teras', layer: layer4, pos: [1.4, 0.3, frontYardZ0 + 0.7] },
      { key: 'interior', layer: layer2, pos: [1.5, WALL_BASE + 0.8, HOUSE_Z - 1.5] }
    ];
    for (const pd of pinDefs) {
      const obj = new THREE.Object3D();
      obj.position.set(...pd.pos);
      pd.layer.add(obj);
      anchors[pd.key] = obj;
    }

    frameHooks.push(() => {
      rightWallCutaway.position.x = state.cutawayProgress * 1.65;
    });
  }

  // =========================================================
  // 7. PEMBANGUN SKENARIO KUSTOM / CERITA MIKRO (JSON)
  // =========================================================
  const SAMPLE_CUSTOM_JSON = {
    mode: 'budget',
    panelTitle: 'Skenario Kustom: Booth Kopi Keliling',
    kicker: 'BOOTH KOPI ESPRESSO · LT 4,0 M²',
    unitNote: 'Lahan 2,0 × 2,0 m (4,0 m²)',
    budgets: [
      { val: 12, title: 'Rp 12 Jt', sub: 'Gerobak' },
      { val: 20, title: 'Rp 20 Jt', sub: 'Booth Mini' },
      { val: 35, title: 'Rp 35 Jt', sub: 'Kios' }
    ],
    defaultBudget: 20,
    objects: [
      { layer: 1, type: 'box', size: [2.0, 0.08, 2.0], pos: [0, 0, 0], color: '#bdb7ad', pin: 'tapak' },
      { layer: 2, type: 'box', size: [1.4, 0.85, 0.9], pos: [0, 0.46, -0.2], color: '#8b5a2b', pin: 'meja' },
      { layer: 3, type: 'box', size: [0.45, 0.42, 0.38], pos: [0.25, 1.1, -0.2], color: '#d4d4d8', pin: 'mesin' },
      { layer: 3, type: 'cyl', size: [0.11, 0.11, 0.35], pos: [-0.35, 1.06, -0.2], color: '#38bdf8', pin: 'grinder' },
      { layer: 4, type: 'box', size: [1.8, 0.06, 1.4], pos: [0, 2.05, -0.15], color: '#facc15', rot: [0.12, 0, 0], pin: 'kanopi' }
    ],
    segments: [
      { shortBtn: '1. Tapak', headline: '1. Lantai & Titik Jual', shortSpec: 'Sewa & lantai kerja 2×2m', pct: 0.15, narration: 'Titik jual strategis dua kali dua meter siap digunakan.', pins: [{ key: 'tapak', text: 'TAPAK 2×2M', dx: 55, dy: -35, primary: true }] },
      { shortBtn: '2. Booth', headline: '2. Meja Bar Kayu', shortSpec: 'Meja bar & rak penyimpanan', pct: 0.30, narration: 'Meja bar kayu kokoh menopang peralatan seduh kopi.', pins: [{ key: 'meja', text: 'MEJA BAR KAYU', dx: 60, dy: -35, primary: true }] },
      { shortBtn: '3. Mesin', headline: '3. Mesin Espresso & Grinder', shortSpec: 'Mesin 15 bar & grinder elektrik', pct: 0.33, narration: 'Mesin espresso dan grinder menjadi jantung kualitas rasa kopi.', pins: [{ key: 'mesin', text: 'MESIN ESPRESSO', dx: 62, dy: -32, primary: true }, { key: 'grinder', text: 'GRINDER', dx: -58, dy: -30, primary: false }] },
      { shortBtn: '4. Kanopi', headline: '4. Kanopi & Branding', shortSpec: 'Atap pelindung & papan menu', pct: 0.12, narration: 'Kanopi kuning cerah menarik perhatian pelanggan dari jauh.', pins: [{ key: 'kanopi', text: 'KANOPI KUNING', dx: 55, dy: -35, primary: true }] },
      { shortBtn: '5. Bahan', headline: '5. Biji Kopi & Rekap Modal', shortSpec: 'Stok biji arabika, susu & cup', pct: 0.10, narration: 'Stok biji kopi dan bahan baku lengkap siap melayani pelanggan.', pins: [{ key: 'mesin', text: 'SIAP SEDUH', dx: 60, dy: 10, primary: true }] }
    ]
  };

  function buildCustomScenario(cfg) {
    resetSceneRegistry();
    const objects = Array.isArray(cfg.objects) ? cfg.objects : [];
    objects.forEach((obj, idx) => {
      const lIdx = Math.max(0, Math.min(3, (Number(obj.layer) || 1) - 1));
      const parent = layers[lIdx];
      const pos = obj.pos || [0, 0.5, 0];
      const rot = obj.rot || [0, 0, 0];
      const col = obj.color || '#d95d39';
      const glow = Boolean(obj.glowNight);
      const order = 0.1 + (idx / Math.max(1, objects.length)) * 0.8;

      if (obj.type === 'cyl') {
        const [rT, rB, h] = obj.size || [0.2, 0.2, 0.5];
        addCyl(parent, rT, rB, h, pos, { color: col, roughness: 0.5 }, 'accent', order, rot, 18, glow);
      } else if (obj.type === 'sph') {
        const r = Array.isArray(obj.size) ? obj.size[0] : (obj.size || 0.25);
        addSph(parent, r, pos, { color: col, roughness: 0.5 }, 'paper', order, [1, 1, 1], glow);
      } else {
        const [w, h, d] = obj.size || [1, 0.5, 1];
        addBox(parent, w, h, d, pos, { color: col, roughness: 0.55 }, lIdx === 0 ? 'shade' : 'paper', order, rot, glow);
      }

      if (obj.pin) {
        const anc = new THREE.Object3D();
        anc.position.set(pos[0], pos[1], pos[2]);
        parent.add(anc);
        anchors[obj.pin] = anc;
      }
    });
  }

  // =========================================================
  // 8. SINKRONISASI UI, RAB / CERITA, CHECKLIST & KARAOKE
  // =========================================================
  function rebuildScenarioControlUI() {
    const scen = SCENARIOS[state.scenarioKey];
    const isStory = scen.mode !== 'budget';

    document.getElementById('panelScenarioTitle').textContent = scen.panelTitle;
    document.getElementById('atmKicker').textContent = scen.kicker;
    document.getElementById('panelPerUnitNote').textContent = scen.unitNote;
    document.getElementById('panelScaleLabel').textContent = isStory
      ? 'Target Durasi Video Vertikal'
      : 'Skala Anggaran / RAB Dinamis';
    document.getElementById('panelBreakdownTitle').textContent = isStory
      ? 'Alur Waktu & Atmosfer (5 Babak)'
      : 'Rincian 5 Pos Anggaran';
    document.getElementById('chkHeaderTitle').textContent = isStory
      ? 'RINGKASAN ALUR 5 BABAK'
      : 'REKAP 5 POS ANGGARAN';

    const budGroup = document.getElementById('budgetGroup');
    budGroup.innerHTML = scen.budgets
      .map((b) => {
        const act = b.val === state.budgetJuta;
        return `
          <button data-budget="${b.val}" class="bud-btn py-1.5 px-2 rounded-xl ${
            act ? 'bg-[#facc15] text-[#1d1b19] border-[#facc15]' : 'bg-[#292521] text-[#d6cfc4] border-[#3d3731]'
          } border text-center cursor-pointer transition">
            <div class="mono text-[10.5px] font-extrabold">${b.title}</div>
            <div class="text-[9px] opacity-85">${b.sub}</div>
          </button>
        `;
      })
      .join('');

    budGroup.querySelectorAll('.bud-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        state.budgetJuta = Number(btn.dataset.budget);
        if (isStory) {
          state.segDuration = Math.max(4.0, state.budgetJuta / scen.segments.length);
        }
        rebuildScenarioControlUI();
        updateAllRabUI();
      });
    });

    const segGroup = document.getElementById('segBtnGroup');
    segGroup.innerHTML = scen.segments
      .map((s, idx) => {
        const act = idx === state.segIdx;
        return `
          <button data-seg="${idx}" class="seg-btn py-1.5 px-1 rounded-xl ${
            act
              ? 'bg-[#facc15] text-[#1d1b19] font-extrabold border-[#facc15]'
              : 'bg-[#292521] text-[#d6cfc4] font-bold border-[#3d3731]'
          } text-[9.5px] leading-tight border cursor-pointer">
            ${s.shortBtn}
          </button>
        `;
      })
      .join('');

    segGroup.querySelectorAll('.seg-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        selectSegment(Number(btn.dataset.seg), true);
      });
    });
  }

  function updateAllRabUI() {
    const scen = SCENARIOS[state.scenarioKey];
    const seg = scen.segments[state.segIdx];
    const b = state.budgetJuta;
    const isStory = scen.mode !== 'budget';

    if (isStory) {
      const timeBadge = seg.timeLabel || `BABAK ${state.segIdx + 1}`;
      document.getElementById('statusBudgetPill').textContent = timeBadge;
      document.getElementById('panelTotalBudget').textContent = `${b} Detik`;
      document.getElementById('chkTotalBadge').textContent = `TOTAL ${b} DETIK`;
      document.getElementById('atmPctBadge').textContent = timeBadge;
    } else {
      document.getElementById('statusBudgetPill').textContent = fmtRupiahJt(b);
      document.getElementById('panelTotalBudget').textContent = fmtRupiahJt(b);
      document.getElementById('chkTotalBadge').textContent = `TOTAL ${fmtRupiahJt(b)}`;
      const pctInt = Math.round(seg.pct * 100);
      document.getElementById('atmPctBadge').textContent = `${pctInt}% · ${fmtRupiahJt(b * seg.pct)}`;
    }

    const panelRows = document.getElementById('panelRabRows');
    panelRows.innerHTML = scen.segments
      .map((s, idx) => {
        const isAct = idx === state.segIdx;
        const rightText = isStory
          ? (s.timeLabel || `${Math.round(b * s.pct)}s`)
          : fmtRupiahJt(b * s.pct);
        const leftText = isStory
          ? s.headline
          : `${s.headline} (${Math.round(s.pct * 100)}%)`;

        return `
          <div class="flex justify-between items-center py-0.5 ${isAct ? 'bg-white/10 rounded px-1.5 font-bold text-[#facc15]' : 'text-[#c9c1b6]'}">
            <span class="truncate pr-2">${leftText}</span>
            <span class="mono font-bold shrink-0">${rightText}</span>
          </div>
        `;
      })
      .join('');
  }

  function renderChecklistCard(progress01) {
    const scen = SCENARIOS[state.scenarioKey]; const isLast = state.segIdx === scen.segments.length - 1;
    if (isLast !== lastRecap) { elChecklist.classList.toggle('visible', isLast); lastRecap = isLast; }
    if (!isLast) return;
    const b = state.budgetJuta; const isStory = scen.mode !== 'budget';
    const totTxt = isStory ? `TOTAL ${b} DETIK` : `TOTAL ${fmtRupiahJt(b)}`;
    if (totTxt !== lastChkTotal) { elChkTotal.textContent = totTxt; lastChkTotal = totTxt; }
    const activeRow = Math.min(scen.segments.length - 1, Math.floor(progress01 * scen.segments.length));
    const html = scen.segments.map((sg, idx) => {
      const cleanName = String(sg.headline || '').replace(/^\d+\.\s*/, '');
      const rightBadge = isStory ? (sg.timeLabel || `${Math.round(b * (sg.pct || 0.2))} Detik`) : `${Math.round((sg.pct || 0.2) * 100)}% · ${fmtRupiahJt(b * (sg.pct || 0.2))}`;
      return `<div class="chk-row ${idx === activeRow ? 'active' : ''}"><div class="flex items-center gap-1.5 min-w-0"><span class="chk-num">${idx + 1}</span><span class="truncate">${cleanName}</span></div><span class="mono shrink-0">${rightBadge}</span></div>`;
    }).join('');
    if (html !== lastChkRows) { elChkRows.innerHTML = html; lastChkRows = html; }
  }
  function renderKaraokeSubtitle(narrationText, progress01) {
    const words = String(narrationText || '').trim().split(/\s+/).filter(Boolean);
    if (!words.length) { if (lastSub !== '') { elSubBand.innerHTML = ''; lastSub = ''; } return; }
    const activeIdx = state.voiceOn && state.speechWordIdx >= 0 ? Math.min(words.length - 1, state.speechWordIdx) : Math.min(words.length - 1, Math.floor(progress01 * words.length));
    const start = Math.floor(activeIdx / 4) * 4;
    const html = `<div class="sub-line">${words.slice(start, start + 4).map((w, i) => `<span class="sub-pill ${start + i === activeIdx ? 'active' : ''}">${w}</span>`).join('')}</div>`;
    if (html !== lastSub) { elSubBand.innerHTML = html; lastSub = html; }
  }
  function resolvePinCollisions(items, minY, maxY) {
    const sorted = items.slice().sort((a, b) => a.ly - b.ly);
    for (let pass = 0; pass < 3; pass++) {
      for (let i = 0; i < sorted.length; i++) for (let j = i + 1; j < sorted.length; j++) {
        const a = sorted[i], b = sorted[j];
        if (Math.abs(a.lx - b.lx) < 104 && Math.abs(a.ly - b.ly) < 28) {
          const push = (28 - Math.abs(a.ly - b.ly)) * 0.55;
          a.ly = Math.max(minY, a.ly - push); b.ly = Math.min(maxY, b.ly + push);
        }
      }
    }
    return sorted;
  }
  const projVec = new THREE.Vector3();
  function updateMultiPins() {
    const scen = SCENARIOS[state.scenarioKey]; const seg = scen.segments[state.segIdx]; const pins = seg.pins || [];
    if (!pins.length) { if (lastPinSvg) { elPinSvg.innerHTML = ''; lastPinSvg = ''; } if (lastPinHtml) { elPinHtml.innerHTML = ''; lastPinHtml = ''; } return; }
    const svgW = 410, svgH = 729, minTopY = state.segIdx === scen.segments.length - 1 ? 268 : 118, maxBotY = 615;
    const isBp = state.visualTheme === 'blueprint', strokeCol = isBp ? '#38bdf8' : '#1d1b19', dotFill = isBp ? '#38bdf8' : '#facc15', raw = [];
    pins.forEach((pn) => {
      const anc = anchors[pn.key]; if (!anc) return; anc.getWorldPosition(projVec); projVec.project(camera);
      const ax = Math.max(26, Math.min(svgW - 26, (projVec.x * 0.5 + 0.5) * svgW)), ay = Math.max(minTopY, Math.min(maxBotY, (-projVec.y * 0.5 + 0.5) * svgH));
      raw.push({ ax, ay, lx: Math.max(58, Math.min(svgW - 58, ax + (pn.dx || 55))), ly: Math.max(minTopY, Math.min(maxBotY, ay + (pn.dy || -35))), text: pn.text, primary: pn.primary });
    });
    let sm = '', hm = '';
    resolvePinCollisions(raw, minTopY, maxBotY).forEach((q) => {
      sm += `<polyline fill="none" stroke="${strokeCol}" stroke-width="1.8" points="${q.ax.toFixed(1)},${q.ay.toFixed(1)} ${((q.ax + q.lx) * 0.5).toFixed(1)},${q.ly.toFixed(1)} ${q.lx.toFixed(1)},${q.ly.toFixed(1)}" /><circle cx="${q.ax.toFixed(1)}" cy="${q.ay.toFixed(1)}" r="6" fill="rgba(56, 189, 248, 0.32)" stroke="${strokeCol}" stroke-width="1.3" /><circle cx="${q.ax.toFixed(1)}" cy="${q.ay.toFixed(1)}" r="3" fill="${dotFill}" stroke="${strokeCol}" stroke-width="1.3" />`;
      hm += `<div class="comp-pin ${q.primary ? '' : 'secondary'}" style="left:${((q.lx / svgW) * 100).toFixed(2)}%; top:${((q.ly / svgH) * 100).toFixed(2)}%;">${q.text}</div>`;
    });
    if (sm !== lastPinSvg) { elPinSvg.innerHTML = sm; lastPinSvg = sm; }
    if (hm !== lastPinHtml) { elPinHtml.innerHTML = hm; lastPinHtml = hm; }
  }

  // =========================================================
  // 10. NARASI SUARA (id-ID) & KONTROL SEGMEN
  // =========================================================
  let fallbackEndTimer = null;

  function speakIndonesian(text, segIndexAtStart) {
    if (fallbackEndTimer) {
      clearTimeout(fallbackEndTimer);
      fallbackEndTimer = null;
    }
    state.speechWordIdx = -1;

    const safeText = String(text || '').trim();
    if (!safeText || !state.voiceOn || !('speechSynthesis' in window)) return;
    try {
      window.speechSynthesis.cancel();
      const utter = new SpeechSynthesisUtterance(safeText);
      utter.lang = 'id-ID';
      utter.rate = 1.03;

      utter.onboundary = (ev) => {
        if (ev.name === 'word') {
          const spokenSoFar = safeText.slice(0, ev.charIndex).trim();
          state.speechWordIdx = spokenSoFar ? spokenSoFar.split(/\s+/).length : 0;
        }
      };

      const advanceAfterSpeech = () => {
        if (state.playing && state.voiceOn && state.segIdx === segIndexAtStart) {
          const totalSegs = SCENARIOS[state.scenarioKey].segments.length;
          selectSegment((state.segIdx + 1) % totalSegs, true);
        }
      };

      utter.onend = () => {
        if (fallbackEndTimer) clearTimeout(fallbackEndTimer);
        fallbackEndTimer = setTimeout(advanceAfterSpeech, 420);
      };

      window.speechSynthesis.speak(utter);

      const wordCount = safeText.split(/\s+/).length;
      const safeMs = Math.max(5500, wordCount * 680 + 1800);
      fallbackEndTimer = setTimeout(advanceAfterSpeech, safeMs);
    } catch (e) {}
  }

  function parseSmartTags(rawText) {
    const out = { text: String(rawText || ''), phase: null, cam: null, explodeAuto: null, pins: [], glowBoost: null };
    const re = /\{\{([^}]+)\}\}/g;
    let m;
    while ((m = re.exec(out.text)) !== null) {
      const tok = m[1].trim();
      const parts = tok.split(':');
      const key = (parts[0] || '').toUpperCase();
      const val = (parts[1] || '').toUpperCase();
      const arg = parts.slice(2).join(':').replace(/^["']|["']$/g, '').trim();
      if (key === 'WAKTU') {
        const map = { PAGI: 'pagi', SIANG: 'siang', SORE: 'sore', MALAM: 'malam_lampu', REKAP: 'rekap' };
        if (map[val]) out.phase = map[val];
      } else if (key === 'LAMPU') {
        out.glowBoost = (val === 'ON' ? 1.5 : 0.0);
      } else if (key === 'BEDAH') {
        out.explodeAuto = (val === 'LAPIS' ? 0.45 : val === 'ATAP' ? 0.28 : 0.0);
      } else if (key === 'SHOT') {
        const cams = {
          UTUH_DEPAN:  { pos: [4.2, 3.6, 8.2], target: [0, 0.85, 0], zoom: 1.04 },
          ATAS_SERONG: { pos: [5.6, 5.4, 7.6], target: [0, 0.7, 0], zoom: 0.98 },
          GESER_KIRI:  { pos: [-2.8, 3.2, 7.8], target: [-0.9, 0.85, 0.2], zoom: 1.18 },
          GESER_KANAN: { pos: [5.2, 3.4, 7.2], target: [0.9, 0.85, 0.2], zoom: 1.15 },
          MUNDUR_UTUH: { pos: [5.8, 4.8, 8.8], target: [0, 0.85, 0], zoom: 0.92 }
        };
        if (cams[val]) out.cam = cams[val];
      } else if (key === 'PIN' && arg) {
        out.pins.push({ key: val === 'DUKUNG' ? 'carport' : 'utama', text: arg, dx: val === 'DUKUNG' ? 54 : -48, dy: val === 'DUKUNG' ? -22 : -34, primary: val !== 'DUKUNG' });
      }
    }
    out.text = out.text.replace(re, '').replace(/\s{2,}/g, ' ').trim();
    return out;
  }

  function selectSegment(idx, shouldSpeak = true) {
    const scen = SCENARIOS[state.scenarioKey]; state.segIdx = idx; state.segElapsed = 0; state.speechWordIdx = -1; state.manualExplode = null;
    const seg = scen.segments[idx], smart = parseSmartTags(seg.smartTags || seg.narration || '');
    const pk = smart.phase || seg.phase || (idx === scen.segments.length - 1 ? 'rekap' : idx === scen.segments.length - 2 ? 'malam_lampu' : idx === 2 ? 'sore' : idx === 1 ? 'siang' : 'pagi');
    const ph = LIGHT_PHASES[pk] || LIGHT_PHASES.pagi;
    state.atmo = ph.atmo; state.glowT = ph.glow; state.skyT.set(ph.sky); state.sunPosT.set(...ph.sunPos); state.sunColT.set(ph.sunCol); state.sunIntT = ph.sunInt; state.hSkyT.set(ph.hSky); state.hGndT.set(ph.hGnd); state.hIntT = ph.hInt;
    stageBox.classList.toggle('night-ui', pk === 'malam_lampu' || pk === 'rekap');
    document.getElementById('segProgressText').textContent = `Babak ${idx + 1} / ${scen.segments.length}`;
    document.getElementById('statusSegPill').textContent = `BABAK ${idx + 1}/${scen.segments.length}`;
    document.getElementById('atmHeadline').textContent = seg.headline || '';
    document.getElementById('atmSpecShort').textContent = seg.shortSpec || '';
    if (seg.theme) applyVisualTheme(seg.theme);
    state.rainActive = Boolean(seg.rain);
    document.querySelectorAll('.seg-btn').forEach((btn, i) => {
      const act = i === idx;
      btn.className = `seg-btn py-1.5 px-1 rounded-xl text-[9.5px] leading-tight border cursor-pointer ${act ? 'bg-[#facc15] text-[#1d1b19] font-extrabold border-[#facc15]' : 'bg-[#292521] text-[#d6cfc4] font-bold border-[#3d3731]'}`;
    });
    updateAllRabUI();
    const c = smart.cam || seg.cam || { pos: [7, 5.5, 7], target: [0, 1, 0], zoom: 1.0 };
    if (smart.glowBoost !== null) state.glowT = smart.glowBoost;
    st.goal.pos.set(...c.pos); st.goal.target.set(...c.target); st.goal.zoom = c.zoom; state.camAnimating = true;
    if (shouldSpeak) speakIndonesian(smart.text || seg.narration || seg.headline || '', idx);
  }
  function applyVisualTheme(theme) {
    state.visualTheme = theme; const isHyb = theme === 'hybrid', isSh = theme === 'shaded', isInk = theme === 'ink', isBp = theme === 'blueprint';
    stageBox.classList.toggle('ink-mode', isInk); stageBox.classList.toggle('blueprint-mode', isBp);
    if (isInk || isBp) stageBox.style.background = '';
    const mk = (on, bp) => `py-1.5 px-1 rounded-xl text-[10px] border cursor-pointer ${on ? (bp ? 'bg-[#38bdf8] text-[#091526] font-extrabold border-[#38bdf8]' : 'bg-[#facc15] text-[#1d1b19] font-extrabold border-[#facc15]') : (bp ? 'bg-[#292521] text-[#38bdf8] font-bold border-[#3d3731]' : 'bg-[#292521] text-[#d6cfc4] font-bold border-[#3d3731]')}`;
    document.getElementById('btnModeHybrid').className = mk(isHyb, false);
    document.getElementById('btnModeShaded').className = mk(isSh, false);
    document.getElementById('btnModeInk').className = mk(isInk, false);
    document.getElementById('btnModeBlueprint').className = mk(isBp, true);
    const inkSliderBox = document.getElementById('inkSliderBox'); inkSliderBox.classList.toggle('hidden', !isInk); inkSliderBox.classList.toggle('flex', isInk);
    dualMeshes.forEach((m) => {
      const u = m.userData; m.material = isInk ? u.inkMat : isBp ? u.blueprintMat : u.shadedMat;
      if (u.bpLines) u.bpLines.visible = isBp && !state.overshoot;
      if (u.edge) { u.edge.material.color.setHex(0x1d1b19); u.edge.material.opacity = isHyb ? 0.65 : 0.23; u.edge.visible = isSh || ((isHyb || isInk) && !state.overshoot); }
      if (u.overEdge) { u.overEdge.material.color.setHex(isBp ? (u.glowNight ? 0xfef08a : 0x38bdf8) : 0x1d1b19); u.overEdge.material.opacity = isBp ? 0.92 : 0.72; u.overEdge.visible = state.overshoot && (isHyb || isBp || (isInk && !u.hasBoxOvershoot)); }
    });
    cadLineMats.forEach((lm) => lm.color.setHex(isInk ? 0x1d1b19 : isBp ? 0x38bdf8 : 0xd95d39));
    cadSprites.forEach((sp) => { sp.material.map = isInk ? sp.userData.inkTex : sp.userData.shadedTex; sp.material.needsUpdate = true; });
    lastPinSvg = ''; lastPinHtml = ''; updateInkDrawVisibility();
  }
  function updateInkDrawVisibility() {
    const p = state.inkDrawProgress, isInk = state.visualTheme === 'ink';
    inkLinesList.forEach((ln) => { ln.visible = isInk && state.overshoot && p >= (ln.userData.drawOrder || 0); });
    dualMeshes.forEach((m) => {
      const u = m.userData; m.visible = !isInk || p >= (u.drawOrder || 0) * 0.95;
      if (isInk) { if (u.edge) u.edge.visible = m.visible && !state.overshoot; if (u.overEdge) u.overEdge.visible = m.visible && state.overshoot && !u.hasBoxOvershoot; }
    });
  }

  // =========================================================
  // 12. PERGANTIAN SKENARIO & EVENT HANDLER
  // =========================================================
  function switchScenario(key, customPayload = null) {
    state.scenarioKey = key;
    const scen = SCENARIOS[key];
    state.budgetJuta = scen.defaultBudget;
    state.segDuration = scen.mode === 'story' ? Math.max(4.0, scen.defaultBudget / scen.segments.length) : 5.5;
    st.grow[0] = 1; st.grow[1] = 0; st.grow[2] = 0; st.grow[3] = 0;
    lastSub = ''; lastChkTotal = ''; lastChkRows = ''; lastPinSvg = ''; lastPinHtml = '';
    state.manualExplode = null;
    state.currentExplode = 0;
    state.cutawayProgress = 0;
    state.rainActive = false;

    const sb = scen.shadowBound || 6.0;
    dirLight.shadow.camera.left = -sb;
    dirLight.shadow.camera.right = sb;
    dirLight.shadow.camera.top = sb;
    dirLight.shadow.camera.bottom = -sb;
    dirLight.shadow.camera.updateProjectionMatrix();
    updateCameraFrustum();
    atmoGroup.scale.setScalar((scen.frustumSize || 8.4) / 8.4);

    document.querySelectorAll('.scen-btn').forEach((btn) => {
      const act = btn.dataset.scen === key;
      const isStoryBtn = btn.dataset.scen === 'pasar_hujan' || btn.dataset.scen === 'hayalan';
      btn.classList.toggle('bg-[#facc15]', act);
      btn.classList.toggle('text-[#1d1b19]', act);
      btn.classList.toggle('border-[#facc15]', act);
      btn.classList.toggle('font-extrabold', act);
      btn.classList.toggle('bg-[#292521]', !act);
      btn.classList.toggle('text-[#d6cfc4]', !act && !isStoryBtn);
      btn.classList.toggle('text-[#38bdf8]', !act && isStoryBtn);
      btn.classList.toggle('border-[#3d3731]', !act);
    });

    if (key === 'warung') {
      buildWarungScenario();
    } else if (key === 'rumah') {
      buildRumahScenario();
    } else if (key === 'pasar_hujan') {
      buildCustomScenario(PASAR_HUJAN_PRESET);
    } else if (key === 'hayalan') {
      buildCustomScenario(HAYALAN_PRESET);
    } else if (key === 'rumah45') {
      buildCustomScenario(RUMAH_45_PRESET);
    } else if (key === 'custom' && customPayload) {
      buildCustomScenario(customPayload);
    }

    document.getElementById('btnToggleCustom').className = `py-2 px-1 rounded-xl text-[10px] border cursor-pointer ${key === 'custom' ? 'bg-[#facc15] text-[#1d1b19] font-extrabold border-[#facc15]' : 'bg-[#292521] text-[#facc15] font-bold border-[#3d3731]'}`;
    const firstTheme = scen.segments[0]?.theme || state.visualTheme || 'hybrid';
    applyVisualTheme(firstTheme);
    rebuildScenarioControlUI();
    selectSegment(0, state.voiceOn);
  }

  document.querySelectorAll('.scen-btn').forEach((btn) => {
    btn.addEventListener('click', () => switchScenario(btn.dataset.scen));
  });

  document.getElementById('btnToggleCustom').addEventListener('click', () => {
    document.getElementById('customBuilderBox').classList.toggle('hidden');
  });

  document.getElementById('btnLoadSampleJson').addEventListener('click', () => {
    document.getElementById('customJsonInput').value = JSON.stringify(SAMPLE_CUSTOM_JSON, null, 2);
    document.getElementById('customStatusMsg').textContent = 'Contoh JSON RAB siap dirender!';
  });

  document.getElementById('btnLoadSampleStory').addEventListener('click', () => { document.getElementById('customJsonInput').value = JSON.stringify(PASAR_HUJAN_PRESET, null, 2); document.getElementById('customStatusMsg').textContent = 'Contoh Cerita siap dirender!'; });
  document.getElementById('btnLoadSampleHayalan').addEventListener('click', () => { document.getElementById('customJsonInput').value = JSON.stringify(HAYALAN_PRESET, null, 2); document.getElementById('customStatusMsg').textContent = 'Contoh Hayalan siap dirender!'; });
  document.getElementById('btnLoadSampleBudget').addEventListener('click', () => { document.getElementById('customJsonInput').value = JSON.stringify(WARUNG_PRESET, null, 2); document.getElementById('customStatusMsg').textContent = 'Contoh Warung siap dirender!'; });

  document.getElementById('btnApplyCustom').addEventListener('click', () => {
    const raw = document.getElementById('customJsonInput').value.trim();
    const statusEl = document.getElementById('customStatusMsg');
    if (!raw) {
      statusEl.textContent = 'Isi JSON terlebih dahulu atau klik Contoh Cerita / RAB.';
      return;
    }
    try {
      const parsed = JSON.parse(raw);
      if (!parsed || !Array.isArray(parsed.objects) || !parsed.objects.length || !Array.isArray(parsed.segments) || !parsed.segments.length) throw new Error('JSON wajib punya objects[] & segments[].');
      SCENARIOS.custom = {
        id: 'custom',
        mode: parsed.mode || 'budget',
        panelTitle: parsed.panelTitle || 'Skenario Kustom',
        kicker: parsed.kicker || 'SKENARIO KUSTOM · 3D ISOMETRIK',
        unitNote: parsed.unitNote || 'Skala Parametrik',
        frustumSize: parsed.frustumSize || 7.2,
        shadowBound: parsed.shadowBound || 4.8,
        explodeStepY: parsed.explodeStepY || [0, 0.55, 1.15, 1.85],
        budgets: parsed.budgets || [
          { val: 10, title: 'Rp 10 Jt', sub: 'Paket A' },
          { val: 20, title: 'Rp 20 Jt', sub: 'Paket B' },
          { val: 35, title: 'Rp 35 Jt', sub: 'Paket C' }
        ],
        defaultBudget: parsed.defaultBudget || 20,
        segments: (parsed.segments || SAMPLE_CUSTOM_JSON.segments).map((s, idx) => ({
          shortBtn: s.shortBtn || `${idx + 1}. Tahap`,
          timeLabel: s.timeLabel || null,
          phase: s.phase || null,
          theme: s.theme || null,
          rain: Boolean(s.rain),
          headline: s.headline || `${idx + 1}. Tahap Skenario`,
          shortSpec: s.shortSpec || 'Detail komponen 3D',
          pct: typeof s.pct === 'number' ? s.pct : 0.2,
          narration: s.narration || s.headline || 'Tahap berikutnya.',
          cam: s.cam || { pos: [5.5, 4.4, 5.5], target: [0, 0.9, 0], zoom: idx === 4 ? 0.92 : 1.12 },
          explodeAuto: s.explodeAuto !== undefined ? s.explodeAuto : idx === 4 ? 0.55 : 0.0,
          cutaway: Boolean(s.cutaway),
          pins: s.pins || []
        }))
      };
      switchScenario('custom', parsed);
      statusEl.textContent = 'Berhasil memuat skenario kustom!';
    } catch (err) {
      statusEl.textContent = `Format JSON tidak valid: ${err.message}`;
    }
  });

  document.getElementById('btnModeShaded').addEventListener('click', () => applyVisualTheme('shaded'));
  document.getElementById('btnModeInk').addEventListener('click', () => applyVisualTheme('ink'));
  document.getElementById('btnModeHybrid').addEventListener('click', () => applyVisualTheme('hybrid'));
  document.getElementById('btnModeBlueprint').addEventListener('click', () => applyVisualTheme('blueprint'));
  document.getElementById('btnOvershoot').addEventListener('click', (e) => { state.overshoot = !state.overshoot; e.target.textContent = `Overshoot: ${state.overshoot ? 'On' : 'Off'}`; e.target.className = `py-1.5 px-2 rounded-xl text-[10px] border cursor-pointer ${state.overshoot ? 'bg-[#facc15] text-[#1d1b19] font-extrabold border-[#facc15]' : 'bg-[#292521] text-[#d6cfc4] font-bold border-[#3d3731]'}`; applyVisualTheme(state.visualTheme); });

  document.getElementById('btnSafeZone').addEventListener('click', (e) => {
    state.safeZone = !state.safeZone;
    document.getElementById('safeZoneOverlay').classList.toggle('visible', state.safeZone);
    e.target.classList.toggle('bg-[#facc15]', state.safeZone);
    e.target.classList.toggle('text-[#1d1b19]', state.safeZone);
  });

  const inkDrawSlider = document.getElementById('inkDrawSlider');
  const inkDrawVal = document.getElementById('inkDrawVal');
  inkDrawSlider.addEventListener('input', (e) => {
    const v = Number(e.target.value);
    state.inkDrawProgress = v / 100;
    inkDrawVal.textContent = `${v}%`;
    updateInkDrawVisibility();
  });

  const explodeSlider = document.getElementById('explodeSlider');
  const explodeVal = document.getElementById('explodeVal');
  explodeSlider.addEventListener('input', (e) => {
    const v = Number(e.target.value);
    state.manualExplode = v / 100;
    explodeVal.textContent = `${v}%`;
  });

  document.getElementById('btnAutoExplode').addEventListener('click', () => {
    state.manualExplode = null;
  });

  document.getElementById('btnPlayPause').addEventListener('click', (e) => {
    state.playing = !state.playing;
    e.target.textContent = state.playing ? '⏸ Pause Alur' : '▶ Play Alur';
    if (!state.playing && 'speechSynthesis' in window) {
      window.speechSynthesis.cancel();
    } else if (state.playing && state.voiceOn) {
      speakIndonesian(SCENARIOS[state.scenarioKey].segments[state.segIdx].narration, state.segIdx);
    }
  });

  document.getElementById('btnVoice').addEventListener('click', (e) => {
    state.voiceOn = !state.voiceOn;
    e.target.textContent = state.voiceOn ? '🔊 Suara ID: On' : '🔇 Suara ID: Off';
    e.target.classList.toggle('bg-[#facc15]', state.voiceOn);
    e.target.classList.toggle('text-[#1d1b19]', state.voiceOn);
    if (state.voiceOn) {
      speakIndonesian(SCENARIOS[state.scenarioKey].segments[state.segIdx].narration, state.segIdx);
    } else if ('speechSynthesis' in window) {
      window.speechSynthesis.cancel();
    }
  });
  document.getElementById('btnResetFlow').addEventListener('click', () => selectSegment(0, state.voiceOn));

  document.getElementById('btnResetCam').addEventListener('click', () => {
    const seg = SCENARIOS[state.scenarioKey].segments[state.segIdx];
    const camCfg = seg.cam || { pos: [6.2, 4.9, 6.4], target: [0, 0.5, 0], zoom: 1.08 };
    st.goal.pos.set(...camCfg.pos);
    st.goal.target.set(...camCfg.target);
    st.goal.zoom = camCfg.zoom;
    state.camAnimating = true;
  });

  // =========================================================
  // 13. LOOP ANIMASI 60 FPS (KAMERA, HUJAN, CUTAWAY, PIN)
  // =========================================================
  let lastTime = performance.now();
  function animate(now) {
    const dt = Math.min(0.05, (now - lastTime) / 1000);
    lastTime = now;
    const elapsedSec = now / 1000;

    const scen = SCENARIOS[state.scenarioKey];
    const seg = scen.segments[state.segIdx];

    if (state.playing) {
      state.segElapsed += dt;
      if (!state.voiceOn && state.segElapsed >= state.segDuration) {
        selectSegment((state.segIdx + 1) % scen.segments.length, false);
      }
    }

    const progress01 = Math.min(1, state.segElapsed / state.segDuration);
    renderKaraokeSubtitle(parseSmartTags(seg.narration || '').text, progress01);
    renderChecklistCard(progress01);

    const lerpK = 1 - Math.exp(-dt * 4.8);
    if (state.camAnimating) {
      camera.position.lerp(st.goal.pos, lerpK);
      controls.target.lerp(st.goal.target, lerpK);
      camera.zoom += (st.goal.zoom - camera.zoom) * lerpK;
      camera.updateProjectionMatrix();
    }
    controls.update();

    // Pertumbuhan 4 Lapisan
    layers.forEach((grp, idx) => {
      const targetGrow = idx <= state.segIdx ? 1.0 : 0.001;
      st.grow[idx] += (targetGrow - st.grow[idx]) * (1 - Math.exp(-dt * 6.8));
      const g = st.grow[idx];
      grp.visible = g > 0.02;
      grp.scale.y = Math.max(0.001, g);
    });

    // Cahaya 4 Waktu, Glow Malam & Partikel Atmosfer
    state.skyC.lerp(state.skyT, lerpK);
    dirLight.position.lerp(state.sunPosT, lerpK); dirLight.color.lerp(state.sunColT, lerpK); dirLight.intensity += (state.sunIntT - dirLight.intensity) * lerpK;
    hemiLight.color.lerp(state.hSkyT, lerpK); hemiLight.groundColor.lerp(state.hGndT, lerpK); hemiLight.intensity += (state.hIntT - hemiLight.intensity) * lerpK;
    fillLight.intensity += ((state.atmo === 'night' ? 0.16 : 0.44) - fillLight.intensity) * lerpK;
    if (state.visualTheme === 'hybrid' || state.visualTheme === 'shaded') stageBox.style.background = '#' + state.skyC.getHexString();
    state.glowC += (state.glowT - state.glowC) * lerpK;
    dualMeshes.forEach((m) => {
      const u = m.userData; if (!u.glowNight) return;
      if (u.shadedMat.emissiveMap) { u.shadedMat.emissiveIntensity = u.baseEmissiveIntensity * 0.55 + state.glowC * 0.85; }
      else if (u.baseEmissiveIntensity > 0) { u.shadedMat.emissiveIntensity = u.baseEmissiveIntensity * 0.45 + state.glowC * 0.95; }
      else { u.shadedMat.emissive.setHex(0xffc94d); u.shadedMat.emissiveIntensity = state.glowC * 1.15; }
    });
    glowLights.forEach((pl) => { pl.intensity = (state.visualTheme === 'hybrid' || state.visualTheme === 'shaded') ? state.glowC * 2.1 : 0; });
    stepParticles(dt, elapsedSec);

    // Explode Lapisan
    const targetExplode = state.manualExplode !== null ? state.manualExplode : (seg.explodeAuto || 0);
    state.currentExplode += (targetExplode - state.currentExplode) * lerpK;

    if (state.manualExplode === null) {
      const pct = Math.round(state.currentExplode * 100);
      explodeSlider.value = String(pct);
      explodeVal.textContent = `${pct}%`;
    }

    const stepY = scen.explodeStepY || [0, 0.72, 1.48, 2.25];
    layers.forEach((grp, idx) => {
      grp.position.y = state.currentExplode * (stepY[idx] || 0);
    });

    // Sliding Cutaway
    const targetCutaway = seg.cutaway ? 1.0 : 0.0;
    state.cutawayProgress += (targetCutaway - state.cutawayProgress) * lerpK;

    for (const hook of frameHooks) {
      hook(elapsedSec);
    }

    updateMultiPins();
    renderer.render(scene, camera);
    requestAnimationFrame(animate);
  }

  switchScenario('warung');
  state.skyC.copy(state.skyT);
  requestAnimationFrame(animate);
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
  <title>AAPE 3D Isometrik Studio — Unified ATM Explainer Engine v2.1</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600;700;800;900&family=JetBrains+Mono:wght@600;700;800&display=swap" rel="stylesheet" />

  <script type="importmap">
    {
      "imports": {
        "three": "https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js",
        "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"
      }
    }
  </script>

  <style>
    * {
      box-sizing: border-box;
      -webkit-tap-highlight-color: transparent;
    }

    body {
      margin: 0;
      padding: 14px;
      min-height: 100dvh;
      background: #121110;
      color: #f3eee4;
      font-family: 'Inter', system-ui, -apple-system, sans-serif;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .mono {
      font-family: 'JetBrains Mono', ui-monospace, monospace;
    }

    .studio-shell {
      width: 100%;
      max-width: 1000px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 16px;
    }

    @media (min-width: 900px) {
      .studio-shell {
        flex-direction: row;
        align-items: stretch;
        gap: 22px;
      }
    }

    /* Panggung Potret 9:16 (Shaded / Ink Paper / Blueprint Malam) */
    .stage-9-16 {
      position: relative;
      width: 100%;
      max-width: 410px;
      aspect-ratio: 9 / 16;
      border-radius: 22px;
      overflow: hidden;
      border: 2px solid #2e2a26;
      background: #e6dfd3;
      box-shadow: 0 28px 65px rgba(0, 0, 0, 0.78);
      touch-action: none;
      flex-shrink: 0;
      transition: background 0.45s ease, border-color 0.35s ease;
    }

    .stage-9-16.ink-mode {
      background: #f3eee4;
      border-color: #1d1b19;
    }

    .stage-9-16.blueprint-mode {
      background: radial-gradient(circle at 50% 35%, #132c4e 0%, #091526 100%);
      border-color: #38bdf8;
    }

    #glMount, #glMount canvas {
      position: absolute;
      inset: 0;
      width: 100% !important;
      height: 100% !important;
      display: block;
    }

    #pinSvg {
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: 9;
    }

    /* 1. Borderless Top-Left Editorial Header */
    .atm-header {
      position: absolute;
      top: 14px;
      left: 14px;
      width: 64%;
      z-index: 15;
      pointer-events: none;
      color: #1d1b19;
    }

    .atm-kicker {
      font-family: 'JetBrains Mono', monospace;
      font-size: 9.5px;
      font-weight: 800;
      letter-spacing: 0.04em;
      text-transform: uppercase;
      color: #b84422;
      line-height: 1.2;
      text-shadow: 0 1px 0 rgba(255, 255, 255, 0.65);
      transition: color 0.3s ease;
    }

    .ink-mode .atm-kicker {
      color: #1d1b19;
    }

    .blueprint-mode .atm-kicker {
      color: #38bdf8;
      text-shadow: none;
    }

    .atm-headline {
      font-size: 17px;
      font-weight: 900;
      line-height: 1.12;
      letter-spacing: -0.025em;
      color: #181614;
      margin-top: 2px;
      text-shadow: 0 1px 0 rgba(255, 255, 255, 0.7);
      transition: color 0.3s ease;
    }

    .blueprint-mode .atm-headline {
      color: #f0f9ff;
      text-shadow: 0 2px 10px rgba(56, 189, 248, 0.35);
    }

    .atm-subspec {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      margin-top: 5px;
      background: rgba(255, 252, 247, 0.86);
      backdrop-filter: blur(6px);
      border: 1.5px solid #1d1b19;
      border-radius: 7px;
      padding: 2.5px 7px;
      font-size: 10px;
      font-weight: 700;
      color: #1d1b19;
      box-shadow: 2px 2px 0 rgba(29, 27, 25, 0.16);
      transition: all 0.3s ease;
    }

    .blueprint-mode .atm-subspec {
      background: rgba(11, 25, 44, 0.88);
      border-color: #38bdf8;
      color: #e0f2fe;
      box-shadow: 2px 2px 0 rgba(56, 189, 248, 0.25);
    }

    /* 2. Top-Right Status Capsule */
    .atm-status-wrap {
      position: absolute;
      top: 14px;
      right: 12px;
      z-index: 15;
      display: flex;
      flex-direction: column;
      align-items: flex-end;
      gap: 4px;
      pointer-events: none;
    }

    .atm-pill-dark {
      background: #181614;
      color: #facc15;
      border: 1.5px solid #181614;
      border-radius: 999px;
      padding: 3px 9px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 9.5px;
      font-weight: 800;
      letter-spacing: 0.03em;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.18);
    }

    .blueprint-mode .atm-pill-dark {
      background: #0f294a;
      color: #38bdf8;
      border-color: #38bdf8;
    }

    .atm-pill-light {
      background: rgba(255, 252, 247, 0.92);
      color: #1d1b19;
      border: 1.5px solid #1d1b19;
      border-radius: 999px;
      padding: 2px 8px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 9px;
      font-weight: 800;
    }

    .blueprint-mode .atm-pill-light {
      background: rgba(11, 25, 44, 0.9);
      color: #fef08a;
      border-color: #38bdf8;
    }

    /* 3. Floating 3D Component Pins */
    #pinHtmlLayer {
      position: absolute;
      inset: 0;
      z-index: 11;
      pointer-events: none;
    }

    .comp-pin {
      position: absolute;
      transform: translate(-50%, -50%);
      background: #facc15;
      color: #1d1b19;
      border: 1.5px solid #1d1b19;
      border-radius: 6px;
      padding: 2.5px 7px;
      font-family: 'JetBrains Mono', monospace;
      font-size: 9.5px;
      font-weight: 800;
      letter-spacing: 0.02em;
      white-space: nowrap;
      box-shadow: 2px 2px 0 #1d1b19;
      transition: opacity 0.2s ease, transform 0.15s ease;
    }

    .comp-pin.secondary {
      background: #fffdf8;
      color: #1d1b19;
    }

    .blueprint-mode .comp-pin {
      background: #0f294a;
      color: #7dd3fc;
      border-color: #38bdf8;
      box-shadow: 2px 2px 0 #38bdf8;
    }

    .blueprint-mode .comp-pin.secondary {
      background: #091526;
      color: #fef08a;
      border-color: #fef08a;
      box-shadow: 2px 2px 0 #fef08a;
    }

    /* 4. Segmen 5 Closing Checklist Card (1 - 5 Sequential Highlight) */
    .checklist-card {
      position: absolute;
      top: 84px;
      left: 12px;
      right: 12px;
      z-index: 14;
      background: rgba(255, 252, 247, 0.96);
      backdrop-filter: blur(8px);
      color: #1d1b19;
      border: 2px solid #1d1b19;
      border-radius: 14px;
      padding: 8px 10px;
      box-shadow: 4px 4px 0 #1d1b19;
      pointer-events: none;
      display: none;
    }

    .blueprint-mode .checklist-card {
      background: rgba(11, 25, 44, 0.94);
      color: #e0f2fe;
      border-color: #38bdf8;
      box-shadow: 4px 4px 0 #38bdf8;
    }

    .checklist-card.visible {
      display: block;
      animation: popIn 0.24s cubic-bezier(0.2, 0.9, 0.3, 1);
    }

    @keyframes popIn {
      from { opacity: 0; transform: translateY(-8px) scale(0.97); }
      to { opacity: 1; transform: translateY(0) scale(1); }
    }

    .chk-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
      padding: 3.5px 6px;
      border-radius: 7px;
      font-size: 10.5px;
      font-weight: 700;
      transition: background-color 0.15s ease, transform 0.15s ease;
    }

    .chk-row.active {
      background: #facc15;
      color: #1d1b19;
      font-weight: 800;
      box-shadow: 1.5px 1.5px 0 #1d1b19;
      transform: scale(1.015);
    }

    .blueprint-mode .chk-row.active {
      background: #38bdf8;
      color: #091526;
      box-shadow: 1.5px 1.5px 0 #fef08a;
    }

    .chk-num {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 16px;
      height: 16px;
      border-radius: 4px;
      background: #1d1b19;
      color: #facc15;
      font-family: 'JetBrains Mono', monospace;
      font-size: 9.5px;
      font-weight: 800;
      flex-shrink: 0;
    }

    /* 5. Bottom 1-Line Karaoke Subtitle (Safe-Zone 9:16) */
    .subtitle-band {
      position: absolute;
      left: 10px;
      right: 10px;
      bottom: 30px;
      z-index: 15;
      display: flex;
      justify-content: center;
      pointer-events: none;
    }

    .sub-line {
      display: inline-flex;
      flex-wrap: nowrap;
      align-items: center;
      justify-content: center;
      gap: 4px;
      background: rgba(20, 18, 16, 0.93);
      border: 1.5px solid rgba(255, 255, 255, 0.16);
      border-radius: 11px;
      padding: 5px 7px;
      box-shadow: 0 8px 20px rgba(0, 0, 0, 0.32);
      max-width: 100%;
    }

    .sub-pill {
      color: #f7f3eb;
      border-radius: 6px;
      padding: 2.5px 6px;
      font-size: 13.5px;
      font-weight: 800;
      line-height: 1.15;
      letter-spacing: -0.01em;
      white-space: nowrap;
      transition: transform 0.1s ease, background-color 0.1s ease, color 0.1s ease;
    }

    .sub-pill.active {
      background: #facc15;
      color: #1d1b19;
      transform: scale(1.06);
      box-shadow: 1.5px 1.5px 0 #1d1b19;
    }

    /* 6. Safe-Zone 9:16 Overlay */
    .safe-zone-overlay {
      position: absolute;
      inset: 0;
      z-index: 16;
      pointer-events: none;
      display: none;
    }
    .safe-zone-overlay.visible {
      display: block;
    }
    .sz-top {
      position: absolute;
      top: 0; left: 0; right: 0; height: 11%;
      border-bottom: 1.5px dashed #0284c7;
      background: rgba(2, 132, 199, 0.08);
    }
    .sz-cam-limit {
      position: absolute;
      top: 64%; left: 0; right: 0;
      border-top: 1.5px dashed #dc2626;
    }
    .sz-sub-area {
      position: absolute;
      top: 82%; bottom: 3%; left: 3%; right: 3%;
      border: 2px dashed #eab308;
      background: rgba(250, 204, 21, 0.1);
      border-radius: 10px;
    }

    /* Panel Kontrol Eksternal */
    .control-panel {
      width: 100%;
      max-width: 410px;
      background: #1b1917;
      border: 1.5px solid #2e2a26;
      border-radius: 22px;
      padding: 15px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 10px;
    }

    @media (min-width: 900px) {
      .control-panel {
        max-width: 470px;
      }
    }

    input[type="range"] {
      accent-color: #d95d39;
    }
  </style>
</head>
<body>

<main class="studio-shell">
  <!-- Panggung Potret 9:16 -->
  <section class="stage-9-16" id="stageBox" aria-label="Viewport 3D Isometrik 9:16">
    <div id="glMount"></div>
    <svg id="pinSvg" viewBox="0 0 410 729" preserveAspectRatio="none"></svg>
    <div id="pinHtmlLayer"></div>

    <!-- Top-Left Borderless Editorial Header -->
    <header class="atm-header">
      <div class="atm-kicker" id="atmKicker">WARUNG SOSIS BAKAR · LT 7,5 M²</div>
      <h1 class="atm-headline" id="atmHeadline">1. Tapak &amp; Lahan Usaha</h1>
      <div class="atm-subspec" id="atmSubspec">
        <span class="mono font-extrabold text-[#b84422]" id="atmPctBadge">16% · Rp 4,0 Jt</span>
        <span class="truncate max-w-[155px]" id="atmSpecShort">Paving blok &amp; drainase</span>
      </div>
    </header>

    <!-- Top-Right Status Capsule -->
    <div class="atm-status-wrap">
      <div class="atm-pill-dark" id="statusSegPill">BABAK 1/5</div>
      <div class="atm-pill-light" id="statusBudgetPill">Rp 25,0 Jt</div>
    </div>

    <!-- Segmen 5 Closing Checklist Card -->
    <aside class="checklist-card" id="checklistCard">
      <div class="flex items-center justify-between mb-1.5 pb-1 border-b border-current/15">
        <span class="mono text-[9.5px] font-extrabold uppercase tracking-wider text-[#b84422]" id="chkHeaderTitle">
          REKAP 5 POS ANGGARAN
        </span>
        <span class="mono text-[10.5px] font-black bg-[#1d1b19] text-[#facc15] px-2 py-0.5 rounded" id="chkTotalBadge">
          TOTAL Rp 25,0 Jt
        </span>
      </div>
      <div class="space-y-1" id="checklistRows"></div>
    </aside>

    <!-- Safe-Zone 9:16 Guide -->
    <div class="safe-zone-overlay" id="safeZoneOverlay">
      <div class="sz-top"><span class="mono text-[8.5px] font-bold bg-sky-500 text-black px-1.5 py-0.5 rounded-br">HEADER &lt; 11%</span></div>
      <div class="sz-cam-limit"><span class="mono float-right text-[8.5px] font-bold bg-red-600 text-white px-1.5 py-0.5 rounded-bl">BATAS SUBJEK y &lt; 0.64</span></div>
      <div class="sz-sub-area"><span class="mono ml-2 mt-1 inline-block text-[8.5px] font-extrabold bg-[#facc15] text-black px-1.5 py-0.5 rounded">ZONA AMAN SUBTITLE 1 BARIS</span></div>
    </div>

    <!-- Bottom 1-Line Karaoke Subtitle -->
    <div class="subtitle-band" id="subtitleBand"></div>
  </section>

  <!-- Panel Kontrol Produksi -->
  <aside class="control-panel">
    <div class="space-y-2">
      <div class="flex items-center justify-between gap-2">
        <div>
          <span class="mono text-[9.5px] font-extrabold uppercase tracking-wider text-[#facc15]">Unified AAPE Engine · ATM v2.1</span>
          <h2 class="text-sm font-extrabold text-[#f7f3eb]" id="panelScenarioTitle">Skenario 1: Warung Sosis Bakar</h2>
        </div>
        <button id="btnResetCam" class="px-2.5 py-1.5 rounded-lg bg-[#292521] hover:bg-[#36302b] text-[10.5px] font-bold text-[#e6dfd5] border border-[#3d3731] cursor-pointer">
          Reset Kamera
        </button>
      </div>

      <!-- Pilihan Skenario (4 Tombol: Warung, Rumah, Cerita Mikro, + JSON) -->
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-1.5" id="scenarioSwitchGroup">
        <button data-scen="warung" class="scen-btn py-2 px-1.5 rounded-xl bg-[#facc15] text-[#1d1b19] font-extrabold text-[10px] border border-[#facc15] cursor-pointer">
          1. Warung
        </button>
        <button data-scen="rumah" class="scen-btn py-2 px-1.5 rounded-xl bg-[#292521] text-[#d6cfc4] font-bold text-[10px] border border-[#3d3731] cursor-pointer">
          2. Rumah 42
        </button>
        <button data-scen="pasar_hujan" class="scen-btn py-2 px-1.5 rounded-xl bg-[#292521] text-[#38bdf8] font-bold text-[10px] border border-[#3d3731] cursor-pointer">
          3. Cerita Mikro
        </button>
        <button id="btnToggleCustom" class="py-2 px-1.5 rounded-xl bg-[#292521] hover:bg-[#332e29] text-[#facc15] font-bold text-[10px] border border-[#3d3731] cursor-pointer">
          + JSON
        </button>
      </div>
    </div>

    <!-- Editor Skenario Kustom (JSON / Instruksi) -->
    <div id="customBuilderBox" class="hidden bg-[#141210] rounded-xl p-2.5 border border-[#facc15]/40 space-y-2">
      <div class="flex items-center justify-between">
        <span class="mono text-[10px] font-bold text-[#facc15]">Editor Skenario Kustom (JSON / Instruksi)</span>
        <div class="flex gap-2">
          <button id="btnLoadSampleStory" class="mono text-[9.5px] underline text-[#38bdf8] hover:text-white cursor-pointer">
            Contoh Cerita
          </button>
          <button id="btnLoadSampleJson" class="mono text-[9.5px] underline text-[#d6cfc4] hover:text-white cursor-pointer">
            Contoh RAB
          </button>
        </div>
      </div>
      <textarea id="customJsonInput" rows="5" class="w-full bg-[#1f1c19] text-[#f3eee4] mono text-[10px] p-2 rounded-lg border border-[#35302a] focus:outline-none focus:border-[#facc15]" placeholder="Tempel JSON skenario di sini..."></textarea>
      <div class="flex items-center justify-between gap-2">
        <span id="customStatusMsg" class="text-[10px] text-[#b8afa3] truncate">Mendukung mode RAB &amp; Cerita Mikro.</span>
        <button id="btnApplyCustom" class="px-3 py-1.5 rounded-lg bg-[#facc15] text-[#1d1b19] font-extrabold text-[10.5px] cursor-pointer shrink-0">
          Render Skenario
        </button>
      </div>
    </div>

    <!-- Preset Skala Anggaran / Durasi Cerita -->
    <div>
      <div class="flex items-center justify-between mb-1">
        <span class="text-[10.5px] font-bold text-[#b8afa3]" id="panelScaleLabel">Skala Anggaran / RAB Dinamis</span>
        <span class="mono text-[10px] text-[#facc15]" id="panelPerUnitNote">LT 7,5 m²</span>
      </div>
      <div class="grid grid-cols-3 gap-1.5" id="budgetGroup"></div>
    </div>

    <!-- Navigasi 5 Segmen -->
    <div class="space-y-1">
      <div class="flex items-center justify-between">
        <span class="text-[10.5px] font-bold text-[#b8afa3]">5 Babak Alur Bedah &amp; Orbit Kamera</span>
        <span class="mono text-[10px] text-[#facc15]" id="segProgressText">Babak 1 / 5</span>
      </div>
      <div class="grid grid-cols-5 gap-1.5" id="segBtnGroup"></div>
    </div>

    <!-- Rincian 5 Pos / Alur Cerita -->
    <div class="bg-[#141210] rounded-xl p-2.5 border border-[#2e2a26] space-y-1 text-[10.5px]">
      <div class="flex items-center justify-between pb-1 border-b border-white/10">
        <span class="font-bold text-[#d6cfc4]" id="panelBreakdownTitle">Rincian 5 Pos Anggaran</span>
        <span class="mono font-extrabold text-[#facc15]" id="panelTotalBudget">Rp 25,0 Jt</span>
      </div>
      <div id="panelRabRows" class="space-y-0.5"></div>
    </div>

    <!-- Kontrol Mode Visual (4 Tombol: Shaded, Ink Paper, Blueprint, Safe-Zone) & Explode -->
    <div class="space-y-2">
      <div class="grid grid-cols-4 gap-1.5">
        <button id="btnModeShaded" class="py-1.5 px-1.5 rounded-xl bg-[#facc15] text-[#1d1b19] font-extrabold text-[10px] border border-[#facc15] cursor-pointer">
          Shaded
        </button>
        <button id="btnModeInk" class="py-1.5 px-1.5 rounded-xl bg-[#292521] text-[#d6cfc4] font-bold text-[10px] border border-[#3d3731] cursor-pointer">
          Ink Paper
        </button>
        <button id="btnModeBlueprint" class="py-1.5 px-1.5 rounded-xl bg-[#292521] text-[#38bdf8] font-bold text-[10px] border border-[#3d3731] cursor-pointer">
          Blueprint
        </button>
        <button id="btnSafeZone" class="py-1.5 px-1.5 rounded-xl bg-[#292521] text-[#d6cfc4] font-bold text-[10px] border border-[#3d3731] cursor-pointer">
          Safe-Zone
        </button>
      </div>

      <div id="inkSliderBox" class="hidden items-center gap-2 bg-[#141210] px-3 py-1.5 rounded-xl border border-[#2e2a26]">
        <label for="inkDrawSlider" class="text-[10.5px] font-bold text-[#d6cfc4] whitespace-nowrap">Ink Draw</label>
        <input id="inkDrawSlider" type="range" min="0" max="100" value="100" class="flex-1 cursor-pointer" />
        <span id="inkDrawVal" class="mono text-[10.5px] font-extrabold text-[#facc15] w-9 text-right">100%</span>
      </div>

      <div class="flex items-center gap-2 bg-[#141210] px-3 py-1.5 rounded-xl border border-[#2e2a26]">
        <label for="explodeSlider" class="text-[10.5px] font-bold text-[#d6cfc4] whitespace-nowrap">Bedah Lapisan</label>
        <input id="explodeSlider" type="range" min="0" max="100" value="0" class="flex-1 cursor-pointer" />
        <span id="explodeVal" class="mono text-[10.5px] font-extrabold text-[#facc15] w-8 text-right">0%</span>
        <button id="btnAutoExplode" class="mono text-[9.5px] px-1.5 py-0.5 rounded bg-[#292521] text-[#facc15] border border-[#3d3731] cursor-pointer" title="Kembalikan ke mode otomatis per babak">
          Auto
        </button>
      </div>
    </div>

    <!-- Pemutar & Narasi Suara -->
    <div class="grid grid-cols-2 gap-2">
      <button id="btnPlayPause" class="py-2 px-3 rounded-xl bg-[#d95d39] hover:bg-[#c5502e] text-white font-extrabold text-xs cursor-pointer transition">
        ⏸ Pause Alur
      </button>
      <button id="btnVoice" class="py-2 px-3 rounded-xl bg-[#292521] hover:bg-[#36302b] text-[#f3eee4] font-bold text-xs border border-[#3d3731] cursor-pointer transition">
        🔇 Suara ID: Off
      </button>
    </div>
  </aside>
</main>

<script type="module">
  import * as THREE from 'three';
  import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

  // =========================================================
  // 1. DEFINISI SKENARIO (WARUNG, RUMAH & CERITA MIKRO v2.1)
  // =========================================================
  const PASAR_HUJAN_PRESET = {
    id: 'pasar_hujan',
    mode: 'story',
    panelTitle: 'Cerita Mikro: Sudut Pasar Pagi → Hujan Malam',
    kicker: 'CERITA FIKSI MIKRO · BLOK SUDUT KOTA',
    unitNote: 'Durasi ~38 Detik · 5 Babak Orbit_Step',
    frustumSize: 8.4,
    shadowBound: 5.5,
    explodeStepY: [0, 0.28, 0.62, 1.05],
    budgets: [
      { val: 30, title: '30 Detik', sub: 'Shorts Cepat' },
      { val: 38, title: '38 Detik', sub: 'Standar Reels' },
      { val: 45, title: '45 Detik', sub: 'Narasi Lambat' }
    ],
    defaultBudget: 38,
    objects: [
      { layer: 1, type: 'box', size: [4.0, 0.08, 4.0], pos: [0, -0.04, 0], color: '#475569' },
      { layer: 1, type: 'box', size: [2.8, 0.06, 2.8], pos: [-0.45, 0.03, -0.45], color: '#e2dcd0', pin: 'trotoar' },
      { layer: 1, type: 'box', size: [2.85, 0.04, 0.14], pos: [-0.45, 0.02, 1.02], color: '#334155', pin: 'selokan' },
      { layer: 1, type: 'box', size: [0.55, 0.015, 0.16], pos: [0.2, 0.01, 1.38], color: '#f8fafc' },
      { layer: 1, type: 'box', size: [0.55, 0.015, 0.16], pos: [0.9, 0.01, 1.38], color: '#f8fafc' },

      { layer: 2, type: 'box', size: [1.45, 1.35, 1.35], pos: [-0.95, 0.73, -0.95], color: '#d6c7b2', pin: 'kedai' },
      { layer: 2, type: 'box', size: [0.75, 0.52, 0.06], pos: [-0.95, 0.82, -0.26], color: '#fde047', glowNight: true, pin: 'jendela' },
      { layer: 2, type: 'box', size: [1.15, 0.48, 0.62], pos: [0.35, 0.30, -0.85], color: '#9c663b', pin: 'lapak' },
      { layer: 2, type: 'sph', size: [0.14], pos: [0.12, 0.62, -0.85], color: '#f97316' },
      { layer: 2, type: 'sph', size: [0.14], pos: [0.55, 0.62, -0.85], color: '#22c55e' },
      { layer: 2, type: 'box', size: [0.75, 0.26, 0.28], pos: [-0.95, 0.19, 0.22], color: '#b87a4b' },

      { layer: 3, type: 'box', size: [1.62, 0.14, 1.52], pos: [-0.95, 1.48, -0.95], color: '#c2593b', rot: [0.06, 0, -0.06] },
      { layer: 3, type: 'box', size: [1.32, 0.05, 0.88], pos: [0.35, 1.24, -0.82], color: '#facc15', rot: [0.16, 0, 0], pin: 'tenda' },
      { layer: 3, type: 'cyl', size: [0.025, 0.025, 1.18], pos: [-0.22, 0.65, -0.45], color: '#334155' },
      { layer: 3, type: 'cyl', size: [0.025, 0.025, 1.18], pos: [0.92, 0.65, -0.45], color: '#334155' },
      { layer: 3, type: 'cyl', size: [0.08, 0.11, 0.85], pos: [0.68, 0.48, 0.48], color: '#78350f' },
      { layer: 3, type: 'sph', size: [0.42], pos: [0.68, 1.05, 0.48], color: '#4d7c3f', pin: 'pohon' },
      { layer: 3, type: 'cyl', size: [0.03, 0.045, 1.65], pos: [1.25, 0.84, 0.85], color: '#1e293b' },
      { layer: 3, type: 'sph', size: [0.11], pos: [1.25, 1.68, 0.85], color: '#fef08a', glowNight: true, pin: 'lampu' },

      { layer: 4, type: 'cyl', size: [0.015, 0.015, 0.72], pos: [-0.25, 0.42, 0.45], color: '#1e293b' },
      { layer: 4, type: 'cyl', size: [0.04, 0.34, 0.16], pos: [-0.25, 0.78, 0.45], color: '#38bdf8', pin: 'payung' },
      { layer: 4, type: 'sph', size: [0.38], pos: [-0.35, 2.35, -0.25], color: '#64748b', pin: 'awan' },
      { layer: 4, type: 'sph', size: [0.32], pos: [0.12, 2.30, -0.15], color: '#94a3b8' },
      { layer: 4, type: 'sph', size: [0.30], pos: [-0.75, 2.28, -0.35], color: '#475569' },
      { layer: 4, type: 'sph', size: [0.09], pos: [-0.95, 1.28, -0.18], color: '#facc15', glowNight: true, pin: 'lentera' }
    ],
    segments: [
      {
        shortBtn: '1. Subuh',
        timeLabel: '05:30 SUBUH',
        theme: 'ink',
        rain: false,
        headline: '1. Sunyi Subuh di Sudut Jalan',
        shortSpec: 'Sketsa kertas krem · Kabut tipis',
        pct: 0.15,
        narration: 'Pukul lima pagi, trotoar sudut kota masih sunyi bagai sketsa di atas kertas krem.',
        cam: { pos: [6.5, 5.2, 6.5], target: [0.0, 0.3, 0.0], zoom: 1.08 },
        explodeAuto: 0.0,
        pins: [
          { key: 'trotoar', text: 'TROTOAR SUDUT', dx: 56, dy: -34, primary: true },
          { key: 'selokan', text: 'DRAINASE KOTA', dx: -62, dy: -30, primary: false }
        ]
      },
      {
        shortBtn: '2. Pagi',
        timeLabel: '08:00 PAGI',
        theme: 'shaded',
        rain: false,
        headline: '2. Kedai & Lapak Pagi Terbuka',
        shortSpec: 'Orbit Timur Laut · Aroma kopi & buah',
        pct: 0.25,
        narration: 'Mentari pagi menghangatkan kedai sudut, sementara lapak sayur dan buah mulai ditata.',
        cam: { pos: [6.0, 4.6, -5.8], target: [-0.2, 0.65, -0.5], zoom: 1.18 },
        explodeAuto: 0.0,
        pins: [
          { key: 'kedai', text: 'KEDAI SUDUT', dx: 60, dy: -36, primary: true },
          { key: 'lapak', text: 'LAPAK BUAH', dx: -64, dy: -32, primary: false }
        ]
      },
      {
        shortBtn: '3. Siang',
        timeLabel: '13:00 SIANG',
        theme: 'shaded',
        rain: false,
        headline: '3. Terik Siang di Bawah Tenda',
        shortSpec: 'Orbit Barat Laut · Pohon peneduh',
        pct: 0.25,
        narration: 'Menjelang siang, tenda kuning dan pohon rindang menaungi hiruk pikuk pembeli di persimpangan.',
        cam: { pos: [-6.2, 4.8, -5.6], target: [0.1, 0.85, -0.2], zoom: 1.15 },
        explodeAuto: 0.0,
        pins: [
          { key: 'tenda', text: 'TENDA PASAR', dx: 62, dy: -34, primary: true },
          { key: 'pohon', text: 'POHON PENEDUH', dx: -64, dy: -30, primary: false }
        ]
      },
      {
        shortBtn: '4. Sore',
        timeLabel: '17:30 SORE',
        theme: 'blueprint',
        rain: true,
        headline: '4. Awan Gelap & Hujan Sore',
        shortSpec: 'Orbit Barat Daya · Rintik hujan turun',
        pct: 0.20,
        narration: 'Awan mendung menggantung rendah dan hujan sore mengubah suasana menjadi biru temaram.',
        cam: { pos: [-6.0, 5.0, 6.2], target: [0.0, 1.05, 0.1], zoom: 1.12 },
        explodeAuto: 0.0,
        pins: [
          { key: 'awan', text: 'AWAN HUJAN', dx: 58, dy: -24, primary: true },
          { key: 'payung', text: 'PAYUNG TEDUH', dx: -64, dy: -32, primary: false }
        ]
      },
      {
        shortBtn: '5. Malam',
        timeLabel: '21:00 MALAM',
        theme: 'blueprint',
        rain: true,
        headline: '5. Blueprint Malam & Cahaya Hangat',
        shortSpec: 'Zoom-Out Penuh · Lampu jalan menyala',
        pct: 0.15,
        narration: 'Di bawah blueprint malam yang tenang, lampu jalan dan jendela kedai menjaga hangatnya sudut kota.',
        cam: { pos: [7.6, 6.6, 7.6], target: [0.0, 1.15, 0.0], zoom: 0.90 },
        explodeAuto: 0.35,
        pins: [
          { key: 'lampu', text: 'LAMPU JALAN', dx: 60, dy: -32, primary: true },
          { key: 'lentera', text: 'LENTERA KEDAI', dx: -64, dy: -24, primary: false }
        ]
      }
    ]
  };

  const SCENARIOS = {
    warung: {
      id: 'warung',
      mode: 'budget',
      panelTitle: 'Skenario 1: Warung Sosis Bakar',
      kicker: 'WARUNG SOSIS BAKAR · LT 7,5 M²',
      unitNote: 'Lahan 2,5 × 3,0 m (7,5 m²)',
      frustumSize: 7.7,
      shadowBound: 4.8,
      explodeStepY: [0, 0.72, 1.48, 2.25],
      budgets: [
        { val: 15, title: 'Rp 15 Jt', sub: 'Gerobak' },
        { val: 25, title: 'Rp 25 Jt', sub: 'Booth Mini' },
        { val: 45, title: 'Rp 45 Jt', sub: 'Kedai' }
      ],
      defaultBudget: 25,
      segments: [
        {
          shortBtn: '1. Tapak',
          headline: '1. Tapak & Lahan Usaha',
          shortSpec: 'Paving blok 2,5×3m & drainase',
          pct: 0.16,
          narration: 'Lahan dua setengah kali tiga meter disiapkan dengan lantai paving bersih dan saluran air.',
          cam: { pos: [6.2, 4.9, 6.4], target: [0.0, 0.35, 0.1], zoom: 1.08 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'paving', text: 'PAVING BLOK', dx: 55, dy: -36, primary: true },
            { key: 'drain', text: 'DRAINASE', dx: -64, dy: -34, primary: false }
          ]
        },
        {
          shortBtn: '2. Booth',
          headline: '2. Booth & Etalase Kaca',
          shortSpec: 'Rangka hollow, kayu & etalase',
          pct: 0.32,
          narration: 'Booth kayu berangka hollow dan etalase kaca menampilkan deretan sosis jumbo siap bakar.',
          cam: { pos: [5.4, 4.5, 6.2], target: [0.1, 0.85, 0.25], zoom: 1.24 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'etalase', text: 'ETALASE SOSIS', dx: 62, dy: -42, primary: true },
            { key: 'saus', text: '4 BOTOL SAUS', dx: -68, dy: -32, primary: false }
          ]
        },
        {
          shortBtn: '3. Grill',
          headline: '3. Mesin Panggang & Dapur',
          shortSpec: 'Grill infrared 4 tungku & exhaust',
          pct: 0.26,
          narration: 'Panggangan infrared empat tungku memanggang sosis merata di bawah cerobong asap stainless.',
          cam: { pos: [5.0, 4.6, 5.5], target: [-0.2, 1.15, -0.3], zoom: 1.32 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'grill', text: 'GRILL 4 TUNGKU', dx: 64, dy: -26, primary: true },
            { key: 'hood', text: 'EXHAUST HOOD', dx: -58, dy: -38, primary: false }
          ]
        },
        {
          shortBtn: '4. Kanopi',
          headline: '4. Kanopi, Branding & Seating',
          shortSpec: 'Atap spandek, neon sign & kursi',
          pct: 0.14,
          narration: 'Kanopi spandek, papan neon sosis bakar jumbo, dan meja kursi menarik pembeli datang.',
          cam: { pos: [6.6, 5.4, 6.6], target: [0.0, 1.35, 0.1], zoom: 1.0 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'neon', text: 'NEON SIGN JUMBO', dx: 54, dy: -38, primary: true },
            { key: 'seating', text: 'MEJA BISTRO', dx: -64, dy: -28, primary: false }
          ]
        },
        {
          shortBtn: '5. Stok',
          headline: '5. Stok Awal & Rekap Modal',
          shortSpec: '300 tusuk sosis + bedah 4 lapis',
          pct: 0.12,
          narration: 'Stok tiga ratus sosis jumbo dan aneka saus melengkapi kesiapan buka warung sosis bakar.',
          cam: { pos: [7.2, 5.9, 7.2], target: [0.0, 1.55, 0.05], zoom: 0.90 },
          explodeAuto: 0.65,
          cutaway: true,
          pins: [
            { key: 'lpg', text: 'TABUNG LPG', dx: 65, dy: 12, primary: true }
          ]
        }
      ]
    },

    rumah: {
      id: 'rumah',
      mode: 'budget',
      panelTitle: 'Skenario 2: Rumah Tipe 42/60',
      kicker: 'RUMAH TIPE 42/60 · LT 60 M²',
      unitNote: 'Lahan 6×10 m · Bangunan 42 m²',
      frustumSize: 14.8,
      shadowBound: 9.2,
      explodeStepY: [0, 1.45, 3.15, 0.15],
      budgets: [
        { val: 350, title: 'Rp 350 Jt', sub: 'Ekonomis' },
        { val: 500, title: 'Rp 500 Jt', sub: 'Standar' },
        { val: 750, title: 'Rp 750 Jt', sub: 'Premium' }
      ],
      defaultBudget: 500,
      segments: [
        {
          shortBtn: '1. Fondasi',
          headline: '1. Fondasi Batu Kali & Sloof',
          shortSpec: 'Batu kali menerus & beton K-225',
          pct: 0.18,
          narration: 'Lahan enam kali sepuluh meter diawali fondasi batu kali dan sloof beton bertulang K-225.',
          cam: { pos: [11.2, 8.2, 11.8], target: [0.0, 0.5, 0.2], zoom: 1.18 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'sloof', text: 'SLOOF K-225', dx: 60, dy: -36, primary: true },
            { key: 'lantai', text: 'PELAT LANTAI', dx: -64, dy: -30, primary: false }
          ]
        },
        {
          shortBtn: '2. Dinding',
          headline: '2. Struktur, Dinding & Kusen',
          shortSpec: 'Bata merah, plester aci & kusen',
          pct: 0.34,
          narration: 'Kolom struktur, dinding bata merah plester aci, dan kusen kaca terpasang presisi.',
          cam: { pos: [10.4, 9.0, 12.6], target: [-0.2, 1.5, 0.0], zoom: 1.16 },
          explodeAuto: 0.0,
          cutaway: true,
          pins: [
            { key: 'kusen', text: 'KUSEN RECESSED', dx: 64, dy: -34, primary: true },
            { key: 'bata', text: 'BATA EKSPOSE', dx: -66, dy: -34, primary: false }
          ]
        },
        {
          shortBtn: '3. Atap',
          headline: '3. Rangka & Genteng Terakota',
          shortSpec: 'Baja ringan C75 & genteng 28°',
          pct: 0.22,
          narration: 'Ring balok dan kuda-kuda baja ringan menopang susunan genteng terakota anti bocor.',
          cam: { pos: [11.6, 11.4, 11.2], target: [0.0, 2.5, -0.3], zoom: 1.14 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'genteng', text: 'GENTENG TERAKOTA', dx: 62, dy: -38, primary: true },
            { key: 'truss', text: 'BAJA RINGAN C75', dx: -64, dy: -26, primary: false }
          ]
        },
        {
          shortBtn: '4. Finish',
          headline: '4. Finishing, Carport & Taman',
          shortSpec: 'Granit 60×60, carport & taman',
          pct: 0.14,
          narration: 'Teras depan, carport batu alam, dan taman hijau melengkapi rumah siap huni.',
          cam: { pos: [12.4, 9.6, 13.0], target: [0.0, 1.4, 0.3], zoom: 1.04 },
          explodeAuto: 0.0,
          cutaway: false,
          pins: [
            { key: 'carport', text: 'CARPORT PAVING', dx: -64, dy: -34, primary: true },
            { key: 'teras', text: 'TERAS UTAMA', dx: 62, dy: -28, primary: false }
          ]
        },
        {
          shortBtn: '5. RAB',
          headline: '5. MEP & Bedah Total RAB',
          shortSpec: 'Instalasi listrik/air + bedah 4 lapis',
          pct: 0.12,
          narration: 'Bedah lengkap empat lapisan struktur dan estimasi biaya pembangunan rumah tipe empat dua.',
          cam: { pos: [13.8, 12.2, 13.8], target: [0.0, 2.5, 0.0], zoom: 0.88 },
          explodeAuto: 0.72,
          cutaway: true,
          pins: [
            { key: 'interior', text: 'DENAH INTERIOR', dx: 64, dy: 8, primary: true }
          ]
        }
      ]
    },

    pasar_hujan: PASAR_HUJAN_PRESET
  };

  // =========================================================
  // 2. STATE APLIKASI & HELPER FORMAT
  // =========================================================
  const state = {
    scenarioKey: 'warung',
    budgetJuta: 25,
    segIdx: 0,
    segElapsed: 0,
    segDuration: 5.5,
    playing: true,
    voiceOn: false,
    visualTheme: 'shaded', // 'shaded' | 'ink' | 'blueprint'
    safeZone: false,
    rainActive: false,
    inkDrawProgress: 1.0,
    manualExplode: null,
    currentExplode: 0,
    cutawayProgress: 0,
    layerGrow: [1, 0, 0, 0],
    camAnimating: false,
    camGoal: {
      pos: new THREE.Vector3(6.2, 4.9, 6.4),
      target: new THREE.Vector3(0.0, 0.35, 0.1),
      zoom: 1.08
    },
    speechWordIdx: -1
  };

  function fmtRupiahJt(val) {
    const rounded = Math.round(val * 10) / 10;
    return `Rp ${String(rounded).replace('.', ',')} Jt`;
  }

  // =========================================================
  // 3. INISIALISASI WEBGL, KAMERA, PENCAHAYAAN & HUJAN
  // =========================================================
  const glMount = document.getElementById('glMount');
  const scene = new THREE.Scene();

  const camera = new THREE.OrthographicCamera(-2.2, 2.2, 3.8, -3.8, 0.1, 140);
  camera.position.set(6.2, 4.9, 6.4);

  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.07;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  glMount.appendChild(renderer.domElement);

  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true;
  controls.dampingFactor = 0.07;
  controls.minZoom = 0.62;
  controls.maxZoom = 2.1;
  controls.minPolarAngle = 0.3;
  controls.maxPolarAngle = 1.35;

  controls.addEventListener('start', () => {
    state.camAnimating = false;
  });

  function updateCameraFrustum() {
    const w = glMount.clientWidth || 410;
    const h = glMount.clientHeight || 729;
    renderer.setSize(w, h, false);
    const aspect = w / h;
    const fs = SCENARIOS[state.scenarioKey]?.frustumSize || 8.0;
    camera.left = (-fs * aspect) / 2;
    camera.right = (fs * aspect) / 2;
    camera.top = fs / 2;
    camera.bottom = -fs / 2;
    camera.updateProjectionMatrix();
  }
  window.addEventListener('resize', updateCameraFrustum);

  const hemiLight = new THREE.HemisphereLight(0xfffdf8, 0x8b8175, 0.88);
  scene.add(hemiLight);

  const dirLight = new THREE.DirectionalLight(0xfff6e5, 1.22);
  dirLight.position.set(8, 15, 7);
  dirLight.castShadow = true;
  dirLight.shadow.mapSize.set(1024, 1024);
  dirLight.shadow.camera.near = 1;
  dirLight.shadow.camera.far = 45;
  dirLight.shadow.bias = -0.0006;
  scene.add(dirLight);

  const fillLight = new THREE.DirectionalLight(0xdbeafe, 0.44);
  fillLight.position.set(-9, 7, -8);
  scene.add(fillLight);

  // Sistem Partikel Hujan 3D (130 rintik miring)
  const rainCount = 130;
  const rainGeo = new THREE.BufferGeometry();
  const rainPos = new Float32Array(rainCount * 3);
  for (let i = 0; i < rainCount; i++) {
    rainPos[i * 3] = (Math.random() - 0.5) * 5.6;
    rainPos[i * 3 + 1] = Math.random() * 4.4;
    rainPos[i * 3 + 2] = (Math.random() - 0.5) * 5.6;
  }
  rainGeo.setAttribute('position', new THREE.BufferAttribute(rainPos, 3));
  const rainPoints = new THREE.Points(
    rainGeo,
    new THREE.PointsMaterial({ color: 0x7dd3fc, size: 0.058, transparent: true, opacity: 0.78 })
  );
  rainPoints.visible = false;
  scene.add(rainPoints);

  // =========================================================
  // 4. TEKSTUR PROSEDURAL & PRIMITIF DUAL-MATERIAL + BLUEPRINT
  // =========================================================
  function makeCanvasTexture(type) {
    const c = document.createElement('canvas');
    c.width = type === 'sign' ? 512 : 256;
    c.height = type === 'sign' ? 128 : 256;
    const g = c.getContext('2d');

    if (type === 'paving') {
      g.fillStyle = '#c8c2b8';
      g.fillRect(0, 0, 256, 256);
      g.strokeStyle = 'rgba(29, 27, 25, 0.25)';
      g.lineWidth = 2;
      for (let y = 0; y < 256; y += 32) {
        const off = (y / 32) % 2 === 0 ? 0 : 32;
        for (let x = -32; x < 256; x += 64) {
          g.fillStyle = ((x + y) / 32) % 2 === 0 ? '#cfc9bf' : '#bfb9ae';
          g.fillRect(x + off + 2, y + 2, 60, 28);
          g.strokeRect(x + off + 1, y + 1, 62, 30);
        }
      }
    } else if (type === 'wood') {
      g.fillStyle = '#a86b3e';
      g.fillRect(0, 0, 256, 256);
      for (let y = 0; y < 256; y += 24) {
        g.fillStyle = y % 48 === 0 ? '#9c6035' : '#b57647';
        g.fillRect(0, y, 256, 22);
        g.fillStyle = 'rgba(29, 27, 25, 0.32)';
        g.fillRect(0, y + 22, 256, 2);
      }
    } else if (type === 'corrugated') {
      g.fillStyle = '#2d3138';
      g.fillRect(0, 0, 256, 256);
      for (let x = 0; x < 256; x += 16) {
        g.fillStyle = 'rgba(255,255,255,0.08)';
        g.fillRect(x, 0, 7, 256);
        g.fillStyle = 'rgba(0,0,0,0.35)';
        g.fillRect(x + 8, 0, 6, 256);
      }
    } else if (type === 'sign') {
      g.fillStyle = '#181615';
      g.fillRect(0, 0, 512, 128);
      g.strokeStyle = '#facc15';
      g.lineWidth = 6;
      g.strokeRect(8, 8, 496, 112);
      g.fillStyle = '#facc15';
      g.font = '900 38px "Inter", sans-serif';
      g.textAlign = 'center';
      g.textBaseline = 'middle';
      g.fillText('SOSIS BAKAR JUMBO', 256, 48);
      g.fillStyle = '#fb7185';
      g.font = '800 22px "JetBrains Mono", monospace';
      g.fillText('ORIGINAL · KEJU · BBQ · PEDAS', 256, 92);
    } else if (type === 'menu') {
      g.fillStyle = '#1f1d1b';
      g.fillRect(0, 0, 256, 256);
      g.strokeStyle = '#facc15';
      g.lineWidth = 6;
      g.strokeRect(10, 10, 236, 236);
      g.fillStyle = '#facc15';
      g.font = '900 28px "Inter", sans-serif';
      g.textAlign = 'center';
      g.fillText('MENU HARGA', 128, 48);
      g.fillStyle = '#f7f3eb';
      g.font = '700 20px "JetBrains Mono", monospace';
      g.fillText('Mini ..... 10K', 128, 102);
      g.fillText('Jumbo .... 15K', 128, 144);
      g.fillText('Keju ..... 18K', 128, 186);
      g.fillText('Paket .... 25K', 128, 224);
    } else if (type === 'terracotta') {
      g.fillStyle = '#c45b3b';
      g.fillRect(0, 0, 256, 256);
      for (let y = 0; y < 256; y += 32) {
        g.fillStyle = y % 64 === 0 ? '#b85032' : '#cc6443';
        g.fillRect(0, y, 256, 30);
        g.fillStyle = 'rgba(29,27,25,0.28)';
        g.fillRect(0, y + 30, 256, 2);
        for (let x = 0; x < 256; x += 32) {
          g.fillStyle = 'rgba(255,255,255,0.08)';
          g.fillRect(x + 2, y + 2, 14, 26);
          g.fillStyle = 'rgba(29,27,25,0.22)';
          g.fillRect(x + 30, y, 2, 32);
        }
      }
    } else if (type === 'brick') {
      g.fillStyle = '#d6cfc4';
      g.fillRect(0, 0, 256, 256);
      const bh = 22, bw = 48;
      for (let row = 0; row < 12; row++) {
        const offset = (row % 2) * (bw / 2);
        for (let col = -1; col < 7; col++) {
          g.fillStyle = (row + col) % 2 === 0 ? '#b85338' : '#a8472e';
          g.fillRect(col * bw + offset + 2, row * bh + 2, bw - 4, bh - 4);
        }
      }
    } else if (type === 'grass') {
      g.fillStyle = '#87ab78';
      g.fillRect(0, 0, 256, 256);
      for (let i = 0; i < 900; i++) {
        g.fillStyle = i % 2 === 0 ? 'rgba(105,142,91,0.45)' : 'rgba(164,196,146,0.4)';
        g.fillRect((i * 73) % 256, (i * 137) % 256, 3, 6);
      }
    } else if (type === 'stone') {
      g.fillStyle = '#8f8b84';
      g.fillRect(0, 0, 256, 256);
      for (let i = 0; i < 65; i++) {
        g.fillStyle = i % 3 === 0 ? '#7c7871' : i % 3 === 1 ? '#9f9b93' : '#6e6a64';
        g.beginPath();
        g.arc((i * 53) % 256, (i * 97) % 256, 14 + (i % 9), 0, Math.PI * 2);
        g.fill();
        g.strokeStyle = 'rgba(29,27,25,0.35)';
        g.lineWidth = 1.5;
        g.stroke();
      }
    }

    const tex = new THREE.CanvasTexture(c);
    tex.wrapS = THREE.RepeatWrapping;
    tex.wrapT = THREE.RepeatWrapping;
    tex.colorSpace = THREE.SRGBColorSpace;
    return tex;
  }

  const TEX = {
    paving: makeCanvasTexture('paving'),
    wood: makeCanvasTexture('wood'),
    spandek: makeCanvasTexture('corrugated'),
    sign: makeCanvasTexture('sign'),
    menu: makeCanvasTexture('menu'),
    terracotta: makeCanvasTexture('terracotta'),
    brick: makeCanvasTexture('brick'),
    grass: makeCanvasTexture('grass'),
    stone: makeCanvasTexture('stone')
  };

  const scenarioRoot = new THREE.Group();
  scene.add(scenarioRoot);

  let layers = [];
  let anchors = {};
  let dualMeshes = [];
  let shadedEdgeMats = [];
  let inkLinesList = [];
  let cadLineMats = [];
  let cadSprites = [];
  let frameHooks = [];

  function resetSceneRegistry() {
    while (scenarioRoot.children.length > 0) {
      scenarioRoot.remove(scenarioRoot.children[0]);
    }
    layers = [new THREE.Group(), new THREE.Group(), new THREE.Group(), new THREE.Group()];
    scenarioRoot.add(...layers);
    anchors = {};
    dualMeshes = [];
    shadedEdgeMats = [];
    inkLinesList = [];
    cadLineMats = [];
    cadSprites = [];
    frameHooks = [];
  }

  function registerDualMesh(mesh, shadedMat, inkShade = 'paper', drawOrder = 0.5, addInkEdgeThreshold = null, glowNight = false) {
    const paperColors = {
      paper: 0xf3eee4,
      shade: 0xe4ddd0,
      accent: 0xebd7c3,
      dark: 0xd6cdc0,
      ground: 0xeae2d3
    };
    const inkMat = new THREE.MeshBasicMaterial({
      color: paperColors[inkShade] || 0xf3eee4,
      polygonOffset: true,
      polygonOffsetFactor: 1,
      polygonOffsetUnits: 1
    });

    const blueprintMat = new THREE.MeshBasicMaterial({
      color: glowNight ? 0xfacc15 : 0x0e223d,
      polygonOffset: true,
      polygonOffsetFactor: 1,
      polygonOffsetUnits: 1
    });

    mesh.castShadow = true;
    mesh.receiveShadow = true;
    mesh.userData = { shadedMat, inkMat, blueprintMat, drawOrder, glowNight };
    dualMeshes.push(mesh);

    const edgeGeo = new THREE.EdgesGeometry(mesh.geometry, 25);
    const edgeMat = new THREE.LineBasicMaterial({
      color: 0x1d1b19,
      transparent: true,
      opacity: 0.23
    });
    shadedEdgeMats.push(edgeMat);
    mesh.add(new THREE.LineSegments(edgeGeo, edgeMat));

    const bpEdgeGeo = new THREE.EdgesGeometry(mesh.geometry, 22);
    const bpEdgeMat = new THREE.LineBasicMaterial({
      color: glowNight ? 0xfef08a : 0x38bdf8,
      transparent: true,
      opacity: 0.92
    });
    const bpLines = new THREE.LineSegments(bpEdgeGeo, bpEdgeMat);
    bpLines.visible = state.visualTheme === 'blueprint';
    mesh.add(bpLines);
    mesh.userData.bpLines = bpLines;

    if (addInkEdgeThreshold !== null) {
      const inkGeo = new THREE.EdgesGeometry(mesh.geometry, addInkEdgeThreshold);
      const inkMatLine = new THREE.LineBasicMaterial({ color: 0x1d1b19 });
      const inkSeg = new THREE.LineSegments(inkGeo, inkMatLine);
      inkSeg.visible = state.visualTheme === 'ink';
      inkSeg.userData = { drawOrder };
      mesh.add(inkSeg);
      inkLinesList.push(inkSeg);
    }

    return mesh;
  }

  function addInkOvershootBox(parent, w, h, d, pos, drawOrder = 0.5, rot = [0, 0, 0]) {
    const hw = w / 2, hh = h / 2, hd = d / 2;
    const ov = Math.min(0.024, Math.max(0.012, Math.min(w, h, d) * 0.08));
    const corners = [
      new THREE.Vector3(-hw, -hh, -hd),
      new THREE.Vector3( hw, -hh, -hd),
      new THREE.Vector3( hw, -hh,  hd),
      new THREE.Vector3(-hw, -hh,  hd),
      new THREE.Vector3(-hw,  hh, -hd),
      new THREE.Vector3( hw,  hh, -hd),
      new THREE.Vector3( hw,  hh,  hd),
      new THREE.Vector3(-hw,  hh,  hd)
    ];
    const pairs = [
      [0, 1], [1, 2], [2, 3], [3, 0],
      [4, 5], [5, 6], [6, 7], [7, 4],
      [0, 4], [1, 5], [2, 6], [3, 7]
    ];
    const pts = [];
    for (const [ia, ib] of pairs) {
      const a = corners[ia].clone();
      const b = corners[ib].clone();
      const dir = b.clone().sub(a).normalize().multiplyScalar(ov);
      pts.push(a.sub(dir), b.add(dir));
    }
    const geo = new THREE.BufferGeometry().setFromPoints(pts);
    const mat = new THREE.LineBasicMaterial({ color: 0x1d1b19 });
    const lines = new THREE.LineSegments(geo, mat);
    lines.position.set(pos[0], pos[1], pos[2]);
    if (rot[0] || rot[1] || rot[2]) lines.rotation.set(rot[0], rot[1], rot[2]);
    lines.visible = state.visualTheme === 'ink';
    lines.userData = { drawOrder };
    parent.add(lines);
    inkLinesList.push(lines);
    return lines;
  }

  function addBox(parent, w, h, d, pos, shadedOpts, inkShade = 'paper', drawOrder = 0.5, rot = [0, 0, 0], glowNight = false) {
    const geo = new THREE.BoxGeometry(w, h, d);
    const mat = new THREE.MeshStandardMaterial({
      polygonOffset: true,
      polygonOffsetFactor: 1,
      polygonOffsetUnits: 1,
      ...shadedOpts
    });
    const m = new THREE.Mesh(geo, mat);
    m.position.set(pos[0], pos[1], pos[2]);
    if (rot[0] || rot[1] || rot[2]) m.rotation.set(rot[0], rot[1], rot[2]);
    parent.add(m);
    registerDualMesh(m, mat, inkShade, drawOrder, null, glowNight);
    addInkOvershootBox(parent, w, h, d, pos, drawOrder, rot);
    return m;
  }

  function addCyl(parent, rT, rB, h, pos, shadedOpts, inkShade = 'paper', drawOrder = 0.5, rot = [0, 0, 0], segs = 18, glowNight = false) {
    const geo = new THREE.CylinderGeometry(rT, rB, h, segs);
    const mat = new THREE.MeshStandardMaterial({
      polygonOffset: true,
      polygonOffsetFactor: 1,
      polygonOffsetUnits: 1,
      ...shadedOpts
    });
    const m = new THREE.Mesh(geo, mat);
    m.position.set(pos[0], pos[1], pos[2]);
    if (rot[0] || rot[1] || rot[2]) m.rotation.set(rot[0], rot[1], rot[2]);
    parent.add(m);
    registerDualMesh(m, mat, inkShade, drawOrder, 24, glowNight);
    return m;
  }

  function addSph(parent, r, pos, shadedOpts, inkShade = 'paper', drawOrder = 0.5, scale = [1, 1, 1], glowNight = false) {
    const geo = new THREE.SphereGeometry(r, 16, 12);
    const mat = new THREE.MeshStandardMaterial({
      polygonOffset: true,
      polygonOffsetFactor: 1,
      polygonOffsetUnits: 1,
      ...shadedOpts
    });
    const m = new THREE.Mesh(geo, mat);
    m.position.set(pos[0], pos[1], pos[2]);
    m.scale.set(scale[0], scale[1], scale[2]);
    parent.add(m);
    registerDualMesh(m, mat, inkShade, drawOrder, 20, glowNight);
    return m;
  }

  function buildCadSpriteTexture(text, isAreaBadge, isInk) {
    const c = document.createElement('canvas');
    c.width = isAreaBadge ? 280 : 220;
    c.height = 64;
    const g = c.getContext('2d');

    if (isInk) {
      g.fillStyle = isAreaBadge ? '#1d1b19' : '#f3eee4';
      g.strokeStyle = '#1d1b19';
    } else {
      g.fillStyle = isAreaBadge ? '#1d1b19' : 'rgba(243, 238, 228, 0.96)';
      g.strokeStyle = isAreaBadge ? '#facc15' : '#1d1b19';
    }
    g.lineWidth = 4;
    g.beginPath();
    g.roundRect(6, 8, c.width - 12, 48, 10);
    g.fill();
    g.stroke();

    if (!isAreaBadge) {
      g.fillStyle = isInk ? '#1d1b19' : '#d95d39';
      g.fillRect(6, 8, 9, 48);
    }

    g.fillStyle = isAreaBadge ? (isInk ? '#f3eee4' : '#facc15') : '#1d1b19';
    g.font = '800 25px "JetBrains Mono", monospace';
    g.textAlign = 'center';
    g.textBaseline = 'middle';
    g.fillText(text, c.width / 2 + (isAreaBadge ? 0 : 4), 33);

    const tex = new THREE.CanvasTexture(c);
    tex.colorSpace = THREE.SRGBColorSpace;
    return tex;
  }

  function makeCadLabelSprite(text, isAreaBadge = false, scaleW = 0.85, scaleH = 0.26) {
    const shadedTex = buildCadSpriteTexture(text, isAreaBadge, false);
    const inkTex = buildCadSpriteTexture(text, isAreaBadge, true);
    const mat = new THREE.SpriteMaterial({
      map: state.visualTheme === 'ink' ? inkTex : shadedTex,
      depthTest: false
    });
    const sp = new THREE.Sprite(mat);
    sp.scale.set(scaleW, scaleH, 1);
    sp.userData = { shadedTex, inkTex };
    cadSprites.push(sp);
    return sp;
  }

  function addCadDimLine(parent, pA, pB, tickDir, labelText, offset, tickLen = 0.12, scaleW = 0.85, scaleH = 0.26) {
    const lineMat = new THREE.LineBasicMaterial({
      color: state.visualTheme === 'ink' ? 0x1d1b19 : 0xd95d39
    });
    cadLineMats.push(lineMat);

    const tk = tickDir.clone().normalize().multiplyScalar(tickLen);
    const pts = [
      pA, pB,
      pA.clone().sub(tk), pA.clone().add(tk),
      pB.clone().sub(tk), pB.clone().add(tk)
    ];
    const geo = new THREE.BufferGeometry().setFromPoints(pts);
    parent.add(new THREE.LineSegments(geo, lineMat));

    const sp = makeCadLabelSprite(labelText, false, scaleW, scaleH);
    sp.position.copy(pA.clone().lerp(pB, 0.5).add(offset));
    parent.add(sp);
  }

  // =========================================================
  // 5. PEMBANGUN SKENARIO 1: WARUNG SOSIS BAKAR
  // =========================================================
  function buildWarungScenario() {
    resetSceneRegistry();
    const [layer1, layer2, layer3, layer4] = layers;

    const PLOT_W = 2.5;
    const PLOT_L = 3.0;

    const texPaving = TEX.paving.clone();
    texPaving.repeat.set(3, 3.6);
    texPaving.needsUpdate = true;

    const texSpandek = TEX.spandek.clone();
    texSpandek.repeat.set(4, 1);
    texSpandek.needsUpdate = true;

    addBox(layer1, PLOT_W, 0.08, PLOT_L, [0, -0.04, 0], { color: 0x9e988e, roughness: 0.9 }, 'shade', 0.05);
    addBox(layer1, PLOT_W - 0.14, 0.04, PLOT_L - 0.14, [0, 0.02, 0], { map: texPaving, roughness: 0.85 }, 'paper', 0.08);

    const curbOpt = { color: 0x87827a, roughness: 0.85 };
    addBox(layer1, PLOT_W, 0.07, 0.08, [0, 0.035, -PLOT_L / 2 + 0.04], curbOpt, 'shade', 0.1);
    addBox(layer1, PLOT_W, 0.07, 0.08, [0, 0.035,  PLOT_L / 2 - 0.04], curbOpt, 'shade', 0.1);
    addBox(layer1, 0.08, 0.07, PLOT_L - 0.16, [-PLOT_W / 2 + 0.04, 0.035, 0], curbOpt, 'shade', 0.1);
    addBox(layer1, 0.08, 0.07, PLOT_L - 0.16, [ PLOT_W / 2 - 0.04, 0.035, 0], curbOpt, 'shade', 0.1);

    const drainX = -PLOT_W / 2 + 0.22;
    addBox(layer1, 0.18, 0.045, PLOT_L - 0.3, [drainX, 0.022, 0], { color: 0x3f3d3b, roughness: 0.7 }, 'dark', 0.12);
    for (let gz = -1.2; gz <= 1.2; gz += 0.14) {
      addBox(layer1, 0.15, 0.05, 0.03, [drainX, 0.025, gz], { color: 0x71717a, metalness: 0.6, roughness: 0.4 }, 'shade', 0.13);
    }

    addCadDimLine(
      layer1,
      new THREE.Vector3(-PLOT_W / 2, 0.03, PLOT_L / 2 + 0.28),
      new THREE.Vector3( PLOT_W / 2, 0.03, PLOT_L / 2 + 0.28),
      new THREE.Vector3(0, 0, 1),
      '2.5 m',
      new THREE.Vector3(0, 0.12, 0.16)
    );
    addCadDimLine(
      layer1,
      new THREE.Vector3(PLOT_W / 2 + 0.28, 0.03, -PLOT_L / 2),
      new THREE.Vector3(PLOT_W / 2 + 0.28, 0.03,  PLOT_L / 2),
      new THREE.Vector3(1, 0, 0),
      '3.0 m',
      new THREE.Vector3(0.22, 0.12, 0)
    );
    const areaBadge = makeCadLabelSprite('LT 7,5 m²', true, 1.05, 0.25);
    areaBadge.position.set(0.68, 0.16, 1.16);
    layer1.add(areaBadge);

    const BOOTH_W = 1.95;
    const BOOTH_D = 1.35;
    const BOOTH_Z = -0.35;
    const COUNTER_H = 0.88;
    const BASE_Y = 0.04;
    const POST_H = 2.22;

    const steelDarkOpt = { color: 0x262629, roughness: 0.45, metalness: 0.65 };
    const steelBrushedOpt = { color: 0xd4d4d8, roughness: 0.28, metalness: 0.85 };
    const woodSlatOpt = { map: TEX.wood, roughness: 0.68 };
    const spandekWallOpt = { map: texSpandek, roughness: 0.55, metalness: 0.3 };

    const postCorners = [
      [-BOOTH_W / 2 + 0.04, BOOTH_Z - BOOTH_D / 2 + 0.04],
      [ BOOTH_W / 2 - 0.04, BOOTH_Z - BOOTH_D / 2 + 0.04],
      [-BOOTH_W / 2 + 0.04, BOOTH_Z + BOOTH_D / 2 - 0.04],
      [ BOOTH_W / 2 - 0.04, BOOTH_Z + BOOTH_D / 2 - 0.04]
    ];
    for (const [px, pz] of postCorners) {
      addBox(layer2, 0.06, POST_H, 0.06, [px, BASE_Y + POST_H / 2, pz], steelDarkOpt, 'dark', 0.22);
    }

    const bodyH = COUNTER_H - 0.04;
    const frontCutawayGroup = new THREE.Group();
    layer2.add(frontCutawayGroup);
    addBox(frontCutawayGroup, BOOTH_W - 0.08, bodyH, 0.05, [0, BASE_Y + bodyH / 2, BOOTH_Z + BOOTH_D / 2 - 0.04], woodSlatOpt, 'accent', 0.26);

    addBox(layer2, BOOTH_W - 0.08, bodyH, 0.05, [0, BASE_Y + bodyH / 2, BOOTH_Z - BOOTH_D / 2 + 0.04], spandekWallOpt, 'shade', 0.26);
    addBox(layer2, 0.05, bodyH, BOOTH_D - 0.12, [BOOTH_W / 2 - 0.04, BASE_Y + bodyH / 2, BOOTH_Z], spandekWallOpt, 'shade', 0.28);
    addBox(layer2, 0.05, bodyH, BOOTH_D * 0.45, [-BOOTH_W / 2 + 0.04, BASE_Y + bodyH / 2, BOOTH_Z + BOOTH_D * 0.24], woodSlatOpt, 'accent', 0.28);

    addBox(layer2, BOOTH_W - 0.14, 0.03, BOOTH_D - 0.14, [0, BASE_Y + 0.42, BOOTH_Z], { color: 0x78716c, roughness: 0.7 }, 'paper', 0.3);
    addBox(layer2, 0.56, 0.28, 0.42, [-0.45, BASE_Y + 0.18, BOOTH_Z + 0.1], { color: 0x38bdf8, roughness: 0.4 }, 'accent', 0.31);
    addBox(layer2, 0.48, 0.22, 0.38, [-0.45, BASE_Y + 0.56, BOOTH_Z + 0.08], { color: 0xd97706, roughness: 0.7 }, 'paper', 0.32);

    const topY = BASE_Y + COUNTER_H;
    addBox(layer2, BOOTH_W + 0.08, 0.045, 0.56, [0, topY, BOOTH_Z + BOOTH_D / 2 - 0.24], { color: 0xb87a4b, roughness: 0.48 }, 'accent', 0.34);
    addBox(layer2, BOOTH_W - 0.04, 0.04, 0.68, [0, topY, BOOTH_Z - BOOTH_D / 2 + 0.34], steelBrushedOpt, 'paper', 0.34);

    const caseW = 0.82, caseH = 0.44, caseD = 0.42;
    const caseX = 0.46;
    const caseZ = BOOTH_Z + BOOTH_D / 2 - 0.24;
    const caseY0 = topY + 0.022;

    const glassMat = new THREE.MeshPhysicalMaterial({
      color: 0xdbeafe,
      roughness: 0.08,
      metalness: 0.05,
      transmission: 0.62,
      transparent: true,
      opacity: 0.45,
      depthWrite: false
    });
    const glassBox = new THREE.Mesh(new THREE.BoxGeometry(caseW, caseH, caseD), glassMat);
    glassBox.position.set(caseX, caseY0 + caseH / 2, caseZ);
    layer2.add(glassBox);
    registerDualMesh(glassBox, glassMat, 'paper', 0.4, null, false);
    addInkOvershootBox(layer2, caseW, caseH, caseD, [caseX, caseY0 + caseH / 2, caseZ], 0.4);

    addBox(layer2, caseW + 0.02, 0.02, caseD + 0.02, [caseX, caseY0 + caseH + 0.01, caseZ], steelBrushedOpt, 'shade', 0.42);
    addBox(layer2, caseW - 0.04, 0.015, caseD - 0.04, [caseX, caseY0 + caseH * 0.48, caseZ], steelBrushedOpt, 'paper', 0.42);

    const trayPositionsY = [caseY0 + 0.025, caseY0 + caseH * 0.48 + 0.02];
    const sausageColors = [0xd9534f, 0xc84b31, 0xe06d53];
    trayPositionsY.forEach((ty, rowIdx) => {
      addBox(layer2, caseW - 0.12, 0.015, caseD - 0.1, [caseX, ty, caseZ], steelBrushedOpt, 'paper', 0.44);
      for (let i = -3; i <= 3; i++) {
        const sx = caseX + i * 0.095;
        addCyl(layer2, 0.026, 0.026, 0.22, [sx, ty + 0.032, caseZ - 0.01], { color: sausageColors[(i + rowIdx + 4) % 3], roughness: 0.35 }, 'accent', 0.46, [Math.PI / 2, 0, 0], 12);
        addCyl(layer2, 0.004, 0.004, 0.31, [sx, ty + 0.032, caseZ + 0.02], { color: 0xe6c79c, roughness: 0.7 }, 'paper', 0.47, [Math.PI / 2, 0, 0], 8);
      }
    });

    const sauceData = [
      { x: -0.78, z: caseZ + 0.06, col: 0xfef9c3 },
      { x: -0.66, z: caseZ + 0.06, col: 0xdc2626 },
      { x: -0.54, z: caseZ + 0.06, col: 0x5c2d16 },
      { x: -0.42, z: caseZ + 0.06, col: 0xfacc15 }
    ];
    for (const sb of sauceData) {
      addCyl(layer2, 0.036, 0.036, 0.16, [sb.x, topY + 0.10, sb.z], { color: sb.col, roughness: 0.35 }, 'accent', 0.48, [0, 0, 0], 14);
      addCyl(layer2, 0.006, 0.032, 0.045, [sb.x, topY + 0.20, sb.z], { color: sb.col, roughness: 0.35 }, 'accent', 0.49, [0, 0, 0], 12);
    }
    addBox(layer2, 0.22, 0.08, 0.14, [-0.14, topY + 0.06, caseZ + 0.04], { color: 0xd6b485, roughness: 0.8 }, 'paper', 0.48);

    const grillX = 0.18;
    const grillZ = BOOTH_Z - BOOTH_D / 2 + 0.34;
    const grillY0 = topY + 0.02;
    const GRILL_W = 0.92, GRILL_D = 0.44, GRILL_H = 0.18;

    addBox(layer3, GRILL_W, GRILL_H, GRILL_D, [grillX, grillY0 + GRILL_H / 2, grillZ], steelBrushedOpt, 'shade', 0.54);
    for (let k = -1.5; k <= 1.5; k += 1) {
      addCyl(layer3, 0.02, 0.02, 0.025, [grillX + k * 0.2, grillY0 + 0.09, grillZ - GRILL_D / 2 - 0.012], { color: 0xef4444, roughness: 0.4 }, 'dark', 0.56, [Math.PI / 2, 0, 0], 12);
    }

    const burnerGlowMats = [];
    for (let b = -1.5; b <= 1.5; b += 1) {
      const bx = grillX + b * 0.21;
      const glowMat = new THREE.MeshStandardMaterial({
        color: 0xff5500,
        emissive: 0xff4500,
        emissiveIntensity: 1.4,
        roughness: 0.4
      });
      burnerGlowMats.push(glowMat);
      const burnerMesh = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.015, GRILL_D - 0.08), glowMat);
      burnerMesh.position.set(bx, grillY0 + GRILL_H + 0.005, grillZ);
      layer3.add(burnerMesh);
      registerDualMesh(burnerMesh, glowMat, 'accent', 0.57, null, true);
    }

    for (let r = -5; r <= 5; r++) {
      addCyl(layer3, 0.005, 0.005, GRILL_D - 0.04, [grillX + r * 0.08, grillY0 + GRILL_H + 0.022, grillZ], { color: 0x1f2937, metalness: 0.8 }, 'dark', 0.58, [Math.PI / 2, 0, 0], 8);
    }

    for (let s = -2.5; s <= 2.5; s += 1) {
      const sx = grillX + s * 0.145;
      const sy = grillY0 + GRILL_H + 0.045;
      addCyl(layer3, 0.028, 0.028, 0.24, [sx, sy, grillZ], { color: 0xb83b27, roughness: 0.32 }, 'accent', 0.6, [Math.PI / 2, 0, 0], 14);
      for (const cz of [-0.06, 0, 0.06]) {
        addCyl(layer3, 0.0295, 0.0295, 0.014, [sx, sy, grillZ + cz], { color: 0x2b140e, roughness: 0.8 }, 'dark', 0.61, [Math.PI / 2, 0, 0], 12);
      }
      addCyl(layer3, 0.004, 0.004, 0.34, [sx, sy, grillZ - 0.02], { color: 0xe6c79c, roughness: 0.7 }, 'paper', 0.61, [Math.PI / 2, 0, 0], 8);
    }

    const lpgX = grillX + 0.25;
    const lpgY = BASE_Y + 0.21;
    addCyl(layer3, 0.13, 0.13, 0.34, [lpgX, lpgY, grillZ + 0.15], { color: 0x4ade80, roughness: 0.45, metalness: 0.2 }, 'shade', 0.55, [0, 0, 0], 18);
    addCyl(layer3, 0.08, 0.08, 0.08, [lpgX, lpgY + 0.20, grillZ + 0.15], { color: 0x22c55e, roughness: 0.45 }, 'shade', 0.56, [0, 0, 0], 16);

    const hoodY = BASE_Y + 1.68;
    addBox(layer3, GRILL_W + 0.16, 0.24, GRILL_D + 0.16, [grillX, hoodY, grillZ], steelBrushedOpt, 'paper', 0.64);
    addBox(layer3, GRILL_W * 0.62, 0.16, GRILL_D * 0.62, [grillX, hoodY + 0.20, grillZ], steelBrushedOpt, 'shade', 0.65);
    addCyl(layer3, 0.09, 0.09, 0.72, [grillX, hoodY + 0.62, grillZ], steelBrushedOpt, 'paper', 0.66, [0, 0, 0], 16);

    const smokeParticles = [];
    const smokeMat = new THREE.MeshBasicMaterial({ color: 0xf8fafc, transparent: true, opacity: 0.36, depthWrite: false });
    for (let i = 0; i < 14; i++) {
      const sp = new THREE.Mesh(new THREE.SphereGeometry(0.035 + (i % 3) * 0.012, 10, 8), smokeMat.clone());
      sp.userData = {
        phase: (i / 14) * Math.PI * 2,
        baseX: grillX + ((i % 5) - 2) * 0.15,
        baseZ: grillZ + ((i % 3) - 1) * 0.08,
        speed: 0.35 + (i % 4) * 0.07
      };
      layer3.add(sp);
      smokeParticles.push(sp);
    }

    const vendorGroup = new THREE.Group();
    vendorGroup.position.set(-0.52, BASE_Y, grillZ + 0.08);
    layer3.add(vendorGroup);

    const skinOpt = { color: 0xf1c29b, roughness: 0.65 };
    const shirtOpt = { color: 0x1e293b, roughness: 0.75 };
    const apronOpt = { color: 0xd95d39, roughness: 0.7 };
    const capOpt = { color: 0xfacc15, roughness: 0.6 };

    addCyl(vendorGroup, 0.055, 0.048, 0.68, [-0.08, 0.34, 0], { color: 0x334155, roughness: 0.8 }, 'dark', 0.62, [0, 0, 0], 12);
    addCyl(vendorGroup, 0.055, 0.048, 0.68, [ 0.08, 0.34, 0], { color: 0x334155, roughness: 0.8 }, 'dark', 0.62, [0, 0, 0], 12);

    const vendorTorso = new THREE.Group();
    vendorTorso.position.set(0, 0.96, 0);
    vendorGroup.add(vendorTorso);

    addCyl(vendorTorso, 0.16, 0.14, 0.54, [0, 0, 0], shirtOpt, 'shade', 0.64, [0, 0, 0], 16);
    addBox(vendorTorso, 0.04, 0.58, 0.25, [0.15, -0.04, 0], apronOpt, 'accent', 0.65);

    const vendorHead = new THREE.Group();
    vendorHead.position.set(0, 0.42, 0);
    vendorTorso.add(vendorHead);
    addSph(vendorHead, 0.135, [0, 0, 0], skinOpt, 'paper', 0.66, [0.95, 1.05, 0.95]);
    addSph(vendorHead, 0.015, [0.125, 0.02, -0.045], { color: 0x1d1b19 }, 'dark', 0.67);
    addSph(vendorHead, 0.015, [0.125, 0.02,  0.045], { color: 0x1d1b19 }, 'dark', 0.67);
    addSph(vendorHead, 0.142, [0, 0.045, 0], capOpt, 'accent', 0.68, [1, 0.72, 1]);
    addBox(vendorHead, 0.14, 0.018, 0.18, [0.13, 0.05, 0], capOpt, 'accent', 0.68, [0, 0, -0.15]);

    const vendorRightArm = new THREE.Group();
    vendorRightArm.position.set(0.04, 0.18, 0.18);
    vendorTorso.add(vendorRightArm);
    addCyl(vendorRightArm, 0.042, 0.036, 0.34, [0.14, -0.06, -0.06], skinOpt, 'paper', 0.66, [0.25, 0, 1.15], 12);
    addBox(vendorRightArm, 0.24, 0.012, 0.018, [0.36, -0.14, -0.10], steelBrushedOpt, 'dark', 0.67, [0, 0.2, -0.15]);
    addCyl(vendorTorso, 0.042, 0.036, 0.34, [0.02, 0.02, -0.19], skinOpt, 'paper', 0.66, [-0.15, 0, 0.15], 12);

    const ROOF_Y = BASE_Y + POST_H;
    const ROOF_W = 2.32, ROOF_D = 1.88, ROOF_SLOPE = 0.14;

    addBox(layer4, ROOF_W - 0.08, 0.06, 0.06, [0, ROOF_Y + 0.06, BOOTH_Z + ROOF_D / 2 - 0.12], steelDarkOpt, 'dark', 0.72);
    addBox(layer4, ROOF_W - 0.08, 0.06, 0.06, [0, ROOF_Y - 0.16, BOOTH_Z - ROOF_D / 2 + 0.12], steelDarkOpt, 'dark', 0.72);
    for (const tx of [-0.95, 0, 0.95]) {
      addBox(layer4, 0.05, 0.06, ROOF_D, [tx, ROOF_Y - 0.05, BOOTH_Z], steelDarkOpt, 'dark', 0.73, [ROOF_SLOPE, 0, 0]);
    }

    addBox(layer4, ROOF_W, 0.045, ROOF_D, [0, ROOF_Y + 0.01, BOOTH_Z], spandekWallOpt, 'shade', 0.76, [ROOF_SLOPE, 0, 0]);
    addBox(layer4, ROOF_W + 0.02, 0.11, 0.03, [0, ROOF_Y + 0.11, BOOTH_Z + ROOF_D / 2 - 0.01], { color: 0xfacc15, roughness: 0.4 }, 'accent', 0.78);

    addBox(layer4, 1.68, 0.38, 0.07, [0, ROOF_Y + 0.34, BOOTH_Z + ROOF_D / 2 - 0.08], {
      map: TEX.sign,
      emissive: 0xffffff,
      emissiveMap: TEX.sign,
      emissiveIntensity: 0.65,
      roughness: 0.3
    }, 'accent', 0.82, [0, 0, 0], true);

    addBox(layer4, 0.04, 0.56, 0.46, [BOOTH_W / 2 + 0.04, BASE_Y + 1.48, BOOTH_Z + BOOTH_D / 2 - 0.25], {
      map: TEX.menu,
      roughness: 0.4
    }, 'paper', 0.8);

    const bulbZ = BOOTH_Z + ROOF_D / 2 - 0.16;
    for (const bx of [-0.75, -0.25, 0.25, 0.75]) {
      addCyl(layer4, 0.005, 0.005, 0.16, [bx, ROOF_Y + 0.02, bulbZ], steelDarkOpt, 'dark', 0.79, [0, 0, 0], 6);
      const bulbMat = new THREE.MeshStandardMaterial({ color: 0xfef08a, emissive: 0xfacc15, emissiveIntensity: 1.6, roughness: 0.2 });
      const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.038, 12, 10), bulbMat);
      bulb.position.set(bx, ROOF_Y - 0.08, bulbZ);
      layer4.add(bulb);
      registerDualMesh(bulb, bulbMat, 'accent', 0.8, 22, true);
    }

    const seatBaseX = -0.58, seatBaseZ = 0.92;
    addCyl(layer4, 0.28, 0.28, 0.035, [seatBaseX, BASE_Y + 0.66, seatBaseZ], { color: 0xb87a4b, roughness: 0.5 }, 'accent', 0.85, [0, 0, 0], 20);
    addCyl(layer4, 0.03, 0.03, 0.64, [seatBaseX, BASE_Y + 0.33, seatBaseZ], steelDarkOpt, 'dark', 0.84, [0, 0, 0], 12);
    addCyl(layer4, 0.18, 0.20, 0.025, [seatBaseX, BASE_Y + 0.012, seatBaseZ], steelDarkOpt, 'dark', 0.83, [0, 0, 0], 16);

    for (const [sx, sz] of [[seatBaseX - 0.42, seatBaseZ - 0.08], [seatBaseX + 0.38, seatBaseZ + 0.18]]) {
      addCyl(layer4, 0.15, 0.15, 0.035, [sx, BASE_Y + 0.44, sz], { color: 0xc28554, roughness: 0.55 }, 'accent', 0.87, [0, 0, 0], 16);
      addCyl(layer4, 0.022, 0.022, 0.43, [sx, BASE_Y + 0.22, sz], steelDarkOpt, 'dark', 0.86, [0, 0, 0], 10);
      addCyl(layer4, 0.12, 0.13, 0.02, [sx, BASE_Y + 0.01, sz], steelDarkOpt, 'dark', 0.85, [0, 0, 0], 14);
    }

    const potX = 0.98, potZ = 0.98;
    addCyl(layer4, 0.15, 0.11, 0.26, [potX, BASE_Y + 0.13, potZ], { color: 0xc26d48, roughness: 0.75 }, 'shade', 0.88, [0, 0, 0], 14);
    addSph(layer4, 0.17, [potX, BASE_Y + 0.34, potZ], { color: 0x4d7c3f, roughness: 0.85 }, 'paper', 0.9, [1, 1.25, 1]);
    addSph(layer4, 0.12, [potX - 0.08, BASE_Y + 0.29, potZ + 0.06], { color: 0x659954, roughness: 0.85 }, 'paper', 0.9);

    const pinDefs = [
      { key: 'paving', layer: layer1, pos: [0.45, 0.05, 0.95] },
      { key: 'drain', layer: layer1, pos: [drainX, 0.05, 0.25] },
      { key: 'etalase', layer: layer2, pos: [caseX, caseY0 + 0.24, caseZ + 0.1] },
      { key: 'saus', layer: layer2, pos: [-0.6, topY + 0.15, caseZ + 0.06] },
      { key: 'grill', layer: layer3, pos: [grillX, grillY0 + GRILL_H + 0.06, grillZ] },
      { key: 'hood', layer: layer3, pos: [grillX - 0.25, hoodY, grillZ] },
      { key: 'neon', layer: layer4, pos: [0.3, ROOF_Y + 0.34, BOOTH_Z + ROOF_D / 2 - 0.08] },
      { key: 'seating', layer: layer4, pos: [seatBaseX, BASE_Y + 0.68, seatBaseZ] },
      { key: 'lpg', layer: layer3, pos: [lpgX, lpgY + 0.05, grillZ + 0.25] }
    ];
    for (const pd of pinDefs) {
      const obj = new THREE.Object3D();
      obj.position.set(...pd.pos);
      pd.layer.add(obj);
      anchors[pd.key] = obj;
    }

    frameHooks.push((elapsedSec) => {
      for (let i = 0; i < burnerGlowMats.length; i++) {
        burnerGlowMats[i].emissiveIntensity = 1.25 + Math.sin(elapsedSec * 5 + i) * 0.25;
      }
      for (const sp of smokeParticles) {
        const cycle = (elapsedSec * sp.userData.speed + sp.userData.phase) % 1;
        const yStart = grillY0 + GRILL_H + 0.06;
        const yEnd = hoodY - 0.04;
        sp.position.y = yStart + cycle * (yEnd - yStart);
        sp.position.x = sp.userData.baseX + Math.sin(elapsedSec * 2.5 + sp.userData.phase) * 0.03;
        sp.position.z = sp.userData.baseZ + Math.cos(elapsedSec * 2.2 + sp.userData.phase) * 0.03;
        sp.scale.setScalar(0.7 + cycle * 0.9);
        sp.material.opacity = state.visualTheme === 'ink' ? 0 : Math.sin(cycle * Math.PI) * 0.34;
      }
      vendorTorso.rotation.y = Math.sin(elapsedSec * 1.8) * 0.08;
      vendorRightArm.rotation.z = Math.sin(elapsedSec * 3.4) * 0.12;
      vendorHead.rotation.z = Math.sin(elapsedSec * 1.5) * 0.04;

      frontCutawayGroup.position.x = -state.cutawayProgress * 1.45;
      frontCutawayGroup.position.z = state.cutawayProgress * 0.25;
    });
  }

  // =========================================================
  // 6. PEMBANGUN SKENARIO 2: RUMAH TIPE 42/60
  // =========================================================
  function buildRumahScenario() {
    resetSceneRegistry();
    const [layer1, layer2, layer3, layer4] = layers;

    const PLOT_W = 6.0, PLOT_L = 10.0;
    const HOUSE_W = 6.0, HOUSE_L = 7.0, HOUSE_Z = -1.1;

    const grassTex = TEX.grass.clone();
    grassTex.repeat.set(3, 5);
    grassTex.needsUpdate = true;

    const stoneTex = TEX.stone.clone();
    stoneTex.repeat.set(6, 1);
    stoneTex.needsUpdate = true;

    const brickTex = TEX.brick.clone();
    brickTex.repeat.set(3, 2);
    brickTex.needsUpdate = true;

    const tileTex = TEX.terracotta.clone();
    tileTex.repeat.set(6, 2);
    tileTex.needsUpdate = true;

    const pavingTex = TEX.paving.clone();
    pavingTex.repeat.set(2, 3);
    pavingTex.needsUpdate = true;

    addBox(layer1, PLOT_W, 0.14, PLOT_L, [0, -0.07, 0], { map: grassTex, roughness: 0.92 }, 'ground', 0.05);
    addBox(layer1, HOUSE_W + 0.16, 0.34, HOUSE_L + 0.16, [0, 0.17, HOUSE_Z], { map: stoneTex, roughness: 0.9 }, 'stone', 0.08);

    const concreteOpt = { color: 0xbab6ae, roughness: 0.85 };
    addBox(layer1, HOUSE_W, 0.22, 0.2, [0, 0.45, HOUSE_Z - HOUSE_L / 2 + 0.1], concreteOpt, 'shade', 0.11);
    addBox(layer1, HOUSE_W, 0.22, 0.2, [0, 0.45, HOUSE_Z + HOUSE_L / 2 - 0.1], concreteOpt, 'shade', 0.11);
    addBox(layer1, 0.2, 0.22, HOUSE_L, [-HOUSE_W / 2 + 0.1, 0.45, HOUSE_Z], concreteOpt, 'shade', 0.11);
    addBox(layer1, 0.2, 0.22, HOUSE_L, [ HOUSE_W / 2 - 0.1, 0.45, HOUSE_Z], concreteOpt, 'shade', 0.11);

    addBox(layer1, HOUSE_W - 0.1, 0.03, HOUSE_L - 0.1, [0, 0.52, HOUSE_Z], { color: 0x2b2b2e, roughness: 0.6 }, 'stone', 0.13);
    addBox(layer1, HOUSE_W - 0.08, 0.1, HOUSE_L - 0.08, [0, 0.585, HOUSE_Z], { color: 0xe6e1d8, roughness: 0.7 }, 'paper', 0.15);

    const floorY = 0.642;
    addBox(layer1, 3.1, 0.015, 4.2, [1.35, floorY, HOUSE_Z + 1.3], { color: 0xf4efe6, roughness: 0.45 }, 'paper', 0.17);
    addBox(layer1, 2.7, 0.015, 3.4, [-1.55, floorY, HOUSE_Z + 1.7], { color: 0xe8d5bc, roughness: 0.6 }, 'shade', 0.17);
    addBox(layer1, 2.7, 0.015, 3.2, [-1.55, floorY, HOUSE_Z - 1.75], { color: 0xe8d5bc, roughness: 0.6 }, 'shade', 0.17);
    addBox(layer1, 3.1, 0.015, 2.5, [1.35, floorY, HOUSE_Z - 2.1], { color: 0xd5e3e8, roughness: 0.5 }, 'shade', 0.17);

    addCadDimLine(
      layer1,
      new THREE.Vector3(-PLOT_W / 2, 0.04, PLOT_L / 2 + 0.65),
      new THREE.Vector3( PLOT_W / 2, 0.04, PLOT_L / 2 + 0.65),
      new THREE.Vector3(0, 0, 1),
      '6.0 m',
      new THREE.Vector3(0, 0.22, 0.35),
      0.24, 1.9, 0.48
    );
    addCadDimLine(
      layer1,
      new THREE.Vector3(PLOT_W / 2 + 0.65, 0.04, -PLOT_L / 2),
      new THREE.Vector3(PLOT_W / 2 + 0.65, 0.04,  PLOT_L / 2),
      new THREE.Vector3(1, 0, 0),
      '10.0 m',
      new THREE.Vector3(0.45, 0.22, 0),
      0.24, 1.9, 0.48
    );
    const lbBadge = makeCadLabelSprite('LB 42 m²', true, 2.0, 0.5);
    lbBadge.position.set(-1.5, 0.72, HOUSE_Z + 0.2);
    layer1.add(lbBadge);

    const WALL_BASE = 0.64, WALL_H = 3.0, WALL_T = 0.15;
    const plasterOpt = { color: 0xf7f4ed, roughness: 0.85 };
    const wallAccentOpt = { color: 0xe6dfd3, roughness: 0.85 };
    const brickOpt = { map: brickTex, roughness: 0.88 };
    const frameOpt = { color: 0x2c2a29, roughness: 0.45, metalness: 0.3 };
    const woodOpt = { color: 0x9c663b, roughness: 0.65 };
    const glassOpt = { color: 0x93c5fd, roughness: 0.12, metalness: 0.15, transparent: true, opacity: 0.58 };

    const colCoords = [
      [-HOUSE_W / 2 + 0.09, HOUSE_Z - HOUSE_L / 2 + 0.09],
      [ HOUSE_W / 2 - 0.09, HOUSE_Z - HOUSE_L / 2 + 0.09],
      [-HOUSE_W / 2 + 0.09, HOUSE_Z + HOUSE_L / 2 - 0.09],
      [ HOUSE_W / 2 - 0.09, HOUSE_Z + HOUSE_L / 2 - 0.09],
      [-HOUSE_W / 2 + 0.09, HOUSE_Z],
      [ HOUSE_W / 2 - 0.09, HOUSE_Z]
    ];
    for (const [cx, cz] of colCoords) {
      addBox(layer2, 0.18, WALL_H, 0.18, [cx, WALL_BASE + WALL_H / 2, cz], concreteOpt, 'shade', 0.25);
    }

    addBox(layer2, HOUSE_W - 0.36, WALL_H, WALL_T, [0, WALL_BASE + WALL_H / 2, HOUSE_Z - HOUSE_L / 2 + 0.08], plasterOpt, 'paper', 0.28);
    addBox(layer2, WALL_T, WALL_H, HOUSE_L * 0.48, [-HOUSE_W / 2 + 0.08, WALL_BASE + WALL_H / 2, HOUSE_Z - HOUSE_L * 0.24], plasterOpt, 'shade', 0.28);
    addBox(layer2, WALL_T * 0.92, WALL_H * 0.68, HOUSE_L * 0.46, [-HOUSE_W / 2 + 0.08, WALL_BASE + (WALL_H * 0.68) / 2, HOUSE_Z + HOUSE_L * 0.23], brickOpt, 'accent', 0.3);
    addBox(layer2, WALL_T, WALL_H * 0.32, HOUSE_L * 0.46, [-HOUSE_W / 2 + 0.08, WALL_BASE + WALL_H * 0.84, HOUSE_Z + HOUSE_L * 0.23], plasterOpt, 'shade', 0.31);

    const rightWallCutaway = new THREE.Group();
    layer2.add(rightWallCutaway);

    const rwX = HOUSE_W / 2 - 0.08;
    addBox(rightWallCutaway, WALL_T, 0.95, HOUSE_L - 0.36, [rwX, WALL_BASE + 0.475, HOUSE_Z], wallAccentOpt, 'shade', 0.32);
    addBox(rightWallCutaway, WALL_T, 0.65, HOUSE_L - 0.36, [rwX, WALL_BASE + WALL_H - 0.325, HOUSE_Z], wallAccentOpt, 'shade', 0.32);
    addBox(rightWallCutaway, WALL_T, 1.4, 1.5, [rwX, WALL_BASE + 1.65, HOUSE_Z - 2.55], wallAccentOpt, 'shade', 0.32);
    addBox(rightWallCutaway, WALL_T, 1.4, 1.5, [rwX, WALL_BASE + 1.65, HOUSE_Z + 2.55], wallAccentOpt, 'shade', 0.32);
    addBox(rightWallCutaway, WALL_T, 1.4, 0.7, [rwX, WALL_BASE + 1.65, HOUSE_Z], wallAccentOpt, 'shade', 0.32);

    for (const wz of [HOUSE_Z - 1.15, HOUSE_Z + 1.15]) {
      addBox(rightWallCutaway, 0.11, 0.06, 1.45, [rwX, WALL_BASE + 0.98, wz], frameOpt, 'stone', 0.35);
      addBox(rightWallCutaway, 0.11, 0.06, 1.45, [rwX, WALL_BASE + 2.32, wz], frameOpt, 'stone', 0.35);
      addBox(rightWallCutaway, 0.11, 1.4, 0.06, [rwX, WALL_BASE + 1.65, wz - 0.7], frameOpt, 'stone', 0.35);
      addBox(rightWallCutaway, 0.11, 1.4, 0.06, [rwX, WALL_BASE + 1.65, wz + 0.7], frameOpt, 'stone', 0.35);
      addBox(rightWallCutaway, 0.08, 1.32, 0.05, [rwX, WALL_BASE + 1.65, wz], frameOpt, 'stone', 0.35);
      addBox(rightWallCutaway, 0.02, 1.3, 1.36, [rwX - 0.02, WALL_BASE + 1.65, wz], glassOpt, 'paper', 0.36, [0, 0, 0], true);
    }

    const fwZ = HOUSE_Z + HOUSE_L / 2 - 0.08;
    addBox(layer2, HOUSE_W - 0.36, 0.65, WALL_T, [0, WALL_BASE + WALL_H - 0.325, fwZ], plasterOpt, 'paper', 0.34);
    addBox(layer2, 0.65, 2.35, WALL_T, [-HOUSE_W / 2 + 0.5, WALL_BASE + 1.175, fwZ], plasterOpt, 'paper', 0.34);
    addBox(layer2, 0.85, 2.35, WALL_T, [0.15, WALL_BASE + 1.175, fwZ], plasterOpt, 'paper', 0.34);
    addBox(layer2, 0.55, 2.35, WALL_T, [HOUSE_W / 2 - 0.45, WALL_BASE + 1.175, fwZ], plasterOpt, 'paper', 0.34);

    const winFX = -1.42;
    addBox(layer2, 1.85, 0.95, WALL_T, [winFX, WALL_BASE + 0.475, fwZ], plasterOpt, 'paper', 0.36);
    addBox(layer2, 1.85, 0.06, 0.11, [winFX, WALL_BASE + 0.98, fwZ], frameOpt, 'stone', 0.37);
    addBox(layer2, 1.85, 0.06, 0.11, [winFX, WALL_BASE + 2.32, fwZ], frameOpt, 'stone', 0.37);
    addBox(layer2, 0.06, 1.4, 0.11, [winFX - 0.9, WALL_BASE + 1.65, fwZ], frameOpt, 'stone', 0.37);
    addBox(layer2, 0.06, 1.4, 0.11, [winFX + 0.9, WALL_BASE + 1.65, fwZ], frameOpt, 'stone', 0.37);
    addBox(layer2, 0.05, 1.32, 0.08, [winFX, WALL_BASE + 1.65, fwZ], frameOpt, 'stone', 0.37);
    addBox(layer2, 1.76, 1.3, 0.02, [winFX, WALL_BASE + 1.65, fwZ - 0.02], glassOpt, 'paper', 0.38, [0, 0, 0], true);

    const doorX = 1.42;
    addBox(layer2, 1.12, 0.06, 0.12, [doorX, WALL_BASE + 2.32, fwZ], frameOpt, 'stone', 0.38);
    addBox(layer2, 0.06, 2.35, 0.12, [doorX - 0.53, WALL_BASE + 1.175, fwZ], frameOpt, 'stone', 0.38);
    addBox(layer2, 0.06, 2.35, 0.12, [doorX + 0.53, WALL_BASE + 1.175, fwZ], frameOpt, 'stone', 0.38);
    addBox(layer2, 1.0, 2.26, 0.06, [doorX, WALL_BASE + 1.13, fwZ - 0.02], woodOpt, 'accent', 0.39);
    addBox(layer2, 0.72, 0.85, 0.08, [doorX, WALL_BASE + 1.65, fwZ - 0.02], { color: 0x87542d, roughness: 0.6 }, 'accent', 0.4);
    addBox(layer2, 0.72, 0.75, 0.08, [doorX, WALL_BASE + 0.65, fwZ - 0.02], { color: 0x87542d, roughness: 0.6 }, 'accent', 0.4);

    const partH = 2.45;
    addBox(layer2, 0.11, partH, HOUSE_L - 0.4, [-0.15, WALL_BASE + partH / 2, HOUSE_Z], { color: 0xede8de, roughness: 0.85 }, 'paper', 0.42);
    addBox(layer2, 2.7, partH, 0.11, [-1.55, WALL_BASE + partH / 2, HOUSE_Z - 0.1], { color: 0xede8de, roughness: 0.85 }, 'paper', 0.42);
    addBox(layer2, 3.0, partH, 0.11, [1.35, WALL_BASE + partH / 2, HOUSE_Z - 0.85], { color: 0xede8de, roughness: 0.85 }, 'paper', 0.42);
    addBox(layer2, 1.9, 0.82, 0.6, [1.8, WALL_BASE + 0.41, HOUSE_Z - HOUSE_L / 2 + 0.5], { color: 0xd6d1c7, roughness: 0.5 }, 'shade', 0.44);
    addBox(layer2, 1.5, 0.45, 1.9, [-1.6, WALL_BASE + 0.225, HOUSE_Z + 1.6], { color: 0xcbd5e1, roughness: 0.8 }, 'shade', 0.44);

    const ROOF_BASE = WALL_BASE + WALL_H;
    const EAVES = 0.55;
    const ROOF_W = HOUSE_W + EAVES * 2;
    const ROOF_L = HOUSE_L + EAVES * 2;
    const PITCH = 0.48;
    const HALF_SPAN = ROOF_W / 2;
    const RIDGE_RISE = Math.tan(PITCH) * HALF_SPAN;
    const SLOPE_LEN = HALF_SPAN / Math.cos(PITCH);

    addBox(layer3, HOUSE_W, 0.18, 0.18, [0, ROOF_BASE + 0.09, HOUSE_Z - HOUSE_L / 2 + 0.09], concreteOpt, 'shade', 0.52);
    addBox(layer3, HOUSE_W, 0.18, 0.18, [0, ROOF_BASE + 0.09, HOUSE_Z + HOUSE_L / 2 - 0.09], concreteOpt, 'shade', 0.52);
    addBox(layer3, 0.18, 0.18, HOUSE_L, [-HOUSE_W / 2 + 0.09, ROOF_BASE + 0.09, HOUSE_Z], concreteOpt, 'shade', 0.52);
    addBox(layer3, 0.18, 0.18, HOUSE_L, [ HOUSE_W / 2 - 0.09, ROOF_BASE + 0.09, HOUSE_Z], concreteOpt, 'shade', 0.52);

    const steelOpt = { color: 0x94a3b8, roughness: 0.35, metalness: 0.65 };
    const trussY0 = ROOF_BASE + 0.22;
    for (let tz = HOUSE_Z - HOUSE_L / 2 + 0.2; tz <= HOUSE_Z + HOUSE_L / 2 - 0.1; tz += 1.32) {
      addBox(layer3, HOUSE_W - 0.1, 0.07, 0.05, [0, trussY0, tz], steelOpt, 'stone', 0.56);
      addBox(layer3, 0.05, RIDGE_RISE - 0.1, 0.05, [0, trussY0 + (RIDGE_RISE - 0.1) / 2, tz], steelOpt, 'stone', 0.57);
      addBox(layer3, 0.04, RIDGE_RISE * 0.72, 0.04, [-1.1, trussY0 + RIDGE_RISE * 0.34, tz], steelOpt, 'stone', 0.58, [0, 0, -0.55]);
      addBox(layer3, 0.04, RIDGE_RISE * 0.72, 0.04, [ 1.1, trussY0 + RIDGE_RISE * 0.34, tz], steelOpt, 'stone', 0.58, [0, 0,  0.55]);
      addBox(layer3, SLOPE_LEN, 0.08, 0.05, [-HALF_SPAN / 2, trussY0 + RIDGE_RISE / 2, tz], steelOpt, 'stone', 0.59, [0, 0, PITCH]);
      addBox(layer3, SLOPE_LEN, 0.08, 0.05, [ HALF_SPAN / 2, trussY0 + RIDGE_RISE / 2, tz], steelOpt, 'stone', 0.59, [0, 0, -PITCH]);
    }

    const tileOpt1 = { map: tileTex, roughness: 0.72 };
    const tileOpt2 = { color: 0xb85235, roughness: 0.75 };
    const fasciaOpt = { color: 0xf8f5ee, roughness: 0.7 };

    const roofCenterY = trussY0 + RIDGE_RISE / 2 + 0.07;
    addBox(layer3, SLOPE_LEN + 0.08, 0.05, ROOF_L, [-HALF_SPAN / 2, roofCenterY, HOUSE_Z], tileOpt1, 'accent', 0.64, [0, 0, PITCH]);
    addBox(layer3, SLOPE_LEN + 0.08, 0.05, ROOF_L, [ HALF_SPAN / 2, roofCenterY, HOUSE_Z], tileOpt1, 'accent', 0.64, [0, 0, -PITCH]);

    for (let r = 0; r < 6; r++) {
      const frac = (r + 0.5) / 6;
      const dx = HALF_SPAN * frac;
      const dy = RIDGE_RISE * (1 - frac);
      addBox(layer3, 0.56, 0.045, ROOF_L + 0.04, [-dx, trussY0 + dy + 0.11, HOUSE_Z], r % 2 === 0 ? tileOpt1 : tileOpt2, 'accent', 0.66, [0, 0, PITCH + 0.04]);
      addBox(layer3, 0.56, 0.045, ROOF_L + 0.04, [ dx, trussY0 + dy + 0.11, HOUSE_Z], r % 2 === 0 ? tileOpt1 : tileOpt2, 'accent', 0.66, [0, 0, -PITCH - 0.04]);
    }

    addBox(layer3, 0.28, 0.16, ROOF_L + 0.1, [0, trussY0 + RIDGE_RISE + 0.12, HOUSE_Z], { color: 0xa6462b, roughness: 0.65 }, 'accent', 0.68);
    addBox(layer3, 0.06, 0.24, ROOF_L + 0.06, [-HALF_SPAN, trussY0 - 0.04, HOUSE_Z], fasciaOpt, 'paper', 0.68);
    addBox(layer3, 0.06, 0.24, ROOF_L + 0.06, [ HALF_SPAN, trussY0 - 0.04, HOUSE_Z], fasciaOpt, 'paper', 0.68);

    const frontYardZ0 = HOUSE_Z + HOUSE_L / 2;
    addBox(layer4, 2.7, 0.22, 1.1, [1.35, 0.11, frontYardZ0 + 0.55], { color: 0xe6e0d4, roughness: 0.6 }, 'paper', 0.74);
    addBox(layer4, 1.6, 0.11, 0.35, [1.4, 0.055, frontYardZ0 + 1.25], { color: 0xd4cec2, roughness: 0.7 }, 'shade', 0.75);

    const cpW = 2.75;
    const cpL = PLOT_L / 2 - frontYardZ0 - 0.15;
    const cpZ = frontYardZ0 + cpL / 2 + 0.05;
    addBox(layer4, cpW, 0.06, cpL, [-PLOT_W / 2 + cpW / 2 + 0.12, 0.03, cpZ], { map: pavingTex, roughness: 0.85 }, 'shade', 0.76);

    const carX = -PLOT_W / 2 + cpW / 2 + 0.12;
    const carMat = { color: 0xf8fafc, roughness: 0.35, metalness: 0.2 };
    addBox(layer4, 1.48, 0.46, 2.15, [carX, 0.34, cpZ], carMat, 'paper', 0.8);
    addBox(layer4, 1.32, 0.38, 1.15, [carX, 0.74, cpZ - 0.12], carMat, 'paper', 0.82);
    addBox(layer4, 1.34, 0.3, 1.17, [carX, 0.73, cpZ - 0.12], glassOpt, 'stone', 0.83);

    addBox(layer4, 0.12, 0.55, PLOT_L, [-PLOT_W / 2 + 0.06, 0.275, 0], plasterOpt, 'shade', 0.85);
    addBox(layer4, 0.12, 0.55, PLOT_L, [ PLOT_W / 2 - 0.06, 0.275, 0], plasterOpt, 'shade', 0.85);

    const treeX = 2.25, treeZ = 4.25;
    addBox(layer4, 0.14, 1.15, 0.14, [treeX, 0.575, treeZ], woodOpt, 'stone', 0.86);
    const foliageOpt1 = { color: 0x628c54, roughness: 0.85 };
    const foliageOpt2 = { color: 0x76a366, roughness: 0.85 };
    for (const [fx, fy, fz, rad, opt] of [
      [treeX, 1.35, treeZ, 0.62, foliageOpt1],
      [treeX - 0.32, 1.18, treeZ + 0.2, 0.46, foliageOpt2],
      [treeX + 0.28, 1.22, treeZ - 0.18, 0.42, foliageOpt2]
    ]) {
      const m = new THREE.Mesh(
        new THREE.DodecahedronGeometry(rad, 0),
        new THREE.MeshStandardMaterial({ polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1, ...opt })
      );
      m.position.set(fx, fy, fz);
      layer4.add(m);
      registerDualMesh(m, m.material, 'ground', 0.9, 18, false);
    }

    const pinDefs = [
      { key: 'sloof', layer: layer1, pos: [2.2, 0.5, HOUSE_Z + 2.8] },
      { key: 'lantai', layer: layer1, pos: [-1.4, 0.66, HOUSE_Z + 1.5] },
      { key: 'kusen', layer: layer2, pos: [2.8, 1.8, HOUSE_Z + 1.15] },
      { key: 'bata', layer: layer2, pos: [-2.8, 1.6, HOUSE_Z + 1.4] },
      { key: 'genteng', layer: layer3, pos: [1.4, trussY0 + RIDGE_RISE * 0.55, HOUSE_Z + 0.6] },
      { key: 'truss', layer: layer3, pos: [-1.2, trussY0 + 0.25, HOUSE_Z + 2.4] },
      { key: 'carport', layer: layer4, pos: [carX, 0.85, cpZ] },
      { key: 'teras', layer: layer4, pos: [1.4, 0.3, frontYardZ0 + 0.7] },
      { key: 'interior', layer: layer2, pos: [1.5, WALL_BASE + 0.8, HOUSE_Z - 1.5] }
    ];
    for (const pd of pinDefs) {
      const obj = new THREE.Object3D();
      obj.position.set(...pd.pos);
      pd.layer.add(obj);
      anchors[pd.key] = obj;
    }

    frameHooks.push(() => {
      rightWallCutaway.position.x = state.cutawayProgress * 1.65;
    });
  }

  // =========================================================
  // 7. PEMBANGUN SKENARIO KUSTOM / CERITA MIKRO (JSON)
  // =========================================================
  const SAMPLE_CUSTOM_JSON = {
    mode: 'budget',
    panelTitle: 'Skenario Kustom: Booth Kopi Keliling',
    kicker: 'BOOTH KOPI ESPRESSO · LT 4,0 M²',
    unitNote: 'Lahan 2,0 × 2,0 m (4,0 m²)',
    budgets: [
      { val: 12, title: 'Rp 12 Jt', sub: 'Gerobak' },
      { val: 20, title: 'Rp 20 Jt', sub: 'Booth Mini' },
      { val: 35, title: 'Rp 35 Jt', sub: 'Kios' }
    ],
    defaultBudget: 20,
    objects: [
      { layer: 1, type: 'box', size: [2.0, 0.08, 2.0], pos: [0, 0, 0], color: '#bdb7ad', pin: 'tapak' },
      { layer: 2, type: 'box', size: [1.4, 0.85, 0.9], pos: [0, 0.46, -0.2], color: '#8b5a2b', pin: 'meja' },
      { layer: 3, type: 'box', size: [0.45, 0.42, 0.38], pos: [0.25, 1.1, -0.2], color: '#d4d4d8', pin: 'mesin' },
      { layer: 3, type: 'cyl', size: [0.11, 0.11, 0.35], pos: [-0.35, 1.06, -0.2], color: '#38bdf8', pin: 'grinder' },
      { layer: 4, type: 'box', size: [1.8, 0.06, 1.4], pos: [0, 2.05, -0.15], color: '#facc15', rot: [0.12, 0, 0], pin: 'kanopi' }
    ],
    segments: [
      { shortBtn: '1. Tapak', headline: '1. Lantai & Titik Jual', shortSpec: 'Sewa & lantai kerja 2×2m', pct: 0.15, narration: 'Titik jual strategis dua kali dua meter siap digunakan.', pins: [{ key: 'tapak', text: 'TAPAK 2×2M', dx: 55, dy: -35, primary: true }] },
      { shortBtn: '2. Booth', headline: '2. Meja Bar Kayu', shortSpec: 'Meja bar & rak penyimpanan', pct: 0.30, narration: 'Meja bar kayu kokoh menopang peralatan seduh kopi.', pins: [{ key: 'meja', text: 'MEJA BAR KAYU', dx: 60, dy: -35, primary: true }] },
      { shortBtn: '3. Mesin', headline: '3. Mesin Espresso & Grinder', shortSpec: 'Mesin 15 bar & grinder elektrik', pct: 0.33, narration: 'Mesin espresso dan grinder menjadi jantung kualitas rasa kopi.', pins: [{ key: 'mesin', text: 'MESIN ESPRESSO', dx: 62, dy: -32, primary: true }, { key: 'grinder', text: 'GRINDER', dx: -58, dy: -30, primary: false }] },
      { shortBtn: '4. Kanopi', headline: '4. Kanopi & Branding', shortSpec: 'Atap pelindung & papan menu', pct: 0.12, narration: 'Kanopi kuning cerah menarik perhatian pelanggan dari jauh.', pins: [{ key: 'kanopi', text: 'KANOPI KUNING', dx: 55, dy: -35, primary: true }] },
      { shortBtn: '5. Bahan', headline: '5. Biji Kopi & Rekap Modal', shortSpec: 'Stok biji arabika, susu & cup', pct: 0.10, narration: 'Stok biji kopi dan bahan baku lengkap siap melayani pelanggan.', pins: [{ key: 'mesin', text: 'SIAP SEDUH', dx: 60, dy: 10, primary: true }] }
    ]
  };

  function buildCustomScenario(cfg) {
    resetSceneRegistry();
    const objects = Array.isArray(cfg.objects) ? cfg.objects : [];
    objects.forEach((obj, idx) => {
      const lIdx = Math.max(0, Math.min(3, (Number(obj.layer) || 1) - 1));
      const parent = layers[lIdx];
      const pos = obj.pos || [0, 0.5, 0];
      const rot = obj.rot || [0, 0, 0];
      const col = obj.color || '#d95d39';
      const glow = Boolean(obj.glowNight);
      const order = 0.1 + (idx / Math.max(1, objects.length)) * 0.8;

      if (obj.type === 'cyl') {
        const [rT, rB, h] = obj.size || [0.2, 0.2, 0.5];
        addCyl(parent, rT, rB, h, pos, { color: col, roughness: 0.5 }, 'accent', order, rot, 18, glow);
      } else if (obj.type === 'sph') {
        const r = Array.isArray(obj.size) ? obj.size[0] : (obj.size || 0.25);
        addSph(parent, r, pos, { color: col, roughness: 0.5 }, 'paper', order, [1, 1, 1], glow);
      } else {
        const [w, h, d] = obj.size || [1, 0.5, 1];
        addBox(parent, w, h, d, pos, { color: col, roughness: 0.55 }, lIdx === 0 ? 'shade' : 'paper', order, rot, glow);
      }

      if (obj.pin) {
        const anc = new THREE.Object3D();
        anc.position.set(pos[0], pos[1], pos[2]);
        parent.add(anc);
        anchors[obj.pin] = anc;
      }
    });
  }

  // =========================================================
  // 8. SINKRONISASI UI, RAB / CERITA, CHECKLIST & KARAOKE
  // =========================================================
  function rebuildScenarioControlUI() {
    const scen = SCENARIOS[state.scenarioKey];
    const isStory = scen.mode === 'story';

    document.getElementById('panelScenarioTitle').textContent = scen.panelTitle;
    document.getElementById('atmKicker').textContent = scen.kicker;
    document.getElementById('panelPerUnitNote').textContent = scen.unitNote;
    document.getElementById('panelScaleLabel').textContent = isStory
      ? 'Target Durasi Video Vertikal'
      : 'Skala Anggaran / RAB Dinamis';
    document.getElementById('panelBreakdownTitle').textContent = isStory
      ? 'Alur Waktu & Atmosfer (5 Babak)'
      : 'Rincian 5 Pos Anggaran';
    document.getElementById('chkHeaderTitle').textContent = isStory
      ? 'RINGKASAN ALUR 5 BABAK'
      : 'REKAP 5 POS ANGGARAN';

    const budGroup = document.getElementById('budgetGroup');
    budGroup.innerHTML = scen.budgets
      .map((b) => {
        const act = b.val === state.budgetJuta;
        return `
          <button data-budget="${b.val}" class="bud-btn py-1.5 px-2 rounded-xl ${
            act ? 'bg-[#facc15] text-[#1d1b19] border-[#facc15]' : 'bg-[#292521] text-[#d6cfc4] border-[#3d3731]'
          } border text-center cursor-pointer transition">
            <div class="mono text-[10.5px] font-extrabold">${b.title}</div>
            <div class="text-[9px] opacity-85">${b.sub}</div>
          </button>
        `;
      })
      .join('');

    budGroup.querySelectorAll('.bud-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        state.budgetJuta = Number(btn.dataset.budget);
        if (isStory) {
          state.segDuration = Math.max(4.0, state.budgetJuta / scen.segments.length);
        }
        rebuildScenarioControlUI();
        updateAllRabUI();
      });
    });

    const segGroup = document.getElementById('segBtnGroup');
    segGroup.innerHTML = scen.segments
      .map((s, idx) => {
        const act = idx === state.segIdx;
        return `
          <button data-seg="${idx}" class="seg-btn py-1.5 px-1 rounded-xl ${
            act
              ? 'bg-[#facc15] text-[#1d1b19] font-extrabold border-[#facc15]'
              : 'bg-[#292521] text-[#d6cfc4] font-bold border-[#3d3731]'
          } text-[9.5px] leading-tight border cursor-pointer">
            ${s.shortBtn}
          </button>
        `;
      })
      .join('');

    segGroup.querySelectorAll('.seg-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        selectSegment(Number(btn.dataset.seg), true);
      });
    });
  }

  function updateAllRabUI() {
    const scen = SCENARIOS[state.scenarioKey];
    const seg = scen.segments[state.segIdx];
    const b = state.budgetJuta;
    const isStory = scen.mode === 'story';

    if (isStory) {
      const timeBadge = seg.timeLabel || `BABAK ${state.segIdx + 1}`;
      document.getElementById('statusBudgetPill').textContent = timeBadge;
      document.getElementById('panelTotalBudget').textContent = `${b} Detik`;
      document.getElementById('chkTotalBadge').textContent = `TOTAL ${b} DETIK`;
      document.getElementById('atmPctBadge').textContent = timeBadge;
    } else {
      document.getElementById('statusBudgetPill').textContent = fmtRupiahJt(b);
      document.getElementById('panelTotalBudget').textContent = fmtRupiahJt(b);
      document.getElementById('chkTotalBadge').textContent = `TOTAL ${fmtRupiahJt(b)}`;
      const pctInt = Math.round(seg.pct * 100);
      document.getElementById('atmPctBadge').textContent = `${pctInt}% · ${fmtRupiahJt(b * seg.pct)}`;
    }

    const panelRows = document.getElementById('panelRabRows');
    panelRows.innerHTML = scen.segments
      .map((s, idx) => {
        const isAct = idx === state.segIdx;
        const rightText = isStory
          ? (s.timeLabel || `${Math.round(b * s.pct)}s`)
          : fmtRupiahJt(b * s.pct);
        const leftText = isStory
          ? s.headline
          : `${s.headline} (${Math.round(s.pct * 100)}%)`;

        return `
          <div class="flex justify-between items-center py-0.5 ${isAct ? 'bg-white/10 rounded px-1.5 font-bold text-[#facc15]' : 'text-[#c9c1b6]'}">
            <span class="truncate pr-2">${leftText}</span>
            <span class="mono font-bold shrink-0">${rightText}</span>
          </div>
        `;
      })
      .join('');
  }

  function renderChecklistCard(progress01) {
    const card = document.getElementById('checklistCard');
    const isSeg5 = state.segIdx === 4;
    card.classList.toggle('visible', isSeg5);
    if (!isSeg5) return;

    const scen = SCENARIOS[state.scenarioKey];
    const b = state.budgetJuta;
    const isStory = scen.mode === 'story';
    const activeRow = Math.min(4, Math.floor(progress01 * 5));

    const rowsEl = document.getElementById('checklistRows');
    rowsEl.innerHTML = scen.segments
      .map((s, idx) => {
        const cleanName = s.headline.replace(/^\d+\.\s*/, '');
        const isAct = idx === activeRow;
        const rightBadge = isStory
          ? (s.timeLabel || `${Math.round(b * s.pct)} Detik`)
          : `${Math.round(s.pct * 100)}% · ${fmtRupiahJt(b * s.pct)}`;

        return `
          <div class="chk-row ${isAct ? 'active' : ''}">
            <div class="flex items-center gap-1.5 min-w-0">
              <span class="chk-num">${idx + 1}</span>
              <span class="truncate">${cleanName}</span>
            </div>
            <span class="mono shrink-0">${rightBadge}</span>
          </div>
        `;
      })
      .join('');
  }

  function renderKaraokeSubtitle(narrationText, progress01) {
    const band = document.getElementById('subtitleBand');
    const words = narrationText.trim().split(/\s+/);
    if (words.length === 0) {
      band.innerHTML = '';
      return;
    }

    const activeGlobalIdx =
      state.voiceOn && state.speechWordIdx >= 0
        ? Math.min(words.length - 1, state.speechWordIdx)
        : Math.min(words.length - 1, Math.floor(progress01 * words.length));

    const chunkSize = 4;
    const chunkIndex = Math.floor(activeGlobalIdx / chunkSize);
    const start = chunkIndex * chunkSize;
    const visibleWords = words.slice(start, start + chunkSize);

    const pillsHtml = visibleWords
      .map((w, localIdx) => {
        const isAct = start + localIdx === activeGlobalIdx;
        return `<span class="sub-pill ${isAct ? 'active' : ''}">${w}</span>`;
      })
      .join('');

    band.innerHTML = `<div class="sub-line">${pillsHtml}</div>`;
  }

  // =========================================================
  // 9. PROYEKSI MULTI-PIN 3D -> SVG
  // =========================================================
  const projVec = new THREE.Vector3();
  function updateMultiPins() {
    const scen = SCENARIOS[state.scenarioKey];
    const seg = scen.segments[state.segIdx];
    const svgEl = document.getElementById('pinSvg');
    const htmlLayer = document.getElementById('pinHtmlLayer');

    const pins = seg.pins || [];
    if (pins.length === 0) {
      svgEl.innerHTML = '';
      htmlLayer.innerHTML = '';
      return;
    }

    const svgW = 410;
    const svgH = 729;
    const minTopY = state.segIdx === 4 ? 268 : 118;
    const maxBotY = 615;
    const isBlueprint = state.visualTheme === 'blueprint';
    const strokeCol = isBlueprint ? '#38bdf8' : '#1d1b19';
    const dotFill = isBlueprint ? '#38bdf8' : '#facc15';

    let svgMarkup = '';
    let htmlMarkup = '';
    const placedLabels = [];

    pins.forEach((p) => {
      const anc = anchors[p.key];
      if (!anc) return;

      anc.getWorldPosition(projVec);
      projVec.project(camera);

      const ax = Math.max(26, Math.min(svgW - 26, (projVec.x * 0.5 + 0.5) * svgW));
      const ay = Math.max(minTopY, Math.min(maxBotY, (-projVec.y * 0.5 + 0.5) * svgH));

      let lx = Math.max(58, Math.min(svgW - 58, ax + (p.dx || 55)));
      let ly = Math.max(minTopY, Math.min(maxBotY, ay + (p.dy || -35)));

      for (const prev of placedLabels) {
        if (Math.abs(lx - prev.x) < 92 && Math.abs(ly - prev.y) < 28) {
          ly = Math.max(minTopY, prev.y - 30);
        }
      }
      placedLabels.push({ x: lx, y: ly });

      const elbowX = (ax + lx) * 0.5;
      svgMarkup += `
        <polyline fill="none" stroke="${strokeCol}" stroke-width="1.8" points="${ax.toFixed(1)},${ay.toFixed(1)} ${elbowX.toFixed(1)},${ly.toFixed(1)} ${lx.toFixed(1)},${ly.toFixed(1)}" />
        <circle cx="${ax.toFixed(1)}" cy="${ay.toFixed(1)}" r="6" fill="rgba(56, 189, 248, 0.32)" stroke="${strokeCol}" stroke-width="1.3" />
        <circle cx="${ax.toFixed(1)}" cy="${ay.toFixed(1)}" r="3" fill="${dotFill}" stroke="${strokeCol}" stroke-width="1.3" />
      `;

      const leftPct = (lx / svgW) * 100;
      const topPct = (ly / svgH) * 100;
      htmlMarkup += `
        <div class="comp-pin ${p.primary ? '' : 'secondary'}" style="left:${leftPct.toFixed(2)}%; top:${topPct.toFixed(2)}%;">
          ${p.text}
        </div>
      `;
    });

    svgEl.innerHTML = svgMarkup;
    htmlLayer.innerHTML = htmlMarkup;
  }

  // =========================================================
  // 10. NARASI SUARA (id-ID) & KONTROL SEGMEN
  // =========================================================
  let fallbackEndTimer = null;

  function speakIndonesian(text, segIndexAtStart) {
    if (fallbackEndTimer) {
      clearTimeout(fallbackEndTimer);
      fallbackEndTimer = null;
    }
    state.speechWordIdx = -1;

    if (!state.voiceOn || !('speechSynthesis' in window)) return;

    try {
      window.speechSynthesis.cancel();
      const utter = new SpeechSynthesisUtterance(text);
      utter.lang = 'id-ID';
      utter.rate = 1.03;

      utter.onboundary = (ev) => {
        if (ev.name === 'word') {
          const spokenSoFar = text.slice(0, ev.charIndex).trim();
          state.speechWordIdx = spokenSoFar ? spokenSoFar.split(/\s+/).length : 0;
        }
      };

      const advanceAfterSpeech = () => {
        if (state.playing && state.voiceOn && state.segIdx === segIndexAtStart) {
          const totalSegs = SCENARIOS[state.scenarioKey].segments.length;
          selectSegment((state.segIdx + 1) % totalSegs, true);
        }
      };

      utter.onend = () => {
        if (fallbackEndTimer) clearTimeout(fallbackEndTimer);
        fallbackEndTimer = setTimeout(advanceAfterSpeech, 420);
      };

      window.speechSynthesis.speak(utter);

      const wordCount = text.split(/\s+/).length;
      const safeMs = Math.max(5500, wordCount * 680 + 1800);
      fallbackEndTimer = setTimeout(advanceAfterSpeech, safeMs);
    } catch (e) {}
  }

  function selectSegment(idx, shouldSpeak = true) {
    const scen = SCENARIOS[state.scenarioKey];
    state.segIdx = idx;
    state.segElapsed = 0;
    state.speechWordIdx = -1;
    state.manualExplode = null;

    const seg = scen.segments[idx];
    document.getElementById('segProgressText').textContent = `Babak ${idx + 1} / ${scen.segments.length}`;
    document.getElementById('statusSegPill').textContent = `BABAK ${idx + 1}/${scen.segments.length}`;
    document.getElementById('atmHeadline').textContent = seg.headline;
    document.getElementById('atmSpecShort').textContent = seg.shortSpec;

    // Transisi tema visual otomatis & partikel hujan jika didefinisikan di segmen
    if (seg.theme) {
      applyVisualTheme(seg.theme);
    }
    state.rainActive = Boolean(seg.rain);

    document.querySelectorAll('.seg-btn').forEach((btn, i) => {
      const act = i === idx;
      btn.classList.toggle('bg-[#facc15]', act);
      btn.classList.toggle('text-[#1d1b19]', act);
      btn.classList.toggle('border-[#facc15]', act);
      btn.classList.toggle('font-extrabold', act);
      btn.classList.toggle('bg-[#292521]', !act);
      btn.classList.toggle('text-[#d6cfc4]', !act);
      btn.classList.toggle('border-[#3d3731]', !act);
      btn.classList.toggle('font-bold', !act);
    });

    updateAllRabUI();

    const camCfg = seg.cam || { pos: [7, 5.5, 7], target: [0, 1, 0], zoom: 1.0 };
    state.camGoal.pos.set(...camCfg.pos);
    state.camGoal.target.set(...camCfg.target);
    state.camGoal.zoom = camCfg.zoom;
    state.camAnimating = true;

    if (shouldSpeak) {
      speakIndonesian(seg.narration, idx);
    }
  }

  // =========================================================
  // 11. MODE VISUAL (SHADED 3D / INK PAPER / BLUEPRINT MALAM)
  // =========================================================
  function applyVisualTheme(theme) {
    state.visualTheme = theme; // 'shaded' | 'ink' | 'blueprint'
    const isInk = theme === 'ink';
    const isBp = theme === 'blueprint';
    const isShaded = theme === 'shaded';

    const stage = document.getElementById('stageBox');
    const btnShaded = document.getElementById('btnModeShaded');
    const btnInk = document.getElementById('btnModeInk');
    const btnBp = document.getElementById('btnModeBlueprint');
    const inkSliderBox = document.getElementById('inkSliderBox');

    stage.classList.toggle('ink-mode', isInk);
    stage.classList.toggle('blueprint-mode', isBp);

    btnShaded.className = `py-1.5 px-1.5 rounded-xl text-[10px] border cursor-pointer ${
      isShaded ? 'bg-[#facc15] text-[#1d1b19] font-extrabold border-[#facc15]' : 'bg-[#292521] text-[#d6cfc4] font-bold border-[#3d3731]'
    }`;
    btnInk.className = `py-1.5 px-1.5 rounded-xl text-[10px] border cursor-pointer ${
      isInk ? 'bg-[#facc15] text-[#1d1b19] font-extrabold border-[#facc15]' : 'bg-[#292521] text-[#d6cfc4] font-bold border-[#3d3731]'
    }`;
    btnBp.className = `py-1.5 px-1.5 rounded-xl text-[10px] border cursor-pointer ${
      isBp ? 'bg-[#38bdf8] text-[#091526] font-extrabold border-[#38bdf8]' : 'bg-[#292521] text-[#38bdf8] font-bold border-[#3d3731]'
    }`;

    inkSliderBox.classList.toggle('hidden', !isInk);
    inkSliderBox.classList.toggle('flex', isInk);

    for (const m of dualMeshes) {
      if (isInk) {
        m.material = m.userData.inkMat;
      } else if (isBp) {
        m.material = m.userData.blueprintMat;
      } else {
        m.material = m.userData.shadedMat;
      }
      if (m.userData.bpLines) {
        m.userData.bpLines.visible = isBp;
      }
    }

    for (const em of shadedEdgeMats) {
      em.visible = isShaded;
    }
    for (const lm of cadLineMats) {
      lm.color.setHex(isInk ? 0x1d1b19 : isBp ? 0x38bdf8 : 0xd95d39);
    }
    for (const sp of cadSprites) {
      sp.material.map = isInk ? sp.userData.inkTex : sp.userData.shadedTex;
      sp.material.needsUpdate = true;
    }

    updateInkDrawVisibility();
  }

  function updateInkDrawVisibility() {
    const p = state.inkDrawProgress;
    const isInk = state.visualTheme === 'ink';
    for (const ln of inkLinesList) {
      ln.visible = isInk && p >= (ln.userData.drawOrder || 0);
    }
    if (isInk) {
      for (const m of dualMeshes) {
        m.visible = p >= (m.userData.drawOrder || 0) * 0.95;
      }
    } else {
      for (const m of dualMeshes) {
        m.visible = true;
      }
    }
  }

  // =========================================================
  // 12. PERGANTIAN SKENARIO & EVENT HANDLER
  // =========================================================
  function switchScenario(key, customPayload = null) {
    state.scenarioKey = key;
    const scen = SCENARIOS[key];
    state.budgetJuta = scen.defaultBudget;
    state.segDuration = scen.mode === 'story' ? Math.max(4.0, scen.defaultBudget / scen.segments.length) : 5.5;
    state.layerGrow = [1, 0, 0, 0];
    state.manualExplode = null;
    state.currentExplode = 0;
    state.cutawayProgress = 0;
    state.rainActive = false;

    const sb = scen.shadowBound || 6.0;
    dirLight.shadow.camera.left = -sb;
    dirLight.shadow.camera.right = sb;
    dirLight.shadow.camera.top = sb;
    dirLight.shadow.camera.bottom = -sb;
    dirLight.shadow.camera.updateProjectionMatrix();
    updateCameraFrustum();

    document.querySelectorAll('.scen-btn').forEach((btn) => {
      const act = btn.dataset.scen === key;
      const isStoryBtn = btn.dataset.scen === 'pasar_hujan';
      btn.classList.toggle('bg-[#facc15]', act);
      btn.classList.toggle('text-[#1d1b19]', act);
      btn.classList.toggle('border-[#facc15]', act);
      btn.classList.toggle('font-extrabold', act);
      btn.classList.toggle('bg-[#292521]', !act);
      btn.classList.toggle('text-[#d6cfc4]', !act && !isStoryBtn);
      btn.classList.toggle('text-[#38bdf8]', !act && isStoryBtn);
      btn.classList.toggle('border-[#3d3731]', !act);
    });

    if (key === 'warung') {
      buildWarungScenario();
    } else if (key === 'rumah') {
      buildRumahScenario();
    } else if (key === 'pasar_hujan') {
      buildCustomScenario(PASAR_HUJAN_PRESET);
    } else if (key === 'custom' && customPayload) {
      buildCustomScenario(customPayload);
    }

    const firstTheme = scen.segments[0]?.theme || 'shaded';
    applyVisualTheme(firstTheme);
    rebuildScenarioControlUI();
    selectSegment(0, state.voiceOn);
  }

  document.querySelectorAll('.scen-btn').forEach((btn) => {
    btn.addEventListener('click', () => switchScenario(btn.dataset.scen));
  });

  document.getElementById('btnToggleCustom').addEventListener('click', () => {
    document.getElementById('customBuilderBox').classList.toggle('hidden');
  });

  document.getElementById('btnLoadSampleJson').addEventListener('click', () => {
    document.getElementById('customJsonInput').value = JSON.stringify(SAMPLE_CUSTOM_JSON, null, 2);
    document.getElementById('customStatusMsg').textContent = 'Contoh JSON RAB siap dirender!';
  });

  document.getElementById('btnLoadSampleStory').addEventListener('click', () => {
    document.getElementById('customJsonInput').value = JSON.stringify(PASAR_HUJAN_PRESET, null, 2);
    document.getElementById('customStatusMsg').textContent = 'Contoh JSON Cerita Mikro siap diedit & dirender!';
  });

  document.getElementById('btnApplyCustom').addEventListener('click', () => {
    const raw = document.getElementById('customJsonInput').value.trim();
    const statusEl = document.getElementById('customStatusMsg');
    if (!raw) {
      statusEl.textContent = 'Isi JSON terlebih dahulu atau klik Contoh Cerita / RAB.';
      return;
    }
    try {
      const parsed = JSON.parse(raw);
      SCENARIOS.custom = {
        id: 'custom',
        mode: parsed.mode || 'budget',
        panelTitle: parsed.panelTitle || 'Skenario Kustom',
        kicker: parsed.kicker || 'SKENARIO KUSTOM · 3D ISOMETRIK',
        unitNote: parsed.unitNote || 'Skala Parametrik',
        frustumSize: parsed.frustumSize || 7.2,
        shadowBound: parsed.shadowBound || 4.8,
        explodeStepY: parsed.explodeStepY || [0, 0.55, 1.15, 1.85],
        budgets: parsed.budgets || [
          { val: 10, title: 'Rp 10 Jt', sub: 'Paket A' },
          { val: 20, title: 'Rp 20 Jt', sub: 'Paket B' },
          { val: 35, title: 'Rp 35 Jt', sub: 'Paket C' }
        ],
        defaultBudget: parsed.defaultBudget || 20,
        segments: (parsed.segments || SAMPLE_CUSTOM_JSON.segments).map((s, idx) => ({
          shortBtn: s.shortBtn || `${idx + 1}. Tahap`,
          timeLabel: s.timeLabel || null,
          theme: s.theme || null,
          rain: Boolean(s.rain),
          headline: s.headline || `${idx + 1}. Tahap Skenario`,
          shortSpec: s.shortSpec || 'Detail komponen 3D',
          pct: typeof s.pct === 'number' ? s.pct : 0.2,
          narration: s.narration || s.headline || 'Tahap berikutnya.',
          cam: s.cam || { pos: [5.5, 4.4, 5.5], target: [0, 0.9, 0], zoom: idx === 4 ? 0.92 : 1.12 },
          explodeAuto: s.explodeAuto !== undefined ? s.explodeAuto : idx === 4 ? 0.55 : 0.0,
          cutaway: Boolean(s.cutaway),
          pins: s.pins || []
        }))
      };
      switchScenario('custom', parsed);
      statusEl.textContent = 'Berhasil memuat skenario kustom!';
    } catch (err) {
      statusEl.textContent = `Format JSON tidak valid: ${err.message}`;
    }
  });

  document.getElementById('btnModeShaded').addEventListener('click', () => applyVisualTheme('shaded'));
  document.getElementById('btnModeInk').addEventListener('click', () => applyVisualTheme('ink'));
  document.getElementById('btnModeBlueprint').addEventListener('click', () => applyVisualTheme('blueprint'));

  document.getElementById('btnSafeZone').addEventListener('click', (e) => {
    state.safeZone = !state.safeZone;
    document.getElementById('safeZoneOverlay').classList.toggle('visible', state.safeZone);
    e.target.classList.toggle('bg-[#facc15]', state.safeZone);
    e.target.classList.toggle('text-[#1d1b19]', state.safeZone);
  });

  const inkDrawSlider = document.getElementById('inkDrawSlider');
  const inkDrawVal = document.getElementById('inkDrawVal');
  inkDrawSlider.addEventListener('input', (e) => {
    const v = Number(e.target.value);
    state.inkDrawProgress = v / 100;
    inkDrawVal.textContent = `${v}%`;
    updateInkDrawVisibility();
  });

  const explodeSlider = document.getElementById('explodeSlider');
  const explodeVal = document.getElementById('explodeVal');
  explodeSlider.addEventListener('input', (e) => {
    const v = Number(e.target.value);
    state.manualExplode = v / 100;
    explodeVal.textContent = `${v}%`;
  });

  document.getElementById('btnAutoExplode').addEventListener('click', () => {
    state.manualExplode = null;
  });

  document.getElementById('btnPlayPause').addEventListener('click', (e) => {
    state.playing = !state.playing;
    e.target.textContent = state.playing ? '⏸ Pause Alur' : '▶ Play Alur';
    if (!state.playing && 'speechSynthesis' in window) {
      window.speechSynthesis.cancel();
    } else if (state.playing && state.voiceOn) {
      speakIndonesian(SCENARIOS[state.scenarioKey].segments[state.segIdx].narration, state.segIdx);
    }
  });

  document.getElementById('btnVoice').addEventListener('click', (e) => {
    state.voiceOn = !state.voiceOn;
    e.target.textContent = state.voiceOn ? '🔊 Suara ID: On' : '🔇 Suara ID: Off';
    e.target.classList.toggle('bg-[#facc15]', state.voiceOn);
    e.target.classList.toggle('text-[#1d1b19]', state.voiceOn);
    if (state.voiceOn) {
      speakIndonesian(SCENARIOS[state.scenarioKey].segments[state.segIdx].narration, state.segIdx);
    } else if ('speechSynthesis' in window) {
      window.speechSynthesis.cancel();
    }
  });

  document.getElementById('btnResetCam').addEventListener('click', () => {
    const seg = SCENARIOS[state.scenarioKey].segments[state.segIdx];
    const camCfg = seg.cam || { pos: [6.2, 4.9, 6.4], target: [0, 0.5, 0], zoom: 1.08 };
    state.camGoal.pos.set(...camCfg.pos);
    state.camGoal.target.set(...camCfg.target);
    state.camGoal.zoom = camCfg.zoom;
    state.camAnimating = true;
  });

  // =========================================================
  // 13. LOOP ANIMASI 60 FPS (KAMERA, HUJAN, CUTAWAY, PIN)
  // =========================================================
  let lastTime = performance.now();
  function animate(now) {
    const dt = Math.min(0.05, (now - lastTime) / 1000);
    lastTime = now;
    const elapsedSec = now / 1000;

    const scen = SCENARIOS[state.scenarioKey];
    const seg = scen.segments[state.segIdx];

    if (state.playing) {
      state.segElapsed += dt;
      if (!state.voiceOn && state.segElapsed >= state.segDuration) {
        selectSegment((state.segIdx + 1) % scen.segments.length, false);
      }
    }

    const progress01 = Math.min(1, state.segElapsed / state.segDuration);
    renderKaraokeSubtitle(seg.narration, progress01);
    renderChecklistCard(progress01);

    const lerpK = 1 - Math.exp(-dt * 4.8);
    if (state.camAnimating) {
      camera.position.lerp(state.camGoal.pos, lerpK);
      controls.target.lerp(state.camGoal.target, lerpK);
      camera.zoom += (state.camGoal.zoom - camera.zoom) * lerpK;
      camera.updateProjectionMatrix();
    }
    controls.update();

    // Pertumbuhan 4 Lapisan
    layers.forEach((grp, idx) => {
      const targetGrow = idx <= state.segIdx ? 1.0 : 0.001;
      state.layerGrow[idx] += (targetGrow - state.layerGrow[idx]) * (1 - Math.exp(-dt * 6.8));
      const g = state.layerGrow[idx];
      grp.visible = g > 0.02;
      grp.scale.y = Math.max(0.001, g);
    });

    // Animasi Partikel Hujan
    if (state.rainActive && state.visualTheme !== 'ink') {
      rainPoints.visible = true;
      const arr = rainPoints.geometry.attributes.position.array;
      for (let i = 0; i < rainCount; i++) {
        arr[i * 3] -= dt * 0.55;
        arr[i * 3 + 1] -= dt * 4.1;
        if (arr[i * 3 + 1] < 0) {
          arr[i * 3] = (Math.random() - 0.5) * 5.6;
          arr[i * 3 + 1] = 4.4;
        }
      }
      rainPoints.geometry.attributes.position.needsUpdate = true;
    } else {
      rainPoints.visible = false;
    }

    // Explode Lapisan
    const targetExplode = state.manualExplode !== null ? state.manualExplode : (seg.explodeAuto || 0);
    state.currentExplode += (targetExplode - state.currentExplode) * lerpK;

    if (state.manualExplode === null) {
      const pct = Math.round(state.currentExplode * 100);
      explodeSlider.value = String(pct);
      explodeVal.textContent = `${pct}%`;
    }

    const stepY = scen.explodeStepY || [0, 0.72, 1.48, 2.25];
    layers.forEach((grp, idx) => {
      grp.position.y = state.currentExplode * (stepY[idx] || 0);
    });

    // Sliding Cutaway
    const targetCutaway = seg.cutaway ? 1.0 : 0.0;
    state.cutawayProgress += (targetCutaway - state.cutawayProgress) * lerpK;

    for (const hook of frameHooks) {
      hook(elapsedSec);
    }

    updateMultiPins();
    renderer.render(scene, camera);
    requestAnimationFrame(animate);
  }

  switchScenario('warung');
  requestAnimationFrame(animate);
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

## 02jadikancerita-3d/scripts/validate_parity.py

```
#!/usr/bin/env python3
"""Validator paritas eksak (SHA-256, byte/baris/karakter, diff, DOM & marker)."""
import argparse, difflib, hashlib, re, sys, tempfile
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

class IdCollector(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids = set()
    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k == "id" and v: self.ids.add(v)

def label_path(p: Path) -> str:
    try: return p.resolve().relative_to(ROOT).as_posix()
    except ValueError: return p.name

def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def norm_text(raw: bytes) -> str:
    return raw.decode("utf-8-sig", errors="replace").replace("\r\n", "\n").replace("\r", "\n")

def collect_ids(text: str) -> set:
    parser = IdCollector(); parser.feed(text); return parser.ids
MARKERS = [
    "PRESET_V21", "PASAR_HUJAN_PRESET", "buildWarungScenario", "buildRumahScenario",
    "addInkOvershootBox", "updateMultiPins", "speakIndonesian", "CanvasTexture",
    "MeshPhysicalMaterial", "EdgesGeometry", "LIGHT_PHASES", "disposeTree",
    "resolvePinCollisions", "speechSynthesis",
]
def run_check():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", default=str(ROOT / "reference/Unified_AAPE_v2.1.html"))
    ap.add_argument("--proto", default=str(ROOT / "index.html"))
    ap.add_argument("--out", default=str(ROOT / "PARITY_REPORT.md"))
    ap.add_argument("--diff-out", default="")
    args = ap.parse_args()
    p_ref, p_proto = Path(args.ref).expanduser(), Path(args.proto).expanduser()
    for p in (p_ref, p_proto):
        if not p.is_file() or p.stat().st_size == 0: sys.exit(f"[ERR] File hilang/kosong: {p}")
    raw_a, raw_b = p_ref.read_bytes(), p_proto.read_bytes()
    txt_a, txt_b = norm_text(raw_a), norm_text(raw_b)
    lines_a, lines_b = txt_a.splitlines(), txt_b.splitlines()
    line_ratio = difflib.SequenceMatcher(None, lines_a, lines_b, autojunk=False).ratio() * 100.0
    aj = max(len(txt_a), len(txt_b)) > 40000
    sm_char = difflib.SequenceMatcher(None, txt_a, txt_b, autojunk=aj)
    if max(len(txt_a), len(txt_b)) <= 120000:
        char_ratio, char_lbl = sm_char.ratio() * 100.0, f"SequenceMatcher, autojunk={aj}"
    else:
        char_ratio, char_lbl = sm_char.quick_ratio() * 100.0, "quick_ratio (>120KB)"
    ca, cb = Counter(re.findall(r"\w+|[^\w\s]", txt_a)), Counter(re.findall(r"\w+|[^\w\s]", txt_b))
    union_n = sum((ca | cb).values())
    tok_ratio = (sum((ca & cb).values()) / union_n * 100.0) if union_n else 100.0
    udiff = list(difflib.unified_diff(lines_a, lines_b, fromfile=label_path(p_ref), tofile=label_path(p_proto), lineterm=""))
    added = sum(1 for ln in udiff if ln.startswith("+") and not ln.startswith("+++"))
    removed = sum(1 for ln in udiff if ln.startswith("-") and not ln.startswith("---"))
    diff_path = Path(args.diff_out).expanduser() if args.diff_out else Path(tempfile.gettempdir()) / "jc3d_parity.diff"
    diff_path.parent.mkdir(parents=True, exist_ok=True)
    diff_path.write_text("\n".join(udiff) + "\n", encoding="utf-8")
    ids_a, ids_b = collect_ids(txt_a), collect_ids(txt_b)
    same_raw, same_norm = raw_a == raw_b, txt_a == txt_b
    idx, mb = ROOT / "index.html", ROOT / "master-base/index.html"
    mb_stat = "tidak ditemukan"
    if idx.is_file() and mb.is_file():
        mb_stat = "IDENTIK" if sha256_bytes(idx.read_bytes()) == sha256_bytes(mb.read_bytes()) else "BERBEDA"
    ha, hb = sha256_bytes(raw_a), sha256_bytes(raw_b)
    only_a, only_b = sorted(ids_a - ids_b), sorted(ids_b - ids_a)
    only_a_s = ", ".join("`" + x + "`" for x in only_a) or "-"
    only_b_s = ", ".join("`" + x + "`" for x in only_b) or "-"
    out = [
        "# PARITY REPORT — 02jadikancerita-3d", "",
        f"- **Referensi:** `{label_path(p_ref)}` ({len(raw_a)} B | {len(lines_a)} baris | {len(txt_a)} kar)",
        f"- **SHA-256 Referensi:** `{ha}`",
        f"- **Prototipe:** `{label_path(p_proto)}` ({len(raw_b)} B | {len(lines_b)} baris | {len(txt_b)} kar)",
        f"- **SHA-256 Prototipe:** `{hb}`",
        f"- **Exact match (raw):** `{'YA (100%)' if same_raw else 'TIDAK'}` | **LF-norm:** `{'YA' if same_norm else 'TIDAK'}`",
        f"- **Sinkron `index.html` vs `master-base/index.html`:** `{mb_stat}`",
        f"- **Kemiripan baris (`SequenceMatcher`, autojunk=False):** **{line_ratio:.2f}%**",
        f"- **Kemiripan karakter ({char_lbl}):** **{char_ratio:.2f}%**",
        f"- **Kemiripan token kode (multiset Jaccard):** **{tok_ratio:.2f}%**",
        f"- **Unified diff baris:** `+{added}` / `-{removed}` (file: `{diff_path}`)",
        f"- **DOM ID:** bersama `{len(ids_a & ids_b)}` | hanya ref `{len(only_a)}` | hanya proto `{len(only_b)}`",
        f"- **Hanya di ref:** {only_a_s}",
        f"- **Hanya di proto:** {only_b_s}", "",
        "## Marker Kunci (Kata Utuh)", "| Marker | Ref | Proto |", "| :--- | :---: | :---: |",
    ]
    for mk in MARKERS:
        pat = r"\b" + re.escape(mk) + r"\b"
        out.append(f"| `{mk}` | {len(re.findall(pat, txt_a))} | {len(re.findall(pat, txt_b))} |")
    Path(args.out).write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"[PARITY] raw={same_raw} line={line_ratio:.2f}% char={char_ratio:.2f}% tok={tok_ratio:.2f}% (+{added}/-{removed})")
if __name__ == "__main__":
    run_check()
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
