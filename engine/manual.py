import bpy as b,os,sys
s=b.context.scene
o=b.data.objects['Tripo '+sys.argv[-1]+' | E base']
K=o.data.shape_keys.key_blocks
for idx,f in enumerate([1,13,29,57,85,113,141]):
 s.frame_set(f)
 assert K[[1,7,2,3,4,5,6][idx]].value>.99
 print(f,[round(k.value,3) for k in K])
print([(i.name,i.size[:],bool(i.packed_file)) for i in b.data.images])
s.frame_set(1)
o.data.shape_keys.animation_data_clear()
for i,k in enumerate(K):k.value=float(i==1)
for obj in s.objects:obj.select_set(False)
o.select_set(True);b.context.view_layer.objects.active=o
for area in b.context.screen.areas:
 if area.type=='PROPERTIES':area.spaces.active.context='DATA'
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Manual.blend'),compress=True)


