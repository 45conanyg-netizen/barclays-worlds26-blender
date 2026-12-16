# One take. Control rows = time, camera centre, target and physical bank in degrees.
from mathutils import Quaternion
import bisect
def fpv_deck():
 group('06   ATRIUM    /    Concessions & guest services')
 # Temporary tournament portal to the north of the open aisle.
 def point(t,side,z):return P(-23.35-t*9.37,-4.97+3.45*t+side,z)
 for j in range(16):
  l=j/16;r=(j+1)/16
  for h,k in [(.025,'rubber'),(3.01,'truss'),(3.12,'tin')]:
   quad(k,point(l,-1.91,h),point(l,1.91,h),point(r,1.91,h),point(r,-1.91,h))
  for side in (-1,1):
   u=side*1.91
   wall('matte',point(l,u,0),point(r,u,0),0,3.13)
   bar('truss',point(l,u,0),point(l,u,3.13),.091)
   bar('electric',point(l,u*.962,.19),point(r,u*.962,.19),.046)
   bar('steel',point(l,u*.947,.97),point(r,u*.947,.97),.057)
   bar('tin',point(l,u*.947,.97),point(l,u,.79),.037)
   if j%3==0:
    bar('ice',point(l,u*.952,1.21),point(l,u*.952,2.88),.032)
    bar('electric',point(l,u*.952,2.88),point(l,side*1.22,2.88),.036)
    bar('truss',point(l,-1.91,2.98),point(l,1.91,2.98),.12)
   if j%3==1:
    # Position the print proud of the vertical support so neither crest is bisected.
    a=point(l,u*.956,0);b=point((j+1.91)/16,u*.956,0)
    # Side is signed in the visitor's frame, looking out into the seating bowl.
    artwork='poster3' if j%2 else ('poster' if side>0 else 'poster2')
    tile(artwork,*( (a,b) if side<0 else (b,a) ),1.984,1.72,e=.57)
  if j in [4,11]:light('Tunnel',point(l,0,2.93),38,'4391ff',1.9)
 PB('truss',-23.34,-4.97,3.463,4.15,.17,.89)
 sign('led',*P(-23.242,-4.97),3.471,3.93,.72,A,1.1)
 flush('North entry    /    illuminated event tunnel')
fpv_deck()
group('10   CAMERAS    /    Touring positions')
fpv_nodes=[
(0,(-192,5,116),(-40,7,18.2),-.6),
(1.32,(-181,7,104.5),(-43.1,8,17.84),-.9),
(2.68,(-168,11.5,85),(-50,10,17),-.6),
(4.12,(-154,17.5,63),(-62,17,14.31),1.5),
(5.67,(-138.3,29,39),(-76,25,11.1),3.5),
(6.92,(-126,39,21.5),(-82,30,9.9),5),
(7.95,(-118,42,12.59),P(4,3,6.9),5),
(9.5,P(37,4,7.75),P(3,6,6.84),7),
(11.4,P(25,9,4.81),P(-2,7.83,5.11),-9),
(13.2,P(14.4,9.43,2.78),P(-6,7.6,2.9),-4),
(15,P(5,8.49,2.28),P(-7,8.18,2.42),0),
(16,P(0,8.23,2.23),P(-11,8.82,2.69),1),
(17.4,P(-6.9,8.8,2.29),P(-16,12,3.21),4),
(18.7,P(-11.48,11,2.46),P(-21,11.75,3.31),-5),
(19.7,P(-14.29,10.14,2.78),P(-20,1,3.01),-14),
(21.33,P(-16.79,4.13,2.92),P(-19.52,-9,2.52),-9),
(23,P(-18.65,-3.63,2.52),P(-23,-10,2.42),6),
(24.3,P(-20.95,-6.12,2.19),P(-26.75,-4.6,2.29),13),
(25.56,P(-23.73,-4.93,2.28),P(-31,-2,1.84),3),
(27.7,P(-27.33,-3.38,1.79),P(-35,-.8,1.55),0),
(29.45,P(-30.67,-2.27,1.589),P(-38,.25,1.67),-4),
(30.65,P(-33.49,-1.25,2.39),(-23,0,.68),-8),
(31.625,(-40.33,10.95,2.91),(-5,-10,-1),-5),
(32.85,(-33.22,3.23,2.94),(-4,-11.2,-3.37),-3),
(34.4,(-26.12,-6.45,-.76),(-3,-11,-4.38),-7),
(35.86,(-20.26,-14.84,-3.37),(2,-8.4,-4.11),-9),
(37.33,(-10.88,-21.33,-3.56),(6.75,-4.9,-3.38),-6),
(38.9,(1.75,-23.47,-2.28),(9.1,-1.7,-2.31),-9),
(40.6,(16.98,-21.85,.45),(5.8,1.45,-2.5),-14),
(42.26,(29.33,-14.27,4.12),(2,3.27,-2.27),-13),
(43.84,(35.82,-2.34,7.63),(0,1.33,-3.21),-7),
(45,(36.52,7.53,9.45),(0,0,-3.82),-2),
# Complete the second arc without a cut. Return to the entry bearing above the first rows.
(46.6,(31.3,19.4,9.64),(-1.4,-.5,-3.55),-5),
(48.25,(20.7,26.67,7.58),(-3.9,-1.15,-3.1),-8.5),
(49.9,(6.65,27.36,4.10),(-4.51,-.79,-2.79),-5),
(51.45,(-6.85,25.45,1.81),(-3.99,-.48,-2.58),-3),
(52.875,(-19.06,23.97,2.82),(-3.16,-1.46,-2.42),-7.5),
(54.5,(-32.6,18.70,6.83),(-.86,-1.79,-2.72),-10),
(55.875,(-38.84,13.30,9.58),(-.2,-.65,-3.23),-4),
(56.875,(-40.33,10.95,10.45),(0,0,-3.48),0),
(57.25,(-40.33,10.95,10.45),(0,0,-3.48),0)]
def make_flight():
 opt=bpy.data.cameras.new('FPV    /    27.6 – 17 mm')
 fp=bpy.data.objects.new('17   FPV     •     Roof to the bowl   /   57 s',opt);col.objects.link(fp)
 opt.lens=17;opt.clip_start=.038;opt.clip_end=1800;opt.display_size=.25
 ts=[r[0] for r in fpv_nodes];points=[Vector(r[1]) for r in fpv_nodes]
 aims=[(Vector(r[2])-Vector(r[1])).normalized() for r in fpv_nodes]
 banks=[r[3] for r in fpv_nodes]
 def mix(data,t):
  j=max(0,min(len(ts)-2,bisect.bisect_right(ts,t)-1))
  def slope(i):
   if ts[i]>=56.875:return (data[i]-data[i])
   l=max(i-1,0);r=min(i+1,len(ts)-1)
   return (data[r]-data[l])/(ts[r]-ts[l])
  dt=ts[j+1]-ts[j];b=(t-ts[j])/dt;a=1-b
  return data[j]*(a*a*(1+2*b))+data[j+1]*(b*b*(1+2*a))+(slope(j)*a-slope(j+1)*b)*(a*b*dt)
 prev=None
 for f in range(-3,1372,3):
  t=min(f/24,56.875)
  frac=max(0,min(1,(t-.27)/8.98))
  opt.lens=27.6-10.6*(frac**2*(3-2*frac))
  fp.location=mix(points,t)
  rot=mix(aims,t).normalized().to_track_quat('-Z','Y') @ Quaternion((0,0,1),radians(mix(banks,t)))
  e=rot.to_euler()
  if prev:e.make_compatible(prev)
  fp.rotation_euler=e;prev=e
  for prop in ('location','rotation_euler'):fp.keyframe_insert(data_path=prop,frame=2281+f)
  opt.keyframe_insert(data_path='lens',frame=2281+f)
 for c in fp.animation_data.action.fcurves:
  for key in c.keyframe_points:key.interpolation='LINEAR'
 sc.timeline_markers.new('17   FPV    /    57 s',frame=2281).camera=fp
 sc.frame_end=3648
 sc['FPV']='Frame 2281 – 3648 / 24 fps / 57 seconds / one continuous take'
 sc['Orbit']='Frames 3040 to 3646 / 360 degrees CCW around the stage / raised finish'
 sc['Fan tunnel']='In the direction of travel: left Gen.G / right BLG'
 sc.frame_set(1);sc.camera=cams[0]
 return fp
fpv_cam=make_flight()
for j,(title,p,q,fl) in enumerate([
 ('18   Players and crew    /    west tunnel',(-12.61,-4.98,-6.47),(-25.3,0,-7.315),30),
 ('19   Broadcast    /    east end',(4.8,-.62,-4.52),(25,0,-5.39),31),
 ('20   Flank flights   /   counterposed',(-21.78,-24.27,1.88),(0,0,-6.56),35)]):
 camera(title,p,q,fl)
 for marker in sc.timeline_markers:
  if marker.camera==cams[-1]:marker.frame=3649+j*24
sc.frame_end=3720
sc.frame_set(1);sc.camera=cams[0]

