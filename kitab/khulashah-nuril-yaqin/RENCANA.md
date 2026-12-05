# RENCANA Upgrade *Khulashah Nuril Yaqin* (Jilid 1–3)

Slug: `khulashah-nuril-yaqin` · Disiplin: **Sirah & Tarikh** · Tema aksen `#2B6141` (terang) / `#82C99D` (gelap), diambil dari `awal/`.

## 0. Hasil Bedah File `awal/`

| | Jilid 1 | Jilid 2 | Jilid 3 |
|---|---|---|---|
| Cakupan | Muqaddimah + Periode Pertama (lahir–menjelang kerasulan) + Periode Kedua (wahyu–tiba di Madinah) | Tahun 1–11 H per tahun + Keluarga, Akhlak, Mukjizat | Khulafaur Rasyidin: Abu Bakar, Umar, Utsman, Ali, al-Hasan |
| Dars | Muqaddimah + 48 dars | 51 dars + halaman Mukjizat | Muqaddimah + 40 dars |
| Halaman ringkasan matan "للحفظ" | 2 (per periode) | 11 (per tahun) | 4 (per khalifah) |
| Halaman pembuka kelompok | `dawr1`, `dawr2` | `th1`…`th11`, `penutup` | – (ada `pengantar` 9,5 rb huruf) |
| Teks total | ±828 rb huruf | ±995 rb huruf | ±949 rb huruf |
| Format syarah | per butir (`kitab-point`): matan butir → kosakata → sub-judul syarah, hadits, ayat, kotak Guru/Wawasan, catatan kaki | sama dengan Jilid 1 | format lain: matan utuh → **Catatan Kaki Kitab (Arab+terjemah)** → Penjelasan (sub-judul) → Pesan Moral → Penerapan Masa Kini → Anti-Fallacy → Aswaja → أسئلة + kunci jawaban |

**Perbedaan utama dengan *al-Milal* / kitab yang sudah selesai:**
1. **Matan tiap dars pendek** (±300–3.900 huruf Arab), tersusun **butir bernomor ١، ٢، ٣**, sedangkan **syarahnya sangat tebal** (10–48 rb huruf per dars). Jadi ukurannya terbalik dari Ibnu Aqil: matan kecil, syarah besar.
2. Matan juga memuat **أسئلة** (soal) di setiap dars, **الخلاصة** di setiap dars Jilid 1, dan **halaman خلاصة للحفظ** (ringkasan untuk dihafal) per periode/tahun/khalifah. Semua ini **matan** → wajib utuh.
3. Jilid 3 punya **catatan kaki penulis (حاشية) berbahasa Arab** → ini juga matan.
4. Komponen khas yang sudah ada di `awal/` (wajib dipertahankan & diperkuat): Pengantar Pelajaran, syarah per butir, kosakata per butir, **Sudut Pandang Ahlussunnah**, **Waspada "Historian's Fallacy"** (±360 kotak), **Pesan Moral & Penerapan**, **Catatan untuk Guru**, Wawasan Tambahan, catatan kaki tokoh, tabel garis waktu, soal latihan + kunci.

## 1. Satuan Bahasan: **1 dars = 1 bahasan**

Alasan: matan per dars pendek dan utuh satu tema; memecah per butir akan menghasilkan ±500 bahasan bermatan 1–2 kalimat dengan `pp`/`ah`/`nt` yang berulang-ulang (rawan `BOILERPLATE`). Struktur per butir **tidak hilang**: dipindah ke `ex` sebagai `<h4>n.` per butir.

Halaman ringkasan "للحفظ" dan Muqaddimah juga menjadi bahasan (karena berisi matan). Halaman pembuka kelompok (`dawr*`, `th*`, `penutup`) diserap ke `bab.json`; sampul & `pengantar` Jilid 3 ke `buku.json`.

**Total: 27 bab (0–26) · 159 bahasan** (J1: 51 · J2: 63 · J3: 45).

## 2. Peta Bab

`Bagian` = pembagian asli kitab (الدور / السنة / الخلافة). `Bab` = pengelompokan tematik agar tiap bab 3–13 bahasan (Periode Kedua yang 37 dars dipecah).

### Jilid 1 (Bab 0–8, 51 bahasan)
| Bab | Bagian | Isi (id awal) | Bahasan |
|---|---|---|---:|
| 0 | Muqaddimah | `j1-muqaddimah` | 1 |
| 1 | Periode Pertama | Sayyidina Muhammad ﷺ, nasab, kelahiran–wafat kakek (`d01`–`d05`) | 5 |
| 2 | Periode Pertama | Menggembala, Syam I–II, Khadijah, Hajar Aswad, menjelang kerasulan (`d06`–`d11`) + **Khulashah Periode Pertama** | 7 |
| 3 | Periode Kedua | Permulaan wahyu, Arab pra-Islam, dakwah sembunyi & terang, kerabat (`d12`–`d17`) | 6 |
| 4 | Periode Kedua | Permusuhan, delegasi ke Abu Thalib, gangguan & penyiksaan, tuntutan Quraisy (`d18`–`d23`) | 6 |
| 5 | Periode Kedua | Habasyah I, Hamzah & Umar, boikot, Habasyah II, Najasyi, keluar boikot, Najran (`d24`–`d30`) | 7 |
| 6 | Periode Kedua | Tahun duka, Thaif, Isra' Mi'raj, dakwah ke kabilah (`d31`–`d36`) | 6 |
| 7 | Periode Kedua | Anshar, 'Aqabah I–II, hijrah sahabat, makar Quraisy, hijrah Nabi, gua (`d37`–`d44`) | 8 |
| 8 | Periode Kedua | Quba', Jumat pertama, masuk Madinah, keluarga Nabi & demam Madinah (`d45`–`d48`) + **Khulashah Periode Kedua** | 5 |

### Jilid 2 (Bab 9–20, 63 bahasan) — satu bab per tahun hijriah
| Bab | Isi | Bahasan |
|---|---|---:|
| 9 | Tahun 1 H (`d01`–`d03` + khulashah) | 4 |
| 10 | Tahun 2 H — Badar, syariat baru (`d04`–`d07` + kh) | 5 |
| 11 | Tahun 3 H — Uhud (`d08`–`d12` + kh) | 6 |
| 12 | Tahun 4 H (`d13`–`d14` + kh) | 3 |
| 13 | Tahun 5 H — Ifki, Khandaq, Quraizhah, Zainab, adopsi, hijab (`d15`–`d21` + kh) | 8 |
| 14 | Tahun 6 H — Hudaibiyah (`d22`–`d24` + kh) | 4 |
| 15 | Tahun 7 H — Khaibar, Fadak, Umrah Qadha' (`d25`–`d28` + kh) | 5 |
| 16 | Tahun 8 H — Fathu Makkah, Hunain, Thaif (`d29`–`d36` + kh) | 9 |
| 17 | Tahun 9 H — Tabuk (`d37`–`d39` + kh) | 4 |
| 18 | Tahun 10 H — Haji Wada' (`d40`–`d42` + kh) | 4 |
| 19 | Tahun 11 H — Usamah, sakit, wafat, pemakaman (`d43`–`d46` + kh) | 5 |
| 20 | Keluarga, Sifat, Akhlak & Mukjizat (`d47`–`d51` + `mujizat`) | 6 |

### Jilid 3 (Bab 21–26, 45 bahasan) — satu bab per khalifah
| Bab | Isi | Bahasan |
|---|---|---:|
| 21 | Muqaddimah Jilid 3 + Para Khalifah yang Lurus (`muqaddimah`, `dars-01`) | 2 |
| 22 | Abu Bakar (`dars-02`–`dars-12` + ringkasan) | 12 |
| 23 | Umar I — penaklukan Syam, Baitulmaqdis, Mesir, Irak, Persia (`dars-13`–`dars-22`) | 10 |
| 24 | Umar II — perangai, awwaliyat, wafat, syura (`dars-23`–`dars-26` + ringkasan) | 5 |
| 25 | Utsman (`dars-27`–`dars-30` + ringkasan) | 5 |
| 26 | Ali & al-Hasan (`dars-31`–`dars-39`, ringkasan Ali, `dars-40`) | 11 |

## 3. Format Baku Per Bahasan (urutan tampil)

| # | Komponen | Isi untuk *Khulashah* | Sumber dari `awal/` |
|---|---|---|---|
| 1 | `mt` + `tr` **Matan & Terjemah** | Butir ١-٢-٣ selang-seling 1-ke-1, ≤ 450 huruf Arab/paragraf; disusul `<p class="sh">` **أسئلة**, (J1) **الخلاصة**, (J3) **حاشية المؤلف** — semuanya pasangan 1-ke-1 | "Teks dan Terjemah", "Pertanyaan dan Ringkasan", "Catatan Kaki Kitab" |
| 2 | `mf` **Kosakata Penting** | Gabungan kosakata semua butir → 3 kolom `Lafaz` (+ `.sr` bentuk/tashrif) \| `Arti` \| `Keterangan` | tabel "Kata–Makna–Catatan bahasa" per butir (J3: dibuat baru) |
| 3 | `rk` **Ringkasan Inti** | 3–6 butir benang merah | baru |
| 4 | `tk` **Takhrij Riwayat** | Hadits/atsar yang dikutip di syarah. Derajat hanya bila jelas (mis. ada di *ash-Shahihain*); selain itu `tq` + penjelasan jujur di `kr` | `figure.kitab-hadith` |
| 5 | `ex` **Penjelasan** | Paragraf pembuka (= *Pengantar Pelajaran*) lalu **`<h4>n.` satu per butir matan**, berisi sub-judul syarah awal, ayat (`cari_ayat.py`), hadits, kotak *Wawasan* (`.faidah`); **≥ 1–2 SVG** | "Pengantar Pelajaran" + "Teks dan Penjelasan" / "Penjelasan" |
| 6 | `pp` **Peta Kronologi & Tokoh** | Tabel ≥ 3 kolom: Waktu (H/M, usia Nabi) \| Tempat \| Tokoh \| Peristiwa & maknanya | baru (dari tabel garis waktu awal) |
| 7 | `ah` **Ibrah & Sikap Ahlussunnah** | Sudut pandang Aswaja + dalil (`.hujjah`, `<span class="ay">`, `.kisah`, `.tarjih` bila ada khilaf) | "Sudut Pandang Ahlusunnah wal Jama'ah" |
| 8 | `is` **Pesan Moral, Penerapan & Catatan Guru** | `.cards` faedah, *Penerapan Masa Kini*, **Catatan untuk Guru** (`.kasus`), **latihan interaktif `details.qa`** = jawaban soal أسئلة | "Pesan Moral dan Penerapan", "Penerapan Masa Kini", kotak "Untuk Guru", kunci jawaban |
| 9 | `nt` **Waspada Salah Menilai Sejarah** | `.nb-k` + `.kr` (`.k-x` anggapan keliru / `.k-b` yang benar) — seluruh kotak "Historian's Fallacy" dipertahankan, labelnya di-Indonesia-kan (frasa Inggris itu kena cek `JARGON`) | "Waspada Historian's Fallacy" / "Catatan Anti-Historical Fallacy" |
| 10 | `kr` **Catatan Tahqiq & Rujukan** (paling bawah) | Perbedaan riwayat (tanggal, jumlah pasukan, dsb.), rujukan (Ibnu Hisyam, Ibnu Sa'd, ath-Thabari, Ibnu Katsir, dll.), catatan kaki non-tokoh | catatan kaki awal + baru |

Catatan kaki awal yang berisi **biografi tokoh** dipindah menjadi entri `tokoh.json` (popup `<b class="tkh">`), jadi tidak hilang dan bisa dipakai lintas bahasan. Perkiraan 350–500 tokoh.

**Bahasan Khulashah "للحفظ"** (17 buah): `jn: bayan`, ciri khas **mode hafalan**: SVG `timeline` wajib, `is` berisi kiat menghafal + uji diri `details.qa`.

> **ATURAN KHUSUS (keputusan Udox, 5 Des 2026): bahasan Khulashah TIDAK BOLEH mengulang uraian yang sudah ada di dars-dars sebelumnya.** Isinya hanya hal yang belum dibahas di dars: (1) menyambungkan seluruh peristiwa periode/tahun/khalifah menjadi satu garis waktu & sebab-akibat; (2) angka, usia, tahun, dan urutan untuk dihafal; (3) perbandingan redaksi khulashah dengan dars (apa yang diringkas, diringkas bagaimana); (4) kiat & jembatan keledai menghafal; (5) uji diri. Untuk rincian peristiwa cukup rujuk nama dars-nya ("lihat bahasan *Perang Badar Kubra*"), tanpa menulis ulang syarahnya.

**Jenis (`jn`)**: default `kisah`; `hukum` untuk dars syariat (mis. Syariat-syariat Baru, Penghapusan Adopsi, Ayat Hijab & Haji, Hukum Persusuan bila dominan); `akidah` untuk Mukjizat & Isra' Mi'raj; `adab` untuk Akhlak Beliau; `bayan` untuk Muqaddimah & Khulashah.

**SVG khas sirah** (variasi wajib, `alur` ≤ 20%): `timeline` (kronologi), `peta` (rute hijrah/perang/penaklukan), `pohon` (nasab, keluarga), `timbangan` (kekuatan pasukan), `gunung` (puncak peristiwa), `sungai` (alur periode), `jembatan` (perjanjian), `perisai` (perlindungan Abu Thalib), `kartu` (profil tokoh), `radial` (sahabat di sekitar Nabi), `matriks` (perbandingan khalifah).

## 4. `bab.json` & `buku.json`

- `bab.json`: `intro` (dari halaman `dawr*`/`th*`/`penutup` + diperluas), `kartu` **Identitas Bab** (rentang tahun H/M, usia Nabi/khalifah, tempat utama), `pohon` (SVG `timeline`/`peta`/`sungai`), `banding` = **Perbandingan Riwayat Sejarawan**, `ks` kesimpulan.
- `buku.json`: pengantar kitab (gabungan sampul J1–J2 + `pengantar` J3), profil penulis (Umar 'Abdul Jabbar), cara belajar, dan **SVG `timeline` seluruh kitab** (± 53 SH → 40 H).

## 5. `meta.json`

`disiplin: sirah`, `defaultJn: kisah`, `krBottom: true`, `mfBeforeRk: true`, `maxArChunk: 450`; label: `pp` "Peta Kronologi dan Tokoh", `ah` "Ibrah dan Sikap Ahlussunnah", `is` "Pesan Moral, Penerapan, dan Catatan Guru", `nt` "Waspada Salah Menilai Sejarah", `kr` "Catatan Tahqiq dan Rujukan", `babKartu` "Identitas Bab", `babPohon` "Garis Waktu Bab", `babBanding` "Perbandingan Riwayat"; `jilid` = 3 entri (Bab 0–8, 9–20, 21–26) dengan nama file sama dengan `awal/`.

## 6. Tahapan

1. **Tahap 1 — Kerangka**: skrip ekstraksi → `meta.json`, `data.json` (159 bahasan; `mt` utuh berharakat dari `awal/`, `orig_ex_len` dikunci dari teks syarah awal, `hd` = jumlah hadits), `buku.json`, `tokoh.json` (dari catatan kaki tokoh). Gerbang: `cek_mutu.py khulashah-nuril-yaqin buku` → 0.
2. **Tahap 2 — Sampel Bab 0–1** (6 bahasan) + build perdana Jilid 1 → ditinjau dulu sebelum lanjut.
3. **Tahap 3 dst.** — per bab berurutan J1 → J2 → J3; tiap bab `--lengkap` 0 issues, commit & push.
4. **Penutup** — `--semua --lengkap` 0 issues, 3 file `dist/` < 10 MB.

Catatan beban: `orig_ex_len` per dars rata-rata 12–25 rb huruf (maks ±45 rb di Dars 3 Jilid 1), jadi setiap bahasan baru kira-kira setebal bahasan Ibnu Aqil.

## 6b. Keputusan yang Sudah Disetujui (5 Des 2026)

1. 1 dars = 1 bahasan. 2. Label "Historian's Fallacy" → "Waspada Salah Menilai Sejarah". 3. Periode Kedua dipecah jadi 6 bab tematik (Bagian tetap pembagian asli). 4. Sampel Bab 0–1 + build perdana ditinjau dulu. 5. Bahasan Khulashah tidak mengulang isi dars (lihat §3).

## 6c. Revisi Setelah Tinjauan Sampel (5 Des 2026) — WAJIB untuk Bab 2 dst.
Masukan pengguna: pembahasan terasa lebih dangkal dan kurang menarik dibanding versi asli. Penyebabnya bukan isi yang hilang, melainkan susunan: matan tercabut dari syarahnya, subjudul diganti lead tebal sehingga menjadi tembok paragraf, hadits terselip di tengah kalimat, dan biografi tokoh tersembunyi di popup. Aturan baru:
1. **Irama kitab asli**: dalam `ex`, setiap butir dibuka kotak `<div class="naskah"><b>Butir n · Judul</b>` berisi matan butir (Arab), terjemahnya, dan catatan bahasa matan; baru sesudahnya syarah butir itu.
2. **Subjudul per topik**: setiap topik syarah memakai `<h4>n. Judul</h4>` bernomor urut sepanjang `ex` (setara h3 di versi asli), bukan paragraf yang diawali teks tebal.
3. **Hadits/atsar dalam kotak**: `<figure class="dalil"><p class="dq">Arab</p><figcaption>"terjemah"</figcaption><cite>sumber</cite></figure>`.
4. **Ayat selalu dengan terjemah**: `<p class="ayb">` lalu `<p class="ayt"><em>"terjemah Kemenag" (QS. Nama [s]: a)</em></p>`; ayat berurutan dikelompokkan dengan satu terjemah.
5. **Mengenal Tokoh**: di akhir butir, kotak `.faidah` berisi biografi singkat tokoh yang pertama kali muncul (sekali saja sekitab), menggantikan catatan kaki biografi versi asli.
6. **Latihan Menjawab Soal Kitab** (`qa-box`) diletakkan di bawah bagian Waspada Salah Menilai Sejarah (akhir `nt`), bukan di `is`.
7. **Kedalaman**: syarah butir tidak boleh hanya menyalin ulang uraian versi asli; tiap butir wajib menambah sesuatu yang bermakna (latar, analisis sebab-akibat, kaitan dengan dars lain, faedah bahasa atau fikih), tanpa memadatkan paragraf asli.

## Alat Bantu

- `sumber.py daftar` / `sumber.py lihat j1-d03` / `sumber.py lihat 3:dars-14` — tampilkan matan+terjemah dan seluruh syarah awal satu dars (bahan menulis bahasan; catatan kaki tokoh awal juga tampil di sini).
- `kerangka.py` — bangun ulang `data.json` (27 bab, 159 bahasan; `mt` utuh, `orig_ex_len`, `hd`, `src` = id halaman awal, `khul` = 1 untuk bahasan Khulashah).

## 7. Aturan Tidak Mengganggu Pekerjaan Lain (Jauhar al-Maknun sedang digarap paralel)

- Hanya menyentuh `kitab/khulashah-nuril-yaqin/**` dan `dist/Khulashah Nuril Yaqin - Jilid *.html`.
- **Tidak mengubah `shared/`** (`style.css`, `template.html`, `build.py`, `cek_mutu.py`). Semua kebutuhan memakai kelas yang sudah ada (`.faidah`, `.kasus`, `.kisah`, `.hujjah`, `.tarjih`, `.qa`, `.nb-k`). Bila nanti benar-benar perlu perubahan `shared/`, dibicarakan dulu.
- `PROGRES.md`: bagian Khulashah disisipkan **sebelum** bagian Jauhar (bukan di akhir file tempat agent Jauhar menambah), dan baris tabel No. 10 baru diubah saat penggabungan akhir, supaya tidak bentrok dengan baris No. 9.
- Semua commit di cabang `claude/khulashah-struktur-pembahasan-njw8v3`.
