import sys,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S=sys.argv[1]; F='C:/Windows/Fonts/ariblk.ttf'; W,H=1080,1920; Y='#f7c948'; C='#fff6e3'; D='#1f1a24'
def rays(a,b,cx,cy):
    im=Image.new('RGBA',(W,H),a); d=ImageDraw.Draw(im)
    for i in range(0,24,2):
        p,q=math.radians(i*15+4),math.radians(i*15+19); d.polygon([(cx,cy),(cx+3000*math.cos(p),cy+3000*math.sin(p)),(cx+3000*math.cos(q),cy+3000*math.sin(q))],fill=b)
    return im
bg=rays('#f0b93a','#f7cf62',300,1250); red=rays('#b5302a','#c94238',800,1200); m=Image.new('L',(W*2,H*2),0); ImageDraw.Draw(m).polygon([(1300,0),(W*2,0),(W*2,H*2),(860,H*2)],fill=255); bg.paste(red,(0,0),m.resize((W,H),Image.LANCZOS))
def st(n,h,w=9):
    i=Image.open(f'{S}/{n}.png'); i=i.crop(i.getbbox()); i=i.resize((int(i.width*h/i.height),h),Image.LANCZOS); p=w*3; b=Image.new('RGBA',(i.width+2*p,i.height+p),(0,0,0,0)); b.paste(i,(p,p)); k=b.getchannel('A').filter(ImageFilter.GaussianBlur(w)).point(lambda v:max(0,min(255,(v-14)*10))); o=Image.new('RGBA',b.size,C); o.putalpha(k); return Image.alpha_composite(o,b)
def put(b,i,x,y): t=Image.new('RGBA',b.size,(0,0,0,0)); t.paste(i,(int(x),int(y))); return Image.alpha_composite(b,t)
def line(b,s,size,y,col,ang=-0,st_=13):
    f=ImageFont.truetype(F,size); x0,y0,x1,y1=f.getbbox(s); i=Image.new('RGBA',(x1-x0+80,y1-y0+80),(0,0,0,0)); d=ImageDraw.Draw(i)
    for dy in (12,0): d.text((40-x0,40-y0+dy),s,font=f,fill=D,stroke_width=st_,stroke_fill=D)
    d.text((40-x0,40-y0),s,font=f,fill=col); i=i.rotate(3,Image.BICUBIC,expand=True); return put(b,i,(W-i.width)/2,y)
b=st('t_boy',1240); g=st('t_migz',1090)
im=put(bg,b,428,745); im=put(im,g,-50,870)
im=line(im,'NAG-EXAM SIYA.',104,255,C); im=line(im,'SUMAYAW LANG',106,402,Y); im=line(im,'ANG BOSS NIYA?!',98,555,C)
im.convert('RGB').save('thumbnail/civil-service-muna-thumbnail.png')
j=im.convert('RGB'); o=Image.new('RGB',(1500,900),'#ffffff'); o.paste(j.resize((506,900),Image.LANCZOS),(0,0)); o.paste(j.crop((0,240,1080,1680)).resize((450,600),Image.LANCZOS),(530,0)); o.paste(j.crop((0,420,1080,1500)).resize((300,300),Image.LANCZOS),(1000,0)); o.paste(j.resize((135,240),Image.LANCZOS),(1000,330)); o.save(S+'/chk.png')
