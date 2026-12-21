import bpy as b,numpy as np,sys
b.ops.wm.read_factory_settings(use_empty=True)
b.ops.import_scene.fbx(filepath=sys.argv[-1],use_anim=False)
objects=[o for o in b.context.scene.objects if o.type=='MESH']
if len(objects)!=1:raise ValueError('Expected one Smart Mesh head')
o=objects[0];m=o.data
if not 1800<len(m.vertices)<20000:raise ValueError('Expected a low-poly head')
np.savez('raw.npz',p=np.array([o.matrix_world@v.co for v in m.vertices]),e=[e.vertices[:] for e in m.edges],f=np.array([f.vertices[:] for f in m.polygons],object))
