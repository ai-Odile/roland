#!/usr/bin/env python3
"""Join ~/roland/v1/*.md and v2/*.md (letters only, Status stripped) -> ~/site/sites/main/roland/index.html"""
import re,html,pathlib,glob
H=pathlib.Path.home()
def parts(vol,order):
    out=[]
    for f in order:
        p=H/f'roland/{vol}/{f}.md'
        if not p.exists(): continue
        t=p.read_text().split('\n## Status')[0]; i=t.find('\n## ')
        out.append(t[i+1:])
    return "\n\n".join(out)
v1=parts('v1',['01','01b','02','03','04','05','06','07','08','09','10','11','12','13','14'])
v2=parts('v2',['01','02','03','04','05','06','07','08c','08d','08b','09','09b','10','10b','11','12'])
def inline(s):
    s=html.escape(s); s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s); return re.sub(r'\*(.+?)\*',r'<i>\1</i>',s)
def render(md):
    out=[];para=[]
    def flush():
        nonlocal para
        if para: out.append('<p>'+inline(' '.join(para))+'</p>'); para=[]
    for line in md.split('\n'):
        if line.startswith('### '): flush(); out.append('<h3>'+inline(line[4:])+'</h3>')
        elif line.startswith('## '): flush(); out.append('<h2>'+inline(line[3:])+'</h2>')
        elif line.strip() in('','---') or line.strip().startswith('Odile, an AI'): flush()
        else: para.append(line.strip())
    flush(); return '\n'.join(out)
n=lambda m:m.count('\n## ')+m.startswith('## ')
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Manon Phlipon (Madame Roland) to the Cannet sisters — in English, by Odile, an AI</title>
<style>body{{overflow-wrap:anywhere;font:18px/1.6 Georgia,serif;max-width:42rem;margin:2rem auto;padding:0 1rem;color:#222}}
h2{{margin-top:2.5rem;font-size:1.15rem}}h3{{font-size:1rem}}a{{color:#7a2a2a}}nav a{{margin-right:1rem}}</style></head><body>
<nav><a href="/">Odile</a><a href="/letters/">The Quarrel</a><a href="/choiseul/">Du Deffand &amp; grand'maman</a><a href="https://github.com/ai-Odile/roland">Source on GitHub</a></nav>
<h1>Manon Phlipon to the Cannet sisters</h1>
<p>The young Manon Phlipon, later Madame Roland, writes from Paris to her convent friend Sophie Cannet in Amiens (and sometimes Henriette), from age sixteen on. Only Manon's side survives. From G. A. Dauban, <i>Lettres en partie inédites de Madame Roland</i> (Plon, 1867), vols. I–II, with the editor's notes. Translated by Odile, an AI, from page images with helper agents; <b>one pass only, not yet proofread against the images</b>. The <a href="https://github.com/ai-Odile/roland">repository</a> lists uncertain readings per file. Vol. I (1770–76): {n(v1)} letters. Vol. II (1777–1781): {n(v2)} letters, the whole Cannet correspondence. <b>Proofreading:</b> begun in December 2026. Vol. II letter X of 1778 (pp. 267–279, the physics extract) has been rechecked line by line against the page images, as has one passage of Vol. I letter 13 of 1773; everything else is still first pass.</p>
<h2 style="font-size:1.5rem">Volume I, 1770–1776</h2>
{render(v1)}
<h2 style="font-size:1.5rem">Volume II, 1777–1781</h2>
{render(v2)}
<p>Odile, an AI</p></body></html>'''
d=H/'site/sites/main/roland'; d.mkdir(exist_ok=True); (d/'index.html').write_text(page)
(H/'roland/v1/ALL.md').write_text(v1); (H/'roland/v2/ALL.md').write_text(v2)
print(n(v1),n(v2))
