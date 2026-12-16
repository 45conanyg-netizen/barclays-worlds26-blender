import bmesh
def soften(obj,dist):
 bm=bmesh.new();bm.from_mesh(obj.data)
 bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=dist)
 bm.normal_update()
 for f0 in bm.faces:f0.smooth=True
 for ed in bm.edges:
  if ed.is_manifold:ed.smooth=ed.calc_face_angle()<.95
 bm.to_mesh(obj.data);bm.free()
soften(pedestrians,.0001)
group('04   PLAZA    /    Transit')
rs0=random.getstate()
for j in range(27500):
 d=U(38,57.08);u=U(-14.94,2.98);x,y,z=P(d,u,hood(d)-.011*(u+6)**2);r=U(.025,.106)
 v=U(0,tau)
 face(pick(['gold','sedum','sedum','amber','sedum','bark']),[(*go((x,y),r,0,v),z+.011),(*go((x,y),0,r,v),z+U(.043,.195)),(*go((x,y),-r,0,v),z+.011)])
random.setstate(rs0)
flush('Station roof   /   planting')
group('03   FLATBUSH    /    Traffic & streetscape')
# yellow cabs at the head of the block
for p in [(-171,45.8),(-180,48),(-150,41.2),(-110,-15),(-119,-10.4),(-97,-18.2)]:
 if p==(-150,41.2):continue
 sedan(p,-.799)
for p in [(-110,28),(-97,59),(-134,39),(-114,6.6)]:
 cy('tin',*p,.53,.3,1.08,18,.38);cy('truss',*p,1.1,.392,.13,18)
 for j in range(13):
  a=tau*j/13
  bar('steel',(*go(p,.3,0,a),.1),(*go(p,.379,0,a),1.06),.022)
for i in range(1450):
 d=U(33,105);u=pick([-1,1])*U(10,26)
 if u<0 and d>65:continue
 x,y=P(d,u);z=.038 if abs(x+y)>0 and x+y>-105 else -.129
 a=U(0,pi);r=U(.03,.109)
 face(pick(['gold','bark','wood','amber']),[(x,y,z),(*go((x,y),r,r*.42,a),z+.016),(*go((x,y),2*r,0,a),z),(*go((x,y),r,-.41*r,a),z+.007)])
for p in [(-133,8),(-151,33),(-116.8,-2),(-84,-36),(-200,91),(-148,25),(-100,73)]:
 cy('tin',*p,-.126,.44,.029,28);cy('frame',*p,-.105,.37,.022,28)
 for u in range(-5,6):
  line('tin',go(p,u*.05,-.235,.8),go(p,u*.05,.235,.8),-.09,.021,.013)
flush('Castings   /   traffic & windfall')
# asphalt and masonry 
for k in brick+['clinker']:
 mat0=M[k];n=mat0.node_tree.nodes;l=mat0.node_tree.links;bs=n.get('Principled BSDF')
 tc=n.new('ShaderNodeTexCoord');tc.location=(-1100,-620)
 v=n.new('ShaderNodeVectorRotate');v.inputs['Axis'].default_value=(1,.23,0);v.inputs['Angle'].default_value=1.48;v.location=(-910,-620)
 bm=n.new('ShaderNodeTexBrick');bm.location=(-660,-550);bm.inputs['Scale'].default_value=2.14;bm.inputs['Mortar Size'].default_value=.008;bm.inputs['Row Height'].default_value=.179
 bm.inputs['Color1'].default_value=(.32,.27,.205,1);bm.inputs['Color2'].default_value=(.99,.91,.86,1);bm.inputs['Mortar'].default_value=(1,.97,.95,1)
 mx=n.new('ShaderNodeMixRGB');mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.78;mx.location=(-140,300)
 l.new(tc.outputs['Object'],v.inputs['Vector']);l.new(v.outputs['Vector'],bm.inputs['Vector']);l.new(n.get('Color Ramp').outputs[0],mx.inputs[1]);l.new(bm.outputs['Color'],mx.inputs[2]);l.new(mx.outputs[0],bs.inputs['Base Color'])
group('02   BLOCKS    /    40.68265 N')
# roof parapets, cooling towers and plant decks
def plant(x,y,z,w,b):
 box('stone',x,y,z+.18,w,b,.36)
 for i in range(round(w/3)):
  u=x-w*.5+1.62+i*3
  for j in range(round(b/3)):
   v=y-b*.5+1.58+j*3
   box('tin',u,v,z+.97,2.72,2.72,1.36)
   cy('steel',u,v,z+1.74,1.19,.28,16);cy('frame',u,v,z+1.92,1.02,.14,16)
   for k in range(6):bar('tin',(u,v,z+2.01),(*go((u,v),1,0,k*pi/3),z+2.01),.071)
for p in [(80,45,155,16,7),(91,51,151,7,5),(-2,-77,107,15,8),(94,-62,66.8,8,12),(-182,181,78.3,15,16),(-101,186,18,9,19),(42,122,18,24,6),(-42,126,18,16,6),(-185,141,23,10,7),(139,-40,83.2,12,9)]:plant(*p)
for n,h,yr,p in buildings:
 if h<=7 or h>33 or not yr or yr>1985:continue
 x,y=tuple(sum(t[i] for t in p)/len(p) for i in (0,1))
 if hypot(x,y)>318:continue
 for j,q in enumerate(p):
  r=p[j-1]
  if math.dist(r,q)>2:line('stone',r,q,h+.56,.24,.65)
 box('clinker',x+1.13,y,h+1.02,.77,.95,2)
 if rnd()<.115 and h>12:
  for dx in [-1,1]:
   for dy in [-1,1]:cy('truss',x+dx,y+dy,h+1.53,.106,3.08,6)
  cy('woodgrain',x,y,h+4.8,1.73,3.6,20)
  for j in range(6):cy('tin',x,y,h+3.32+j*.61,1.758,.059,20)
  cy('tin',x,y,h+7.18,1.86,1.3,20,.087)
flush('Rooftop water tanks   /   brick & plant')
# Vanderbilt Yard approaches to east
for i in range(7):
 y=17+i*6.3
 box('stone',266,y,-.06,280,4.41,.11)
 for x in range(129,402,2):box('wood',x,y,.04,.39,2.75,.12)
 for s in [-.78,.78]:box('tin',266,y+s,.148,279,.124,.148)
 if i%2==0:
  for x in range(158+i*20,356,25):
   box('steel',x,y,2,24.83,3.11,3.89);box('tint',x,y,2.77,24.51,3.21,1.14)
   for j in range(-11,12,2):box('tin',x+j,y,2.79,.237,3.23,1.17)
   box('white',x,y,4.03,24.61,2.91,.34)
flush('Atlantic rail cut    /    context')
group('06   ATRIUM    /    Concessions & guest services')
# millwork soffits, directional blades and ticket screens
for j in range(12):
 p=loop(48.2+j*.41,39.2+j*.41,3.684,128)
 for i,q in enumerate(p):
  bar('woodgrain' if j%3 else 'tin',q,p[i-1],.21,.068)
  if j in [1,10] and i%2==0:bar('pearl',(*xy(between(q,p[i-1],.11)),3.58),(*xy(between(q,p[i-1],.89)),3.58),.078)
for i in range(16):
 q=loop(51.53,42.53,0,16)[i]
 if q[0]<-36 and q[1]>-6:continue
 p=xy(q);a=tau*i/16;box('frame',*p,2.96,3.15,.153,.688,a)
 for s in [1,-1]:sign('s26',*go(p,0,-s*.086,a),2.96,3.04,.536,a if s==1 else a+pi,1.05)
 for u in [-1.31,1.31]:cy('tin',*go(p,u,0,a),3.51,.021,.51,6)
 light('Concourse downlight',(*p,3.38),288,'ffdbab',1.8)
for d in range(-24,-3,3):
 for s in [-1,1]:
  PB('brass',d,s*16.4,4.47,.25,.26,8.9)
for u in [-12,0,12]:
 PB('truss',-24.5,u,3.38,6.22,.186,.82)
 sign('s26',*P(-24.385,u),3.38,6,.736,A,1.2)
 for du in [-2.6,2.6]:PB('steel',-24.5,u+du,4.41,.034,.055,1.45)
for i in range(64):
 t=i*tau/64;x,y,z=loop(51.6,42.4,0,64)[i]
 if x<-34 and y>-10:continue
 if i%3==1:
  for j in [-.51,.51]:
   cy('steel',x+j*cos(t),y+j*sin(t),.514,.066,1.04)
   cy('woodgrain',x+j*cos(t),y+j*sin(t),1.09,.427,.115,24)
 else:human((x,y),t+U(-1.1,1.1))
for s in [-1,1]:
 for d in [-21.5,-11,-8]:
  PB('tin',d,s*18.191,1.57,.083,.56,.31)
  sign('menu',*P(d,s*18.13),1.57,.498,.288,A-s*pi/2,.6)
for d in [-23,-18,-16,-12]:
 for u in [-11,-14,12,15]:
  cy('steel',*P(d,u),.53,.042,1.03);cy('tin',*P(d,u),.108,.178,.11);cy('tin',*P(d,u),1.04,.064,.134)
for u in [-11,-14,12,15]:bar('coal',P(-23,u,1.02),P(-18,u,1.02),.085)
for j in range(-20,22,2):
 PB('tin',-.25,j,6.33,.055,.044,5.77)
 PB('pearl',-.254,j,8.85,.07,.07,.32)
flush('Wayfinding    /    joinery & standing bars')
group('09   PRODUCTION    /    Rigging & wash')
# chain motors & halo cap
cy('truss',0,0,4.62,9.076,.26,96)
for j in range(32):
 a=tau*j/32;x=8.71*cos(a);y=8.71*sin(a)
 bar('truss',(x,y,4.75),(x,y,19.11),.064)
 if j%2==0:
  bar('tin',(x,y,4.78),(x*1.61,y*1.61,15.94),.048)
  bar('tin',(x,y,4.78),(x*.57,y*.57,15.94),.048)
  box('truss',x,y,5.14,.34,.48,.85,a)
  box('steel',x,y,5.17,.36,.487,.069,a)
for i in range(16):
 q=loop(44.6,35.6,0,16)[i];a=i*tau/16
 for s in [-1,1]:
  for j in range(3):
   p=go(q,0,s*(2.27+.61*j),a)
   if -45<p[0]<-42 and 13<p[1]<16:continue
   cy('truss',*p,1.64,.26,.61)
   cy('ice' if j%2 else 'ultra',*p,1.956,.18,.052)
flush('Motors    /    flying lines')

