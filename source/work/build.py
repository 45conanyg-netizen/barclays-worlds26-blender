import bpy,math,random,json,os,time,sys,array
from pathlib import Path
from math import *
from mathutils import Vector,Matrix
root=Path(__file__).resolve().parent
out=root.parent/'outputs'
os.chdir(root)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;sc.unit_settings.system='METRIC'
random.seed(261114);rnd=random.random;pick=random.choice;U=random.uniform
time_start=time.time()
def info(*a):print(round(time.time()-time_start,1),*a,flush=True)
def rgb(v):
 if not isinstance(v,str):return v
 return tuple((int(v[i:i+2],16)/255)**2.2 for i in (0,2,4))
M={};C={};F={};V=[];faces=[];inds=[];uvs={};slot={}
def group(key):
 global col
 if key not in C:C[key]=bpy.data.collections.new(key);sc.collection.children.link(C[key])
 col=C[key]
def mat(k,c,r=.54,m=0,e=0,noise=None,glass=0):
 a=bpy.data.materials.new(k);a.use_nodes=True
 M[k]=a;n=a.node_tree.nodes;l=a.node_tree.links;p=n.get('Principled BSDF')
 base=(*rgb(c),1);a.diffuse_color=base
 p.inputs['Base Color'].default_value=base;p.inputs['Roughness'].default_value=r;p.inputs['Metallic'].default_value=m
 if e:p.inputs['Emission Color'].default_value=base;p.inputs['Emission Strength'].default_value=e
 if noise:
  other,f,s=noise
  tex=n.new('ShaderNodeTexCoord');tex.location=(-910,0)
  b=n.new('ShaderNodeTexNoise');b.location=(-630,100);b.inputs['Scale'].default_value=f;b.inputs['Detail'].default_value=7;b.inputs['Roughness'].default_value=.72
  l.new(tex.outputs['Object'],b.inputs['Vector'])
  cr=n.new('ShaderNodeValToRGB');cr.location=(-320,140)
  for el,pos,cc in zip(cr.color_ramp.elements,[.26,.72],[base,(*rgb(other),1)]):el.position=pos;el.color=cc
  l.new(b.outputs['Fac'],cr.inputs[0]);l.new(cr.outputs[0],p.inputs['Base Color'])
  if s:
   bump=n.new('ShaderNodeBump');bump.location=(-260,-260);bump.inputs['Strength'].default_value=.36;bump.inputs['Distance'].default_value=s
   l.new(b.outputs['Fac'],bump.inputs['Height']);l.new(bump.outputs[0],p.inputs['Normal'])
 if glass:
  end=n.get('Material Output');tr=n.new('ShaderNodeBsdfTransparent');mix=n.new('ShaderNodeMixShader');mix.inputs[0].default_value=glass;l.new(p.outputs[0],mix.inputs[1]);l.new(tr.outputs[0],mix.inputs[2]);l.new(mix.outputs[0],end.inputs[0])
 return a
def screen(k,e=1.9):
 if k in M:return k
 a=mat(k,'30384d',.33);n=a.node_tree.nodes;l=a.node_tree.links;tex=n.new('ShaderNodeTexImage');tex.location=(-370,0);tex.image=bpy.data.images.load(str(root/'sign'/(k+'.png')));tex.image.pack()
 p=n.get('Principled BSDF')
 l.new(tex.outputs[0],p.inputs['Emission Color']);l.new(tex.outputs[0],p.inputs['Base Color']);p.inputs['Emission Strength'].default_value=e
 return k
def face(k,pts,uv=None):
 i=len(V);V.extend(pts)
 if uv:uvs[len(faces)]=uv
 faces.append(tuple(range(i,len(V))));inds.append(slot.setdefault(k,len(slot)))
def flush(name,bevel=0):
 if not faces:return
 mesh=bpy.data.meshes.new(name);mesh.from_pydata(V,[],faces);mesh.update()
 for k in slot:mesh.materials.append(M[k])
 mesh.polygons.foreach_set('material_index',array.array('i',inds))
 if uvs:
  ll=mesh.uv_layers.new(do_init=False).data
  for j,us in uvs.items():
   o=mesh.polygons[j].loop_start
   for i,x in enumerate(us):ll[o+i].uv=x
 obj=bpy.data.objects.new(name,mesh);col.objects.link(obj)
 if bevel:mod=obj.modifiers.new('Edge highlights','BEVEL');mod.width=bevel;mod.segments=2
 V.clear();faces.clear();inds.clear();slot.clear();uvs.clear()
 return obj
def quad(k,a,b,c,d):face(k,[a,b,c,d])
def ring(k,p,q,closed=True):
 for j in range(0 if closed else 1,len(p)):quad(k,p[j-1],p[j],q[j],q[j-1])
def solid(k,p,q):
 i=len(V);n=len(p);V.extend(p);V.extend(q);faces.extend([tuple(range(i+n-1,i-1,-1)),tuple(range(i+n,i+2*n))])
 faces.extend((i+j,i+(j+1)%n,i+n+(j+1)%n,i+n+j) for j in range(n));inds.extend([slot.setdefault(k,len(slot))]*(n+2))
def box(k,x,y,z,w,b,h,a=0):
 c=cos(a);s=sin(a);r=c*w*.5;t=s*w*.5;l=-s*b*.5;m=c*b*.5;z-=h*.5
 p=[(x-r-l,y-t-m,z),(x+r-l,y+t-m,z),(x+r+l,y+t+m,z),(x-r+l,y-t+m,z)]
 solid(k,p,[(i,j,z+h) for i,j,_ in p])
def bar(k,p,q,w,h=None):
 a,b,z=p;dx=q[0]-a;dy=q[1]-b;dz=q[2]-z;d=hypot(dx,dy)
 if abs(dz)<.0001:box(k,a+dx*.5,b+dy*.5,z,d,w,h or w,atan2(dy,dx));return
 n=Vector((dx,dy,dz)).normalized()
 u=(Vector((-dy,dx,0)).normalized() if d else Vector((1,0,0)))*w*.5;v=n.cross(u).normalized()*(h or w)*.5
 offsets=(-u-v,u-v,u+v,-u+v)
 solid(k,[tuple(Vector(p)+j) for j in offsets],[tuple(Vector(q)+j) for j in offsets])
def circ(x,y,z,r,n=32,b=None,a=0):
 return [(x+r*cos(a+i*tau/n),y+(b or r)*sin(a+i*tau/n),z) for i in range(n)]
def cy(k,x,y,z,r,h,n=12,R=None):solid(k,circ(x,y,z-h/2,r,n),circ(x,y,z+h/2,R if R!=None else r,n))
def tor(k,x,y,z,r,w,h,n=96):
 a=circ(x,y,z-h/2,r,n);b=circ(x,y,z+h/2,r,n);c=circ(x,y,z+h/2,r-w,n);d=circ(x,y,z-h/2,r-w,n)
 ring(k,a,b);ring(k,b,c);ring(k,c,d);ring(k,d,a)
def tile(k,p,q,z,h,u=0,v=1,e=1.9):
 a,b=p[:2];c,d=q[:2];z-=h/2
 face(screen(k,e),[(a,b,z),(c,d,z),(c,d,z+h),(a,b,z+h)],[(u,0),(v,0),(v,1),(u,1)])
def sign(k,x,y,z,w,h,a=0,e=1.9):
 r=w/2*cos(a);s=w/2*sin(a);tile(k,(x-r,y-s),(x+r,y+s),z,h,e=e)
def text3(s,center,w,h,a,k,serif=False,flat=False,depth=.024):
 f=bpy.data.curves.new(s,'FONT');f.body=s;f.align_x='CENTER';f.align_y='CENTER';f.extrude=depth;f.bevel_depth=.004;f.bevel_resolution=1;f.resolution_u=5
 key='georgiab' if serif else 'arialbd'
 if key not in F:F[key]=bpy.data.fonts.load('C:/Windows/Fonts/'+key+'.ttf')
 f.font=F[key];obj=bpy.data.objects.new(s,f);col.objects.link(obj);obj.location=center;obj.data.materials.append(M[k])
 bpy.context.view_layer.update();sx=w/max(.1,obj.dimensions.x);sy=h/max(.1,obj.dimensions.y)
 obj.scale=(sx,sy,1);obj.rotation_euler=((0 if flat else pi*.5),0,a)
 return obj
def light(n,p,energy,c,size=1,tgt=None,kind='AREA',cone=45):
 l=bpy.data.lights.new(n,kind);l.energy=energy;l.color=rgb(c)
 if kind=='AREA':l.shape='DISK';l.size=size
 else:l.shadow_soft_size=size
 if kind=='SPOT':l.spot_size=radians(cone);l.spot_blend=.65
 o=bpy.data.objects.new(n,l);col.objects.link(o);o.location=p
 if tgt:o.rotation_euler=(Vector(tgt)-Vector(p)).to_track_quat('-Z','Y').to_euler()
 return o
def line(k,p,q,z,w=.1,h=.008):bar(k,(*p[:2],z),(*q[:2],z),w,h)
def between(p,q,d):return tuple(a+(b-a)*d for a,b in zip(p,q))
def xy(p):return p[0],p[1]
def delta(p,q):return atan2(q[1]-p[1],q[0]-p[0])
def go(p,x,y,a):
 c=cos(a);s=sin(a);return (p[0]+x*c-y*s,p[1]+x*s+y*c)
def wall(k,p,q,b,t):quad(k,(*xy(p),b),(*xy(q),b),(*xy(q),t),(*xy(p),t))
def loop(a,b,z,n=128):
 def v(x):return copysign(abs(x)**.74,x)
 return [(a*v(cos(i*tau/n)),b*v(sin(i*tau/n)),z) for i in range(n)]
def band(k,p,b,t):
 ring(k,[(*xy(v),b) for v in p],[(*xy(v),t) for v in p])
for k,c in dict(coal='14151a',frame='24262a',black='090b11',chalk='eee7d5',stone='83817d',wood='995839',red='921824',gold='cf9241',navy='172337',blue='1857b2',yellow='ffab05',mint='226344',linen='bba288',teal='005b75',white='d7dde1',bark='462e1d',amber='c26521',cone='fd4b0a',skin='be8261',tan='875943',rose='deaf91',dark='603e32',jean='324563').items():mat(k,c)
for k,c,r,m in [('steel','828a91',.29,.76),('tin','535961',.37,.67),('brass','c98942',.32,.73),('truss','24262c',.41,.72),('chrome','cedde9',.19,.89),('mirror','202530',.21,.55),('car','203442',.17,.55),('rubber','111216',.7,0),('seat','21212a',.37,.12),('glass','243b4b',.17,.5),('bottle','426073',.23,.35),('tint','152534',.19,.33),('shell','59332b',.67,.38)]:mat(k,c,r,m)
mat('clear','6a8895',.09,.6,glass=.74);mat('smoke','546474',.18,.55,glass=.42)
for k,a,b,f,r,m,s in [('street','24252a','606062',1.2,.78,.02,.03),('cement','737276','c1bbad',2,.69,0,.015),('plaza','766e67','c3bbae',.6,.49,.04,.006),('soil','383431','73695b',.3,.79,0,.03),('sedum','333c18','a09732',.7,.92,0,.13),('tile','2d2d30','696663',1,.3,.09,.008),('woodgrain','5c2d14','cf9a58',3,.48,0,.01),('chalkwall','949089','dfd0b8',.36,.7,0,.002),('matte','101114','24252a',2,.54,.05,.01),('clinker','4a261c','9a553a',1,.76,0,.035)]:mat(k,a,r,m,noise=(b,f,s))
rust=[];brick=[]
for j,cc in enumerate(['9c4324','a05c37','ac603b','80412a','874327','af5b32','7e4831']):
 k='Corten • %02d'%j;rust.append(k);mat(k,'3b201b',.63,.36,noise=(cc,1.7,.018))
for j,cc in enumerate(['783d2a','aa5131','97543b','d3ad7c','9a8476','6a3928','baa786','c39462']):
 k='Masonry • %02d'%j;brick.append(k);mat(k,cc,.79,noise=('593d30',.44,.02))
for k,c,e in [('ice','b0dcff',3),('letter','74cbff',1.45),('pearl','faecd4',4),('shop','ffb969',1.15),('lit','ffeecc',.54),('hot','ffad52',20),('arc','ffffff',24),('electric','228bff',7),('ultra','384fff',5),('iris','bbaaff',8),('tango','ff6026',9),('lava','ff1909',5),('green','5afa84',5),('signal','ff8706',4),('neon','ec286a',6),('aqua','0ae5ff',5)]:mat(k,c,.28,.06,e)
globals()['A']=atan2(-.897,-.442)
def P(d,u,z=None):
 p=go((-75,29),u,-d,A)
 return p if z is None else (*p,z)
def PB(k,d,u,z,w,b,h):box(k,*P(d,u),z,w,b,h,A)
def script(s):exec(compile((root/(s+'.py')).read_text('utf8'),s,'exec'),globals())
for s in ('city','arena','bowl','showtime','detail','finish'):info(s);script(s)

