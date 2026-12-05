#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pustaka bersama proyek kitab-upgrade (lintas kitab). Tidak dijalankan langsung."""
import difflib, glob, json, os, pathlib, re

try:
    import sys
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

SHARED = pathlib.Path(__file__).resolve().parent
ROOT = SHARED.parent


def kitab_dir(slug):
    return ROOT / 'kitab' / slug


def load_meta(slug):
    return json.loads((kitab_dir(slug) / 'meta.json').read_text(encoding='utf-8'))


def load_data(slug):
    return json.loads((kitab_dir(slug) / 'data.json').read_text(encoding='utf-8'))


def load_tokoh(slug):
    d = kitab_dir(slug)
    f = d / 'tokoh.json'
    T = json.loads(f.read_text(encoding='utf-8')) if f.exists() else {}
    for g in sorted(glob.glob(str(d / 'tokoh-tambahan' / '*.json'))):
        try:
            for k, v in json.loads(pathlib.Path(g).read_text(encoding='utf-8')).items():
                T.setdefault(k, v)
        except Exception:
            pass
    return T


def text_len(h):
    return len(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h or '')).strip())


def ar_len(h):
    return len(re.findall(r'[\u0600-\u06FF]', re.sub(r'<[^>]+>', '', h or '')))


VOID = {'br', 'img', 'hr', 'rect', 'path', 'circle', 'line', 'ellipse', 'polygon', 'polyline', 'use', 'stop'}


def tag_balance(h):
    st, errs = [], []
    for m in re.finditer(r'<(/?)([a-zA-Z][a-zA-Z0-9]*)\b[^>]*?(/?)>', h or ''):
        close, name, selfc = m.group(1), m.group(2).lower(), m.group(3)
        if name in VOID or selfc:
            continue
        if not close:
            st.append(name)
        elif st and st[-1] == name:
            st.pop()
        else:
            errs.append('</%s>' % name)
            if name in st:
                while st and st[-1] != name:
                    errs.append('<%s>' % st.pop())
                st.pop()
    return errs + ['<%s>' % t for t in st]


# ------------------------------------------------------------------ normalisasi Arab
DIAC = re.compile(r'[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]')
WORD = re.compile(r'[\u0621-\u064A\u0671\u064B-\u065F\u0670\u06D6-\u06ED\u0640]+')


def nw(w, alif=True):
    w = DIAC.sub('', w)
    w = re.sub('[أإآٱ]', 'ا', w)
    w = w.replace('ى', 'ي').replace('ة', 'ه').replace('ؤ', 'و').replace('ئ', 'ي').replace('ء', '')
    w = re.sub(r'[^ء-ي]', '', w)
    if not alif:
        w = w.replace('ا', '').replace('و', '').replace('ي', '')
    return w


def words(t, alif=True):
    return [x for x in (nw(m, alif) for m in WORD.findall(t or '')) if x]


# ------------------------------------------------------------------ Al-Qur'an (rasm Utsmani)
_Q = None


def quran():
    global _Q
    if _Q is None:
        _Q = json.loads((SHARED / 'quran.json').read_text(encoding='utf-8'))
        _Q['_w'] = {k: words(v, False) for k, v in _Q['ayat'].items()}
    return _Q


def ayat_ref_parse(r):
    m = re.fullmatch(r'(\d{1,3}):(\d{1,3})(?:-(\d{1,3}))?', (r or '').strip())
    if not m:
        return []
    s, a, b = int(m.group(1)), int(m.group(2)), int(m.group(3) or m.group(2))
    return ['%d:%d' % (s, i) for i in range(a, b + 1)]


def ayat_match(text, ref):
    keys = ayat_ref_parse(ref)
    Q = quran()
    if not keys or not all(k in Q['ayat'] for k in keys):
        return -1
    src = [w for k in keys for w in Q['_w'][k]]
    qw = words(text, False)
    if not qw:
        return 0
    sm = difflib.SequenceMatcher(None, qw, src, autojunk=False)
    return sum(b.size for b in sm.get_matching_blocks()) / len(qw)


def cari_ayat(text, n=5):
    Q = quran()
    qw = words(text, False)
    if len(qw) < 2:
        return []
    first = qw[:3]
    res = []
    for k, aw in Q['_w'].items():
        if not any(w in aw for w in first):
            continue
        sm = difflib.SequenceMatcher(None, qw, aw, autojunk=False)
        r = sum(b.size for b in sm.get_matching_blocks()) / len(qw)
        if r >= 0.6:
            res.append((r, k))
    res.sort(key=lambda x: (-x[0], [int(z) for z in x[1].split(':')]))
    return res[:n]


def surah_name(n):
    return quran()['surah'][int(n) - 1]['lat']
