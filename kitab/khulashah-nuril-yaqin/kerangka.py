#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bangun ulang kitab/khulashah-nuril-yaqin/data.json dari awal/ (27 bab, 159 bahasan).

Pakai: python3 kitab/khulashah-nuril-yaqin/kerangka.py
Matan diambil utuh dari awal/; orig_ex_len dikunci dari panjang syarah awal (anti-turun-mutu).
"""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import sumber

KDIR = pathlib.Path(__file__).resolve().parent

BAGIAN = [
    dict(id='Bagian I · Muqaddimah Kitab', ar='مُقَدِّمَةُ الْكِتَابِ'),
    dict(id='Bagian II · Periode Pertama: Sebelum Kenabian', ar='الدَّوْرُ الْأَوَّلُ مِنْ حَيَاةِ رَسُولِ اللَّهِ ﷺ'),
    dict(id='Bagian III · Periode Kedua: Makkah hingga Hijrah', ar='الدَّوْرُ الثَّانِي مِنْ حَيَاةِ رَسُولِ اللَّهِ ﷺ'),
    dict(id='Bagian IV · Sirah di Madinah: Tahun 1–11 Hijriah (Jilid 2)', ar='حَيَاتُهُ ﷺ بَعْدَ الْهِجْرَةِ'),
    dict(id='Bagian V · Keluarga, Sifat, dan Mukjizat Beliau ﷺ', ar='شَمَائِلُهُ وَأَهْلُ بَيْتِهِ ﷺ'),
    dict(id='Bagian VI · Khulafaur Rasyidin (Jilid 3)', ar='اَلْخُلَفَاءُ الرَّاشِدُونَ'),
]

D1 = lambda a, b: ['j1-d%02d' % i for i in range(a, b + 1)]
D2 = lambda a, b: ['j2-d%02d' % i for i in range(a, b + 1)]
D3 = lambda a, b: ['dars-%02d' % i for i in range(a, b + 1)]
TH = ['Pertama', 'Kedua', 'Ketiga', 'Keempat', 'Kelima', 'Keenam', 'Ketujuh', 'Kedelapan', 'Kesembilan', 'Kesepuluh', 'Kesebelas']
TH_TEMA = {1: 'Masjid Nabawi, Yahudi Madinah, dan Izin Berperang', 2: 'Perang Badar dan Syariat-Syariat Baru', 3: 'Perang Uhud',
           4: 'Bani Nadhir dan Peristiwa-Peristiwanya', 5: 'Haditsul Ifki, Khandaq, dan Bani Quraizhah', 6: 'Hudaibiyah dan Bai\'atur Ridhwan',
           7: 'Khaibar dan Umrah Qadha\'', 8: 'Fathu Makkah, Hunain, dan Thaif', 9: 'Perang Tabuk', 10: 'Haji Wada\'',
           11: 'Sakit dan Wafatnya Rasulullah ﷺ'}
TH_D = {1: (1, 3), 2: (4, 7), 3: (8, 12), 4: (13, 14), 5: (15, 21), 6: (22, 24), 7: (25, 28), 8: (29, 36), 9: (37, 39), 10: (40, 42), 11: (43, 46)}

# (kn, bg, judul, ar, jilid, [pid...])
BAB = [
    (0, 0, 'Muqaddimah Kitab', 'مُقَدِّمَةُ الْكِتَابِ', 1, ['j1-muqaddimah']),
    (1, 1, 'Nasab, Kelahiran, dan Masa Kecil Nabi ﷺ', 'نَسَبُهُ وَمَوْلِدُهُ وَطُفُولَتُهُ ﷺ', 1, D1(1, 5)),
    (2, 1, 'Masa Muda hingga Menjelang Kerasulan', 'شَبَابُهُ ﷺ إِلَى قُبَيْلِ الْبِعْثَةِ', 1, D1(6, 11) + ['j1-khulashah1']),
    (3, 2, 'Permulaan Wahyu dan Dakwah Pertama', 'بَدْءُ الْوَحْيِ وَأَوَّلُ الدَّعْوَةِ', 1, D1(12, 17)),
    (4, 2, 'Permusuhan dan Gangguan Quraisy', 'عَدَاوَةُ قُرَيْشٍ وَإِيذَاؤُهَا', 1, D1(18, 23)),
    (5, 2, 'Hijrah ke Habasyah dan Pemboikotan', 'الْهِجْرَةُ إِلَى الْحَبَشَةِ وَالْمُقَاطَعَةُ', 1, D1(24, 30)),
    (6, 2, 'Tahun Duka, Thaif, dan Isra\' Mi\'raj', 'عَامُ الْحُزْنِ وَالطَّائِفُ وَالْإِسْرَاءُ وَالْمِعْرَاجُ', 1, D1(31, 36)),
    (7, 2, 'Kaum Anshar, Bai\'at \'Aqabah, dan Hijrah', 'الْأَنْصَارُ وَبَيْعَتَا الْعَقَبَةِ وَالْهِجْرَةُ', 1, D1(37, 44)),
    (8, 2, 'Tiba di Quba\' dan Madinah', 'الْوُصُولُ إِلَى قُبَاءٍ وَالْمَدِينَةِ', 1, D1(45, 48) + ['j1-khulashah2']),
]
for t in range(1, 12):
    a, b = TH_D[t]
    ar = sumber.info(2, 'j2-th%d' % t)['tar']
    BAB.append((8 + t, 3, 'Tahun %s Hijriah: %s' % (TH[t - 1], TH_TEMA[t]), ar, 2, D2(a, b) + ['j2-kh%d' % t]))
BAB += [
    (20, 4, 'Keluarga, Sifat, Akhlak, dan Mukjizat Beliau ﷺ', 'شَمَائِلُهُ وَأَهْلُ بَيْتِهِ وَمُعْجِزَاتُهُ ﷺ', 2, D2(47, 51) + ['j2-mujizat']),
    (21, 5, 'Muqaddimah Jilid 3 dan Para Khalifah yang Lurus', 'مُقَدِّمَةُ الْمُؤَلِّفِ وَالْخُلَفَاءُ الرَّاشِدُونَ', 3, ['muqaddimah', 'dars-01']),
    (22, 5, 'Kekhalifahan Abu Bakar ash-Shiddiq', 'خِلَافَةُ أَبِي بَكْرٍ الصِّدِّيقِ رَضِيَ اللَّهُ عَنْهُ', 3, D3(2, 12) + ['ringkasan-abu-bakar']),
    (23, 5, 'Kekhalifahan Umar: Pembukaan Syam, Mesir, dan Persia', 'خِلَافَةُ عُمَرَ رَضِيَ اللَّهُ عَنْهُ: الْفُتُوحَاتُ', 3, D3(13, 22)),
    (24, 5, 'Kekhalifahan Umar: Perangai, Jasa, dan Syahidnya', 'خِلَافَةُ عُمَرَ رَضِيَ اللَّهُ عَنْهُ: سِيرَتُهُ وَاسْتِشْهَادُهُ', 3, D3(23, 26) + ['ringkasan-umar']),
    (25, 5, 'Kekhalifahan Utsman bin Affan', 'خِلَافَةُ عُثْمَانَ بْنِ عَفَّانَ رَضِيَ اللَّهُ عَنْهُ', 3, D3(27, 30) + ['ringkasan-utsman']),
    (26, 5, 'Kekhalifahan Ali dan al-Hasan', 'خِلَافَةُ عَلِيٍّ وَالْحَسَنِ رَضِيَ اللَّهُ عَنْهُمَا', 3, D3(31, 39) + ['ringkasan-ali', 'dars-40']),
]

JN = {
    'j1-muqaddimah': 'bayan', 'muqaddimah': 'bayan', 'dars-01': 'bayan',
    'j1-d01': 'akidah', 'j1-d35': 'akidah', 'j2-mujizat': 'akidah',
    'j2-d07': 'hukum', 'j2-d20': 'hukum', 'j2-d21': 'hukum',
    'j2-d51': 'adab', 'dars-23': 'adab',
}
KHUL = re.compile(r'(khulashah\d|kh\d+|ringkasan-)')
AR_DIG = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')


def mt_html(P):
    out, in_kaki = [], False
    for p in P:
        if p['k'] == 'sh':
            in_kaki = p['tr'].startswith('Catatan Kaki')
            out.append('<p class="sh">%s</p>' % p['ar'])
            continue
        n = p['n'].translate(AR_DIG)
        pre = ('(%s) ' % n if in_kaki else '%s- ' % n) if n else ''
        out.append('<p>%s%s</p>' % (pre, p['ar']))
    return ''.join(out)


def pg(j, pid, khul):
    m = re.search(r'(\d+)$', pid)
    if khul:
        return 'Jilid %d · Khulashah' % j
    if 'muqaddimah' in pid:
        return 'Jilid %d · Muqaddimah' % j
    if pid == 'j2-mujizat':
        return 'Jilid 2 · Penutup Kitab'
    return 'Jilid %d · Dars %d' % (j, int(m.group(1)))


def main():
    out_bab, total = [], 0
    for kn, bg, judul, ar, j, pids in BAB:
        us = []
        for i, pid in enumerate(pids, 1):
            inf = sumber.info(j, pid)
            P = sumber.pairs(j, pid)
            mt = mt_html(P)
            khul = bool(KHUL.search(pid))
            title = inf['title']
            if khul:
                title = re.sub(r'\s*\(untuk Dihafal\)', '', title)
                if j == 3:
                    title = title.replace('Ringkasan Sirah', 'Ringkasan Kekhalifahan')
                title += ' (Khulashah untuk Dihafal)' if j != 3 else ''
            us.append(dict(
                id='%02d-%03d' % (kn, i), title=title, tar=inf['tar'],
                jn='bayan' if khul else JN.get(pid, 'kisah'), pg=pg(j, pid, khul), mt=mt,
                len=sumber.alat_len(mt) if hasattr(sumber, 'alat_len') else len(re.findall(r'[؀-ۿ]', re.sub(r'<[^>]+>', '', mt))),
                orig_ex_len=sumber.orig_ex_len(j, pid), hd=sumber.hd_count(j, pid),
                src='%d:%s' % (j, pid), khul=1 if khul else 0,
            ))
        total += len(us)
        out_bab.append(dict(kn=kn, bg=bg, id=judul, ar=ar, jilid=j, heads=[], u=us))
    data = dict(BAGIAN=BAGIAN, BAB=out_bab)
    (KDIR / 'data.json').write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf-8')
    print('data.json: %d bab, %d bahasan' % (len(out_bab), total))
    for m in out_bab:
        print('  Bab %2d (J%d) %-58s %2d bahasan  orig=%s' % (m['kn'], m['jilid'], m['id'][:58], len(m['u']), sum(u['orig_ex_len'] for u in m['u'])))


if __name__ == '__main__':
    main()
