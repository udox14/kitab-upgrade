#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bantu membaca seluruh bahan sumber `awal/` dan `peta_awal.json` untuk satu bahasan atau satu bab.

Pakai:
  python3 kitab/khulashah-nuril-yaqin/baca_sumber.py 01-001
  python3 kitab/khulashah-nuril-yaqin/baca_sumber.py bab 2
"""
import html, json, pathlib, re, sys

KDIR = pathlib.Path(__file__).resolve().parent
AWAL = KDIR.parents[1] / 'awal'
PETA = json.loads((KDIR / 'peta_awal.json').read_text(encoding='utf-8'))


def dump_uid(uid):
    u = PETA[uid]
    print('=' * 76)
    print(f"UID: {uid} | src_key: {u['src_key']} | pg: {u['pg']} | orig_ex_len: {u['orig_ex_len']}")
    print(f"TITLE: {u['title']} | TAR: {u['tar']}")
    print('--- MT (persis dari data.json) ---')
    print(u['mt'])
    print('--- TR_AWAL ---')
    print(u['tr_awal'])
    if u.get('fn'):
        print(f"--- FN ({len(u['fn'])} hasyiyah pengarang) ---")
        print(json.dumps(u['fn'], ensure_ascii=False, indent=2))
    if u.get('khulashah_dars'):
        print('--- KHULASHAH DARS (Jilid 1) ---')
        print(json.dumps(u['khulashah_dars'], ensure_ascii=False))
    if u.get('asilah'):
        print('--- ASILAH ---')
        print(json.dumps(u['asilah'], ensure_ascii=False))

    # Dump isi bersih artikel di awal/ (tanpa duplikasi -teks / sec-teks)
    txt = (AWAL / u['src_file']).read_text(encoding='utf-8')
    key = u['src_key']
    m = re.search(rf'<article\b[^>]*(?:data-key|id)="{re.escape(key)}"[^>]*>(.*?)</article>', txt, re.S)
    if m:
        body = m.group(1)
        body = re.sub(rf'<section class="part"[^>]*id="{re.escape(key)}-teks"[^>]*>.*?</section>(?=\s*<section)', '', body, flags=re.S)
        body = re.sub(r'<section class="part sec-teks"[^>]*>.*?</section>', '', body, flags=re.S)
        body = re.sub(r'<section class="matan[^"]*"[^>]*>.*?</section>', '', body, flags=re.S)
        body = re.sub(r'<section class="translation[^"]*"[^>]*>.*?</section>', '', body, flags=re.S)
        body = re.sub(r'<div class="peta-fasal">.*?</div>', '', body, flags=re.S)
        t = re.sub(r'</(p|h[1-6]|li|tr|div)>', '\n', body)
        t = re.sub(r'<[^>]+>', ' ', t)
        lines = [re.sub(r'\s+', ' ', html.unescape(l)).strip() for l in t.splitlines() if l.strip()]
        print('--- ISI PEMBAHASAN AWAL ---')
        print('\n'.join(lines))


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    if sys.argv[1] == 'bab':
        kn = int(sys.argv[2])
        uids = [k for k, v in PETA.items() if v['kn'] == kn]
        for uid in uids:
            u = PETA[uid]
            print(f"{uid} | {u['src_key']:20s} | fn={len(u['fn']):2d} | orig={u['orig_ex_len']:5d} | {u['title']}")
    else:
        for uid in sys.argv[1:]:
            dump_uid(uid)


if __name__ == '__main__':
    main()
