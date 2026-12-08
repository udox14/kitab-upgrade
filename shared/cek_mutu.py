#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gerbang mutu universal proyek kitab-upgrade. Wajib lulus (TOTAL ISSUES: 0) sebelum build.py.

Pakai:
  python3 shared/cek_mutu.py <slug> 01-001            -> satu bahasan
  python3 shared/cek_mutu.py <slug> 01-001..01-005    -> rentang bahasan
  python3 shared/cek_mutu.py <slug> 1                 -> semua bahasan Bab 1 + bab.json + keragaman SVG
  python3 shared/cek_mutu.py <slug> 1 --lengkap       -> sama, semua bahasan Bab 1 wajib ada
  python3 shared/cek_mutu.py <slug> buku              -> buku.json + tokoh.json
  python3 shared/cek_mutu.py <slug> --semua           -> cek buku + semua bab yang ada
"""
import collections, json, math, pathlib, re, sys, xml.etree.ElementTree as ET
import alat

SHARED = alat.SHARED
CSS = (SHARED / 'style.css').read_text(encoding='utf-8')
VALID_SV = set(re.findall(r'\.(sv-[a-zA-Z0-9_-]+)', CSS))
TEXT_FILL_OK = {'sv-t', 'sv-s', 'sv-n', 'sv-ar', 'sv-acc-t', 'sv-bad-t', 'sv-q-t', 'sv-gold-t', 'sv-big', 'sv-badt', 'sv-kt'}
DIAC = re.compile(r'[\u064B-\u065F\u0670\u0640]')

# Ambang mutu setara al-Milal (tanpa tier, disesuaikan panjang matan L)
AMBANG = {
    'akidah':   dict(ex_r=0.90, ex_min=2400, ex_cap=12000, h4_base=3, h4_per=1800, kr_nt=1, is_min=500, is_r=0.10, ah_min=700, ah_r=0.25),
    'hukum':    dict(ex_r=0.90, ex_min=2300, ex_cap=12000, h4_base=3, h4_per=1800, kr_nt=1, is_min=500, is_r=0.10, ah_min=650, ah_r=0.22),
    'kaidah':   dict(ex_r=0.95, ex_min=2300, ex_cap=12000, h4_base=3, h4_per=1700, kr_nt=1, is_min=500, is_r=0.10, ah_min=650, ah_r=0.22),
    'dalil':    dict(ex_r=0.95, ex_min=2500, ex_cap=12000, h4_base=3, h4_per=1700, kr_nt=1, is_min=500, is_r=0.10, ah_min=700, ah_r=0.25),
    'nazham':   dict(ex_r=0.95, ex_min=2300, ex_cap=12000, h4_base=3, h4_per=1700, kr_nt=1, is_min=500, is_r=0.10, ah_min=650, ah_r=0.22),
    'kisah':    dict(ex_r=0.85, ex_min=2200, ex_cap=12000, h4_base=3, h4_per=1900, kr_nt=1, is_min=500, is_r=0.10, ah_min=600, ah_r=0.20),
    'adab':     dict(ex_r=0.85, ex_min=2300, ex_cap=12000, h4_base=3, h4_per=1800, kr_nt=1, is_min=500, is_r=0.10, ah_min=600, ah_r=0.20),
    'bayan':    dict(ex_r=0.85, ex_min=2200, ex_cap=12000, h4_base=3, h4_per=2000, kr_nt=1, is_min=500, is_r=0.10, ah_min=550, ah_r=0.18),
}

TR_RATIO = 0.90
MAX_AR_CHUNK = 450   # Batas huruf Arab per paragraf .pair agar selalu nyaman dibaca!
RK_LI = (3, 6)
MF_ROWS = lambda L: max(4, min(12, round(max(L, 1200) / 700)))
PP_ROWS = lambda L: max(3, min(8, round(max(L, 1200) / 900)))
KR_MIN = 400
DERAJAT = {'sh', 'hs', 'df', 'mw', 'la', 'mq', 'mqt', 'tq'}
TK_NEED = lambda hd: 0 if hd == 0 else max(1, math.ceil(hd / 2))

KATALOG = {
    'lingkaran', 'radial', 'timeline', 'peta', 'pohon', 'timbangan', 'tangga', 'venn', 'spektrum', 'matriks',
    'jembatan', 'gunung', 'sungai', 'siklus', 'naskah', 'perisai', 'piramida', 'gelombang', 'simpul', 'kartu',
    'kosmos', 'cermin', 'alur'
}
POHON_BAB = {'pohon', 'sungai', 'radial', 'simpul', 'timeline', 'peta', 'kosmos', 'tangga', 'lingkaran'}
ALUR_MAX, SATU_MAX = 0.20, 0.35

JARGON = re.compile(
    r'\b(epistemolog\w*|ontolog\w*|eksistensial\w*|pedagogi\w*|retori(s|ka)\w*|dialekti\w*|hermeneuti\w*|'
    r'diskursus|paradigma\w*|konstruksi\s+sosial|thought experiment|kooptasi|narasi besar|wacana kritis|'
    r'heresiograf\w*|doksograf\w*|historical\s+fallacy|anachronis\w*|teleolog\w*|fenomenolog\w*|'
    r'hegemoni\w*|dekonstruks\w*)\b', re.I
)
CODE_RX = re.compile(r'\b\d{2}-\d{3}\b|\bunit\b|\bhalaman\b', re.I)
EJAAN = [
    (re.compile(r'\btobat\b', re.I), 'taubat'),
    (re.compile(r'\bAl-?Quran\b|\bAlquran\b|\bal-Quran\b'), "Al-Qur'an"),
]
READER_FIELDS = ('title', 'pr', 'bt', 'mtr', 'nq', 'sp', 'tr', 'rk', 'mf', 'ex', 'pp', 'ah', 'kr', 'is', 'nt', 'lt', 'aj', 'intro', 'kartu', 'banding', 'ks', 'ikhtisar', 'latihan')


# ------------------------------------------------------------------ SVG checks (exact port from milal)
def svg_text_box(text, cls, el, tx, ty, anchor):
    t = re.sub(r'<[^>]+>', '', text or '')
    st_low = (el.attrib.get('style', '') or '').lower()
    m_fs = re.search(r'font-size\s*:\s*([\d.]+)\s*px', st_low)
    c = (cls or '').split()
    if m_fs:
        fs = float(m_fs.group(1))
    elif 'sv-ar' in c:
        fs = 22.0
    elif 'sv-t' in c:
        fs = 15.5
    elif 'sv-s' in c or 'sv-cn' in c:
        fs = 13.0
    elif 'sv-n' in c:
        fs = 12.0
    else:
        fs = 13.0
    is_ar = 'sv-ar' in c
    is_bold = ('sv-t' in c) or (el.attrib.get('font-weight', '') in ('600', '700', 'bold'))
    extra_ls = (0.0 if re.search(r'letter-spacing\s*:\s*0', st_low) else 0.06 * fs) if 'sv-n' in c else 0.0
    base = DIAC.sub('', t)
    w = 0.0
    if is_ar:
        for ch in base:
            if ch == ' ': w += fs * 0.28
            elif ch in 'اأإآرذدزوةء': w += fs * 0.38
            elif ch in 'سشصض': w += fs * 0.70
            elif '\u0600' <= ch <= '\u06FF': w += fs * 0.50
            else: w += fs * 0.55
    else:
        sc = 0.57 * (1.06 if is_bold else 1.0)
        for ch in base:
            if ch in " ilI1.,:;!'|()[]·-–": w += fs * sc * 0.52 + extra_ls
            elif ch in 'MWm@—': w += fs * sc * 1.42 + extra_ls
            elif ch == 'ﷺ': w += fs * 1.15
            elif '\u0600' <= ch <= '\u06FF': w += fs * 0.52
            else: w += fs * sc + extra_ls
    if anchor == 'middle':
        x0, x1 = tx - w / 2.0, tx + w / 2.0
    elif anchor == 'end':
        x0, x1 = tx - w, tx
    else:
        x0, x1 = tx, tx + w
    asc = fs * (0.72 if is_ar else 0.76)
    desc = fs * (0.30 if is_ar else 0.24)
    return x0, x1, ty - asc, ty + desc, w


def check_svg(raw, where):
    out = []
    if re.search(r'#[0-9a-fA-F]{3,6}\b', raw):
        out.append('[HEX COLOR] %s' % where)
    try:
        root = ET.fromstring(raw)
    except Exception as e:
        return out + ['[SVG XML ERR] %s: %s' % (where, e)]
    vb = [float(x) for x in root.attrib.get('viewBox', '0 0 540 200').split()]
    vx, vy, vw, vh = vb
    shapes, texts = [], []

    def walk(el, dx=0.0, dy=0.0, inh_style=False, inh_fill=False):
        m_tr = re.search(r'translate\(\s*([-\d.]+)\s*[,\s]\s*([-\d.]+)\s*\)', el.attrib.get('transform', ''))
        if m_tr:
            dx += float(m_tr.group(1))
            dy += float(m_tr.group(2))
        tag = el.tag.split('}')[-1]
        cs = el.attrib.get('class', '').split()
        for c in cs:
            if c not in VALID_SV and c != 'fq-svg':
                out.append("[UNKNOWN SVG CLS] %s: <%s class='%s'>" % (where, tag, c))
        cur_style = inh_style or bool(cs) or bool({'fill', 'stroke', 'style'} & set(el.attrib))
        cur_fill = inh_fill or bool(set(cs) & TEXT_FILL_OK) or bool({'fill', 'style'} & set(el.attrib))
        if tag in ('rect', 'circle', 'ellipse', 'path', 'polygon', 'line', 'polyline'):
            if 'sv-ar' in cs:
                out.append('[SHAPE SV-AR] %s' % where)
            if not cur_style:
                out.append('[SHAPE NO STYLE] %s <%s>' % (where, tag))
        if tag == 'rect':
            rw, rh = float(el.attrib.get('width', 0)), float(el.attrib.get('height', 0))
            if rw >= 16 and rh >= 12 and not (rw >= vw * 0.96 and rh >= vh * 0.90):
                shapes.append(('rect', rw * rh, (float(el.attrib.get('x', 0)) + dx, float(el.attrib.get('y', 0)) + dy, rw, rh)))
        elif tag == 'circle':
            r = float(el.attrib.get('r', 0))
            if r >= 12:
                shapes.append(('circle', math.pi * r * r, (float(el.attrib.get('cx', 0)) + dx, float(el.attrib.get('cy', 0)) + dy, r)))
        elif tag == 'ellipse':
            rx, ry = float(el.attrib.get('rx', 0)), float(el.attrib.get('ry', 0))
            if rx >= 16 and ry >= 10:
                shapes.append(('ellipse', math.pi * rx * ry, (float(el.attrib.get('cx', 0)) + dx, float(el.attrib.get('cy', 0)) + dy, rx, ry)))
        elif tag == 'text':
            if not cur_fill:
                out.append('[TEXT NO FILL] %s' % where)
            s = ''.join(el.itertext()).strip()
            if s:
                texts.append((s, el.attrib.get('class', ''), el, float(el.attrib.get('x', 0)) + dx, float(el.attrib.get('y', 0)) + dy, el.attrib.get('text-anchor', 'start')))
        for ch in el:
            walk(ch, dx, dy, cur_style if tag in ('svg', 'g') else inh_style, cur_fill if tag in ('svg', 'g') else inh_fill)

    walk(root)
    boxes = []
    for s, cls, el, tx, ty, an in texts:
        x0, x1, y0, y1, _ = svg_text_box(s, cls, el, tx, ty, an)
        boxes.append((s, x0, x1, y0, y1))
        if x0 < vx + 1 or x1 > vx + vw - 1 or y0 < vy - 2 or y1 > vy + vh + 2:
            out.append("[TEXT OOB] %s: '%s'" % (where, s[:30]))
        enc = []
        for kind, area, p in shapes:
            if kind == 'rect' and p[0] <= tx <= p[0] + p[2] and p[1] <= ty <= p[1] + p[3]:
                enc.append((area, kind, p))
            elif kind == 'circle' and (tx - p[0]) ** 2 + (ty - p[1]) ** 2 <= p[2] ** 2:
                enc.append((area, kind, p))
            elif kind == 'ellipse' and ((tx - p[0]) / p[2]) ** 2 + ((ty - p[1]) / p[3]) ** 2 <= 1:
                enc.append((area, kind, p))
        if enc:
            enc.sort(key=lambda z: z[0])
            _, kind, p = enc[0]
            ym = (y0 + y1) / 2
            if kind == 'rect' and (x0 < p[0] + 3 or x1 > p[0] + p[2] - 3):
                out.append("[RECT OVERFLOW] %s: '%s'" % (where, s[:30]))
            elif kind == 'circle' and max(math.hypot(x - p[0], y - p[1]) for x in (x0, x1) for y in (y0, ym, y1)) > p[2] - 2:
                out.append("[CIRCLE OVERFLOW] %s: '%s'" % (where, s[:30]))
            elif kind == 'ellipse' and max(((x - p[0]) / p[2]) ** 2 + ((y - p[1]) / p[3]) ** 2 for x in (x0, x1) for y in (y0, ym, y1)) > 0.96:
                out.append("[ELLIPSE OVERFLOW] %s: '%s'" % (where, s[:30]))
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            if min(a[2], b[2]) - max(a[1], b[1]) > 3 and min(a[4], b[4]) - max(a[3], b[3]) > 3:
                out.append("[TEXT OVERLAP] %s: '%s' x '%s'" % (where, a[0][:20], b[0][:20]))
    return out


def svg_bentuk(raw, where):
    out = []
    m = re.search(r'<svg\b[^>]*\bdata-bentuk="([^"]+)"', raw)
    b = m.group(1) if m else None
    if not b:
        out.append('[SVG BENTUK] %s: <svg> wajib data-bentuk="…" dari KATALOG' % where)
    elif b not in KATALOG:
        out.append('[SVG BENTUK] %s: "%s" tidak ada di KATALOG' % (where, b))
    rect = len(re.findall(r'<rect\b', raw))
    curve = len(re.findall(r'<(circle|ellipse|path|polygon|polyline)\b', raw))
    if curve == 0:
        out.append('[SVG KAKU] %s: tidak ada circle/ellipse/path/polygon sama sekali' % where)
    if b not in ('matriks', 'kartu') and rect >= 4 and rect / max(1, rect + curve) >= 0.75:
        out.append('[SVG KOTAK] %s: %d rect dari %d bentuk — kotak-kotak monoton, pakai bentuk lain' % (where, rect, rect + curve))
    return b, out


def bentuk_list(h):
    res = []
    for m in re.finditer(r'<svg\b[^>]*>|<div class="flow"', h or ''):
        if m.group(0).startswith('<svg'):
            b = re.search(r'data-bentuk="([^"]+)"', m.group(0))
            res.append(b.group(1) if b else '?')
        else:
            res.append('alur')
    return res


class Checker:
    def __init__(self, slug):
        self.slug = slug
        self.kdir = alat.kitab_dir(slug)
        self.sy = self.kdir / 'bab'
        self.meta = alat.load_meta(slug)
        self.data = alat.load_data(slug)
        self.M = {m['kn']: m for m in self.data['BAB']}
        self.U = {u['id']: (m, u) for m in self.data['BAB'] for u in m['u']}
        self.ORDER = [u['id'] for m in self.data['BAB'] for u in m['u']]
        self.TOKOH = alat.load_tokoh(slug)
        self.SEEN = {}
        self.max_ar_chunk = self.meta.get('maxArChunk', MAX_AR_CHUNK)

    def gaya(self, S, bad):
        allow_j = tuple(x.lower() for x in (self.meta.get('allowJargon') or []))
        for f in READER_FIELDS:
            v = S.get(f)
            if not isinstance(v, str):
                continue
            t = re.sub(r'<svg\b.*?</svg>', lambda m: ' '.join(re.findall(r'>([^<]+)<', m.group(0))), v, flags=re.S)
            t = re.sub(r'<[^>]+>', ' ', t)
            for j in JARGON.finditer(t):
                w = j.group(0).lower()
                if allow_j and any(w.startswith(p) for p in allow_j):
                    continue
                bad('JARGON', '%s: "%s" — pakai bahasa Indonesia alami' % (f, j.group(0)))
                break
            c = CODE_RX.search(t)
            if c:
                bad('KODE INTERNAL', '%s: "%s" — jangan sebut kode/"unit"/"halaman"; pakai "bahasan", "pembahasan", "uraian"' % (f, c.group(0)))
            for rx, ok in EJAAN:
                e = rx.search(t)
                if e:
                    bad('EJAAN', '%s: "%s" -> %s' % (f, e.group(0), ok))

    def cek_ayat(self, f, h, bad):
        for m in re.finditer(r'<span class="ay" data-r="([^"]+)">(.*?)</span>', h, re.S):
            r = alat.ayat_match(re.sub(r'<[^>]+>', '', m.group(2)), m.group(1))
            if r < 0:
                bad('AYAT REF', '%s: data-r="%s" tidak sah' % (f, m.group(1)))
            elif r < 0.9:
                bad('AYAT MISMATCH', '%s: %s rasio %.2f — salin dari cari_ayat.py %s' % (f, m.group(1), r, m.group(1)))
        if re.search(r'﴿', re.sub(r'<span class="ay"[^>]*>.*?</span>', '', h, flags=re.S)):
            bad('AYAT TANPA REF', '%s: ayat ﴿…﴾ di syarah wajib <span class="ay" data-r="s:a">' % f)
        for pm in re.finditer(r'<p(?:\s+class="([^"]*)")?[^>]*>(.*?)</p>', h, re.S):
            if pm.group(1) == 'ayb':
                continue
            for am in re.finditer(r'<span class="ay" data-r="([^"]+)">(.*?)</span>', pm.group(2), re.S):
                if len(alat.words(re.sub(r'<[^>]+>', '', am.group(2)))) >= 5:
                    bad('AYAT INLINE', '%s: ayat %s (>= 5 kata) wajib baris tersendiri <p class="ayb">' % (f, am.group(1)))

    def cek_tokoh(self, f, h, bad):
        for k in re.findall(r'<b class="tkh" data-t="([^"]+)">', h):
            if k not in self.TOKOH:
                bad('TOKOH', '%s: "%s" belum ada di tokoh.json' % (f, k))

    def cek_svg_all(self, uid, S, iss):
        for f, h in S.items():
            if not isinstance(h, str):
                continue
            for sm in re.finditer(r'<svg\b.*?</svg>', h, re.S):
                iss += check_svg(sm.group(0), '%s.%s' % (uid, f))
                _, e = svg_bentuk(sm.group(0), '%s.%s' % (uid, f))
                iss += e

    def cek_pp(self, pp, L, bad):
        if not pp.startswith('<div class="tbl pp"><table><tr><th>'):
            bad('PP HDR', 'pp harus diawali <div class="tbl pp"><table><tr><th>…')
            return
        if '<thead' in pp or '<tbody' in pp:
            bad('PP THEAD', 'jangan pakai <thead>/<tbody>')
        hdr_cols = len(re.findall(r'<th\b', pp.split('</tr>', 1)[0]))
        if hdr_cols < 3:
            bad('PP COL', 'tabel pp minimal 3 kolom (ada %d)' % hdr_cols)
        trs = [t for t in re.findall(r'<tr[^>]*>(.*?)</tr>', pp, re.S) if '<td' in t]
        if len(trs) < PP_ROWS(L):
            bad('PP DEPTH', '%d baris < %d' % (len(trs), PP_ROWS(L)))
        tot = 0
        for i, t in enumerate(trs, 1):
            tds = re.findall(r'<td[^>]*>(.*?)</td>', t, re.S)
            if len(tds) != hdr_cols:
                bad('PP COL', 'baris %d: %d kolom (harus %d)' % (i, len(tds), hdr_cols))
                continue
            if any(alat.text_len(x) < 3 for x in tds):
                bad('PP KOSONG', 'baris %d ada sel kosong' % i)
            tot += sum(alat.text_len(x) for x in tds[1:])
        if trs and tot / len(trs) < 75:
            bad('PP TIPIS', 'rata-rata isi kolom per baris %d < 75 huruf' % (tot / len(trs)))

    def check_unit(self, uid, S):
        m, u = self.U[uid]
        iss = []
        def bad(code, msg=''):
            iss.append('[%s] %s%s' % (code, uid, (': ' + msg) if msg else ''))
        raw = json.dumps(S, ensure_ascii=False)
        L = u.get('len') or alat.ar_len(u.get('mt', ''))
        jn = S.get('jn') or u.get('jn') or self.meta.get('defaultJn', 'bayan')
        A = AMBANG.get(jn)
        if not A:
            bad('JN ERR', '%s (pilih %s)' % (jn, '/'.join(AMBANG)))
            return iss, {}

        eff_mt = S.get('mt') or u.get('mt', '')
        req = ['title', 'rk', 'mf', 'mfn', 'ex', 'ah', 'kr', 'is', 'nt']
        if eff_mt or not self.meta.get('allowNoMatan'):
            req.insert(1, 'tr')
        if not self.meta.get('skipPp'):
            req.append('pp')
        for f in req:
            if not S.get(f):
                bad('FIELD MISSING', f)
        for f, v in S.items():
            if isinstance(v, str):
                tb = alat.tag_balance(v)
                if tb:
                    bad('HTML ERR', '%s %s' % (f, tb[:4]))
        if '<a href="#' in raw:
            bad('LINK ERR', 'jangan pakai <a href="#...">')
        if S.get('title') and not (2 <= len(S['title'].split()) <= 11):
            bad('TITLE', '2–11 kata')
        self.gaya(S, bad)

        # Matan & pemotongan teks nyaman dibaca
        if S.get('mt') and u.get('mt'):
            orig_w = len(alat.words(u['mt']))
            new_w = len(alat.words(S['mt']))
            if orig_w > 0 and abs(new_w - orig_w) > max(4, int(0.025 * orig_w)):
                bad('MT TEKS', 'jumlah kata matan berubah (%d -> %d); matan hanya boleh diberi harakat & dipecah paragrafnya' % (orig_w, new_w))
        mt_ps = re.findall(r'<p\b[^>]*>.*?</p>', eff_mt, re.S)
        for i, p in enumerate(mt_ps, 1):
            al = alat.ar_len(p)
            if al > self.max_ar_chunk:
                bad('AR CHUNK LONG', 'paragraf matan #%d terlalu panjang (%d > %d huruf Arab) — pecah agar nyaman dibaca selang-seling' % (i, al, self.max_ar_chunk))

        # Terjemah 1-ke-1
        tr = S.get('tr', '')
        if tr and eff_mt:
            tl = alat.text_len(tr)
            if L > 0 and tl < TR_RATIO * L:
                bad('TR SHORT', 'terjemah %d huruf < %.2f x matan %d (harus utuh)' % (tl, TR_RATIO, L))
            tr_ps = re.findall(r'<p\b[^>]*>.*?</p>', tr, re.S)
            if len(mt_ps) != len(tr_ps):
                bad('PAIR COUNT', 'jumlah <p> tr (%d) != matan (%d) — wajib 1-ke-1 selang-seling' % (len(tr_ps), len(mt_ps)))
            else:
                for i, (a, b) in enumerate(zip(mt_ps, tr_ps), 1):
                    if a.startswith('<p class="sh">') != b.startswith('<p class="sh">'):
                        bad('PAIR SH', 'paragraf %d: sub-judul matan harus berpasangan dengan <p class="sh"> di tr' % i)
                        break

        # Matan lapis pertama (mtn + mtr) 1-ke-1 selang-seling (mis. Fath al-Qarib: Matan at-Taqrib)
        eff_mtn = S.get('mtn') or u.get('mtn', '')
        eff_mtr = S.get('mtr') or u.get('mtr', '')
        if eff_mtn:
            if S.get('mtn') and u.get('mtn'):
                ow_m = len(alat.words(u['mtn']))
                nw_m = len(alat.words(S['mtn']))
                if ow_m > 0 and abs(nw_m - ow_m) > max(3, int(0.025 * ow_m)):
                    bad('MTN TEKS', 'jumlah kata matan pokok berubah (%d -> %d)' % (ow_m, nw_m))
            mtn_ps = re.findall(r'<p\b[^>]*>.*?</p>', eff_mtn, re.S)
            for i, p in enumerate(mtn_ps, 1):
                al = alat.ar_len(p)
                if al > self.max_ar_chunk:
                    bad('MTN CHUNK LONG', 'paragraf matan pokok #%d terlalu panjang (%d > %d huruf Arab)' % (i, al, self.max_ar_chunk))
            if not eff_mtr:
                bad('MTR MISSING', 'matan pokok (mtn) wajib disertai terjemah (mtr)')
            else:
                ml = alat.ar_len(eff_mtn)
                mtl = alat.text_len(eff_mtr)
                if ml > 0 and mtl < TR_RATIO * ml:
                    bad('MTR SHORT', 'terjemah matan pokok %d < %.2f x %d' % (mtl, TR_RATIO, ml))
                mtr_ps = re.findall(r'<p\b[^>]*>.*?</p>', eff_mtr, re.S)
                if len(mtn_ps) != len(mtr_ps):
                    bad('MTN PAIR COUNT', 'jumlah <p> mtr (%d) != mtn (%d) — wajib 1-ke-1 selang-seling' % (len(mtr_ps), len(mtn_ps)))

        # Ringkasan
        rk = S.get('rk', '')
        if rk:
            if not rk.startswith('<ol class="rk">'):
                bad('RK FORMAT', 'harus <ol class="rk"><li>…</li></ol>')
            n = len(re.findall(r'<li\b', rk))
            if not (RK_LI[0] <= n <= RK_LI[1]):
                bad('RK COUNT', '%d butir (harus %d–%d)' % (n, *RK_LI))

        # Kosakata 3 kolom + tashrif
        mf = S.get('mf', '')
        if mf:
            if '<thead' in mf or '<tbody' in mf:
                bad('MF THEAD')
            if not mf.startswith('<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>'):
                bad('MF HDR', 'header harus Lafaz|Arti|Keterangan')
            trs = [t for t in re.findall(r'<tr[^>]*>(.*?)</tr>', mf, re.S) if '<td' in t]
            if S.get('mfn') != len(trs):
                bad('MFN ERR', 'mfn=%s baris=%d' % (S.get('mfn'), len(trs)))
            if len(trs) < MF_ROWS(L):
                bad('MF DEPTH', '%d baris < %d' % (len(trs), MF_ROWS(L)))
            sr, ket = 0, []
            for i, t in enumerate(trs, 1):
                tds = re.findall(r'<td[^>]*>(.*?)</td>', t, re.S)
                if len(tds) != 3:
                    bad('MF COL', 'baris %d: %d kolom' % (i, len(tds)))
                    continue
                sr += 'class="sr"' in tds[0]
                if 'class="lf"' not in tds[0]:
                    bad('MF LF', 'baris %d tanpa <span class="lf">' % i)
                kl = alat.text_len(tds[2])
                ket.append(kl)
                if kl < 40:
                    bad('MF KET SHORT', 'baris %d: %d huruf (< 40)' % (i, kl))
            if trs and sr / len(trs) < 0.8:
                bad('MF SR LOW', 'tashrif/bentuk %d/%d baris (< 80%%)' % (sr, len(trs)))
            if ket and sum(ket) / len(ket) < 75:
                bad('MF KET AVG', 'rata-rata %d < 75' % (sum(ket) / len(ket)))

        # Penjelasan + SVG kreatif
        ex = S.get('ex', '')
        prose = alat.text_len(re.sub(r'<svg\b.*?</svg>', '', ex, flags=re.S))
        need = min(A['ex_cap'], max(A['ex_min'], int(A['ex_r'] * L)))
        if ex and prose < need:
            bad('EX SHORT', 'prosa %d < %d (jenis %s, L=%d)' % (prose, need, jn, L))
        h4 = re.findall(r'<h4>(\d+)\.\s', ex)
        need_h4 = A['h4_base'] + L // A['h4_per']
        if ex and len(h4) < need_h4:
            bad('H4 LOW', '%d subjudul bernomor < %d' % (len(h4), need_h4))
        if h4 and [int(x) for x in h4] != list(range(1, len(h4) + 1)):
            bad('H4 NUM', 'nomor <h4> harus 1, 2, 3, …')
        nviz = len(re.findall(r'<figure class="viz">\s*<p class="vt">[^<]*</p>\s*<svg', ex))
        if ex and nviz < 1:
            bad('NO VIZ', 'setiap bahasan wajib minimal satu <figure class="viz"> berisi <svg> di penjelasan')

        # Peta, pendalaman disiplin, tahqiq, pelajaran, miskonsepsi
        if S.get('pp'):
            self.cek_pp(S['pp'], L, bad)
        ah = S.get('ah', '')
        if ah:
            need_ah = min(3000, max(A['ah_min'], int(A['ah_r'] * L)))
            if alat.text_len(ah) < need_ah:
                bad('AH SHORT', '%d < %d' % (alat.text_len(ah), need_ah))
        kr = S.get('kr', '')
        if alat.text_len(kr) < KR_MIN:
            bad('KR SHORT', 'catatan tahqiq %d < %d' % (alat.text_len(kr), KR_MIN))
        is_ = S.get('is', '')
        need_is = max(A['is_min'], int(A['is_r'] * L))
        if is_ and alat.text_len(is_) < need_is:
            bad('IS SHORT', '%d < %d' % (alat.text_len(is_), need_is))
        if re.search(r'(?i)(kekeliruan|kesalahan) (siswa|pembaca|yang (lazim|sering|umum))|salah paham', re.sub(r'<[^>]+>', ' ', is_)):
            bad('IS KELIRU', 'kekeliruan yang lazim dipindah ke miskonsepsi (nt), bukan di pelajaran (is)')
        nt = S.get('nt', '')
        if 'class="nb nb-k"' not in nt or nt.count('class="kr"') < A['kr_nt']:
            bad('NT WEAK', 'butuh <section class="nb nb-k"> dengan >= %d .kr' % A['kr_nt'])

        # Anti-turun-mutu dibanding file awal!
        orig_len = u.get('orig_ex_len', 0)
        new_total = (
            prose + alat.text_len(S.get('pp', '')) + alat.text_len(ah)
            + alat.text_len(kr) + alat.text_len(is_) + alat.text_len(nt)
            + alat.text_len(S.get('lt', '')) + alat.text_len(S.get('pr', ''))
            + alat.text_len(S.get('aj', ''))
            + alat.text_len(rk) + alat.text_len(mf) + alat.text_len(S.get('sp', ''))
        )
        if orig_len > 0 and new_total < orig_len:
            bad('EX BELOW ORIG', 'total pembahasan baru (%d) < versi awal (%d) — kualitas tidak boleh turun!' % (new_total, orig_len))

        # Takhrij riwayat (bila ada)
        tk = S.get('tk') or []
        if not isinstance(tk, list):
            bad('TK FORMAT', 'tk = daftar [{"r","s","d"}]')
            tk = []
        for i, t in enumerate(tk, 1):
            if not isinstance(t, dict) or not t.get('r') or not t.get('s') or t.get('d') not in DERAJAT:
                bad('TK ITEM', 'butir %d: wajib r, s, d (%s)' % (i, '/'.join(sorted(DERAJAT))))
        if len(tk) < TK_NEED(u.get('hd', 0)):
            bad('TK LOW', '%d takhrij < %d' % (len(tk), TK_NEED(u.get('hd', 0))))

        # Ayat, tokoh, SVG
        for f in ('pr', 'nq', 'ex', 'pp', 'ah', 'kr', 'is', 'nt', 'lt', 'aj', 'rk', 'sp'):
            h = S.get(f)
            if not isinstance(h, str):
                continue
            self.cek_ayat(f, h, bad)
            self.cek_tokoh(f, h, bad)
        self.cek_svg_all(uid, S, iss)

        # Anti-boilerplate
        for p in re.findall(r'<p>(.*?)</p>', ex + is_ + nt + ah + kr + S.get('aj', ''), re.S):
            t = re.sub(r'\s+', ' ', p).strip()
            if len(t) > 130:
                if t in self.SEEN and self.SEEN[t] != uid:
                    bad('BOILERPLATE', 'sama dengan %s: %s' % (self.SEEN[t], t[:60]))
                else:
                    self.SEEN[t] = uid

        return iss, {'jn': jn, 'L': L, 'ex': prose, 'need': need, 'new_tot': new_total, 'orig': orig_len, 'viz': nviz}

    def check_bab(self, kn, lengkap):
        iss = []
        f = self.sy / ('%02d' % kn) / 'bab.json'
        m = self.M[kn]
        if not f.exists():
            return ['[BAB MISSING] %02d/bab.json' % kn]
        S = json.loads(f.read_text(encoding='utf-8'))
        def bad(code, msg=''):
            iss.append('[%s] %02d/bab.json%s' % (code, kn, (': ' + msg) if msg else ''))
        if S.get('kn') != kn:
            bad('KN')
        self.gaya({k: S.get(k) for k in ('intro', 'kartu', 'banding', 'ks')}, bad)
        if not S.get('id') or len(S['id']) < 3:
            bad('ID', 'judul Indonesia bab')
        intro = S.get('intro', '')
        pm = re.search(r'<div class="peta">(.*?)</div>\s*$', intro, re.S)
        if not pm:
            bad('PETA ERR', 'intro harus ditutup <div class="peta">')
        elif '<b>' not in pm.group(1) or '<small>' not in pm.group(1):
            bad('PETA FORMAT', '.peta memakai <div class="cNs"><b>…</b><small>…</small></div>')
        if alat.text_len(intro) < 1200:
            bad('INTRO SHORT', '%d < 1200' % alat.text_len(intro))
        p = S.get('pohon', '')
        pv = re.search(r'<figure class="viz">\s*<p class="vt">[^<]*</p>\s*<svg\b[^>]*data-bentuk="([^"]+)"', p)
        if not pv:
            bad('POHON', 'pohon bab wajib <figure class="viz"> berisi <svg data-bentuk=…>')
        elif pv.group(1) not in POHON_BAB:
            bad('POHON BENTUK', '"%s": pakai salah satu %s' % (pv.group(1), sorted(POHON_BAB)))
        ks = S.get('ks', '')
        if not ks.startswith('<ol class="ksl">') or not (3 <= ks.count('<li') <= 8):
            bad('KS', 'ks = <ol class="ksl"> 3–8 butir')
        for fk in ('intro', 'kartu', 'pohon', 'banding', 'ks'):
            h = S.get(fk, '')
            if not h:
                continue
            tb = alat.tag_balance(h)
            if tb:
                bad('HTML ERR', '%s %s' % (fk, tb[:4]))
            lam = lambda c, msg='': iss.append('[%s] %02d/bab.json: %s' % (c, kn, msg))
            self.cek_ayat(fk, h, lam)
            self.cek_tokoh(fk, h, lam)
            for sm in re.finditer(r'<svg\b.*?</svg>', h, re.S):
                iss += check_svg(sm.group(0), 'B%02d.%s' % (kn, fk))
                iss += svg_bentuk(sm.group(0), 'B%02d.%s' % (kn, fk))[1]
        if lengkap:
            have = {p.stem for p in (self.sy / ('%02d' % kn)).glob('[0-9][0-9]-[0-9][0-9][0-9].json')}
            miss = [u['id'] for u in m['u'] if u['id'] not in have]
            if miss:
                iss.append('[HALAMAN MISSING] %02d: %d bahasan belum ada: %s' % (kn, len(miss), ', '.join(miss[:15])))
        return iss

    def keragaman(self, kn):
        seq = []
        f = self.sy / ('%02d' % kn) / 'bab.json'
        if f.exists():
            S = json.loads(f.read_text(encoding='utf-8'))
            seq += [('bab', b) for b in bentuk_list(S.get('pohon', '') + S.get('intro', ''))]
        for u in self.M[kn]['u']:
            f = self.sy / ('%02d' % kn) / (u['id'] + '.json')
            if f.exists():
                S = json.loads(f.read_text(encoding='utf-8'))
                seq += [(u['id'], b) for b in bentuk_list(''.join(v for v in S.values() if isinstance(v, str)))]
        iss = []
        for (a, x), (b, y) in zip(seq, seq[1:]):
            if x == y and x != '?':
                iss.append('[SVG ULANG] B%02d: bentuk "%s" dipakai berturut-turut (%s -> %s)' % (kn, x, a, b))
        n = len(seq)
        if n >= 5:
            al = sum(1 for _, b in seq if b == 'alur')
            if al / n > ALUR_MAX:
                iss.append('[SVG ALUR] B%02d: %d dari %d visual berbentuk alur (> %.0f%%)' % (kn, al, n, ALUR_MAX * 100))
        if n >= 6:
            for b, c in collections.Counter(b for _, b in seq).items():
                if c / n > SATU_MAX:
                    iss.append('[SVG SERAGAM] B%02d: bentuk "%s" %d dari %d visual (> %.0f%%)' % (kn, b, c, n, SATU_MAX * 100))
        return iss, seq

    def check_buku(self):
        iss = []
        f = self.kdir / 'buku.json'
        if not f.exists():
            return ['[BUKU MISSING] kitab/%s/buku.json' % self.slug]
        S = json.loads(f.read_text(encoding='utf-8'))
        if alat.text_len(S.get('pengantar', '')) < 2200:
            iss.append('[BUKU] pengantar < 2200 huruf')
        if not re.search(r'<svg\b[^>]*data-bentuk=', S.get('peta', '')):
            iss.append('[BUKU] peta seluruh kitab wajib <svg data-bentuk=…>')
        for fk in ('pengantar', 'peta', 'glosarium'):
            val = S.get(fk, '')
            if not val:
                continue
            tb = alat.tag_balance(val)
            if tb:
                iss.append('[BUKU HTML] %s %s' % (fk, tb[:4]))
            lam = lambda c, msg='': iss.append('[%s] buku.%s: %s' % (c, fk, msg))
            self.cek_ayat(fk, val, lam)
            self.cek_tokoh(fk, val, lam)
            for sm in re.finditer(r'<svg\b.*?</svg>', val, re.S):
                iss += check_svg(sm.group(0), 'buku.' + fk) + svg_bentuk(sm.group(0), 'buku.' + fk)[1]
        for k, v in self.TOKOH.items():
            if not isinstance(v, dict) or not v.get('ar') or not v.get('w') or alat.text_len(v.get('ket', '')) < 60:
                iss.append('[TOKOH] "%s": wajib ar, w, ket >= 60 huruf' % k)
        return iss


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(0)
    slug = sys.argv[1]
    flags = [a for a in sys.argv[2:] if a.startswith('--')]
    args = [a for a in sys.argv[2:] if not a.startswith('--')]
    ck = Checker(slug)
    total = 0

    if '--semua' in flags:
        for x in ck.check_buku():
            print('  ' + x); total += 1
        for kn in sorted(ck.M):
            bdir = ck.sy / ('%02d' % kn)
            if not bdir.exists():
                continue
            for x in ck.check_bab(kn, '--lengkap' in flags):
                print('  ' + x); total += 1
            for u in ck.M[kn]['u']:
                fp = bdir / (u['id'] + '.json')
                if not fp.exists():
                    continue
                S = json.loads(fp.read_text(encoding='utf-8'))
                iss, info = ck.check_unit(u['id'], S)
                for x in iss: print('  ' + x)
                total += len(iss)
            iss, _ = ck.keragaman(kn)
            for x in iss: print('  ' + x)
            total += len(iss)
        print('\nSUMMARY %s (--semua): TOTAL ISSUES: %d' % (slug, total))
        sys.exit(1 if total else 0)

    a = args[0]
    if a == 'buku':
        for x in ck.check_buku():
            print('  ' + x); total += 1
        print('\nSUMMARY %s/buku: TOTAL ISSUES: %d' % (slug, total))
        sys.exit(1 if total else 0)

    uids, babs = [], []
    if re.fullmatch(r'\d+', a):
        kn = int(a); babs = [kn]
        uids = [p.stem for p in sorted((ck.sy / ('%02d' % kn)).glob('[0-9][0-9]-[0-9][0-9][0-9].json'))]
    else:
        mm = re.fullmatch(r'(\d\d-\d\d\d)(?:\.\.(\d\d-\d\d\d))?', a)
        if not mm or mm.group(1) not in ck.U:
            print('Argumen tidak dikenal:', a); sys.exit(2)
        i0 = ck.ORDER.index(mm.group(1))
        i1 = ck.ORDER.index(mm.group(2)) if mm.group(2) else i0
        uids = ck.ORDER[i0:i1 + 1]

    for kn in babs:
        for x in ck.check_bab(kn, '--lengkap' in flags):
            print('  ' + x); total += 1
    for uid in uids:
        fp = ck.sy / uid[:2] / (uid + '.json')
        if not fp.exists():
            print('  [MISSING FILE] kitab/%s/bab/%s/%s.json' % (slug, uid[:2], uid)); total += 1; continue
        try:
            S = json.loads(fp.read_text(encoding='utf-8'))
        except Exception as e:
            print('  [JSON ERR] %s: %s' % (uid, e)); total += 1; continue
        if S.get('id') != uid:
            print('  [ID ERR] %s: "id" harus "%s"' % (uid, uid)); total += 1; continue
        iss, info = ck.check_unit(uid, S)
        for x in iss: print('  ' + x)
        total += len(iss)
        if info:
            print('%s: %-7s L=%4d ex=%5d/%4d tot=%5d(awal:%5d) viz=%d | %d issues' % (
                uid, info['jn'], info['L'], info['ex'], info['need'], info['new_tot'], info['orig'], info['viz'], len(iss)))
    for kn in sorted({int(x[:2]) for x in uids} | set(babs)):
        iss, seq = ck.keragaman(kn)
        for x in iss: print('  ' + x)
        total += len(iss)
        if seq:
            print('B%02d bentuk visual: %s' % (kn, ' · '.join(b for _, b in seq)))
    print('\nSUMMARY %s %s (%d bahasan): TOTAL ISSUES: %d' % (slug, a, len(uids), total))
    sys.exit(1 if total else 0)


if __name__ == '__main__':
    main()
