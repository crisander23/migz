import sys,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=sys.argv[1]; F='C:/Windows/Fonts/ariblk.ttf'; W,H=1080,1920; Y='#f7c948'; C='#fff6e3'; D='#1f1a24'
def rays(a,b,cx,cy):
    im=Image.new('RGBA',(W,H),a); d=ImageDraw.Draw(im)
    for i in range(0,24,2):
        p,q=math.radians(i*15+4),math.radians(i*15+19); d.polygon([(cx,cy),(cx+3000*math.cos(p),cy+3000*math.sin(p)),(cx+3000*math.cos(q),cy+3000*math.sin(q))],fill=b)
    return im
bg=rays('#2f7f5a','#3d956c',300,1250); red=rays('#f0b93a','#f7cf62',800,1200); m=Image.new('L',(W*2,H*2),0); ImageDraw.Draw(m).polygon([(1300,0),(W*2,0),(W*2,H*2),(860,H*2)],fill=255); bg.paste(red,(0,0),m.resize((W,H),Image.LANCZOS))
def st(n,h,w=9):
    i=Image.open(f'{S}/{n}.png'); i=i.crop(i.getbbox()); i=i.resize((int(i.width*h/i.height),h),Image.LANCZOS); p=w*3; b=Image.new('RGBA',(i.width+2*p,i.height+p),(0,0,0,0)); b.paste(i,(p,p)); k=b.getchannel('A').filter(ImageFilter.GaussianBlur(w)).point(lambda v:max(0,min(255,(v-14)*10))); o=Image.new('RGBA',b.size,C); o.putalpha(k); return Image.alpha_composite(o,b)
def put(b,i,x,y): t=Image.new('RGBA',b.size,(0,0,0,0)); t.paste(i,(int(x),int(y))); return Image.alpha_composite(b,t)
def line(b,s,size,y,col,dx=0,st_=13):
    f=ImageFont.truetype(F,size); x0,y0,x1,y1=f.getbbox(s); i=Image.new('RGBA',(x1-x0+80,y1-y0+80),(0,0,0,0)); d=ImageDraw.Draw(i)
    for dy in (12,0): d.text((40-x0,40-y0+dy),s,font=f,fill=D,stroke_width=st_,stroke_fill=D)
    d.text((40-x0,40-y0),s,font=f,fill=col); i=i.rotate(3,Image.BICUBIC,expand=True); return put(b,i,(W-i.width)/2+dx,y)
def bubble(b,x0,y0,x1,y1,tip):
    k=3; i=Image.new('RGBA',(W*k,H*k),(0,0,0,0)); d=ImageDraw.Draw(i); cx=(x0+x1)/2
    for g,c in ((13,D),(0,C)):
        d.rounded_rectangle([(x0-g)*k,(y0-g)*k,(x1+g)*k,(y1+g)*k],radius=(60+g)*k,fill=c); d.polygon([((cx-10-g*1.5)*k,(y1-10)*k),((cx+90+g*1.5)*k,(y1-10)*k),((tip[0]+g*.3)*k,(tip[1]+g*2)*k)],fill=c)
    return Image.alpha_composite(b,i.resize((W,H),Image.LANCZOS))
a=st('e3_lolo',1130); g=st('e3_dok',1010)
q=Image.open(f'{S}/e3_pig.png'); q=q.crop(q.getbbox()); p=st('e3_pig',int(980*q.height/q.width))
im=put(bg,g,W-g.width+75,880); im=put(im,a,-75,735)
t=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(t); d.rectangle([0,1600,W,H],fill=C); d.rectangle([0,1612,W,H],fill='#8a4f2c'); d.rectangle([0,1612,W,1640],fill='#a5633a'); im=Image.alpha_composite(im,t)   # table
im=put(im,p,(W-p.width)/2+10,1360)
im=line(im,'LIBRE NA...',150,185,Y); im=line(im,'KUNG KAILAN',108,362,C); im=line(im,'BAWAL NA!',150,492,C)
im=bubble(im,560,728,1035,848,(815,903)); f=ImageFont.truetype(F,57); d=ImageDraw.Draw(im); d.text((797,787),'HIGH BLOOD!',font=f,fill='#b5302a',anchor='mm')
im.convert('RGB').save('thumbnail/libre-kung-kailan-matanda-thumbnail.png')
j=im.convert('RGB'); o=Image.new('RGB',(1500,900),'#ffffff'); o.paste(j.resize((506,900),Image.LANCZOS),(0,0)); o.paste(j.crop((0,240,1080,1680)).resize((450,600),Image.LANCZOS),(530,0)); o.paste(j.crop((0,420,1080,1500)).resize((300,300),Image.LANCZOS),(1000,0)); o.paste(j.resize((135,240),Image.LANCZOS),(1000,330)); o.save(S+'/chk3.png')
