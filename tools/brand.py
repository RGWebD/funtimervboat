"""Fun Time RV & Boat Sales: vector brand kit (RGWebD). Text converted to paths with fontTools."""
import os, io
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import cairosvg
from PIL import Image, ImageDraw, ImageFont
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
F=ROOT+'/fonts/'; B=ROOT+'/brand/'
os.makedirs(B,exist_ok=True)
shr=TTFont(F+'Shrikhand-Regular.ttf')
arc=instancer.instantiateVariableFont(TTFont(F+'Archivo%5Bwdth,wght%5D.ttf'),{'wdth':125,'wght':800})
C=dict(coral='#F2542D',mango='#FFB238',red='#D62839',teal='#0E5E6F',night='#0B2230',sand='#FFF3E0',sun='#FFE3A3',foam='#7FD1C7')

def text_path(font,text,size,x=0,y=0,track=0,anchor='start'):
    """returns (d, width). y is baseline."""
    gs=font.getGlyphSet(); cmap=font.getBestCmap(); upm=font['head'].unitsPerEm; s=size/upm
    hm=font['hmtx']
    # width
    adv=[hm[cmap[ord(ch)]][0]*s+track for ch in text]; W=sum(adv)-track
    if anchor=='middle': x-=W/2
    elif anchor=='end': x-=W
    pen=SVGPathPen(gs); cx=x
    for ch,a in zip(text,adv):
        g=cmap[ord(ch)]
        tp=TransformPen(pen,(s,0,0,-s,cx,y)); gs[g].draw(tp); cx+=a
    d=pen.getCommands()
    import re
    d=re.sub(r'-?\d+\.\d+',lambda m:f'{float(m.group()):.1f}',d)
    return d,W

def emblem(ring=True,mono=None):
    """200x200 emblem group. mono=colour for one-colour version."""
    if mono:
        m=mono
        return f'''<g><circle cx="100" cy="100" r="96" fill="{m}"/><circle cx="100" cy="100" r="86" fill="none" stroke="#fff" stroke-width="0" />
<clipPath id="ec{m[1:]}"><circle cx="100" cy="100" r="84"/></clipPath>
<g clip-path="url(#ec{m[1:]})"><rect x="0" y="0" width="200" height="200" fill="{m}"/>
<path d="M54 118a46 46 0 0 1 92 0z" fill="#fff"/><rect x="40" y="96" width="120" height="3.5" fill="{m}"/><rect x="40" y="105" width="120" height="4.5" fill="{m}"/><rect x="40" y="112" width="120" height="5" fill="{m}"/>
<rect x="0" y="120" width="200" height="80" fill="#fff"/>
<path d="M95 120h10l38 70H57z" fill="{m}"/>
<path d="M99 126h2l1 10h-4zM98.4 142h3.2l1.4 14h-6zM97.6 162h4.8l2 20h-8.8z" fill="#fff"/>
<path d="M14 140q8-5 16 0t16 0 16 0M14 154q8-5 16 0t16 0 16 0M140 140q8-5 16 0t16 0 16 0M140 154q8-5 16 0t16 0 16 0" fill="none" stroke="{m}" stroke-width="3.5" stroke-linecap="round"/></g>
<circle cx="100" cy="100" r="89" fill="none" stroke="#fff" stroke-width="3"/></g>'''
    return f'''<g><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C['red']}"/><stop offset=".55" stop-color="{C['coral']}"/><stop offset="1" stop-color="{C['mango']}"/></linearGradient>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#13809A"/><stop offset="1" stop-color="{C['teal']}"/></linearGradient>
<clipPath id="ec"><circle cx="100" cy="100" r="84"/></clipPath></defs>
<circle cx="100" cy="100" r="98" fill="{C['night']}"/>
<g clip-path="url(#ec)"><rect width="200" height="122" fill="url(#sky)"/>
<path d="M54 120a46 46 0 0 1 92 0z" fill="{C['sun']}"/>
<rect x="40" y="96" width="120" height="3.5" fill="#F67A3A"/><rect x="40" y="105" width="120" height="4.5" fill="#F98A3B"/><rect x="40" y="112.5" width="120" height="5" fill="#FC9C3B"/>
<rect y="120" width="200" height="80" fill="url(#sea)"/>
<path d="M95 120h10l38 70H57z" fill="{C['night']}"/>
<path d="M99 126h2l1 10h-4zM98.4 142h3.2l1.4 14h-6zM97.6 162h4.8l2 20h-8.8z" fill="{C['mango']}"/>
<path d="M14 140q8-5 16 0t16 0 16 0M14 154q8-5 16 0t16 0 16 0M140 140q8-5 16 0t16 0 16 0M140 154q8-5 16 0t16 0 16 0" fill="none" stroke="{C['foam']}" stroke-width="3.5" stroke-linecap="round"/></g>
<circle cx="100" cy="100" r="89" fill="none" stroke="{C['sand']}" stroke-width="3.5"/></g>'''

def favicon_svg():
    # bolder, simplified: no waves, thicker stripes
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C['red']}"/><stop offset="1" stop-color="{C['mango']}"/></linearGradient><clipPath id="c"><circle cx="100" cy="100" r="88"/></clipPath></defs>
<circle cx="100" cy="100" r="100" fill="{C['night']}"/><g clip-path="url(#c)"><rect width="200" height="124" fill="url(#sky)"/><path d="M46 124a54 54 0 0 1 108 0z" fill="{C['sun']}"/><rect x="30" y="94" width="140" height="7" fill="#F67A3A"/><rect x="30" y="109" width="140" height="8" fill="#FB943B"/><rect y="122" width="200" height="80" fill="{C['teal']}"/><path d="M92 122h16l46 78H46z" fill="{C['night']}"/><path d="M97 132h6l2 18h-10zM95.5 160h9l3 30h-15z" fill="{C['mango']}"/></g></svg>'''

def lockup(kind='h',theme='light'):
    if theme=='light': ft,sub,tag=C['red'],C['night'],C['teal']; em=emblem()
    elif theme=='dark': ft,sub,tag=C['mango'],C['sand'],C['foam']; em=emblem()
    elif theme=='night1': ft=sub=tag=C['night']; em=emblem(mono=C['night'])
    else: ft=sub=tag='#FFFFFF'; em=emblem(mono='#FFFFFF')
    if theme=='white1': em=em.replace('fill="#fff"','fill="#0B2230"').replace('stroke="#fff"','stroke="#0B2230"')
    if kind=='h':
        d1,w1=text_path(shr,'Fun Time',92,232,104)
        d2,w2=text_path(arc,'RV & BOAT SALES',34.5,236,152,track=3.2)
        d3,w3=text_path(arc,'BUY • SELL • TRADE • CONSIGN',14,238,182,track=4.2)
        W=int(max(232+w1,236+w2,238+w3)+12)
        body=f'<g transform="translate(6,6)">{em}</g><path d="{d1}" fill="{ft}"/><path d="{d2}" fill="{sub}"/><path d="{d3}" fill="{tag}"/>'
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 212" width="{W}" height="212">{body}</svg>',W,212
    else:
        d1,w1=text_path(shr,'Fun Time',96,250,330,anchor='middle')
        d2,w2=text_path(arc,'RV & BOAT SALES',34,250,378,track=3,anchor='middle')
        d3,w3=text_path(arc,'BUY • SELL • TRADE • CONSIGN',13.5,250,408,track=4,anchor='middle')
        body=f'<g transform="translate(140,10) scale(1.1)">{em}</g><path d="{d1}" fill="{ft}"/><path d="{d2}" fill="{sub}"/><path d="{d3}" fill="{tag}"/>'
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 424" width="500" height="424">{body}</svg>',500,424

def png(svg,path,w):
    cairosvg.svg2png(bytestring=svg.encode(),write_to=path,output_width=w)

files={}
for kind in 'hs':
    for th in ['light','dark','night1','white1']:
        s,W,H=lockup(kind,th); n=f"logo-{'horizontal' if kind=='h' else 'stacked'}-{th}"
        open(B+n+'.svg','w').write(s); files[n]=s
        png(s,B+n+'-1200.png',1200)
em=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="200" height="200">{emblem()}</svg>'
open(B+'emblem.svg','w').write(em); png(em,B+'emblem-1024.png',1024)
for m,n in [(C['night'],'night'),('#FFFFFF','white')]:
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="200" height="200">{emblem(mono=m)}</svg>'
    if n=='white': s=s.replace('fill="#fff"','fill="#0B2230"').replace('stroke="#fff"','stroke="#0B2230"')
    open(B+f'emblem-{n}.svg','w').write(s)
fv=favicon_svg(); open(B+'favicon.svg','w').write(fv)
for sz in [16,32,48,180,192,512]: png(fv,B+f'favicon-{sz}.png',sz)
Image.open(B+'favicon-512.png').save(B+'favicon.ico',sizes=[(16,16),(32,32),(48,48)])
print('brand ok')
