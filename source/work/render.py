import bpy,sys,os,time
from pathlib import Path
root=Path(__file__).resolve().parent if '__file__' in globals() else Path.cwd()
sc=bpy.context.scene
cp=bpy.context.preferences.addons['cycles'].preferences;cp.compute_device_type='OPTIX';cp.refresh_devices()
for d in cp.devices:d.use=d.type=='OPTIX'
sc.cycles.device='GPU'
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['test','800','4','1','2','3','4','10']
tag,w,count,*nums=args
sc.render.resolution_x=int(w);sc.render.resolution_y=int(w)*9//16;sc.cycles.samples=int(count)
sc.render.image_settings.file_format='PNG';sc.render.use_persistent_data=True
for num in nums:
 i=int(num);sc.frame_set(1+24*(i-1) if i<=12 else 1740 if i==13 else 2209+(i-14)*24 if i<=17 else 3649+(i-18)*24 if i<=20 else [2908,3355,3493,3646][i-21]);sc.render.filepath=str((root.parent/'outputs' if tag=='BC' else root)/(tag+'_%02d.png'%i))
 print('VIEW',i,sc.camera.name,flush=True)
 bpy.ops.render.render(write_still=True)
