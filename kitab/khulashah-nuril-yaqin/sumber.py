#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pembaca file awal/ Khulashah Nuril Yaqin (Jilid 1–3). Hanya MEMBACA awal/, tidak pernah mengubahnya.

Pakai:
  python3 kitab/khulashah-nuril-yaqin/sumber.py daftar            -> daftar semua halaman awal
  python3 kitab/khulashah-nuril-yaqin/sumber.py lihat j1-d03       -> matan+terjemah dan syarah awal (teks) satu halaman
  python3 kitab/khulashah-nuril-yaqin/sumber.py lihat 3:dars-14    -> (awalan jilid wajib untuk Jilid 3: dars-*, muqaddimah, ringkasan-*)
"""
import pathlib, re, sys
from bs4 import BeautifulSoup, NavigableString

ROOT = pathlib.Path(__file__).resolve().parents[2]
AWAL = ROOT / 'awal'
_CACHE = {}


def soup(j):
    if j not in _CACHE:
        f = AWAL / ('Khulashah Nuril Yaqin - Jilid %d.html' % j)
        _CACHE[j] = BeautifulSoup(f.read_text(encoding='utf-8'), 'html.parser')
    return _CACHE[j]


def articles(j):
    return soup(j).select('#view > article.page')


def article(j, pid):
    a = soup(j).find('article', id=pid)
    if a is None:
        raise KeyError('%d:%s' % (j, pid))
    return a


def text_len(h):
    return len(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h or '')).strip())


def clean_ar(el):
    """Teks Arab sebuah elemen: tanpa nomor butir, spasi dirapikan."""
    el = BeautifulSoup(str(el), 'html.parser')
    for x in el.select('.kitab-num, .num'):
        x.decompose()
    t = el.get_text(' ')
    return re.sub(r'\s+', ' ', t).strip()


def clean_tr(el):
    el = BeautifulSoup(str(el), 'html.parser')
    for x in el.select('.kitab-num, .num, .footnote-ref, sup'):
        x.decompose()
    for x in el.select('.kitab-saw'):
        x.replace_with('ﷺ')
    t = el.get_text(' ')
    t = re.sub(r'\s+', ' ', t).strip()
    t = re.sub(r'\s+([,.;:?!)])', r'\1', t)
    return t


def num_of(el):
    n = el.select_one('.kitab-num, .num')
    return n.get_text(strip=True).strip('()') if n else ''


AR_DIG = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
LA_DIG = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')


def pairs(j, pid):
    """Daftar pasangan matan: dict(k='b'|'sh', n=nomor, ar=..., tr=...). Urutan = urutan kitab."""
    a = article(j, pid)
    out = []

    def add_pair(ar_sec, tr_sec):
        # Satu .pair awal bisa memuat beberapa <p> dan judul h3 (أسئلة / الخلاصة)
        ar_items = [x for x in ar_sec.find_all(['h3', 'p']) if x.get_text(strip=True)]
        tr_items = [x for x in tr_sec.find_all(['h3', 'p']) if x.get_text(strip=True)]
        if not ar_items:
            ar_items = [ar_sec]
        if not tr_items:
            tr_items = [tr_sec]
        n = num_of(ar_sec)
        if len(ar_items) == len(tr_items):
            for x, y in zip(ar_items, tr_items):
                out.append(dict(k='sh' if x.name == 'h3' else 'b', n=num_of(x) or n, ar=clean_ar(x), tr=clean_tr(y)))
                n = ''
        else:
            out.append(dict(k='b', n=n, ar=' '.join(clean_ar(x) for x in ar_items), tr=' '.join(clean_tr(y) for y in tr_items)))

    if j in (1, 2):
        # Teks utuh (kitab-teks) bila ada; bila tidak, pasangan per butir di 'Teks dan Penjelasan'
        teks = a.select_one('.kitab-teks')
        src = [teks] if teks else [p for p in a.select('.pairs') if not p.find_parent(id=re.compile(r'-latihan$'))]
        for blok in src:
            for pr in blok.select('.pair'):
                ar, tr = pr.select_one('.pair-ar'), pr.select_one('.pair-tr')
                if ar and tr:
                    add_pair(ar, tr)
        lat = a.find(id=re.compile(r'-latihan$'))
        if lat:
            for pr in lat.select('.pair'):
                add_pair(pr.select_one('.pair-ar'), pr.select_one('.pair-tr'))
    else:
        teks = a.select_one('.sec-teks')
        if teks:
            for pr in teks.select('.pair'):
                ar, tr = pr.select_one('.pair-ar'), pr.select_one('.pair-tr')
                out.append(dict(k='b', n=num_of(ar), ar=clean_ar(ar), tr=clean_tr(tr)))
        else:
            for pr in a.select('.pair'):
                ar, tr = pr.select_one('.pair-ar'), pr.select_one('.pair-tr')
                if ar and tr:
                    out.append(dict(k='b', n=num_of(ar), ar=clean_ar(ar), tr=clean_tr(tr)))
        kaki = a.select_one('.sec-kaki')
        if kaki:
            out.append(dict(k='sh', n='', ar='الْحَوَاشِي', tr='Catatan Kaki Penulis'))
            for k in kaki.select('.kaki'):
                ar, tr = k.select_one('.f-ar'), k.select_one('.f-id')
                out.append(dict(k='b', n=num_of(ar), ar=clean_ar(ar), tr=clean_tr(tr)))
        asl = a.select_one('.sec-asilah')
        if asl:
            out.append(dict(k='sh', n='', ar='أَسْئِلَةٌ', tr='Pertanyaan'))
            ars, trs = asl.select('.asilah-ar'), asl.select('.asilah-tr')
            for ar, tr in zip(ars, trs):
                out.append(dict(k='b', n=num_of(ar), ar=clean_ar(ar), tr=clean_tr(tr)))
    return out


def syarah_html(j, pid):
    """HTML syarah awal (tanpa header, daftar isi, dan pasangan matan/terjemah)."""
    a = BeautifulSoup(str(article(j, pid)), 'html.parser')
    for sel in ('header', '.peta-fasal', '.pair', '.pairs', '.sec-teks', '.sec-kaki', '.sec-asilah .f-ar',
                '.sec-asilah .f-id', '.footnote-back', '.kitab-teks', 'nav'):
        for x in a.select(sel):
            x.decompose()
    return str(a)


def orig_ex_len(j, pid):
    return text_len(syarah_html(j, pid))


def hd_count(j, pid):
    h = str(article(j, pid))
    t = re.sub(r'<[^>]+>', ' ', h)
    riw = set(re.sub(r'\s+', ' ', m) for m in re.findall(r'HR\.\s[^).;]{3,60}', t))
    return len(riw) + len(article(j, pid).select('figure.kitab-hadith cite')) // 2


def info(j, pid):
    a = article(j, pid)
    t = a.get('data-title', '')
    t = re.sub(r'^Dars \d+\s*·\s*', '', t).strip()
    tar = a.select_one('.ttl-ar')
    return dict(j=j, pid=pid, title=t, tar=tar.get_text(strip=True) if tar else '')


def _parse_key(s):
    if ':' in s:
        j, pid = s.split(':', 1)
        return int(j), pid
    m = re.match(r'j(\d)-', s)
    return (int(m.group(1)) if m else 3), s


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)
    if sys.argv[1] == 'daftar':
        for j in (1, 2, 3):
            for a in articles(j):
                print(j, a.get('id'), a.get('data-title'))
    elif sys.argv[1] == 'lihat':
        j, pid = _parse_key(sys.argv[2])
        print('#', info(j, pid))
        for p in pairs(j, pid):
            print('[%s %s] %s\n      %s' % (p['k'], p['n'], p['ar'], p['tr']))
        print('\n# SYARAH AWAL (orig_ex_len=%d, hd=%d)' % (orig_ex_len(j, pid), hd_count(j, pid)))
        b = BeautifulSoup(syarah_html(j, pid), 'html.parser')
        for x in b.find_all(['h3', 'h4', 'p', 'li', 'td', 'th', 'figure', 'blockquote', 'summary']):
            if x.find(['p', 'li', 'td', 'figure']) and x.name not in ('figure',):
                continue
            tx = re.sub(r'\s+', ' ', x.get_text(' ')).strip()
            if tx:
                print(('\n## ' if x.name in ('h3', 'h4') else '  ') + tx)
