import sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=sys.argv[1]; Y='#f7c948'; D='#1f1a24'; C='#fff6e3'; R='#d23b2a'; F='C:/Windows/Fonts/ariblk.ttf'
m=Image.open(S+'/logo0.png').convert('RGBA'); m=m.crop(m.getbbox()); print('migs',m.size)
def sticker(im,w,col):
    pad=w*2; b=Image.new('RGBA',(im.width+2*pad,im.height+pad),(0,0,0,0)); b.paste(im,(pad,pad)); a=b.getchannel('A').point(lambda v:255 if v>90 else 0)
    k=a.filter(ImageFilter.GaussianBlur(w)).point(lambda v:max(0,min(255,(v-14)*12))); o=Image.new('RGBA',b.size,col); o.putalpha(k); return Image.alpha_composite(o,b)
def word(lines,sizes,cols,stroke,gap=.80,ang=0):
    # chunky centred lettering with a dark outline and drop edge
    fs=[ImageFont.truetype(F,s) for s in sizes]; bb=[f.getbbox(l) for f,l in zip(fs,lines)]; W=max(b[2]-b[0] for b in bb)+stroke*4; hs=[b[3]-b[1] for b in bb]; g=int(sizes[0]*.16)
    H=sum(hs)+g*(len(lines)-1)+stroke*4; im=Image.new('RGBA',(W,H+stroke),(0,0,0,0)); d=ImageDraw.Draw(im)
    for dy,ps in ((stroke,0),(0,0),(0,1)):
        y=stroke*2
        for f,l,b,h,c in zip(fs,lines,bb,hs,cols):
            x=(W-(b[2]-b[0]))/2-b[0]
            if ps: d.text((x,y-b[1]),l,font=f,fill=c)
            else: d.text((x,y-b[1]),l,font=f,fill=D,stroke_width=stroke,stroke_fill=D)
            y+=h+g
    return im.rotate(ang,Image.BICUBIC,expand=True)
def rays(w,h,c=(None,None)):
    import math
    im=Image.new('RGBA',(w,h),Y); d=ImageDraw.Draw(im); cx,cy=c[0] or w/2,c[1] or h*.5
    for i in range(0,24,2):
        a,b=math.radians(i*15+4),math.radians(i*15+19); r=w+h; d.polygon([(cx,cy),(cx+r*math.cos(a),cy+r*math.sin(a)),(cx+r*math.cos(b),cy+r*math.sin(b))],fill='#fbd766')
    return im
def put(b,i,x,y): t=Image.new('RGBA',b.size,(0,0,0,0)); t.paste(i,(int(x),int(y))); return Image.alpha_composite(b,t)
# 1. profile picture, everything inside the circle
N=2160; a=rays(N,N); k=1.0; h=2050; mm=sticker(m.resize((int(m.width*h/m.height),h),Image.LANCZOS),20,C); a=put(a,mm,(N-mm.width)/2+30,85)
w=word(['PAYAG','KA BA?'],[262,262],[C,Y],26,ang=3); a=put(a,w,(N-w.width)/2,N-w.height-165); a.convert('RGB').resize((1080,1080),Image.LANCZOS).save('logo/payag-ka-ba-profile.png')
# 2. full logo, transparent
W,H=2400,1200; b=Image.new('RGBA',(W,H),(0,0,0,0)); h=1130; mm=sticker(m.resize((int(m.width*h/m.height),h),Image.LANCZOS),16,C); b=put(b,mm,20,H-mm.height)
w=word(['PAYAG','KA BA?'],[370,370],[C,Y],32,ang=3); b=put(b,w,W-w.width-20,(H-w.height)/2); b.save('logo/payag-ka-ba-logo-transparent.png')
# 3. Facebook cover: content kept in the middle, safe on phones
V=rays(1640*2,624*2,(1640,624)); s=1.0; f=b.resize((2080,1040),Image.LANCZOS); V=put(V,f,(3280-2080)/2,1248-1040); V.convert('RGB').resize((1640,624),Image.LANCZOS).save('logo/payag-ka-ba-facebook-cover.png')
# check sheet
o=Image.new('RGB',(1640,1500),'#ffffff'); p=Image.open('logo/payag-ka-ba-profile.png'); x=20
for s in (560,180,110,48):
    q=p.resize((s,s),Image.LANCZOS); mk=Image.new('L',(s*4,s*4),0); ImageDraw.Draw(mk).ellipse((0,0,s*4,s*4),fill=255); o.paste(q,(x,20),mk.resize((s,s))); x+=s+30
t=b.resize((560,280)); dk=Image.new('RGB',(560,280),'#15151a'); dk.paste(t,(0,0),t); o.paste(dk,(1060,20+0)); o.paste(t,(1060,310),t); o.paste(Image.open('logo/payag-ka-ba-facebook-cover.png'),(0,640+100)); o.save(S+'/lc.png')
