"""Curate + export real photos for Fun Time RV & Boat Sales. Sources: Google profile (g*), their archived Wix site (w*)."""
from PIL import Image, ImageFilter, ImageDraw
import os
R='/workspace/lead4/raw/'; W='/workspace/lead4/wb/'; O='/workspace/lead4/site-src/img/'
def blur(im, box, r=18, feather=10):
    x0,y0,x1,y1=box
    b=im.filter(ImageFilter.GaussianBlur(r))
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle(box,radius=8,fill=255)
    m=m.filter(ImageFilter.GaussianBlur(feather))
    return Image.composite(b,im,m)
def save(im,name,maxw=2000,q=80):
    im=im.convert('RGB')
    if im.width>maxw: im=im.resize((maxw,round(im.height*maxw/im.width)),Image.LANCZOS)
    im.save(O+name+'.webp','WEBP',quality=q,method=6); print(name,im.size)
# hero: sign + Jayco fifth wheel (blur another company's spare-tire cover)
im=Image.open(R+'g01.jpg'); im=blur(im,(118,868,198,980),r=7,feather=4); save(im,'lot-sign-jayco')
save(im.crop((150,0,1350,1125)),'lot-sign-jayco-m',maxw=1200)
# lot row (crop top portion to landscape)
im=Image.open(R+'g03.jpg'); save(im.crop((0,180,1440,1260)),'lot-row')
# roadside sign + Bounder motorhome (portrait)
im=Image.open(R+'g04.jpg'); save(im.crop((0,0,1500,1700)),'roadside-sign',maxw=1300)
# office building
im=Image.open(R+'g06.jpg'); save(im.crop((0,350,1500,2000)),'office-621',maxw=1300)
# office + fifth wheel lot (blur car plate + dealer frame)
im=Image.open(R+'g11.jpg'); im=blur(im,(0,1200,70,1262),r=12,feather=6); save(im.crop((0,500,1500,1850)),'office-lot',maxw=1500)
# sign artwork (low-res, framed only)
im=Image.open(R+'g08.jpg'); save(im,'sign-art',maxw=828)
# archived Wix site photos (960x720)
im=Image.open(W+'w486.jpg'); im=blur(im,(858,370,930,412),r=10,feather=6); save(im,'expedition-sign',q=82)
for id,n in [('48ba52dc220642a887263acaf8fb5148','unit-class-a'),('4ddfda003e414ae380e6d76020913e17','unit-class-c'),('abd0c74a827147fba843bb6028471e83','unit-bunkhouse'),('35154c23c5cc4855851bbd7bfd9d1583','unit-travel-trailer')]:
    save(Image.open(W+f'i_{id}.jpg'),n,q=82)
