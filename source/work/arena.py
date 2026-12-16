group('05   SHoP    /    Corten & Oculus')
# north-west approach, continuous threshold
points=[P(0,30),(-82,-8),(-40,-55),(-29,-64),(0,-65),(45,-66),(60,-63),(67,-51),(70,-22),(71,1),(68,25),(60,42),(48,55),(36,59),(-43,59),(-56,58),P(0,-30)]
def cubic(p,a,b,q,t):
 return tuple(.5*(2*y+(-x+z)*t+(2*x-5*y+4*z-w)*t*t+(-x+3*y-3*z+w)*t**3) for x,y,z,w in zip(p,a,b,q))
def sample(L):
 full=[P(0,25)]+L+[P(0,-25)]
 pts=[]
 for j,(p,q) in enumerate(zip(L,L[1:])):
  n=ceil(math.dist(p,q)/1.75)
  pts.extend(cubic(full[j],p,q,full[j+3],i/n) for i in range(n))
 return pts
edge=sample(points)+[P(0,-30+i*1.5) for i in range(40)]
nd=len(edge);start=nd-40
# solid paved concourse with an open central bowl
from mathutils.geometry import tessellate_polygon
def surface(k,bound,hole,z):
 pp=[Vector((*xy(p),z)) for p in bound];qq=[Vector((*xy(p),z)) for p in hole[::-1]]
 pts=pp+qq
 for tri in tessellate_polygon([pp,qq]):face(k,[tuple(pts[i]) for i in tri])
surface('tile',edge,loop(45,36,0),.045)
surface('cement',[(x*1.054,y*1.054) for x,y in edge],edge,.023)
flush('Entry slab   /   datum +0.045')
# curtain wall and structural columns
for i,p in enumerate(edge):
 q=edge[(i+1)%nd];a=delta(p,q);gate=i>=start
 if i%3==0:
  cy('tin',*go(p,0,.46,a),6.3,.23,12.6)
  if i%6==0:bar('steel',(*go(p,0,.59,a),3.4),(*go(p,3.25,.59,a),9.5),.11)
 if gate:
  u=-30+(i-start)*1.5
  wall('clear',p,q,3.5,12)
  PB('steel',.07,u,5.65,.092,.19,11.3)
  for z in [3.49,5.5,7.5,9.5]:PB('tin',.045,u+.75,z,1.52,.13,.096)
  if i-start in [10,11,12,13,23,24,25,26,27]:
   if i-start in [10,13,23,27]:PB('smoke',-.72,u,1.64,.075,1.46,3.2)
  else:
   wall('smoke',p,q,.1,3.41)
   PB('chrome',.21,u+.1,1.41,.045,.06,.74);PB('tin',.08,u+.75,.17,1.5,.2,.25)
  continue
 wall('smoke' if i%9 not in [1,2] else 'glass',p,q,.04,10.9)
 bar('frame',(*p,0),(*p,11),.123)
 for z in [.3,3.62,6.1,8.7]:line('tin',p,q,z,.14,.117)
 if i%6==1 and i<start-5:
  mid=go(p,1,-.22,a);sign(pick(['poster','poster2','poster3']),*mid,3.71,2.61,5.3,a,1.1)
for u in range(-28,30,4):
 PB('pearl',.13,u,3.44,3.94,.2,.066);PB('frame',.16,u,3.9,4,.31,.7)
sign('s14',*P(.36,.5),3.9,8.86,.68,A)
for u in [-21,-14,16,24]:sign('poster' if u<0 else 'poster2',*P(.37,u),6.87,2.8,4.96,A,1.4)
for u in [-49,-21,8,38]:sign('s12' if u<0 else 's25',u,59.46,4.52,8.52,1.11,pi,.63)
sign('s13',-63,-30.4,4.5,8.2,1,-.827,.6)
flush('Atrium   /   stick glazing & open doors')
mat('Membrane','794839',.67,.13,noise=('985941',.27,.023))
def peak(u):
 t=min(1,max(0,(abs(u)-15)/16))
 return 25.7-2.2*(u/31)**2-20.67*(t**2.8)
def outline(i):
 if i>=start:return P(peak(-30+(i-start)*1.5),-30+(i-start)*1.5)
 p=edge[i];t=min(i,start-i)
 a=delta(edge[i-1],edge[(i+1)%nd])
 return go(p,0,-(2+2.9*exp(-t*.11)),a)
can=[outline(i) for i in range(nd)]
def heights(i):
 p=edge[i];q=tau*i/nd;f=max(0,min(1,(min(i,start-i)-1)/19))
 b=9.8+f*(2.6*sin(3*q-.5)+1.4*cos(q))
 return b,b+6.18+f*1.44*cos(4*q),18.8+2.55*sin(3*q+.94),26.8+1.7*sin(q*2+.5)
def outside(i,j,steel=True):
 b,t,c,h=heights(i)
 a=delta(edge[i-1],edge[(i+1)%nd])
 if j<=9:
  p=can[i];z=b+(t-b)*j/9
  a=delta(can[i-1],can[(i+1)%nd])
  off=.36*sin(pi*j/9)-.072*(j-4.5)

 return (*go(p,0,-off+(.0 if steel else .36),a),z)
for i in range(nd):
 j=(i+1)%nd;p=edge[i];q=edge[j]
 for v in [0]:
  end=9
  wall('tint',p,q,10,15.98)
  bar('tin',(*p,10),(*p,15.98),.16)
  for k in range(v,end):
   a,b,c,d=outside(i,k),outside(j,k),outside(j,k+1),outside(i,k+1)
   quad('coal',outside(i,k,False),outside(j,k,False),outside(j,k+1,False),outside(i,k+1,False))
   # shingled fins with open reveals and dark returns
   w=.66 if v==0 else .84
   u0=between(a,b,.018);u1=between(a,b,.982);u2=between(d,c,.982);u3=between(d,c,.018)
   pts=[u0,u1,between(u1,u2,w),between(u0,u3,w)]
   km=pick(rust)
   quad(km,*pts)
   back=[between(pts[r],outside([i,j,j,i][r],k+int(r>=2),False),.8) for r in range(4)]
   quad('shell',pts[0],pts[1],back[1],back[0]);quad('shell',pts[1],pts[2],back[2],back[1])
   quad(km,pts[2],pts[3],back[3],back[2])
  bar('shell',outside(i,v),outside(i,end),.085)
 # Preserve the material sequence of the rest of the arena.
 for unused in range(13):pick(rust)
 if i<start:
  for k in [0,9]:quad('shell',outside(i,k),outside(j,k),(*q,outside(j,k)[2]),(*p,outside(i,k)[2]))
flush('Weathering steel   /   open rainscreen cassettes')
# Cantilever soffit from parametric opening
def cut(u,side):
 return 12.05+side*8.09*max(0,1-(u/16.5)**2)**.36
for j in range(120):
 a=j*.5-30;b=a+.5
 for z in [9.8,15.98]:
  for t in [-1,1]:
   def S(u):return P(0 if t<0 else peak(u)+(.33 if z<12 else -.32),u,z)
   def R(u):return P(cut(u,t) if abs(u)<16.51 else min(12.05,peak(u)-.6),u,z)
   quad('frame' if z<12 else 'Membrane',S(a),S(b),R(b),R(a))
   if z<12 and j%2==0:bar('coal',S(a),R(a),.065)
 if j%4==0:
  for d in [1.56,min(peak(a)-1.75,22.6)]:cy('pearl',*P(d,a),9.763,.105,.035)
for i in range(128):
 def oval(j,z):
  t=tau*j/128
  return P(12.05+8.09*copysign(abs(cos(t))**.72,cos(t)),16.5*sin(t),z)
 a=oval(i,9.8);b=oval(i+1,9.8);c=oval(i+1,15.98);d=oval(i,15.98)
 quad('truss',a,b,c,d)
 x=oval(i,12.7);y=oval(i+1,12.7)
 # UV increases in reading direction on the inner face
 def inward(pt):return between(pt,P(12.05,0,pt[2]),.013)
 tile(['led','teams','bk','led'][i//32],inward(y),inward(x),12.82,5.4,1-(i%32+1)/32,1-(i%32)/32,2.6)
 for z in [9.82,15.92,10.02]:bar('steel' if z!=10.02 else 'letter',oval(i,z),oval(i+1,z),.091)
for idx,u in [(0,30),(start,-30)]:
 # Close the tapered ends of the cantilever at the podium shoulders.
 pt=P(0,u,15.98)
 face('Membrane',[pt,P(peak(u)-.32,u,15.98),outside(idx,9)])
 face('frame',[P(0,u,9.8),P(peak(u)+.33,u,9.8),outside(idx,0)])
 for j in range(9):
  a=P(peak(u)+.33-.65*j/9,u,9.8+6.18*j/9)
  b=P(peak(u)+.33-.65*(j+1)/9,u,9.8+6.18*(j+1)/9)
  quad('shell',a,b,outside(idx,j+1),outside(idx,j))
flush('Oculus    /    inward media ribbon & soffit')
# daylight-blue canopy identity; independent of house LEDs
mat('Barclays blue','0085ee',.27,.24,.385)
for j,ch in enumerate('BARCLAYS CENTER'):
 if ch==' ':continue
 u=-10.52+j*1.73
 o=text3(ch,P(peak(u)+.67,u,12.94),1.55 if ch not in 'LT' else 1.37,1.93,A,'Barclays blue',False,depth=.13)
for s in [-1,1]:
 def logo(u,h):return P(peak(-14.64+s*u)+.65,-14.64+s*u,12.88+h)
 face('Barclays blue',[logo(x,z) for x,z in [(0,1.47),(.23,1.51),(.42,1.35),(.5,1.02),(1.22,1.2),(1.69,1.05),(1.49,.5),(1.24,.04),(.9,-.64),(.59,-.29),(.82,-1.07),(.32,-1.4),(0,-1.6)]])
flush('Barclays    /    blue eagle')
script('crown')
group('06   ATRIUM    /    Concessions & guest services')
# circulation ring ceiling
surface('matte',edge,loop(49,40,0),11.63)
for j in range(6):
 pp=loop(50+j*2.6,41+j*2.6,6.61,96)
 for i,p in enumerate(pp):
  if p[0]<-39 and p[1]>0:continue
  bar('tin',pp[i-1],p,.12)
  if j in [0,4] and i%2:bar('pearl',between(pp[i-1],p,.05),between(pp[i-1],p,.93),.087)
  if j==3 and i%3==0:cy('tin',*xy(p),3.9,.27,7.75)
# stands face inward
def shop(p,a,k,sz=8.1):
 def B(k,x,y,z,w,d,h):box(k,*go(p,x,y,a),z,w,d,h,a)
 B('woodgrain',0,2.5,2.16,sz,.17,4.32)
 for s in [-1,1]:B('tin',s*(sz/2-.11),1.21,2.18,.23,2.63,4.36)
 B('truss',0,1.21,3.84,sz,3.1,1.05);B('pearl',0,-.38,3.31,sz-.14,.08,.05)
 sign(k,*go(p,0,-.371,a),3.86,sz-.5,.85,a,1.18)
 B('woodgrain',0,.35,.52,sz-.18,.79,1);B('steel',0,.32,1.09,sz,.94,.13)
 for i in range(-3,4):
  for j in range(4):B('brass',i+j*.22-.31,-.06,.56,.027,.04,.89)
  if k in ['s6','s5']:
   B('tin',i,2.34,2.06,.063,.2,1.77)
   c=pick(['chalk','black','blue','chalk']);B(c,i,2.17,2.18,.53,.11,.73);B(c,i,2.17,2.41,.82,.11,.24)
   sign('poster3',*go(p,i,2.08,a),2.17,.22,.34,a,.38)
  elif k not in ['s1','s2']:
   if i in [-2,0,2]:sign('menu',*go(p,i,2.21,a),2.43,1.91,1.39,a,1.76)
   for j in range(4):cy(pick(['red','brass','teal','chalk']),*go(p,i-.3+j*.18,.27,a),1.31,.063,.32)
  elif i in [-2,0,2]:B('clear',i,0,2.28,1.96,.086,2.11);B('steel',i+.97,0,2.3,.052,.084,2.07)
 for i in [-2.3,0,2.3]:
  B('frame',i,.39,1.32,.3,.24,.26);B('glass',i,.29,1.56,.56,.09,.31)
 light(k,(*go(p,0,.69,a),3.15),266,'ffd2a3',3,(*go(p,0,0,a),0))
flush('Utility ring    /    ceiling battens')
for d in [-9,-19]:
 for s in [-1,1]:shop(P(d,s*19),A+(pi/2 if s<0 else -pi/2),('s1' if d==-9 else 's2') if s<0 else ('s6' if d==-9 else 's5'),8.8)
for j in range(24):
 t=tau*j/24;p=loop(55,47,0,24)[j]
 if p[0]<-27 and p[1]>-9:continue
 shop(p,t-pi/2,['s0','s3','s4','s5','s7','s6'][j%6])
flush('Food, box office & apparel   /   counters & menus')
# entry halo, inward-facing suspended 180° screen
def atr(j):return P(-9-12*sin(pi*j/64),-16*cos(pi*j/64))
for i in range(64):
 p,q=atr(i),atr(i+1)
 tile(['led','teams','bk','led'][i//16],p,q,6.81,3.12,(i%16)/16,(i%16+1)/16,2.1)
 for zz in [5.2,8.42]:line('tin',p,q,zz,.25,.18)
 if i%4==0:cy('steel',*p,9.98,.05,3.2)
for j in range(155):
 u=U(-11,11);d=U(-17,-6);z=U(7.6,10.4)+.53*sin(u*.64)
 a=U(0,tau);w=U(.24,1.17);p=P(d,u)
 box(pick(['chrome','chalkwall','tin','lit','steel','letter']),*p,z,w,w*.59,.039,a);cy('steel',*p,(z+11.61)/2,.01,11.61-z,5)
for d in [-3,-8,-16,-27,-33]:
 for u in [-12,0,12]:
  if d in [-3,-8] and not u:continue
  PB('pearl',d,u,7.55,5,.114,.09);PB('tin',d,u,7.69,5,.19,.2)
  light('Atrium',P(d,u,7.4),520,'ffe0c1',4)
for u in [-14,-9,-4,1,6,11,15]:
 for d in [-2.7,-5.4]:
  cy('steel',*P(d,u),.58,.056,1.16);cy('steel',*P(d,u),.12,.21,.12)
 bar('frame',P(-2.7,u,1),P(-5.4,u,1),.065)
for u in [-13.6,13.6]:
 PB('frame',-16,u,2,2.12,.49,4)
 sign('poster2' if u<0 else 'poster',*P(-15.73,u),2.08,1.95,3.72,A)
for i,p in enumerate(loop(51.5,42.4,5.32,32)):
 if p[0]<-30 and p[1]>0:continue
 light('Concourse • pool',p,480,'ffd1a0',3.2)
for s in [1,-1]:light('Oculus downwash',P(12,s*11,11),1540,'b1d8ff',6)
flush('Kinetic canopy study   /   180° display')

