import sys,math,random
src=open('blender3d/ep3_thumb_design.py',encoding='utf8').read().split("a=st('e3_lolo'")[0]; exec(src.split("bg=rays(")[0]+src[src.index('def st('):])
bg=rays('#141b46','#1f2b66',540,1050); d=ImageDraw.Draw(bg); q=random.Random(4)
for cx,cy,r,c in ((150,640,190,'#ff6a4a'),(940,600,210,'#ffd04a'),(560,760,150,'#5ad0e8'),(60,1150,130,'#e85aa8'),(1030,1080,130,'#5ad08a')):
    for k,n in ((1,22),(.6,14)):
        for i in range(n):
            a=2*math.pi*i/n; x,y=cx+r*k*math.cos(a),cy+r*k*math.sin(a); e=r*.13; d.line([(x,y),(x+e*math.cos(a),y+e*math.sin(a))],fill=c if k==1 else '#fff0c8',width=12)
t=st('ny_tito',1130); m=st('ny_migz',720)
im=put(bg,t,(W-t.width)/2,790); im=put(im,m,W-m.width+90,1200)
im=line(im,'EXPERT DAW...',118,190,C); im=line(im,'8 NA LANG!',150,355,Y)
im.convert('RGB').save('thumbnail/bilang-ng-daliri-thumbnail.png')
