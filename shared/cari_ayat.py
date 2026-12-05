#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cari dan salin ayat Al-Qur'an rasm Utsmani + terjemah Kemenag.

Pakai:
  python3 shared/cari_ayat.py 2:255
  python3 shared/cari_ayat.py 2:285-286
  python3 shared/cari_ayat.py "يرفع الله الذين آمنوا"
"""
import sys
import alat


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(0)
    arg = ' '.join(sys.argv[1:]).strip()
    Q = alat.quran()
    keys = alat.ayat_ref_parse(arg)
    if keys:
        if not all(k in Q['ayat'] for k in keys):
            print('Rujukan tidak ditemukan:', arg)
            sys.exit(1)
        s = int(keys[0].split(':')[0])
        ar = ' ۝ '.join(Q['ayat'][k] for k in keys)
        tr = ' '.join(Q['id'].get(k, '') for k in keys)
        print(f"QS. {alat.surah_name(s)} ({arg}):")
        print(f'<span class="ay" data-r="{arg}">﴿{ar}﴾</span>')
        print(f'Terjemah: {tr}')
    else:
        hits = alat.cari_ayat(arg, 8)
        if not hits:
            print('Tidak ditemukan ayat yang cocok.')
            sys.exit(1)
        for r, k in hits:
            s = int(k.split(':')[0])
            print(f"[{r:.2f}] QS. {alat.surah_name(s)} ({k}):")
            print(f'  <span class="ay" data-r="{k}">﴿{Q["ayat"][k]}﴾</span>')
            print(f'  {Q["terjemah"].get(k, "")}')


if __name__ == '__main__':
    main()
