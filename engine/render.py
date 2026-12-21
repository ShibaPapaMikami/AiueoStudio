import bpy as b,os,sys,json
tag=sys.argv[-1]
s=b.context.scene
p=b.context.preferences.addons['cycles'].preferences
p.compute_device_type='OPTIX';p.get_devices()
for d in p.devices:d.use=d.type=='OPTIX'
s.cycles.device='GPU';s.cycles.samples=8;s.cycles.use_denoising=True;s.cycles.denoiser='OPTIX'
if not any(d.use and d.type=='OPTIX' for d in p.devices):
 s.cycles.device='CPU';s.cycles.denoiser='OPENIMAGEDENOISE'
s.render.use_persistent_data=True;s.render.resolution_x=s.render.resolution_y=960;s.render.image_settings.compression=5
os.makedirs(tag,exist_ok=True)
for a in [0,45,75,90]:
 s.camera=b.data.objects['Front' if a==0 else 'View '+str(a)]
 for f in ([1,13,29,57,79,85,106,113,141,160] if 'test' in sys.argv else list(dict.fromkeys(json.load(open('frames.json'))))):
  path=os.path.abspath('%s/%d_%03d.png'%(tag,a,f))
  if 'test' not in sys.argv and os.path.exists(path):continue
  s.frame_set(f);s.render.filepath=path;b.ops.render.render(write_still=True)
