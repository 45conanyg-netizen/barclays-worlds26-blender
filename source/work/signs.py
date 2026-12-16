from PIL import Image,ImageDraw,ImageFont
import math,random,os
import numpy as np
random.seed(8)
os.makedirs('work/sign',exist_ok=True)
def ink(name,w,h,bg):
 global im,dr,k,W,H
 k=name;W=w;H=h;im=Image.new('RGB',(w,h),bg);dr=ImageDraw.Draw(im)
def save():im.save('work/sign/'+k+'.png')
def txt(s,x,y,w,h,col='white',font='impact'):
 f=ImageFont.truetype('C:/Windows/Fonts/'+font+'.ttf',170)
 a,b,c,d=f.getbbox(s)
 m=Image.new('L',(c-a,d-b));ImageDraw.Draw(m).text((-a,-b),s,255,font=f)
 mask=m.resize((int(w),int(h)),Image.Resampling.LANCZOS)
 im.paste(col,(round(x-w/2),round(y-h/2),round(x-w/2)+mask.width,round(y-h/2)+mask.height),mask)
# Layout with the three source marks published by LoL Esports.
def mark(team,x,y,w,h=None):
 a=Image.open('work/mark_'+team+'.png').convert('RGBA')
 a=a.crop(a.getbbox())
 ratio=min(w/a.width,(h or w)/a.height)
 sw,sh=int(ratio*a.width),int(ratio*a.height)
 a=a.resize((sw,sh),Image.Resampling.LANCZOS)
 im.paste(a,(round(x-sw/2),round(y-sh/2)),a)
def crown(x,y,w,c='white'):mark('worlds',x,y,w*.91)
def deco(w,h,c,d):
 for i in range(48):
  a=random.randint(0,w);b=random.randint(0,h);v=random.randint(4,152)
  dr.polygon([(a,b),(a+v,b-v),(a+v//3,b-v//2)],random.choice([c,d]))
 for a in range(0,w,68):
  dr.line((a,h,a+h*.15,h*.85),d,2)
blue='#2786f2';amber='#ff6339';gold='#febc57'
for name,s,col in [('blg','BLG','#36cef7'),('gen','GEN.G','#dabd7e')]:
 ink(name,1440,1060,'#070c17')
 low='#102a51' if name=='blg' else '#342718'
 accent='#1d4882' if name=='blg' else '#684b22'
 for j in range(0,1440,100):
  dr.polygon([(j,760),(j+820,0),(j+856,0),(j+20,760)],low)
 for j in range(8):
  dr.line((0,122+j*43,432+j*76,0),accent,2)
  dr.line((1440,413+j*67,760+j*110,820),accent,3)
 dr.rectangle((0,0,1440,14),col)
 txt('B R O O K L Y N      /      G R A N D    F I N A L',720,92,822,36,font='arialbd')
 mark(name,720,393,876,463)
 txt(s,720,715,240 if name=='blg' else 327,89,col)
 for j in [0,1]:dr.rectangle((42+980*j,707,416+980*j,711),col)
 dr.rectangle((0,799,1440,809),col)
 dr.rectangle((0,810,1440,1060),'#080c15')
 txt('WORLDS',425,929,554,148)
 crown(841,929,215)
 txt('26',1040,929,149,148)
 txt('0 : 0',1260,929,164,64,col)
 save()
for key,word in [('led','WORLDS'),('bk','BROOKLYN'),('teams','BLG     /     GEN.G')]:
 ink(key,2048,320,'#06102a')
 deco(W,H,'#0d285d','#112249')
 dr.polygon([(0,0),(166,0),(0,148)],blue)
 dr.polygon([(2048,320),(1880,320),(2048,153)],'#748dff')
 if key=='led':
  txt(word,676,159,638,205);crown(1134,158,276);txt('26',1374,159,187,205);txt('N E W  Y O R K',1646,147,267,37);txt('11    /    14    /    26',1646,196,267,26,'#75c9ff')
 elif key=='teams':
  mark('blg',338,162,405,201);txt('BLG',772,159,268,162);txt('/',1014,159,62,171,'#6080cf');txt('GEN.G',1325,159,396,162);mark('gen',1750,157,282,231)
 else:
  crown(287,161,218);txt(word,1024,159,1140,183);crown(1761,161,218)
 save()
for n,team,col in [('poster','BLG',blue),('poster2','GEN.G',gold),('poster3','FINALS','#7ebcff')]:
 ink(n,660,1230,'#090f1f')
 for j in range(8):
  dr.polygon([(0,870+j*42),(660,100+j*42),(660,114+j*42),(0,877+j*42)],'#1b335f')
 dr.rectangle((0,0,660,13),col)
 txt('L E A G U E   O F   L E G E N D S',330,64,522,26,font='arialbd')
 if n=='poster3':crown(330,396,504)
 else:mark('blg' if n=='poster' else 'gen',330,408,539,394)
 txt('WORLDS 26',330,759,582,151);txt(team,330,959,571,178,col)
 txt('B A R C L A Y S    C E N T E R',330,1122,560,33,font='arialbd');txt('BROOKLYN     /     NOV 14     /     2026',330,1182,520,27)
 save()
for name in ['gen','blg','worlds']:
 ink('badge_'+name,960,540,'#050910')
 mark(name,480,270,817,447)
 save()
for n,s in enumerate(['BROOKLYN  MARKET','BOX  OFFICE','GUEST  SERVICES','WILLIAMSBURG  PIZZA','JUNIOR’S','BROOKLYN  FANATICS','WORLDS   /   MERCH','BAR   26','ATLANTIC  TERMINAL','BAGELS  &  DELI','FLATBUSH   COFFEE','AT L A N T I C      C E N T E R','QATAR  AIRWAYS','American Express','TICKETMASTER   PLAZA','BEST BUY','BROOKLYN    •    NY','BARCLAYS  CENTER','DEAN   ST','Flatbush Av','Atlantic Av','6 Av','Pacific St','TARGET','SHAKE SHACK','THE    ATRIUM','←   1 — 9       /       17 — 26   →','GRAND   FINAL','THIS IS OUR WORLD','ORDER   HERE','PICK   UP','TICKETS','GAME   01      /      BO5','BILIBILI   GAMING','GEN.G   ESPORTS']):
 ink('s'+str(n),1024,176,['#0a1115','#13191e','#15151d','#8b1c10','#152b2b','#1c171a','#131825','#40231c','#292930','#704626','#134031','#624038','#5d152e','#035593','#102a53','#123b91','#151620','#162134'][n] if n<18 else ('#005d3b' if n<23 else '#b61d15' if n==23 else '#0c141e'))
 txt(s,512,91,min(len(s)*68,950),83 if len(s)>14 else 108,'#ffe5b8' if n in [0,4,9,10,11] else 'white','georgiab' if n in [0,4,10,12] else 'arialbd' if n not in [6,17,25,27,28,32,33,34] else 'impact')
 save()
ink('mta',1296,246,'#101418')
txt('Atlantic Av–Barclays Ctr',550,62,1034,83,font='arialbd')
for j,v in enumerate('2345BDNQR'):
 x=74+j*115
 dr.ellipse((x-46,113,x+46,205),['#ec1744','#ec1744','#139245','#139245','#fa631b','#fa631b','#ffcd12','#ffcd12','#ffcd12'][j]);txt(v,x,159,49,58,'black' if j>5 else 'white','arialbd')
txt('Subway',1156,158,215,51,font='arialbd');save()
ink('menu',512,352,'#151815')
txt('BROOKLYN   /   NY',250,44,385,38,'#eec77b')
for j,s in enumerate(['Classic burger','Fries & herbs','House special','Craft soda','Lemonade']):
 txt(s.upper(),179,116+48*j,298,25,'white','arialbd');txt(str(17-j*3)+'.00',433,116+48*j,77,24)
save()
for n in range(0,27):
 ink('sec'+str(n),288,215,'#121722'); txt(str(n),144,94,91 if n<10 else 161,132);txt('S E C T I O N',144,187,153,17,font='arialbd');save()

