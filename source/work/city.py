buildings,roads=json.load(open('map.json'))
ground=json.load(open('ground.json'))
group('01   BROOKLYN    /    NYC Planimetrics')
for tr,k,z in zip(ground,['street','cement','soil'],[-.14,.0,-.17]):
 for tri in tr:face(k,[(*v,z) for v in tri[::-1]])
 flush(k+'    •    survey')
for line0 in ground[3]:
 for p,q in zip(line0,line0[1:]):
  wall('stone',p,q,-.18,0)
  if hypot(*p)<240:line('cement',p,q,-.01,.19,.045)
flush('Curb reveals')
def poly(k,points,b,t):
 if sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(points,points[1:]+points[:1]))<0:points=points[::-1]
 solid(k,[(*xy(v),b) for v in points],[(*xy(v),t) for v in points])
poly('plaza',[(-190,80),(-85,61),(-61,61),(-44,31),(-54,-8),(-63,-37),(-103,3),(-164,65)],-.22,.026)
# Paving seams are clipped to the triangular apron
for j in range(58):
 d=j*1.8
 l=max(-30,(29+.442*d-61-max(0,d-39)*.14)/.897);r=min(30,(55-.455*d)/1.339)
 for u in range(-29,31,3):
  if l<u<r-3:
   line('stone',P(d,u),P(d,u+3),.028,.021);line('stone',P(d,u),P(d+1.8,u),.028,.021)
flush('Ticketmaster Plaza    /    setts')
group('02   BLOCKS    /    40.68265 N')
def facade(n,h,y,points,base=0,preset=''):
 x=sum(v[0] for v in points)/len(points);z=sum(v[1] for v in points)/len(points)
 dist=hypot(x,z);near=dist<238;old=(y or 1910)<1975
 if sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(points,points[1:]+points[:1]))<0:points=points[::-1]
 tall=h>32;mall=n in [3348849,3057470] and base==0;glazed=(tall and not old and not mall)
 km=pick(brick) if old else pick(['chalkwall','clinker','stone','chalkwall'])
 if glazed:km='tint' if n==3426300 or preset=='blue' else 'stone'
 if n==3398591:km='frame'
 if mall and base==0:km='clinker'
 if n==3059183:km='chalkwall'
 poly(km,points,base-.23,h);poly('tin' if glazed else 'stone',points,h,h+.24)
 if dist>405 and not tall:return
 hf=h-base;nf=max(1,round(hf/(3.2 if tall else 3.55)));fh=hf/nf
 if near and h>6:
  for i in range(2 if tall else 1):
   box('tin',x+U(-1,1),z+U(-1,1),h+.85,2.1,1.6,1.3)
   cy('frame',x,z,h+1.6,.52,.22)
 for j,q in enumerate(points):
  p=points[j-1];w=math.dist(p,q)
  if w<1.6:continue
  a=delta(p,q)
  def Q(t,off):return go(p,t,-off,a)
  def fr(k,b,t,s=.17,off=.02):box(k,*Q(w/2,off),(b+t)/2,w,s,t-b,a)
  if near or tall:fr('frame' if glazed else 'chalkwall',h-.28,h+.08,.27)
  if (dist>160 and not tall and not mall and w>11 and rnd()<.88) or (not tall and not mall and dist>265 and rnd()<.84):continue
  if near and not glazed and not mall:
   fr('stone',3.42,3.65,.3)
   if old and w>4:
    fr('frame',h-.55,h-.39,.4)
    for jj in range(int(w)):box('stone',*Q(jj+.45,.13),h-.47,.18,.24,.32,a)
  nf1=max(1,round(w/(2.05 if glazed else 2.42)))
  dw=w/nf1
  if mall and w>6:
   fr('chalkwall',h-1.3,h-.5,.5)
   for i in range(round(w/7)):
    t=(i+.5)*w/round(w/7)
    box('chalkwall',*Q(t,.13),h*.46,.65,.72,h*.92,a)
    if n==3057470:
     for zz in [4,10]:box('frame',*Q(t+2.7,.09),zz,4.9,.25,3.4,a)
     for l in range(12):
      line('chalkwall',Q(t+2.7+2.45*cos(pi*l/12),.24),Q(t+2.7+2.45*cos(pi*(l+1)/12),.24),11.9+.53*sin(pi*l/12),.21,.38)
   if w>13:sign(pick(['s8','s23'] if n==3348849 else ['s11','s15']),*Q(w/2,.57),h*.72,min(w*.72,23),2.45,a,.5)
   continue
  for i in range(nf1):
   t=(i+.5)*dw;ww=dw*(.92 if glazed else .59)
   if glazed:
    k='steel' if n!=3426300 else 'frame'
    box(k,*Q(t-dw/2,.085),base+hf/2,.105,.17,hf,a)
    if n==3398591 and i%7 in [0,1,3]:box('red',*Q(t-.39*dw,.17),base+hf/2,.44,.23,hf,a)
    if n in (3418421,3398591,3428828) and i%3==1:box('chalkwall',*Q(t+.34*dw,.16),base+hf/2,.5,.18,hf,a)
   for level in range(nf):
    b=base+level*fh
    if level==0 and base==0 and near and w>=4:
     wall(pick(['glass','tint','glass','lit','bottle']),Q(t-dw*.47,.08),Q(t+dw*.47,.08),.2,3.06)
     box('frame',*Q(t-dw*.47,.11),1.6,.14,.22,3.2,a);continue
    if not near and not tall and level%2:continue
    v=fh*(.81 if glazed else .55);b+=.5*fh
    kk=pick(['glass','glass','bottle','tint','glass','bottle','glass','tint','tin','glass']) if glazed else pick(['glass','tint','tint','glass','frame','glass','lit'])
    wall(kk,Q(t-ww/2,.05),Q(t+ww/2,.05),b-v/2,b+v/2)
    if near and not glazed:
     box('chalkwall',*Q(t,.1),b-v*.5,ww+.2,.24,.12,a)
     box('frame',*Q(t,.085),b,ww,.06,.077,a)
     if rnd()<.18:box('tin',*Q(t,.25),b-.4,.67,.4,.4,a)
  if glazed and near:
   for level in range(nf):
    b=base+level*fh;fr('tin' if n==3426300 else 'stone',b,b+.15,.16,.08)
  if near and base==0 and w>4.7 and h>3.2:
   fr(pick(['coal','red','mint','frame']),2.8,3.54,.46,.19)
   sign(pick(['s9','s10','s4','s24','s16','s3','s7']),*Q(w/2,.442),3.18,min(6.4,w*.85),.64,a,.29)
   if old and h>=11 and rnd()<.39:
    for zz in range(4,int(h)-2,3):
     box('truss',*Q(w/2,.52),zz,3.6,1,.1,a)
     for ii in range(13):box('truss',*Q(w/2-1.73+ii*.29,1),zz+.52,.035,.035,1,a)
     box('truss',*Q(w/2,1),zz+1,3.6,.05,.05,a);bar('truss',(*Q(w/2-1,.89),zz),(*Q(w/2+1,.89),zz+3),.1)
def rectangle(x,y,w,b):return [(x-w/2,y-b/2),(x+w/2,y-b/2),(x+w/2,y+b/2),(x-w/2,y+b/2)]
for n,h,y,pts in buildings:
 if n==3398156 or h<1 or len(pts)<3:continue
 if n in (3426300,3398591,3059183,3348849,3057470,3418421):flush('Borough blocks')
 if n==3426300:
  facade(n,24,y,pts);facade(n,76,y,[(67,26),(97,22),(104,27),(104,60),(54,60),(54,56),(62,46)],24);facade(n,151,y,[(66,34),(100,31),(103,58),(56,58),(56,54)],76)
  box('tin',81,46,153,29,18,4);flush('Brooklyn Crossing    /    18 Sixth Avenue')
 elif n==3398591:
  facade(n,52,y,pts);facade(n,77,y,[(-32,-69),(-15,-88),(45,-88),(45,-76),(24,-76),(24,-69)],52);facade(0,103,y,[(-32,-69),(-15,-88),(15,-88),(15,-69)],77)
  box('stone',0,-77,105,20,12,4);flush('461 Dean    /    modular tower')
 elif n==3059183:
  facade(n,38,y,pts)
  for b,t,w in [(38,93,25),(93,120,21),(120,139,17)]:facade(n,t,y,rectangle(-281,255,w,w),b)
  for j in range(4):
   a=j*pi/2
   for kk,r in [('brass',6.2),('lit',5.7)]:
    p=[(*go((-281,255),r*cos(i*tau/36),-8.78-(kk=='lit')*.06,a),130+r*sin(i*tau/36)) for i in range(36)];face(kk,p)
   for angle in (.2,2):bar('frame',(*go((-281,255),0,-9,a),130),(*go((-281,255),4.8*cos(angle),-9,a),130+4.8*sin(angle)),.4)
  cy('stone',-281,255,144,7.5,10,16)
  for j in range(10):cy('brass',-281,255,149+j*.77,7*cos(j*pi/20),.85,32,7*cos((j+1)*pi/20))
  flush('One Hanson Place   /   1929')
 elif n==3348849:facade(n,23,y,pts);facade(n,78,y,rectangle(-184,168,42,56),23,'blue');flush('Atlantic Terminal')
 else:
  facade(n,h,y,pts)
  if n in [3057470,3418421]:flush('Atlantic Center' if n==3057470 else 'The Dean    /    Sixth')
 if len(faces)>30000:flush('Survey   /   street elevations')
flush('Survey   /   skyline')
script('street')

