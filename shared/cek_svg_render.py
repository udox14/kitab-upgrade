#!/usr/bin/env python3
"""Audit SVG dengan render NYATA (Chromium + font asli Figtree & Scheherazade New).

Melengkapi cek_mutu.py (yang hanya menaksir lebar teks): di sini setiap SVG dirender,
lalu diukur dari piksel/geometri sungguhan:
  TUMPUK      tinta teks saling bertabrakan (dicek per piksel, termasuk harakat)
  TUMPAH      teks melewati tepi kotak/elips/lingkaran wadahnya
  TUMPAH-POLI teks keluar dari poligon/path wadahnya (piramida, perisai, mangkuk timbangan)
  TUMPAH-V    teks melewati tepi atas/bawah kotak
  GARIS       garis sv-ln yang terlihat menembus teks
  PANAH       kepala panah menimpa teks
  KELUAR      teks keluar viewBox
Hasil: <outdir>/hasil.json + PNG tiap SVG untuk ditinjau mata.

Persiapan sekali (butuh internet ke registry npm/pip):
  pip install playwright --break-system-packages && python3 -m playwright install chromium
  mkdir -p /tmp/fonts && cd /tmp/fonts && npm pack @fontsource/figtree @fontsource/scheherazade-new \
     && for f in *.tgz; do tar xzf $f --one-top-level=${f%.tgz}; done
Pakai:
  python3 shared/cek_svg_render.py <slug> <outdir> [awalan-id ...]
  contoh: python3 shared/cek_svg_render.py syarah-ibnu-aqil /tmp/audit "bab/08/"
Catatan: beberapa TUMPAH kecil (1-3px) pada elips bisa diterima; selalu tinjau PNG-nya.
"""
import json, glob, re, sys, os, html
from playwright.sync_api import sync_playwright

REPO = str(__import__('pathlib').Path(__file__).resolve().parent.parent)
SLUG, OUT = sys.argv[1], sys.argv[2]
FILT = sys.argv[3:]
os.makedirs(OUT, exist_ok=True)
FD = os.environ.get('FONT_DIR', '/tmp/fonts')
def ff(fam, path, w):
    return "@font-face{font-family:'%s';src:url('file://%s') format('woff2');font-weight:%s}" % (fam, path, w)
fonts = ''.join([
    ff('Figtree', FD + '/fontsource-figtree-5.3.0/package/files/figtree-latin-400-normal.woff2', 400),
    ff('Figtree', FD + '/fontsource-figtree-5.3.0/package/files/figtree-latin-600-normal.woff2', 600),
    ff('Figtree', FD + '/fontsource-figtree-5.3.0/package/files/figtree-latin-700-normal.woff2', 700),
    ff('Scheherazade New', FD + '/fontsource-scheherazade-new-5.3.0/package/files/scheherazade-new-arabic-400-normal.woff2', 400),
    ff('Scheherazade New', FD + '/fontsource-scheherazade-new-5.3.0/package/files/scheherazade-new-arabic-700-normal.woff2', 700),
    ff('Scheherazade New', FD + '/fontsource-scheherazade-new-5.3.0/package/files/scheherazade-new-latin-400-normal.woff2', 400),
])
css = open(REPO + '/shared/style.css').read()
meta = json.load(open(REPO + '/kitab/%s/meta.json' % SLUG))
theme = ':root{' + ';'.join('%s:%s' % kv for kv in meta['theme']['light'].items()) + '}'

def collect():
    items = []
    base = REPO + '/kitab/%s/' % SLUG
    files = [base + 'buku.json'] + sorted(glob.glob(base + 'bab/*/*.json'))
    for f in files:
        d = json.load(open(f))
        rel = os.path.relpath(f, base)
        def walk(v, key):
            if isinstance(v, str):
                for i, m in enumerate(re.finditer(r'<svg\b.*?</svg>', v, re.S)):
                    items.append({'id': '%s|%s|%d' % (rel, key, i), 'svg': m.group(0)})
            elif isinstance(v, dict):
                for k, x in v.items(): walk(x, key + '.' + k if key else k)
            elif isinstance(v, list):
                for k, x in enumerate(v): walk(x, '%s[%d]' % (key, k))
        walk(d, '')
    if FILT:
        items = [it for it in items if any(it['id'].startswith(p) for p in FILT)]
    return items

JS = r"""
() => {
 const res = []; const ctx=document.createElement("canvas").getContext("2d");
 const inter = (a,b)=>{const w=Math.min(a.x2,b.x2)-Math.max(a.x1,b.x1), h=Math.min(a.y2,b.y2)-Math.max(a.y1,b.y1); return (w>0&&h>0)? w*h:0;};
 document.querySelectorAll('figure[data-id]').forEach(fig=>{
  const svg = fig.querySelector('svg'); const id = fig.dataset.id; const iss=[];
  const vb = svg.viewBox.baseVal; const inv = svg.getScreenCTM().inverse();
  const box = el => { const b=el.getBBox(); const m=inv.multiply(el.getScreenCTM());
     const pts=[[b.x,b.y],[b.x+b.width,b.y],[b.x,b.y+b.height],[b.x+b.width,b.y+b.height]].map(([x,y])=>{const p=svg.createSVGPoint();p.x=x;p.y=y;return p.matrixTransform(m);});
     const xs=pts.map(p=>p.x), ys=pts.map(p=>p.y);
     return {x1:Math.min(...xs),x2:Math.max(...xs),y1:Math.min(...ys),y2:Math.max(...ys)}; };
  const txt = [...svg.querySelectorAll('text')].filter(t=>t.textContent.trim()).map(t=>{
     const b=box(t); const cs=getComputedStyle(t);
     ctx.font = cs.fontWeight+' '+cs.fontSize+' '+cs.fontFamily;
     const mm=ctx.measureText(t.textContent);
     const base=b.y1+mm.fontBoundingBoxAscent;
     const y1=base-mm.actualBoundingBoxAscent, y2=base+mm.actualBoundingBoxDescent;
     return {k:[...svg.querySelectorAll('text')].indexOf(t), el:t, s:t.textContent.trim().slice(0,40), b, t:{x1:b.x1+0.5,x2:b.x2-0.5,y1,y2}};});
  // A. keluar viewBox
  txt.forEach(o=>{ if(o.b.x1<vb.x-1||o.b.x2>vb.x+vb.width+1||o.t.y1<vb.y-1||o.t.y2>vb.y+vb.height+1) iss.push(['KELUAR', o.s]); });
  // B. teks tumpuk teks
  for(let i=0;i<txt.length;i++)for(let j=i+1;j<txt.length;j++){
     const a=txt[i].t,b=txt[j].t; const ar=inter(a,b); if(!ar) continue;
     const sm=Math.min((a.x2-a.x1)*(a.y2-a.y1),(b.x2-b.x1)*(b.y2-b.y1));
     const oh=Math.min(a.y2,b.y2)-Math.max(a.y1,b.y1), ow=Math.min(a.x2,b.x2)-Math.max(a.x1,b.x1);
     if(oh>1.2 && ow>2) iss.push(['TUMPUK', txt[i].s+' ⟂ '+txt[j].s+' ('+oh.toFixed(1)+')', txt[i].k, txt[j].k, [Math.max(a.x1,b.x1),Math.max(a.y1,b.y1),Math.min(a.x2,b.x2),Math.min(a.y2,b.y2)]]); }
  // C. teks tumpah dari bentuk wadah
  const shapes=[...svg.querySelectorAll('rect,circle,ellipse,polygon,path')].filter(s=>{
     const c=s.getAttribute('class')||''; return /sv-(box|acc|q|bad|gold)\b/.test(c) && !/sv-ln/.test(c);});
  const sh = shapes.map(s=>({el:s,tag:s.tagName,b:box(s)}));
  txt.forEach(o=>{
     const cx=(o.b.x1+o.b.x2)/2, cy=(o.t.y1+o.t.y2)/2;
     const cont = sh.filter(s=>cx>s.b.x1&&cx<s.b.x2&&cy>s.b.y1&&cy<s.b.y2).sort((p,q)=>(p.b.x2-p.b.x1)*(p.b.y2-p.b.y1)-(q.b.x2-q.b.x1)*(q.b.y2-q.b.y1));
     if(!cont.length) return; const s=cont[0];
     let L=s.b.x1, R=s.b.x2;
     if(s.tag==='polygon'||s.tag==='path'){ const mm=inv.multiply(s.el.getScreenCTM()).inverse(); const h=o.t.y2-o.t.y1;
        const P=[[o.b.x1+2,o.t.y1+h*0.3],[o.b.x2-2,o.t.y1+h*0.3],[o.b.x1+2,o.t.y2-h*0.2],[o.b.x2-2,o.t.y2-h*0.2]];
        const out=P.filter(([x,y])=>{const p=svg.createSVGPoint();p.x=x;p.y=y;try{return !s.el.isPointInFill(p.matrixTransform(mm));}catch(e){return false;}}).length;
        if(out) iss.push(['TUMPAH-POLI', o.s]); return; }
     if(s.tag==='circle'||s.tag==='ellipse'){ const rx=(s.b.x2-s.b.x1)/2, ry=(s.b.y2-s.b.y1)/2, ox=(s.b.x1+s.b.x2)/2, oy=(s.b.y1+s.b.y2)/2;
        const yy=Math.max(Math.abs(o.t.y1-oy),Math.abs(o.t.y2-oy)); const k=1-(yy/ry)**2; const hw= k>0? rx*Math.sqrt(k):0; L=ox-hw; R=ox+hw; }
     const over=Math.max(L+2-o.b.x1, o.b.x2-(R-2));
     const overY=Math.max(s.b.y1-o.t.y1, o.t.y2-s.b.y2);
     if(over>0.5) iss.push(['TUMPAH', o.s+' ('+over.toFixed(0)+'px)']);
     else if(overY>2 && s.tag==='rect') iss.push(['TUMPAH-V', o.s+' ('+overY.toFixed(0)+'px)']);
  });
  // D. garis/panah menembus teks
  const lines=[...svg.querySelectorAll('path,line,polyline')].filter(l=>/sv-ln/.test(l.getAttribute('class')||''));
  lines.forEach(l=>{ let len=0; try{len=l.getTotalLength();}catch(e){return;}
     const m=inv.multiply(l.getScreenCTM());
     const later = sh.filter(s=> (l.compareDocumentPosition(s.el) & Node.DOCUMENT_POSITION_FOLLOWING) && getComputedStyle(s.el).fill!=='none');
     const pts=[]; for(let d=0; d<=len; d+=3){const q=l.getPointAtLength(d); const p=q.matrixTransform(m);
        const hid = later.some(s=>{ const mm=inv.multiply(s.el.getScreenCTM()).inverse(); const pp=svg.createSVGPoint(); pp.x=p.x; pp.y=p.y; const lp=pp.matrixTransform(mm); try{return s.el.isPointInFill(lp);}catch(e){return false;} });
        if(!hid) pts.push(p);}
     txt.forEach(o=>{ const n=pts.filter(p=>p.x>o.t.x1+2&&p.x<o.t.x2-2&&p.y>o.t.y1&&p.y<o.t.y2).length; if(n>=3) iss.push(['GARIS', o.s]); });
  });
  const polys=[...svg.querySelectorAll('polygon')].filter(p=>!(p.getAttribute('class')||'').match(/sv-/));
  polys.forEach(p=>{const b=box(p); txt.forEach(o=>{ if(inter(b,o.t)>8) iss.push(['PANAH', o.s]); });});
  // E. bentuk-isi saling tumpuk (kotak menimpa kotak)
  for(let i=0;i<sh.length;i++)for(let j=i+1;j<sh.length;j++){
     if(sh[i].tag!=='rect'||sh[j].tag!=='rect') continue;
     const a=sh[i].b,b=sh[j].b; const ar=inter(a,b); if(!ar) continue;
     const sm=Math.min((a.x2-a.x1)*(a.y2-a.y1),(b.x2-b.x1)*(b.y2-b.y1));
     const contained = ar/sm>0.97; if(!contained && ar/sm>0.05) iss.push(['KOTAK-TUMPUK', i+'/'+j]); }
  // F. kepadatan: rasio teks terlalu kecil di layar 760px
  res.push({id, n:txt.length, iss, vb:[vb.width,vb.height]});
 });
 return res;
}
"""


from PIL import Image
DEBUG=False
import io
def pixel_overlap(pg, fid, i, j, rect):
    sel = 'figure[data-id="%s"] svg' % fid.replace('"','\\"')
    def shot(k):
        pg.evaluate("""([sel,k])=>{const s=document.querySelector(sel); s.closest('figure').style.background='transparent'; s.closest('figure').style.border='0';
          s.querySelectorAll('*').forEach(e=>{ if(e.tagName!=='svg') e.style.visibility='hidden';});
          const t=s.querySelectorAll('text')[k]; t.style.visibility='visible';}""", [sel, k])
        el = pg.locator(sel)
        return Image.open(io.BytesIO(el.screenshot(omit_background=True))).convert('RGBA')
    def restore():
        pg.evaluate("""(sel)=>{const s=document.querySelector(sel); s.querySelectorAll('*').forEach(e=>e.style.visibility=''); s.closest('figure').style.background=''; s.closest('figure').style.border='';}""", sel)
    a = shot(i); b = shot(j); restore()
    vbw = pg.evaluate("(sel)=>document.querySelector(sel).viewBox.baseVal.width", sel)
    sc = a.size[0] / vbw
    pad = 1.5
    x1, y1, x2, y2 = [int(v*sc) for v in (rect[0]-pad, rect[1]-pad, rect[2]+pad, rect[3]+pad)]
    pa, pb = a.load(), b.load()
    hits = 0
    for y in range(max(0,y1), min(a.size[1],y2)):
        for x in range(max(0,x1), min(a.size[0],x2)):
            if pa[x,y][3] > 60:
                # cek tetangga dalam jarak ~1px (sentuhan dianggap tabrakan)
                for dx in (-2,-1,0,1,2):
                    for dy in (-2,-1,0,1,2):
                        xx, yy = x+dx, y+dy
                        if 0<=xx<a.size[0] and 0<=yy<a.size[1] and pb[xx,yy][3] > 60:
                            hits += 1; break
                    else: continue
                    break
    return hits >= 3

items = collect()
print('SVG:', len(items), file=sys.stderr)
CH = 60
allres = []
with sync_playwright() as p:
    br = p.chromium.launch(executable_path=os.environ.get("CHROME") or None)
    pg = br.new_page(viewport={'width': 820, 'height': 900}, device_scale_factor=2)
    for c0 in range(0, len(items), CH):
        chunk = items[c0:c0 + CH]
        body = ''.join('<figure class="viz" data-id="%s" style="width:760px">%s</figure>' % (html.escape(it['id']), it['svg']) for it in chunk)
        doc = '<!doctype html><html><head><meta charset="utf-8"><style>%s%s%s html,body{background:transparent!important;padding:20px}</style></head><body>%s</body></html>' % (fonts, css, theme, body)
        fn = '/tmp/audit_page.html'
        open(fn, 'w').write(doc)
        pg.goto('file://' + fn)
        pg.evaluate('document.fonts.ready')
        pg.wait_for_timeout(300)
        rr = pg.evaluate(JS)
        for r in rr:
            keep = []
            for it in r['iss']:
                if it[0] != 'TUMPUK': keep.append(it); continue
                if pixel_overlap(pg, r['id'], it[2], it[3], it[4]): keep.append(it[:2])
            r['iss'] = keep
        allres += rr
        if '--shot' in os.environ.get('SHOT', '--shot'):
            for it in chunk:
                el = pg.locator('figure[data-id="%s"]' % it['id'].replace('"', '\\"'))
                safe = re.sub(r'[^A-Za-z0-9_.-]+', '_', it['id'])
                el.screenshot(path='%s/%s.png' % (OUT, safe))
    br.close()
json.dump(allres, open(OUT + '/hasil.json', 'w'), ensure_ascii=False, indent=1)
bad = [r for r in allres if r['iss']]
from collections import Counter
cnt = Counter(i[0] for r in allres for i in r['iss'])
print('SVG bermasalah: %d / %d' % (len(bad), len(allres)))
print(cnt.most_common())
