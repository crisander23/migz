# New Year subtitles: python newyear/subtitles.py  -> puts the subtitles in the open Sandesk project (it must be the Bilang ng Daliri one)
import json,urllib.request
J=json.load(open('newyear/times.json')); ST={}; t=0
for k,v in J.items(): ST[k]=t; t+=v[0]
T=.152; S_=.092
# shot, text, from, to (seconds in the shot), height, size
L=[('n00','*Tabi!*',.45,1.03,T,.05),('n00',"*Expert* ako d'yan!",1.08,2.55,T,.042),('n01',"'Yan din po ang sabi n'yo\n*last year.*",.2,2.45,T,.034),('n02','*Countdown na!*',.15,1.35,T,.046),
('n03','*Walo!*',.1,.77,T,.055),('n03','*Pito!*',.8,1.42,T,.055),('n03','*Anim!*',1.45,2.15,T,.055),('n04','Tito...',.2,.9,T,.038),('n04','bakit po *walo* agad?',.95,2.55,T,.038),
('n05','Eh...',1.4,2.2,T,.038),('n05','*walo na lang* ang daliri ko.',2.3,4.2,T,.034),('n06','*Bakit ganito?*',.2,1.4,T,.044),('n06','Taon-taon may *paputok,*',1.55,2.95,T,.034),('n06','taon-taon may *napuputukan.*',3.0,5.1,T,.032),
('n07','*Quick lesson!*',.15,1.12,T,.044),('n07','Mula *December 21*\nhanggang *28,*',1.2,3.5,T,.036),('n07','*150* na ang nasugatan.',3.6,5.9,T,.036),
('n08','*Pinakaapektado,*',.1,1.25,T,.038),('n08','mga batang edad\n*10* hanggang *14.*',1.3,3.85,T,.036),('n08','At mahigit *isa*\nsa bawat *tatlo,*',3.95,6.02,T,.036),('n08','*nanonood lang!*',6.1,7.2,T,.044),
('n09','Kapag naputukan,',.15,1.25,T,.036),('n09','*ospital agad.*',1.3,2.4,T,.044),('n09','Magtanong din tungkol\nsa *anti-tetanus.*',2.5,4.8,T,.036),
('n10','Sabi ng iba,',.15,1.12,T,.036),('n10',"*tradisyon* 'yan,\n*pampaswerte.*",1.2,3.2,T,.038),('n11','Pero puwede ring mag-ingay\ngamit ang *torotot,*',.1,2.42,T,.033),('n11','*kaldero...*',2.5,3.35,T,.044),('n12','at si *Tita* sa *videoke!*',.1,1.95,T,.038),
('n13','Bagong taon,',.2,1.3,T,.038),('n13','*bawas ang daliri.*',1.35,2.75,T,.042),('n13','*PAYAG KA BA?*',3.2,5.0,T,.055),
('n07','Source: DOH, as of Dec. 28, 2026',1.2,5.95,S_,.02),('n08','Source: DOH, as of Dec. 28, 2026',.1,7.25,S_,.02)]
def api(u,b=None): return json.load(urllib.request.urlopen(urllib.request.Request('http://localhost:4173'+u,None if b is None else json.dumps(b).encode(),{'Content-Type':'application/json'})))
s=api('/api/state'); p=s['project']; assert 'Bilang ng Daliri' in p['name'],p['name']
p['texts']=[dict(id=f't_ny_{i:02d}',text=x,start=round(ST[k]+a,2),end=round(ST[k]+b,2),x=.5,y=y,size=z,color='#fff6e3',accent='#f7c948',font='sans',emphasis='none',style='box',anim='fade' if z==.02 else 'pop',caption=False,times=[]) for i,(k,x,a,b,y,z) in enumerate(L)]
r=api('/api/edit',dict(rev=s['rev'],project=p,summary='Placed the New Year subtitles')); print(len(r['project']['texts']),'subtitles; windows open:',r['windows'])
