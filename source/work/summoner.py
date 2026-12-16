# Hand-built silverwork. Local z references the base of the trophy.
group('08B   SUMMONER’S CUP    /    Silverwork')
mat('Rhodium','cdd9e7',.118,.972)
mat('Edge silver','f4faff',.088,.9)
mat('Recess','222b41',.23,.85)
mat('Sapphire','02176d',.088,.52,.31)
mat('Blue fire','0763e9',.119,.45,.58)
mat('Niello','495673',.21,.9)
mat('Platinum','a5b9d0',.178,.94)
rs='Rhodium';ed='Edge silver';ox='Recess';pt='Platinum'
cy('truss',0,0,Z+.059,.636,.079,8,.612)
cy('mirror',0,0,Z+.602,.586,1.05,8,.504)
cy('frame',0,0,Z+1.16,.509,.103,8,.476)
cy('letter',0,0,Z+1.22,.467,.016,64)
cy(ox,0,0,Z+1.245,.458,.036,64)
for i in range(8):
 t=(i+.5)*tau/8
 sign('badge_worlds',.51*cos(t),.51*sin(t),Z+.71,.355,.204,t+pi/2,1.02)
 bar(pt,(.587*cos(i*pi/4),.587*sin(i*pi/4),Z+.1),(.503*cos(i*pi/4),.503*sin(i*pi/4),Z+1.145),.012)
flush('00   Eight-sided plinth   /   Worlds',.005)
baseZ=Z+1.264
def rad(a,r,z):return (r*cos(a),r*sin(a),baseZ+z)
def rt(a,r,t,z):return (*go((0,0),r,t,a),baseZ+z)
def lathe(k,sections,N=120):
 for (z,r),(zz,rr) in zip(sections,sections[1:]):
  ring(k,circ(0,0,baseZ+z,r,N),circ(0,0,baseZ+zz,rr,N))
def wire(k,seq,r):
 prev=None
 for i,p in enumerate(seq):
  tangent=(Vector(seq[min(len(seq)-1,i+1)])-Vector(seq[max(i-1,0)])).normalized()
  u=tangent.cross(Vector((0,0,1)))
  if u.length<.025:u=tangent.cross(Vector((0,1,0)))
  u.normalize();v=tangent.cross(u)
  R=(r(i/(len(seq)-1)) if callable(r) else r)
  row=[tuple(Vector(p)+R*(cos(j*pi/4)*u+sin(j*pi/4)*v)) for j in range(8)]
  if prev:ring(k,prev,row)
  prev=row
def roll(z,R,r,k=ed):
 lathe(k,[(z+r*sin(t*tau/10),R+r*cos(t*tau/10)) for t in range(11)])
def stone(a,r,z,w,b,n=8):
 for k,R,W,B,depth in [(ox,r,w*1.36,b*1.32,.009),(ed,r+.006,w*1.23,b*1.2,.009),('Niello',r+.012,w*1.09,b*1.09,.007)]:
  def rim0(rr,f):return [rt(a,rr,W*cos(j*tau/n)*f,z+B*sin(j*tau/n)*f) for j in range(n)]
  solid(k,rim0(R,1),rim0(R+depth,.93))
 e=[rt(a,r+.019,w*cos(j*tau/n),z+b*sin(j*tau/n)) for j in range(n)]
 f=[rt(a,r+.03,w*.65*cos((j+.5)*tau/n),z+b*.65*sin((j+.5)*tau/n)) for j in range(n)]
 for j in range(n):
  face(['Blue fire','Sapphire','Sapphire','Lapis'][j%4],[e[j-1],e[j],f[j-1]])
  face(['Sapphire','Blue fire','Lapis'][j%3],[f[j-1],f[j],e[j]])
 face('Sapphire',f)
# Wide foot, incised stepped collars, engraved double waist
lathe(rs,[(0,.002),(0,.207),(.008,.212),(.019,.214),(.027,.211),(.035,.195),(.051,.191),(.115,.165),(.14,.153),(.153,.147),(.175,.121),(.182,.111),(.19,.115),(.206,.113),(.219,.1),(.227,.111),(.244,.103),(.258,.083),(.273,.078),(.298,.091),(.31,.087),(.35,.059),(.382,.049),(.418,.042),(.457,.044),(.475,.059),(.487,.081),(.499,.084),(.509,.091),(.526,.111),(.55,.116)])
for z,r,w in [(.009,.21,.004),(.029,.204,.005),(.143,.151,.004),(.181,.115,.006),(.211,.112,.004),(.229,.106,.005),(.267,.083,.005),(.303,.09,.005),(.377,.054,.003),(.426,.044,.002),(.483,.079,.006),(.5,.088,.004),(.52,.104,.004)]:
 roll(z,r,w)
for z,r,h in [(.038,.196,.006),(.156,.147,.023),(.194,.114,.008),(.25,.101,.009),(.317,.084,.015),(.47,.059,.005)]:lathe(ox,[(z,r),(z+h,r-.005)])
for j in range(12):
 a=tau*j/12
 wire(ed,[rad(a+t*.024,.089-.043*sin(t*pi/30),.31+.011*t) for t in range(16)],lambda q:.002+.004*sin(q*pi))
 if j%2==0:stone(a,.097,.248,.012,.011,6)
for j in range(6):
 a=tau*j/6
 for s in [1,-1]:
  spiral=[]
  for l in range(42):
   t=l/41;ang=t*pi*1.86-.33
   u=s*(.026+(.055-.034*t)*cos(ang));z=.083+(.07-.038*t)*sin(ang)
   spiral.append(rt(a,.2-.353*(z-.03)-1.7*u*u,u,z))
  wire(rs,spiral,lambda q:.004+.009*(1-q))
  wire(ed,[rt(a,.191-.035*t/19,s*(.083-.079*t/19),.034+.107*t/19) for t in range(20)],.004)
 stone(a,.175,.095,.014,.018,8)
for j in range(84):
 a=j*tau/84
 bar(ed,rad(a,.116,.188),rad(a+.024,.114,.199),.0025)
flush('01   Foot   /   silver scrolls and twisted stem')
# Recessed double-walled chalice, rolled rim, radial spines
lathe('Niello',[(.524,.104),(.551,.134),(.607,.177),(.685,.198),(.773,.214),(.861,.219),(.892,.218)])
lathe(rs,[(.887,.219),(.897,.22),(.907,.212),(.904,.201),(.853,.199),(.775,.192),(.682,.176),(.613,.141),(.571,.082),(.557,.001)])
for z,r in [(.552,.134),(.695,.204),(.811,.217),(.873,.22),(.895,.22)]:roll(z,r,.005)
for j in range(6):
 a=tau*j/6
 for s in [-1,1]:
  def blade(spec):
   poly0=[rad(a+s*angle,r,z) for angle,r,z in spec]
   mid=[rad(a+s*angle,r+.022,z) for angle,r,z in spec]
   for i in range(len(mid)):quad(pt,poly0[i-1],poly0[i],mid[i],mid[i-1])
   cen=tuple(sum(p[t] for p in mid)/len(mid) for t in range(3))
   c=(*go(cen,.027,0,a),cen[2])
   for k in range(len(mid)):
    face([ed,rs,pt,rs,'Niello',rs][k%6],[mid[k-1],mid[k],c])
    bar(ed,mid[k-1],mid[k],.004)
  blade([(.026,.117,.53),(.077,.166,.583),(.376,.217,.696),(.473,.216,.82),(.482,.233,.956),(.29,.217,.85),(.193,.197,.663)])
  blade([(.006,.161,.575),(.14,.189,.625),(.363,.229,.714),(.433,.219,.774),(.309,.208,.66),(.104,.158,.551)])
  blade([(.005,.203,.783),(.111,.216,.817),(.21,.216,.882),(.113,.218,.919),(.011,.225,.929)])
  wire(ed,[rad(a+s*(.024+.35*t/20),.117+.121*sin(t*pi/46),.515+.318*t/20) for t in range(21)],.005)
  wire(rs,[rad(a+s*(.1+.187*sin(t*pi/21)),.202+.035*sin(t*pi/34),.729+t*.0085) for t in range(22)],.009)
 stone(a,.218,.742,.039,.04,6)
 stone(a,.233,.906,.028,.028,12)
 # central armor and interlocked lancets beneath the upper stone
 for s in [-1,1]:
  wire(pt,[rt(a,.225+.012*sin(t*pi/12),s*(.067-.048*t/14),.877-.006*t) for t in range(15)],.009)
  wire(ed,[rt(a,.228+.008*sin(t*pi/12),s*(.043-.038*t/14),.888-.006*t) for t in range(15)],.004)
  wire(pt,[rad(a+s*(.049+.347*t/20),.175+.053*sin(t*pi/40),.584+.0043*t+.011*sin(t*pi/20)) for t in range(21)],.011)
  wire(ed,[rad(a+s*(.041+.36*t/20),.178+.056*sin(t*pi/40),.59+.0047*t+.01*sin(t*pi/20)) for t in range(21)],.0042)
 stone(a,.17,.607,.012,.012,6)
 # raised circlets above blue hex shield
 for idx in range(3):
  wire(pt if idx==1 else ed,[rt(a,.23+idx*.006,(.046+idx*.005)*cos(t*pi/30),.904+(.047+idx*.004)*sin(t*pi/30)) for t in range(61)],.0036)
 for s in [-1,1]:
  wire(ed,[rt(a,.202+.022*sin(t*pi/18),s*(.086-.081*t/20),.684-.049*t/20) for t in range(21)],.006)
flush('02   Cup   /   ridged fins, inset jewels and bowl')
for j in range(4):
 a=tau*(j+.28)/4
 light('Silver key',rad(a,1.23,.88),[13,7,10,9][j],['fff4ee','b1d6ff','a0cbff','ffdba6'][j],.83,rad(a,.02,.65))
light('Crown catch',(.16,-.17,baseZ+1.35),6,'ccdeff',.38,(0,0,baseZ+.9))
group('08   WORLDS 26    /    Island & LED')
