# Aturan Wajib Proyek Upgrade Kitab (`udox14/kitab-upgrade`)

Baca `PANDUAN.md` dan `PROGRES.md` di awal sesi. Jangan pernah mengubah file di folder `awal/`.

## 1. Gerbang Mutu (Non-Negotiable)
- Setiap bahasan yang ditulis/diubah **wajib lulus** `python3 shared/cek_mutu.py <slug> <id/rentang>` dengan **`TOTAL ISSUES: 0`** sebelum `python3 shared/build.py <slug>`.
- Sebelum satu bab dinyatakan selesai: `python3 shared/cek_mutu.py <slug> <kn> --lengkap` → `TOTAL ISSUES: 0`.
- Sebelum satu kitab dinyatakan selesai: `python3 shared/cek_mutu.py <slug> --semua --lengkap` → `TOTAL ISSUES: 0` dan `python3 shared/build.py <slug>` tanpa GALAT (setiap file `dist/*.html` < 10 MB).

## 2. Anti-Turun-Mutu, Ciri Khas Kitab & Pemotongan Teks
- **Dilarang menurunkan kualitas pembahasan** dari `awal/`: pertahankan seluruh faedah, contoh, kutipan, dan rincian bermutu, lalu tingkatkan kedalaman dan strukturnya (`EX BELOW ORIG` di `cek_mutu.py`).
- **Pertahankan dan perkuat ciri khas tiap kitab**: keunggulan khas di file `awal/` (seperti metode pengajaran & prasyarat di *Al-Ajurrumiyah*, susunan kalimat & bait di *Syarah Jauharah Tauhid* / *Syarah Ibnu Aqil*, perbandingan mazhab di *Ilmu Ushul Fikih*, dll.) **tidak boleh dihilangkan**, justru diperkaya.
- Matan (`mt`) dan terjemah (`tr`) **wajib 1-ke-1 selang-seling** (`<p>` berpasangan), setiap paragraf Arab ≤ 450 huruf Arab. Tidak boleh tembok Arab penuh diikuti tembok terjemah penuh.
- Matan tidak boleh dikurangi kata-katanya.

## 3. Ayat, Riwayat, dan Tokoh
- Ayat Al-Qur'an di syarah wajib disalin dari `python3 shared/cari_ayat.py s:a` sebagai `<span class="ay" data-r="s:a">﴿…﴾</span>`. Ayat ≥ 5 kata Arab wajib `<p class="ayb">…</p>`.
- Takhrij riwayat (`tk`): **jangan mengarang derajat**. Jika belum diverifikasi derajatnya, pakai `tq` dan beri penjelasan jujur di `kr`.
- Tokoh: `<b class="tkh" data-t="Kunci">` wajib terdaftar di `kitab/<slug>/tokoh.json` (`ar`, `w`, `ket` ≥ 60 huruf).

## 4. Visual SVG Kreatif
- Setiap bahasan wajib ≥ 1 `<figure class="viz">` berisi `<svg data-bentuk="…">` dari KATALOG 23 bentuk.
- Bentuk mengikuti makna; jangan flowchart kotak-panah melulu (`alur` ≤ 20% per bab, bentuk sama tidak boleh berturut-turut, satu bentuk ≤ 35%).
- Hanya kelas resmi `sv-*`, **tanpa `#hex`**, tanpa teks keluar bentuk atau saling tumpuk.

## 5. Gaya Bahasa & Format
- Hangat, mengalir, baku, **tanpa jargon akademis Barat**, **tanpa kata "unit", "halaman", atau kode internal** di teks pembaca.
- Kosakata `mf`: persis `<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>…` tanpa `<thead>`/`<tbody>`; `mfn` = jumlah baris data.
- Ejaan baku: **Al-Qur'an**, **taubat**. Larangan `<a href="#…">`.
- Perbarui `PROGRES.md`, commit, dan push di akhir tiap tahap/bab.
