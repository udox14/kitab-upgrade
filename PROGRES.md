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
| 1 | *Ta'lim al-Muta'allim* | `talim-al-mutaallim` | Akhlak & Adab | 1 file (16 hal → dipecah) | `#244B7A` | Menunggu |
| 2 | *Sullam at-Taufiq* | `sullam-at-taufiq` | Fikih–Akidah–Tasawuf | 1 file (68 hal) | `#24614B` | Menunggu |
| 3 | *Al-Ajurrumiyah* | `al-ajurrumiyah` | Nahwu | 1 file (33 hal) | `#96402B` | Menunggu |
| 4 | *Durusul Aqaid* Jilid 4 | `durusul-aqaid-4` | Akidah | 1 file (91 hal) | `#2C4B8C` | Menunggu |
| 5 | *Tashrif al-Izzi* | `tashrif-al-izzi` | Sharaf | 1 file (54 hal) | `#7A3E20` | Menunggu |
| 6 | *Sullam al-Munawroq* | `sullam-al-munawroq` | Mantiq (Nazham) | 1 file (60 hal) | `#2B5B78` | Menunggu |
| 7 | *Risalah al-Mu'awanah* | `risalah-al-muawanah` | Akhlak & Tasawuf | 1 file (37 hal → dipecah) | `#7D3244` | Menunggu |
| 8 | *Taisir Mushthalah al-Hadits* | `taisir-mushthalah` | Mushthalah Hadits | 1 file (89 hal) | `#8A3B2E` | Menunggu |
| 9 | *Jauhar al-Maknun* | `jauhar-al-maknun` | Balaghah (Nazham) | 1 file (127 hal) | `#8B452A` | Menunggu |
| 10 | *Khulashah Nuril Yaqin* Jilid 1–3 | `khulashah-nuril-yaqin` | Sirah & Tarikh | 3 file (176 hal) | `#2B6141` | Menunggu |
| 11 | *Ilmu Ushul Fikih* Jilid 1–2 | `ilmu-ushul-fikih` | Ushul Fikih | 2 file (33 hal raksasa → dipecah) | `#8A4E16` | Menunggu |
| 12 | *Syarah Jauharah Tauhid* Jilid 1–2 | `syarah-jauharah-tauhid` | Akidah (Syarah) | 2 file (236 hal → 26 bab, 184 bahasan) | `#5B3A8E` | **Jilid 1 progres: Bab 0–4 tuntas (23/91 bahasan, 114 tokoh, `TOTAL ISSUES: 0`)** |
| 13 | *Syarah Ibnu Aqil* Jilid 1–4 | `syarah-ibnu-aqil` | Nahwu (Syarah Alfiyah) | 4 file (662 hal) | `#1B5E54` | Menunggu |

## Progres *Syarah Jauharah Tauhid* — Jilid 1 (Bab 0–12, 91 bahasan)
- [x] `buku.json` (Pengantar Kitab + SVG `tangga`) — `TOTAL ISSUES: 0`
- [x] **Bab 0** (*Pembukaan Kitab*, 5/5 bahasan + `bab.json` + 11 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 1** (*Nabi Pembawa Tauhid*, 7/7 bahasan + `bab.json` + 11 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 2** (*Sebab Penulisan, Nama, dan Doa Nazhim*, 4/4 bahasan + `bab.json` + 8 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 3** (*Kewajiban Mukallaf dan Hukum Akal*, 3/3 bahasan + `bab.json` + 8 SVG) — `TOTAL ISSUES: 0`
- [x] **Bab 4** (*Taklid dan Kewajiban Pertama*, 4/4 bahasan + `bab.json` + 9 SVG) — `TOTAL ISSUES: 0`
- [ ] **Bab 5–12** (68 bahasan tersisa) — sedang dikerjakan paralel.
