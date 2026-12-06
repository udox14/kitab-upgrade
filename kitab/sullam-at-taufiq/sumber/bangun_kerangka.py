#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bangun data.json & peta_sumber.json untuk kitab/sullam-at-taufiq.

Sumber matan: redaksi asli Sullam at-Taufiq (Habib 'Abdullah bin Husain bin Thahir)
sesuai syarah Is'ad ar-Rafiq (Syekh Muhammad bin Salim Babashil), berharakat penuh
dari awal/Sullam at-Taufiq.html (tanpa sisipan kurung siku [...] edisi mudhabbath
dan diselaraskan redaksinya dengan Is'ad ar-Rafiq).
"""
import html as htmllib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "shared"))
import alat

KDIR = ROOT / "kitab" / "sullam-at-taufiq"
AWAL_HTML = (ROOT / "awal" / "Sullam at-Taufiq.html").read_text(encoding="utf-8")
ISAD_TXT = (KDIR / "sumber" / "isad_ar_rafiq.txt").read_text(encoding="utf-8")

# Parse all articles and units from awal/Sullam at-Taufiq.html
ARTS = {}
for m in re.finditer(r'<article\b[^>]*\bid=["\']([^"\']+)["\'][^>]*>(.*?)</article>', AWAL_HTML, re.S):
    sid, body = m.group(1), m.group(2)
    units = []
    for u in re.findall(r'<div class="unit">(.*?)(?=<div class="unit">|$)', body, re.S):
        mt_m = re.search(r'<div class="ar matan"[^>]*>(.*?)</div>', u, re.S)
        tr_m = re.search(r'data-layer="id"[^>]*>.*?<div class="prose">(.*?)</div>\s*</div>', u, re.S)
        ex_m = re.search(r'data-layer="ex"[^>]*>.*?<div class="prose">(.*)', u, re.S)
        mt_raw = mt_m.group(1) if mt_m else ""
        ex_raw = ex_m.group(1) if ex_m else ""
        ex_raw = re.sub(r'</div>\s*</div>\s*$', '', ex_raw)
        units.append({
            "mt_raw": mt_raw,
            "tr_raw": tr_m.group(1) if tr_m else "",
            "ex_raw": ex_raw,
            "ex_len": alat.text_len(ex_raw),
        })
    ARTS[sid] = units


def clean_pure_matan(mt_html):
    """Hapus sisipan kurung siku [...] edisi mudhabbath & sub-judul editor mudhabbath."""
    t = htmllib.unescape(re.sub(r"<[^>]+>", " ", mt_html))
    # Hapus sisipan [...]
    t = re.sub(r"\[[^\]]*\]", "", t)
    # Hapus sub-judul tambahan editor mudhabbath di awal kalimat
    for sub in [
        "مَعْنَى الشَّهادَةِ الأُولَى:",
        "مَعْنَى الشَّهادَةِ الثّانِيَةِ:",
        "أمْثِلَةُ الرِّدَّةِ بِالقَلْبِ (أيِ الاعْتِقاداتِ الـكُفْرِيَّةِ):",
        "أمْثِلَةُ الرِّدَّةِ بِالجَوارِحِ (أي الأفْعالِ الـكُفْرِيَّةِ):",
        "أمْثِلَةُ الرِّدَّةِ بِاللِّسانِ (أي الأقْوالِ الـكُفْرِيَّةِ):",
        "قاعِدَةٌ لِمَعْرِفَةِ كَثِيرٍ مِنَ الـكُفْرِ:",
        "فَصْلٌ: في زَكاةِ النَّقْدَيْنِ وزَكاةِ التِّجارَة",
        "فَصْلٌ: في أَرْكانِ الحَجِّ والعُمْرَة",
    ]:
        t = t.replace(sub, "")
    # Rapikan spasi & tanda baca
    t = t.replace("ـ", "")
    t = re.sub(r"\s+([،؛\.\:؟!])", r"\1", t)
    t = re.sub(r"([،؛\.\:])([^\s\"\'\)\]»])", r"\1 \2", t)
    t = re.sub(r"([،؛])\s*[،؛]+", r"\1", t)
    t = re.sub(r"(^|[\s،؛\.\:])و\s+(?=[\u0621-\u064A])", r"\1و", t)
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^[،؛\.\s]+", "", t).strip()
    return t


def split_chunks(text, max_ar=420):
    """Pecah teks Arab menjadi <p>...</p> yang masing-masing <= max_ar huruf Arab."""
    text = text.strip()
    if alat.ar_len(text) <= max_ar:
        return f"<p>{text}</p>"
    # Pecah di batas tanda baca alami (titik, titik koma, koma)
    segs = [s.strip() for s in re.split(r"(?<=[؛\.])\s+", text) if s.strip()]
    if len(segs) == 1 or any(alat.ar_len(s) > max_ar for s in segs):
        # Pecah lebih halus di koma bila ada segmen terlalu panjang
        fine = []
        for s in segs:
            if alat.ar_len(s) <= max_ar:
                fine.append(s)
            else:
                fine.extend(x.strip() for x in re.split(r"(?<=،)\s+", s) if x.strip())
        segs = fine
    chunks, cur = [], ""
    for s in segs:
        if cur and alat.ar_len(cur + " " + s) > max_ar:
            chunks.append(cur)
            cur = s
        else:
            cur = (cur + " " + s).strip() if cur else s
    if cur:
        chunks.append(cur)
    # Fallback jika masih ada chunk > 445 (tanpa koma)
    final = []
    for c in chunks:
        if alat.ar_len(c) <= 445:
            final.append(c)
        else:
            ws = c.split()
            buf = ""
            for w in ws:
                if buf and alat.ar_len(buf + " " + w) > 410:
                    final.append(buf)
                    buf = w
                else:
                    buf = (buf + " " + w).strip()
            if buf:
                final.append(buf)
    return "".join(f"<p>{c}</p>" for c in final)


def get_mt(sid, ui=0):
    return clean_pure_matan(ARTS[sid][ui]["mt_raw"])


def split_at(text, anchor):
    idx = text.find(anchor)
    assert idx > 0, f"Anchor tidak ditemukan: {anchor!r} dalam {text[:120]!r}"
    return text[:idx].strip(), text[idx:].strip()


# Penyelarasan minor matan agar 100% cocok redaksi Is'ad ar-Rafiq
mt_muq = get_mt("f-4", 0)
mt_muq = "بِسْمِ اللّٰهِ الرَّحْمٰنِ الرَّحِيمِ. " + mt_muq.replace("أَنَّ مُحَمَّدًا", "أَنَّ سَيِّدَنَا مُحَمَّدًا").replace("أنَّ مُحَمَّدًا", "أَنَّ سَيِّدَنَا مُحَمَّدًا").replace("يَسَّرَهُ اللّٰهُ تَعالَى", "يَسَّرَهُ اللّٰهُ سُبْحَانَهُ وَتَعَالَى")

mt_khat = get_mt("f-14", 0)
# Pulihkan ayat QS. al-Hasyr:10 yang sempat terkurung [...] di awal/ dan ada di Is'ad ar-Rafiq
mt_khat = mt_khat.replace("والنِّسْيانِ. ، اللّٰهُمَّ", "وَالنِّسْيَانِ. رَبَّنَا اغْفِرْ لَنَا وَلِإِخْوَانِنَا الَّذِينَ سَبَقُونَا بِالْإِيمَانِ وَلَا تَجْعَلْ فِي قُلُوبِنَا غِلًّا لِّلَّذِينَ آمَنُوا رَبَّنَا إِنَّكَ رَءُوفٌ رَّحِيمٌ، اللّٰهُمَّ")
# Hapus kalimat catatan cetak di akhir f-14 jika bukan bagian matan (tapi simpan di kr)
mt_khat = re.sub(r":\s*فَرَغَ مِنْ إمْلاءِ.*$", "", mt_khat).strip()

# Pecah fashal-fashal panjang di batas alami
riddah_u2 = get_mt("f-1-6", 1)
riddah_2a, riddah_2b = split_at(riddah_u2, "أو نَفَى وُجُوبَ")

riddah_u4 = get_mt("f-1-6", 3)
riddah_4a, riddah_4bc = split_at(riddah_u4, 'أو قالَ: "لا أفعَلُ')
riddah_4b, riddah_4c = split_at(riddah_4bc, "فإن كانَ بِغَيْرِ ذلِكَ")

rukun_all = get_mt("f-13-7", 0)
rukun_a, rukun_b = split_at(rukun_all, "الحادِي عَشَرَ:")

hati_wajib = get_mt("f-1-12", 0)
hati_w1, hati_w2 = split_at(hati_wajib, "والصَّبْرُ على أداءِ")

hati_maks = get_mt("f-1-13", 0)
hati_m1, hati_m2 = split_at(hati_maks, "والمَنُّ بِالصَّدَقَةِ")

lisan_all = get_mt("f-4-13", 0)
lisan_a, lisan_bc = split_at(lisan_all, "والخُلْفُ في الوَعْدِ")
lisan_b, lisan_c = split_at(lisan_bc, "والخِطْبَةُ على خِطْبَةِ")

tangan_all = get_mt("f-6-13", 0)
tangan_a, tangan_b = split_at(tangan_all, "ومنها الضَّرْبُ بِغَيْرِ حَقٍّ")

badan_u3 = get_mt("f-9-13", 2)
badan_3a, badan_3b = split_at(badan_u3, "والتَّطَفُّلُ في الوَلائِمِ")


def orig_len(refs):
    """Hitung total panjang penjelasan awal/ sebagai kunci anti-turun-mutu (EX BELOW ORIG)."""
    tot = 0
    for r in refs:
        if isinstance(r, tuple):
            sid, ui, frac = r
            tot += int(ARTS[sid][ui]["ex_len"] * frac)
        else:
            tot += sum(u["ex_len"] for u in ARTS[r])
    return tot


BAGIAN = [
    {"id": "Pembuka", "ar": "المُقَدِّمَةُ"},
    {"id": "Bagian I · Akidah & Penjaga Iman", "ar": "القِسْمُ الأَوَّلُ: أُصُولُ الدِّينِ وَحِفْظُ الإِسْلَامِ"},
    {"id": "Bagian II · Fikih Ibadah & Muamalah", "ar": "القِسْمُ الثَّانِي: العِبَادَاتُ وَالمُعَامَلَاتُ"},
    {"id": "Bagian III · Tasawuf Amali & Penutup", "ar": "القِسْمُ الثَّالِثُ: تَزْكِيَةُ النَّفْسِ وَالمَعَاصِي وَالخَاتِمَةُ"},
]

# Format tiap unit: (title, jn, matan_str, awal_refs, isad_anchor_start, isad_anchor_end, isad_pg)
BAB_SPEC = [
    (0, 0, "Mukadimah Penulis", "مُقَدِّمَةُ المُؤَلِّفِ", [
        ("Mukadimah, Tujuan Kitab, dan Makna Wajib", "bayan", mt_muq, [("f-4", 0, 1.0)], "﴿بسم الله الرحمن الرحيم﴾", "﴿فصل﴾", "Juz 1, hlm. 4–14"),
    ]),
    (1, 1, "Bab Ushuluddin (Pokok-Pokok Agama)", "بَابُ أُصُولِ الدِّينِ", [
        ("Kewajiban Setiap Mukallaf Masuk dan Teguh dalam Islam", "akidah", get_mt("f-1-5", 0), [("f-1-5", 0, 1.0)], "﴿يجب على كافة المكلفين﴾", "﴿فمما يجب علمه", "Juz 1, hlm. 15–16"),
        ("Dua Kalimat Syahadat dan Kewajiban Mengucapkannya", "akidah", get_mt("f-2-5", 0), [("f-2-5", 0, 1.0)], "﴿فمما يجب علمه", "﴿ومعنى أشهد أن لا إله", "Juz 1, hlm. 16–18"),
        ("Makna Syahadat Tauhid, Sifat Kesempurnaan, dan Kesucian Allah", "akidah", get_mt("f-2-5", 1), [("f-2-5", 1, 1.0)], "﴿ومعنى أشهد أن لا إله", "﴿ومعنى أشهد أن محمدا", "Juz 1, hlm. 18–22"),
        ("Makna Syahadat Rasul dan Mengenal Para Nabi", "akidah", get_mt("f-2-5", 2), [("f-2-5", 2, 1.0)], "﴿ومعنى أشهد أن محمدا", "﴿ويجب أن يؤمن بجميع ما جاء", "Juz 1, hlm. 22–28"),
        ("Perkara Sam'iyyat yang Wajib Diimani", "akidah", get_mt("f-3-5", 0), [("f-3-5", 0, 1.0)], "﴿ويجب أن يؤمن بجميع ما جاء", "﴿يجب على كل مسلم حفظ إسلامه", "Juz 1, hlm. 28–48"),
    ]),
    (2, 1, "Bab Hal-Hal yang Mengeluarkan dari Islam dan Kewajiban Mukallaf", "بَابُ الرِّدَّةِ وَالْوَاجِبَاتِ الْعَامَّةِ", [
        ("Kewajiban Menjaga Islam dan Tiga Pintu Riddah", "akidah", get_mt("f-1-6", 0), [("f-1-6", 0, 1.0)], "﴿يجب على كل مسلم حفظ إسلامه", "﴿فمن الأول", "Juz 1, hlm. 49–50"),
        ("Riddah Keyakinan I: Keraguan, Penyangkalan Sifat, dan Menghalalkan yang Haram", "akidah", riddah_2a, [("f-1-6", 1, 0.5)], "﴿فمن الأول", "﴿أو نفى وجوب", "Juz 1, hlm. 50–52"),
        ("Riddah Keyakinan II: Mengingkari Wajib, Al-Qur'an, Sahabat, dan Khatamun Nubuwwah", "akidah", riddah_2b, [("f-1-6", 1, 0.5)], "﴿أو نفى وجوب", "﴿والقسم الثانى", "Juz 1, hlm. 52–54"),
        ("Riddah Perbuatan: Sujud kepada Berhala dan Perbuatan Kufur", "akidah", get_mt("f-1-6", 2), [("f-1-6", 2, 1.0)], "﴿والقسم الثانى", "﴿والقسم الثالث", "Juz 1, hlm. 54–55"),
        ("Riddah Ucapan I: Menuduh Kafir, Menghina Agama, dan Mengingkari Perintah Allah", "akidah", riddah_4a, [("f-1-6", 3, 0.34)], "﴿والقسم الثالث", "﴿أو قال لا أفعل كذا", "Juz 1, hlm. 55–57"),
        ("Riddah Ucapan II: Mengolok Sunah, Mencela Ulama, dan Mengingkari Hukum Syariat", "akidah", riddah_4b, [("f-1-6", 3, 0.33)], "﴿أو قال لا أفعل كذا", "﴿فإن كان بغير ذلك القصد", "Juz 1, hlm. 57–59"),
        ("Riddah Ucapan III: Ketentuan Niat, Peringatan Para Ulama, dan Kehati-hatian", "akidah", riddah_4c, [("f-1-6", 3, 0.33)], "﴿فإن كان بغير ذلك القصد", "﴿وحاصل أكثر تلك", "Juz 1, hlm. 59–61"),
        ("Kaidah Induk Mengenal Ucapan Kufur dan Rambu Takfir", "akidah", get_mt("f-1-6", 4), [("f-1-6", 4, 1.0)], "﴿وحاصل أكثر تلك", "﴿يجب على من وقعت منه ردة", "Juz 1, hlm. 61–62"),
        ("Kewajiban Kembali ke Islam dan Hukum Orang Murtad", "hukum", get_mt("f-2-6", 0), [("f-2-6", 0, 1.0)], "﴿يجب على من وقعت منه ردة", "﴿يجب على كل مكلف أداء", "Juz 1, hlm. 62–64"),
        ("Kewajiban Mukallaf Menjalankan Fardhu, Meninggalkan Haram, dan Amar Ma'ruf", "hukum", get_mt("f-3-6", 0), [("f-3-6", 0, 1.0)], "﴿يجب على كل مكلف أداء", "﴿فمن الواجب", "Juz 1, hlm. 64–68"),
    ]),
    (3, 2, "Bab Thaharah dan Shalat", "بَابُ الطَّهَارَةِ وَالصَّلَاةِ", [
        ("Waktu-Waktu Shalat Fardhu yang Lima", "hukum", get_mt("f-1-7", 0), [("f-1-7", 0, 1.0)], "﴿فمن الواجب", "﴿يجب على ولي الصبي", "Juz 1, hlm. 69–72"),
        ("Kewajiban Wali Mendidik Anak Shalat dan Wewenang Penguasa", "hukum", get_mt("f-2-7", 0), [("f-2-7", 0, 1.0)], "﴿يجب على ولي الصبي", "﴿فصل ومن شروط﴾", "Juz 1, hlm. 72–74"),
        ("Fardhu-Fardhu Wudhu yang Enam", "hukum", get_mt("f-3-7", 0), [("f-3-7", 0, 1.0)], "﴿فصل ومن شروط﴾", "﴿وينقض الوضوء", "Juz 1, hlm. 74–76"),
        ("Pembatal-Pembatal Wudhu", "hukum", get_mt("f-4-7", 0), [("f-4-7", 0, 1.0)], "﴿وينقض الوضوء", "﴿ويجب الاستنجاء", "Juz 1, hlm. 77"),
        ("Istinja dengan Air dan Batu serta Syaratnya", "hukum", get_mt("f-5-7", 0), [("f-5-7", 0, 1.0)], "﴿ويجب الاستنجاء", "﴿ومن شروط الصلاة الطهارة من الحدث", "Juz 1, hlm. 77–78"),
        ("Sebab-Sebab dan Fardhu Mandi Besar", "hukum", get_mt("f-6-7", 0), [("f-6-7", 0, 1.0)], "﴿ومن شروط الصلاة الطهارة من الحدث", "﴿شروط الطهارة", "Juz 1, hlm. 78–80"),
        ("Syarat-Syarat Bersuci dan Rukun Tayamum", "hukum", get_mt("f-7-7", 0), [("f-7-7", 0, 1.0)], "﴿شروط الطهارة", "﴿ومن انتقض وضوؤه", "Juz 1, hlm. 81–82"),
        ("Larangan bagi Orang Berhadas Kecil, Junub, dan Haid", "hukum", get_mt("f-8-7", 0), [("f-8-7", 0, 1.0)], "﴿ومن انتقض وضوؤه", "﴿ومن شروط الصلاة الطهارة عن النجاسة", "Juz 1, hlm. 82–83"),
        ("Najis dan Cara Menghilangkannya", "hukum", get_mt("f-9-7", 0), [("f-9-7", 0, 1.0)], "﴿ومن شروط الصلاة الطهارة عن النجاسة", "﴿ومن شروط الصلاة استقبال", "Juz 1, hlm. 83–84"),
        ("Syarat-Syarat Sah Shalat Lainnya", "hukum", get_mt("f-10-7", 0), [("f-10-7", 0, 1.0)], "﴿ومن شروط الصلاة استقبال", "﴿وتبطل الصلاة", "Juz 1, hlm. 84–85"),
        ("Pembatal-Pembatal Shalat", "hukum", get_mt("f-11-7", 0), [("f-11-7", 0, 1.0)], "﴿وتبطل الصلاة", "﴿فصل وشرط﴾", "Juz 1, hlm. 85–86"),
        ("Syarat-Syarat Diterimanya Shalat di Sisi Allah", "adab", get_mt("f-12-7", 0), [("f-12-7", 0, 1.0)], "﴿فصل وشرط﴾", "﴿أركان الصلاة", "Juz 1, hlm. 86–88"),
        ("Rukun-Rukun Shalat I: Niat hingga Sujud dengan Thuma'ninah", "hukum", rukun_a, [("f-13-7", 0, 0.5)], "﴿أركان الصلاة", "﴿الحادى عشر", "Juz 1, hlm. 89–94"),
        ("Rukun-Rukun Shalat II: Duduk di Antara Dua Sujud hingga Tertib", "hukum", rukun_b, [("f-13-7", 0, 0.5)], "﴿الحادى عشر", "﴿الجماعة على الذكور", "Juz 1, hlm. 94–97"),
        ("Shalat Berjamaah dan Shalat Jumat", "hukum", get_mt("f-14-7", 0), [("f-14-7", 0, 1.0)], "﴿الجماعة على الذكور", "﴿يجب على كل من صلى مقتديا", "Juz 1, hlm. 98–101"),
        ("Syarat-Syarat Bermakmum dalam Shalat Berjamaah", "hukum", get_mt("f-15-7", 0), [("f-15-7", 0, 1.0)], "﴿يجب على كل من صلى مقتديا", "﴿غسل الميت", "Juz 1, hlm. 101–104"),
        ("Pengurusan Jenazah: Memandikan, Mengafani, Menyalati, dan Menguburkan", "hukum", get_mt("f-16-7", 0), [("f-16-7", 0, 1.0)], "﴿غسل الميت", "﴿وتجب الزكاة", "Juz 1, hlm. 104–107"),
    ]),
    (4, 2, "Bab Zakat", "بَابُ الزَّكَاةِ", [
        ("Harta yang Wajib Dizakati dan Syarat Umumnya", "hukum", get_mt("f-1-8", 0), [("f-1-8", 0, 1.0)], "﴿وتجب الزكاة", "﴿فأول نصاب الإبل", "Juz 1, hlm. 107–108"),
        ("Zakat Hewan Ternak: Unta, Sapi, dan Kambing", "hukum", get_mt("f-2-8", 0), [("f-2-8", 0, 1.0)], "﴿فأول نصاب الإبل", "﴿ونصاب التمر", "Juz 1, hlm. 108–109"),
        ("Zakat Tanaman, Buah-Buahan, dan Kadarnya", "hukum", get_mt("f-3-8", 0), [("f-3-8", 0, 1.0)], "﴿ونصاب التمر", "﴿ونصاب الذهب", "Juz 1, hlm. 109–110"),
        ("Zakat Emas, Perak, Tambang, Rikaz, Dagang, dan Khulthah", "hukum", get_mt("f-3-8", 1), [("f-3-8", 1, 1.0)], "﴿ونصاب الذهب", "﴿الفطر﴾", "Juz 1, hlm. 110–111"),
        ("Zakat Fitrah: Waktu Wajib, Syarat, dan Kadarnya", "hukum", get_mt("f-4-8", 0), [("f-4-8", 0, 1.0)], "﴿الفطر﴾", "﴿وإنما تعطى", "Juz 1, hlm. 111–112"),
        ("Delapan Golongan Penerima Zakat dan Larangan Penyalurannya", "hukum", get_mt("f-5-8", 0), [("f-5-8", 0, 1.0)], "﴿وإنما تعطى", "﴿يجب صوم شهر رمضان", "Juz 1, hlm. 112–113"),
    ]),
    (5, 2, "Bab Puasa", "بَابُ الصِّيَامِ", [
        ("Kewajiban Puasa Ramadhan dan Orang yang Boleh Berbuka", "hukum", get_mt("f-1-9", 0), [("f-1-9", 0, 1.0)], "﴿يجب صوم شهر رمضان", "﴿ويجب التبييت", "Juz 1, hlm. 114–115"),
        ("Rukun, Syarat Sah, dan Pembatal-Pembatal Puasa", "hukum", get_mt("f-2-9", 0), [("f-2-9", 0, 1.0)], "﴿ويجب التبييت", "﴿ولا يصح صوم العيدين", "Juz 1, hlm. 115–116"),
        ("Hari-Hari yang Haram dan Tidak Sah Berpuasa", "hukum", get_mt("f-3-9", 0), [("f-3-9", 0, 1.0)], "﴿ولا يصح صوم العيدين", "﴿ومن أفسد صوم", "Juz 1, hlm. 116"),
        ("Kafarah Merusak Puasa Ramadhan dengan Jimak", "hukum", get_mt("f-4-9", 0), [("f-4-9", 0, 1.0)], "﴿ومن أفسد صوم", "﴿يجب الحج والعمرة", "Juz 1, hlm. 116–117"),
    ]),
    (6, 2, "Bab Haji dan Umrah", "بَابُ النُّسُكِ (الحَجُّ وَالعُمْرَةُ)", [
        ("Syarat Wajib Haji dan Umrah serta Hakikat Istitha'ah", "hukum", get_mt("f-1-10", 0), [("f-1-10", 0, 1.0)], "﴿يجب الحج والعمرة", "﴿وأركانهما", "Juz 1, hlm. 117–119"),
        ("Rukun-Rukun Haji dan Umrah", "hukum", get_mt("f-1-10", 1), [("f-1-10", 1, 1.0)], "﴿وأركانهما", "﴿ويحرم على من أحرم", "Juz 1, hlm. 119–120"),
        ("Larangan-Larangan bagi Orang yang Berihram", "hukum", get_mt("f-2-10", 0), [("f-2-10", 0, 1.0)], "﴿ويحرم على من أحرم", "﴿فمن فعل شيئا", "Juz 1, hlm. 120–122"),
        ("Konsekuensi Melanggar Larangan Ihram dan Fidyah", "hukum", get_mt("f-3-10", 0), [("f-3-10", 0, 1.0)], "﴿فمن فعل شيئا", "﴿ويجب أن يحرم", "Juz 1, hlm. 122–123"),
        ("Wajib-Wajib Haji dan Umrah", "hukum", get_mt("f-4-10", 0), [("f-4-10", 0, 1.0)], "﴿ويجب أن يحرم", "﴿ويحرم صيد الحرمين", "Juz 1, hlm. 123–124"),
        ("Hukum Berburu dan Memotong Tumbuhan di Tanah Haram", "hukum", get_mt("f-5-10", 0), [("f-5-10", 0, 1.0)], "﴿ويحرم صيد الحرمين", "﴿يجب على كل مسلم مكلف أن لا يدخل", "Juz 1, hlm. 124–125"),
    ]),
    (7, 2, "Bab Muamalah dan Nafkah", "بَابُ المُعَامَلَاتِ وَالنَّفَقَاتِ", [
        ("Kewajiban Mempelajari Hukum Muamalah dan Pernikahan Sebelum Bertransaksi", "hukum", get_mt("f-1-11", 0), [("f-1-11", 0, 1.0)], "﴿يجب على كل مسلم مكلف أن لا يدخل", "﴿يحرم الربا", "Juz 1, hlm. 126–132"),
        ("Haramnya Riba dan Kaidah Pertukaran Barang Ribawi", "hukum", get_mt("f-2-11", 0), [("f-2-11", 0, 1.0)], "﴿يحرم الربا", "﴿ويحرم بيع ما لم يقبضه", "Juz 1, hlm. 132–135"),
        ("Larangan dalam Jual Beli: Barang Belum Diterima, Najis, dan Menyembunyikan Cacat", "hukum", get_mt("f-2-11", 1), [("f-2-11", 1, 1.0)], "﴿ويحرم بيع ما لم يقبضه", "﴿البيع على بيع أخيه", "Juz 1, hlm. 135–139"),
        ("Kejahatan Pasar: Merusak Transaksi, Ihtikar, Najsy, dan Curang Takaran", "hukum", get_mt("f-2-11", 2), [("f-2-11", 2, 1.0)], "﴿البيع على بيع أخيه", "﴿ومن أقبح المحرمات", "Juz 1, hlm. 139–142"),
        ("Rabthah, Ijon, dan Larangan Memanfaatkan Kesempitan Orang", "hukum", get_mt("f-2-11", 3), [("f-2-11", 3, 1.0)], "﴿ومن أقبح المحرمات", "﴿فعلى مريد رضا ربه", "Juz 1, hlm. 142–144"),
        ("Kewajiban Mencari Ilmu Halal-Haram kepada Ulama yang Wara'", "adab", get_mt("f-2-11", 4), [("f-2-11", 4, 1.0)], "﴿فعلى مريد رضا ربه", "﴿تجب على الموسر نفقة", "Juz 1, hlm. 144–145"),
        ("Nafkah yang Wajib kepada Keluarga, Orang Tua, dan Tanggungan", "hukum", get_mt("f-3-11", 0), [("f-3-11", 0, 1.0)], "﴿تجب على الموسر نفقة", "﴿فصل فى طاعات القلب", "Juz 1, hlm. 145–148"),
    ]),
    (8, 3, "Bab Tazkiyatun Nafs (Penyucian Jiwa)", "بَابُ طَاعَاتِ القَلْبِ وَتَزْكِيَةِ النَّفْسِ", [
        ("Kewajiban-Kewajiban Hati I: Iman, Ikhlas, Tawakal, Rida, dan Syukur", "adab", hati_w1, [("f-1-12", 0, 0.5)], "﴿فصل فى طاعات القلب", "﴿الصبر على أداء", "Juz 2, hlm. 2–13"),
        ("Kewajiban-Kewajiban Hati II: Sabar, Tsiqah, Muhasabah, dan Cinta Allah serta Rasul", "adab", hati_w2, [("f-1-12", 0, 0.5)], "﴿الصبر على أداء", "﴿وقال سيدنا عبد الله بن علوى", "Juz 2, hlm. 14–25"),
        ("Nasihat Berharga Imam 'Abdullah bin 'Alawi al-Haddad tentang Sifat Mukmin", "adab", get_mt("f-2-12", 0), [("f-2-12", 0, 1.0)], "﴿وقال سيدنا عبد الله بن علوى", "﴿ومن معاصى القلب", "Juz 2, hlm. 25–32"),
    ]),
    (9, 3, "Bab Penjelasan Maksiat Anggota Badan dan Taubat", "بَابُ بَيَانِ المَعَاصِي وَالتَّوْبَةِ", [
        ("Maksiat-Maksiat Hati I: Riya, Ujub, Syak, Putus Asa, Takabur, dan Hasad", "adab", hati_m1, [("f-1-13", 0, 0.5)], "﴿ومن معاصى القلب", "﴿المنّ بالصدقة", "Juz 2, hlm. 32–45"),
        ("Maksiat-Maksiat Hati II: Mengungkit Sedekah, Berburuk Sangka, Kikir, dan Meremehkan Syariat", "adab", hati_m2, [("f-1-13", 0, 0.5)], "﴿المنّ بالصدقة", "﴿ومن معاصى البطن", "Juz 2, hlm. 46–56"),
        ("Maksiat-Maksiat Perut: Harta Haram, Khamar, dan Makanan Najis", "hukum", get_mt("f-2-13", 0), [("f-2-13", 0, 1.0)], "﴿ومن معاصى البطن", "﴿فصل ومن معاصى العين", "Juz 2, hlm. 56–64"),
        ("Maksiat-Maksiat Mata: Menjaga Pandangan dan Batas Aurat", "hukum", get_mt("f-3-13", 0), [("f-3-13", 0, 1.0)], "﴿فصل ومن معاصى العين", "﴿ومن معاصى اللسان", "Juz 2, hlm. 65–68"),
        ("Maksiat-Maksiat Lisan I: Ghibah, Namimah, Dusta, Sumpah Palsu, dan Qadzaf", "adab", lisan_a, [("f-4-13", 0, 0.34)], "﴿ومن معاصى اللسان", "﴿والخلف فى الوعد", "Juz 2, hlm. 69–82"),
        ("Maksiat-Maksiat Lisan II: Ingkar Janji, Menunda Utang, Talak Bid'i, dan Zhihar", "hukum", lisan_b, [("f-4-13", 0, 0.33)], "﴿والخلف فى الوعد", "﴿والخطبة على خطبة", "Juz 2, hlm. 82–90"),
        ("Maksiat-Maksiat Lisan III: Fatwa Tanpa Ilmu, Niyahah, dan Menyembunyikan Ilmu", "adab", lisan_c, [("f-4-13", 0, 0.33)], "﴿والخطبة على خطبة", "﴿فصل ومن معاصى الأذن", "Juz 2, hlm. 90–95"),
        ("Maksiat-Maksiat Telinga: Menguping Rahasia dan Mendengar yang Haram", "adab", get_mt("f-5-13", 0), [("f-5-13", 0, 1.0)], "﴿فصل ومن معاصى الأذن", "﴿فصل ومن معاصى اليد", "Juz 2, hlm. 96"),
        ("Maksiat-Maksiat Tangan I: Curang Takaran, Mencuri, Merampas, dan Membunuh", "hukum", tangan_a, [("f-6-13", 0, 0.5)], "﴿فصل ومن معاصى اليد", "﴿والضرب بغير حق", "Juz 2, hlm. 96–101"),
        ("Maksiat-Maksiat Tangan II: Suap, Judi, Menyentuh Bukan Mahram, dan Menahan Hak", "hukum", tangan_b, [("f-6-13", 0, 0.5)], "﴿والضرب بغير حق", "﴿فصل ومن معاصى الفرج", "Juz 2, hlm. 101–106"),
        ("Maksiat-Maksiat Kemaluan: Zina, Liwath, dan Menjaga Kehormatan", "hukum", get_mt("f-7-13", 0), [("f-7-13", 0, 1.0)], "﴿فصل ومن معاصى الفرج", "﴿فصل ومن معاصى الرجل", "Juz 2, hlm. 106–112"),
        ("Maksiat-Maksiat Kaki: Melangkah ke Kezaliman dan Melanggar Adab Pergaulan", "adab", get_mt("f-8-13", 0), [("f-8-13", 0, 1.0)], "﴿فصل ومن معاصى الرجل", "﴿فصل ومن معاصى﴾", "Juz 2, hlm. 112–114"),
        ("Maksiat-Maksiat Badan I: Durhaka, Memutus Silaturahim, Tetangga, dan Tasyabbuh", "adab", get_mt("f-9-13", 0), [("f-9-13", 0, 1.0)], "﴿فصل ومن معاصى﴾", "﴿ولبس الذهب", "Juz 2, hlm. 114–124"),
        ("Maksiat-Maksiat Badan II: Emas-Sutra, Khalwat, Memusuhi Wali, dan Melalaikan Wajib", "hukum", get_mt("f-9-13", 1), [("f-9-13", 1, 1.0)], "﴿ولبس الذهب", "﴿والتهاون بالحج", "Juz 2, hlm. 124–131"),
        ("Maksiat-Maksiat Badan III: Mengotori Masjid, Utang Tanpa Niat Bayar, dan Memonopoli Fasilitas Umum", "hukum", badan_3a, [("f-9-13", 2, 0.5)], "﴿والتهاون بالحج", "﴿والتطفل فى الولائم", "Juz 2, hlm. 131–135"),
        ("Maksiat-Maksiat Badan IV: Sihir, Memberontak, Menampung Kezaliman, dan Merampas Hak Orang", "hukum", badan_3b, [("f-9-13", 2, 0.5)], "﴿والتطفل فى الولائم", "﴿تجب التوبة", "Juz 2, hlm. 135–140"),
        ("Fashal Taubat: Syarat, Kaidah Pengembalian Hak, dan Harapan Ampunan", "adab", get_mt("f-10-13", 0), [("f-10-13", 0, 1.0)], "﴿تجب التوبة", "﴿انتهى ما قدر", "Juz 2, hlm. 141–146"),
    ]),
    (10, 3, "Khatimah Penulis", "خَاتِمَةُ المُؤَلِّفِ", [
        ("Khatimah: Kerendahan Hati Penulis, Terbuka pada Koreksi, Doa, dan Keutamaan Zikir", "bayan", mt_khat, [("f-14", 0, 1.0)], "﴿انتهى ما قدر", None, "Juz 2, hlm. 146–156"),
    ]),
]

EXTRA_AWAL_REFS = {
    "01-003": ["f-4-5", "f-5-5", "f-6-5"],
    "01-004": ["f-7-5"],
    "09-017": ["bab-13"],
}


def norm_ar(s):
    s = re.sub(r"[\u064B-\u065F\u0670\u0640]", "", s)
    s = re.sub(r"[أإآٱ]", "ا", s)
    s = s.replace("ى", "ي").replace("ة", "ه").replace("ؤ", "و").replace("ئ", "ي")
    s = re.sub(r"[^\u0621-\u063A\u0641-\u064A]+", " ", s)
    return s.strip()


# Build token stream from ﴿...﴾ matan segments in isad_ar_rafiq.txt
SKIP_HDR = {"فايده", "لطيفه", "تنبيه", "تتمه", "خاتمه", "فرع", "مساله", "مهمه", "حكمه", "فوايد", "تكميل", "تكمله"}
ISAD_WORDS = []  # (word, char_pos)
PG_MARKS = []
for m in re.finditer(r"﴿([^﴾]+)﴾", ISAD_TXT):
    g = m.group(1).strip()
    if re.fullmatch(r"\d+/\d+", g):
        PG_MARKS.append((m.start(), g))
        continue
    if m.start() < 6800:
        continue
    # Fix PDF shadda-space artifacts inside matan brackets (e.g. "أوّ ل" -> "أول")
    g_fixed = re.sub(r"([\u0651])\s+", r"\1", g)
    ng = norm_ar(g_fixed)
    if not ng or ng in SKIP_HDR:
        continue
    ws = ng.split()
    for w in ws:
        # Merge isolated "و" with following word when consecutive
        ISAD_WORDS.append((w, m.start()))

# Manual exact offsets for 1 PDF typo where opening ﴿ was omitted before تنجيس المسجد
MANUAL_ISAD_POS = {
    "09-015": ISAD_TXT.find("تنجيس المسجد وتقذيره"),
}


def pg_at(pos):
    cur = "1/1"
    for p, lbl in PG_MARKS:
        if p <= pos:
            cur = lbl
        else:
            break
    return cur


BAB_OUT = []
PETA_SUMBER = {}
all_flat = []
max_chunk = 0

for kn, bg, id_bab, ar_bab, units in BAB_SPEC:
    u_list = []
    for ui, (title, jn, mt_plain, awal_refs, anc_s, anc_e, isad_pg) in enumerate(units, 1):
        uid = f"{kn:02d}-{ui:03d}"
        mt_html = split_chunks(mt_plain)
        ps = re.findall(r"<p>(.*?)</p>", mt_html, re.S)
        for p in ps:
            al = alat.ar_len(p)
            if al > max_chunk:
                max_chunk = al
            assert al <= 450, f"{uid} chunk terlalu panjang: {al}"
        L = alat.ar_len(mt_html)
        olen = orig_len(awal_refs)
        u_obj = {
            "id": uid,
            "title": title,
            "jn": jn,
            "mt": mt_html,
            "len": L,
            "orig_ex_len": olen,
            "pg": isad_pg,
        }
        u_list.append(u_obj)
        all_flat.append((uid, title, mt_plain, awal_refs, isad_pg, u_obj))
    BAB_OUT.append({
        "kn": kn,
        "bg": bg,
        "id": id_bab,
        "ar": ar_bab,
        "u": u_list,
    })

# Match each unit sequentially to its exact start position in isad_ar_rafiq.txt
cur_widx = 0
unit_starts = []
for uid, title, mt_plain, awal_refs, isad_pg, u_obj in all_flat:
    if uid in MANUAL_ISAD_POS and MANUAL_ISAD_POS[uid] >= 0:
        pos = MANUAL_ISAD_POS[uid]
        # advance cur_widx to match pos
        while cur_widx < len(ISAD_WORDS) and ISAD_WORDS[cur_widx][1] < pos:
            cur_widx += 1
        unit_starts.append(pos)
        continue
    uw = norm_ar(mt_plain).split()
    # Expand leading "و" on words so "ولبس" also matches ("و", "لبس")
    found = -1
    for try_off in range(min(3, len(uw))):
        key = uw[try_off:try_off + 5]
        first_cands = {key[0]}
        if key[0].startswith("و") and len(key[0]) > 2:
            first_cands.add(key[0][1:])
        for i in range(max(0, cur_widx - 5), len(ISAD_WORDS) - 2):
            w0 = ISAD_WORDS[i][0]
            if w0 not in first_cands:
                # also check if w0 == "و" and next == key[0][1:]
                if not (w0 == "و" and key[0].startswith("و") and i + 1 < len(ISAD_WORDS) and ISAD_WORDS[i + 1][0] == key[0][1:]):
                    continue
            win = [ISAD_WORDS[j][0] for j in range(i, min(len(ISAD_WORDS), i + 10))]
            win_set = set(win)
            # also add joined "و"+next pairs
            for j in range(len(win) - 1):
                if win[j] == "و":
                    win_set.add("و" + win[j + 1])
            hits = sum(1 for k in key[1:] if k in win_set or (k.startswith("و") and k[1:] in win_set))
            if hits >= min(3, len(key) - 1):
                found = i
                break
        if found >= 0:
            break
    if found >= 0:
        cur_widx = found + 1
        unit_starts.append(ISAD_WORDS[found][1])
    else:
        unit_starts.append(-1)

# Build PETA_SUMBER with exact start/end slices and auto-computed Is'ad Juz/page range
for i, (uid, title, mt_plain, awal_refs, isad_pg, u_obj) in enumerate(all_flat):
    p_s = unit_starts[i]
    p_e = unit_starts[i + 1] if i + 1 < len(unit_starts) else len(ISAD_TXT)
    PETA_SUMBER[uid] = {
        "title": title,
        "isad_pg": isad_pg,
        "isad_start": p_s,
        "isad_end": p_e,
        "isad_len": max(0, p_e - p_s) if p_s >= 0 and p_e >= 0 else 0,
        "awal_refs": [list(r) if isinstance(r, tuple) else r for r in awal_refs],
        "extra_awal_refs": EXTRA_AWAL_REFS.get(uid, []),
    }

data_out = {"BAGIAN": BAGIAN, "BAB": BAB_OUT}
(KDIR / "data.json").write_text(json.dumps(data_out, ensure_ascii=False, indent=2), encoding="utf-8")
(KDIR / "sumber" / "peta_sumber.json").write_text(json.dumps(PETA_SUMBER, ensure_ascii=False, indent=2), encoding="utf-8")

miss = [uid for uid, v in PETA_SUMBER.items() if v["isad_start"] < 0 or v["isad_end"] < 0 or v["isad_end"] <= v["isad_start"]]
print(f"BERHASIL! {len(BAB_OUT)} Bab, {len(all_flat)} Bahasan, max chunk = {max_chunk} huruf Arab.")
print(f"Total huruf Arab matan murni: {sum(u['len'] for b in BAB_OUT for u in b['u'])}")
print(f"Anchor Is'ad tidak ketemu / invalid ({len(miss)}): {miss}")

