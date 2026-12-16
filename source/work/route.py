group('10   CAMERAS    /    Touring positions')
# Uninterrupted visitor shot, paced in metres
def aisle_pt(t):
 return between((-44.37,10.73,1.657),(-23.67,4.49,-7.58),t)
route=[(-158,10,1.69),(-146,6,1.69),(-140,5,1.65),(-132,11.6,1.58),(-124,19.4,1.7),(-121.7,28,1.75),P(45,9,1.76),P(34,8.53,1.76),P(27,8.58,1.76),P(19,8.42,1.76),P(8,8.31,1.76),P(1,8.27,1.76),P(-6,8.22,1.76),P(-15,8.22,1.76),P(-23,8.2,1.76),P(-29,8.01,1.76),(-47.9,9.94,1.76),(-45.2,10.51,1.78),aisle_pt(0),aisle_pt(.12),aisle_pt(.88),aisle_pt(1),(-23.27,3.1,-7.54),(-23.29,1.46,-7.54),(-22.32,.59,-7.54),(-16.42,.43,-7.52),(-14.49,.04,-7.52),(-13.4,0,-6.92),(-10.89,0,-5.68),(-6.2,0,-5.68),(-2.23,-.11,-5.68)]
look=[(-77,34,10),(-76,30,10),(-79,29,10),(-80,29,10),(-80,30,11),(-83,31,10),P(2,0,10),P(3,0,10),P(4,0,8),P(0,1,6.5),P(-8,7,3),P(-13,7,2.58),P(-21,4,3.88),P(-29,6,2),(-37,8,1.78),(-29,4,1.4),(0,0,0),(0,0,0),(0,0,0),(0,0,-1),(0,0,-1.9),(-22.96,.05,-7.1),(-23,0,-7.4),(-20.8,-1.5,-7.25),(0,0,-3.2),(0,0,-4.55),(0,0,-5.56),(0,0,-5.63),(0,0,-5.9),(0,0,-5.91),(0,0,-5.665)]
def spline(data,i,t):return cubic(data[max(0,i-1)],data[i],data[i+1],data[min(len(data)-1,i+2)],t)
cd=bpy.data.cameras.new('Walk    /    20 mm');walk=bpy.data.objects.new('13   Flatbush to the Cup     •     continuous',cd);col.objects.link(walk);cd.lens=20;cd.clip_start=.043;cd.clip_end=1800;cd.display_size=.21
sc.frame_end=2208;sc.timeline_markers.new('13   WALK     /     Street to stage',frame=289).camera=walk
sc.render.fps=24
import bisect
lens=[0]
for i in range(len(route)-1):lens.append(lens[-1]+math.dist(route[i],route[i+1]))
def rawwalk(t):
 d=lens[-1]*t
 j=max(0,min(len(route)-2,bisect.bisect_right(lens,d)-1));t=(d-lens[j])/(lens[j+1]-lens[j])
 return Vector(spline(route,j,t)),Vector(spline(look,j,t))
# invert distance lookup to maintain constant speed through the turns
track=[rawwalk(i/3200) for i in range(3201)]
lengths=[0]
for p,q in zip(track,track[1:]):lengths.append(lengths[-1]+(p[0]-q[0]).length)
def getwalk(t):
 d=t*lengths[-1];j=max(0,min(bisect.bisect_right(lengths,d)-1,len(lengths)-2))
 return rawwalk((j+(d-lengths[j])/(lengths[j+1]-lengths[j]))/3200)
def keys():
 last=None
 for f in list(range(289,2208,5))+[2208]:
  q,t=getwalk((f-289)/1919);walk.location=q
  e=(t-q).to_track_quat('-Z','Y').to_euler()
  if last:e.make_compatible(last)
  walk.rotation_euler=e;last=e
  for prop in ['location','rotation_euler']:walk.keyframe_insert(data_path=prop,frame=f)
keys()
bpy.context.view_layer.update()
def check():
 sc.frame_set(289)
 bpy.context.view_layer.update()
 dg=bpy.context.evaluated_depsgraph_get()
 hits=set();summary={};errors=[]
 for i in range(1500):
  fr=289+round(1919*i/1500)
  if 1950<=fr<=2050:sc.frame_set(fr)
  a,b=getwalk(i/1500)[0],getwalk((i+1)/1500)[0]
  for h in (0,-.64,-1.31):
   for off in [0,.152,-.152]:
    r=sc.ray_cast(dg,a+Vector((0,off,h)),b-a,distance=(b-a).length+.017)
    if r[0]:
     k=(r[4].name,tuple(round(v,3) for v in r[1]));hits.add(k)
  r=sc.ray_cast(dg,a,Vector((0,0,-1)),distance=2.6)
  if not r[0] or not 1.28<(a.z-r[1].z)<2:errors.append((round(a.z-r[1].z,3),i,tuple(round(v,1) for v in a),r[4].name if r[0] else '-'))
 sc.frame_set(1)
 print('WALK',round(lengths[-1],2),len(hits),sorted(hits)[:45],len(errors),errors[:7],flush=True)
check()
for idx,(name,loc,aim,lens0) in enumerate([('14   Floor plan    /    west access',(0,-.01,22.19),(0,0,-8.49),16),('15   Summoner’s Cup',(-2.23,-.21,-5.428),(0,0,-5.652),35),('16   East stand    /    eye level',(-20.8,-11.42,-6.65),(.21,0,-5.75),19)]):
 camera(name,loc,aim,lens0)
 if idx==1:
  optics=cams[-1].data;optics.dof.use_dof=True;optics.dof.focus_distance=2.117;optics.dof.aperture_fstop=.85;optics.dof.aperture_blades=8
 if idx==0:
  camtop=cams[-1].data;camtop.type='ORTHO';camtop.ortho_scale=56.1;camtop.clip_start=24.6
 for mk in sc.timeline_markers:
  if mk.camera==cams[-1]:mk.frame=2209+24*idx
sc.frame_end=2280
sc.frame_set(1);sc.camera=cams[0]
