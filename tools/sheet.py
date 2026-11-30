from PIL import Image, ImageDraw, ImageFont
B='/workspace/lead4/site-src/brand/'; F='/workspace/lead4/site-src/fonts/'
W,H=2400,1500
s=Image.new('RGB',(W,H),'#FFF3E0'); d=ImageDraw.Draw(s)
def font(sz,w=700):
    f=ImageFont.truetype(F+'Inter%5Bopsz,wght%5D.ttf',sz)
    try: f.set_variation_by_axes([14,w])
    except Exception: pass
    return f
shr=ImageFont.truetype(F+'Shrikhand-Regular.ttf',64)
d.text((80,60),'Fun Time RV & Boat Sales',font=shr,fill='#D62839')
d.text((84,150),'Brand identity · concept by RGWebD · built from their roadside sign (red FUN TIME, RV & boat, Buy · Sell · Trade · Consignment)',font=font(26,500),fill='#0B2230')
def paste(p,box,bg=None,pad=40):
    x0,y0,x1,y1=box
    if bg: d.rounded_rectangle(box,radius=28,fill=bg)
    im=Image.open(p).convert('RGBA'); im.thumbnail((x1-x0-2*pad,y1-y0-2*pad),Image.LANCZOS)
    s.paste(im,(x0+(x1-x0-im.width)//2,y0+(y1-y0-im.height)//2),im)
paste(B+'logo-horizontal-light-1200.png',(80,220,1180,620),'#FFFFFF')
paste(B+'logo-horizontal-dark-1200.png',(1220,220,2320,620),'#0B2230')
paste(B+'logo-stacked-light-1200.png',(80,660,600,1160),'#FFFFFF')
paste(B+'logo-stacked-dark-1200.png',(640,660,1160,1160),'#0B2230')
paste(B+'emblem-1024.png',(1200,660,1600,1060),None,20)
paste(B+'logo-horizontal-night1-1200.png',(1640,660,2320,860),'#FFFFFF',24)
paste(B+'logo-horizontal-white1-1200.png',(1640,880,2320,1080),'#0E5E6F',24)
x=1220
for sz in [16,32,48,180]:
    im=Image.open(B+f'favicon-{sz}.png').convert('RGBA'); s.paste(im,(x,1080+(180-im.height)//2),im); d.text((x,1270),f'{sz}px',font=font(20,600),fill='#5C6B75'); x+=im.width+60
d.text((1220,1300),'Favicons: simplified sunset + road, no waves',font=font(20,500),fill='#5C6B75')
cols=[('#D62839','Sign Red'),('#F2542D','Sunset Coral'),('#FFB238','Mango'),('#FFE3A3','Sun'),('#0E5E6F','Gulf Teal'),('#7FD1C7','Seafoam'),('#0B2230','Night'),('#FFF3E0','Sand')]
for i,(hx,n) in enumerate(cols):
    x0=80+i*140; d.rounded_rectangle((x0,1200,x0+120,1320),radius=18,fill=hx,outline='#E2D2BA',width=2)
    d.text((x0,1332),n,font=font(18,700),fill='#0B2230'); d.text((x0,1358),hx,font=font(18,500),fill='#5C6B75')
d.text((80,1410),'Type: Shrikhand (wordmark & accents) · Archivo Expanded 800 (headings) · Inter (body). Text converted to vector paths in all logo SVGs.',font=font(22,500),fill='#0B2230')
s.save('/workspace/lead4/brand-sheet.png'); s.save(B+'brand-sheet.png'); print('ok')
