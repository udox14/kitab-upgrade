# PROGRES Upgrade 13 Kitab (`udox14/kitab-upgrade`)

## Infrastruktur Bersama
- [x] `shared/style.css` — CSS berstandar `milal` + multi-tema + nazham/syahid/susunan
- [x] `shared/template.html` — Pembaca universal berstandar `milal` (`.pairs` 1-ke-1, mode baca, zoom SVG, popup tokoh, pencarian tanpa harakat, `kitabuna-adapter="taqrib"`)
- [x] `shared/quran.json` & `shared/cari_ayat.py` — Verifikasi ayat rasm Utsmani
- [x] `shared/alat.py`, `shared/cek_mutu.py`, `shared/build.py` — Gerbang mutu (`TOTAL ISSUES: 0` + anti-turun-mutu) & pembangun HTML
- [x] `PANDUAN.md` & `AGENTS.md`

## Daftar 13 Kitab (20 File di `awal/`)

| No | Kitab | Slug | Disiplin | File Awal | Tema Aksen | Status |
|---:|---|---|---|---|---|---|
| 1 | *Ta'lim al-Muta'allim* | `talim-al-mutaallim` | Akhlak & Adab | 1 file (16 hal → 6 bagian, 15 bab, 78 bahasan) | `#244B7A` | **SELESAI 100% (1 jilid utuh, Bab 0–14: 78/78 bahasan + 15 `bab.json`, 154 tokoh, 94 SVG dari 21 ragam bentuk `0/94` bermasalah, `TOTAL ISSUES: 0`, `dist/Ta'lim al-Muta'allim.html`: 2,40 MB)** |
| 2 | *Sullam at-Taufiq* | `sullam-at-taufiq` | Fikih–Akidah–Tasawuf | 1 file (68 hal) + syarah *Is'ad ar-Rafiq* (Juz 1–2) → 11 bab, 77 bahasan | `#24614B` | **SELESAI 100% (1 jilid utuh, Bab 0–10: 77/77 bahasan + 11 `bab.json`, 100 tokoh, 150 dalil verbatim *Is'ad ar-Rafiq*, 223 ayat, 308 takhrij, 231 latihan kasus, 89 SVG dari 20 ragam bentuk `0/89` bermasalah, `TOTAL ISSUES: 0`, `dist/Sullam at-Taufiq.html`: 3,04 MB)** |
| 3 | *Al-Ajurrumiyah* | `al-ajurrumiyah` | Nahwu | 1 file (33 hal → 2 bagian, 7 bab, 35 bahasan) | `#96402B` | **SELESAI 100% (1 jilid utuh, Bab 0–6: 35/35 bahasan + 7 `bab.json` + `buku.json` & Glosarium, 124 pasang matan–terjemah 1-ke-1 [1.735/1.735 kata Arab], 22 tokoh, 208 ayat terverifikasi, 69 `.lintas-box`, 245 soal Tathbiq 4 Tingkat `.qa`, 112 RPP Guru `.rpp-card`, 65 SVG dari 17 ragam bentuk `0/65` bermasalah di Chromium, fitur khusus `pr`/`aj` & 5 Mode Baca *Santri*/*Guru*, `TOTAL ISSUES: 0`, `dist/Al-Ajurrumiyah.html`: 2,43 MB)** |
| 4 | *Durusul Aqaid* Jilid 4 | `durusul-aqaid-4` | Akidah | 1 file (91 hal) | `#2C4B8C` | Menunggu |
| 5 | *Tashrif al-Izzi* | `tashrif-al-izzi` | Sharaf | 1 file (54 hal → 4 bagian, 13 bab, 58 bahasan + 2 Lampiran) | `#7A3E20` | **SELESAI 100% (1 jilid utuh, Bab 1–13: 58/58 bahasan + 13 `bab.json`, 3.633/3.633 kata Arab utuh, 58 Kartu Tashrif Opsi A + 33 tabel tashrif khusus + Kamus 504 Fi'il Mujarrad + Mode Hafalan, 197 ayat, 174 soal `.qa`, 30 tokoh, 72 SVG dari 20 ragam bentuk `0/72` bermasalah di Chromium, `TOTAL ISSUES: 0`, `dist/Tashrif al-Izzi.html`: 2,53 MB)** |
| 6 | *As-Sullam al-Munawraq* | `sullam-al-munawroq` | Mantiq (Nazham + Syarah *Idhah al-Mubham* ad-Damanhuri) | 1 file (60 hal) + OpenITI *Idhah al-Mubham* (40 hal) → 18 bab, 38 bahasan | `#2B5B78` | **SELESAI 100% (Bab 0–17: 38/38 bahasan + 18 `bab.json`, 142/142 bait + 100% *Idhah al-Mubham* [235 pasang 1-ke-1], `buku.json` [Pengantar + Glosarium 55 istilah & 14 sesat pikir], 74 tokoh, 75 ayat, 9 takhrij jujur, 23 `.qayd`, 64 kartu `.qiyas`/`.q-bad`, 145 soal `.qa`, 93 SVG dari 20 ragam bentuk `0/93` bermasalah di Chromium, `TOTAL ISSUES: 0`, `dist/Sullam al-Munawroq.html`: 2,03 MB)** |
| 7 | *Risalah al-Mu'awanah* | `risalah-al-muawanah` | Akhlak & Tasawuf | 1 file (35 fasal / 255 potongan → 8 bagian, 35 bab, 104 bahasan) | `#7D3244` | **SELESAI 100% (1 jilid utuh, Bab 0–34: 104/104 bahasan + 35 `bab.json`, 293 tokoh, 701 pasang matan–terjemah 1-ke-1, 377 ayat, 678 takhrij jujur, 104 `.amal-box`, 110 `.ulama-box`, 312 skenario muhasabah `.qa`, 141 SVG dari 18 ragam bentuk `0/141` bermasalah di Chromium, `TOTAL ISSUES: 0`, `dist/Risalah al-Mu'awanah.html`: 4,81 MB)** |
| 8 | *Taisir Mushthalah al-Hadits* | `taisir-mushthalah` | Mushthalah Hadits | 1 file (89 hal → 13 bab, 103 bahasan) | `#8A3B2E` | **SELESAI 100% (Bab 0–12: 103/103 bahasan + 13 `bab.json`, 418 tokoh, 144 SVG dari 20 ragam bentuk termasuk 43 bagan rantai sanad vertikal `.sv-sn-*`, 26 bagan alur pemeriksaan `.uji`, 105 `.hcard`, 274 popup hamisy `fn`, 424 soal `.qa`, `TOTAL ISSUES: 0`, `dist/Taisir Mushthalah al-Hadits.html`: 3,95 MB)** |
| 9 | *Jauhar al-Maknun* | `jauhar-al-maknun` | Balaghah (Nazham + Syarah ad-Damanhuri) | 1 file (127 hal) + OpenITI *Hilyat al-Lubb al-Mashun* (128 hal) → 22 bab, 120 bahasan | `#8B452A` | **SELESAI 100% (Bab 0–21: 120/120 bahasan + 22 `bab.json`, 131 tokoh, 143 SVG dari 20 ragam bentuk, `TOTAL ISSUES: 0`, `dist/Jauhar al-Maknun.html`: 6,48 MB)** |
| 10 | *Khulashah Nuril Yaqin* Jilid 1–3 | `khulashah-nuril-yaqin` | Sirah & Tarikh | 3 file (176 hal → 3 jilid, 22 bab, 159 bahasan, 191 popup hasyiyah) | `#2B6141` | **SELESAI 100% (3 jilid utuh, Bab 0–21: 159/159 bahasan + 22 `bab.json`, 457 tokoh, 985 pasang matan–terjemah termasuk tajuk `الدَّرْسُ` + judul Arab `<p class="sh">` tiap pelajaran, 191 popup hasyiyah `fn`, 1.419 kosakata `mf`, 451 ayat, 662 takhrij, 548 esai miskonsepsi lebar penuh `.nt-sirah`, 757 soal *As'ilah* `.qa`, 183 SVG dari 20 ragam bentuk `0/183` bermasalah di Chromium, `TOTAL ISSUES: 0`, `dist/Khulashah Nuril Yaqin - Jilid 1/2/3.html`: 2,26 / 2,85 / 2,06 MB)** |
| 11 | *Ilmu Ushul Fikih* (1 Jilid Utuh) | `ilmu-ushul-fikih` | Ushul Fikih | 2 file (33 hal raksasa / 147 poin → 1 jilid utuh, 30 bab, 154 bahasan) | `#8A4E16` | **SELESAI 100% (1 jilid utuh, Bab 0–29: 154/154 bahasan + 30 `bab.json`, 328 tokoh, 562 ayat, 395 takhrij, 458 studi kasus `.qa`, 1.238 kosakata `mf`, 185 SVG dari 17 ragam bentuk `0/185` bermasalah di Chromium, `TOTAL ISSUES: 0`, `dist/Ilmu Ushul Fikih.html`: 6,51 MB)** |
| 12 | *Syarah Jauharah Tauhid* | `syarah-jauharah-tauhid` | Akidah (Syarah) | 2 file awal (236 hal → digabung 1 jilid utuh: 26 bab, 184 bahasan) | `#5B3A8E` | **SELESAI 100% (1 jilid utuh, Bab 0–25: 184/184 bahasan, 471 tokoh, 239 SVG dari 19 ragam bentuk, `TOTAL ISSUES: 0`, `dist/Syarah Jauharah Tauhid.html`: 8,77 MB)** |
| 13 | *Syarah Ibnu Aqil* Jilid 1–4 | `syarah-ibnu-aqil` | Nahwu (Syarah Alfiyah) | 4 file (662 hal → 81 bab, 402 bahasan) | `#1B5E54` | **Sampel SELESAI: kerangka 4 jilid + `buku.json` + `tokoh.json` (25 tokoh) + Bab 0–1 tuntas (8/96 bahasan Jilid 1, 14 SVG, `TOTAL ISSUES: 0`)** |

## Progres *Syarah Jauharah Tauhid* — 1 Jilid Utuh (Bab 0–25, 184/184 bahasan — SELESAI)
- [x] `buku.json` (Pengantar Kitab + SVG `tangga`) & `tokoh.json` (**471 tokoh** lintas seluruh kitab) — `TOTAL ISSUES: 0`
- [x] **Bab 0** (*Pembukaan Kitab: Khutbah, Basmalah, Hamdalah, dan Shalawat*, 5/5 bahasan + `bab.json` + 11 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 1** (*Nabi Pembawa Tauhid*, 7/7 bahasan + `bab.json` + 11 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 2** (*Sebab Penulisan, Nama, dan Doa Nazhim*, 4/4 bahasan + `bab.json` + 8 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 3** (*Kewajiban Mukallaf dan Hukum Akal*, 3/3 bahasan + `bab.json` + 8 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 4** (*Taklid dan Kewajiban Pertama*, 4/4 bahasan + `bab.json` + 9 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 5** (*Jalan Akal Menuju Allah: Dalil Barunya Alam*, 5/5 bahasan + `bab.json` + 10 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 6** (*Iman dan Islam*, 7/7 bahasan + `bab.json` + 8 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 7** (*Sifat Nafsiyyah dan Salbiyyah*, 8/8 bahasan + `bab.json` + 11 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 8** (*Sifat Ma'ani dan Ma'nawiyyah*, 12/12 bahasan + `bab.json` + 14 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 9** (*Ta'alluq Sifat-Sifat Ma'ani*, 7/7 bahasan + `bab.json` + 9 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 10** (*Nama-Nama Allah, Nash Mutasyabihat, dan Kalamullah*, 9/9 bahasan + `bab.json` + 10 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 11** (*Yang Mustahil dan yang Jaiz bagi Allah; Perbuatan Hamba*, 10/10 bahasan + `bab.json` + 11 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 12** (*Tidak Ada yang Wajib atas Allah; Qadha' dan Qadar; Ru'yah*, 10/10 bahasan + `bab.json` + 11 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 13** (*Para Rasul: Pengutusan dan Sifat-Sifatnya*, 8/8 bahasan + `bab.json` + 9 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 14** (*Kenabian, Keutamaan Makhluk, dan Mukjizat*, 8/8 bahasan + `bab.json` + 9 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 15** (*Keistimewaan Nabi Muhammad ﷺ*, 9/9 bahasan + `bab.json` + 10 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 16** (*Para Sahabat dan Tingkatan Keutamaan Mereka*, 7/7 bahasan + `bab.json` + 8 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 17** (*Para Imam, Karamah, Doa, dan Malaikat Pencatat*, 8/8 bahasan + `bab.json` + 9 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 18** (*Kematian, Ajal, Ruh, dan Akal*, 8/8 bahasan + `bab.json` + 9 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 19** (*Alam Kubur, Kebangkitan, dan Hisab*, 7/7 bahasan + `bab.json` + 8 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 20** (*Balasan Amal dan Peristiwa-Peristiwa Hari Kiamat*, 7/7 bahasan + `bab.json` + 8 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 21** (*Alam Gaib yang Agung, Surga-Neraka, Haudh, dan Syafaat*, 7/7 bahasan + `bab.json` + 8 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 22** (*Syuhada, Rezeki, Tawakal, dan Hakikat Wujud*, 4/4 bahasan + `bab.json` + 6 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 23** (*Dosa, Taubat, Maqashid, Riddah, dan Imamah*, 6/6 bahasan + `bab.json` + 7 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 24** (*Amar Ma'ruf, Penyakit Hati, dan Tasawuf*, 8/8 bahasan + `bab.json` + 9 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 25** (*Penutup: Ittiba', Ikhlas, dan Doa*, 6/6 bahasan + `bab.json` + 7 SVG) — `TOTAL ISSUES: 0`
- [x] **Audit & perbaikan SVG (Des 2026)**: 239 SVG dirender di Chrome headless lalu dicek otomatis (teks keluar bidang, teks bertumpuk, teks luber dari kotak/elips, garis menabrak teks) dan diperiksa visual satu per satu. Hasil: ±85% sudah layak; **37 SVG diperbaiki/dibuat ulang**:
  - *Timbangan* (14): balok kini selalu melewati titik tumpu; sisi yang benar/kokoh dibuat **turun (berat)** — sebelumnya 6 neraca justru memberatkan pendapat yang ditolak (12-001, 15-004, 16-007, 17-004, 22-002, 24-004); 05-002 dibuat seimbang ("sama-sama mungkin"); 08-002 & 10-003 dibuat ulang; 13-001 & 21-007 titik tumpu diturunkan ke balok.
  - *Dibuat ulang* (12): 01-005 (spektrum; juga membuang `var(--acc)` yang tidak ada), 05-003 (piramida + label samping), 08-010 (tangga), 10-007 & 11-007 (jembatan), 14-001 (gunung), 11-005 & 19-005 (perisai), 21-001 (kosmos), pohon Bab 18 & 23 (sungai), pohon Bab 21.
  - *Perbaikan lokal* (11): 01-006, 04-002, 09-004, 12-002, 12-008, 14-006, 15-007, 20-001, 21-002, 24-008, 25-005.
- [x] **Penggabungan menjadi 1 jilid utuh (Des 2026)**: sesuai bentuk asli *Tuhfatul Murid*, `meta.json`, `data.json`, `buku.json`, `tokoh.json`, serta seluruh 23 file bab/bahasan yang menyebut "Jilid 1" / "Jilid 2" disesuaikan menjadi satu kesatuan (*Bagian I · Muqaddimah & Ilahiyyat* dan *Bagian II · Nubuwwat, Sam'iyyat & Tasawuf*); 3 SVG yang diperbarui (`buku.json`, `bab/03/bab.json`, `bab/12/12-010.json`) diverifikasi render nyata **0 / 3 bermasalah**.
- [x] **Build final 1 jilid utuh**: `dist/Syarah Jauharah Tauhid.html` (**8,77 MB**, < 10 MB; 26 bab, 184/184 bahasan, 2.357 pasangan matan–terjemah 1-ke-1, 939 kutipan ayat terverifikasi, 500 takhrij riwayat, 471 tokoh, 239 SVG dari 19 ragam bentuk, `cek_mutu.py syarah-jauharah-tauhid --semua --lengkap` → **`TOTAL ISSUES: 0`**). File lama `dist/Syarah Jauharah Tauhid - Jilid 1.html` dan `dist/Syarah Jauharah Tauhid - Jilid 2.html` dihapus.

## Progres *Syarah Ibnu 'Aqil* — Jilid 1 (Bab 0–12, 96/96 bahasan — SELESAI 100%)
- [x] Kerangka 4 jilid: `meta.json` (tema hijau zamrud `#1B5E54` / `#73C7BA`), `data.json` (81 bab, 402 bahasan utuh dari `awal/`), `buku.json` (Pengantar Kitab + SVG `tangga` 4 jilid), `tokoh.json` — `TOTAL ISSUES: 0`
- [x] **Penyesuaian format sampel (baku untuk seluruh *Syarah Ibnu 'Aqil*)**: tanpa Su'al Muraja'ah; nomor bait di awal bait (rapi di layar HP); terjemah bait berpasangan 1-ke-1 tepat setelah setiap bait; tanpa label "Alfiyah Ibnu Malik / Bahar Rajaz" di kartu bait; urutan bagian tertib: **Bait Alfiyah → Susunan Kalimat Prosa (`sp`, default terlipat) → Syarah & Terjemah (`mt`/`tr`) → Kosakata Penting (`mf`, default terlipat, `mfBeforeRk: true`) → Ringkasan Inti (`rk`) → Penjelasan (`ex`) → Peta Kaidah (`pp`) → Bedah I'rab `.irab-card` & Syawahid `.sy-dl` ber-*Konteks Syair* (`ah`) → Pelajaran & Perumpamaan umum (`is`) → Miskonsepsi (`nt`) → Catatan Kaki (`kr`, `krBottom: true`)**.
- [x] **Bab 0** (*Mukadimah Sang Nazhim*, Bait 1–7, 3/3 bahasan + `bab.json` + 4 SVG: `sungai`, `radial`, `perisai`, `timbangan`) — `TOTAL ISSUES: 0`
- [x] **Bab 1** (*Kalam dan Unsur-Unsur Penyusunnya*, Bait 8–14, 5/5 bahasan + `bab.json` + 3 syahid no. 1–3 + 9 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 2** (*Mu'rab dan Mabni*, Bait 15–51, 17/17 bahasan + `bab.json` + 9 syahid no. 4–12 + 19 SVG dari 17 ragam bentuk) — `TOTAL ISSUES: 0`
- [x] **Bab 3** (*Nakirah dan Ma'rifah*, Bait 52–71, 12/12 bahasan + `bab.json` + 9 syahid no. 13–21 + 14 SVG dari 14 ragam bentuk) — `TOTAL ISSUES: 0`
- [x] **Bab 4** (*'Alam (Nama Diri)*, Bait 72–81, 4/4 bahasan + `bab.json` + 1 syahid no. 22 + 9 SVG dari 9 ragam bentuk) — `TOTAL ISSUES: 0`
- [x] **Bab 5** (*Isim Isyarat*, Bait 82–87, 2/2 bahasan + `bab.json` + 2 syahid no. 23–24 + 4 SVG dari 4 ragam bentuk) — `TOTAL ISSUES: 0`
- [x] **Bab 6** (*Isim Maushul*, Bait 88–105, 10/10 bahasan + `bab.json` + 11 syahid no. 25–35 + 13 SVG dari 13 ragam bentuk) — `TOTAL ISSUES: 0`
- [x] **Bab 7** (*Ma'rifah dengan Alat Ta'rif (أَلْ)*, Bait 106–112, 4/4 bahasan + `bab.json` + 2 syahid no. 36–37 + 8 SVG dari 8 ragam bentuk) — `TOTAL ISSUES: 0`
- [x] **Bab 8** (*Mubtada' dan Khabar*, Bait 113–142, 12/12 bahasan + `bab.json` + 22 syahid no. 38–59 + 14 SVG dari 14 ragam bentuk) — `TOTAL ISSUES: 0`
- [x] **Bab 9** (*Kana dan Saudari-saudarinya*, Bait 143–157, 8/8 bahasan + `bab.json` + 15 syahid no. 60–74 + 10 SVG dari 10 ragam bentuk) — `TOTAL ISSUES: 0`
- [x] **Bab 10** (*Ma, La, Lata, dan In yang Menyerupai Laisa*, Bait 158–163, 4/4 bahasan + `bab.json` + 9 syahid no. 75–83 + 7 SVG dari 7 ragam bentuk) — `TOTAL ISSUES: 0`
- [x] **Bab 11** (*Af'al Muqarabah (Kada dan Saudari-saudarinya)*, Bait 164–173, 5/5 bahasan + `bab.json` + 11 syahid no. 84–94 + 10 SVG dari 10 ragam bentuk) — `TOTAL ISSUES: 0`
- [x] **Bab 12** (*Inna dan Saudari-saudarinya*, Bait 174–196, 10/10 bahasan + `bab.json` + 15 kartu syahid no. 95–108 & Syahid 2 + 13 SVG dari 13 ragam bentuk) — `TOTAL ISSUES: 0`
- [x] **Build final Jilid 1**: `dist/Syarah Ibnu Aqil - Jilid 1.html` (**4,65 MB**, 96/96 bahasan, 825 pasangan matan–terjemah 1-ke-1, 702 kutipan ayat Al-Qur'an terverifikasi, 115 kartu syahid syair, 23 takhrij riwayat, 134 SVG dari 21 ragam bentuk, `TOTAL ISSUES: 0` lintas seluruh Bab 0–12)

## Progres *Syarah Ibnu 'Aqil* — Jilid 2 (Bab 13–27, 78/78 bahasan — SELESAI 100%)
- [x] **Bab 13** (*La yang Menafikan Jenis*, Bait 197–205, 5/5 bahasan + `bab.json` + 8 syahid no. 109–116 + 7 SVG: `pohon`, `perisai`, `tangga`, `matriks`, `jembatan`, `timbangan`, `spektrum`) — `TOTAL ISSUES: 0`
- [x] **Bab 14** (*Zhanna dan Saudari-saudarinya*, Bait 206–219, 6/6 bahasan + `bab.json` + 20 syahid no. 117–136 + 9 SVG: `pohon`, `radial`, `cermin`, `timbangan`, `spektrum`, `perisai`, `matriks`, `jembatan`, `tangga`) — `TOTAL ISSUES: 0`
- [x] **Bab 15** (*A'lama dan Ara*, Bait 220–224, 3/3 bahasan + `bab.json` + 5 syahid no. 137–141 + 7 SVG: `pohon`, `tangga`, `jembatan`, `cermin`, `timbangan`, `radial`, `spektrum`) — `TOTAL ISSUES: 0`
- [x] **Bab 16** (*Fa'il*, Bait 225–241, 7/7 bahasan + `bab.json` + 12 syahid no. 142–153 + 9 SVG: `pohon`, `radial`, `timbangan`, `cermin`, `jembatan`, `spektrum`, `matriks`, `tangga`, `simpul`) — `TOTAL ISSUES: 0`
- [x] **Bab 17** (*Naibul Fa'il*, Bait 242–254, 5/5 bahasan + `bab.json` + 3 syahid no. 154–156 + 8 SVG: `pohon`, `cermin`, `tangga`, `spektrum`, `timbangan`, `piramida`, `jembatan`, `matriks`) — `TOTAL ISSUES: 0`
- [x] **Bab 18** (*Isytighal — Kesibukan 'Amil dari Ma'mulnya*, Bait 255–266, 5/5 bahasan + `bab.json` + 2 syahid no. 157–158 + 8 SVG: `pohon`, `jembatan`, `timbangan`, `perisai`, `cermin`, `spektrum`, `tangga`, `radial`) — `TOTAL ISSUES: 0`
- [x] **Bab 19** (*Fi'il Muta'addi dan Lazim*, Bait 267–277, 5/5 bahasan + `bab.json` + Syahid no. 159 + 6 SVG: `pohon`, `jembatan`, `radial`, `timbangan`, `spektrum`, `perisai`) — `TOTAL ISSUES: 0`
- [x] **Bab 20** (*Tanazu' — Perebutan Amal*, Bait 278–285, 3/3 bahasan + `bab.json` + 2 syahid no. 160–161 + 6 SVG: `pohon`, `cermin`, `timbangan`, `matriks`, `jembatan`, `simpul`) — `TOTAL ISSUES: 0`
- [x] **Bab 21** (*Maf'ul Muthlaq*, Bait 286–297, 6/6 bahasan + `bab.json` + Syahid no. 162 + 8 SVG: `pohon`, `radial`, `timbangan`, `kosmos`, `spektrum`, `perisai`, `jembatan`, `tangga`) — `TOTAL ISSUES: 0`
- [x] **Bab 22** (*Maf'ul Lah — Maf'ul li Ajlih*, Bait 298–302, 2/2 bahasan + `bab.json` + 3 syahid no. 163–165 + 5 SVG: `pohon`, `perisai`, `cermin`, `spektrum`, `timbangan`) — `TOTAL ISSUES: 0`
- [x] **Bab 23** (*Maf'ul Fih — Zharaf*, Bait 303–310, 5/5 bahasan + `bab.json` + 7 SVG: `pohon`, `lingkaran`, `radial`, `timbangan`, `peta`, `spektrum`, `jembatan`) — `TOTAL ISSUES: 0`
- [x] **Bab 24** (*Maf'ul Ma'ah*, Bait 311–315, 3/3 bahasan + `bab.json` + Syahid no. 166 + 6 SVG: `pohon`, `cermin`, `jembatan`, `timbangan`, `spektrum`, `simpul`) — `TOTAL ISSUES: 0`
- [x] **Bab 25** (*Istitsna' — Pengecualian*, Bait 316–331, 8/8 bahasan + `bab.json` + 12 syahid no. 167–178 + 9 SVG: `pohon`, `matriks`, `timbangan`, `cermin`, `jembatan`, `alur`, `radial`, `spektrum`, `perisai`) — `TOTAL ISSUES: 0`
- [x] **Bab 26** (*Hal — Keterangan Keadaan*, Bait 332–355, 10/10 bahasan + `bab.json` + 14 syahid no. 179–192 + 11 SVG: `pohon`, `venn`, `radial`, `timbangan`, `perisai`, `jembatan`, `tangga`, `lingkaran`, `cermin`, `matriks`, `piramida`) — `TOTAL ISSUES: 0`
- [x] **Bab 27** (*Tamyiz — Penjelas*, Bait 356–363, 5/5 bahasan + `bab.json` + 3 syahid no. 193–195 + 9 SVG: `pohon`, `venn`, `radial`, `timbangan`, `jembatan`, `lingkaran`, `perisai`, `spektrum`, `cermin`) — `TOTAL ISSUES: 0`
- [x] **Build final Jilid 2**: `dist/Syarah Ibnu Aqil - Jilid 2.html` (**4,10 MB**, 78/78 bahasan, Bait 197–363, 640 pasangan matan–terjemah 1-ke-1, 578 kutipan ayat terverifikasi, 87 syahid bernomor no. 109–195 utuh, 11 takhrij riwayat, 115 SVG dari 16 ragam bentuk, `TOTAL ISSUES: 0` lintas seluruh Bab 13–27)

## Progres *Syarah Ibnu 'Aqil* — Jilid 3 (Bab 28–54, 108/123 bahasan)
- [x] **Bab 28** (*Huruf Jar*, Bait 364–384, 9/9 bahasan + `bab.json` + 10 SVG: `pohon`, `radial`, `venn`, `spektrum`, `jembatan`, `lingkaran`, `cermin`, `timbangan`, `perisai`, `tangga`) — `TOTAL ISSUES: 0`
- [x] **Bab 29** (*Idhafah*, Bait 385–419, 11/11 bahasan + `bab.json` + 12 SVG: `sungai`, `jembatan`, `cermin`, `perisai`, `timbangan`, `peta`, `pohon`, `venn`, `spektrum`, `tangga`, `siklus`, `matriks`) — `TOTAL ISSUES: 0`
- [x] **Bab 30** (*Mudhaf kepada Ya' Mutakallim*, Bait 420–423, 2/2 bahasan + `bab.json` + 3 SVG: `pohon`, `cermin`, `tangga`) — `TOTAL ISSUES: 0`
- [x] **Bab 31** (*Amal Mashdar*, Bait 424–427, 2/2 bahasan + `bab.json` + 3 SVG: `sungai`, `radial`, `timbangan`) — `TOTAL ISSUES: 0`
- [x] **Bab 32** (*Amal Isim Fa'il dan Isim Maf'ul*, Bait 428–439, 5/5 bahasan + `bab.json` + 6 SVG: `peta`, `perisai`, `cermin`, `spektrum`, `venn`, `jembatan`) — `TOTAL ISSUES: 0`
- [x] **Bab 33** (*Bentuk-bentuk Mashdar*, Bait 440–456, 3/3 bahasan + `bab.json` + 4 SVG: `radial`, `pohon`, `matriks`, `timbangan`) — `TOTAL ISSUES: 0`
- [x] **Bab 34** (*Bentuk Isim Fa'il, Isim Maf'ul, dan Sifat Musyabbahah*, Bait 457–466, 3/3 bahasan + `bab.json` + 4 SVG: `tangga`, `lingkaran`, `jembatan`, `spektrum`) — `TOTAL ISSUES: 0`
- [x] **Bab 35** (*Sifat Musyabbahah*, Bait 467–473, 3/3 bahasan + `bab.json` + 4 SVG: `pohon`, `cermin`, `perisai`, `matriks`) — `TOTAL ISSUES: 0`
- [x] **Bab 36** (*Ta'ajjub*, Bait 474–484, 5/5 bahasan + `bab.json` + 6 SVG: `radial`, `timbangan`, `perisai`, `tangga`, `jembatan`, `spektrum`) — `TOTAL ISSUES: 0`
- [x] **Bab 37** (*نِعْمَ dan بِئْسَ serta yang Semakna*, Bait 485–495, 5/5 bahasan + `bab.json` + 6 SVG: `sungai`, `cermin`, `venn`, `timbangan`, `lingkaran`, `peta`) — `TOTAL ISSUES: 0`
- [x] **Bab 38** (*Isim Tafdhil*, Bait 496–505, 4/4 bahasan + `bab.json` + 5 SVG: `tangga`, `perisai`, `matriks`, `jembatan`, `cermin`) — `TOTAL ISSUES: 0`
- [x] **Bab 39** (*Na't*, Bait 506–519, 6/6 bahasan + `bab.json` + 7 SVG: `pohon`, `radial`, `cermin`, `peta`, `venn`, `tangga`, `perisai`) — `TOTAL ISSUES: 0`
- [x] **Bab 40** (*Taukid*, Bait 520–533, 6/6 bahasan + `bab.json` + 7 SVG: `sungai`, `timbangan`, `lingkaran`, `tangga`, `venn`, `perisai`, `cermin`) — `TOTAL ISSUES: 0`
- [x] **Bab 41** (*'Athaf Bayan*, Bait 534–539, 2/2 bahasan + `bab.json` + 3 SVG: `simpul`, `cermin`, `venn`) — `TOTAL ISSUES: 0`
- [x] **Bab 42** (*'Athaf Nasaq*, Bait 540–564, 8/8 bahasan + `bab.json` + 9 SVG: `peta`, `radial`, `timeline`, `tangga`, `cermin`, `spektrum`, `timbangan`, `perisai`, `jembatan`) — `TOTAL ISSUES: 0`
- [x] **Bab 43** (*Badal*, Bait 565–572, 4/4 bahasan + `bab.json` + 5 SVG: `pohon`, `cermin`, `radial`, `perisai`, `jembatan`) — `TOTAL ISSUES: 0`
- [x] **Bab 44** (*Nida'*, Bait 573–591, 9/9 bahasan + `bab.json` + 10 SVG: `sungai`, `spektrum`, `perisai`, `pohon`, `timbangan`, `cermin`, `venn`, `matriks`, `jembatan`, `tangga`) — `TOTAL ISSUES: 0`
- [x] **Bab 45** (*Munada Mudhaf ke Ya' Mutakallim*, Bait 592–594, 2/2 bahasan + `bab.json` + 3 SVG: `tangga`, `radial`, `cermin`) — `TOTAL ISSUES: 0`
- [x] **Bab 46** (*Isim Khusus Nida'*, Bait 595–597, 1/1 bahasan + `bab.json` + 2 SVG: `lingkaran`, `perisai`) — `TOTAL ISSUES: 0`
- [x] **Bab 47** (*Istighatsah*, Bait 598–600, 2/2 bahasan + `bab.json` + 3 SVG: `simpul`, `jembatan`, `timbangan`) — `TOTAL ISSUES: 0`
- [x] **Bab 48** (*Nudbah*, Bait 601–607, 4/4 bahasan + `bab.json` + 5 SVG: `pohon`, `perisai`, `cermin`, `spektrum`, `timbangan`) — `TOTAL ISSUES: 0`
- [x] **Bab 49** (*Tarkhim*, Bait 608–619, 5/5 bahasan + `bab.json` + 6 SVG: `tangga`, `lingkaran`, `perisai`, `pohon`, `cermin`, `jembatan`) — `TOTAL ISSUES: 0`
- [x] **Bab 50** (*Ikhtishash*, Bait 620–621, 1/1 bahasan + `bab.json` + 2 SVG: `simpul`, `venn`) — `TOTAL ISSUES: 0`
- [x] **Bab 51** (*Tahdzir dan Ighra'*, Bait 622–626, 2/2 bahasan + `bab.json` + 3 SVG: `sungai`, `perisai`, `cermin`) — `TOTAL ISSUES: 0`
- [x] **Bab 52** (*Isim Fi'il dan Isim Suara*, Bait 627–634, 4/4 bahasan + `bab.json` + 5 SVG: `radial`, `timeline`, `jembatan`, `timbangan`, `gelombang`) — `TOTAL ISSUES: 0`
- [ ] **Bab 53–54** Jilid 3 (15 bahasan tersisa) — gelombang penutup berikutnya.
- **Build sementara Jilid 3**: `dist/Syarah Ibnu Aqil - Jilid 3.html` (5,64 MB).

## Progres *Syarah Ibnu 'Aqil* — Jilid 4 (Bab 55–80, 105/105 bahasan — SELESAI 100%)
- [x] **Bab 55** (*I'rab Fi'il Mudhari'*, Bait 676–694, 7/7 bahasan + `bab.json` + 12 syahid no. 322–333 + 10 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 56** (*'Awamil al-Jazm*, Bait 695–708, 5/5 bahasan + `bab.json` + 13 syahid no. 334–346 + 8 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 57** (*Fasal Lau*, Bait 709–711, 1/1 bahasan + `bab.json` + 2 syahid no. 347–348 + 3 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 58** (*Amma, Laula, dan Lauma*, Bait 712–716, 2/2 bahasan + `bab.json` + 3 syahid no. 349–351 + 4 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 59** (*Al-Ikhbar bil-Ladzi wal-Alif wal-Lam*, Bait 717–725, 3/3 bahasan + `bab.json` + 7 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 60** (*'Adad / Bilangan*, Bait 726–745, 5/5 bahasan + `bab.json` + 7 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 61** (*Kam, Ka-ayyin, dan Kadza*, Bait 746–749, 1/1 bahasan + `bab.json` + 3 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 62** (*Hikayah*, Bait 750–757, 2/2 bahasan + `bab.json` + Syahid no. 352 + 4 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 63** (*Ta'nits*, Bait 758–770, 3/3 bahasan + `bab.json` + 7 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 64** (*Maqshur dan Mamdud*, Bait 771–777, 3/3 bahasan + `bab.json` + Syahid no. 353 + 7 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 65** (*Tatsniyah & Jamak Salim Maqshur/Mamdud*, Bait 778–790, 4/4 bahasan + `bab.json` + Syahid no. 354 + 6 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 66** (*Jamak Taksir*, Bait 791–832, 11/11 bahasan + `bab.json` + Syahid no. 355 + 14 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 67** (*Tashghir*, Bait 833–854, 5/5 bahasan + `bab.json` + 6 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 68** (*Nasab / Nisbah*, Bait 855–880, 7/7 bahasan + `bab.json` + Syahid no. 356 + 8 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 69** (*Waqf*, Bait 881–899, 5/5 bahasan + `bab.json` + Syahid no. 357 + 6 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 70** (*Imalah*, Bait 900–914, 4/4 bahasan + `bab.json` + 7 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 71** (*Tashrif*, Bait 915–937, 4/4 bahasan + `bab.json` + 7 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 72** (*Fasal Hamzah Washal*, Bait 938–942, 2/2 bahasan + `bab.json` + Syahid no. 358 + 5 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 73** (*Ibdal dan I'lal*, Bait 943–985, 9/9 bahasan + `bab.json` + Syahid no. 359 + 10 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 74** (*Dua Fasal: Ta' Ifti'al & Pembuangan Huruf*, Bait 986–990, 2/2 bahasan + `bab.json` + 5 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 75** (*Idgham & Penutup Alfiyah*, Bait 991–1002, 4/4 bahasan + `bab.json` + 6 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 76** (*Takmilah I: Fi'il Mujarrad dan Mazid*, prosa sharaf, 3/3 bahasan + `bab.json` + 7 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 77** (*Takmilah II: Shahih & Mu'tal; Salim, Mudha'af, dan Mahmuz*, prosa sharaf, 3/3 bahasan + `bab.json` + 7 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 78** (*Takmilah III: Fi'il Mitsal dan Ajwaf*, prosa sharaf, 3/3 bahasan + `bab.json` + 7 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 79** (*Takmilah IV: Fi'il Naqish dan Lafif*, prosa sharaf, 3/3 bahasan + `bab.json` + 7 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Bab 80** (*Takmilah V: Mudhari', Amr, Tashrif Dhamir, Taukid Fi'il & Penutup*, prosa sharaf, 4/4 bahasan + `bab.json` + 8 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Build final Jilid 4**: `dist/Syarah Ibnu Aqil - Jilid 4.html` (**6,03 MB**, 26/26 bab, **105/105 bahasan**, 912 pasangan matan–terjemah 1-ke-1, 722 kutipan ayat rasm Utsmani terverifikasi, 47 bedah syahid syair ber-*Konteks Syair*, 16 takhrij riwayat, 176 SVG dari 18 ragam bentuk unik, `TOTAL ISSUES: 0` lintas seluruh Bab 55–80)

## Audit SVG *Syarah Ibnu 'Aqil* Jilid 1–4 (Des 2026)
- [x] **559 SVG** dirender nyata (Chromium + font Figtree/Scheherazade New) lewat alat baru `shared/cek_svg_render.py`; awalnya **166 SVG** bermasalah (teks bertabrakan terutama harakat Arab vs judul Latin, teks tumpah keluar elips/kotak/poligon, garis/panah menembus label).
- [x] **72 SVG** diperbaiki otomatis (jarak baris disusun ulang, font Arab dikecilkan sedikit, wadah diperbesar) dan ditinjau visual sebelum/sesudah.
- [x] **~40 SVG** dirapikan/dibuat ulang manual, antara lain: piramida (02-014, 11-003, 66-010), tangga (08-009, 38/bab, 39-005, 45/bab), perisai (29-003, 40-005, 44-002, 51-001, 62-002, 39-006, 42-007), jembatan (36-004, 42-008, 47-001), cermin (38-004, 45-002, 48-002, 25-003, 25-008), sungai (08-011), timbangan (20-001, 44-004, 48-004).
- [x] Sisa 27 temuan render = toleransi kecil (1–3 px di tepi elips) / positif palsu, sudah ditinjau mata.
- [x] `cek_mutu.py syarah-ibnu-aqil --semua --lengkap` → `TOTAL ISSUES: 0`; build ulang Jilid 1–4.

## Progres *Al-Jauhar al-Maknun (Syarah Ḥilyat al-Lubb al-Maṣūn)* — 22 Bab, 120 Bahasan (SELESAI 100%)
- [x] **Tahap 1 — Kerangka & Infrastruktur CSS**:
  - Sumber syarah resmi OpenITI: `1190AhmadDamanhuri.LubbMasun.ShamAY0034541-ara1` (*Ḥilyat al-Lubb al-Maṣūn bi-Syarḥ al-Jauhar al-Maknūn* karya Syaikhul Azhar Imam Ahmad ad-Damanhuri, w. 1192 H; 128 hlm., 131.575 huruf Arab utuh).
  - `kitab/jauhar-al-maknun/meta.json` — tema terakota `#8B452A` / `#E5A085`, `spBeforeMt: true`, `mfBeforeRk: true`, `krBottom: true`, `skipPp: true`, label disiplin balaghah.
  - `kitab/jauhar-al-maknun/data.json` — **6 Bagian · 22 Bab · 120 bahasan** (1 Mukadimah Syarah & Basmalah + 119 bahasan Bait 1–291; 291/291 bait utuh dalam `.bait-card`, seluruh paragraf `mt` ad-Damanhuri ≤ 419 huruf Arab, `orig_ex_len` dikunci dari `awal/Jauhar al-Maknun.html`; catatan: `maani-127-128` + `maani-129-130` digabung ke `08-003` karena 1 paragraf *saqath* di naskah Shamela).
  - `kitab/jauhar-al-maknun/buku.json` & `tokoh.json` (**131 tokoh**) — Pengantar Kitab + SVG kreatif `peta` 3 Fann Balaghah (`cek_mutu.py jauhar-al-maknun buku` → `TOTAL ISSUES: 0`).
  - `shared/style.css`, `shared/template.html`, `shared/build.py`, `shared/cek_mutu.py` — poles `.bal-ex` (kartu contoh & analisis balaghah), `.qa-box` / `details.qa` (`summary` `display:block` + panah `position:absolute` agar teks & kata Arab mengalir natural), `p.ayb` bersih tanpa latar hijau + `.ay-tr` terjemah ayat, dukungan `spBeforeMt`, label `mttr`, dan `skipPp`.
- [x] **Ketetapan format baku *Al-Jauhar al-Maknun* (final pasca-review sampel)**:
  - Urutan komponen per bahasan: **Bait Nazham (`bt`, `.bait-card` 1-ke-1) → Susunan Kalimat Prosa dan I'rab Bait (`sp`, terlipat `<details class="susunan-d">`, langsung setelah bait & sebelum syarah; diawali `<p class="ar" lang="ar" dir="rtl">…</p>` bersih bergaya *Syarah Ibnu 'Aqil* tanpa kotak warna `.taqdir`, baru diikuti tabel i'rab & catatan) → Syarah ad-Damanhuri & Terjemah (`mt` + `tr`, `.pairs` selang-seling 1-ke-1) → Kosakata Penting (`mf`, terlipat, 3 kolom + `.sr`) → Ringkasan Inti (`rk`) → Takhrij Riwayat (`tk`) → Penjelasan (`ex`, + ≥ 1–2 SVG kreatif 23 katalog; seluruh `<p class="ayb">` bersih tanpa latar hijau & langsung diikuti terjemah `<p class="ay-tr">`) → Bedah Balaghah, Syawahid Arab, & Kaitan Bahasa Indonesia (`ah`, `.bal-ex` + `.syahid` + tabel perbandingan) → Pelajaran dan Lintas Disiplin (`is`, `.cards` + `.kasus`) → Miskonsepsi (`nt`, `.nb-k`/`.kr`) → Latihan Singkat (`lt`, `.qa-box`/`details.qa`) → Catatan Tahqiq & Rujukan (`kr`, paling bawah)**. Tanpa bagian *Peta Uslub dan Cabang* (`pp`, `skipPp: true`).
  - 7 halaman khusus `awal/` diserap ke `buku.json` (`pengantar`, bagian `penutup`) dan `bab.json` (`peta-muqaddimah`, 4 halaman `rangkuman-*`, penutup Bab 21).
- [x] **Bab 0** (*Khutbah Kitab: Mukadimah, Pujian, Shalawat, dan Latar Nazham*, Mukadimah Syarah & Bait 1–24, 8/8 bahasan + `bab.json` + 9 SVG unik: `pohon`, `tangga`, `radial`, `sungai`, `perisai`, `lingkaran`, `timbangan`, `timeline`, `simpul`) — `TOTAL ISSUES: 0`
- [x] **Bab 1** (*Muqaddimah: Fashahah, Balaghah, dan Tiga Ilmunya*, Bait 25–31, 5/5 bahasan + `bab.json` menyerap `peta-muqaddimah` & `rangkuman-muqaddimah` + 6 SVG unik: `peta`, `perisai`, `matriks`, `tangga`, `venn`, `cermin`) — `TOTAL ISSUES: 0`
- [x] **Bab 2** (*Pengantar Ilmu Ma'ani dan Isnad Khabari*, Bait 32–55, 8/8 bahasan + `bab.json` + 9 SVG unik: `pohon`, `radial`, `timbangan`, `cermin`, `tangga`, `jembatan`, `perisai`, `matriks`, `peta`) — `TOTAL ISSUES: 0`
- [x] **Bab 3** (*Bab 2 · Musnad Ilaih*, Bait 56–89, 14/14 bahasan + `bab.json` + 15 SVG unik: `sungai`, `perisai`, `pohon`, `tangga`, `radial`, `jembatan`, `spektrum`, `lingkaran`, `simpul`, `peta`, `timbangan`, `venn`, `piramida`, `cermin`, `siklus`) — `TOTAL ISSUES: 0`
- [x] **Bab 4** (*Keluar dari Tuntutan Lahiriah / Khilaf Muqtadha azh-Zhahir*, Bait 90–95, 3/3 bahasan + `bab.json` + 4 SVG unik: `simpul`, `cermin`, `siklus`, `timeline`) — `TOTAL ISSUES: 0`
- [x] **Bab 5** (*Bab 3 · Musnad*, Bait 96–110, 6/6 bahasan + `bab.json` + 7 SVG unik: `pohon`, `timbangan`, `jembatan`, `perisai`, `cermin`, `radial`, `tangga`) — `TOTAL ISSUES: 0`
- [x] **Bab 6** (*Bab 4 · Muta'alliqat al-Fi'l*, Bait 111–117, 3/3 bahasan + `bab.json` + 4 SVG unik: `sungai`, `cermin`, `perisai`, `tangga`) — `TOTAL ISSUES: 0`
- [x] **Bab 7** (*Bab 5 · Qashr (Pembatasan Makna)*, Bait 118–121, 2/2 bahasan + `bab.json` + 3 SVG unik: `lingkaran`, `venn`, `matriks`) — `TOTAL ISSUES: 0`
- [x] **Bab 8** (*Bab 6 · Insya' (Kalimat Tuntutan)*, Bait 122–132, 4/4 bahasan + `bab.json` + 5 SVG unik: `radial`, `pohon`, `spektrum`, `matriks`, `jembatan`) — `TOTAL ISSUES: 0`
- [x] **Bab 9** (*Bab 7 · Fashl dan Washl*, Bait 133–139, 3/3 bahasan + `bab.json` + 4 SVG unik: `simpul`, `venn`, `perisai`, `jembatan`) — `TOTAL ISSUES: 0`
- [x] **Bab 10** (*Bab 8 · Ijaz, Ithnab, dan Musawah*, Bait 140–147, 5/5 bahasan + `bab.json` menyerap penuh `rangkuman-maani` + 6 SVG unik: `peta`, `timbangan`, `piramida`, `tangga`, `radial`, `cermin`) — `TOTAL ISSUES: 0` (**Fann I Ilmu Ma'ani TUNTAS 100%**)
- [x] **Bab 11** (*Dasar Ilmu Bayan dan Dalalah*, Bait 148–152, 2/2 bahasan + `bab.json` + 3 SVG unik: `pohon`, `radial`, `tangga`) — `TOTAL ISSUES: 0`
- [x] **Bab 12** (*Tasybih (Perumpamaan)*, Bait 153–173, 10/10 bahasan + `bab.json` + 11 SVG unik: `peta`, `jembatan`, `matriks`, `venn`, `cermin`, `simpul`, `radial`, `pohon`, `timbangan`, `spektrum`, `piramida`) — `TOTAL ISSUES: 0`
- [x] **Bab 13** (*Hakikat dan Majaz Mursal*, Bait 174–181, 4/4 bahasan + `bab.json` + 5 SVG unik: `sungai`, `cermin`, `jembatan`, `lingkaran`, `radial`) — `TOTAL ISSUES: 0`
- [x] **Bab 14** (*Isti'arah dan Majaz Murakkab*, Bait 182–205, 9/9 bahasan + `bab.json` + 10 SVG unik: `kosmos`, `jembatan`, `timbangan`, `matriks`, `pohon`, `spektrum`, `perisai`, `cermin`, `tangga`, `simpul`) — `TOTAL ISSUES: 0`
- [x] **Bab 15** (*Kinayah dan Martabat Majaz*, Bait 206–211, 2/2 bahasan + `bab.json` menyerap penuh `rangkuman-bayan` + 3 SVG unik: `lingkaran`, `pohon`, `piramida`) — `TOTAL ISSUES: 0` (**Fann II Ilmu Bayan TUNTAS 100%**)
- [x] **Bab 16** (*Pengantar Ilmu Badi' dan Hiasan Ma'nawi*, Bait 212–229, 11/11 bahasan + `bab.json` + 12 SVG unik: `pohon`, `timbangan`, `cermin`, `matriks`, `venn`, `radial`, `simpul`, `spektrum`, `jembatan`, `perisai`, `piramida`, `tangga`) — `TOTAL ISSUES: 0`
- [x] **Bab 17** (*Hiasan Lafzhi*, Bait 230–254, 9/9 bahasan + `bab.json` + 10 SVG unik: `peta`, `cermin`, `timbangan`, `spektrum`, `siklus`, `venn`, `jembatan`, `gelombang`, `tangga`, `matriks`) — `TOTAL ISSUES: 0`
- [x] **Bab 18** (*Sariqat Syi'riyyah (Pengambilan Makna Syair)*, Bait 255–264, 3/3 bahasan + `bab.json` + 4 SVG unik: `sungai`, `perisai`, `tangga`, `spektrum`) — `TOTAL ISSUES: 0`
- [x] **Bab 19** (*Iqtibas, Tadhmin, 'Aqd, Hall, dan Talmih*, Bait 265–273, 3/3 bahasan + `bab.json` + 4 SVG unik: `simpul`, `naskah`, `jembatan`, `cermin`) — `TOTAL ISSUES: 0`
- [x] **Bab 20** (*Tadzyil dan Penutup Ilmu Badi'*, Bait 274–282, 3/3 bahasan + `bab.json` menyerap penuh `rangkuman-badi` + 4 SVG unik: `radial`, `peta`, `matriks`, `timbangan`) — `TOTAL ISSUES: 0` (**Fann III Ilmu Badi' TUNTAS 100%**)
- [x] **Bab 21** (*Khatimah: Pembukaan, Perpindahan, Penutup Ucapan, dan Penutup Nazham*, Bait 283–291, 3/3 bahasan + `bab.json` menyerap penuh `penutup` + 4 SVG unik: `timeline`, `tangga`, `jembatan`, `kosmos`) — `TOTAL ISSUES: 0`
- [x] **Build final 100% (Bab 0–21)**: `dist/Jauhar al-Maknun.html` (**6,48 MB**, 1 file utuh < 9,5 MB; 22/22 bab, **120/120 bahasan**, 291/291 bait utuh, 1.010 pasangan syarah–terjemah 1-ke-1, 947 kutipan ayat rasm Utsmani berterjemah lengkap, 60 takhrij riwayat jujur, 177 kartu syahid syair, 538 kartu bedah balaghah & kaitan Bahasa Indonesia, 529 soal latihan interaktif `.qa`, 131 tokoh, 143 SVG kreatif dari 20 ragam bentuk unik, `cek_mutu.py jauhar-al-maknun --semua --lengkap` → **`TOTAL ISSUES: 0`**).

## Audit SVG *Al-Jauhar al-Maknun* (Des 2026)
- [x] **143 SVG** dirender nyata lewat `shared/cek_svg_render.py`; awalnya **64 SVG** bermasalah (harakat Arab menabrak baris Latin, teks tumpah keluar elips/perisai/piramida, garis & panah menembus label).
- [x] **Bug sistemik diperbaiki**: (1) `class="sv-cn"` (kelas ukuran teks) dipakai pada `<path>` di 03-006, 03-008, 03-009, 03-010 sehingga garis tampil sebagai gumpalan hitam → diganti `sv-ln`; (2) atribut `stroke-width` ≥ 3, `fill` & gradien yang tertimpa CSS kelas `sv-*` (sungai, batang pohon, pita spektrum 16-007, aliran Bab 13) dipindah ke `style` agar benar-benar tampil.
- [x] **32 SVG** dirapikan otomatis (font Arab diperkecil sedikit + jarak baris), lalu **±35 SVG** diperbaiki/dibuat ulang manual, antara lain: tangga 01-003, 03-003, 06-003, 18-002; perisai 00-004, 03-001, 06-002, 09-002, 14-006, 18-001 (perisai berpuncak datar agar label muat); timbangan 00-006, 10-001, 12-008, 20-003; pohon Bab 0 & Bab 5; sungai Bab 3 & Bab 6; jembatan 09-003, 13-002, 16-008; piramida 12-010; venn 17-005; radial 04-002; dan elips kinayah 15-001.
- [x] **20 SVG baru** untuk 20 bahasan dengan penjelasan terpanjang (visual kedua, bentuk mengikuti makna & aturan urutan bab): 00-001 jembatan, 00-002 lingkaran, 00-004 cermin, 00-005 kartu, 02-001 lingkaran, 02-008 timbangan, 03-011 kartu, 04-002 gelombang, 05-001 gelombang, 08-003 radial, 09-001 jembatan, 09-002 matriks, 09-003 radial, 10-002 naskah, 10-004 pohon, 11-001 naskah, 11-002 cermin, 13-001 pohon, 15-001 spektrum, 20-001 timeline.
- [x] Hasil akhir: **163 SVG dari 21 ragam bentuk**, render nyata **0 / 163 bermasalah**, seluruh 77 SVG yang diubah ditinjau mata; `cek_mutu.py jauhar-al-maknun --semua --lengkap` → `TOTAL ISSUES: 0`; build ulang `dist/Jauhar al-Maknun.html` (6,55 MB).

## Progres *Taisir Mushthalah al-Hadits* — 13 Bab, 103 Bahasan (SELESAI 100%)
- [x] **Tahap 1 — Kerangka & Komponen Khusus Mushthalah Hadits**:
  - `shared/style.css` — penambahan komponen `.hcard` (Kartu Contoh Hadits lengkap lencana derajat `.hchip`, matan, terjemah, metadata & bedah sanad), `.uji` (Bagan Alur Pemeriksaan interaktif-visual dengan batang vertikal hijau tersambung rapi di desktop maupun layar sempit `≤ 620px`), serta `.sv-sn-*` (gaya bagan rantai sanad vertikal menurun lurus per generasi dengan pita thabaqat, pil `Rasulullah ﷺ`, panah vertikal, dan kurung keterangan).
  - `kitab/taisir-mushthalah/meta.json` — tema merah bata / maroon tinta klasik `#8A3B2E` / `#E59689`, `mfBeforeRk: true`, `krBottom: true`, label disiplin mushthalah hadits lengkap (`pp`, `ah`, `lt`, `kr`).
  - `kitab/taisir-mushthalah/data.json` — **6 Bagian · 13 Bab (Bab 0–12) · 103 bahasan** (seluruh 244.465 huruf Arab matan Dr. Mahmud ath-Thahhan utuh 100%, 11 halaman raksasa dipecah alami mengikuti sub-poin, 0 paragraf Arab > 450 huruf, seluruh 274 catatan kaki asli `hamisy` & `tr-fn` terpetakan 100% ke popup klik `<sup class="fn">`).
  - `kitab/taisir-mushthalah/buku.json` & `tokoh.json` (**418 tokoh** lengkap `ar`, `w`, `ket ≥ 60` huruf) — Pengantar Kitab + biografi Dr. Mahmud ath-Thahhan + SVG `peta` seluruh kitab (`TOTAL ISSUES: 0`).
- [x] **Bab 0** (*Pendahuluan: Muqaddimah, Sejarah Mushthalah, dan Istilah Dasar*, 5/5 bahasan + `bab.json` + 7 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 1** (*Khabar Menurut Sampainya kepada Kita*, 2/2 bahasan + `bab.json` + 6 SVG + 2 `.uji`) — `TOTAL ISSUES: 0`
- [x] **Bab 2** (*Khabar Ahad Menurut Jumlah Jalurnya*, 3/3 bahasan + `bab.json` + 6 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 3** (*Khabar Maqbul*, 12/12 bahasan + `bab.json` + 13 SVG + 4 `.uji`) — `TOTAL ISSUES: 0`
- [x] **Bab 4** (*Khabar Mardud: Sebab Gugur dari Sanad*, 12/12 bahasan + `bab.json` + 16 SVG + 7 `.uji`) — `TOTAL ISSUES: 0`
- [x] **Bab 5** (*Khabar Mardud: Sebab Cacat pada Perawi*, 15/15 bahasan + `bab.json` + 19 SVG + 5 `.uji`) — `TOTAL ISSUES: 0`
- [x] **Bab 6** (*Khabar Ahad yang Bisa Maqbul atau Mardud*, 8/8 bahasan + `bab.json` + 12 SVG + 2 `.uji`) — `TOTAL ISSUES: 0`
- [x] **Bab 7** (*Sifat Perawi, Kaidah, Kitab, dan Tingkatan Jarh wa Ta'dil*, 5/5 bahasan + `bab.json` + 8 SVG + 2 `.uji`) — `TOTAL ISSUES: 0`
- [x] **Bab 8** (*Periwayatan Hadits: Tahammul, Penulisan, Sifat Riwayat, dan Adab*, 11/11 bahasan + `bab.json` + 12 SVG + 1 `.uji`) — `TOTAL ISSUES: 0`
- [x] **Bab 9** (*Latha'if al-Isnad*, 7/7 bahasan + `bab.json` + 11 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 10** (*Ma'rifat ar-Ruwat I: Generasi, Kekerabatan, dan Kemiripan Nama*, 10/10 bahasan + `bab.json` + 12 SVG + 1 `.uji`) — `TOTAL ISSUES: 0`
- [x] **Bab 11** (*Ma'rifat ar-Ruwat II: Sebutan, Gelar, Tarikh, Ikhtilath, dan Negeri*, 12/12 bahasan + `bab.json` + 13 SVG + 2 `.uji`) — `TOTAL ISSUES: 0`
- [x] **Bab 12** (*Daftar Sumber, Rujukan Pengarang, dan Penutup Kitab*, 1/1 bahasan + `bab.json` + 2 SVG) — `TOTAL ISSUES: 0`
- [x] **Audit Render Nyata SVG & Build Final 100%**: seluruh **144 SVG** (dari 20 ragam bentuk, termasuk **43 bagan rantai sanad vertikal `.sv-sn-*`**) diaudit dengan `shared/cek_svg_render.py` (Chromium headless) — 10 temuan minor diperbaiki tuntas hingga **`0 / 144` SVG bermasalah**; `cek_mutu.py taisir-mushthalah --semua --lengkap` → **`TOTAL ISSUES: 0`**; build final `dist/Taisir Mushthalah al-Hadits.html` (**3,95 MB**, 1.804 pasangan matan–terjemah 1-ke-1, 274 popup hamisy asli `fn`, 93 kutipan ayat rasm Utsmani, 137 takhrij riwayat, 105 `.hcard`, 26 `.uji`, 424 soal latihan `.qa`, 418 tokoh).

- [x] **Audit Ulang SVG & Tabel (Des 2026)**: seluruh 144 SVG ditinjau mata satu per satu (bukan hanya skrip) + isi 265 tabel (`pp`, `ah`, tabel `ex`) dibaca untuk akurasi.
  - **SVG dirombak/diperbaiki (8)**: 04-011 tangga kesamaran keterputusan (dibuat ulang: anak tangga berjenjang + cara deteksi tiap jenjang), 10-002 tangga keutamaan sahabat (dibuat ulang, tak lagi tumpang-tindih), 08-001 jembatan tahammul–dhabth–ada' (dibuat ulang jadi jembatan Guru → Umat dengan 3 tiang), 09-005 (kurva "sama' langsung" tak lagi menembus kotak), 05-003 (panah tak lagi menabrak teks), 04-006 venn (dua warna berbeda + transparan), 09-003 (kurung sanad dirapikan), 07-003 (lingkaran "4" tanpa makna dibuang).
  - **SVG baru (+5)**: 05-002 `sungai` rantai kitab maudhu'at & anak sungainya, 06-003 `kartu` enam pintu marfu' hukmi, 06-008 `pohon` i'tibar → mutabi' (tammah/qashirah) & syahid (lafzhi/ma'nawi), 07-002 `cermin` ta'dil global vs jarh mufassar, 08-008 `naskah` bahaya lahn (QS. Fathir: 28, rasm Utsmani).
  - **Tabel**: 04-002 baris salah tempat (silsilah emas vs dusta, sudah ada di penjelasan) diganti baris akar sikap salaf (Ibnu Mahdi–Ahmad–Ibnu al-Mubarak, *al-Kifayah*); 00-001 sel "Nama Lain" yang berisi perumpamaan diluruskan.
  - Hasil: **149 SVG, `0 / 149` bermasalah** di `cek_svg_render.py`; `cek_mutu.py taisir-mushthalah --semua --lengkap` → **`TOTAL ISSUES: 0`**; `dist/Taisir Mushthalah al-Hadits.html` 3,97 MB.

## Progres *Ilmu Ushul Fikih* (Syekh 'Abdul Wahhab Khallaf) — 1 Jilid Utuh, 30 Bab, 154 Bahasan (SELESAI 100%)
- [x] **Tahap 1 — Kerangka, Pemecahan Presisi & Infrastruktur CSS**:
  - `shared/style.css` — tambahan gaya kartu `.munazharah` (munazharah mazhab & perbandingan sistem hukum modern) dan `.qaidah-box`, serta penyesuaian `.p-ah .ahs:has(.qayd,.munazharah)`.
  - `kitab/ilmu-ushul-fikih/meta.json` — **1 jilid utuh** (`dist/Ilmu Ushul Fikih.html`), tema cokelat-ambar hangat asli (`#8A4E16` / `#E3AD74`, `--gold: #8C5E14`, `--q: #165C59`), `mfBeforeRk: true`, `krBottom: true`, ejaan baku KBBI (`Syekh`, `mazhab`, `lafal`, `hadis`, `sunah`, `fikih`, `Al-Qur'an`, `taubat`).
  - `kitab/ilmu-ushul-fikih/data.json` + `peta_awal.json` — **5 Bagian · 30 Bab (Bab 0–29) · 154 Bahasan** utuh dari `awal/Ilmu Ushul Fikih - Jilid 1.html` & `Jilid 2.html` (**57.740 kata Arab, 0 kata hilang**, seluruh paragraf Arab ≤ 440 `alat.ar_len`, 6 poin bermatan panjang > 3.200 huruf dipecah tepat di batas gagasan ilmiah: `qiyas-p12` jadi 3 bahasan, `qiyas-p14`, `hukm-p2`, `mafhum-p3`, `haqq-p1`, `naskh-p2` masing-masing jadi 2 bahasan).
  - `kitab/ilmu-ushul-fikih/buku.json` & `tokoh.json` (**328 tokoh** lengkap `ar`, `w`, `ket ≥ 60` huruf lintas seluruh kitab) — Pengantar Kitab 1 jilid utuh + SVG `peta` 4 bagian (`cek_mutu.py ilmu-ushul-fikih buku` → `TOTAL ISSUES: 0`).
- [x] **Ketetapan format baku *Ilmu Ushul Fikih* (disetujui pada tahap perencanaan & review sampel)**:
  - Urutan komponen per bahasan: **Matan & Terjemah 1-ke-1 (`mt`/`tr`, harakat penuh) → Kosakata & Istilah Ushul (`mf`, default terlipat, 3 kolom + `.sr`) → Ringkasan Inti (`rk`) → Takhrij Riwayat (`tk`) → Penjelasan (`ex` + ≥ 1 SVG kreatif 23 katalog; `<p class="ayb">` bersih berterjemah `<p class="ay-tr">`) → Peta Perbandingan Mazhab & Kaidah (`pp`) → Bedah Definisi, Furu' Fikih, & Munazharah Mazhab (`ah`, memakai `.qayd`, `.qiyas`, `.hujjah`, `.munazharah`, `.tarjih`, beserta perbandingan sumber ilmu hadis bila diperlukan) → Penerapan Kekinian, Hukum Indonesia, & Faidah Belajar (`is`, terpisah tegas dari `ah` tanpa pengulangan: `.kasus`, `.munazharah` hukum modern/tradisi lain, `.cards`) → Miskonsepsi (`nt`, `.nb-k`/`.kr` struktur `<div class="k-x">` & `<div class="k-b">`) → Latihan Kasus Singkat (`lt`, `.qa-box`/`details.qa` bertajuk `Uji Pemahaman Kasus`, 2–3 kasus) → Catatan Tahqiq & Rujukan (`kr`, paling bawah)**.
- [x] **Gelombang 1 — Bab 0–5 (47/47 bahasan + 6 `bab.json` — `TOTAL ISSUES: 0`)**:
  - **Bab 0** (*Pembuka: Biografi Penulis dan Pengantar Kitab*, 4/4 bahasan + `bab.json` + 5 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 1** (*Mukadimah: Fikih, Ushul Fikih, dan Sejarahnya*, 10/10 bahasan + `bab.json` + 11 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 2** (*Pengantar Dalil-Dalil Syariat*, 5/5 bahasan + `bab.json` + 6 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 3** (*Dalil Pertama: Al-Qur'an*, 12/12 bahasan + `bab.json` + 13 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 4** (*Dalil Kedua: Sunah*, 8/8 bahasan + `bab.json` + 9 SVG unik, diperkaya perbandingan luas ilmu hadis) — `TOTAL ISSUES: 0`
  - **Bab 5** (*Dalil Ketiga: Ijma'*, 8/8 bahasan + `bab.json` + 9 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Gelombang 2 — Bab 6–13 (33/33 bahasan + 8 `bab.json` — `TOTAL ISSUES: 0`; Bagian 1 Dalil-Dalil Syariat TUNTAS 100%)**:
  - **Bab 6** (*Dalil Keempat: Qiyas*, 17/17 bahasan + `bab.json` + 18 SVG beragam) — `TOTAL ISSUES: 0`
  - **Bab 7** (*Dalil Kelima: Istihsan*, 3/3 bahasan + `bab.json` + 4 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 8** (*Dalil Keenam: Maslahah Mursalah*, 4/4 bahasan + `bab.json` + 5 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 9** (*Dalil Ketujuh: 'Urf*, 2/2 bahasan + `bab.json` + 3 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 10** (*Dalil Kedelapan: Istishhab*, 2/2 bahasan + `bab.json` + 3 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 11** (*Dalil Kesembilan: Syariat Umat Sebelum Kita*, 1/1 bahasan + `bab.json` + 2 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 12** (*Dalil Kesepuluh: Mazhab Sahabat*, 1/1 bahasan + `bab.json` + 2 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 13** (*Pengantar Hukum Syar'i dan Al-Hakim*, 3/3 bahasan + `bab.json` + 4 SVG unik) — `TOTAL ISSUES: 0`
- [x] **Gelombang 3–4 — Bab 14–29 (74/74 bahasan + 16 `bab.json` — `TOTAL ISSUES: 0`; Bagian 2 Hukum Syar'i, Bagian 3 Kaidah Kebahasaan, dan Bagian 4 Kaidah Tasyri'iyyah TUNTAS 100%)**:
  - **Bab 14** (*Al-Hukm (1): Definisi dan Hukum Taklifi*, 9/9 bahasan + `bab.json` + 10 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 15** (*Al-Hukm (2): Hukum Wadh'i*, 5/5 bahasan + `bab.json` + 6 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 16** (*Al-Mahkum Fih (Perbuatan yang Dibebani Hukum)*, 3/3 bahasan + `bab.json` + 4 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 17** (*Al-Mahkum 'Alaih dan Ahliyyah*, 3/3 bahasan + `bab.json` + 4 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 18** (*Kaidah 1: Empat Cara Penunjukan Lafal (Dalalah)*, 6/6 bahasan + `bab.json` + 7 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 19** (*Kaidah 2: Mafhum Muwafaqah dan Mafhum Mukhalafah*, 5/5 bahasan + `bab.json` + 6 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 20** (*Kaidah 3: Lafal yang Jelas dan Tingkatannya*, 5/5 bahasan + `bab.json` + 6 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 21** (*Kaidah 4: Lafal yang Samar dan Tingkatannya*, 4/4 bahasan + `bab.json` + 5 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 22** (*Kaidah 5: Lafal Musytarak (Bermakna Ganda)*, 3/3 bahasan + `bab.json` + 4 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 23** (*Kaidah 6: Lafal 'Am (Umum) dan Takhshish*, 5/5 bahasan + `bab.json` + 6 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 24** (*Kaidah 7: Lafal Khash, Mutlak-Muqayyad, Amr, dan Nahy*, 4/4 bahasan + `bab.json` + 5 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 25** (*Kaidah 1: Tujuan Umum Pensyariatan (Maqashid Syariah)*, 7/7 bahasan + `bab.json` + 8 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 26** (*Kaidah 2: Hak Allah dan Hak Mukallaf*, 4/4 bahasan + `bab.json` + 5 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 27** (*Kaidah 3: Ruang Ijtihad dan Syarat Mujtahid*, 4/4 bahasan + `bab.json` + 5 SVG unik) — `TOTAL ISSUES: 0`
  - **Bab 28** (*Kaidah 4: Nasakh (Penghapusan Hukum)*, 4/4 bahasan + `bab.json` + 5 SVG unik, diperkaya ilmu *nasikh-mansukh al-hadits*) — `TOTAL ISSUES: 0`
  - **Bab 29** (*Kaidah 5: Ta'arudh, Tarjih, dan Penutup Kitab*, 3/3 bahasan + `bab.json` + 4 SVG unik, diperkaya ilmu *mukhtalif al-hadits*) — `TOTAL ISSUES: 0`
- [x] **Audit Render Nyata SVG (Chromium `shared/cek_svg_render.py`)**: seluruh **185 SVG** (dari **17 ragam bentuk unik, 0% `alur`**) diaudit render nyata di Chromium + font asli Figtree/Scheherazade New; 15 temuan minor (`02-003`, `03-010`, `06-007`, `08-003`, `14-004`, `14-008`, `15-003`, `18-001`, `19-005`, `20-004`, `21-004`, `23-004`, `23-005`, `25-005`, `28-002`) diperbaiki tuntas hingga **`0 / 185` SVG bermasalah**.
- [x] **Audit Mutu Visual & Tabel (Des 2026, Claude)**: seluruh 185 SVG ditinjau mata satu per satu (lembar kontak render Chromium) di luar cek otomatis:
  - **16 neraca `timbangan` didesain ulang** (tiang berornamen, lengan tebal, rantai, piring, alas bertingkat; isi teks & arah condong asli dipertahankan): `01-008`, `02-004`, `03-003`, `05-008`, `06-002`, `06-014`, `07-001`, `08-004`, `13-002`, `15-004`, `19-003`, `21-002`, `22-003`, `23-002`, `25-006`, `26-003` (neraca ganda).
  - **Dibuat ulang** karena bentuk tak bermakna/berantakan: `01-001` (jembatan fikih), `01-003` (tangga silogisme + cabang qarinah), `03-006` (jembatan putus tantangan i'jaz), `18-001` (jembatan kaidah bahasa + tiga pilar), `23-005` (sungai keumuman lafal), `25-002` (piramida maqashid + uji "jika hilang"), `25-003` (perisai lima dharuriyyat tanpa elips bertumpuk), pohon Bab 29 (tangga ta'arudh + baris urutan antarmazhab), peta `buku.json` (hierarki 4 bagian diperbaiki).
  - **Diperbaiki**: `01-004` (titik nyasar), `11-001` & `19-001` (irisan Venn tertutup → transparan), `18-002` (panah bersilang), `21-003` (teks mepet tepi), `22-002` (garis putus menembus kotak).
  - **20 SVG kedua** untuk bahasan berpenjelasan panjang (≥ 6.100 huruf) di bagian yang belum tervisualkan: `01-001`, `01-003`, `03-001` (naskah mushaf), `04-001`, `06-002`, `06-009`, `06-015`, `08-002`, `14-006`, `14-009`, `19-002`, `19-004`, `20-003` (bagan waris Gharrawain), `20-004`, `21-002`, `22-002`, `26-002`, `27-004`, `28-001`, `28-004`; ragam bentuk bertambah (`naskah`, `gunung`, `siklus`, `kartu`, `simpul`).
  - **Tabel `pp`**: 154 tabel lolos audit struktur (tanpa sel kosong/kolom pincang); ditambah baris sikap mazhab pada `08-001` (Malikiyah–Hanabilah, Syafi'iyah–Hanafiyah, Zhahiriyah atas maslahah mursalah) dan `10-001` (tiga pendapat hukum asal sebelum datang syariat) agar ciri khas perbandingan mazhab utuh.
  - Hasil: **205 SVG**, `cek_svg_render.py` → **`0 / 205` bermasalah**, `cek_mutu.py --semua --lengkap` → **`TOTAL ISSUES: 0`**, `dist/Ilmu Ushul Fikih.html` **6,58 MB**.
- [x] **Build final 100% (1 Jilid Utuh, Bab 0–29)**: `dist/Ilmu Ushul Fikih.html` (**6,51 MB**, < 10 MB; 5 bagian, 30/30 bab, **154/154 bahasan**, 57.740 kata Arab matan utuh 100%, 562 kutipan ayat rasm Utsmani terverifikasi [292 ayat unik], 395 takhrij riwayat jujur + perbandingan sumber ilmu hadis, 458 studi kasus interaktif `.qa`, 1.238 entri kosakata `mf`, 328 tokoh, 185 SVG kreatif dari 17 ragam bentuk `0/185` bermasalah, `cek_mutu.py ilmu-ushul-fikih --semua --lengkap` → **`TOTAL ISSUES: 0`**).

## Progres *Ta'lim al-Muta'allim* (Syekh Burhanuddin az-Zarnuji) — 1 Jilid Utuh, 15 Bab, 78 Bahasan (SELESAI 100%)
- [x] **Tahap 1 — Kerangka, Ekstraksi Matan Utuh & Infrastruktur Khusus Adab/Pedagogi**:
  - Pencarian syarah digital (OpenITI 2025 14.154 naskah, Shamela, KetabOnline, Turath.io): teks ketikan *Syarah Ibrahim bin Isma'il* belum tersedia di OpenITI/Shamela (hanya PDF pindaian), sehingga matan memakai naskah berharakat penuh yang telah ditashih dari `awal/Ta'lim al-Muta'allim.html`, sementara faedah *Syarah Ibrahim bin Isma'il* & kitab adab salaf (*Ihya'*, *Tadzkirat as-Sami'*, *al-Majmu'*, *al-Faqih wa al-Mutafaqqih*) dirujuk pada syarah, `ah`, dan `kr`.
  - `shared/style.css` — penambahan gaya bait syair 2 kolom berpasangan 1-ke-1 (`.pair-ar p.sy-b` & `.pair-tr p.bait`), kartu khas **Jembatan Pedagogi** (`.jembatan` bernuansa `--plum` / `--plum-bg` khas `awal/`), serta perbaikan wrap tajuk `.rubu-h` dan `.kit-h .kar` pasca-review tampilan.
  - `shared/cek_mutu.py` — dukungan per-kitab `allowJargon` di `meta.json` (khusus `talim-al-mutaallim` mengizinkan istilah *pedagogi* yang selalu dijelaskan maknanya secara langsung agar pembaca tidak perlu membuka kamus).
  - `kitab/talim-al-mutaallim/meta.json` — tema Biru Lapis klasik (`#244B7A` / `#8AB4E8`, `--plum: #5B4A8B` / `#C3B5F0`), `mfBeforeRk: true`, `krBottom: true`, `allowJargon: ["pedagogi"]`, label disiplin adab & pedagogi lengkap.
  - `kitab/talim-al-mutaallim/data.json` — **6 Bagian (Pembuka, 4 Klaster Fasal, Penutup) · 15 Bab (Bab 0–14) · 78 Bahasan** utuh (**8.398 kata Arab, 0 kata hilang**, seluruh paragraf Arab ≤ 424 `alat.ar_len`, 58 blok syair / 130 bait berpasangan 1-ke-1 `.sy-b` ↔ `.bait`, seluruh `orig_ex_len` terkunci dari `awal/`).
  - `kitab/talim-al-mutaallim/buku.json` & `tokoh.json` (**154 tokoh** lintas seluruh kitab) — Pengantar Kitab lengkap menyerap 7 bagian pengantar `awal/` (biografi, jejak Nusantara, sikap terhadap riwayat & *tajribah*, tabel padanan pedagogi modern, dan catatan tashih) + SVG `peta` 4 Klaster 13 Fasal (`TOTAL ISSUES: 0`).
- [x] **Ketetapan format baku *Ta'lim al-Muta'allim* (disetujui pada tahap perencanaan & review sampel)**:
  - Urutan komponen per bahasan: **Matan & Terjemah 1-ke-1 (`mt`/`tr`, harakat lengkap + syair 2 kolom `.sy-b`/`.bait`) → Kosakata & Istilah Adab (`mf`, default terlipat, 3 kolom + `.sr`) → Ringkasan Inti (`rk`) → Takhrij Riwayat (`tk`, jujur) → Penjelasan (`ex` + ≥ 1 SVG kreatif 23 katalog) → Peta Adab dan Amal Praktis (`pp`, tidak di-skip) → Dalil Wahyu, Perkataan Salaf, dan Khazanah Kitab Adab (`ah`, `<p class="ayb">` + `<p class="ay-tr">`) → Jembatan Pedagogi Modern dan Penerapan Kekinian (`is`, kartu `.jembatan` menjelaskan setiap istilah pedagogi modern secara lugas + `.kasus`) → Miskonsepsi (`nt`, `.nb-k`/`.kr` dengan `<h5>` hanya di tajuk atas) → Refleksi dan Studi Kasus Singkat (`lt`, `.qa-box`/`details.qa`, 2–3 kasus) → Catatan Tahqiq, *Tajribah*, dan Rujukan (`kr`, paling bawah)**.
- [x] **Bab 0** (*Mukadimah: Mengapa Banyak Penuntut Ilmu Gagal Sampai*, 3/3 bahasan + `bab.json` + 4 SVG: `peta`, `sungai`, `jembatan`, `radial`) — `TOTAL ISSUES: 0`
- [x] **Bab 1** (*Fasal 1 · Hakikat Ilmu, Fikih, dan Keutamaannya*, 7/7 bahasan + `bab.json` + 8 SVG: `pohon`, `lingkaran`, `cermin`, `tangga`, `spektrum`, `perisai`, `timbangan`, `piramida`) — `TOTAL ISSUES: 0`
- [x] **Bab 2** (*Fasal 2 · Niat dalam Menuntut Ilmu*, 6/6 bahasan + `bab.json` + 7 SVG: `pohon`, `radial`, `matriks`, `timbangan`, `perisai`, `jembatan`, `spektrum`) — `TOTAL ISSUES: 0`
- [x] **Bab 3** (*Fasal 3 · Memilih Ilmu, Guru, Teman, dan Keteguhan*, 7/7 bahasan + `bab.json` + 8 SVG: `peta`, `piramida`, `venn`, `matriks`, `timeline`, `jembatan`, `radial`, `timbangan`) — `TOTAL ISSUES: 0`
- [x] **Bab 4** (*Fasal 4 · Memuliakan Ilmu dan Ahlinya*, 9/9 bahasan + `bab.json` + 10 SVG: `pohon`, `perisai`, `siklus`, `radial`, `kartu`, `piramida`, `naskah`, `cermin`, `jembatan`, `sungai`) — `TOTAL ISSUES: 0`
- [x] **Bab 5** (*Fasal 5 · Kesungguhan, Ketekunan, dan Cita-Cita Tinggi*, 9/9 bahasan + `bab.json` + 10 SVG: `tangga`, `piramida`, `timbangan`, `lingkaran`, `gelombang`, `matriks`, `gunung`, `perisai`, `cermin`, `spektrum`) — `TOTAL ISSUES: 0`
- [x] **Bab 6** (*Fasal 6 · Permulaan, Kadar, dan Urutan Pelajaran*, 10/10 bahasan + `bab.json` + 11 SVG: `sungai`, `timbangan`, `tangga`, `piramida`, `siklus`, `venn`, `radial`, `simpul`, `perisai`, `cermin`, `gelombang`) — `TOTAL ISSUES: 0`
- [x] **Bab 7** (*Fasal 7 · Tawakal dalam Menuntut Ilmu*, 4/4 bahasan + `bab.json` + 5 SVG: `sungai`, `timbangan`, `cermin`, `gunung`, `timeline`) — `TOTAL ISSUES: 0`
- [x] **Bab 8** (*Fasal 8 · Waktu Menuntut Ilmu*, 2/2 bahasan + `bab.json` + 3 SVG: `timeline`, `tangga`, `siklus`) — `TOTAL ISSUES: 0`
- [x] **Bab 9** (*Fasal 9 · Kasih Sayang dan Nasihat*, 3/3 bahasan + `bab.json` + 4 SVG: `radial`, `jembatan`, `perisai`, `spektrum`) — `TOTAL ISSUES: 0`
- [x] **Bab 10** (*Fasal 10 · Memetik Faedah dan Menyerap Adab*, 3/3 bahasan + `bab.json` + 4 SVG: `peta`, `piramida`, `gelombang`, `venn`) — `TOTAL ISSUES: 0`
- [x] **Bab 11** (*Fasal 11 · Wara' dalam Menuntut Ilmu*, 4/4 bahasan + `bab.json` + 5 SVG: `pohon`, `tangga`, `perisai`, `lingkaran`, `piramida`) — `TOTAL ISSUES: 0`
- [x] **Bab 12** (*Fasal 12 · Penguat Hafalan dan Penyebab Lupa*, 5/5 bahasan + `bab.json` + 6 SVG: `sungai`, `venn`, `cermin`, `timbangan`, `gelombang`, `spektrum`) — `TOTAL ISSUES: 0`
- [x] **Bab 13** (*Fasal 13 · Rezeki dan Umur*, 5/5 bahasan + `bab.json` + 6 SVG: `radial`, `timbangan`, `perisai`, `gunung`, `siklus`, `jembatan`) — `TOTAL ISSUES: 0`
- [x] **Bab 14** (*Khatimah · Doa Penutup dan Peta Penerapan Ta'lim*, 1/1 bahasan + `bab.json` menyerap 4 bagian Khatimah `awal/`: Benang Merah 13 Fasal, *Ta'lim* & Pembelajaran Mendalam / Kurikulum Berbasis Cinta, Peta Penerapan Guru–Santri–Orang Tua–Lembaga, dan Rujukan Utama + 2 SVG: `peta`, `lingkaran`) — `TOTAL ISSUES: 0`
- [x] **Audit SVG Render Nyata (Chromium `shared/cek_svg_render.py`)**: seluruh **94 SVG** dari **21 ragam bentuk unik (0% `alur`)** diaudit render nyata; awalnya 16 SVG terdeteksi bermasalah (piramida 3-titik/trapesium sempit di `01-007`, `03-001`, `04-005`, `05-001`, `10-001`; garis/panah melintas teks di `02-006`, `03-005`, `04-008`, `04-009`; perisai tepi sempit di `05-007`, `06-008`, `09-002`, `11-002`; tumpah ringan di `06-001`, `07/bab`, `12-001`) → seluruh 16 SVG dirapikan & ditinjau visual → hasil akhir **`0 / 94` SVG bermasalah**.
- [x] **Build final 100% (Bab 0–14)**: `dist/Ta'lim al-Muta'allim.html` (**2,40 MB**, < 10 MB; 6 bagian, 15/15 bab, **78/78 bahasan**, 386 pasangan matan–terjemah 1-ke-1, 130 bait syair 2 kolom `.sy-b` ↔ `.bait`, 231 kutipan ayat rasm Utsmani terverifikasi, 105 takhrij riwayat jujur, 78 kartu `.jembatan` Jembatan Pedagogi, 207 studi kasus reflektif `.qa`, 154 tokoh, 94 SVG kreatif dari 21 ragam bentuk `0/94` bermasalah, `cek_mutu.py talim-al-mutaallim --semua --lengkap` → **`TOTAL ISSUES: 0`**).
- [x] **Audit SVG & Tabel Tahap 2 (Des 2026, tinjauan mata per PNG)**:
  - **8 SVG `timbangan` dibangun ulang** dengan neraca utuh (tiang, alas, jarum, tali, piring) + kutipan matan Arab berharakat & label Arab tiap piring: 01-006, 02-003, 03-007, 05-002, 06-001, 07-001, 12-003, 13-001.
  - **5 SVG `siklus`/`lingkaran` dibangun ulang** dengan busur berpanah searah yang benar-benar menyambung antar-simpul: 04-002, 06-004 (+ cabang Kitman), 08-002, 13-004, 14-001.
  - **11 SVG dibuat ulang** karena tumpang-tindih/berantakan: 00-001 (sungai sanad + kutipan *yanabi'il-'ulum*), 00-002 (jembatan kokoh vs jembatan putus), 01-003 & 11-001 (tangga tanpa tumpuk + kutipan matan), 05-004 & 06-010 (grafik bersih, legenda di luar kurva), 05-006 (gunung + jalur + hadits *ma'aliyal-umur*), 06-002 (dua panel tadrij vs beban besar), 09-001 (jembatan + kaidah *al-jaza' min jinsil-'amal*), B12 (dua arus bermuara), B13 (radial rapi).
  - **4 SVG dibersihkan dari hiasan tanpa makna** (lingkaran/“+” penambal cek `SVG KAKU`) diganti elemen bermakna: 02-002 panah sumbu ketaatan, 03-003 lencana nilai 1/½/½/0, 04-004 benang merah kisah, 05-005 panah sumbu himmah–jidd; ASCII `->` diganti `→`.
  - **12 tabel baru** di `ex`: 01-007, 02-002, 02-003, 04-005, 05-004, 05-008, 06-004, 08-002, 11-002, 11-004, 12-004, 13-001.
  - `shared/style.css`: tabel ≥ 4 kolom di layar ≤ 600 px kini bergeser mendatar (min-width 580 px) agar tidak sesak.
  - Hasil: `cek_svg_render.py` **0/94** bermasalah, `cek_mutu.py --semua --lengkap` **TOTAL ISSUES: 0**, `dist/Ta'lim al-Muta'allim.html` 2,46 MB.

## Progres *Risalah al-Mu'awanah* (Imam 'Abdullah bin 'Alawi al-Haddad) — 1 Jilid Utuh, 35 Bab, 104 Bahasan (SELESAI 100%)
- [x] **Tahap 1 — Kerangka Presisi & Infrastruktur CSS Tasawuf–Adab**:
  - `shared/style.css` — penambahan komponen `.amal-box` (kartu panduan amalan harian & cermin muhasabah), `.ulama-box` (kartu pandangan ulama salaf & perbandingan kitab tasawuf/fikih), serta `.qa-box.muhasabah` (label *"Cermin & Panduan Imam al-Haddad"*).
  - `kitab/risalah-al-muawanah/meta.json` — **1 jilid utuh** (`dist/Risalah al-Mu'awanah.html`), tema merah anggur/burgundy asli (`#7D3244` / `#E098A9`, `--gold: #9A6216`, `--q: #1F5C42`), `mfBeforeRk: true`, `krBottom: true`, label disiplin akhlak & tasawuf lengkap.
  - `kitab/risalah-al-muawanah/data.json` + `peta_awal.json` — **8 Bagian · 35 Bab (Mukadimah + 33 Fasal *wa 'alaika* + Khatimah) · 104 Bahasan** (2–6 bahasan per bab, 0 bab 1-bahasan; seluruh **255/255 potongan matan** dan **92/92 catatan *Tashih Naskah* Dar al-Hawi** tertangkap utuh; **25.344 kata Arab, 0 kata hilang**; seluruh paragraf Arab berharakat lengkap ≤ 430 `alat.ar_len`; `orig_ex_len` terkunci anti-turun-mutu dari syarah asli `awal/` dengan rentang 2.175–9.331 huruf per bahasan).
  - `kitab/risalah-al-muawanah/buku.json` & `tokoh.json` (**293 tokoh** lintas seluruh kitab, digabung via `gabung_tokoh.py`) — Pengantar Kitab (menyerap `sampul`, `peta-risalah`, biografi Imam al-Haddad 1044–1132 H, dan QS al-Ma'idah: 2) + SVG kreatif `pohon` (*Dari Akar Yakin Menuju Buah Ridha*) — `TOTAL ISSUES: 0`.
- [x] **Ketetapan format baku *Risalah al-Mu'awanah* (disetujui pada tahap perencanaan & review sampel)**:
  - Urutan komponen per bahasan: **Matan & Terjemah 1-ke-1 (`mt`/`tr`, harakat lengkap cetakan Dar al-Hawi, matan bersih tanpa angka catatan kaki) → Kosakata & Istilah Suluk (`mf`, default terlipat, 3 kolom + `.sr`) → Ringkasan Inti (`rk`) → Takhrij Riwayat (`tk`, jujur & beradab membedakan shahih, dha'if dalam *fadha'il al-a'mal*, ucapan salaf, dan hikmah nabi terdahulu) → Penjelasan (`ex` + ≥ 1 SVG kreatif 23 katalog; `<p class="ayb">` bersih berterjemah `<p class="ay-tr">`) → Peta Adab, Amal, dan Tingkatan (`pp`) → Dalil Wahyu, Perkataan Salaf, dan Pandangan Ulama (`ah`, memakai `.ulama-box`, `.kisah`, `.hujjah`) → Penerapan Kekinian, Amalan Praktis, dan Muhasabah (`is`, `.kasus` kekinian + `.amal-box` panduan amalan harian & muhasabah + `.cards` buah amal) → Miskonsepsi dan Pelurusannya (`nt`, `.nb-k`/`.kr`) → Muhasabah dan Situasi Nyata (`lt`, `.qa-box.muhasabah`/`details.qa`, 3 skenario keseharian) → Catatan Tahqiq, Naskah, dan Rujukan (`kr`, paling bawah, menyerap seluruh 92 *Tashih Naskah* Dar al-Hawi & membersihkan 100% seluruh 165 tanda draf `[perlu dicek]`)**.
- [x] **Pembuka & Bagian I · Fondasi Hati (Bab 0–4)** — 16/16 bahasan + 5 `bab.json` — `TOTAL ISSUES: 0`:
  - **Bab 0** (*Mukadimah: Sebab Penulisan dan Rahasia "Wa 'Alaika"*, 4/4 bahasan), **Bab 1** (*Yakin*, 4/4), **Bab 2** (*Niat & Ikhlas*, 3/3), **Bab 3** (*Muraqabah*, 3/3), **Bab 4** (*Memperbaiki Batin/Sarirah*, 2/2).
- [x] **Bagian II · Memakmurkan Waktu dengan Wirid (Bab 5–9)** — 16/16 bahasan + 5 `bab.json` — `TOTAL ISSUES: 0`:
  - **Bab 5** (*Wirid & Shalat Sunnah*, 5/5), **Bab 6** (*Tilawah Al-Qur'an*, 2/2), **Bab 7** (*Ilmu Bermanfaat*, 2/2), **Bab 8** (*Dzikir & Shalawat*, 3/3), **Bab 9** (*Tafakur*, 4/4).
- [x] **Bagian III · Pilar Agama dan Adab (Bab 10–14)** — 17/17 bahasan + 5 `bab.json` — `TOTAL ISSUES: 0`:
  - **Bab 10** (*Al-Qur'an & Sunnah*, 3/3), **Bab 11** (*Akidah Ahlussunnah*, 2/2), **Bab 12** (*Fardhu, Haram & Nawafil*, 3/3), **Bab 13** (*Bersih Lahir & Batin*, 3/3), **Bab 14** (*Adab-Adab Sunnah Keseharian*, 6/6).
- [x] **Bagian IV · Ibadah-Ibadah Pokok (Bab 15–20)** — 16/16 bahasan + 6 `bab.json` — `TOTAL ISSUES: 0`:
  - **Bab 15** (*Masjid & I'tikaf*, 2/2), **Bab 16** (*Awal Waktu & Khusyuk*, 2/2), **Bab 17** (*Berjamaah, Shaf & Jumat*, 3/3), **Bab 18** (*Zakat & Sedekah*, 3/3), **Bab 19** (*Ramadhan & Puasa*, 3/3), **Bab 20** (*Haji, Umrah, Istikharah & Sumpah*, 3/3).
- [x] **Bagian V · Hidup Bersama Sesama (Bab 21–26)** — 18/18 bahasan + 6 `bab.json` — `TOTAL ISSUES: 0`:
  - **Bab 21** (*Wara'*, 3/3), **Bab 22** (*Amar Makruf Nahi Mungkar*, 3/3), **Bab 23** (*Adil & Birrul Walidain*, 3/3), **Bab 24** (*Cinta-Benci karena Allah & Ukhuwah*, 4/4), **Bab 25** (*Nasihat, Amanah, Jujur & Tawadhu'*, 3/3), **Bab 26** (*Salam & Hak Sesama Muslim*, 2/2).
- [x] **Bagian VI · Maqam-Maqam Hati & Penutup (Bab 27–34)** — 21/21 bahasan + 8 `bab.json` — `TOTAL ISSUES: 0`:
  - **Bab 27** (*Taubat, Takut & Harap*, 3/3), **Bab 28** (*Sabar*, 3/3), **Bab 29** (*Syukur*, 2/2), **Bab 30** (*Zuhud*, 2/2), **Bab 31** (*Tawakal*, 2/2), **Bab 32** (*Mahabbah*, 2/2), **Bab 33** (*Ridha*, 3/3), **Bab 34** (*Khatimah: Wasiat-Wasiat Ilahiyah & Penutup Kitab*, 4/4).
- [x] **Audit SVG Render Nyata (Chromium `shared/cek_svg_render.py`)**: seluruh **141 SVG** dari **18 ragam bentuk unik (0% `alur`)** diaudit render nyata; 27 SVG yang terdeteksi minor (`TUMPAH-POLI`, `TUMPAH`, `PANAH`) seluruhnya diperbaiki dan ditinjau visual → hasil akhir **`0 / 141` SVG bermasalah**.
- [x] **Build final 100% (Bab 0–34)**: `dist/Risalah al-Mu'awanah.html` (**4,81 MB**, < 10 MB; 8 bagian, 35/35 bab, **104/104 bahasan**, 701 pasangan matan–terjemah 1-ke-1, 377 kutipan ayat rasm Utsmani terverifikasi, 678 takhrij riwayat jujur, 104 kartu `.amal-box`, 110 kartu `.ulama-box`, 312 skenario muhasabah `.qa`, 312 pelurusan miskonsepsi `.kr`, 293 tokoh, 141 SVG kreatif dari 18 ragam bentuk `0/141` bermasalah, 0 sisa `[perlu dicek]`, `cek_mutu.py risalah-al-muawanah --semua --lengkap` → **`TOTAL ISSUES: 0`**).
- [x] **Audit SVG & Tabel (Des 2026)** — tinjauan mata atas 141 SVG (render Chromium) + seluruh tabel:
  - **Dibuat ulang dengan bentuk baru (7 SVG, mengurangi `timbangan` 19 → 14)**: 04-002 (timbangan rusak → `spektrum` meteran sepi–ramai), 14-001 (jembatan berantakan → `venn` basmalah–niat–adab sunnah), 14-005 (timbangan → `spektrum` takaran perut ⅓–⅓–⅓), 23-002 (timbangan, alas tertimpa → `matriks` hak pribadi/hak Allah × 'adl-fadhl/jabbar-ghisy), 24-003 (timbangan → `kartu` uji syafaat & pemberian), 25-003 (timbangan → `gelombang` tawadhu' diangkat, kibr dijatuhkan), pohon Bab 18 (sungai semrawut → `pohon` akar zakat, pagar amanah, buah sedekah).
  - **Digambar ulang dalam bentuk yang sama (7 SVG)**: 14-004 (`siklus`: kepala panah melayang → cincin putar sejati), 15-002 (`gelombang` menembus elips), 34-002 (`jembatan` garis bersilangan), pohon Bab 2 & Bab 24 (`sungai` simpul menumpuk di aliran), pohon Bab 12 (elips cabang saling tumpuk).
  - **Diperbaiki**: jari-jari radial Bab 11 kini menyentuh elips, garis ekor & lingkaran hiasan "٢٠" dibuang (Bab 0, 10, 20), panah 30-002 kini lurus menuju perisai, elips 05-005 tidak lagi dilalui panah, palang penghenti 11-002, tanda "<" nyasar di 24-001, alas 21-003, singkatan "krn" di 02-003.
  - **Ditambah 35 tabel "Rujukan Induk & Penulis | Titik Temu"** di Catatan Perbandingan tiap bab (diringkas dari paragraf yang sudah ada, tanpa klaim baru), ditutup baris kekhasan *Risalah al-Mu'awanah*. Tabel `pp`/`mf` (208) lolos cek struktur (0 kolom timpang, 0 sel kosong).
  - `shared/cek_svg_render.py` kini menerima env `CHROME=<path>` bila Chromium Playwright tak terpasang.
  - Hasil: `TOTAL ISSUES: 0`, render `0 / 141` SVG bermasalah (20 ragam bentuk), `dist/Risalah al-Mu'awanah.html` 4,85 MB.


## Progres *As-Sullam al-Munawraq (Syarah Īḍāḥ al-Mubham)* — 18 Bab, 38 Bahasan (SELESAI 100%)
- [x] **Tahap 1 — Kerangka, Sumber Syarah Resmi, & Infrastruktur**:
  - Sumber syarah resmi OpenITI: `OpenITI/RAWrabica030000/Sham30K0041069` (*Īḍāḥ al-Mubham min Ma'ānī as-Sullam* karya Syaikhul Azhar Imam Ahmad ad-Damanhuri, w. 1192 H; 40 hlm., 39.902 huruf Arab utuh, pasangan kembar *Al-Jauhar al-Maknun* + *Hilyat al-Lubb al-Mashun*).
  - Pemolesan infrastruktur bersama mundur-kompatibel: `shared/template.html` (dukungan `BUKU.glosarium` di ujung bawah Daftar Isi, terindeks di pencarian), `shared/style.css` (desain ulang kartu `.qiyas` lebar penuh berheader `.q-h`, lencana `.q-tag ok`/`bad`, grid premis 2-kolom `.q-m`/`.q-t`, serta garis natijah `.q-n`/`.q-bad`), dan `shared/cek_mutu.py` (cek HTML/ayat/tokoh untuk `buku.glosarium`).
  - `kitab/sullam-al-munawroq/meta.json` — tema biru baja/langit akal asli (`#2B5B78` / `#85B8D9`, `--gold: #8C5E14`, `--q: #165C59`), `spBeforeMt: true`, `mfBeforeRk: true`, `krBottom: true`, `pp` aktif (*Peta Klasifikasi & Rumus*).
  - `kitab/sullam-al-munawroq/data.json` + `peta_awal.json` — **5 Bagian · 18 Bab (Bab 0–17) · 38 Bahasan** (142/142 bait utuh dalam `.bait-card`, 100% *Īḍāḥ al-Mubham* terpetakan presisi, `orig_ex_len` dikunci tanpa kotak pemrograman sesuai ketetapan perencanaan).
  - `kitab/sullam-al-munawroq/buku.json` & `tokoh.json` (**74 tokoh** lengkap `ar`, `w`, `ket ≥ 60`) — Pengantar lengkap (*Mabadi' 'Asyarah* + nazham ash-Shabban + biografi al-Akhdari & ad-Damanhuri), SVG kreatif `peta` seluruh kitab, serta **Lampiran Glosarium 55 Istilah Mantiq & Daftar 14 Sesat Pikir (*Mughalathah*)** di bawah Daftar Isi (`TOTAL ISSUES: 0`).
- [x] **Ketetapan format baku *As-Sullam al-Munawraq* (disetujui & dipoles pasca-review sampel)**:
  - Urutan komponen per bahasan: **Bait Nazham (`bt`, `.bait-card` 1-ke-1) → Susunan Prosa & I'rab Bait (`sp`, terlipat `<details class="susunan-d">` berisi `.taqdir` & `.irab-card`) → Syarah *Idhah al-Mubham* & Terjemah (`mt`/`tr`, `.pairs` 1-ke-1, harakat penuh, tiap `<p>` ≤ 450 huruf) → Kosakata & Istilah Mantiq (`mf`, terlipat, 3 kolom + `.sr`) → Ringkasan Inti (`rk`) → Takhrij Riwayat (`tk`, jujur) → Penjelasan (`ex` + 1–2 SVG kreatif 23 katalog) → Peta Klasifikasi & Rumus (`pp`) → Bedah Definisi, Qiyas & Ulama (`ah`, `.qayd`, kartu `.qiyas` lebar penuh + `.q-bad`, `.hujjah`) → Penerapan Fikih, Ushul, Akidah & Nalar (`is`, lebar penuh `<h4>` + ayat `<p class="ayb">` lega + `.kasus`, tanpa analogi pemrograman) → Miskonsepsi & Sesat Pikir (`nt`, dua seksi baku `.nb.nb-k`/`.kr` termasuk *logical fallacies* relevan) → Latihan Uji Nalar (`lt`, `.qa-box`/`details.qa`) → Catatan Tahqiq & Rujukan (`kr`, paling bawah)**.
- [x] **Bagian I (Bab 0–2)** — 7/7 bahasan + 3 `bab.json` + 17 SVG (`0/17` bermasalah) — `TOTAL ISSUES: 0`:
  - **Bab 0** (*Mukadimah: Pujian, Shalawat, dan Kedudukan Mantiq*, Bait 1–14, 4/4 bahasan + 9 SVG)
  - **Bab 1** (*Fasal: Hukum Mempelajari Ilmu Mantiq*, Bait 15–18, 1/1 bahasan + 3 SVG)
  - **Bab 2** (*Jenis-Jenis Ilmu yang Baharu: Tashawwur–Tashdiq, Dharuri–Nazhari, Qaul Syarih & Hujjah*, Bait 19–23, 2/2 bahasan + 5 SVG)
- [x] **Bagian II (Bab 3–7)** — 8/8 bahasan + 5 `bab.json` + 21 SVG (`0/21` bermasalah) — `TOTAL ISSUES: 0`:
  - **Bab 3** (*Jenis-Jenis Dalalah Wadh'iyyah*, Bait 24–25, 1/1 bahasan + 3 SVG)
  - **Bab 4** (*Pembahasan Lafaz, Kulli, dan Lima Kulliyyat*, Bait 26–33, 2/2 bahasan + 5 SVG)
  - **Bab 5** (*Hubungan Lafaz dengan Makna serta Khabar dan Thalab*, Bait 34–37, 2/2 bahasan + 5 SVG)
  - **Bab 6** (*Kull, Kulliyyah, Juz', dan Juz'iyyah*, Bait 38–39, 1/1 bahasan + 3 SVG, termasuk *Fallacy of Composition & Division*)
  - **Bab 7** (*Al-Mu'arrifat: Definisi dan Syarat-Syaratnya*, Bait 40–49, 2/2 bahasan + 5 SVG)
- [x] **Bagian III (Bab 8–10)** — 5/5 bahasan + 3 `bab.json` + 13 SVG (`0/13` bermasalah) — `TOTAL ISSUES: 0`:
  - **Bab 8** (*Qadhiyyah dan Pembagiannya: Hamliyyah & Syarthiyyah*, Bait 50–61, 3/3 bahasan + 7 SVG, termasuk *False Dilemma*)
  - **Bab 9** (*Fasal: At-Tanaqudh / Kontradiksi*, Bait 62–66, 1/1 bahasan + 3 SVG, termasuk *Wihdat Tsaman* & *Straw Man*)
  - **Bab 10** (*Fasal: Al-'Aks al-Mustawi / Konversi*, Bait 67–70, 1/1 bahasan + 3 SVG, termasuk *Illicit Conversion*)
- [x] **Bagian IV (Bab 11–14)** — 10/10 bahasan + 4 `bab.json` + 24 SVG (`0/24` bermasalah) — `TOTAL ISSUES: 0`:
  - **Bab 11** (*Al-Qiyas dan Susunan Premisnya*, Bait 71–79, 2/2 bahasan + 5 SVG)
  - **Bab 12** (*Fasal: Empat Syakal dan Sembilan Belas Dharb*, Bait 80–97, 4/4 bahasan + 9 SVG, termasuk tabel lengkap 19 Dharb *Barbara–Fresison* & nazham 9 bait ad-Damanhuri)
  - **Bab 13** (*Fasal: Qiyas Istitsna'i*, Bait 98–104, 2/2 bahasan + 5 SVG, *Modus Ponens/Tollens*, *Affirming Consequent*, *Denying Antecedent*)
  - **Bab 14** (*Lawahiq al-Qiyas: Murakkab, Khalf, Istiqra', dan Tamtsil*, Bait 105–112, 2/2 bahasan + 5 SVG, termasuk *Istiqra' Ma'nawi* asy-Syathibi & *False Analogy*)
- [x] **Bagian V (Bab 15–17)** — 8/8 bahasan + 3 `bab.json` + 17 SVG (`0/17` bermasalah) — `TOTAL ISSUES: 0`:
  - **Bab 15** (*Pembagian Hujjah, Shina'at Khams, dan Enam Yaqiniyyat Burhan*, Bait 113–119, 3/3 bahasan + 6 SVG)
  - **Bab 16** (*Khatimah: Kesalahan dalam Burhan / Mughalathah*, Bait 120–125, 2/2 bahasan + 5 SVG, puncak bedah sesat pikir lafzhi, ma'nawi, & bentuk)
  - **Bab 17** (*Penutup Nazham: Doa, Adab Mengkritik, Tahun 941 H, dan Penutup Syarah*, Bait 126–142, 3/3 bahasan + 6 SVG)
- [x] **Audit SVG & Tabel (Des 2026)** — tinjauan mata atas 93 SVG + seluruh tabel:
  - **Dibuat ulang (5 SVG)**: 12-004 (sungai rusak/teks tumpuk → `pohon` berakar dharuriyyat), pohon Bab 14 (garis menembus kotak → `sungai` 4 mata air), 00-004 (pita kosong tanpa makna → `spektrum` meteran niat), 05-002 (timbangan kurang bermakna → `kartu` uji khabar/thalab), 08-001 (timbangan berulang → `spektrum` li-dzatihi).
  - **Diperbaiki**: 00-002 (jari-jari radial menembus tulisan), 03-001 (panah iltizam melayang), 15-001 (4 label melayang → 2 panah arah premis), 16-002 (penanda bulat menabrak nomor).
  - **Label SVG dibersihkan dari istilah Inggris/Latin** (Modus Ponens/Tollens, Affirming/Denying, Valid/Sound, Begging Q., Equiv., False Analogy, Cesare… → *wadh'/raf' muqaddam–tali*, istilah Indonesia/Arab); tabel tetap memuat padanan Barat sebagai rujukan (kolom 13-001 dilabeli ulang "Padanan Istilah Barat").
  - **Susunan Prosa & I'rab Bab 3–17 (31 bahasan)** diseragamkan dengan Bab 0–2: kotak *taqdir* (kata perkiraan disorot `tq-add`) + kartu i'rab `.irab-card` (ramah layar HP), isi tidak berkurang.
  - **Ditambah 18 tabel "peta pendapat"** di Catatan Perbandingan Ulama tiap bab (diringkas dari paragraf yang ada, tanpa klaim baru).
  - Hasil: `TOTAL ISSUES: 0`, render `0 / 93` SVG bermasalah, `dist/Sullam al-Munawroq.html` 2,06 MB.
- [x] **Audit Final & Build 100%**: `python3 shared/cek_mutu.py sullam-al-munawroq --semua --lengkap` → **`TOTAL ISSUES: 0`**; `python3 shared/cek_svg_render.py` (Chromium headless) → **`0 / 93` SVG bermasalah** (20 ragam bentuk unik, 0% `alur`); audit kebersihan layout/konten (0 `.q-x`, 0 `.cards` sempit di `is`, 0 analogi pemrograman); build final `dist/Sullam al-Munawroq.html` (**2,03 MB**, 18/18 bab, 38/38 bahasan, 142/142 bait, 235 pasangan syarah–terjemah 1-ke-1, 75 ayat Al-Qur'an rasm Utsmani, 9 takhrij jujur, 23 `.qayd`, 64 kartu `.qiyas`/`.q-bad`, 145 soal `.qa`, 74 tokoh, + Glosarium 55 istilah & 14 sesat pikir).

## Progres *Sullam at-Taufiq* (al-Habib 'Abdullah bin Husain bin Thahir) — 1 Jilid Utuh, Bab 0–10, 77/77 Bahasan (SELESAI 100%)
- [x] **Tahap 1 — Akuisisi Syarah *Is'ad ar-Rafiq* & Kerangka Kitab**:
  - `kitab/sullam-at-taufiq/sumber/isad_ar_rafiq.txt` — teks penuh digital *Is'ad ar-Rafiq wa Bughyat ash-Shadiq* karya Syekh Muhammad bin Salim Babashil (Juz 1 & 2 lengkap, 221 hlm., 820.343 karakter, CMap PDF & ligatur honorifik telah ditambal bersih 100%).
  - `kitab/sullam-at-taufiq/meta.json` — **1 jilid utuh** (`dist/Sullam at-Taufiq.html`), tema hijau zamrud asli (`#24614B` / `#7EC9AC`), `mfBeforeRk: true`, `krBottom: true`, ejaan baku KBBI (`fikih`, `mazhab`, `Syekh`, `hadis`, `sunah`, `zikir`, `Al-Qur'an`, `taubat`).
  - `kitab/sullam-at-taufiq/data.json` + `sumber/peta_sumber.json` + `ambil.py` — **4 Bagian · 11 Bab (Bab 0–10) · 77 Bahasan** berdasar matan asli *Sullam at-Taufiq* (tanpa sisipan `[...]` *mudhabbath* dan tanpa 2 subjudul editor tambahan; fashal-fashal panjang dipecah alami menjadi 2–4 bahasan; max chunk 419 ≤ 450 huruf Arab; **77/77 bahasan** terpetakan otomatis 100% ke offset *Is'ad ar-Rafiq* dan bahan `awal/` termasuk `extra_awal_refs` untuk `f-4-5`..`f-7-5` dan `bab-13`).
  - `kitab/sullam-at-taufiq/buku.json` & `tokoh.json` (**100 tokoh** lintas seluruh kitab) — Pengantar Kitab (menyerap `pengantar`, `penulis`, rambu takfir, & rambu *had* dari `awal/`) + SVG tangga 3 tingkat `peta` (`TOTAL ISSUES: 0`).
- [x] **Ketetapan format baku *Sullam at-Taufiq***:
  - Model syarah ala `udox14/ihya` & `udox14/riyadh`: matan asli berharakat penuh berpasangan 1-ke-1 dengan terjemah, penjelasan utama merujuk *Is'ad ar-Rafiq* disertai kutipan verbatim pilihan (`<figure class="dalil">` lengkap Juz & hlm.) tanpa menumpahkan seluruh syarah mentah, diperkaya perbandingan *Mirqat Shu'ud at-Tashdiq* & khilaf *mu'tabar* lintas mazhab (`ah`), studi kasus sehari-hari & kekinian (`is`), pelurusan miskonsepsi 2 kolom (`nt`, `.kr` > `.k-x`/`.k-b`), latihan uji kasus singkat interaktif (`lt`, `.qa-box`/`details.qa`/`.ans`), serta catatan tahqiq (`kr`, di bawah).
- [x] **Eksekusi Penuh Seluruh 11 Bab (Bab 0–10, 77/77 Bahasan + 11 `bab.json`) — SELESAI 100%**:
  - **Bab 0** (*Mukadimah Penulis*, 1/1 bahasan + `bab.json` + 2 SVG: `pohon`, `tangga`) — `TOTAL ISSUES: 0`
  - **Bab 1** (*Bab Ushuluddin*, 5/5 bahasan + `bab.json` + 6 SVG: `pohon`, `perisai`, `jembatan`, `radial`, `cermin`, `timeline`; menyerap utuh `f-4-5`..`f-7-5`) — `TOTAL ISSUES: 0`
  - **Bab 2** (*Bab Hal-Hal yang Mengeluarkan dari Islam dan Kewajiban Mukallaf*, 10/10 bahasan + `bab.json` + 11 SVG: `pohon`, `perisai`, `matriks`, `spektrum`, `cermin`, `lingkaran`, `timbangan`, `venn`, `radial`, `tangga`, `piramida`; lengkap 4 penghalang takfir & pagar wewenang hakim syar'i) — `TOTAL ISSUES: 0`
  - **Bab 3** (*Bab Thaharah dan Shalat*, 17/17 bahasan + `bab.json` + 18 SVG unik tanpa pengulangan: `sungai`, `siklus`, `tangga`, `timeline`, `perisai`, `timbangan`, `lingkaran`, `jembatan`, `matriks`, `spektrum`, `radial`, `cermin`, `gunung`, `kartu`, `piramida`, `venn`, `simpul`, `peta`) — `TOTAL ISSUES: 0`
  - **Bab 4** (*Bab Zakat*, 6/6 bahasan + `bab.json` + 7 SVG: `pohon`, `radial`, `tangga`, `timbangan`, `matriks`, `timeline`, `lingkaran`) — `TOTAL ISSUES: 0`
  - **Bab 5** (*Bab Puasa*, 4/4 bahasan + `bab.json` + 5 SVG: `pohon`, `cermin`, `perisai`, `spektrum`, `tangga`) — `TOTAL ISSUES: 0`
  - **Bab 6** (*Bab Haji dan Umrah*, 6/6 bahasan + `bab.json` + 7 SVG: `peta`, `perisai`, `timeline`, `matriks`, `timbangan`, `tangga`, `lingkaran`) — `TOTAL ISSUES: 0`
  - **Bab 7** (*Bab Muamalah dan Nafkah*, 7/7 bahasan + `bab.json` + 8 SVG: `pohon`, `perisai`, `matriks`, `spektrum`, `timbangan`, `cermin`, `jembatan`, `piramida`) — `TOTAL ISSUES: 0`
  - **Bab 8** (*Bab Tazkiyatun Nafs*, 3/3 bahasan + `bab.json` + 4 SVG: `pohon`, `radial`, `tangga`, `perisai`) — `TOTAL ISSUES: 0`
  - **Bab 9** (*Bab Penjelasan Maksiat Anggota Badan dan Taubat*, 17/17 bahasan + `bab.json` + 18 SVG: `pohon`, `cermin`, `timbangan`, `perisai`, `lingkaran`, `spektrum`, `matriks`, `jembatan`, `gelombang`, `piramida`, `venn`, `perisai`, `peta`, `radial`, `kartu`, `simpul`, `cermin`, `tangga`; menyerap utuh `bab-13` rambu penutup) — `TOTAL ISSUES: 0`
  - **Bab 10** (*Khatimah Penulis*, 1/1 bahasan + `bab.json` + 2 SVG: `pohon`, `gunung`) — `TOTAL ISSUES: 0`
- [x] **Audit Render Piksel SVG & Build Final**:
  - Audit Chromium `shared/cek_svg_render.py`: **89 SVG dari 20 ragam bentuk** (0 `alur`); 8 SVG dengan puncak poligon sempit/lintasan panah (`01-001`, `02-001`, `02-010`, `03-012`, `03-014`, `07-007`, `09-017`, `10-001`) diperbaiki dan diverifikasi ulang hingga **`0 / 89` SVG bermasalah**.
  - Gerbang mutu final: `python3 shared/cek_mutu.py sullam-at-taufiq --semua --lengkap` → **`TOTAL ISSUES: 0`**; audit kelas CSS lintas seluruh berkas → 0 pelanggaran.
  - Build final 1 jilid utuh: `dist/Sullam at-Taufiq.html` (**3,04 MB**, < 10 MB; 11 bab, 77/77 bahasan, 124 pasangan matan–terjemah 1-ke-1, 150 kutipan verbatim *Is'ad ar-Rafiq*, 223 ayat Al-Qur'an rasm Utsmani terverifikasi, 308 takhrij riwayat jujur, 231 latihan uji kasus interaktif, 100 tokoh, 89 SVG dari 20 ragam bentuk).

## Progres *Khulashah Nuril Yaqin* (Syekh Umar Abdul Jabbar) — 3 Jilid, 22 Bab, 159 Bahasan (SELESAI 100%)
- [x] **Tahap 1 — Kerangka Trilogi, Ekstraksi Utuh & Infrastruktur CSS Sirah–Tarikh**:
  - `shared/style.css` — penambahan komponen mundur-kompatibel khusus Sirah & Tarikh: `.nt-sirah` (tata letak miskonsepsi **lebar penuh 1 kolom** agar pelurusan salah baca sejarah tampil lapang, tajam, dan memuaskan tanpa sempit 2 kolom), `.kh-box` (kotak *Al-Khulashah / Ringkasan Hafalan Pengarang* di `rk` Jilid 1), `.guru-box` (kotak *Catatan untuk Guru & Orang Tua* di `is`), `.mt-num` (pil nomor butir matan Arab/Latin), dan `.qa-box.asilah` (kartu pertanyaan Arab asli Syekh Umar + kunci jawaban interaktif).
  - `kitab/khulashah-nuril-yaqin/meta.json` — judul & nama file resmi **`Khulashah Nuril Yaqin - Jilid 1/2/3.html`**, tema Hijau Zaitun / Madinah asli (`#2B6141` / `#82C99D`, `--gold: #8C5E14`, `--q: #165C59`), `mfBeforeRk: true`, `krBottom: true`, label disiplin Sirah & Tarikh lengkap.
  - `kitab/khulashah-nuril-yaqin/ekstrak.py`, `data.json`, & `peta_awal.json` — **3 Jilid · 22 Bab (Bab 0–21) · 159 Bahasan** mengikuti struktur asli kitab (termasuk 17 bahasan *Khulashah* hafalan penutup periode/tahun/khalifah dan `01-003` tetap utuh; **15.814 kata Arab matan, 0 kata hilang**, 826 pasangan `<p>`, max chunk `437 ≤ 450` huruf Arab; seluruh **191 hasyiyah/catatan kaki pengarang** diekstrak bersih ke popup `<sup class="fn">` tanpa memutus alur matan; `orig_ex_len` terkunci anti-turun-mutu).
  - `kitab/khulashah-nuril-yaqin/buku.json` & `tokoh.json` (**457 tokoh lengkap** lintas 3 jilid) — Pengantar Kitab (menyerap `j1-sampul`, `j2-sampul`, & `pengantar` Jilid 3: tiga tokoh di balik kitab, catatan penomoran Jilid 3/Juz 4, Enam Rambu Membaca Sejarah tanpa jargon Barat, Empat Kaidah Ahlussunnah tentang Sahabat, dan panduan guru) + SVG kreatif `peta` trilogi 3 jilid (`TOTAL ISSUES: 0`).
- [x] **Ketetapan format baku *Khulashah Nuril Yaqin* (disetujui pada tahap perencanaan)**:
  - Urutan per bahasan: **Matan & Terjemah 1-ke-1 (`mt`/`tr`, harakat penuh, nomor butir `.mt-num`, hasyiyah pengarang lewat popup `<sup class="fn">`) → Kosakata & Istilah Sirah (`mf`, terlipat, 3 kolom + `.sr`, termasuk melengkapi Jilid 3 yang sebelumnya tanpa kosakata) → Ringkasan Inti (`rk`, 3–6 butir + kotak `.kh-box` *al-Khulashah* hafalan khusus Jilid 1) → Takhrij Riwayat (`tk`, jujur membedakan shahih/hasan/dha'if/sirah populer `tq`) → Penjelasan (`ex` + ≥ 1 SVG kreatif 23 katalog: `peta`, `timeline`, `pohon`, `jembatan`, `perisai`, `sungai`, `radial`, dll.) → Peta Kronologi, Lokasi & Tokoh (`pp`, tabel 4 kolom padat) → Sikap Ahlussunnah & Dalil (`ah`, menyerap & memperkaya *Sudut Pandang Aswaja* + ayat rasm Utsmani) → Pesan Moral, Penerapan & Pengajaran (`is`, `.cards`, `.kasus`, dan `.guru-box` *Catatan untuk Guru*) → Miskonsepsi & Salah Baca Sejarah (`nt`, tata letak lebar penuh `.nt-sirah` dengan pelurusan berlapis, tajam, dan memuaskan tanpa jargon Barat) → As'ilah Pengarang & Uji Pemahaman (`lt`, `.qa-box.asilah` pertanyaan Arab asli Syekh Umar + terjemah + kunci jawaban interaktif) → Catatan Tahqiq, Geografi & Rujukan (`kr`, paling bawah)**.
- [x] **Jilid 1 — Masa Sebelum Kenabian & Periode Makkah (Bab 0–4, 51/51 bahasan + 5 `bab.json`, 57 SVG, 227 pasang, 46 `fn`, 193 ayat, 224 takhrij, 168 esai `.nt-sirah`, 234 `.qa`) — `TOTAL ISSUES: 0`**:
  - **Bab 0** (*Mukadimah Kitab*, 1/1 bahasan + `bab.json` + 2 SVG)
  - **Bab 1** (*Periode Pertama: Kelahiran hingga Sebelum Kenabian*, 12/12 bahasan termasuk `01-003` utuh `tot=48.823` vs `awal=46.031` + `bab.json` + 14 SVG)
  - **Bab 2** (*Periode Kedua: Permulaan Wahyu & Dakwah Makkah*, 12/12 bahasan + `bab.json` + 13 SVG)
  - **Bab 3** (*Periode Kedua: Habasyah, Tahun Kesedihan, & Isra' Mi'raj*, 12/12 bahasan + `bab.json` + 13 SVG)
  - **Bab 4** (*Periode Kedua: Bai'at Aqabah & Hijrah ke Madinah*, 14/14 bahasan + `bab.json` + 15 SVG)
- [x] **Jilid 2 — Periode Madinah 1–11 H & Sifat Nabi ﷺ (Bab 5–16, 63/63 bahasan + 12 `bab.json`, 75 SVG, 322 pasang, 124 `fn`, 169 ayat, 270 takhrij, 193 esai `.nt-sirah`, 311 `.qa`) — `TOTAL ISSUES: 0`**:
  - **Bab 5** (*Tahun 1 H*, 4/4 + 5 SVG), **Bab 6** (*Tahun 2 H: Perang Badar & Syariat Agung*, 5/5 + 6 SVG), **Bab 7** (*Tahun 3 H: Perang Uhud*, 6/6 + 7 SVG), **Bab 8** (*Tahun 4 H*, 3/3 + 4 SVG), **Bab 9** (*Tahun 5 H: Khandaq, Quraizhah & Ifki*, 8/8 + 9 SVG), **Bab 10** (*Tahun 6 H: Hudaibiyah & Surat Para Raja*, 4/4 + 5 SVG), **Bab 11** (*Tahun 7 H: Khaibar & Umrah Qadha'*, 5/5 + 6 SVG), **Bab 12** (*Tahun 8 H: Mu'tah, Fathu Makkah, Hunain & Thaif*, 9/9 + 10 SVG), **Bab 13** (*Tahun 9 H: Tabuk & Tahun Delegasi*, 4/4 + 5 SVG), **Bab 14** (*Tahun 10 H: Haji Wada'*, 4/4 + 5 SVG), **Bab 15** (*Tahun 11 H: Wafat Rasulullah ﷺ*, 5/5 + 6 SVG), **Bab 16** (*Ahlul Bait, Akhlak & Mukjizat Rasulullah ﷺ*, 6/6 + 7 SVG).
- [x] **Jilid 3 — Khulafaur Rasyidin 11–41 H (Bab 17–21, 45/45 bahasan + 5 `bab.json`, 50 SVG, 277 pasang, 21 `fn`, 89 ayat, 168 takhrij, 187 esai `.nt-sirah`, 212 `.qa`) — `TOTAL ISSUES: 0`**:
  - **Bab 17** (*Mukadimah & Khulafaur Rasyidin*, 2/2 + 3 SVG)
  - **Bab 18** (*Khilafah Abu Bakar ash-Shiddiq r.a.*, 12/12 + 13 SVG)
  - **Bab 19** (*Khilafah Umar bin al-Khaththab r.a.*, 15/15 + 16 SVG)
  - **Bab 20** (*Khilafah Utsman bin Affan r.a.*, 5/5 + 6 SVG)
  - **Bab 21** (*Khilafah Ali bin Abi Thalib & al-Hasan bin Ali r.a.*, 11/11 + 12 SVG)
- [x] **Audit Render Piksel Nyata SVG (Chromium `shared/cek_svg_render.py`)**:
  - Seluruh **183 SVG** (1 `buku.json` + 22 `bab.json` + 160 SVG bahasan) dari **20 ragam bentuk unik (0% `alur`)** dirender nyata di Chromium dengan font Figtree & Scheherazade New.
  - Gelombang perbaikan Jilid 1 (18 SVG awal) + gelombang penuh Jilid 1–3 (48 SVG → 4 SVG → 0 SVG) menuntaskan seluruh temuan puncak poligon, jarak vertikal harakat Arab, titik rute di bawah kotak, tiang neraca di balik lingkaran, dan lebar kotak teks hingga **`0 / 183` SVG bermasalah**.
- [x] **Penyempurnaan Pasca-Review (Tajuk `الدَّرْسُ` + Judul Arab di Matan & Istilah *Fathu*)**:
  - Seluruh **159/159 bahasan** kini menampilkan pasangan pembuka `<p class="sh">` di bagian **Matan dan Terjemah**: **139 pelajaran bernomor** lengkap dengan tajuk `الدَّرْسُ الْأَوَّلُ` s.d. `الدَّرْسُ الْحَادِي وَالْخَمْسُونَ` + judul Arab berharakat penuh (`<p class="sh">الدَّرْسُ ...: ...</p>` ↔ `<p class="sh">Pelajaran N: ...</p>`), dan 20 bahasan Muqaddimah/Khulashah/Penutup dengan judul Arab aslinya (total **985 pasang** matan–terjemah 1-ke-1; tetap tampil utuh pada Mode Baca Matan maupun Matan + Terjemah).
  - Seluruh terjemahan `فَتْح` (*fathu* wilayah/kota) diseragamkan di 37 berkas (218 perbaikan presisi) menjadi **Penaklukan** (Syam, Irak, Mesir, Iskandariyah, al-Mada'in, Persia, Ifriqiyah, Siprus, dsb.) atau **Pembebasan** (Makkah & Baitulmakdis) — tidak lagi memakai istilah harfiah "Pembukaan".
- [x] **Gerbang Mutu & Build Final Trilogi 100%**:
  - `python3 shared/cek_mutu.py khulashah-nuril-yaqin --semua --lengkap` → **`TOTAL ISSUES: 0`** (seluruh 22 bab, 159/159 bahasan, `buku.json`, dan 457 tokoh).
  - `python3 shared/build.py khulashah-nuril-yaqin` → 0 GALAT, menghasilkan 3 jilid utuh (< 10 MB):
    - `dist/Khulashah Nuril Yaqin - Jilid 1.html` (**2,26 MB**)
    - `dist/Khulashah Nuril Yaqin - Jilid 2.html` (**2,85 MB**)
    - `dist/Khulashah Nuril Yaqin - Jilid 3.html` (**2,06 MB**)
  - Total trilogi: **22 bab · 159 bahasan · 985 pasang matan–terjemah · 191 popup hasyiyah · 1.419 kosakata bertashrif · 451 ayat Al-Qur'an rasm Utsmani · 662 takhrij jujur · 548 esai miskonsepsi lebar penuh `.nt-sirah` · 757 soal *As'ilah* interaktif · 159 kotak guru `.guru-box` · 457 tokoh · 183 SVG (`0 / 183` bermasalah)**.
- [x] **Audit & perbaikan SVG + tabel (Des 2026)** — 183 SVG dirender di Chrome dan ditinjau mata satu per satu; ±75% sudah layak, sisanya diperbaiki/dibuat ulang:
  - *Peta geografi nyata* (12 dibuat ulang): garis pantai Laut Merah, Laut Tengah, Teluk Persia, serta Sungai Nil, Efrat, dan Dijlah diproyeksikan dari koordinat sebenarnya — 01-006 (safar Syam), 03-001 (Habasyah), 04-008 (Gua Tsur & jalur pesisir), 10-001, 11-001 (Khaibar), 12-001 (Mu'tah), 13-001 (Tabuk), 18-005 (Usamah), 18-008 (Khalid di Irak), 19-004 (Mesir–Tripoli), 19-009 (Mada'in, Kufah, Bashrah), 21-005 (Shiffin); 20-003 menjadi peta arah & jarak dari Madinah (azimut sejati); 07-002 bagan medan Uhud ditata ulang.
  - *Timbangan* (7): sisi yang benar kini turun (07-004, 12-007, 19-008, 21-004 sebelumnya terbalik); 02-008, 03-002, 18-010 ditata ulang tanpa teks menabrak piringan.
  - *Tangga* (8: 04-010, 08-002, 11-003, 12-008, 16-005, 18-011, 20-005, 21-001): anak tangga tidak lagi bertumpuk. *Garis waktu/sungai* (8: 04-005, 12-009, 13-004, 14-004, 18-007, pohon Bab 4, 19, 21): titik kini bertangkai ke kartunya. *Jembatan* (4: 08-001, 09-005, 13-003, 18-004), *gunung* (03-011, 12-006 lembah Hunain, 19-010), 03-009, 07-003, 16-001 (pohon keluarga baru).
  - *SVG baru* (5): pohon nasab jalur ayah–ibu (01-002), peta wilayah Badar (06-002; bagan lama menjadi `cermin`), peta manasik Haji Wada' (14-002), garis waktu pernikahan Ummahatul Mukminin (16-002), pohon titik temu nasab Khulafaur Rasyidin (17-002).
  - *Tabel*: 8 tabel *Data Ringkas* perbandingan pasukan di Penjelasan (Badar, Uhud, Khandaq, Khaibar, Mu'tah, Fathu Makkah, Hunain, Tabuk) + 2 Peta Kronologi tipis dilengkapi (11-002, 14-003).
  - Hasil: **188 SVG, `0 / 188` bermasalah** di render Chromium; `cek_mutu --semua --lengkap` → `TOTAL ISSUES: 0`; build: Jilid 1 **2,28 MB**, Jilid 2 **2,89 MB**, Jilid 3 **2,08 MB**.


## Progres *Al-Ajurrumiyah* (Imam Ibnu Ajurrum) — 1 Jilid Utuh, 2 Bagian, 7 Bab, 35 Bahasan (SELESAI 100%)
- [x] **Tahap 1 — Infrastruktur Khusus *Santri & Guru* (Mundur-Kompatibel) & Kerangka Kitab**:
  - Peningkatan infrastruktur `shared/` (terverifikasi nol regresi pada kitab terdahulu):
    - `shared/build.py` & `shared/template.html` — dukungan 2 bidang khusus **`pr`** (*Prasyarat Belajar*, tampil sebelum matan dalam `.pr-box`) dan **`aj`** (*Panduan Mengajar Guru / RPP per Pertemuan*, tampil setelah latihan & sebelum `kr`), dukungan daftar **Mode Baca kustom (`META.modes`)** & **`chipLabels` ringkas**, lipatan panel sidebar `.nav-opts` berpenghitung `#fltCnt` agar Daftar Isi lapang, pengindeksan `pr`/`aj` di pencarian, serta dukungan bahasan penunjang non-matan (`allowNoMatan`).
    - `shared/style.css` — penambahan gaya `.pr-box`, `.lintas-box` (Contoh Lintas Bab berlabel `.ln-tag`), `.rpp-card` (kartu RPP per Pertemuan lengkap `.rp-h`/`.rp-tag`/`.rpp-tip`), `.tathbiq-lvl` (Latihan *Tathbiq* 4 Tingkat), perbaikan font Arab sel tabel (`.tbl td.ar, .tbl td[lang="ar"]` memakai `var(--f-ar)` *Scheherazade New*), serta toggle `.hide-pr` / `.hide-aj`.
    - `shared/cek_mutu.py` — validasi penuh `pr` & `aj` (ayat, tokoh, ejaan, anti-turun-mutu) serta dukungan `allowNoMatan` untuk bahasan penunjang.
  - `kitab/al-ajurrumiyah/meta.json` — tema terakota hangat asli (`#96402B` / `#E89985`, `--accent-soft: #F6EAE6`, `--gold: #8C5E14`, `--q: #165C59`), `mfBeforeRk: true`, `krBottom: true`, `allowNoMatan: true`, **5 Mode Baca kustom** (*Matan*, *Matan + Terj*, *Santri* [menyembunyikan `pr`/`aj`/`kr` agar pemula fokus], *Guru (Lengkap)* [12 bagian utuh], dan *Ringkas*), serta 12 label bagian + `chipLabels` ringkas khas pembelajaran nahwu Ibtidaiyah 1–2.
  - `kitab/al-ajurrumiyah/data.json` & `peta_awal.json` — **2 Bagian (Ibtidaiyah 1 · Fondasi & Jabatan Utama; Ibtidaiyah 2 · Penyempurna Makna & Evaluasi) · 7 Bab (Bab 0–6) · 35 Bahasan** (29 bahasan matan + 6 bahasan penunjang/evaluasi; `alamat-irab` dipecah alami menjadi 4 bahasan: Tanda Rafa' `01-003`, Tanda Nashab `01-004`, Tanda Khafadh `01-005`, dan Tanda Jazm & Tabel Induk `01-006`; paritas matan **1.735 kata Arab, 0 kata hilang**).
  - `kitab/al-ajurrumiyah/tokoh.json` — **22 tokoh nahwu & ulama syarah** (`Ibnu Ajurrum`, `Sibawaih`, `al-Khalil bin Ahmad`, `Abul Aswad ad-Du'ali`, `Ali bin Abi Thalib`, `al-Kisa'i`, `al-Farra'`, `Ibnu Malik`, `Ibnu Hisyam al-Anshari`, `Ibnu 'Aqil`, `Muhammad Muhyiddin 'Abdul Hamid`, `al-Kafrawi`, `al-'Asymawi`, `Ahmad Zaini Dahlan`, `Khalid al-Azhari`, `al-Makkudi`, `al-'Imrithi`, `al-Mubarrad`, `Tsa'lab`, `as-Suyuthi`, `Ibnu Jinni`, `az-Zamakhsyari`).
  - `kitab/al-ajurrumiyah/buku.json` — Pengantar Kitab lengkap (menyerap & meningkatkan `muqaddimah`, dilengkapi QS. Yusuf: 2 & QS. Fathir: 28, peta 12 bagian, Latihan *Tathbiq* 4 Tingkat, format I'rab 4 unsur, RPP Pertemuan Pembuka, dan 5 nasihat mengajar), SVG `peta` 7 Bab, serta **Lampiran Glosarium** (Tabel Induk Tanda I'rab, Ringkasan Jabatan Isim, dan 16 istilah kunci nahwu) — `TOTAL ISSUES: 0`.
- [x] **Tahap 2 — Sampel Review & Pemolesan UI Pasca-Review Bos**:
  - 3 bahasan representatif (`00-002`, `01-001`, `02-002`) + `bab/00/bab.json` ditinjau langsung oleh Bos; 2 umpan balik UI langsung diselesaikan & diverifikasi Chromium: lipatan panel filter `.nav-opts` + `chipLabels` ringkas agar Daftar Isi lapang, dan penyamaan font Arab sel tabel `.tbl td.ar` memakai *Scheherazade New*.
- [x] **Tahap 3 — Eksekusi Penuh Seluruh 7 Bab (Bab 0–6, 35/35 Bahasan + 7 `bab.json`) — SELESAI 100% (`TOTAL ISSUES: 0`)**:
  - **Bab 0** (*Bekal Awal dan Dasar Kalimat*, 3/3 bahasan: `00-001`..`00-003` + `bab.json` + 6 SVG unik: `pohon`, `tangga`, `perisai`, `jembatan`, `spektrum`, `cermin`) — `TOTAL ISSUES: 0`
  - **Bab 1** (*Golongan Kata, Tanda-tanda I'rab, dan Fi'il*, 8/8 bahasan: `01-001`..`01-008` termasuk 4 pecahan *Tanda-tanda I'rab* + `bab.json` + 13 SVG unik: `pohon`, `radial`, `cermin`, `timeline`, `lingkaran`, `perisai`, `tangga`, `timbangan`, `matriks`, `jembatan`, `venn`, `spektrum`, `sungai`) — `TOTAL ISSUES: 0`
  - **Bab 2** (*Isim-isim yang Marfu', Amil Nawasikh, dan Evaluasi Jilid 1*, 6/6 bahasan: `02-001`..`02-006` + `bab.json` + 11 SVG unik: `pohon`, `radial`, `timbangan`, `matriks`, `jembatan`, `cermin`, `perisai`, `lingkaran`, `spektrum`, `kartu`, `tangga`) — `TOTAL ISSUES: 0`
  - **Bab 3** (*Ulangan Kilat Jilid 1 dan Tawabi'*, 5/5 bahasan: `03-001`..`03-005` + `bab.json` + 9 SVG unik: `peta`, `tangga`, `cermin`, `piramida`, `jembatan`, `radial`, `perisai`, `venn`, `timbangan`) — `TOTAL ISSUES: 0`
  - **Bab 4** (*Isim-isim yang Manshub I: Maf'ul, Zharaf, Hal, dan Tamyiz*, 6/6 bahasan: `04-001`..`04-006` + `bab.json` + 11 SVG unik: `pohon`, `radial`, `jembatan`, `matriks`, `lingkaran`, `timeline`, `peta`, `cermin`, `perisai`, `timbangan`, `venn`) — `TOTAL ISSUES: 0`
  - **Bab 5** (*Isim-isim yang Manshub II: Istitsna', Laa, Munada, dan Maf'ul Lainnya*, 5/5 bahasan: `05-001`..`05-005` + `bab.json` + 10 SVG unik: `pohon`, `perisai`, `spektrum`, `cermin`, `matriks`, `radial`, `tangga`, `jembatan`, `timbangan`, `venn`) — `TOTAL ISSUES: 0`
  - **Bab 6** (*Isim-isim yang Makhfudh dan Evaluasi Seluruh Kitab*, 2/2 bahasan: `06-001`..`06-002` + `bab.json` + 4 SVG unik: `sungai`, `pohon`, `matriks`, `gunung`) — `TOTAL ISSUES: 0`
- [x] **Audit Render Piksel Nyata SVG & Build Final 100%**:
  - Audit Chromium `shared/cek_svg_render.py` atas seluruh **65 SVG** dari **17 ragam bentuk unik (0% `alur`)**: 5 temuan awal (`00-001` `tangga`, `02-004` `perisai`, `04-002` `jembatan`, `bab/04` `pohon`, `06-002` `gunung`) diperbaiki & ditinjau mata hingga **`0 / 65` SVG bermasalah**; 3 sel tabel dengan lafaz Arab tanpa `<span class="ai">` turut dibersihkan (`bare_ar_td = 0`).
  - Gerbang mutu final: `python3 shared/cek_mutu.py al-ajurrumiyah --semua --lengkap` → **`TOTAL ISSUES: 0`**.
  - Build final 1 jilid utuh: `dist/Al-Ajurrumiyah.html` (**2,43 MB**, < 10 MB; 2 bagian, 7/7 bab, 35/35 bahasan, 124 pasang matan–terjemah 1-ke-1 [1.735/1.735 kata Arab utuh], 208 ayat Al-Qur'an rasm Utsmani terverifikasi, 69 kartu Contoh Lintas Bab `.lintas-box`, 245 soal Latihan *Tathbiq* 4 Tingkat interaktif `.qa`, 112 kartu RPP Guru `.rpp-card`, 22 tokoh nahwu, 65 SVG kreatif `0/65` bermasalah).

## Progres *At-Tashrif al-'Izzi* (Imam 'Izzuddin az-Zanjani) — 1 Jilid Utuh, 13 Bab, 58 Bahasan + 2 Lampiran (SELESAI 100%)
- [x] **Tahap 1 — Infrastruktur Khusus Sharaf, Kerangka Utuh, & Dua Lampiran Interaktif**:
  - `shared/style.css`, `shared/template.html`, `shared/build.py` — penambahan komponen khas Sharaf & Panduan Mengajar yang 100% mundur-kompatibel (`tashrifMode: true`): kotak rumus kaidah (`.kaidah-box`), **Langkah Mengajar di Kelas** bernuansa `--plum` lengkap `.prasyarat` & `<ol class="steps">` (`.b-langkah`), bedah langkah *i'lal* (`.ilal-box`), kartu tashrif Opsi A (`.verb` dari `BUKU.tashrifDb` terpusat + `<details class="lug-more">`), **Mode Hafalan Interaktif** (`◐ Mode Hafalan` & `Buka Semua`), sidebar lipat `.nav-opts` agar Daftar Isi tampil lega (60–75% tinggi layar), serta dukungan `BUKU.lampiran` untuk **Lampiran I** dan **Lampiran II**.
  - `kitab/tashrif-al-izzi/meta.json` — tema cokelat terakota hangat asli (`#7A3E20` / `#DFA080`, `--plum: #5B4A8B` / `#C3B5F0`), `tashrifMode: true`, `chipLabels` ringkas, `mfBeforeRk: true`, `krBottom: true`.
  - `kitab/tashrif-al-izzi/data.json` + `peta_awal.json` — **4 Bagian · 13 Bab (Bab 1–13) · 58 Bahasan** (48 halaman ber-matan + 10 pemecahan alami bahasan panjang: `jazim-nashib`, `nun-taukid`, `idgham`, `mitsal`, `ajwaf`, `naqish`, `mudhari-naqish`, `lafif`, `mahmuz`, `mahmuz-raa`; **3.633/3.633 kata Arab 100% utuh**, `max_chunk = 418 ≤ 450`, `orig_ex_len` terkunci anti-turun-mutu dari `awal/`).
  - `kitab/tashrif-al-izzi/buku.json` & `tokoh.json` (**30 tokoh** lintas seluruh kitab) — Pengantar Kitab (menyerap utuh `cara-pakai` 5 lapis kelas, cara baca 14 dhamir, & irama hafalan + *Mabadi' 'Asyarah* + biografi az-Zanjani & rujukan syarah *at-Taftazani*, *al-Kailani*, *Syadza al-'Arf*, *Lamiyyat al-Af'al*) + SVG kreatif `peta` + **Lampiran I: Kumpulan Tashrif Lengkap 58 Fi'il Matan al-'Izzi** (filter 12 kelompok, Daftar Ishtilahy + tombol loncat, 58 kartu 14 dhamir terbuka penuh, urutan hafalan 5 tingkat) + **Lampiran II: Kamus 504 Fi'il Mujarrad Bahasa Arab Menurut Jenis Bina'** (208 Shahih Salim 6 bab, 52 Mudha'af Tsulatsi & Ruba'i, 43 Mahmuz Fa'/'Ain/Lam, 40 Mitsal, 59 Ajwaf, 63 Naqish, 23 Lafif, 16 Ruba'i Mujarrad — 100% lulus audit otomatis harakat/bab/bina', lengkap filter Bina', filter Bab 1–6, cari cepat, arti Indonesia, dan Mode Hafalan!) — `TOTAL ISSUES: 0`.
- [x] **Eksekusi Penuh Seluruh 13 Bab (Bab 1–13, 58/58 Bahasan + 13 `bab.json`) — SELESAI 100%**:
  - **Bab 1** (*Muqaddimah dan Dasar-Dasar Ilmu Sharaf*, 4/4 bahasan + `bab.json` + 5 SVG: `peta`, `tangga`, `jembatan`, `pohon`, `perisai`) — `TOTAL ISSUES: 0`
  - **Bab 2** (*Fi'il Tsulatsi Mujarrad dan Enam Babnya*, 4/4 bahasan + `bab.json` menyerap `ringkasan-6bab` & Nadham 6 Bab + 5 SVG: `pohon`, `timbangan`, `perisai`, `cermin`, `gunung`) — `TOTAL ISSUES: 0`
  - **Bab 3** (*Fi'il Ruba'i Mujarrad*, 1/1 bahasan + `bab.json` + 2 SVG: `radial`, `kartu`) — `TOTAL ISSUES: 0`
  - **Bab 4** (*Wazan-Wazan Tsulatsi Mazid Fih*, 3/3 bahasan + `bab.json` menyerap `mazid-pengantar` + 4 SVG: `tangga`, `peta`, `matriks`, `piramida`) — `TOTAL ISSUES: 0`
  - **Bab 5** (*Wazan-Wazan Ruba'i Mazid Fih*, 1/1 bahasan + `bab.json` + 2 SVG: `pohon`, `jembatan`) — `TOTAL ISSUES: 0`
  - **Bab 6** (*Pembagian Fi'il: Muta'addi dan Lazim*, 1/1 bahasan + `bab.json` + 2 SVG: `sungai`, `cermin`) — `TOTAL ISSUES: 0`
  - **Bab 7** (*Fashl: Contoh-Contoh Tashrif Fi'il, Ibdal, Taukid, dan Isim Musytaq*, 16/16 bahasan + `bab.json` + 17 SVG unik: `sungai`, `timeline`, `cermin`, `radial`, `timbangan`, `perisai`, `jembatan`, `spektrum`, `tangga`, `simpul`, `gelombang`, `venn`, `siklus`, `piramida`, `matriks`, `pohon`, `kartu`) — `TOTAL ISSUES: 0`
  - **Bab 8** (*Fashl: Fi'il Mudha'af dan Hukum Idgham*, 3/3 bahasan + `bab.json` + 4 SVG: `pohon`, `simpul`, `perisai`, `timbangan`) — `TOTAL ISSUES: 0`
  - **Bab 9** (*Fashl: Fi'il Mu'tal dan Tujuh Macamnya*, 18/18 bahasan + `bab.json` + 19 SVG beragam: `peta`, `radial`, `perisai`, `cermin`, `jembatan`, `timbangan`, `tangga`, `siklus`, `matriks`, `kartu`, `sungai`, `gelombang`, `spektrum`, `venn`, `piramida`, `lingkaran`, `gunung`, `simpul`, `pohon`) — `TOTAL ISSUES: 0`
  - **Bab 10** (*Fashl: Fi'il Mahmuz dan Kekhususan رَأَى*, 4/4 bahasan + `bab.json` + 5 SVG: `sungai`, `perisai`, `cermin`, `jembatan`, `timbangan`) — `TOTAL ISSUES: 0`
  - **Bab 11** (*Fashl: Bina' Isim Zaman dan Isim Makan*, 1/1 bahasan + `bab.json` + 2 SVG: `peta`, `matriks`) — `TOTAL ISSUES: 0`
  - **Bab 12** (*Isim Alat*, 1/1 bahasan + `bab.json` + 2 SVG: `radial`, `kartu`) — `TOTAL ISSUES: 0`
  - **Bab 13** (*Bina' Marrah dan Bina' Hai'ah*, 1/1 bahasan + `bab.json` + 2 SVG: `tangga`, `cermin`) — `TOTAL ISSUES: 0`
- [x] **Audit Render Piksel SVG & Uji Interaktif Chromium**:
  - Audit `shared/cek_svg_render.py` atas seluruh **72 SVG dari 20 ragam bentuk unik (0% `alur`)**: temuan awal `31 / 72` (`TUMPAH`, `PANAH`, `TUMPAH-POLI`, `TUMPAH-V`, `TUMPUK`) seluruhnya diperbaiki dan diverifikasi ulang hingga **`0 / 72` SVG bermasalah** (termasuk tinjauan visual PNG terakhir `10-004`).
  - Uji E2E Chromium headless lintas `#pengantar`, Bab 1–13, `#lampiran-tashrif`, `#kamus-fiil`, hidrasi kartu Opsi A (58/58 fi'il `tashrif_db` terpakai dalam 97 referensi `.verb-ref` + 33 tabel `.lug` khusus), dan Mode Hafalan → **`0` galat JS**.
- [x] **Gerbang Mutu & Build Final 100%**:
  - `python3 shared/cek_mutu.py tashrif-al-izzi --semua --lengkap` → **`TOTAL ISSUES: 0`**.
  - Build final: `dist/Tashrif al-Izzi.html` (**2,53 MB**, < 10 MB; 4 bagian, 13/13 bab, **58/58 bahasan**, 122 pasangan matan–terjemah 1-ke-1, 3.633/3.633 kata Arab utuh, 58 `.kaidah-box`, 58 `.b-langkah` Panduan Guru, 30 `.ilal-box` bedah i'lal/idgham, 58 Kartu Tashrif + 33 tabel khusus + Kamus 504 Fi'il Mujarrad, 349 kosakata `mf`, 197 ayat Al-Qur'an rasm Utsmani terverifikasi, 174 soal latihan `.qa`, 30 tokoh, 72 SVG `0/72` bermasalah).
