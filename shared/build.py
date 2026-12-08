#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pembangun HTML universal proyek kitab-upgrade.

Pakai:
  python3 shared/build.py <slug>        -> validasi & bangun dist/<file>.html untuk kitab <slug>
  python3 shared/build.py <slug> --cek  -> validasi saja
"""
import copy, glob, json, os, pathlib, re, sys
import alat

SHARED = alat.SHARED
ROOT = alat.ROOT
UNIT_FIELDS = {'id', 'title', 'jn', 'pr', 'bt', 'mtn', 'mtr', 'nq', 'sp', 'mt', 'tr', 'rk', 'mf', 'mfn', 'ex', 'pp', 'ah', 'tk', 'kr', 'is', 'nt', 'lt', 'aj', 'fn', 'pg', 'catatan'}
BAB_FIELDS = {'kn', 'id', 'ar', 'intro', 'kartu', 'pohon', 'banding', 'ks', 'ikhtisar', 'latihan', 'hd', 'catatan'}
HTML_FIELDS = {'pr', 'bt', 'mtn', 'mtr', 'nq', 'sp', 'mt', 'tr', 'rk', 'mf', 'ex', 'pp', 'ah', 'kr', 'is', 'nt', 'lt', 'aj', 'intro', 'kartu', 'pohon', 'banding', 'ks', 'ikhtisar', 'latihan'}


def jload(p, errors, name):
    try:
        return json.loads(p.read_text(encoding='utf-8'))
    except Exception as e:
        errors.append('%s: JSON rusak (%s)' % (name, e))
        return None


def js(o):
    return json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')


def theme_css(meta):
    t = meta.get('theme') or {}
    lt = t.get('light') or {}
    dk = t.get('dark') or {}
    lines = []
    if lt:
        body = '; '.join(f'{k}:{v}' for k, v in lt.items())
        lines.append(f':root{{{body}}}')
    if dk:
        body = '; '.join(f'{k}:{v}' for k, v in dk.items()) + '; color-scheme:dark'
        lines.append(f'@media (prefers-color-scheme: dark){{:root:not([data-theme="light"]){{{body}}}}}')
        lines.append(f':root[data-theme="dark"]{{{body}}}')
    return '\n'.join(lines)


def merge(slug):
    kdir = alat.kitab_dir(slug)
    meta = alat.load_meta(slug)
    J = alat.load_data(slug)
    MB = J['BAB']
    by_kn = {m['kn']: m for m in MB}
    U = {u['id']: (m, u) for m in MB for u in m['u']}
    errors, warns, done_units = [], [], []

    bk_f = kdir / 'buku.json'
    BK = jload(bk_f, errors, 'buku.json') if bk_f.exists() else {}
    TK = alat.load_tokoh(slug)

    for d in sorted((kdir / 'bab').glob('[0-9][0-9]')):
        kn = int(d.name)
        if kn not in by_kn:
            errors.append('bab/%s: bab tidak ada di data.json' % d.name)
            continue
        m = by_kn[kn]
        bf = d / 'bab.json'
        if bf.exists():
            S = jload(bf, errors, '%02d/bab.json' % kn)
            if S is not None:
                if S.get('kn') != kn:
                    errors.append('%02d/bab.json: "kn" harus %d' % (kn, kn))
                for f in S:
                    if f not in BAB_FIELDS:
                        errors.append('%02d/bab.json: isian tidak dikenal "%s"' % (kn, f))
                for f in ('intro', 'kartu', 'pohon', 'banding', 'ks', 'ikhtisar', 'latihan'):
                    if S.get(f):
                        e = alat.tag_balance(S[f])
                        if e:
                            errors.append('%02d/bab.json %s: %s' % (kn, f, '; '.join(e[:5])))
                        m[f] = S[f]
                if S.get('id'):
                    m['id'] = S['id']
                if S.get('ar'):
                    m['ar'] = S['ar']
                for hi, txt in (S.get('hd') or {}).items():
                    try:
                        m['heads'][int(hi)]['id'] = txt
                    except (ValueError, IndexError):
                        errors.append('%02d/bab.json hd: indeks %s tidak ada' % (kn, hi))

        for fp in sorted(d.glob('[0-9][0-9]-[0-9][0-9][0-9].json')):
            uid = fp.stem
            name = '%02d/%s' % (kn, fp.name)
            S = jload(fp, errors, name)
            if S is None:
                continue
            if uid not in U or U[uid][0] is not m:
                errors.append('%s: bahasan %s tidak ada di bab %d' % (name, uid, kn))
                continue
            if S.get('id') != uid:
                errors.append('%s: "id" harus "%s"' % (name, uid))
                continue
            u = U[uid][1]
            bad = False
            for fk, v in S.items():
                if fk not in UNIT_FIELDS:
                    errors.append('%s: isian tidak dikenal "%s"' % (name, fk)); bad = True; continue
                if fk in HTML_FIELDS and isinstance(v, str):
                    e = alat.tag_balance(v)
                    if e:
                        errors.append('%s %s: %s' % (name, fk, '; '.join(e[:5]))); bad = True
            if bad:
                continue
            for fk, v in S.items():
                if fk in ('id', 'catatan'):
                    continue
                u[fk] = v
            if not S.get('tr') and (u.get('mt') or S.get('mt') or not meta.get('allowNoMatan')):
                warns.append('%s: belum ada terjemah (tr)' % name)
            done_units.append(uid)

    return meta, J, MB, errors, warns, done_units, BK or {}, TK or {}


def slim(m):
    m = copy.deepcopy(m)
    for u in m['u']:
        for k in ('len', 'orig_ex_len', 'hd', 'sig', 'ay'):
            u.pop(k, None)
    return m


def render(meta, J, sub, BK, TK, jilid_nama=None):
    tpl = (SHARED / 'template.html').read_text(encoding='utf-8')
    style = (SHARED / 'style.css').read_text(encoding='utf-8').replace('{{THEME_CSS}}', theme_css(meta))
    used = set(re.findall(r'data-t=\\?"([^"\\]+)', js(sub) + js(BK)))
    m_out = dict(meta)
    if jilid_nama:
        m_out['brandLat'] = f"{meta['brandLat']} · {jilid_nama}"
    title = m_out['brandLat']
    out = (
        tpl.replace('{{TITLE}}', title)
        .replace('{{DESC}}', meta.get('desc', title))
        .replace('{{STYLE}}', style)
        .replace('{{BRAND_AR}}', meta.get('brandAr', ''))
        .replace('{{BRAND_LAT}}', title)
        .replace('{{BRAND_SUB}}', meta.get('brandSub', ''))
        .replace('{{SEARCH_PH}}', meta.get('searchPh', 'Cari kata Arab, istilah, atau bahasan...'))
        .replace('{{FOOT}}', meta.get('foot', ''))
        .replace('{{META}}', js({k: m_out.get(k) for k in ('brandAr', 'brandLat', 'brandSub', 'storageKey', 'labels', 'chipLabels', 'jnLabels', 'modes', 'krBottom', 'mfBeforeRk', 'spBeforeMt', 'tashrifMode')}))
        .replace('{{BAGIAN}}', js(J.get('BAGIAN', [])))
        .replace('{{BAB}}', js([slim(m) for m in sub]))
        .replace('{{BUKU}}', js(BK))
        .replace('{{TOKOH}}', js({k: v for k, v in TK.items() if k in used}))
    )
    return out


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)
    slug = sys.argv[1]
    cek = '--cek' in sys.argv
    meta, J, MB, errors, warns, done_units, BK, TK = merge(slug)
    A = [u for m in MB for u in m['u']]
    st = {
        'bahasan': len(A),
        'terjemah': sum(1 for u in A if u.get('tr')),
        'syarah': sum(1 for u in A if u.get('ex')),
        'bab_json': sorted(m['kn'] for m in MB if m.get('intro')),
    }
    for w in warns[:20]:
        print('PERINGATAN', w)
    for e in errors:
        print('GALAT', e)
    print('Ringkasan %s:' % slug, json.dumps(st, ensure_ascii=False))
    if errors:
        print('Build dibatalkan: perbaiki galat di atas.')
        sys.exit(1)
    if cek:
        print('Cek OK.')
        return
    dist = ROOT / 'dist'
    dist.mkdir(exist_ok=True)
    jilids = meta.get('jilid') or [{'nama': None, 'file': meta['outFile'], 'dari': min(m['kn'] for m in MB), 'sampai': max(m['kn'] for m in MB)}]
    for j in jilids:
        sub = [m for m in MB if j['dari'] <= m['kn'] <= j['sampai']]
        html = render(meta, J, sub, BK, TK, j.get('nama'))
        out_p = dist / j['file']
        out_p.write_text(html, encoding='utf-8')
        mb = len(html.encode('utf-8')) / 1e6
        warn = '  <-- MENDEKATI 10 MB (batas Kitabuna)!' if mb > 9 else ''
        print('Tulis dist/%s  %.2f MB%s' % (j['file'], mb, warn))


if __name__ == '__main__':
    main()
