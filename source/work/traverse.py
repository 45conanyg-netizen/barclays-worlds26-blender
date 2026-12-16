import bpy,math,os
from pathlib import Path
s=bpy.context.scene
root=Path(__file__).resolve().parent
prefs=bpy.context.preferences.addons['cycles'].preferences;prefs.compute_device_type='OPTIX';prefs.refresh_devices()
for d in prefs.devices:d.use=d.type=='OPTIX'
s.cycles.device='GPU';s.cycles.samples=14;s.cycles.use_adaptive_sampling=False;s.cycles.max_bounces=3;s.cycles.glossy_bounces=2
if hasattr(s.cycles,'denoising_use_gpu'):s.cycles.denoising_use_gpu=True
s.cycles.denoiser='OPTIX';s.cycles.use_denoising=True;s.cycles.sample_clamp_indirect=3.0;s.cycles.use_animated_seed=False
s.render.use_persistent_data=True;s.render.resolution_x=1920;s.render.resolution_y=1080
s.render.image_settings.file_format='FFMPEG';s.render.ffmpeg.format='MPEG4';s.render.ffmpeg.codec='H264';s.render.ffmpeg.constant_rate_factor='HIGH';s.render.ffmpeg.ffmpeg_preset='GOOD'
s.render.filepath=str(root/'Worlds26_V6.mp4');s.render.use_file_extension=True
s.frame_start=2281;s.frame_end=3648;s.frame_set(2281)
assert s.camera.name.startswith('17')
s.render.use_motion_blur=True
s.render.motion_blur_shutter=.32
print('Rendering',s.camera.name,s.frame_start,s.frame_end,flush=True)
bpy.ops.render.render(animation=True)


