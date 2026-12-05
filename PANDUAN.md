# PANDUAN Proyek Upgrade 13 Kitab (`udox14/kitab-upgrade`)

Standar mutu proyek ini mengacu langsung pada **standar emas `udox14/milal` (*al-Milal wan-Nihal*)**, disesuaikan dengan disiplin ilmu masing-masing dari 13 kitab (20 file HTML di `awal/`).

## 1. Prinsip Utama (Non-Negotiable)

1. **Dikerjakan satu kitab satu kitab hingga tuntas** (`cek_mutu.py <slug> --semua --lengkap` → `TOTAL ISSUES: 0` dan `build.py <slug>` tanpa GALAT).
2. **Dilarang menurunkan kualitas pembahasan — wajib meningkatkannya.** Seluruh isi bermutu dari `awal/` (contoh, syawahid, kaidah, catatan, perbandingan) dipertahankan, dibersihkan bahasanya, lalu ditingkatkan kedalaman, struktur, dan kejelasannya. `cek_mutu.py` mengunci ini lewat cek `EX BELOW ORIG`.
3. **Pertahankan dan perkuat ciri khas setiap kitab (jangan pernah dihilangkan!).** Hal-hal khas yang sudah menjadi keunggulan kitab di `awal/` wajib dijaga utuh, diperkaya, dan diintegrasikan dengan rapi — misalnya: *metode pengajaran, prasyarat, dan latihan bertahap* di *Al-Ajurrumiyah*; *bait nazham, susunan prosa, dan syarah kalimat-per-kalimat al-Bajuri* di *Syarah Jauharah Tauhid*; *susunan kalimat dan syawahid syair* di *Syarah Ibnu Aqil*; *perbandingan Hanafiyah–Syafi'iyah* di *Ilmu Ushul Fikih*; *tashrif & mode hafalan* di *Tashrif al-Izzi*; *bagan sanad* di *Taisir Mushthalah al-Hadits*.
4. **Teks Arab–Terjemah selang-seling 1-ke-1 (`.pairs > .pair`)**:
   - **Tidak boleh** teks Arab semua lalu terjemah semua.
   - Setiap paragraf `<p>` pada `mt` berpasangan persis 1-ke-1 dengan `<p>` pada `tr`.
   - Setiap potongan paragraf Arab **≤ 450 huruf Arab** (dipecah di batas kalimat/gagasan alami) agar mata tidak lelah.
   - Harakat matan memakai **Opsi B** (hadits, atsar, ayat, syair, istilah kunci, dan kata rawan salah baca diberi harakat lengkap; prosa biasa boleh sebagian/lengkap sesuai tradisi kitabnya).
   - Untuk kitab nazham/syair (*Jauhar al-Maknun*, *Sullam al-Munawroq*, bait *Alfiyah* di *Syarah Ibnu Aqil*), setiap bait atau pasangan 1–2 bait langsung diikuti terjemahnya.
   - Matan tidak boleh dikurangi kata-katanya.
4. **Halaman raksasa dipecah di batas alami**: kitab yang halamannya terlalu panjang (*Ilmu Ushul Fikih*, *Risalah al-Mu'awanah*, *Ta'lim al-Muta'allim*) dipecah per sub-bahasan alami tanpa membuang satu huruf pun matannya.
5. **Tema warna khas tiap kitab dipertahankan**: palet `--accent`, `--accent-soft`, `--gold`, `--gold-soft`, `--q` (terang dan gelap) dari file `awal/` dibawa ke `kitab/<slug>/meta.json` dan disuntikkan otomatis oleh `shared/build.py`.

## 2. Struktur Folder

```
kitab-upgrade/
├── awal/                  # 20 file HTML asli (ARSIP, JANGAN DIUBAH)
├── shared/
│   ├── template.html      # Pembaca universal berstandar milal (kitabuna-adapter="taqrib")
│   ├── style.css          # CSS berstandar milal + multi-tema + nazham/syahid/susunan
│   ├── quran.json         # Mushaf rasm Utsmani + terjemah Kemenag (untuk verifikasi ayat)
│   ├── alat.py            # Pustaka bersama
│   ├── cari_ayat.py       # Cari & salin ayat rasm Utsmani
│   ├── cek_mutu.py        # Gerbang mutu universal (TOTAL ISSUES: 0)
│   └── build.py           # Pembangun HTML -> dist/<Nama File>.html
├── kitab/<slug>/
│   ├── meta.json          # Identitas kitab, tema warna, label disiplin, konfigurasi jilid
│   ├── data.json          # Kerangka bab & bahasan (diekstrak dari awal/ + pemecahan alami)
│   ├── buku.json          # Pengantar kitab + peta seluruh kitab (SVG kreatif)
│   ├── tokoh.json         # Daftar tokoh untuk popup <b class="tkh" data-t="...">
│   └── bab/NN/
│       ├── bab.json       # Pembuka bab (intro + .peta, kartu, SVG pohon/peta bab, kesimpulan)
│       └── NN-UUU.json    # Satu bahasan lengkap
├── dist/                  # Output HTML final siap pakai (< 10 MB per file)
├── PANDUAN.md
├── AGENTS.md
└── PROGRES.md
```

## 3. Komponen Setiap Bahasan (`NN-UUU.json`)

Setiap bahasan wajib memuat komponen lengkap (tanpa tier):

| Isian | Fungsi | Standar |
|---|---|---|
| `title` | Judul bahasan | 2–11 kata, jelas & tematik |
| `jn` | Jenis bahasan | `akidah` / `hukum` / `kaidah` / `dalil` / `nazham` / `kisah` / `adab` / `bayan` |
| `mt` | Matan Arab | Utuh, harakat Opsi B/lengkap, setiap `<p>` ≤ 450 huruf Arab |
| `tr` | Terjemah | Utuh (≥ 90% L), natural, `<p>` 1-ke-1 dengan `mt` |
| `rk` | Ringkasan Inti | `<ol class="rk">` 3–6 butir benang merah |
| `tk` | Takhrij Riwayat | Daftar `[{"r","s","d"}]` bila matan memuat hadits/atsar; **jangan mengarang derajat** (`tq` jika hanya menyebut sumber) |
| `mf` + `mfn` | Kosakata | Tabel 3 kolom (`Lafaz` + `.sr` tashrif ≥ 80% baris \| `Arti` \| `Keterangan` ≥ 40 hrf, rata-rata ≥ 75 hrf), tanpa `<thead>`/`<tbody>` |
| `ex` | Penjelasan | `<h4>1. …</h4>` bernomor (membedah isi, **bukan parafrase matan**), + **≥ 1 SVG kreatif** (`figure.viz`) |
| `pp` | Peta Disiplin | `<div class="tbl pp"><table>…</table></div>` (≥ 3 kolom, ≥ 3 baris), isi padat sesuai disiplin |
| `ah` | Pendalaman Disiplin | Disuaikan disiplin ilmu (lihat §4) |
| `kr` | Catatan Tahqiq | ≥ 400 huruf: rujukan, pengecualian, pelurusan riwayat/sejarah/istilah, perbedaan pendapat ulama |
| `is` | Pelajaran & Pengajaran | ≥ 500 huruf: faedah (`.cards`, `.faidah`, `.kisah`) + analogi pengajaran (`.kasus`). Miskonsepsi **tidak** ditaruh di sini |
| `nt` | Miskonsepsi | `<section class="nb nb-k">` dengan `.kr` (`.k-x` Keliru / `.k-b` Yang benar) |

## 4. Penyesuaian Komponen per Disiplin Ilmu

| Disiplin | Kitab | Label `pp` | Label `ah` (komponen khas) |
|---|---|---|---|
| **Akidah** | *Durusul Aqaid 4*, *Syarah Jauharah Tauhid 1–2* | Peta Posisi & Sifat | Dalil Naqli & Aqli Ahlussunnah (`.hujjah`, `.qiyas`, `<span class="ay">`) |
| **Fikih–Akidah–Tasawuf** | *Sullam at-Taufiq* | Peta Hukum, Rukun & Syarat | Dalil & Rujukan Mazhab Syafi'i (`.hujjah`, `.tarjih`, `<span class="ay">`) |
| **Ushul Fikih** | *Ilmu Ushul Fikih 1–2* | Peta Perbandingan Mazhab | Bedah Definisi & Penerapan Furu' (`.qayd`, `.qiyas`, `.tbl`) |
| **Nahwu & Sharaf** | *Al-Ajurrumiyah*, *Syarah Ibnu Aqil 1–4*, *Tashrif al-Izzi* | Peta Kaidah & Wazan | Bedah I'rab, Tashrif & Syawahid (`.irab`, `.syahid`, `.susunan`) |
| **Balaghah** | *Jauhar al-Maknun* | Peta Uslub & Cabang | Bedah Balaghah & Syawahid (`.susunan`, `.syahid`, `.dalil`) |
| **Mantiq** | *Sullam al-Munawroq* | Peta Klasifikasi & Syarat | Susunan Qiyas & Bedah Definisi (`.qayd`, `.qiyas`, `.susunan`) |
| **Mushthalah Hadits** | *Taisir Mushthalah al-Hadits* | Peta Kedudukan & Istilah | Contoh Sanad, Matan & Takhrij (`.dalil`, `tk`, `.tbl`) |
| **Sirah & Tarikh** | *Khulashah Nuril Yaqin 1–3* | Peta Kronologi & Tokoh | Ibrah & Sikap Ahlussunnah (`.kisah`, `<span class="ay">`, `tk`) |
| **Akhlak & Adab** | *Ta'lim al-Muta'allim*, *Risalah al-Mu'awanah* | Peta Adab & Amal Praktis | Dalil Wahyu & Perkataan Salaf (`.hujjah`, `.kisah`, `<span class="ay">`, `tk`) |

## 5. SVG Kreatif (Standar `milal`)

Bentuk SVG wajib mengikuti **makna** bahasannya — jangan flowchart kotak-panah melulu!
- Wajib `data-bentuk` dari 23 katalog: `pohon`, `sungai`, `timeline`, `peta`, `spektrum`, `timbangan`, `perisai`, `cermin`, `kosmos`, `lingkaran`, `radial`, `venn`, `tangga`, `piramida`, `gunung`, `jembatan`, `siklus`, `gelombang`, `naskah`, `simpul`, `matriks`, `kartu`, `alur`.
- Dalam satu bab: bentuk sama **tidak boleh berturut-turut**; `alur` ≤ 20%; satu bentuk ≤ 35% (bila ≥ 6 visual).
- Hanya kelas resmi `sv-*` (`sv-box`, `sv-acc`, `sv-q`, `sv-gold`, `sv-bad`, `sv-t`, `sv-s`, `sv-n`, `sv-ar`, `sv-cn`, `sv-ln`, `sv-acc-t`, `sv-q-t`, `sv-gold-t`, `sv-bad-t`). Panah: `<polygon fill="var(--ink-3)">`. **Dilarang keras `#hex`.** Tanpa teks keluar bentuk atau saling tumpuk.
- Disarankan setelah satu bab/jilid selesai: `python3 shared/cek_svg_render.py <slug> <outdir>` (render nyata, cek tabrakan harakat & teks tumpah per piksel), lalu tinjau PNG yang ditandai. Beri jarak baris ≥ 30 px antara judul Latin dan baris Arab `sv-ar` 22 px.

## 6. Gaya Bahasa & Ketelitian Ilmiah

- Bahasa Indonesia baku yang **hangat, mengalir, jernih**, seperti guru mengajar di kelas.
- **Dilarang jargon akademis Barat** (*epistemologis, ontologis, eksistensial, pedagogis, retoris, dialektis, hermeneutik, diskursus, paradigma, historical fallacy, anakronisme, konstruksi sosial*, dll.).
- **Dilarang kata internal** (`unit`, `halaman`, kode `01-001`) di teks pembaca — pakai *"bahasan"*, *"uraian"*, *"bagian"*, atau nama babnya.
- Ayat Al-Qur'an di syarah selalu diambil dari `python3 shared/cari_ayat.py s:a` dengan format `<span class="ay" data-r="s:a">﴿…﴾</span>`; ayat ≥ 5 kata Arab wajib di baris tersendiri `<p class="ayb">…</p>`.
- Ejaan baku: **Al-Qur'an**, **taubat**, ﷺ untuk Nabi, *radhiyallahu 'anhu/'anha* untuk sahabat, *rahimahullah* untuk ulama.
- Tokoh ulama/sahabat/periwayat/tokoh bahasa ditandai `<b class="tkh" data-t="Kunci">` pada penyebutan pertama di setiap bahasan dan didaftarkan di `kitab/<slug>/tokoh.json`.
