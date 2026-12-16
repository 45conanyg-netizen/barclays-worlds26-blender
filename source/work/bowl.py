group('07   BOWL    /    Main & Upper')
# 128 chords, 32 aisles, rise 0.37 at street level
count=0
def seat(p,a,z,upper):
 global count
 count+=1
 x,y=p;c=cos(a);s=sin(a)
 def pt(u,v,h):return x+u*c-v*s,y+u*s+v*c,z+h
 # shell, pad, return
 box('seat',*pt(0,.176,.645),.454,.097,.61,a)
 box('coal',*pt(0,-.039,.389),.462,.43,.126,a)
 box('frame',*pt(.234,-.01,.383),.044,.36,.475,a)
 if rnd()>(.70 if upper else .78):return
 coat=pick(['coal','frame','jean','black','white','tint','red','stone','coal','navy','chalk','jean','teal'])
 skin=pick(['tan','skin','rose','dark']);h=U(.01,.175)
 if rnd()<.095:h+=.37
 def form(k,z0,z1,r0,r1,b):
  def fab(z,r):return [pt(t*r,v*r+b,z) for t,v in [(-.75,-.63),(.75,-.63),(1,.12),(.58,.62),(-.58,.62),(-1,.12)]]
  solid(k,fab(z0,r0),fab(z1,r1))
 form(coat,.42,.88+h,.173,.226,-.04)
 form(coat,.88+h,.966+h,.226,.109,-.04)
 form(skin,.957+h,1.135+h,.079,.116,-.094)
 hc=pick(['black','coal','coal','wood'])
 form(hc,1.079+h,1.175+h,.128,.101,-.073)
 form(hc,1.175+h,1.209+h,.101,.049,-.071)
 if not upper:
  for side in [-1,1]:
   bar(coat,pt(.181*side,-.045,.868+h),pt(.209*side,-.147,.602+h*.37),.113)
   bar('jean' if coat=='coal' else 'frame',pt(.11*side,-.269,.47),pt(.108*side,-.32,.139),.141)
   box('coal',*pt(.111*side,-.36,.085),.147,.22,.126,a)
   bar(coat,pt(.211*side,-.147,.613+h*.37),pt(.11*side,-.302,.633+h*.36),.087)
 if rnd()<(.41 if upper else .29):
  m=pick(['electric','ice','letter','ice','electric'] if upper else ['iris','electric','ice','letter','ice','electric'])
  q=U(1.03,1.64)
  box(m,*pt(.16,-.22,q),.046,.046,U(.042,.11),a)
  if q>1.24:bar(coat,pt(.194,-.04,.854),pt(.161,-.21,q-.075),.09)
def tiers(upper=False):
 global count
 count=0
 rows=20 if upper else 25
 d=.76 if upper else .84;h=.52 if upper else .37;ax=48.5 if upper else 24;ay=39.5 if upper else 15;z0=10.78 if upper else -9.205
 for j in range(rows):
  z=z0+j*h
  a=loop(ax+j*d,ay+j*d,z);b=loop(ax+j*d+d,ay+j*d+d,z)
  for i,p in enumerate(b):
   # Cut the actual risers, treads and occupants out at both ends.
   if not upper and j<10 and (62<=i<66 or i>=120 or i<8):continue
   ii=(i+1)%128
   quad('frame' if upper else 'tile',a[i],a[ii],b[ii],b[i])
   wall('frame',b[i],b[ii],z,z+h+.002)
   if j==0:wall('coal',a[i],a[ii],z-.72,z)
   q=b[(i+1)%128];start=between(a[i],p,.48);end=between(a[(i+1)%128],q,.48)
   k=delta(start,end);length=math.dist(start,end)
   if i%4==0:
    # radial stair split into half-risers at section boundaries
    def aisle(arr,w):return (*go(arr[i],w,0,k),arr[i][2])
    l=.69
    m=between(a[i],b[i],.72)
    box('stone',m[0],m[1],z+.086,1.37,d*.53,.172,k)
    if j%2==1:box('shop',*go(m,.53,0,k),z+.186,.24,.064,.017,k)
    if j%3==1 and (i!=60 or upper):cy('tin',*xy(m),z+.495,.027,.95,6)
    if j%5!=4 and (i!=60 or upper):
     bar('steel',(*xy(a[i]),z+.81),(*xy(p),z+.81+h),.036)
   lo=1.01 if i%4==0 else .027
   hi=length-(1.01 if i%4==3 else .027)
   nb=round((hi-lo)/.538)
   for v in range(nb):
    m=between(start,end,(lo+(hi-lo)*(v+.5)/nb)/length)
    seat(xy(m),k+pi,z,upper)
  if len(faces)>45000:flush(('200   /   Upper' if upper else '100   /   Lower')+f'   •   row {j+1:02d}')
 flush('Seats   /   stairs');info('Seating',upper,count)
tiers();seat_total=count;tiers(True);seat_total+=count
# clear path from main concourse to radial stairs
poly('matte',loop(24.1,15.1,0),-9.56,-9.207)
ring('frame',loop(48.4,39.4,10.82),loop(65,56,21.01))
band('matte',loop(64,55,0),20.8,27.9)
for a,b,z in [(47,38,4.13),(48.3,39.3,9.34)]:
 e=loop(a,b,0);q=loop(a+5,b+5,0)
 band('truss',e,z-.37,z+1.04)
 ring('frame',loop(a,b,z-.36),loop(a+6,b+6,z-.36))
 ring('tile',loop(a,b,z+1),loop(a+6,b+6,z+1))
 for i,p in enumerate(e):
  v=e[(i+1)%128];t=delta(p,v)
  if i%4==0:
   cy('frame',*xy(p),z*.5,.43,z,8)
   if z<5:
    st=str(1+(i//4+10)%26)
    sign('sec'+st,*go(p,0,-.46,t),2.83,1.21,.94,t,1.7)
    sign('sec'+st,*go(p,0,.45,t),2.88,1.2,1,t+pi,1.4)
    lamppt=go(p,0,-.59,t);box('lit',*lamppt,3.43,1.6,.24,.074,t)
  if i%4==0:
   for j in range(4):
    pt=between(p,v,(j+.5)/4)
    cy('tin',*xy(pt),z+1.48,.021,.95,5)
  line('steel',p,v,z+1.96,.043,.055)
  # inwards screens
  t0=between(p,(0,0,0),.006);t1=between(v,(0,0,0),.006)
  tile(['led','bk','teams','led'][i//8%4],t1,t0,z+.31,.97,1-((i%2)+1)/2,1-(i%2)/2,2.25)
  if z>8:
   wall(pick(['glass','frame','tint','smoke','glass','tint']),q[i],q[(i+1)%128],5.13,8.92)
   box('lit',*xy(q[i]),8.73,.74,.24,.13,t)
   if i%4==0:box('truss',*xy(q[i]),7.01,.25,9.65,3.72,t)
  else:
   for j in range(2):
    pt=go(between(p,v,(j+.5)/2),0,1,t)
    box('frame',*pt,5.52,.51,.46,.76,t)
    if i%2:box('truss',*go(pt,0,-.46,t),5.98,.94,.33,.14,t)
for i in range(128):
 q=loop(45.12,36.12,0);p=q[i];v=q[(i+1)%128]
 if i%4==0:p=go(p,.8,0,delta(p,v))
 if i%4==3:v=go(v,-.8,0,delta(p,v))
 for z in [.18,.93]:line('steel',p,v,z,.055,.053)
 cy('tin',*xy(p),.52,.038,1,6)
flush('Suite gallery   /   dual ribbons & public portals')
# roof trusses and catwalks
for y in range(-48,49,8):
 L=57-.009*y*y
 def rib(t,h):return (t*L,y,h+3.18*(1-t*t)-y*y*.00098)
 for j in range(-15,15):
  a=j/15;b=(j+1)/15
  for z in [24.2,27.4]:bar('truss',rib(a,z),rib(b,z),.38)
  bar('tin',rib(a,24.2),rib(a,27.4),.14)
  bar('truss',rib(a,24.2 if j%2 else 27.4),rib(b,27.4 if j%2 else 24.2),.189)
  if j%2==0:
   bar('truss',rib(a,24.2),rib(a,22.82),.08)
   cy('coal',*rib(a,22.59),.44,.58)
   cy('lit' if rnd()<.45 else 'steel',*rib(a,22.28),.33,.047)
for x in [-39,-24,-12,0,12,24,39]:
 box('tin',x,0,23,.56,92,.33)
 for a in [-.6,.6]:box('truss',x+a,0,23.55,.058,92,.062)
flush('Tied roof arches   /   suspended catwalks')

