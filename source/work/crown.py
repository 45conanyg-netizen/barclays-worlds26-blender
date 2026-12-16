# The seating bowl, the upper steel drum and the low street podium have separate profiles.
mat('Autumn sedum','3f2024',.87,.008,noise=('875344',.91,.105))
mat('Roof patina','62312a',.59,.28,noise=('a95b3e',.49,.018))
mat('Roof cap','693327',.58,.31,noise=('b46946',1.14,.02))
mat('Roof shadow','2f1c1c',.67,.16)
mat('Galvanized','8c979b',.44,.39)
mat('Atrium clerestory','2b4158',.22,.51)
mat('Lip copper','9e5131',.52,.27,noise=('be7247',.28,.03))
mat('Roof flutes','402723',.65,.16)
mat('Pale zinc','697985',.51,.45)
def crown_point(t,inset=0):
 # Polar sampling prevents a corner at the axes. The front has a rounder return.
 u,v=cos(t),sin(t)
 p=2.13+.46*((1+u)*.5)**2
 d=(abs(u)**p+abs(v)**p)**(-1/p)
 return (-1.3+(71.2-inset)*u*d,-.72+(60.66-inset)*v*d)
def cornice(t):
 # An unbroken shadow line carries across the main west elevation.
 return 18.76+.63*cos(t+.38)+.78*sin(t*2+.52),28.82+.46*sin(2*t-.32)+.28*cos(t)
def shell_point(t,v,inset=0):
 low,high=cornice(t)
 return (*crown_point(t,inset+.94*(2*v-1)**2-.35*sin(v*pi)),low+(high-low)*v)
def podium():
 # Individual coping panels over the low service deck around the oculus.
 surface('Membrane',edge,loop(47,38,0),15.979)
 for i,p in enumerate(edge):
  q=edge[(i+1)%nd]
  if i<start:
   r,s=outside(i,9),outside((i+1)%nd,9)
   quad('shell',(*p,15.979),(*q,15.979),(*q,s[2]),(*p,r[2]))
   bar('Roof cap',r,s,.13)
  else:
   line('Roof shadow',p,q,16.017,.084,.056)
 for i in range(128):
  bar('Roof cap',oval(i,16.03),oval(i+1,16.03),.16,.106)
 # Low raised equipment curb and conduit bends on west maintenance deck
 for i in range(4):
  PB('tin',-2.93,-7.68+i*1.87,16.144,.816,.42,.24)
  PB('Galvanized',-2.93,-7.68+i*1.87,16.28,.89,.55,.051)
 for i in range(3):
  bar('Galvanized',P(-.96-i*.188,-12.05,16.11),P(-.96-i*.188,-1.66,16.11),.066)
  bar('tin',P(-.96-i*.188,-1.66,16.11),P(-2.75,-.23+i*.15,16.11),.074)
 for i in range(6):
  PB('steel',-1.15,-11.92+1.93*i,16.076,.09,.883,.141)
 # Glass lift overrun and louvered service room, behind the oculus.
 for d,u,w,b,h in [(-5.49,-9.86,14.55,6.15,2.37),(-6.12,12.41,4.33,2.18,.84)]:
  PB('frame',d,u,16.13,w+.46,b+.43,.29)
  PB('Atrium clerestory',d,u,16+h*.5,w,b,h)
  PB('tin',d,u,16+h,w+.14,b+.18,.14)
  PB('glass',d,u,16.101+h,w-.57,b-.55,.13)
  for j in range(1,10):
   a=u+(j/10-.5)*w
   PB('frame',d,a,16.205+h,.086,b,.085)
   PB('tin',d+b*.5+.024,a,16+h*.5,.094,.091,h)
  for j in range(4):
   PB('steel',d+.742*j-.835,u,16.206+h,w,.038,.097)
 for j in range(3):
  d=-3.83;u=8.3+j*1.22
  PB('tin',d,u,16.25,1.04,1.47,.43)
  cy('coal',*P(d,u),16.49,.409,.084,16)
  cy('Galvanized',*P(d,u),16.57,.123,.077)
  for h in range(6):bar('steel',P(d,u,16.57),(*go(P(d,u),.36,0,h*tau/6),16.575),.042)
 for j in range(2):
  for i in range(8):bar('steel',P(-1.3-i*.18,16+j*.24,16.17),P(-1.48-i*.18,16+j*.24,16.17),.082)
  bar('steel',P(-2.74,16+j*.24,16.17),P(-2.74,8.3,16.17),.087)
 flush('Oculus    /    recessed service deck and glazed headhouse')
podium()
N_CROWN=304
def make_drum():
 local=random.Random(2211)
 for i in range(N_CROWN):
  t=i*tau/N_CROWN;r=(i+1)*tau/N_CROWN
  low0,top0=cornice(t);low1,top1=cornice(r)
  pc,qc=crown_point(t,4.32),crown_point(r,4.32)
  quad('Atrium clerestory',(*pc,15.42),(*qc,15.42),(*qc,low1+.02),(*pc,low0+.02))
  bar('frame',(*pc,15.49),(*pc,low0+.031),.121)
  quad('Roof shadow',shell_point(t,0),shell_point(r,0),(*qc,low1),(*pc,low0))
  bar('Roof cap',shell_point(t,0),shell_point(r,0),.173)
  quad('Roof patina',shell_point(t,1),shell_point(r,1),(*crown_point(r,1.45),top1+.044),(*crown_point(t,1.45),top0+.044))
  for j in range(14):
   a=j/14;b=(j+1)/14
   quad('Roof shadow',shell_point(t,a,.184),shell_point(r,a,.184),shell_point(r,b,.184),shell_point(t,b,.184))
   # Shingled courses, rolled leading edges and fine standing seams.
   s=t+.004*(r-t);e=r-.004*(r-t)
   u=shell_point(s,a,-.118);v=shell_point(e,a,-.118)
   y=shell_point(e,b-.008,.023);z=shell_point(s,b-.008,.023)
   k=local.choice(['Roof patina','Roof patina','Roof patina','Roof cap',rust[3],'Roof cap','Roof patina'])
   quad(k,u,v,y,z)
   quad('shell',u,v,shell_point(e,a,.17),shell_point(s,a,.17))
   quad('Roof shadow',z,y,shell_point(e,b-.008,.17),shell_point(s,b-.008,.17))
   if j in (2,5,8,11,13):
    bar('Roof flutes',shell_point(t,a-.013,-.14),shell_point(r,a-.013,-.14),.242,.157)
    bar('Lip copper',shell_point(t,a+.007,-.234),shell_point(r,a+.007,-.234),.281,.137)
    bar('Roof cap',shell_point(t,a+.021,-.17),shell_point(r,a+.021,-.17),.193,.09)
  bar('Roof cap',shell_point(t,1),shell_point(r,1),.169,.179)
 flush('Weathering steel    /    rounded upper drum and reveal')
make_drum()
def vault(j,i):
 a=tau*i/N_CROWN
 h=cornice(a)[1];v=j/36
 x,y=crown_point(a,1.41)
 return (-1.3+(x+1.3)*(1-v),-.72+(y+.72)*(1-v),h+(35.38-h)*sin(v*pi/2))
for j in range(36):
 for i in range(N_CROWN):
  l=(i+1)%N_CROWN
  pts=[vault(j,i),vault(j,l),vault(j+1,l),vault(j+1,i)]
  if j==35:pts=pts[:3]
  face('Autumn sedum',pts)
  face('matte',[(x,y,z-.42) for x,y,z in pts[::-1]])
roof_mesh=flush('Sedum roof    /    shallow curved vault')
# Project the white roof identifier down onto the sedum following the actual vault.
roof_letters=text3('BARCLAYS CENTER',(10.8,-4.4,36.9),78.8,8.13,-pi/2,'chalk',False,True,depth=.024)
for s in (-1,1):
 def eagle(u,h):return (10.8+h,39.9-s*u,36.91)
 face('chalk',[eagle(x*2.19,z*2.19) for x,z in [(0,1.47),(.23,1.51),(.42,1.35),(.5,1.02),(1.22,1.2),(1.69,1.05),(1.49,.5),(1.24,.04),(.9,-.64),(.59,-.29),(.82,-1.07),(.32,-1.4),(0,-1.6)]])
roof_eagle=flush('Roof eagle')
from mathutils.bvhtree import BVHTree
roof_tree=BVHTree.FromPolygons([v.co for v in roof_mesh.data.vertices],[p.vertices[:] for p in roof_mesh.data.polygons if p.material_index==0])
def roof_ink(ob):
 import bmesh
 bm=bmesh.new();bm.from_mesh(ob.data)
 bmesh.ops.triangulate(bm,faces=list(bm.faces))
 matworld=ob.matrix_world.copy();back=matworld.inverted()
 for j in range(3):
  big=[e for e in bm.edges if ((matworld@e.verts[0].co)-(matworld@e.verts[1].co)).length>1.3]
  if big:bmesh.ops.subdivide_edges(bm,edges=big,cuts=1,use_grid_fill=True)
 for v in bm.verts:
  q=matworld@v.co;loc=roof_tree.ray_cast((q.x,q.y,48),(0,0,-1))[0]
  if loc:q.z=loc.z+.118+(q.z-36.9);v.co=back@q
 bm.to_mesh(ob.data);bm.free()
roof_ink(roof_eagle)

def detail_crown():
 def onroof(x,y,lift):
  loc=roof_tree.ray_cast((x,y,48),(0,0,-1))[0]
  if loc is None:raise RuntimeError('Roof fixture outside surface')
  return (x,y,loc.z+lift)
 # Two stepped banks follow the sloping front shoulders. Glazing sits between silver curb rails.
 for s in (-1,1):
  for n,(x,y,w,b) in enumerate([(-55.36,25.1,11.3,3.47),(-51.71,30.4,13.21,3.69),(-47.56,36.51,14.9,3.72),(-42.91,39.84,14.36,3.96),(-38.36,43.31,12.04,3.96)]):
   def V5(u,v,h):
    return onroof(x+v+.246*u,s*(y+u-.246*v)-.72,h)
   for j in range(6):
    a=(j/6-.5)*w;c=a+w/6
    pts=[V5(a,-b/2,.274),V5(c,-b/2,.274),V5(c,b/2,.813),V5(a,b/2,.813)]
    quad('Atrium clerestory' if n%2==0 else 'Pale zinc',*pts)
    for i0 in (0,2):
     p,q=pts[i0],pts[i0+1]
     bar('Galvanized',p,q,.153,.125)
     quad('tin',p,q,onroof(*xy(q),-.035),onroof(*xy(p),-.035))
    bar('steel',pts[0],pts[3],.078)
    bar('steel',pts[1],pts[2],.078)
    for u in [1,3]:
     if (j==5 and u==1) or (j==0 and u==3):
      p,q=pts[u],pts[(u+1)%4]
      quad('tin',p,q,onroof(*xy(q),-.035),onroof(*xy(p),-.035))
   for z in (.28,.55,.79):
    bar('Galvanized',V5(-w/2,-b/2+b*z,.34+.53*z),V5(w/2,-b/2+b*z,.34+.53*z),.106)
 for i in range(N_CROWN):
  def vtx(j,idx,h):
   x,y,z=vault(j,idx);return x,y,z+h
  for j in [0,1]:
   bar('Roof cap' if j==0 else 'Roof shadow',vtx(j,i,.06),vtx(j,i+1,.06),.129 if j==0 else .045)
  if i%8==0:
   bar('tin',vtx(0,i,.09),vtx(1,i,.09),.054)
 # Low central upstand just behind the roof lettering.
 for x,y,w,d in [(28,0,6.3,16.3),(9,-55,4,5.63)]:
  p=onroof(x,y,.15)
  box('Roof shadow',*p,w,d,1.48)
  box('Roof cap',x,y,p[2]+.79,w+.29,d+.29,.154)
  for j in range(5):box('shell',x-w*.5-.02,y,p[2]-.05+.137*j,.124,d-.38,.061)
  for j in range(6):box('Roof patina',x,y+(j-2.5)*d/6,p[2]+.89,w+.27,.044,.054)
 flush('Roof    /    stepped clerestories and mechanical curbs')
detail_crown()

