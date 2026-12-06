#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ekstraktor presisi awal/Khulashah Nuril Yaqin - Jilid 1..3.html -> data.json & peta_awal.json.

Menjaga 100% kata matan Arab, memisahkan hasyiyah pengarang ke popup fn (<sup class="fn">),
memecah paragraf Arab > 450 huruf (alat.ar_len) pada batas kalimat alami secara 1-ke-1
dengan terjemahnya, dan mengunci orig_ex_len anti-turun-mutu secara akurat.
"""
import html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'shared'))
import alat

KDIR = pathlib.Path(__file__).resolve().parent
AWAL = ROOT / 'awal'

AR_DIGITS = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
LAT_TO_AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')


def clean_ws(s):
    return re.sub(r'\s+', ' ', html.unescape(s or '')).strip()


def strip_tags(s):
    return clean_ws(re.sub(r'<[^>]+>', ' ', s or ''))


def split_sentence_pair(ar_html, tr_html, max_ar=440):
    """Pecah satu pasang (ar_html, tr_html) jika alat.ar_len(ar_html) > max_ar.
    Mengembalikan daftar tuple [(ar_p, tr_p), ...] dengan alat.ar_len(ar_p) <= 450.
    """
    if alat.ar_len(ar_html) <= max_ar:
        return [(ar_html, tr_html)]

    # Split Arab pada batas kalimat (. atau ! atau ?) lalu koma (،) bila masih panjang
    def split_ar_chunks(s):
        # Pisahkan berdasarkan kalimat yang diakhiri titik (bukan di dalam tag)
        parts = re.split(r'(?<=[.؟!])\s+', s.strip())
        # Jika hanya 1 kalimat super panjang, pecah pada koma Arab '، '
        if len(parts) == 1:
            parts = re.split(r'(?<=،)\s+', s.strip())
        chunks, cur = [], ''
        for p in parts:
            cand = (cur + ' ' + p).strip() if cur else p
            if cur and alat.ar_len(cand) > max_ar:
                chunks.append(cur)
                cur = p
            else:
                cur = cand
        if cur:
            chunks.append(cur)
        # Cek sekali lagi jika masih ada chunk > max_ar (pecah di koma Arab)
        final = []
        for ch in chunks:
            if alat.ar_len(ch) <= max_ar:
                final.append(ch)
            else:
                sub = re.split(r'(?<=،)\s+', ch)
                c2 = ''
                for sp in sub:
                    cand = (c2 + ' ' + sp).strip() if c2 else sp
                    if c2 and alat.ar_len(cand) > max_ar:
                        final.append(c2)
                        c2 = sp
                    else:
                        c2 = cand
                if c2:
                    final.append(c2)
        return final

    ar_chunks = split_ar_chunks(ar_html)
    n = len(ar_chunks)
    if n == 1:
        return [(ar_html, tr_html)]

    # Pecah terjemah secara proporsional pada batas kalimat (. ! ?) atau (; / ,)
    tr_sents = re.split(r'(?<=[.?!])\s+', tr_html.strip())
    if len(tr_sents) < n:
        tr_sents = re.split(r'(?<=[.;?!])\s+', tr_html.strip())
    if len(tr_sents) < n:
        tr_sents = re.split(r'(?<=,)\s+', tr_html.strip())

    # Alokasikan kalimat terjemah sesuai proporsi panjang ar_chunks
    ar_lens = [max(1, alat.ar_len(c)) for c in ar_chunks]
    tot_ar = sum(ar_lens)
    tot_tr = max(1, sum(len(s) for s in tr_sents))
    tr_chunks = []
    idx = 0
    for i in range(n):
        if i == n - 1:
            tr_chunks.append(' '.join(tr_sents[idx:]).strip())
        else:
            target = tot_tr * (ar_lens[i] / tot_ar)
            cur_s, cur_l = [], 0
            rem_slots = n - i - 1
            while idx < len(tr_sents) - rem_slots:
                s = tr_sents[idx]
                if cur_s and abs(cur_l + len(s) - target) > abs(cur_l - target):
                    break
                cur_s.append(s)
                cur_l += len(s)
                idx += 1
                if cur_l >= target * 0.85:
                    break
            if not cur_s and idx < len(tr_sents):
                cur_s.append(tr_sents[idx])
                idx += 1
            tr_chunks.append(' '.join(cur_s).strip())

    # Pastikan tag inline (<em>, <strong>) seimbang pada tiap potongan terjemah
    for tag in ('em', 'strong'):
        opened = False
        for i in range(len(tr_chunks)):
            s = tr_chunks[i]
            if opened:
                s = f'<{tag}>' + s
            opens = len(re.findall(rf'<{tag}\b[^>]*>', s))
            closes = len(re.findall(rf'</{tag}>', s))
            if opens > closes:
                s = s + f'</{tag}>'
                opened = True
            else:
                opened = False
            tr_chunks[i] = s

    out = []
    for a, t in zip(ar_chunks, tr_chunks):
        out.append((a.strip(), t.strip() or '…'))
    return out


def normalize_inline_ar(s):
    s = re.sub(r'<span class="kitab-num">([^<]+)</span>', r'<span class="mt-num">\1</span>', s)
    s = re.sub(r'<span class="kitab-saw"[^>]*>([^<]+)</span>', r'\1', s)
    s = re.sub(r'<span data-quran=""[^>]*>(.*?)</span>', r'\1', s, flags=re.S)
    s = re.sub(r'\s+', ' ', s).strip()
    return s


def normalize_inline_tr(s):
    s = re.sub(r'<span class="kitab-num">([^<]+)</span>', r'<span class="mt-num">\1</span>', s)
    s = re.sub(r'<span class="kitab-saw"[^>]*>([^<]+)</span>', r'\1', s)
    s = re.sub(r'<span class="ar-inline"[^>]*>(.*?)</span>', r'\1', s, flags=re.S)
    s = re.sub(r'\s+', ' ', s).strip()
    return s


def parse_j12_article(key, body, jilid):
    m_h1 = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S)
    title = strip_tags(m_h1.group(1)) if m_h1 else key
    m_tar = re.search(r'class="ttl-ar"[^>]*>(.*?)</', body, re.S)
    tar = strip_tags(m_tar.group(1)) if m_tar else ''
    m_ey = re.search(r'class="eyebrow"[^>]*>(.*?)</', body, re.S)
    eyebrow = strip_tags(m_ey.group(1)) if m_ey else ''

    # Ambil bagian teks utama (tanpa duplikasi di -isi)
    if f'id="{key}-teks"' in body:
        seg = body.split(f'id="{key}-teks"', 1)[1]
        if f'id="{key}-isi"' in seg:
            seg = seg.split(f'id="{key}-isi"', 1)[0]
    else:
        seg = body
        if '<section class="kitab-syarah' in seg:
            seg = seg.split('<section class="kitab-syarah', 1)[0]

    raw_pairs = re.findall(r'<div class="pair">(.*?)</section>\s*</div>', seg, re.S)
    mt_ps, tr_ps, fn_list = [], [], []
    fn_num = 0

    for p in raw_pairs:
        m_ar = re.search(r'<div class="arabic"[^>]*>(.*?)</div>', p, re.S)
        m_tr = re.search(r'<section class="translation[^"]*"[^>]*>(.*?)$', p, re.S)
        if not m_ar or not m_tr:
            continue
        ar_blk = m_ar.group(1)
        tr_blk = m_tr.group(1)

        # Ekstrak kitab-hsy dari ar_blk & tr_blk
        ar_hsys = re.findall(r'<p class="kitab-hsy">(.*?)</p>', ar_blk, re.S)
        tr_hsys = re.findall(r'<p class="kitab-hsy">(.*?)</p>', tr_blk, re.S)
        ar_main = re.sub(r'<p class="kitab-hsy">.*?</p>', '', ar_blk, flags=re.S)
        tr_main = re.sub(r'<p class="kitab-hsy">.*?</p>', '', tr_blk, flags=re.S)

        ar_p_list = re.findall(r'<p[^>]*>(.*?)</p>', ar_main, re.S)
        tr_p_list = re.findall(r'<p[^>]*>(.*?)</p>', tr_main, re.S)

        # Pasangkan paragraf dalam pair ini
        if len(ar_p_list) != len(tr_p_list):
            ar_p_list = [' '.join(ar_p_list)]
            tr_p_list = [' '.join(tr_p_list)]

        # Siapkan sup fn jika ada hasyiyah pada pair ini
        sup_tags = ''
        for hi in range(max(len(ar_hsys), len(tr_hsys))):
            fn_num += 1
            h_ar = ar_hsys[hi] if hi < len(ar_hsys) else ''
            h_tr = tr_hsys[hi] if hi < len(tr_hsys) else ''
            h_ar = re.sub(r'<span class="kitab-hsy-k">.*?</span>', '', h_ar, flags=re.S)
            h_tr = re.sub(r'<span class="kitab-hsy-k">.*?</span>', '', h_tr, flags=re.S)
            h_ar_clean = strip_tags(h_ar)
            h_tr_clean = normalize_inline_tr(h_tr)
            fn_list.append({
                'n': fn_num,
                'h': h_ar_clean,
                'id': f'<p>{h_tr_clean}</p>',
                'src': 'Hasyiyah Pengarang (Syekh Umar Abdul Jabbar)'
            })
            sup_tags += f'<sup class="fn">{fn_num}</sup>'

        for idx_p, (a_raw, t_raw) in enumerate(zip(ar_p_list, tr_p_list)):
            a_norm = normalize_inline_ar(a_raw)
            t_norm = normalize_inline_tr(t_raw)
            # Tempelkan penanda sup fn di akhir paragraf terakhir pada pair ini
            if idx_p == len(ar_p_list) - 1 and sup_tags:
                a_norm = a_norm + sup_tags
                t_norm = t_norm + sup_tags
            for a_c, t_c in split_sentence_pair(a_norm, t_norm):
                mt_ps.append(f'<p>{a_c}</p>')
                tr_ps.append(f'<p>{t_c}</p>')

    # Hitung orig_ex_len (tanpa duplikasi matan/terjemah)
    b_no_mt = re.sub(rf'<section class="part"[^>]*id="{re.escape(key)}-teks"[^>]*>.*?</section>(?=\s*<section)', '', body, flags=re.S)
    b_no_mt = re.sub(r'<section class="matan[^"]*"[^>]*>.*?</section>', '', b_no_mt, flags=re.S)
    b_no_mt = re.sub(r'<section class="translation[^"]*"[^>]*>.*?</section>', '', b_no_mt, flags=re.S)
    b_no_mt = re.sub(r'<div class="peta-fasal">.*?</div>', '', b_no_mt, flags=re.S)
    b_no_mt = re.sub(r'<header class="kepala-fasal">.*?</header>', '', b_no_mt, flags=re.S)
    orig_ex_len = alat.text_len(b_no_mt)

    # Ekstrak komponen sumber untuk peta_awal.json
    def get_sec_by_id(suffix):
        m = re.search(rf'<section[^>]*id="{re.escape(key)}-{suffix}"[^>]*>(.*?)(?=<section class="part"|$)', body, re.S)
        return m.group(1).strip() if m else ''

    # Ekstrak As'ilah & Khulashah dars dari -latihan
    lat_html = get_sec_by_id('latihan')
    asilah_ar, asilah_tr, kh_ar, kh_tr = '', '', '', ''
    if lat_html:
        lpairs = re.findall(r'<div class="pair">(.*?)</section>\s*</div>', lat_html, re.S)
        for lp in lpairs:
            la = re.search(r'<div class="arabic"[^>]*>(.*?)</div>', lp, re.S)
            lt = re.search(r'<section class="translation[^"]*"[^>]*>(.*?)$', lp, re.S)
            if not la or not lt:
                continue
            la_s, lt_s = la.group(1), lt.group(1)
            if 'أَسْئِلَة' in la_s or 'أسئلة' in la_s:
                asilah_ar = strip_tags(re.sub(r'<h3[^>]*>.*?</h3>', '', la_s, flags=re.S))
                asilah_tr = strip_tags(re.sub(r'<h3[^>]*>.*?</h3>', '', lt_s, flags=re.S))
            elif 'خُلَاصَة' in la_s or 'خلاصة' in la_s:
                kh_ar = strip_tags(re.sub(r'<h3[^>]*>.*?</h3>', '', la_s, flags=re.S))
                kh_tr = strip_tags(re.sub(r'<h3[^>]*>.*?</h3>', '', lt_s, flags=re.S))

    return {
        'src_key': key,
        'jilid': jilid,
        'title': title,
        'tar': tar,
        'eyebrow': eyebrow,
        'mt': ''.join(mt_ps),
        'tr': ''.join(tr_ps),
        'fn': fn_list,
        'orig_ex_len': orig_ex_len,
        'asilah': {'ar': asilah_ar, 'tr': asilah_tr} if asilah_ar else None,
        'khulashah_dars': {'ar': kh_ar, 'tr': kh_tr} if kh_ar else None,
        'raw_sections': {
            'pengantar': strip_tags(get_sec_by_id('pengantar')),
            'isi_len': len(get_sec_by_id('isi')),
            'aswaja': strip_tags(get_sec_by_id('aswaja')),
            'hf': strip_tags(get_sec_by_id('hf')),
            'hikmah': strip_tags(get_sec_by_id('hikmah')),
        }
    }


def parse_j3_article(key, body):
    m_h1 = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S)
    title = strip_tags(m_h1.group(1)) if m_h1 else key
    m_tar = re.search(r'class="ttl-ar"[^>]*>(.*?)</', body, re.S)
    tar = strip_tags(m_tar.group(1)) if m_tar else ''
    m_ey = re.search(r'class="eyebrow"[^>]*>(.*?)</', body, re.S)
    eyebrow = strip_tags(m_ey.group(1)) if m_ey else ''

    # Ekstrak catatan kaki kitab (sec-kaki)
    fn_list = []
    m_kaki = re.search(r'<section class="part sec-kaki[^"]*"[^>]*>(.*?)</section>', body, re.S)
    if m_kaki:
        for kb in m_kaki.group(1).split('<div class="kaki">')[1:]:
            m_fa = re.search(r'<div class="f-ar[^"]*"[^>]*>(.*?)</div>', kb, re.S)
            m_fi = re.search(r'<div class="f-id[^"]*"[^>]*>(.*?)</div>', kb, re.S)
            num_m = re.search(r'<span class="num">\(([٠-٩\d]+)\)</span>', kb)
            n_val = int(num_m.group(1).translate(AR_DIGITS)) if num_m else (len(fn_list) + 1)
            ar_txt = strip_tags(re.sub(r'<span class="num">.*?</span>', '', m_fa.group(1))) if m_fa else ''
            id_txt = normalize_inline_tr(re.sub(r'<span class="num">.*?</span>', '', m_fi.group(1))) if m_fi else ''
            id_txt = re.sub(r'^<span class="tj[^"]*">(.*)</span>$', r'\1', id_txt.strip(), flags=re.S)
            fn_list.append({
                'n': n_val,
                'h': ar_txt,
                'id': f'<p>{id_txt}</p>',
                'src': 'Catatan Kaki Pengarang (Syekh Umar Abdul Jabbar)'
            })
    valid_fns = {x['n'] for x in fn_list}

    def replace_fn_ref(s):
        def _sub(m):
            n = int(m.group(1).translate(AR_DIGITS))
            return f'<sup class="fn">{n}</sup>' if n in valid_fns else m.group(0)
        return re.sub(r'\(([٠-٩\d]+)\)', _sub, s)

    # Ekstrak sec-teks
    m_teks = re.search(r'<section class="part sec-teks"[^>]*>(.*?)</section>', body, re.S)
    mt_ps, tr_ps = [], []
    if m_teks:
        for pb in re.split(r'<div class="pair\b[^>]*>', m_teks.group(1))[1:]:
            m_fa = re.search(r'<div class="f-ar[^"]*"[^>]*>(.*?)</div>', pb, re.S)
            m_fi = re.search(r'<div class="f-id[^"]*"[^>]*>(.*?)</div>', pb, re.S)
            if not m_fa or not m_fi:
                continue
            fa = m_fa.group(1)
            fi = m_fi.group(1)
            num_ar_m = re.search(r'<span class="num">([^<]+)</span>', fa)
            num_tr_m = re.search(r'<span class="num">([^<]+)</span>', fi)
            fa_txt = re.sub(r'<span class="num">.*?</span>', '', fa).strip()
            fi_txt = re.sub(r'<span class="num">.*?</span>', '', fi).strip()
            fa_txt = re.sub(r'^<span class="ar[^"]*"[^>]*>(.*)</span>$', r'\1', fa_txt, flags=re.S)
            fi_txt = re.sub(r'^<span class="tj[^"]*"[^>]*>(.*)</span>$', r'\1', fi_txt, flags=re.S)
            fa_txt = replace_fn_ref(normalize_inline_ar(fa_txt))
            fi_txt = replace_fn_ref(normalize_inline_tr(fi_txt))
            if num_ar_m:
                fa_txt = f'<span class="mt-num">{num_ar_m.group(1).strip()}</span> ' + fa_txt
            if num_tr_m:
                lat_num = num_tr_m.group(1).strip().translate(AR_DIGITS)
                fi_txt = f'<span class="mt-num">{lat_num}</span> ' + fi_txt
            for a_c, t_c in split_sentence_pair(fa_txt, fi_txt):
                mt_ps.append(f'<p>{a_c}</p>')
                tr_ps.append(f'<p>{t_c}</p>')

    # Hitung orig_ex_len (tanpa sec-teks, sec-kaki, kepala-fasal)
    b_no_mt = re.sub(r'<section class="part sec-teks"[^>]*>.*?</section>', '', body, flags=re.S)
    b_no_mt = re.sub(r'<section class="part sec-kaki[^"]*"[^>]*>.*?</section>', '', b_no_mt, flags=re.S)
    b_no_mt = re.sub(r'<header[^>]*>.*?</header>', '', b_no_mt, flags=re.S)
    orig_ex_len = alat.text_len(b_no_mt)

    # Ekstrak asilah
    m_as = re.search(r'<section class="part sec-asilah[^"]*"[^>]*>(.*?)</section>', body, re.S)
    asilah = None
    if m_as:
        as_b = m_as.group(1)
        m_aa = re.search(r'class="ar[^"]*"[^>]*>(.*?)</', as_b, re.S)
        # ambil seluruh teks Arab & Indonesia
        aa = ' '.join(strip_tags(x) for x in re.findall(r'<div class="f-ar[^"]*"[^>]*>(.*?)</div>', as_b, re.S))
        at = ' '.join(strip_tags(x) for x in re.findall(r'<div class="f-id[^"]*"[^>]*>(.*?)</div>', as_b, re.S))
        if not aa:
            # cek format lain di sec-asilah
            ps = [strip_tags(x) for x in re.findall(r'<p[^>]*>(.*?)</p>', as_b, re.S)]
            aa = ' '.join(p for p in ps if alat.ar_len(p) > 20)
            at = ' '.join(p for p in ps if alat.ar_len(p) <= 20)
        asilah = {'ar': aa, 'tr': at}

    return {
        'src_key': key,
        'jilid': 3,
        'title': title,
        'tar': tar,
        'eyebrow': eyebrow,
        'mt': ''.join(mt_ps),
        'tr': ''.join(tr_ps),
        'fn': fn_list,
        'orig_ex_len': orig_ex_len,
        'asilah': asilah,
        'khulashah_dars': None,
        'raw_sections': {
            'penjelasan_len': len(re.search(r'<section class="part sec-penjelasan[^"]*"[^>]*>(.*?)</section>', body, re.S).group(1)) if 'sec-penjelasan' in body else 0,
            'aswaja_len': len(re.search(r'<section class="part sec-aswaja[^"]*"[^>]*>(.*?)</section>', body, re.S).group(1)) if 'sec-aswaja' in body else 0,
            'fallacy_len': len(re.search(r'<section class="part sec-fallacy[^"]*"[^>]*>(.*?)</section>', body, re.S).group(1)) if 'sec-fallacy' in body else 0,
        }
    }


def load_articles(fname):
    txt = (AWAL / fname).read_text(encoding='utf-8')
    out = {}
    for attrs, body in re.findall(r'<article\b([^>]*)>(.*?)</article>', txt, re.S):
        m_id = re.search(r'data-key="([^"]+)"|id="([^"]+)"', attrs)
        key = (m_id.group(1) or m_id.group(2)) if m_id else None
        if key:
            out[key] = body
    return out


def main():
    j1 = load_articles('Khulashah Nuril Yaqin - Jilid 1.html')
    j2 = load_articles('Khulashah Nuril Yaqin - Jilid 2.html')
    j3 = load_articles('Khulashah Nuril Yaqin - Jilid 3.html')

    BAGIAN = [
        {'id': 'Jilid 1 · Periode Makkah (Sebelum & Awal Kenabian)', 'ar': 'الْجُزْءُ الْأَوَّلُ · الْعَهْدُ الْمَكِّيُّ'},
        {'id': 'Jilid 2 · Periode Madinah (Tahun 1–11 H & Sifat Nabi ﷺ)', 'ar': 'الْجُزْءُ الثَّانِي · الْعَهْدُ الْمَدَنِيُّ'},
        {'id': "Jilid 3 · Sirah al-Khulafa' ar-Rasyidin", 'ar': 'الْجُزْءُ الثَّالِثُ · سِيرَةُ الْخُلَفَاءِ الرَّاشِدِينَ'},
    ]

    SPEC = [
        # JILID 1 (bg=0, Bab 0..4)
        (0, 0, 'Mukadimah Kitab', 'مُقَدِّمَةُ الْكِتَابِ', 1, ['j1-muqaddimah']),
        (1, 0, 'Periode Pertama · Kelahiran hingga Menjelang Kerasulan', 'الدَّوْرُ الْأَوَّلُ مِنْ حَيَاتِهِ ﷺ', 1,
         [f'j1-d{i:02d}' for i in range(1, 12)] + ['j1-khulashah1']),
        (2, 0, 'Periode Kedua (I) · Permulaan Wahyu dan Dakwah di Makkah', 'الدَّوْرُ الثَّانِي · بِدَايَةُ الْوَحْيِ وَالدَّعْوَةِ', 1,
         [f'j1-d{i:02d}' for i in range(12, 24)]),
        (3, 0, "Periode Kedua (II) · Habasyah, Tahun Kesedihan, dan Isra' Mi'raj", 'الدَّوْرُ الثَّانِي · الْحَبَشَةُ وَعَامُ الْحُزْنِ وَالْإِسْرَاءُ', 1,
         [f'j1-d{i:02d}' for i in range(24, 36)]),
        (4, 0, "Periode Kedua (III) · Bai'at Aqabah dan Hijrah ke Madinah", 'الدَّوْرُ الثَّانِي · بَيْعَةُ الْعَقَبَةِ وَالْهِجْرَةُ', 1,
         [f'j1-d{i:02d}' for i in range(36, 49)] + ['j1-khulashah2']),

        # JILID 2 (bg=1, Bab 5..16)
        (5, 1, 'Tahun Pertama Hijriah', 'السَّنَةُ الْأُولَى مِنَ الْهِجْرَةِ', 2, ['j2-d01', 'j2-d02', 'j2-d03', 'j2-kh1']),
        (6, 1, 'Tahun Kedua Hijriah', 'السَّنَةُ الثَّانِيَةُ مِنَ الْهِجْرَةِ', 2, ['j2-d04', 'j2-d05', 'j2-d06', 'j2-d07', 'j2-kh2']),
        (7, 1, 'Tahun Ketiga Hijriah', 'السَّنَةُ الثَّالِثَةُ مِنَ الْهِجْرَةِ', 2, ['j2-d08', 'j2-d09', 'j2-d10', 'j2-d11', 'j2-d12', 'j2-kh3']),
        (8, 1, 'Tahun Keempat Hijriah', 'السَّنَةُ الرَّابِعَةُ مِنَ الْهِجْرَةِ', 2, ['j2-d13', 'j2-d14', 'j2-kh4']),
        (9, 1, 'Tahun Kelima Hijriah', 'السَّنَةُ الْخَامِسَةُ مِنَ الْهِجْرَةِ', 2, [f'j2-d{i:02d}' for i in range(15, 22)] + ['j2-kh5']),
        (10, 1, 'Tahun Keenam Hijriah', 'السَّنَةُ السَّادِسَةُ مِنَ الْهِجْرَةِ', 2, ['j2-d22', 'j2-d23', 'j2-d24', 'j2-kh6']),
        (11, 1, 'Tahun Ketujuh Hijriah', 'السَّنَةُ السَّابِعَةُ مِنَ الْهِجْرَةِ', 2, ['j2-d25', 'j2-d26', 'j2-d27', 'j2-d28', 'j2-kh7']),
        (12, 1, 'Tahun Kedelapan Hijriah', 'السَّنَةُ الثَّامِنَةُ مِنَ الْهِجْرَةِ', 2, [f'j2-d{i:02d}' for i in range(29, 37)] + ['j2-kh8']),
        (13, 1, 'Tahun Kesembilan Hijriah', 'السَّنَةُ التَّاسِعَةُ مِنَ الْهِجْرَةِ', 2, ['j2-d37', 'j2-d38', 'j2-d39', 'j2-kh9']),
        (14, 1, 'Tahun Kesepuluh Hijriah', 'السَّنَةُ الْعَاشِرَةُ مِنَ الْهِجْرَةِ', 2, ['j2-d40', 'j2-d41', 'j2-d42', 'j2-kh10']),
        (15, 1, 'Tahun Kesebelas Hijriah', 'السَّنَةُ الْحَادِيَةَ عَشْرَةَ مِنَ الْهِجْرَةِ', 2, ['j2-d43', 'j2-d44', 'j2-d45', 'j2-d46', 'j2-kh11']),
        (16, 1, 'Keluarga, Rupa, Akhlak, dan Mukjizat Rasulullah ﷺ', 'أَهْلُ بَيْتِهِ وَأَخْلَاقُهُ وَمُعْجِزَاتُهُ ﷺ', 2,
         ['j2-d47', 'j2-d48', 'j2-d49', 'j2-d50', 'j2-d51', 'j2-mujizat']),

        # JILID 3 (bg=2, Bab 17..21)
        (17, 2, "Muqaddimah dan Pengantar Khulafa' Rasyidin", 'الْمُقَدِّمَةُ وَالْخُلَفَاءُ الرَّاشِدُونَ', 3, ['muqaddimah', 'dars-01']),
        (18, 2, "Kekhalifahan Abu Bakar ash-Shiddiq radhiyallahu 'anhu", 'خِلَافَةُ أَبِي بَكْرٍ الصِّدِّيقِ رَضِيَ اللَّهُ عَنْهُ', 3,
         [f'dars-{i:02d}' for i in range(2, 13)] + ['ringkasan-abu-bakar']),
        (19, 2, "Kekhalifahan Umar bin al-Khaththab radhiyallahu 'anhu", 'خِلَافَةُ عُمَرَ بْنِ الْخَطَّابِ رَضِيَ اللَّهُ عَنْهُ', 3,
         [f'dars-{i:02d}' for i in range(13, 27)] + ['ringkasan-umar']),
        (20, 2, "Kekhalifahan Utsman bin Affan radhiyallahu 'anhu", 'خِلَافَةُ عُثْمَانَ بْنِ عَفَّانَ رَضِيَ اللَّهُ عَنْهُ', 3,
         [f'dars-{i:02d}' for i in range(27, 31)] + ['ringkasan-utsman']),
        (21, 2, "Kekhalifahan Ali bin Abi Thalib dan al-Hasan radhiyallahu 'anhuma", 'خِلَافَةُ عَلِيِّ بْنِ أَبِي طَالِبٍ وَالْحَسَنِ رَضِيَ اللَّهُ عَنْهُمَا', 3,
         [f'dars-{i:02d}' for i in range(31, 41)] + ['ringkasan-ali']),
    ]

    BAB = []
    PETA = {}
    tot_units = 0
    tot_fn = 0
    max_chunk_seen = 0
    pair_mismatch = []
    tag_errs = []

    for kn, bg, bid, bar, jnum, keys in SPEC:
        src_map = {1: j1, 2: j2, 3: j3}[jnum]
        units = []
        for idx, k in enumerate(keys, 1):
            uid = f'{kn:02d}-{idx:03d}'
            body = src_map[k]
            parsed = parse_j12_article(k, body, jnum) if jnum in (1, 2) else parse_j3_article(k, body)

            # Tentukan jn default
            if 'muqaddimah' in k or 'khulashah' in k or re.match(r'j2-kh\d+$', k) or k.startswith('ringkasan-'):
                jn = 'bayan'
            elif k in ('j2-mujizat',):
                jn = 'dalil'
            elif k in ('j2-d50', 'j2-d51', 'dars-23'):
                jn = 'adab'
            elif k in ('j2-d07', 'j2-d20', 'j2-d21', 'dars-01'):
                jn = 'hukum'
            else:
                jn = 'kisah'

            # Cek kualitas mt & tr
            mt_ps = re.findall(r'<p\b[^>]*>.*?</p>', parsed['mt'], re.S)
            tr_ps = re.findall(r'<p\b[^>]*>.*?</p>', parsed['tr'], re.S)
            if len(mt_ps) != len(tr_ps):
                pair_mismatch.append((uid, k, len(mt_ps), len(tr_ps)))
            for p in mt_ps:
                al = alat.ar_len(p)
                if al > max_chunk_seen:
                    max_chunk_seen = al
                if al > 450:
                    print(f'WARN >450: {uid} ({k}) ar_len={al}')
            tb1 = alat.tag_balance(parsed['mt'])
            tb2 = alat.tag_balance(parsed['tr'])
            if tb1 or tb2:
                tag_errs.append((uid, k, tb1, tb2))

            # Tentukan pg label (mis. Jilid 1 · Dars 8)
            if 'muqaddimah' in k:
                pg = f'Jilid {jnum} · Muqaddimah'
            elif 'khulashah1' in k:
                pg = 'Jilid 1 · Ringkasan Periode I'
            elif 'khulashah2' in k:
                pg = 'Jilid 1 · Ringkasan Periode II'
            elif re.match(r'j2-kh(\d+)$', k):
                pg = f"Jilid 2 · Ringkasan Tahun {re.match(r'j2-kh(\d+)$', k).group(1)} H"
            elif k == 'j2-mujizat':
                pg = 'Jilid 2 · Penutup Mukjizat'
            elif k.startswith('ringkasan-'):
                pg = f'Jilid 3 · Ringkasan Khalifah'
            else:
                dm = re.search(r'(\d+)$', k)
                pg = f'Jilid {jnum} · Pelajaran {int(dm.group(1))}' if dm else f'Jilid {jnum}'

            u = {
                'id': uid,
                'title': parsed['title'],
                'tar': parsed['tar'],
                'jn': jn,
                'pg': pg,
                'mt': parsed['mt'],
                'len': alat.ar_len(parsed['mt']),
                'orig_ex_len': parsed['orig_ex_len'],
                'hd': 0,
            }
            if parsed['fn']:
                u['fn'] = parsed['fn']
                tot_fn += len(parsed['fn'])
            units.append(u)
            tot_units += 1

            PETA[uid] = {
                'src_file': f'Khulashah Nuril Yaqin - Jilid {jnum}.html',
                'src_key': k,
                'jilid': jnum,
                'kn': kn,
                'pg': pg,
                'title': parsed['title'],
                'tar': parsed['tar'],
                'mt': parsed['mt'],
                'tr_awal': parsed['tr'],
                'fn': parsed['fn'],
                'orig_ex_len': parsed['orig_ex_len'],
                'asilah': parsed['asilah'],
                'khulashah_dars': parsed['khulashah_dars'],
            }

        BAB.append({
            'kn': kn,
            'bg': bg,
            'id': bid,
            'ar': bar,
            'heads': [],
            'u': units,
        })

    # Simpan data.json & peta_awal.json
    (KDIR / 'data.json').write_text(
        json.dumps({'BAGIAN': BAGIAN, 'BAB': BAB}, ensure_ascii=False, indent=2),
        encoding='utf-8'
    )
    (KDIR / 'peta_awal.json').write_text(
        json.dumps(PETA, ensure_ascii=False, indent=2),
        encoding='utf-8'
    )

    print(f'SELESAI: {len(BAB)} bab, {tot_units} bahasan, {tot_fn} hasyiyah/catatan pengarang')
    print(f'Max ar_len per paragraf: {max_chunk_seen} (batas 450)')
    print(f'Pair mismatch: {len(pair_mismatch)} {pair_mismatch[:5]}')
    print(f'Tag errors: {len(tag_errs)} {tag_errs[:5]}')


if __name__ == '__main__':
    main()
