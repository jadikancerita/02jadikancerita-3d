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
