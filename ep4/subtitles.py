# Fresh Grad subtitles: python ep4/subtitles.py  -> puts the subtitles in the open Sandesk project (it must be the Fresh Grad one)
import json,urllib.request
J=json.load(open('ep4/times.json')); ST={}; t=0
for k,v in J.items(): ST[k]=t; t+=v[0]
T=.152; S_=.092; B=.70   # B: below the tarpaulin
# shot, text, from, to (seconds in the shot), height, size
L=[('e00','*Rejected!*',.15,1.25,T,.055),('e01',"Ma'am...",.35,1.05,T,.038),('e01','*hindi pa* po ako nakakaupo.',1.1,3.15,T,.034),
('e02',"Entry level po, *'di ba?*",.15,1.6,.115,.036),('e02','*Kahapon* lang po ako\ngrumaduate.',2.15,3.95,.85,.036),('e03','Kumuha ka muna\nng *experience.*',.1,2.05,T,.038),('e03','*Saan po?*',2.15,3.05,T,.044),('e03','Sa *trabaho!*',3.1,3.95,T,.05),
('e05','Hindi ka *nag-iisa,* Migz.',.2,1.95,T,.036),('e05','Nitong *Hunyo,*',2.05,3.1,T-.02,.036),('e05','*halos isang milyong* kabataan\nang walang trabaho.',3.15,6.4,T-.02,.032),('e05','Source: PSA, June 2026, ages 15 to 24',2.05,6.4,.075,.02),
('e06','*Anak!* Umuwi ka na,',.25,1.65,T,.038),('e06','may *handa* tayo!',1.7,3.05,T,.042),('e08','Uy, *Migz!*',.15,1.2,B,.04),('e08','*Magkano* na ang\nsweldo mo?',1.25,2.75,B,.04),
('e10','Pang-requirements mo, *anak.*',.5,2.1,T,.03),('e10','*Ma,* paano po kayo?',2.4,3.95,T,.036),('e10','*Kumain na* po ba kayo?',4.1,5.4,T,.036),('e11','*Oo naman.*',.2,1.25,T,.042),('e11','*Busog* pa ako.',1.35,2.6,T,.042),
('e12','First time jobseeker ka?',.15,1.6,T,.036),('e12',"*Libre 'yan!*",1.7,2.65,T,.055),('e13','*NBI, police, barangay clearance,*\npati *birth certificate.*',.1,3.8,T-.015,.03),('e13','*Certification* lang ng barangay\nang kailangan.',3.9,6.1,T-.015,.03),('e13','Pero *isang beses lang,* ha!',6.2,7.7,T,.034),('e13','Source: RA 11261, Sec. 3 to 5',.1,7.7,.082,.02),
('e15','*Magastos* mag-train\nng baguhan.',.3,2.2,T,.036),('e15','May *experience* ka ba?',2.3,4.05,T,.038),('e16','Opo. *Nagtinda* po ako sa palengke\nmula *Grade 5.*',.15,3.55,T,.028),('e17','Napagkasya ko po ang *500*\nsa *limang tao.*',.1,2.85,.83,.034),('e18','At sa *group project...*',.15,1.55,T,.036),('e18','*ako lang* po ang gumawa.',1.6,3.15,T,.036),
('e19','*Kailan* ka puwedeng magsimula?',1.3,3.0,T,.034),('e20','*First day* ko rin, eh.',1.2,2.6,T,.042),
('e21','Lahat ng *magaling,*\nnagsimula sa *baguhan.*',.2,2.8,.765,.036),('e21','Kaya ang *entry level,*\ndapat *para sa baguhan.*',2.9,5.85,.765,.036),('e21','*PAYAG KA BA?*',6.05,7.6,.765,.055)]
def api(u,b=None): return json.load(urllib.request.urlopen(urllib.request.Request('http://localhost:4173'+u,None if b is None else json.dumps(b).encode(),{'Content-Type':'application/json'})))
s=api('/api/state'); p=s['project']; assert 'Fresh Grad' in p['name'],p['name']
p['texts']=[dict(id=f't_e4_{i:02d}',text=x,start=round(ST[k]+a,2),end=round(ST[k]+b,2),x=.5,y=y,size=z,color='#fff6e3',accent='#f7c948',font='sans',emphasis='none',style='box',anim='fade' if z==.02 else 'pop',caption=False,times=[]) for i,(k,x,a,b,y,z) in enumerate(L)]
r=api('/api/edit',dict(rev=s['rev'],project=p,summary='Placed the Fresh Grad subtitles')); print(len(r['project']['texts']),'subtitles; windows open:',r['windows'])
