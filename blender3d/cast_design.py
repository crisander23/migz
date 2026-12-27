# Title and name labels for the cast portrait: python cast_design.py folder_with_cast.png output.png
import sys
from PIL import Image,ImageDraw,ImageFont
F='C:/Windows/Fonts/ariblk.ttf'; Y='#f7c948'; C='#fff6e3'; D='#1f1a24'; R='#d23b2a'
im=Image.open(sys.argv[1]+'/cast.png').convert('RGBA'); W,H=im.size; k=W/864
def put(i,cx,cy):
    global im
    t=Image.new('RGBA',im.size,(0,0,0,0)); t.paste(i,(int(cx-i.width/2),int(cy-i.height/2))); im=Image.alpha_composite(im,t)
def title(s,size,cy,col):
    f=ImageFont.truetype(F,int(size*k)); x0,y0,x1,y1=f.getbbox(s); p=int(30*k); i=Image.new('RGBA',(x1-x0+2*p,y1-y0+2*p),(0,0,0,0)); d=ImageDraw.Draw(i); w=int(9*k)
    d.text((p-x0,p-y0+int(8*k)),s,font=f,fill=D,stroke_width=w,stroke_fill=D); d.text((p-x0,p-y0),s,font=f,fill=D,stroke_width=w,stroke_fill=D); d.text((p-x0,p-y0),s,font=f,fill=col)
    put(i.rotate(2,Image.BICUBIC,expand=True),W/2,cy*k)
def label(s,cx,cy,bg,fg,a,size=25):
    f=ImageFont.truetype(F,int(size*k)); x0,y0,x1,y1=f.getbbox(s); px,py=int(15*k),int(10*k); m=int(5*k); i=Image.new('RGBA',(x1-x0+2*px+2*m,y1-y0+2*py+2*m),(0,0,0,0)); d=ImageDraw.Draw(i)
    d.rounded_rectangle((0,0,i.width-1,i.height-1),int(13*k),fill=D); d.rounded_rectangle((m,m,i.width-1-m,i.height-1-m),int(9*k),fill=bg); d.text((m+px-x0,m+py-y0),s,font=f,fill=fg); put(i.rotate(a,Image.BICUBIC,expand=True),cx*k,cy*k)
title('HI! KAMI ANG',44,48,C); title('PAYAG KA BA?',80,122,Y)
label('LOLO',232,222,C,D,3); label('LOLA',352,222,C,D,-3); label('KONGRESO',630,226,C,D,2)
label('NANAY',238,812,C,D,3); label('BOY PANGAKO',650,850,R,C,-3,23); label('MIGZ',432,925,Y,D,0,40)
im.convert('RGB').save(sys.argv[2]); print(im.size)
