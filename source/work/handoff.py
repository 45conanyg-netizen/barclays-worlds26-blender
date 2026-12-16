from pathlib import Path
outdir=Path(__file__).resolve().parent.parent/'outputs'
outdir.mkdir(exist_ok=True)
if (outdir/'Barclays_Worlds26.blend').exists():raise FileExistsError('Move existing output to a different folder before rebuilding.')
exec(Path(__file__).with_name('build.py').read_text('utf8'))
script('route')
script('flight')
readme=bpy.data.texts.new('START HERE  ·  导览与参考')
readme.write((root/'guide.md').read_text('utf8'))
sc['Tour']='Frame 289 – 2208 / 24 fps / 80 seconds / 194.40 m'
sc['Modelled seats']=seat_total
sc['Geo reference']='1 unit = 1 m | ground z=0 m | competition floor z=-9.205 m'
sc['Oval stage']='21.90 m by 14.92 m | Rim datum -7.65 m | fixed west access and centered crew stairs 1.06 x 3.38 m'
sc.render.filepath='//Render/NYC_';sc.cycles.device='GPU'
sc.render.image_settings.file_format='PNG'
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  sp=area.spaces.active;sp.region_3d.view_distance=30
  sp.region_3d.view_location=(-84,28,9);sp.region_3d.view_perspective='CAMERA';sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD'
sc.name='BROOKLYN   /   WORLDS 26'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/'Barclays_Worlds26.blend'),compress=True)
print('Packed',len([a for a in bpy.data.images if a.packed_file]),'images',flush=True)

