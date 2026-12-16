group('10   CAMERAS    /    Touring positions')
sc.world=bpy.data.worlds.new('November • early afternoon')
sc.world.use_nodes=True;n=sc.world.node_tree.nodes;l=sc.world.node_tree.links
env=n.new('ShaderNodeTexEnvironment');env.image=bpy.data.images.load(str(root/'sky.hdr'));env.image.pack();env.location=(-590,0)
l.new(env.outputs[0],n['Background'].inputs[0]);n['Background'].inputs[1].default_value=.49
sun=bpy.data.lights.new('Autumn beam','SUN');sun.energy=2.23;sun.color=rgb('ffdbb5');sun.angle=radians(6)
sunob=bpy.data.objects.new('Southwest light',sun);col.objects.link(sunob);sunob.rotation_euler=Vector((.83,.53,-.67)).to_track_quat('-Z','Y').to_euler()
sc.render.engine='CYCLES';sc.cycles.samples=40;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=3;sc.cycles.transparent_max_bounces=9
sc.cycles.sample_clamp_indirect=8;sc.cycles.use_light_tree=True
sc.render.resolution_percentage=100;sc.render.resolution_x=1920;sc.render.resolution_y=1080
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.05
sc.use_nodes=True;nt=sc.node_tree;nt.nodes.clear()
rl=nt.nodes.new('CompositorNodeRLayers');rl.location=(-340,0)
gl=nt.nodes.new('CompositorNodeGlare');gl.glare_type='FOG_GLOW';gl.quality='HIGH'
if 'Threshold' in gl.inputs:gl.inputs['Threshold'].default_value=1.72
else:gl.threshold=1.72
if 'Strength' in gl.inputs:gl.inputs['Strength'].default_value=.36
else:gl.mix=-.55
comp=nt.nodes.new('CompositorNodeComposite');comp.location=(280,0)
nt.links.new(rl.outputs['Image'],gl.inputs['Image']);nt.links.new(gl.outputs[0],comp.inputs[0])
cams=[]
def camera(n,p,t,f,shift=0):
 d=bpy.data.cameras.new(n);o=bpy.data.objects.new(n,d);col.objects.link(o);o.location=p;o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();d.lens=f;d.shift_y=shift;d.clip_start=.057;d.clip_end=2100;d.display_size=.38;d.passepartout_alpha=1
 cams.append(o);mk=sc.timeline_markers.new(n,frame=(len(cams)-1)*24+1);mk.camera=o
camera('01   Across Flatbush',(-163,12,1.66),(-79,29,10.8),26,.086)
camera('02   Atlantic Plaza',P(79,11,1.79),P(0,2,11.7),30,.076)
camera('03   Oculus',P(24,7.9,1.71),P(-4,-1,8.1),20,.075)
camera('04   Main Atrium',P(-3,8,1.7),P(-24,1,3.4),18,.088)
camera('05   Concourse',(-24,40.8,1.7),(3,48,1.92),21,.025)
camera('06   Lower Bowl',(-40,10,2.98),(0,0,-1.68),22)
camera('07   High End',(-50.1,0,14.6),(0,0,-.6),17)
camera('08   Worlds 26',(-22.4,-33.2,5.5),(-2,0,-1.58),24.6)
camera('09   Player Island',(-12,-5,-5.5),(0,0,-5.51),24,.04)
camera('10   Atlantic Yards',(-288,208,205),(-21,9,21),37)
camera('11   Sixth & Dean',(229,-245,211),(4,-6,18),43)
camera('12   Market',P(-10,8,1.7),P(-9,19,1.92),23,.039)
sc.frame_start=1;sc.frame_end=len(cams)*24;sc.camera=cams[0];sc.frame_set(1)
for a in bpy.context.screen.areas:
 if a.type=='VIEW_3D':
  sp=a.spaces.active;sp.clip_start=.045;sp.clip_end=2000;sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=14;sp.overlay.show_overlays=False
  sp.shading.color_type='MATERIAL';sp.shading.light='STUDIO'
# convert sign letters to geometry so no system fonts are required
dg0=bpy.context.evaluated_depsgraph_get()
for o in list(sc.objects):
 if o.type=='FONT':
  mesh=bpy.data.meshes.new_from_object(o.evaluated_get(dg0))
  nc=bpy.data.objects.new('Type    /    '+o.name,mesh)
  nc.matrix_world=o.matrix_world.copy()
  o.users_collection[0].objects.link(nc)
  if o==roof_letters:roof_ink(nc)
  bpy.data.objects.remove(o,do_unlink=True)
for f in list(F.values()):bpy.data.fonts.remove(f)
sc['Reference']='40.68265 N 73.97525 W | grid X 105 deg east of north | meters'
sc['Event']='League of Legends • Worlds 2026 • 14 Nov Brooklyn / 15 Nov Beijing • atmospheric reconstruction'
info('Ready',sum(len(o.data.polygons) for o in sc.objects if o.type=='MESH'))

