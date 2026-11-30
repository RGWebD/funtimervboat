#!/usr/bin/env python3
"""Fun Time RV & Boat Sales: demo site generator (RGWebD). Writes the static site to ./docs"""
import os, shutil, json, html, datetime
ROOT=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(ROOT,'docs')
BASE=os.environ.get('BASE','https://rgwebd.github.io/funtimervboat/')
REPO_PATH='/'+BASE.rstrip('/').split('/')[-1]+'/'
E=lambda s: html.escape(str(s),quote=True)
YEAR=datetime.date.today().year
NAME='Fun Time RV & Boat Sales'
PHONE='(904) 214-4035'; TEL='tel:+19042144035'; SMS='+19042144035'
EMAIL='floridamarineandrv@gmail.com'  # from a third-party business listing (exa.ai place page): flagged
STREET='621 Park Ave'; CITY='Orange Park'; REGION='FL'; ZIP='32073'
ADDR=f'{STREET}, {CITY}, {REGION} {ZIP}'
LAT,LNG=30.1829311,-81.7010968
MAPS='https://www.google.com/maps/place/Fun+time+RV+%26+boat+sales/@30.182799,-81.7006958,15.52z/data=!4m6!3m5!1s0x88e5c7740526515d:0x1071c0e6829ca1fc!8m2!3d30.1829311!4d-81.7010968!16s%2Fg%2F11sg6lsnsk'
DIR='https://www.google.com/maps/dir/?api=1&destination=Fun+time+RV+%26+boat+sales%2C+621+Park+Ave%2C+Orange+Park%2C+FL+32073'
EMBED='https://www.google.com/maps?q=621+Park+Ave,+Orange+Park,+FL+32073&z=16&output=embed'  # address only, so Google's place card doesn't show the star rating
FB='https://www.facebook.com/766035669907835'
OLD='https://web.archive.org/web/20251007114616/https://www.funtimervandboatsales.com/'
OLDINV='https://web.archive.org/web/20251112170628/https://www.funtimervandboatsales.com/new-inventory'
OLDFIN='https://web.archive.org/web/20251112162310/https://www.funtimervandboatsales.com/financing'
SUNBIZ='https://www.sunbizdaily.com/fictitious-names/G21000037526/fun-time-rv-boat-sales/'
DESC='Family-owned used RV, travel trailer and boat dealer at 621 Park Ave, Orange Park, FL. Buy, sell, trade, and free-of-charge consignment. Open Mon–Sat 9:30 AM–5 PM. Call (904) 214-4035.'

# ---------- icons ----------
I=dict(
phone='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
pin='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.6"/></svg>',
msg='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
mail='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
arrow='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
info='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 11v6M12 7.5v.5"/></svg>',
classa='<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round" aria-hidden="true"><path d="M4 34V14a4 4 0 0 1 4-4h30l6 10v14z"/><path d="M38 10v10h6M10 16h8v6h-8zM22 16h8v6h-8z"/><circle cx="13" cy="35" r="4" fill="currentColor"/><circle cx="35" cy="35" r="4" fill="currentColor"/></svg>',
classc='<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round" aria-hidden="true"><path d="M4 34V16a3 3 0 0 1 3-3h24v-3h8v8l6 6v10z"/><path d="M31 13h8M8 18h7v6H8zM19 18h7v6h-7zM34 20h6"/><circle cx="12" cy="35" r="4" fill="currentColor"/><circle cx="36" cy="35" r="4" fill="currentColor"/></svg>',
trailer='<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M6 32V14a4 4 0 0 1 4-4h22a8 8 0 0 1 8 8v14z"/><path d="M40 30h6M11 16h8v6h-8zM24 16h6v14"/><circle cx="20" cy="34" r="4" fill="currentColor"/></svg>',
boat='<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M4 28h40l-5 9H10z"/><path d="M14 28V19h14l6 9M18 19v-6h6"/><path d="M4 42c4 0 4-2 8-2s4 2 8 2 4-2 8-2 4 2 8 2 4-2 8-2"/></svg>',
tag='<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true"><path d="M24 4h16a4 4 0 0 1 4 4v16L22 46 2 26z"/><circle cx="34" cy="14" r="3.5"/></svg>',
key='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="7.5" cy="15.5" r="4.5"/><path d="M11 12l9-9M17 6l3 3M14 9l2 2"/></svg>',
wrench='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14.7 6.3a4 4 0 0 0 5 5L21 13l-8 8-3-3 1.3-1.3-6.6-6.6a4 4 0 0 1-5-5L3 1l3 3 2-2-3-3"/></svg>',
q='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3M12 17h0"/></svg>',
swap='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M17 3l4 4-4 4M21 7H9M7 21l-4-4 4-4M3 17h12"/></svg>',
)
RCAR='<svg class="rcar" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="30" fill="#0B2230" stroke="#FFB238" stroke-width="3"/><g transform="translate(10 18)"><path d="M2 22V6a4 4 0 0 1 4-4h26l8 10v10z" fill="#FFF3E0"/><path d="M2 14h38" stroke="#F2542D" stroke-width="3"/><path d="M8 6h8v5H8zM20 6h7v5h-7z" fill="#0E5E6F"/><circle cx="11" cy="23" r="4" fill="#0B2230" stroke="#FFF3E0" stroke-width="2"/><circle cx="31" cy="23" r="4" fill="#0B2230" stroke="#FFF3E0" stroke-width="2"/></g></svg>'
SUNBURST='''<svg class="sunburst" viewBox="0 0 400 200" aria-hidden="true"><defs><linearGradient id="sbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE3A3"/><stop offset="1" stop-color="#F2542D"/></linearGradient><clipPath id="sbc"><rect width="400" height="200"/></clipPath></defs><g clip-path="url(#sbc)"><mask id="sbm"><rect width="400" height="200" fill="#fff"/><g fill="#000"><rect y="112" width="400" height="5"/><rect y="132" width="400" height="7"/><rect y="152" width="400" height="9"/><rect y="172" width="400" height="11"/><rect y="190" width="400" height="13"/></g></mask><g class="rise"><path d="M20 200a180 180 0 0 1 360 0z" fill="url(#sbg)" mask="url(#sbm)" opacity=".55"/></g></g></svg>'''

# ---------- content (only sourced facts) ----------
REVIEWS=[
 dict(n="Rig'm -n- Rip'm Fishing",a='2 years ago',full=True,
  t="Bought a 2018 RV from this family owned business. From the tech, salesman, finance, and the owner… it was a really good experience!! The owner noticed a safety situation that could have occurred when I hooked it up to my F150. He stopped the move and found a driver to haul it to Georgia. They answered all my questions the day of the purchase and have continued to answer weeks after. I knew I was purchasing a used RV so I knew there could possibly be things that need to be addressed. Everyone was very helpful and continue to be. I would / will go back to see them again when it's time to upgrade. Thank you again to the team at RV Funtime!!",
  ex="The owner noticed a safety situation that could have occurred when I hooked it up to my F150. He stopped the move and found a driver to haul it to Georgia."),
 dict(n='Susan Kizer',a='8 months ago',full=True,
  t="We found a RV at this dealership online. Gino and Chris were wonderful to work with. The RV was exactly as described and what we wanted. Thank you both for your time and help. I appreciate you!",
  ex="The RV was exactly as described and what we wanted. Thank you both for your time and help."),
 dict(n='Scott Donnay',a='2 years ago',full=False,
  t="Pretty seamless process and good teamwork. Chris was honest and if he didn't know an answer to one of my questions, he offered to look it up. He did not make up a lie to sound good or dismiss my questions. He worked hard to get me the deal …",
  ex="Pretty seamless process and good teamwork. Chris was honest and if he didn't know an answer to one of my questions, he offered to look it up."),
]
UNITS=[ # archived from their own Wix site's inventory page (likely sold)
 dict(img='unit-class-a',k='Class A motorhome',n='2019 Entegra Coach Emblem 36U',tag='2 Slides, Low Miles!',
  t='38’2” class A motorhome with 1.5 bathrooms and 2 slides. 12,537 original miles on the Ford Triton 6.8L V10.'),
 dict(img='unit-class-c',k='Class C motorhome',n='2015 Thor Motor Coach Four Winds',tag='King Bed, Great Layout!!',
  t='29’7” class C with one massive slide. This unit sleeps up to 6 people, and has a private king bed bedroom!'),
 dict(img='unit-bunkhouse',k='Bunkhouse travel trailer',n='2016 K-Z Sportsmen',tag='Bunkhouse, Super Clean!!',
  t='26’9” travel trailer with one slide and a dry weight of only 4,480lbs. … Sleeps up to 8!'),
 dict(img='unit-travel-trailer',k='Travel trailer',n='2015 Forest River Wildwood',tag='Great for Families!',
  t='29’1” travel trailer with a dry weight of only 4,314lbs. This unit can sleep up to 9.'),
]
FAQ=[
 ('What does Fun Time RV & Boat Sales sell?','Used motorhomes, travel trailers and boats. Their sign sums it up: buy, sell, trade and consignment. The lot changes as units sell, so call (904) 214-4035 to ask what is there this week.'),
 ('Where are you located?',f'{ADDR}, on Park Ave in Orange Park, in the Jacksonville area. Look for the red “FUN TIME” sign with 214-4035 down the post.'),
 ('What are your hours?','Monday to Saturday, 9:30 AM to 5 PM. Closed Sunday. Holiday hours may vary, so call ahead.'),
 ('Do you take consignments, and what does it cost?','Yes. Their own website said they do free-of-charge consignments for people selling an RV or boat. Call or text the details of yours to ask how to get started.'),
 ('Can I trade in my RV or boat?','“Trade” is on their roadside sign alongside buy, sell and consignment. Call to talk through your trade.'),
 ('Do you offer financing?','Their original website invited buyers to ask about financing plans. Call to ask what options are available right now.'),
 ('Do you do repairs?','Repair services are listed on their Google Business Profile. Call to ask what they can take care of on your RV.'),
 ('Do you rent RVs?','Fun Time is a sales lot: buying, selling, trading and consignment. Call if you have a question about a specific need.'),
 ('What payment methods are accepted?','Credit cards and debit cards are listed on their Google Business Profile.'),
 ('Is the lot accessible?','Their Google listing shows a wheelchair-accessible entrance and parking lot.'),
]
NAV=[('index.html','Home'),('buy.html','Buy'),('consign.html','Sell & Consign'),('visit.html','About & Visit'),('reviews.html','Reviews'),('faq.html','FAQ')]
HOURS=[('Monday',1,'9:30 AM – 5 PM'),('Tuesday',2,'9:30 AM – 5 PM'),('Wednesday',3,'9:30 AM – 5 PM'),('Thursday',4,'9:30 AM – 5 PM'),('Friday',5,'9:30 AM – 5 PM'),('Saturday',6,'9:30 AM – 5 PM'),('Sunday',0,'Closed')]

def img(name,alt,cls='',lazy=True,sizes=None,w=None,h=None):
    from PIL import Image
    im=Image.open(os.path.join(ROOT,'img',name+'.webp'));W,H=im.size
    return f'<img src="img/{name}.webp" alt="{E(alt)}" width="{W}" height="{H}"{" loading=\"lazy\" decoding=\"async\"" if lazy else " fetchpriority=\"high\""}{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>'

def status_html(): return '<div class="status" role="status"><span class="dot"></span><span class="st">Mon–Sat 9:30 AM – 5 PM</span></div>'

def header(cur):
    links=''.join(f'<a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}</a>' for h,t in NAV)
    mlinks=''.join(f'<a class="ml" href="{h}">{t}</a>' for h,t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a><div class="prog" aria-hidden="true"></div>
<header class="hdr"><div class="wrap in"><a class="logo" href="index.html" aria-label="{E(NAME)} home"><img src="brand/logo-horizontal-dark.svg" alt="{E(NAME)}" width="300" height="78"></a>
<nav class="nav" aria-label="Main">{links}</nav><div class="ctas"><a class="btn ghost" href="{DIR}" target="_blank" rel="noopener">{I['pin']}Directions</a><a class="btn call mag" href="{TEL}">{I['phone']}{PHONE}</a></div>
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="mmenu"><i></i><i></i><i></i></button></div></header>
<div class="mmenu" id="mmenu">{mlinks}<div class="ctas"><a class="btn call" href="{TEL}">{I['phone']}Call {PHONE}</a><a class="btn ghost" style="color:#fff" href="{DIR}" target="_blank" rel="noopener">{I['pin']}Get directions</a></div></div>'''

def footer():
    hrs=''.join(f'<span>{d[:3]}</span><span>{t}</span>' for d,_,t in HOURS)
    links=''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)
    return f'''<footer class="ftr"><div class="wrap"><div class="g">
<div><img class="fl" src="brand/logo-horizontal-dark.svg" alt="{E(NAME)}" width="270" height="70" loading="lazy"><p style="margin-top:18px;max-width:34ch">Family-owned used RV, travel trailer and boat sales on Park Ave in Orange Park, Florida. Buy · Sell · Trade · Consignment.</p></div>
<div><h4>Pages</h4><ul>{links}</ul></div>
<div><h4>Visit</h4><address style="font-style:normal"><a href="{MAPS}" target="_blank" rel="noopener">{STREET}<br>{CITY}, {REGION} {ZIP}</a><br><br><a href="{TEL}" style="font-weight:700">{PHONE}</a></address></div>
<div><h4>Hours</h4><div class="hr">{hrs}</div></div></div>
<div class="bt"><span>© {YEAR} {E(NAME)}. Photos from the business’s Google profile and original website.</span><span>Demo website design by <a href="https://github.com/RGWebD" target="_blank" rel="noopener">RGWebD</a></span></div></div></footer>
<nav class="mbar" aria-label="Quick actions"><a class="c" href="{TEL}">{I['phone']}Call</a><a href="{DIR}" target="_blank" rel="noopener">{I['pin']}Directions</a><a href="consign.html#form">{I['tag'].replace('stroke-width="2.6"','stroke-width="4"')}Consign</a></nav>
<div class="demo" role="note"><span>Design preview by <a href="https://github.com/RGWebD" target="_blank" rel="noopener">RGWebD</a></span><button aria-label="Dismiss design preview note">×</button></div>
<div class="tlb" role="dialog" aria-modal="true" aria-label="Photo viewer" aria-hidden="true"><figure><img alt=""><figcaption></figcaption></figure><button class="x" aria-label="Close">×</button><button class="pv" aria-label="Previous photo">‹</button><button class="nx" aria-label="Next photo">›</button></div>
<div class="grain" aria-hidden="true"></div>'''

def business_ld():
    return {"@context":"https://schema.org","@type":"AutoDealer","@id":BASE+"#business","name":NAME,
     "description":"Family-owned dealer of used motorhomes, travel trailers and boats in Orange Park, Florida, offering buy, sell, trade and free-of-charge consignment.",
     "url":BASE,"telephone":"+1-904-214-4035","image":[BASE+"img/lot-sign-jayco.webp",BASE+"img/roadside-sign.webp"],"logo":BASE+"brand/emblem-1024.png",
     "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
     "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"hasMap":MAPS,
     "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],"opens":"09:30","closes":"17:00"}],
     "paymentAccepted":"Credit card, Debit card","sameAs":[MAPS,FB],
     "knowsAbout":["Used motorhomes","Travel trailers","Used boats","RV consignment","Boat consignment","RV trade-ins"],
     "amenityFeature":[{"@type":"LocationFeatureSpecification","name":"Wheelchair-accessible entrance","value":True},{"@type":"LocationFeatureSpecification","name":"Wheelchair-accessible parking lot","value":True}],
     "areaServed":{"@type":"City","name":"Orange Park, FL"}}

def page(fn,title,desc,body,cur,extra_ld=(),crumb=None,ogimg='og.jpg',home=False):
    url=BASE+('' if fn=='index.html' else fn)
    lds=[business_ld()] if home or fn in('visit.html',) else [{"@context":"https://schema.org","@type":"AutoDealer","@id":BASE+"#business","name":NAME,"url":BASE,"telephone":"+1-904-214-4035","address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"}}]
    if crumb: lds.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":crumb,"item":url}]})
    lds+=list(extra_ld)
    ld=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in lds)
    intro='' if not home else f'''<div class="intro" aria-hidden="true"><svg viewBox="0 0 300 220"><defs><linearGradient id="ig" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE3A3"/><stop offset="1" stop-color="#F2542D"/></linearGradient><clipPath id="ic"><rect width="300" height="130"/></clipPath></defs><g clip-path="url(#ic)"><g class="s1"><path d="M70 130a80 80 0 0 1 160 0z" fill="url(#ig)"/><g fill="#0B2230"><rect x="60" y="96" width="180" height="4"/><rect x="60" y="108" width="180" height="6"/><rect x="60" y="120" width="180" height="8"/></g></g></g><path d="M20 131h260" stroke="#7FD1C7" stroke-width="2"/><path class="rd" d="M150 134 L150 200" stroke="#FFB238" stroke-width="4" stroke-dasharray="10 10"/><text class="wm" x="150" y="190" text-anchor="middle" font-family="Shrikhand,cursive" font-size="40" fill="#FFB238">Fun Time</text></svg></div>'''
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{url}">
<meta name="theme-color" content="#0B2230"><meta name="robots" content="index,follow">
<meta property="og:type" content="website"><meta property="og:site_name" content="{E(NAME)}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}{ogimg}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}{ogimg}">
<link rel="icon" href="brand/favicon.svg" type="image/svg+xml"><link rel="icon" href="brand/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="brand/favicon-180.png"><link rel="manifest" href="site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,500..900&family=Inter:wght@400;500;600;700&family=Shrikhand&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css?v={VER}">{ld}</head><body>{intro}{header(cur)}<main id="main">{body}</main>{footer()}<script src="site.js?v={VER}" defer></script></body></html>'''

def phero(crumb,eyebrow,h1,scr,lead,imgname,alt,ctas=True,extra=''):
    c=f'<div class="ctas"><a class="btn call mag" href="{TEL}">{I["phone"]}Call {PHONE}</a><a class="btn ghost" href="{DIR}" target="_blank" rel="noopener">{I["pin"]}Get directions</a></div>' if ctas else ''
    return f'''<section class="phero"><div class="stripes" aria-hidden="true"></div><div class="wrap grid"><div>
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{crumb}</span></nav>
<span class="eyebrow">{eyebrow}</span><h1 class="split" style="margin-top:16px">{h1} <span class="scr">{scr}</span></h1><p class="lead">{lead}</p>{c}{extra}</div>
<div class="fr rv">{img(imgname,alt,lazy=False)}</div></div></section>'''

def ctaband(h='Your next', scr='Fun Time', p='Stop by the lot on Park Ave, Monday to Saturday, or call ahead to ask what’s there this week.'):
    return f'''<section class="ctaband"><canvas aria-hidden="true"></canvas><div class="sunc" aria-hidden="true"></div><div class="wrap in rv"><h2>{h} <span class="scr">{scr}</span></h2><p>{p}</p>
<div class="ctas"><a class="btn call xl mag" href="{TEL}">{I['phone']}Call {PHONE}</a><a class="btn ghost xl" href="{DIR}" target="_blank" rel="noopener">{I['pin']}Get directions</a></div></div></section>'''

def odo(val,label,src=''):
    cols=''
    for ch in val:
        if ch.isdigit():
            cols+=f'<span class="col" data-v="{ch}" aria-hidden="true"><span>{"<br>".join(str(i) for i in range(10))}</span></span>'
        else: cols+=f'<span class="sep" aria-hidden="true">{E(ch)}</span>'
    return f'<div class="odo rv"><span class="digits">{cols}</span><span class="sr">{E(val)}</span><span class="lab">{label}</span>{f"<span class=src>{src}</span>" if src else ""}</div>'

def rev_ld(r):
    return {"@context":"https://schema.org","@type":"Review","itemReviewed":{"@id":BASE+"#business","@type":"AutoDealer","name":NAME},"author":{"@type":"Person","name":r['n']},"reviewRating":{"@type":"Rating","ratingValue":5,"bestRating":5},"reviewBody":r['t'],"publisher":{"@type":"Organization","name":"Google"}}

# ---------- pages ----------
def home():
    rig=[('a','Class A','Bus-style motorhomes','classa','unit-class-a','A 2019 Entegra Coach Emblem 36U class A motorhome parked on the brick-paved lot',
          'Class A motorhomes','The big, bus-style rigs: a full house on one chassis, with the driver’s seat up front and slides that open the living space out at camp.',
          'Pictured: a 2019 Entegra Coach Emblem 36U they listed before'),
         ('c','Class C','Cab-over motorhomes','classc','unit-class-c','A 2015 Thor Four Winds class C motorhome with the cab-over bunk, on the lot',
          'Class C motorhomes','Built on a van-style cab with the bunk over the cab: easier to drive than a big class A, with room for the family.',
          'Pictured: a 2015 Thor Motor Coach Four Winds they listed before'),
         ('t','Travel trailers','Tow-behind campers','trailer','unit-travel-trailer','A 2015 Forest River Wildwood travel trailer on a gravel pad under palm trees',
          'Travel trailers & campers','Hitch up and go. Travel trailers and bunkhouse campers are on the lot, and fifth wheels have been pictured there too.',
          'Pictured: a 2015 Forest River Wildwood they listed before'),
         ('b','Boats','On the water','boat','sign-art','Fun Time RV & Boat Sales sign artwork showing a center-console boat and a motorhome, with Buy, Sell, Trade and Consignment',
          'Boats','“RV & Boat Sales” is right on the sign. Their own site listed boats alongside the motorhomes and travel trailers, so call to ask what boats are in right now.',
          'Pictured: the boat-and-RV artwork from their roadside sign'),
         ('s','Selling yours?','Free consignment','tag','expedition-sign','A Fleetwood Expedition motorhome parked beside the Fun Time RV & Boat Sales roadside sign',
          'Got a rig to sell?','Their website said they do free-of-charge consignments. Send the details of your RV or boat and ask how to get started.','On the lot beside the Park Ave sign')]
    tabs=''.join(f'''<button class="rigtab" role="tab" id="rt-{k}" aria-controls="rp-{k}" aria-selected="{'true' if i==0 else 'false'}" tabindex="{0 if i==0 else -1}"><span class="sg">{I[ic]}</span><span><b>{t}</b><small>{s}</small></span></button>''' for i,(k,t,s,ic,*_) in enumerate(rig))
    panels=''
    for i,(k,t,s,ic,im,alt,h,p,cap) in enumerate(rig):
        cta=f'<div class="ctas"><a class="btn call" href="consign.html">{I["tag"]}Consign with Fun Time</a></div>' if k=='s' else f'<div class="ctas"><a class="btn call" href="{TEL}">{I["phone"]}Ask what’s on the lot</a><a class="btn ghost" href="buy.html">See past listings{I["arrow"]}</a></div>'
        chip='<span class="chip">From their original website</span>' if k in 'actb' else ''
        panels+=f'''<div class="rigpanel{' on' if i==0 else ''}{' boat' if k=='b' else ''}" role="tabpanel" id="rp-{k}" aria-labelledby="rt-{k}" aria-hidden="{'false' if i==0 else 'true'}"><div class="img">{img(im,alt)}</div><div class="tx"><h3>{h}</h3><p>{p}</p><div class="cap">{chip}<span>{cap}. Inventory changes, so call for this week’s lot.</span></div>{cta}</div></div>'''
    steps=[('lot-row','Rows of travel trailers and fifth wheels parked along the brick-paved lot under palms','Buy','Walk the lot','Used motorhomes, travel trailers and boats on a brick-paved lot right on Park Ave. Come see them in person, or call ahead and ask about a specific rig.'),
           ('roadside-sign','The red Fun Time sign with 214-4035 on the post and a Fleetwood Bounder motorhome on Park Ave','Sell','Consign it for free','Ready to let yours go? Their site said consignments are free of charge. Tell them about your RV or boat to get started.'),
           ('office-621','The small sales office at 621 Park Ave framed by palm trees','Trade','Ask about a trade','“Buy · Sell · Trade” is painted right on the sign. Bring your questions about trading your current rig toward the next one.')]
    st=''.join(f'''<div class="rstep"><div class="rph rv">{img(a,b)}</div><div class="rv" data-d="1"><span class="num">0{i+1}</span><span class="eyebrow" style="display:flex">{c}</span><h3>{d}</h3><p>{e}</p></div></div>''' for i,(a,b,c,d,e) in enumerate(steps))
    revs=''.join(f'<div class="rev"><blockquote>{E(r["ex"])}</blockquote><div class="stars" aria-label="5 out of 5 stars">★★★★★</div><cite>{E(r["n"])} · Google review</cite></div>' for r in REVIEWS)
    dots=''.join(f'<button aria-label="Show review {i+1}"></button>' for i in range(len(REVIEWS)))
    cards=[('buy.html','classa','Buy','What rolls through the lot, past listings, and what to bring when you visit.'),
           ('consign.html','tag','Sell & Consign','Free-of-charge consignment for your RV or boat, plus a quick text-ready form.'),
           ('visit.html','trailer','About & Visit','The family-owned lot on Park Ave: hours, map, payments and what to look for.'),
           ('faq.html','boat','FAQ','Hours, trades, financing, repairs and other questions people ask.')]
    cd=''.join(f'<a class="card tilt rv" data-d="{i}" href="{h}"><span class="ic">{I[ic]}</span><h3>{t}</h3><p>{p}</p><span class="go">Open {I["arrow"]}</span></a>' for i,(h,ic,t,p) in enumerate(cards))
    mq=''.join(f'<span>{x}</span>' for x in ['BUY','SELL','TRADE','CONSIGNMENT','MOTORHOMES','TRAVEL TRAILERS','BOATS','ORANGE PARK, FL']*2)
    body=f'''<section class="hero"><div class="ph"><picture><source media="(max-width:640px)" srcset="img/lot-sign-jayco-m.webp">{img('lot-sign-jayco','The Fun Time RV & Boat Sales roadside sign with a Jayco Eagle fifth wheel and campers on the lot under live oaks',lazy=False)}</picture></div><div class="ov"></div>{SUNBURST}
<div class="in"><div class="hcopy"><span class="eyebrow">Used RVs, campers &amp; boats · Orange Park, FL</span><h1 class="split" style="margin-top:18px">Find your next <span class="scr">Fun Time</span></h1>
<p class="lead">A family-owned lot on Park Ave selling used motorhomes, travel trailers and boats, with free-of-charge consignment when it’s time to sell yours.</p>
<div class="ctas"><a class="btn call xl mag" href="{TEL}">{I['phone']}Call {PHONE}</a><a class="btn ghost xl" href="{DIR}" target="_blank" rel="noopener">{I['pin']}Get directions</a></div>{status_html()}</div></div><span class="scrollcue" aria-hidden="true"></span></section>
<div class="marqwrap" aria-hidden="true"><div class="marq"><div class="tr">{mq}</div></div></div>
<section class="sec" id="rigs"><span class="giant" aria-hidden="true">pick your ride</span><div class="wrap"><div class="sec-h"><span class="eyebrow rv">Pick your kind of fun</span><h2 class="split">Motorhome, camper <span class="scr">or boat?</span></h2><p class="lead rv">Tap a type to see the kind of rig that rolls through the lot. Every photo comes from their own lot, sign and listings.</p></div>
<div class="rigs"><div class="rigtabs" role="tablist" aria-label="RV and boat types" aria-orientation="vertical">{tabs}</div><div class="rigstage">{panels}</div></div></div></section>
<section class="sec dark"><div class="wrap"><div class="sec-h"><span class="eyebrow rv">Three ways to roll</span><h2 class="split">Buy. Sell. <span class="scr">Trade.</span></h2></div>
<div class="roadtl"><div class="road" aria-hidden="true"><div class="fill"></div></div>{RCAR}{st}</div></div></section>
<section class="sec" style="background:var(--night2)"><div class="wrap"><div class="odos">{odo('6','Days a week<br>Mon–Sat')}{odo('$0','To consign','Per their original website')}{odo('9:30','Doors open (AM)')}{odo('621','Park Ave, Orange Park')}</div></div></section>
<section class="sec dark"><div class="wrap"><div class="sec-h" style="text-align:center;margin-inline:auto;justify-items:center"><span class="eyebrow rv">In their words</span><h2 class="split">Happy <span class="scr">campers</span></h2></div>
<div class="revs rv" aria-roledescription="carousel" aria-label="Customer reviews"><div class="vp"><div class="revtrack">{revs}</div></div><div class="revdots">{dots}</div></div>
<p style="text-align:center;margin-top:26px"><a class="btn ghost" href="reviews.html">Read the full reviews {I['arrow']}</a></p></div></section>
<section class="sec"><div class="wrap"><div class="sec-h"><span class="eyebrow rv">Keep exploring</span><h2 class="split">Everything else, <span class="scr">one tap away</span></h2></div><div class="cards">{cd}</div></div></section>
{ctaband()}'''
    ld=[rev_ld(r) for r in REVIEWS]
    return page('index.html',f'{NAME} | Used RVs, Campers & Boats in Orange Park, FL',DESC,body,'index.html',ld,home=True)

def buy():
    types=[('classa','Motorhomes','Class A and class C motorhomes, from bus-style coaches to cab-over family rigs.'),
           ('trailer','Travel trailers & campers','Tow-behind travel trailers and bunkhouses. Fifth wheels are pictured on the lot too.'),
           ('boat','Boats','Boats are on the sign and were part of their listings. Call to ask what’s in.')]
    ty=''.join(f'<div class="type rv" data-d="{i}"><span class="ic">{I[a]}</span><h3>{b}</h3><p>{c}</p></div>' for i,(a,b,c) in enumerate(types))
    un=''.join(f'''<article class="unit rv" data-d="{i%2}"><button class="zoom" data-full="img/{u['img']}.webp" data-alt="{E(u['n'])}" data-cap="{E(u['n'])}: previously listed on their original website">{img(u['img'],u['n']+' parked on the Fun Time lot')}<span class="sold">Past listing</span></button>
<div class="tx"><span class="chip">{u['k']}</span><h3 style="margin-top:12px">{u['n']}</h3><p class="tag">“{u['tag']}”</p><p>“{E(u['t'])}”</p></div></article>''' for i,u in enumerate(UNITS))
    gal=[('lot-sign-jayco','The Fun Time sign and a Jayco Eagle fifth wheel under live oaks'),('office-lot','A fifth wheel parked beside the sales office on the brick lot'),('roadside-sign','Fleetwood Bounder motorhome beside the roadside sign on Park Ave'),('expedition-sign','Fleetwood Expedition motorhome next to the Fun Time sign')]
    gi=''.join(f'<button class="gi" data-full="img/{a}.webp" data-alt="{E(b)}">{img(a,b)}<span>{E(b)}</span></button>' for a,b in gal)
    body=f'''{phero('Buy','Shop the lot','Used RVs, campers','& boats','Motorhomes, travel trailers and boats on a brick-paved lot on Park Ave in Orange Park. The lot changes as units sell, so call ahead to ask about something specific.','lot-row','Rows of travel trailers and fifth wheels on the brick-paved lot')}
<section class="sec"><div class="wrap"><div class="sec-h"><span class="eyebrow rv">What rolls through</span><h2 class="split">Three kinds <span class="scr">of fun</span></h2><p class="lead rv">Their own website described the business simply: a family-owned business that sells used motorhomes, travel trailers and boats.</p></div><div class="types">{ty}</div></div></section>
<section class="sec" style="background:var(--sand2)"><div class="wrap" data-lbscope><div class="sec-h"><span class="eyebrow rv">From their original website</span><h2 class="split">Past listings, <span class="scr">for a taste</span></h2><p class="lead rv">These four were listed on Fun Time’s old website. They are shown as examples of the kind of rigs that come through, <strong>not</strong> as current inventory. Descriptions are quoted from that page.</p></div>
<div class="units">{un}</div><div class="note rv">{I['info']}<span>Inventory changes all the time. Call <a href="{TEL}" style="font-weight:700">{PHONE}</a> to ask what’s on the lot this week. <a href="{OLDINV}" target="_blank" rel="noopener">View the archived listing page</a>.</span></div></div></section>
<section class="sec"><div class="wrap two"><div class="rv"><span class="eyebrow">Before you visit</span><h2 class="split" style="margin:14px 0 22px">Come <span class="scr">ready to roll</span></h2>
<ul class="checks"><li>Call ahead to check that the unit you saw is still on the lot.</li><li>Towing? Bring your tow vehicle’s towing capacity and hitch details, so the trailer matches what you drive.</li><li>Bring your questions: reviewers mention staff who looked up answers they didn’t know.</li><li>Credit and debit cards are accepted, per their Google listing.</li></ul></div>
<div class="rv" data-d="1"><div class="fact" style="padding:30px"><span class="eyebrow">Financing</span><h3 style="margin:12px 0 10px">Ask about financing</h3><p style="color:var(--mut)">Their original website invited buyers to ask about financing plans. Call to find out what options are available today.</p><p style="margin-top:12px"><span class="chip">From their original website</span></p><div class="ctas" style="margin-top:18px"><a class="btn call" href="{TEL}">{I['phone']}Call {PHONE}</a></div></div></div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap" style="display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap;margin-bottom:24px"><div><span class="eyebrow">Around the lot</span><h2 class="split" style="margin-top:12px">On <span class="scr">Park Ave</span></h2></div><div class="galnav"><button class="p" aria-label="Scroll photos left">‹</button><button class="n" aria-label="Scroll photos right">›</button></div></div><div data-lbscope><div class="gal">{gi}</div></div></section>
{ctaband('Spotted','your rig?','Call to ask about it, or stop by Monday to Saturday, 9:30 to 5.')}'''
    return page('buy.html',f'Buy a Used RV, Camper or Boat | {NAME}, Orange Park FL','Used motorhomes, travel trailers and boats on Park Ave in Orange Park, FL. See past listings, what to bring and how to ask about financing. Call (904) 214-4035.',body,'buy.html',crumb='Buy')

def consign():
    steps=[('Tell them about your rig','Call or text the year, make, model, length and condition of your RV or boat. The form below writes the message for you.'),
           ('Ask how it works','Their website said consignments are free of charge. Ask what they need from you and how the listing works.'),
           ('Visit the lot','Stop by 621 Park Ave, Monday to Saturday, 9:30 to 5, to talk it through in person.')]
    sl=''.join(f'<li><span class="n">{i+1}</span><h3>{a}</h3><p>{b}</p></li>' for i,(a,b) in enumerate(steps))
    body=f'''{phero('Sell & Consign','Sell your RV or boat','Consign it','for free','Let Fun Time do the selling. Their own website said they do free-of-charge consignments for RVs and boats, and “Buy · Sell · Trade” is right on the sign.','expedition-sign','A Fleetwood Expedition motorhome parked beside the Fun Time roadside sign',ctas=False,extra=f'<div class="ctas"><a class="btn call mag" href="#form">{I["tag"]}Start a consignment message</a><a class="btn ghost" href="{TEL}">{I["phone"]}Call {PHONE}</a></div>')}
<section class="sec"><div class="wrap two"><div class="rv" style="text-align:center"><div class="zero" aria-hidden="true">$0</div><p class="disp" style="font-size:26px;margin-top:8px">consignment fee</p><p style="color:var(--mut);margin-top:10px">“We also do free-of-charge consignments, contact us today and ask about how to get started!”</p><p style="margin-top:12px"><a class="chip" href="{OLD}" target="_blank" rel="noopener">From their original website ↗</a></p></div>
<div><span class="eyebrow rv">How to get started</span><h2 class="split" style="margin:14px 0 30px">Three easy <span class="scr">stops</span></h2><ol class="ctl">{sl}</ol></div></div></section>
<section class="sec dark" id="form"><span class="giant" aria-hidden="true">consign</span><div class="wrap two" style="align-items:start"><div><span class="eyebrow rv">Text-ready form</span><h2 class="split" style="margin:14px 0 18px">Tell them about <span class="scr">your rig</span></h2>
<p class="lead rv">Fill in what you know, then tap Text or Email. Your phone opens a message that’s already written. Nothing is sent until you hit send yourself.</p>
<div class="note rv">{I['info']}<span>Prefer to talk? Call <a href="{TEL}" style="color:var(--mango);font-weight:700">{PHONE}</a>, Monday to Saturday, 9:30 to 5.</span></div>
<div class="rv" style="margin-top:30px;border-radius:24px;overflow:hidden;box-shadow:var(--sh);aspect-ratio:10/9">{img('office-lot','A fifth wheel parked beside the sales office on the brick lot')}</div></div>
<form class="form rv" id="consignForm" data-phone="{SMS}" data-email="{EMAIL}" onsubmit="return false" style="color:var(--ink)">
<label>What are you selling?<select name="kind" required><option value="">Choose one</option><option>Class A motorhome</option><option>Class C motorhome</option><option>Travel trailer</option><option>Fifth wheel</option><option>Toy hauler</option><option>Boat</option><option>Other</option></select></label>
<label>Year, make &amp; model<input name="ymm" placeholder="e.g. 2018 Jayco Eagle" required></label>
<div class="row"><label>Length<input name="len" placeholder="e.g. 32 ft"></label><label>Your name<input name="name" autocomplete="name"></label></div>
<label>Best callback number<input name="phone" type="tel" autocomplete="tel"></label>
<label>Condition &amp; notes<textarea name="cond" rows="4" placeholder="Slides, mileage or hours, any issues, where it’s parked…"></textarea></label>
<div class="ctas"><button class="btn call" id="sendSms" type="button">{I['msg']}Text it to {PHONE}</button><button class="btn teal" id="sendMail" type="button">{I['mail']}Email it</button></div>
<small>Opens your own messages or email app with the details filled in. The email address is from a public business listing.</small></form></div></section>
{ctaband('Ready to','sell?','Call Fun Time and ask how free consignment works for your RV or boat.')}'''
    return page('consign.html',f'Consign or Sell Your RV or Boat | {NAME}, Orange Park FL','Free-of-charge consignment for RVs and boats at Fun Time RV & Boat Sales, 621 Park Ave, Orange Park, FL. Text or call (904) 214-4035 to get started.',body,'consign.html',crumb='Sell & Consign')

def visit():
    hrs=''.join(f'<tr data-d="{n}"><td>{d}</td><td>{t}</td></tr>' for d,n,t in HOURS)
    pins=[('34%','22%','22%','The sign','Red “FUN TIME” over a boat and a motorhome. You can’t miss it on Park Ave.'),
          ('45%','36%','36%','621 on the post','The street number sits right under the sign, above 214-4035.'),
          ('14%','50%','50%','Park Ave frontage','The lot sits right on Park Ave in Orange Park.'),
          ('58%','84%','84%','Brick-paved lot','Motorhomes and trailers park on the brick pavers. Walk right in.')]
    ph=''.join(f'<div class="hsp" style="--x:{x};--y:{y}"><button aria-label="{E(t)}">+</button><span class="hl" role="tooltip"><b>{t}</b>{E(p)}</span></div>' for x,y,ym,t,p in pins)
    body=f'''{phero('About & Visit','Family owned · Orange Park','Right here on','Park Ave','“We’re a family owned business that sells used motorhomes, travel trailers, and boats.” That’s how Fun Time described itself on its original website. Here’s how to find the lot.','office-lot','The Fun Time sales office and a fifth wheel on the brick-paved lot')}
<section class="sec"><div class="wrap two"><div class="hsfr rv">{img('roadside-sign','The Fun Time roadside sign with a Fleetwood Bounder motorhome on Park Ave')}{ph}</div>
<div class="prose"><span class="eyebrow rv">What to look for</span><h2 class="split" style="margin:14px 0 22px">Look for <span class="scr">the red sign</span></h2>
<p class="rv">Fun Time RV &amp; Boat Sales is a family-owned lot at 621 Park Ave in Orange Park, in the Jacksonville area. The tall red-and-white sign reads “Buy · Sell · Trade · Consignment” with the phone number down the post. Tap the pins on the photo for landmarks.</p>
<p class="rv">One reviewer remembers the owner spotting a towing safety issue when they hitched up to an F150, stopping the move and finding a driver to haul the RV to Georgia instead. You can read that review and others on the <a href="reviews.html">reviews page</a>.</p>
<div class="facts rv"><div class="fact"><b>Payments</b><span>Credit and debit cards</span></div><div class="fact"><b>Accessibility</b><span>Wheelchair-accessible entrance and parking lot</span></div><div class="fact"><b>Repairs</b><span>Repair services are listed on their Google profile. Call to ask.</span></div><div class="fact"><b>Sales</b><span>Buy, sell, trade and free consignment</span></div></div></div></div></section>
<section class="sec" style="background:var(--sand2)"><div class="wrap two" style="align-items:start"><div class="rv"><span class="eyebrow">Hours</span><h2 class="split" style="margin:14px 0 18px">Open <span class="scr">six days</span></h2>{status_html().replace('class="status"','class="status" style="background:var(--night);color:#fff;margin:0 0 20px"')}
<table class="hours"><caption class="sr">Opening hours</caption>{hrs}</table><p style="color:var(--mut);font-size:14.5px;margin-top:14px">Holiday hours may vary. Call ahead to be sure.</p>
<div class="ctas" style="margin-top:24px"><a class="btn call" href="{TEL}">{I['phone']}Call {PHONE}</a><a class="btn ghost" href="{DIR}" target="_blank" rel="noopener" style="color:var(--teal)">{I['pin']}Directions</a></div></div>
<div class="rv" data-d="1"><div class="map"><iframe title="Map to Fun Time RV & Boat Sales, 621 Park Ave, Orange Park FL" src="{EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div><p style="margin-top:14px;font-weight:600">{ADDR}</p></div></div></section>
<section class="sec"><div class="wrap two"><div class="rv offimg" style="border-radius:26px;overflow:hidden;box-shadow:var(--sh);aspect-ratio:1/1">{img('office-621','The small sales office at 621 Park Ave framed by palm trees')}</div>
<div><span class="eyebrow rv">The office</span><h2 class="split" style="margin:14px 0 20px">Small lot, <span class="scr">family run</span></h2><p class="lead rv">The sales office is the little building with “621” on the porch post, tucked under the palms behind the lot. The sign artwork below is what you’ll see from the road.</p>
<div class="signcard rv" style="margin-top:30px;max-width:460px">{img('sign-art','Fun Time RV & Boat Sales sign artwork: Buy, Sell, Trade, Consignment, 904.214.4035')}<p>Their roadside sign: Buy · Sell · Trade · Consignment</p></div>
<p style="color:var(--mut);font-size:14px;margin-top:26px">Fun Time RV &amp; Boat Sales is listed as a Florida fictitious name (trade name) of Florida Marine &amp; RV, LLC, registered in 2021. <a href="{SUNBIZ}" target="_blank" rel="noopener" style="color:var(--teal)">Source</a> <span class="chip amber">As published, please confirm</span></p></div></div></section>
{ctaband('See you on','Park Ave','Monday to Saturday, 9:30 AM to 5 PM. Closed Sundays.')}'''
    return page('visit.html',f'About & Visit | {NAME}, 621 Park Ave, Orange Park FL',f'Family-owned RV and boat dealer at {ADDR}. Hours Mon–Sat 9:30 AM–5 PM, map, directions, payments and accessibility. Call (904) 214-4035.',body,'visit.html',crumb='About & Visit')

def reviews():
    rc=''.join(f'''<article class="rcard rv"><div class="who"><span class="av" aria-hidden="true">{E(r['n'][0])}</span><div><b>{E(r['n'])}</b><span>Google review · {r['a']}</span></div></div><div class="stars" aria-label="5 out of 5 stars">★★★★★</div><blockquote style="margin-top:12px">{E(r['t'])}</blockquote>{'' if r['full'] else '<span class="more">Excerpt as captured from Google. The full review continues on Google.</span>'}</article>''' for r in REVIEWS)
    body=f'''{phero('Reviews','From Google reviews','What buyers','are saying','Real reviews from Google, quoted word for word. Read every review, or leave your own, on their Google profile.','lot-sign-jayco','The Fun Time sign and a Jayco Eagle fifth wheel on the lot',ctas=False,extra=f'<div class="ctas"><a class="btn call" href="{MAPS}" target="_blank" rel="noopener">See all reviews on Google {I["arrow"]}</a></div>')}
<section class="sec"><span class="giant" aria-hidden="true">thank you</span><div class="wrap"><div class="rlist">{rc}</div></div></section>
{ctaband()}'''
    return page('reviews.html',f'Reviews | {NAME}, Orange Park FL','Google reviews of Fun Time RV & Boat Sales in Orange Park, FL, quoted word for word.',body,'reviews.html',[rev_ld(r) for r in REVIEWS],crumb='Reviews')

def faq():
    it=''.join(f'<details class="rv"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in FAQ)
    ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
    body=f'''{phero('FAQ','Good to know','Questions,','answered','Hours, trades, consignment, financing and more. Don’t see yours? Call (904) 214-4035.','unit-bunkhouse','A K-Z Sportsmen bunkhouse travel trailer on a gravel pad')}
<section class="sec"><div class="wrap"><div class="faq">{it}</div></div></section>{ctaband('Still','curious?','Give Fun Time a call, Monday to Saturday, 9:30 AM to 5 PM.')}'''
    return page('faq.html',f'FAQ | {NAME}, Orange Park FL','Answers about Fun Time RV & Boat Sales in Orange Park, FL: hours, consignment, trades, financing, repairs and payments.',body,'faq.html',[ld],crumb='FAQ')

def notfound():
    body=f'''<section class="err"><div><span class="eyebrow">Wrong turn</span><h1>4<span class="scr" style="color:var(--mango)">0</span>4</h1><p class="lead" style="margin:14px auto 28px">That page took a detour. Let’s get you back on the road.</p><div class="ctas" style="justify-content:center"><a class="btn call" href="{REPO_PATH}">Back to home</a><a class="btn ghost" href="{TEL}">{I['phone']}{PHONE}</a></div></div></section>'''
    s=page('404.html',f'Page not found | {NAME}','This page took a wrong turn.',body,'')
    # absolute paths so the 404 works at any depth
    for a in ['site.css','site.js','brand/','img/','site.webmanifest']+[h for h,_ in NAV]:
        s=s.replace(f'href="{a}',f'href="{REPO_PATH}{a}').replace(f'src="{a}',f'src="{REPO_PATH}{a}')
    return s.replace('<meta name="robots" content="index,follow">','<meta name="robots" content="noindex">')

def og():
    from PIL import Image
    bg=Image.open(os.path.join(ROOT,'img','lot-sign-jayco.webp')).convert('RGB').resize((1200,675)).crop((0,22,1200,652))
    ov=Image.new('RGBA',(1200,630),(0,0,0,0))
    from PIL import ImageDraw
    d=ImageDraw.Draw(ov)
    for x in range(1200):
        a=int(max(0,200-x*0.25)) if x<800 else 0
    grad=Image.linear_gradient('L').rotate(90).resize((1200,630))
    grad=grad.point(lambda v:int(v*0.0))
    shade=Image.new('RGBA',(1200,630),(11,34,48,0))
    m=Image.new('L',(1200,630))
    md=ImageDraw.Draw(m)
    for y in range(630): md.line([(0,y),(1200,y)],fill=int(150*(y/630)**1.4))
    bg=Image.composite(Image.new('RGB',(1200,630),(11,34,48)),bg,m)
    panel=Image.new('RGBA',(1200,630),(0,0,0,0));pd=ImageDraw.Draw(panel);pd.rounded_rectangle((640,400,1170,600),radius=26,fill=(255,243,224,238))
    bg=bg.convert('RGBA');bg.alpha_composite(panel)
    lg=Image.open(os.path.join(ROOT,'brand','logo-horizontal-light-1200.png')).convert('RGBA');lg.thumbnail((490,170))
    bg.alpha_composite(lg,(905-lg.width//2,500-lg.height//2))
    bg.convert('RGB').save(os.path.join(OUT,'og.jpg'),quality=86)

VER=datetime.datetime.now().strftime('%Y%m%d%H%M')
def main():
    if os.path.isdir(OUT):
        for n in os.listdir(OUT):
            if n in ('CNAME',): continue
            p=os.path.join(OUT,n); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    os.makedirs(OUT,exist_ok=True)
    shutil.copytree(os.path.join(ROOT,'img'),os.path.join(OUT,'img'))
    os.makedirs(os.path.join(OUT,'brand'))
    for f in os.listdir(os.path.join(ROOT,'brand')):
        if f.endswith(('.svg','.png','.ico')) and 'sheet' not in f: shutil.copy(os.path.join(ROOT,'brand',f),os.path.join(OUT,'brand',f))
    shutil.copy(os.path.join(ROOT,'src','site.css'),OUT); shutil.copy(os.path.join(ROOT,'src','site.js'),OUT)
    pages={'index.html':home(),'buy.html':buy(),'consign.html':consign(),'visit.html':visit(),'reviews.html':reviews(),'faq.html':faq(),'404.html':notfound()}
    for k,v in pages.items(): open(os.path.join(OUT,k),'w').write(v)
    og()
    today=datetime.date.today().isoformat()
    open(os.path.join(OUT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if h=="index.html" else h}</loc><lastmod>{today}</lastmod></url>' for h,_ in NAV)+'</urlset>\n')
    open(os.path.join(OUT,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
    open(os.path.join(OUT,'site.webmanifest'),'w').write(json.dumps({"name":NAME,"short_name":"Fun Time RV","icons":[{"src":"brand/favicon-192.png","sizes":"192x192","type":"image/png"},{"src":"brand/favicon-512.png","sizes":"512x512","type":"image/png"}],"theme_color":"#0B2230","background_color":"#0B2230","display":"browser","start_url":"./"}))
    open(os.path.join(OUT,'.nojekyll'),'w').write('')
    llms=f'''# {NAME}

> Family-owned dealer of used motorhomes, travel trailers and boats at {ADDR}. Buy, sell, trade, and free-of-charge consignment for RVs and boats.

## Contact
- Phone: {PHONE}
- Address: {ADDR} (Orange Park is in Clay County, in the Jacksonville, Florida area)
- Hours: Monday–Saturday 9:30 AM–5 PM; closed Sunday
- Google Maps: {MAPS}
- Directions: {DIR}
- Facebook: {FB}
- Email (from a third-party business listing, unconfirmed): {EMAIL}

## Facts (with sources)
- Sells used motorhomes, travel trailers and boats; family owned (their original website, archived: {OLD})
- Free-of-charge consignments (their original website)
- Roadside sign reads "Buy · Sell · Trade · Consignment" (Google profile photos)
- Financing: their original website invited buyers to ask about financing ({OLDFIN}); call for current options
- Repair services: listed on their Google Business Profile
- Payments: credit cards, debit cards (Google Business Profile)
- Accessibility: wheelchair-accessible entrance and parking lot (Google Business Profile)
- Trade name: Florida fictitious name of Florida Marine & RV, LLC, registered 2021 (as published at {SUNBIZ}; please confirm)
- Inventory changes; the site shows four past listings from their old website as examples only, not current stock.

## Pages
- Home: {BASE}
- Buy (types, past listings, visit checklist, financing note): {BASE}buy.html
- Sell & Consign (free consignment, text-ready form): {BASE}consign.html
- About & Visit (hours, map, payments, accessibility): {BASE}visit.html
- Reviews (Google reviews quoted word for word): {BASE}reviews.html
- FAQ: {BASE}faq.html

Note: this is a design preview built by RGWebD from public information.
'''
    open(os.path.join(OUT,'llms.txt'),'w').write(llms)
    print('built',len(pages),'pages ->',OUT)
if __name__=='__main__': main()
