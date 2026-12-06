#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tampilkan bahan sumber lengkap (matan, Is'ad ar-Rafiq, dan awal/) untuk satu bahasan Sullam at-Taufiq.

Pemakaian:
  python3 kitab/sullam-at-taufiq/ambil.py 07-002
  python3 kitab/sullam-at-taufiq/ambil.py 07-002 --isad-max 15000
  python3 kitab/sullam-at-taufiq/ambil.py --bab 7
"""
import html as htmllib
import json
import pathlib
import re
import sys

KDIR = pathlib.Path(__file__).resolve().parent
ROOT = KDIR.parents[1]
DATA = json.loads((KDIR / "data.json").read_text(encoding="utf-8"))
PETA = json.loads((KDIR / "sumber" / "peta_sumber.json").read_text(encoding="utf-8"))
ISAD = (KDIR / "sumber" / "isad_ar_rafiq.txt").read_text(encoding="utf-8")
AWAL_HTML = (ROOT / "awal" / "Sullam at-Taufiq.html").read_text(encoding="utf-8")


def parse_awal_article(sid):
    m = re.search(rf'<article\b[^>]*\bid=["\']{re.escape(sid)}["\'][^>]*>(.*?)</article>', AWAL_HTML, re.S)
    if not m:
        return []
    body = m.group(1)
    units = []
    for u in re.findall(r'<div class="unit">(.*?)(?=<div class="unit">|$)', body, re.S):
        mt_m = re.search(r'<div class="ar matan"[^>]*>(.*?)</div>', u, re.S)
        tr_m = re.search(r'data-layer="id"[^>]*>.*?<div class="prose">(.*?)</div>\s*</div>', u, re.S)
        ex_m = re.search(r'data-layer="ex"[^>]*>.*?<div class="prose">(.*)', u, re.S)
        ex_raw = re.sub(r'</div>\s*</div>\s*$', '', ex_m.group(1)) if ex_m else ""
        units.append({
            "mt": mt_m.group(1) if mt_m else "",
            "tr": tr_m.group(1) if tr_m else "",
            "ex": ex_raw,
        })
    if not units:
        return [{"mt": "", "tr": "", "ex": body}]
    return units


def strip_html(h):
    t = re.sub(r"</(p|div|li|tr|h[1-6]|aside|blockquote)>", "\n", h)
    t = re.sub(r"<(td|th)[^>]*>", " | ", t)
    t = re.sub(r"<[^>]+>", "", t)
    t = htmllib.unescape(t)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


def find_unit(uid):
    for b in DATA["BAB"]:
        for u in b["u"]:
            if u["id"] == uid:
                return b, u
    return None, None


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return
    if args[0] == "--bab":
        kn = int(args[1])
        for b in DATA["BAB"]:
            if b["kn"] == kn:
                print(f"=== BAB {kn}: {b['id']} ({b['ar']}) ===")
                for u in b["u"]:
                    p = PETA[u["id"]]
                    print(f"  {u['id']} [{u['jn']}] {u['title']} | mt={u['len']} | orig_ex={u['orig_ex_len']} | isad={p['isad_len']} ({p['isad_pg']})")
        return

    uid = args[0]
    isad_max = 12000
    if "--isad-max" in args:
        isad_max = int(args[args.index("--isad-max") + 1])

    bab, u = find_unit(uid)
    if not u:
        print(f"Bahasan {uid} tidak ditemukan.")
        sys.exit(1)
    p = PETA[uid]
    print(f"================================================================")
    print(f"ID     : {uid} ({u['jn']}) — Bab {bab['kn']}: {bab['id']}")
    print(f"JUDUL  : {u['title']}")
    print(f"MATAN  : {u['len']} huruf Arab | {u['mt'].count('<p>')} paragraf")
    print(f"ORIG EX: {u['orig_ex_len']} huruf (WAJIB DILAMPAUI)")
    print(f"IS'AD  : {p['isad_pg']} ({p['isad_len']} karakter)")
    print(f"================================================================\n")
    print(">>> MATAN MURNI (per <p>) <<<")
    for idx, para in enumerate(re.findall(r"<p>(.*?)</p>", u["mt"], re.S), 1):
        print(f"[P{idx}] {para}\n")

    print(">>> TEKS IS'AD AR-RAFIQ (SYARAH UTAMA) <<<")
    isad_slice = ISAD[p["isad_start"]:p["isad_end"]]
    if len(isad_slice) > isad_max:
        print(isad_slice[:isad_max])
        print(f"\n... [TERPOTONG: total {len(isad_slice)} karakter; pakai --isad-max {len(isad_slice)+100} untuk penuh] ...\n")
    else:
        print(isad_slice)

    print("\n>>> BAHAN ASAL DI awal/Sullam at-Taufiq.html <<<")
    for ref in p["awal_refs"]:
        sid, ui, frac = ref
        us = parse_awal_article(sid)
        print(f"\n--- awal/{sid}[{ui}] (porsi {frac}) ---")
        if ui < len(us):
            print("[TERJEMAH AWAL]\n" + strip_html(us[ui]["tr"]))
            print("\n[PENJELASAN AWAL]\n" + strip_html(us[ui]["ex"]))

    for sid in p.get("extra_awal_refs", []):
        us = parse_awal_article(sid)
        print(f"\n--- EXTRA awal/{sid} (wajib serap faedah pentingnya!) ---")
        for i, ux in enumerate(us):
            print(f"[Unit {i}] " + strip_html(ux["tr"])[:600])
            print(strip_html(ux["ex"]))


if __name__ == "__main__":
    main()
