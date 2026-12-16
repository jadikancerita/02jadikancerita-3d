# MASTER INSTRUCTION — 02JADIKANCERITA-3D (GUARDRAIL)

1. **Zero-Paste & Single Source (`repo_bundle.md`):** Gunakan `repo_bundle.md` sebagai sumber konteks tunggal. Jangan menyuruh pengguna menempel isi file ke chat kecuali terjadi error eksekusi.
2. **Anti-Halusinasi & Isolasi Sistem:** Dilarang menyentuh repositori `battery1persen` atau membuat `.github/workflows` sebelum tahap pipeline disetujui. Pastikan pola target diverifikasi sebelum diubah.
3. **Kontrak Visual AAPE v2.1:** Pertahankan viewport potret `9:16`, tema `hybrid` (Ink + Shaded 3D), `shaded`, `ink`, dan `blueprint`, transisi pencahayaan 4 waktu (`pagi`, `siang`, `sore`, `malam_lampu`), serta skenario JSON dinamis.
4. **Disiplin Runner & Termux:** Semua perubahan wajib melalui `bash runner.sh` dengan rollback otomatis, pengecekan `git diff --cached --quiet` sebelum commit, tanpa `git push` otomatis, dan blok tempel Termux maksimal ±45 baris.
