group('03   FLATBUSH    /    Traffic & streetscape')
script('people')
def vehicle(p,a,bus=False):
 if not bus:
  if hypot(p[0]+154,p[1]-22)<19:return
  if hypot(*p)<225:sedan(p,a);return
 k=pick(['yellow','white','car','coal','stone','red','tin','yellow','white']);z=-.14
 def b(k,x,y,h,w,d,t):box(k,*go(p,x,y,a),z+h,w,d,t,a)
 if bus:
  b('chalk',0,0,1.8,10,2.4,2.82);b('blue',0,0,.92,10.06,2.44,.39);b('glass',0,0,2.14,10.1,2.47,1.4)
  for x in range(-5,6):b('frame',x,0,2.14,.072,2.49,1.42)
  b('white',-1,0,3.29,4.4,1.9,.3);b('signal',5.08,0,2.97,.1,1.93,.24)
 else:
  b(k,0,0,.62,4.47,1.9,.81);b('frame',0,0,.31,4.53,1.93,.13)
  def layer(x,w,h,d):return [(*go(p,x+i*w,j*d,a),h+z) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
  ring('glass',layer(-.16,1.65,1,.897),layer(-.27,1,1.56,.73))
  b(k,-.27,0,1.56,2.05,1.52,.095);b('frame',-.22,0,1.28,.11,1.66,.57)
  if k=='yellow':b('lit',-.25,0,1.78,.89,.31,.36)
  b('black',2.25,0,.61,.11,1.09,.38);b('yellow',-2.25,0,.61,.08,.5,.22)
 for s in (-1,1):
  b('pearl',5.09 if bus else 2.247,s*.704,.78,.054,.38,.16)
  b('lava',-5.09 if bus else -2.249,s*.704,.79,.065,.39,.19)
  for t in (-1,1):
   def tire(k,r,y):
    def end(d):return [(*go(p,t*(3.3 if bus else 1.42)+r*cos(u*pi/8),s*d,a),.36+z+r*sin(u*pi/8)) for u in range(16)]
    solid(k,end(y-.11),end(y))
   tire('rubber',.36,1.26 if bus else .99);tire('steel',.21,1.28 if bus else 1.01)
def lamp(p,a,traffic=False):
 if p[0]<-122 and p[1]<56 and p[0]>-176 and p[1]>6:return
 cy('tin',*p,.55,.21,1.2);cy('steel',*p,4.7,.104,9.4,10,.074)
 if traffic:
  bar('tin',(*p,6.5),(*go(p,6,0,a),6.5),.13)
  bar('tin',(*p,7.8),(*go(p,5,0,a),6.5),.065)
  for x in (2,5.6):
   box('yellow',*go(p,x,0,a),5.86,.46,.4,1.24,a)
   for u in [-1,1]:
    box('coal',*go(p,x,u*.22,a),5.86,.42,.08,1.21,a)
    for j in range(3):box(['lava','coal','mint'][j],*go(p,x,u*.274,a),6.23-j*.36,.235,.05,.23,a)
  sign('s19' if abs(a)>.5 else 's20',*go(p,1.75,0,a),7.07,3.4,.63,a,.17)
  box('yellow',*p,2.97,.54,.61,.72,a);box('black',*go(p,0,-.33,a),2.97,.49,.09,.63,a);box('tango',*go(p,0,-.39,a),2.97,.21,.04,.3,a)
 else:
  for j in range(9):
   def e(t):return (*go(p,2.7*(1-cos(t*pi/18)),0,a),8.9+2.5*sin(t*pi/18))
   bar('steel',e(j),e(j+1),.107)
  box('tin',*e(9),1.15,.44,.18,a);box('pearl',*go(p,2.7,0,a),11.29,.88,.34,.06,a)
  sign(pick(['poster','poster2','poster3']),*go(p,.53,0,a),6.52,.98,2.16,a,.3)
for name,w,pts,lanes in roads:
 if min(hypot(*v) for v in pts)>410:continue
 for p,q in zip(pts,pts[1:]):
  d=math.dist(p,q);a=delta(p,q);n=lanes or max(2,round(w/3.4));n=max(2,min(n,7))
  if d<24:continue
  for l in range(1,n):
   off=-w/2+l*w/n
   if l==n//2 and n>=4 and not (name=='ATLANTIC AVE' and p[0]>-100):
    for s in [-.105,.105]:line('yellow',go(p,9,off+s,a),go(p,d-9,off+s,a),-.13,.102)
   else:
    for j in range(11,int(d-9),7):line('chalk',go(p,j,off,a),go(p,j+2.8,off,a),-.132,.113)
  for j in [10,d-10]:
   if name=='PACIFIC ST' and p[0]<0 and j>11:continue
   for l in range(round(w/1.2)):
    off=-w/2+.63+l*1.2
    box('chalk',*go(p,j,off,a),-.127,3.7,.51,.012,a)
   line('chalk',go(p,j+(3 if j==10 else -3),-w*.46,a),go(p,j+(3 if j==10 else -3),w*.46,a),-.13,.23)
  if d>35:
   for j in range(16,int(d-15),34):
    off=w/2+1.4
    if name=='ATLANTIC AVE' and p[0]>-100:off=off if p[1]>80 else -off
    if math.dist(go(p,j,off,a),(-122,24))<21:continue
   lamp(go(p,j,off,a),a-.5*pi*(1 if off>0 else -1),j==16 and d>76)
  for l in range(n):
   off=-w/2+(l+.5)*w/n
   for j in range(19,int(d-16),13 if l%3 else 18):
    c=go(p,j+U(-3,3),off,a)
    if rnd()<.49 and math.dist(c,(-150,36))>12:vehicle(c,a+(pi if l>=n//2 else 0),n>=5 and l==1 and j==19)
 if len(faces)>45000:flush('Vehicles   /   NYC yellow cabs')
flush('Signal heads   /   road markings   /   traffic')
# deciduous street trees
def tree(p):
 cy('bark',*p,1.75,.185,3.5,8,.098)
 box('soil',*p,.014,1.46,1.46,.052)
 for j in range(8):
  a=j*2.4;end=(*go(p,U(.69,2.5),0,a),U(4.1,7.5));b=(*p,U(2,3.4));bar('bark',b,end,.083)
  for i in range(4):
   q=(*go(end,U(.5,1.4),0,a+U(-1.8,1.8)),end[2]+U(.1,1.3));bar('bark',between(b,end,.65),q,.04)
   for l in range(14):
    x,y=go(q,U(0,1.22),0,U(0,tau));h=q[2]+U(-.7,.67);s=U(.08,.39);face(pick(['amber','gold','sedum','wood','sedum']),[(x+s,y,h+.03),(x,y+s,h+U(-s,s)),(x-s,y,h+.05),(x,y-s,h-.2)])
for j in range(15):
 for p in [(104-j*17,96),(-47+j*17,-107),(-132-j*14,-86+j*3),(-113-j*15,-6+j*3),(124,60-j*15)]:
  if hypot(*p)<330:tree(p)
flush('November   /   plane trees')
group('04   PLAZA    /    Transit')
# planted subway hood, north edge of plaza
for j in range(22):
 d=38+j*.87
 def hood(t):return max(.3,5.5-.018*max(0,t-42)**2)
 def h(t,u):return P(t,u,hood(t)-.011*(u+6)**2)
 for u in range(-15,3):
  quad('sedum',h(d,u),h(d+.87,u),h(d+.87,u+1),h(d,u+1))
 for u in [-15,3]:
  bar(pick(rust),h(d,u),h(d+.87,u),.43,.81)
  if j>4:quad('glass',P(d,u,.08),P(d+.87,u,.08),h(d+.87,u),h(d,u))
  if j%3==0:cy('steel',*P(d,u),(hood(d)-.93)/2,.09,hood(d)-.93)
for j in range(16):PB('stone',38.4+j*.58,-6,.04,13,.52,.1)
PB('frame',38,-6,4,17,.5,1.64);sign('mta',*P(37.69,-6),4,10.4,1.5,A+pi,1)
for u in (-14,-6,2):PB('steel',39,u,2,.28,.28,4)
PB('frame',56.99,-6,.42,18,.63,.81)
for j in range(-15,3):
 quad('sedum',P(57.13,j,.11),P(57.13,j+1,.11),h(57.13,j+1),h(57.13,j))
for j in range(24):
 d=38+.78*j
 for u in [-15.12,3.14]:
  bar('shell',h(d,u),h(d+.78,u),.32,.52)
sedan((-146.5,17.5),-.799,True)
sedan((-155,26.4),-.799,False)
sedan((-110,-7.15),2.34,True)
lamp((-118,8),-.1,True)
for d,u in [(62,-4),(75,-3),(87,-4)]:
 cy('cement',*P(d,u),.35,4.3,.72,28);cy('sedum',*P(d,u),.74,4,.14,28)
for u in range(-24,26,2):
 cy('steel',*P(30,u),.57,.178,1.1);cy('chrome',*P(30,u),1.12,.18,.055)
for d in range(36,88,3):
 u=28-(d-36)*.36
 cy('steel',*P(d,u),.57,.17,1.1)
for d,u in [(31,-17),(46,14),(77,17),(97,-4)]:
 PB('tin',d,u,1.54,1.42,.44,3.1)
 for side in [1,-1]:sign('poster3',*P(d+side*.23,u),1.63,1.12,2.25,A+(pi if side<0 else 0),1)
flush('Atlantic Av – Barclays Ctr   /   planted canopy & bollards')
# pedestrians
for i in range(205):
 d=U(2.6,82);u=U(max(-25,-33+d*.31),min(24,36-d*.37))
 if (d>34 and u<4.6) or abs(u-8)<2.2:continue
 fan(P(d,u),A+U(-.7,.7)+pi)
for i in range(73):
 d=U(-25,-2);u=U(-23,22)
 if abs(u-8)>2.7:fan(P(d,u),U(0,tau))
pedestrians=flush('Supporters   /   arrival')

