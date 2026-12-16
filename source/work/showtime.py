group('08   WORLDS 26    /    Island & LED')
Z=-7.39
# Plan of the island. All four stair landings meet the rim at deck level.
RX,RY=10.95,7.46
mat('Porcelain LED','a3cdff',.21,.04,10)
mat('Perimeter LED','689fff',.27,.12,16)
mat('Lapis','172c5a',.24,.63)
mat('Inner silk','11182d',.56,.18,noise=('1b2341',4,.002))
def ellipse(xr,yr,z,n=224):return circ(0,0,z,xr,n,b=yr)
def rim(k,d,z,w,h):
 lr=[ellipse(RX-d-u,RY-d-u,z+t) for u,t in [(0,-h/2),(0,h/2),(w,h/2),(w,-h/2)]]
 for j in range(4):ring(k,lr[j-1],lr[j])
solid('truss',ellipse(RX-.17,RY-.17,-9.205),ellipse(RX-.17,RY-.17,Z-.04))
solid('mirror',ellipse(RX,RY,Z-.057),ellipse(RX,RY,Z+.009))
rim('steel',0,Z-.058,.26,.129)
for d,k,w in [(.02,'ice',.037),(.225,'chrome',.049),(.86,'electric',.16),(1.08,'Porcelain LED',.025),(1.24,'tin',.047),(1.57,'letter',.035)]:
 rim(k,d,Z+.021,w,.017)
for d in [.225,.81,1.16]:rim('tin',.16,Z-d,.1,.051)
for r in (1.08,1.19,1.47):tor('chrome' if r!=1.19 else 'letter',0,0,Z+.019,r,.028,.014)
for j in range(144):
 t=tau*j/144;x,y=RX*cos(t),RY*sin(t);a=atan2(RY*cos(t),-RX*sin(t))
 bar('tin',((RX-.28)*cos(t),(RY-.28)*sin(t),Z+.017),((RX-1.55)*cos(t),(RY-1.55)*sin(t),Z+.017),.014,.015)
 if abs(x)<1.86 or abs(y)<1.77:continue
 box('frame',x,y,Z+.098,.301,.271,.18,a)
 box('steel',x,y,Z+.189,.313,.246,.023,a)
 box('ice' if j%3 else 'electric',x,y,Z+.21,.232,.145,.022,a)
 box('Lapis',(RX-.142)*cos(t),(RY-.142)*sin(t),Z-.79,.203,.127,1.31,a)
for j in [0,2]:
 a=j*pi/2;R=RX
 for i in range(11):
  rise=(9.205+Z)*(i+1)/11;d=R-.161+(10.5-i)*.328
  box('frame',*go((0,0),d,0,a),-9.205+rise/2,.33,3.26,rise,a)
  box('steel',*go((0,0),d+.149,0,a),-9.205+rise,.051,3.267,.029,a)
  box('letter',*go((0,0),d+.17,0,a),-9.205+rise-.022,.011,3.17,.025,a)
  for s in [-1,1]:box('ice',*go((0,0),d,1.635*s,a),-9.205+rise-.021,.298,.025,.036,a)
flush('01   Oval island    /    21.90 × 14.92 m   •   axial stairs')
# Compact crew egress. Outer bounds of the entire assembly straddle x=0.
# Local +X is uphill. A half turn swaps sides and reverses descent.
AUX_TREAD=.26
AUX_N=9
AUX_WIDTH=1.06
AUX_LANDING=1.04
AUX_END=(AUX_TREAD*AUX_N+AUX_LANDING)/2
AUX_TOP=AUX_END-AUX_LANDING
AUX_IN=RY+.045
AUX_OUT=AUX_IN+AUX_WIDTH
AUX_C=(AUX_IN+AUX_OUT)/2
for side in (-1,1):
 def sidept(x,y):return (-x*side,y*side)
 def SB(k,x,y,z,w,d,h):box(k,*sidept(x,y),z,w,d,h)
 # short flush landing with the inner edge trimmed to meet the oval
 n=20
 for j in range(n):
  x=AUX_TOP+AUX_LANDING*(j+.5)/n
  y0=RY*sqrt(1-(x/RX)**2)-.038
  SB('frame',x,(y0+AUX_OUT)/2,(-9.205+Z)/2,AUX_LANDING/n+.0002,AUX_OUT-y0,9.205+Z)
  SB('tin',x,(y0+AUX_OUT)/2,Z+.004,AUX_LANDING/n,AUX_OUT-y0,.01)
 SB('steel',(AUX_TOP+AUX_END)*.5,AUX_OUT,Z-.019,AUX_LANDING,.024,.05)
 SB('letter',AUX_END-.008,AUX_C,Z-.003,.018,AUX_WIDTH,.016)
 for i in range(AUX_N):
  x=AUX_TOP-(i+.5)*AUX_TREAD
  rise=(9.205+Z)*(AUX_N-i)/(AUX_N+1)
  z=-9.205+rise
  SB('frame',x,AUX_C,-9.205+rise*.5,AUX_TREAD,AUX_WIDTH,rise)
  SB('truss',x,AUX_C,z-.015,AUX_TREAD-.002,AUX_WIDTH+.001,.03)
  SB('letter',x-AUX_TREAD*.5+.006,AUX_C,z-.007,.016,AUX_WIDTH-.036,.017)
  for s in (-1,1):SB('steel',x,AUX_C+s*(AUX_WIDTH-.017)/2,z-.017,AUX_TREAD,.017,.028)
 ob_aux=flush('01B   South   /   compact crew stair' if side<0 else '01C   North   /   compact crew stair')
 ob_aux['clear width']=AUX_WIDTH;ob_aux['run with landing']=2*AUX_END
 ob_aux['direction down']='West' if side<0 else 'East'
# Continuous, superelliptical drape. LED diffusers share the same two elevations on every return.
ZLED=-7.65
def fencePoint(i,w,z):
 a=i*tau/304
 return ((22.92+w)*copysign(abs(cos(a))**.74,cos(a)),(14.07+w)*copysign(abs(sin(a))**.74,sin(a)),z)
def guard(i):
 for k,w,b,h in [('Inner silk',.004,-9.209,ZLED-.08),('truss',.273,-9.207,ZLED+.072),('Perimeter LED',-.024,ZLED-.078,ZLED+.079),('Porcelain LED',-.03,ZLED-.012,ZLED+.046),('letter',.284,ZLED-.031,ZLED+.054),('tin',-.012,-9.198,-9.11)]:
  quad(k,fencePoint(i,w,b),fencePoint(i+1,w,b),fencePoint(i+1,w,h),fencePoint(i,w,h))
 for z,k in [(ZLED+.08,'ice'),(ZLED-.089,'truss')]:
  quad(k,fencePoint(i,-.025,z),fencePoint(i+1,-.025,z),fencePoint(i+1,.282,z),fencePoint(i,.282,z))
 if i%4==0:cy('frame',*xy(fencePoint(i,.105,0)),-8.48,.088,1.39)
 # inward drape seam
 if i%3==0:cy('frame',*xy(fencePoint(i,-.009,0)),-8.49,.014,1.28,6)
# Fixed opening aligned to performers' tunnel. The rails turn back at the two ends.
for i in range(304):
 if not 148<=i<156:guard(i)
for i in (148,156):
 quad('truss',fencePoint(i,0,-9.2),fencePoint(i,.27,-9.2),fencePoint(i,.27,ZLED),fencePoint(i,0,ZLED))
flush('02   Enclosure   /   level perimeter with west stage access')
script('event_endzones')
group('08   WORLDS 26    /    Island & LED')
for i in range(24):
 a=tau*i/24
 light('LED bounce',fencePoint(i*304/24,-.41,-7.64),126,'659bff',2.36,fencePoint(i*304/24,-2,-9.16))
flush('Perimeter fixtures')
for s in [-1,1]:
 # 5 stations per arc, facing upstage centre
 for j in range(-2,3):
  t=pi/2*s+j*.335
  def pos(r,u=0):return go((0,0),r,u,t)
  def B(k,r,u,z,w,d,h,a=0):box(k,*pos(r,u),Z+z,w,d,h,t+pi/2+a)
  B('coal',3.89,0,.476,1.48,1.08,.91)
  B('mirror',3.89,0,.989,1.53,1.23,.097)
  B('electric' if s==1 else 'pearl',4.465,0,.87,1.4,.103,.042)
  sign('badge_blg' if s==1 else 'badge_gen',*pos(4.464),Z+.47,.828,.47,t+pi/2,2.35)
  B('black',3.76,0,1.22,.081,.091,.39)
  B('frame',3.76,0,1.52,.779,.072,.461)
  sign('blg' if s==1 else 'gen',*pos(3.807),Z+1.51,.723,.412,t+pi/2,1.31)
  B('steel',4.19,.035,1.06,.51,.191,.03)
  for m in range(-5,6):
   for l in range(3):B('frame',4.14+l*.047,m*.042,1.08,.036,.033,.012)
  B('coal',4.24,-.37,1.075,.1,.13,.051);B('tint',3.9,.575,1.31,.27,.61,.56)
  B('letter',4.21,.58,1.33,.112,.013,.035)
  B('seat',4.99,0,.51,.61,.61,.13);B('frame',5.29,0,1.05,.627,.154,1.18);B('coal',5.32,0,1.58,.439,.18,.27)
  for u in [-.301,.301]:
   B('steel',4.99,u,.72,.051,.31,.057);B('brass',5.367,u,1.13,.028,.058,.94)
   B('frame',4.99,u,.604,.046,.06,.23)
  cy('steel',*pos(5),Z+.23,.072,.42)
  for ii in range(5):bar('frame',(*pos(5),Z+.155),(*go(pos(5),.35,0,t+ii*tau/5),Z+.084),.055)
  sign('poster3',*pos(5.39),Z+1.29,.216,.336,t+pi/2,.82)
flush('BLG   ×   GEN.G   /   ten stations',.009)
script('summoner')
# split curved screen system
for i in range(8):
 a=i*pi/4
 r=9.16
 for j in range(12):
  def at(u,f=r):return f*cos(a+.015+u*(pi/4-.03)/12),f*sin(a+.015+u*(pi/4-.03)/12)
  p=at(j);q=at(j+1)
  tile('blg' if i%2 else 'gen',p,q,1.79,5.82,j/12,(j+1)/12,1.64)
  wall('coal',at(j,9.04),at(j+1,9.04),-1.36,4.86)
  for z in [-1.31,4.84]:line('tin',p,q,z,.32,.18)
  if j in [0,11]:
   v=at(0 if not j else 12)
   cy('truss',*v,1.77,.19,6.19,8);cy('electric' if i%2 else 'ice',v[0]*1.022,v[1]*1.022,1.77,.044,5.91,6)
   cy('truss',*v,14.56,.041,19.61,6)
 for j in [0,1]:
  u=a+j*.19
  for h in range(7):
   box('coal',10.6*cos(u),10.6*sin(u),9+h*.48,.81,.52,.44,u+pi/2)
tor('matte',0,0,-1.33,9.27,.48,.2)
cy('glass',0,0,-1.27,9,.12,72)
for r in [8.78]:tor('letter',0,0,-1.37,r,.055,.051)
flush('Octagon    /    split suspended broadcast halo')
group('09   PRODUCTION    /    Rigging & wash')
for j in range(32):
 a=tau*j/32
 def m(r,h,t=a):return (r*cos(t),r*sin(t),h)
 for r in [13.5,24.5]:
  for z in [16,16.69]:bar('truss',m(r,z),m(r,z,a+tau/32),.18)
  for l in range(5):bar('tin',m(r,16+.69*(l%2),a+l*tau/160),m(r,16+.69*(1-l%2),a+(l+1)*tau/160),.091)
  if j%2==0:bar('truss',m(r,16.69),m(r,25.6),.047)
  for i in range(3):
   b=a+i*.055
   cy('coal',*m(r,15.65,b),.313,.556,8)
   cy(pick(['ice','arc','electric','iris','letter']),*m(r,15.338,b),.206,.057,8)
 x,y,c=m(27,14)
 if j%2==0:
  light('Moving spot',m(23,15),50000,'245dff' if j%4 else '3361ff',.45,m(30,-6), 'SPOT',53)
  light('Upper wash',m(26,14),6900,'4165ff' if j%6 else '2b5fc3',1.6,m(49,15),'SPOT',68)
  light('Side bounce',m(2,4),1130,'71aaff' if j%4==0 else 'a9cdff',3,m(6,-6.41))
 if j%4==0:
  light('Pool',m(14,14),16800,'6c9cff',.71,m(10,-8.8),'SPOT',36)
  light('Keys',m(8,-1.62),1195,'b0d4ff',1.8,m(4,-7),'SPOT',51)
for j in range(20):
 t=tau*j/20
 x=36*cos(t);y=27*sin(t)
 light('Ultramarine',(x,y,3.12),630,'234bff' if j%3 else '495fff',4,(x,y,-4.1))
for s in [1,-1]:
 light('Near court',(s*15,0,2.7),2650,'457aff',5,(s*15,0,-9))
 light('Side desk',(0,s*6,-2),410,'afceff',3,(0,s*5,-6))
light('Trophy',(.2,0,-2),170,'ffeddd',1,(0,0,-6.18),'SPOT',46)
flush('Show trusses   /   fixtures')

