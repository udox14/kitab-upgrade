#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gabungkan kitab/<slug>/tokoh-tambahan/*.json ke kitab/<slug>/tokoh.json."""
import glob, json, pathlib, sys
import alat


def main():
    if len(sys.argv) < 2:
        print('Pakai: python3 shared/gabung_tokoh.py <slug>')
        sys.exit(0)
    slug = sys.argv[1]
    d = alat.kitab_dir(slug)
    tf = d / 'tokoh.json'
    T = json.loads(tf.read_text(encoding='utf-8')) if tf.exists() else {}
    added = 0
    files = sorted(glob.glob(str(d / 'tokoh-tambahan' / '*.json')))
    for g in files:
        p = pathlib.Path(g)
        X = json.loads(p.read_text(encoding='utf-8'))
        for k, v in X.items():
            if k not in T:
                T[k] = v
                added += 1
        p.unlink()
    tf.write_text(json.dumps(T, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'{slug}: gabung {len(files)} file -> +{added} tokoh baru (total {len(T)})')


if __name__ == '__main__':
    main()
