# Episode 3 subtitles: python ep3/subtitles.py  -> puts the subtitles in the open Sandesk project (it must be the Episode 3 one)
import json,urllib.request
M,T=.70,.14
T2=.10   # above the birthday banner
Q=.545   # between the lesson board and Migz's face
L=[("*Otsenta* na si Lolo!",.3,1.9,T2,.038),("Happy birthday po, *'Lo!*",2.25,3.85,T2,.036),("Ang dami n'yo na pong\n*libre* at *discount!*",3.95,6.35,T2,.034),("*Sa wakas!*",6.65,8.1,M,.055),("Libreng *sine!*",8.3,9.55,T,.042),
("*Discount* sa lechon!",11.25,12.5,T,.038),("*Bawal* po.",12.75,13.75,T,.042),("*High blood.*",13.85,14.8,T,.042),("*Cake!*",15.2,16.1,T,.046),("*Bawal din* po.",16.2,17.3,T,.042),("*Diabetes.*",17.4,18.6,T,.042),("*Libre* na lahat...",19.05,20.3,T,.04),("kung kailan *bawal*\nna lahat.",20.4,22.7,T,.042),
("*Ten thousand pesos*",23.2,24.5,T,.04),("para kay *Lolo!*",24.55,25.8,T,.04),("Nasaan ang *pera?*",26.1,27.6,T,.04),("*Pinoproseso* pa po.",28.0,29.45,T,.038),("Apo...",33.1,34.2,T,.036),("*otsenta'y uno* na ako.",34.3,36.4,T,.038),("*Ayos!*",36.7,37.7,M,.055),("Apat na taon na lang,",37.75,39.0,M,.036),("may *kasunod* na!",39.05,40.1,M,.042),
("*Bakit ganito?*",42.45,43.5,T,.044),("Buong buhay siyang\n*nagtrabaho,*",43.6,45.05,T,.036),("siya pa ang\n*pinaghihintay?*",45.1,46.55,T,.038),("*Quick lesson!*",46.75,47.85,Q,.044),("Sa batas, may\n*ten thousand pesos*",47.95,50.2,Q,.034),("ang mga Pilipinong\numabot ng...",50.25,51.8,Q,.034),("*80, 85, 90,* at *95.*",51.85,55.7,Q,.042),("*One hundred thousand*\nnaman pagdating ng *100.*",55.75,58.55,Q,.033),
("Pero nitong *Agosto,*",58.9,60.3,T,.036),("may mga senior na\n*nagreklamo*",60.35,62.0,T,.036),("dahil hindi pa dumarating\nang sa kanila.",62.05,64.3,T,.034),("Iniutos ng *Malacañang*",64.4,65.75,T,.034),("na *ayusin* ito agad.",65.8,67.05,T,.036),("Kung may *lolo* o *lola* ka,",67.3,68.95,T,.034),("magtanong na sa *OSCA*\nng lugar n'yo.",69.0,70.95,T,.034),
("Sabi ng iba,",71.2,72.35,.095,.034),("kailangang *suriin* muna\nang papeles",72.4,74.4,.095,.03),("para sa *tamang tao*\nmapunta ang pera.",74.45,76.8,.095,.03),("Sabi naman ng *mga senior,*",77.0,78.75,.655,.033),("*hindi na kami bumabata.*",78.8,80.75,.655,.034),("Ang papeles,",81.0,82.25,.77,.036),("*makakapaghintay.*",82.35,83.9,.77,.038),("Ako... *hindi.*",84.0,86.1,.77,.044),
("Ibigay ang *libre*",86.4,87.8,.77,.038),("habang kaya pang *i-enjoy.*",87.85,89.55,.77,.034),("*PAYAG KA BA?*",89.7,92.1,.77,.055),("Ikaw, *apo,*",92.5,93.6,T2,.038),("paano ka ba nakapasok\nsa *trabaho?*",93.65,95.85,T2,.034),("Naku, *'Lo...*",96.6,98.0,M,.038),("*entry level* daw.",98.05,99.5,M,.038),("*Five years'* experience.",99.55,101.2,M,.036),("*HAHAHA!*",101.45,103.4,T2,.05),
("Source: RA 11982, Sec. 1",47.95,58.5,.1,.02),("Source: Manila Bulletin, Aug. 26, 2026",58.9,67.0,.075,.02)]
mv=lambda a:8*(a>8.15)+2*(a>10.9)
L=[(t,a+mv(a),b+mv(a),y,z) for t,a,b,y,z in L]   # after the added cinema lobby
L+=[("Kaso...",17.7,19.0,T,.042),("*malabo na ang mata.*",19.02,20.8,T,.04),("Depende sa lungsod",16.3,20.8,.2,.02),("Ano kaya'ng *panonoorin* ko",8.4,10.4,.72,.034),("sa *MMFF 2026?*",10.45,13.2,.72,.042),("Ah!",13.3,14.15,.72,.042),("*The Greatest Showdown!*",14.2,16.1,.72,.036)]
END=102.2   # the video ends on "Payag ka ba?"; the teaser after it was cut
L=[x for x in L if x[1]<END]
def api(u,b=None): return json.load(urllib.request.urlopen(urllib.request.Request('http://localhost:4173'+u,None if b is None else json.dumps(b).encode(),{'Content-Type':'application/json'})))
s=api('/api/state'); p=s['project']; assert 'Libre Kung' in p['name'],p['name']
p['texts']=[dict(id=f't_ep3_{i:02d}',text=t,start=a,end=b,x=.5,y=y,size=z,color='#fff6e3',accent='#f7c948',font='sans',emphasis='none',style='box',anim='fade' if z==.02 else 'pop',caption=False,times=[]) for i,(t,a,b,y,z) in enumerate(L)]
r=api('/api/edit',dict(rev=s['rev'],project=p,summary='Placed the Episode 3 subtitles')); print(len(r['project']['texts']),'subtitles; windows open:',r['windows'])
