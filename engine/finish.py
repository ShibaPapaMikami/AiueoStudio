# Matched, continuous upper dental arch. Inherit the central tooth's vowel driver.
tooth=b.data.objects['Upper tooth']
for obj in list(s.objects):
 if obj.name.startswith('Upper tooth.') :b.data.objects.remove(obj,do_unlink=True)
verts=[];faces=[]
for i in range(97):
 x=(i/48-1)*.067
 y=-.260+.0118*(x*1000)**2/1000
 bottom=.292+.00185*(x*1000)**2/1000
 for dy,dz in [(-.007,0),(.007,0),(.007,.027),(-.007,.027)]:
  verts.append((x,y+dy,bottom+dz))
 if i:
  for k in range(4):
   a=4*i+k;c=4*i+(k+1)%4
   faces.append([a-4,c-4,c,a])
faces.extend([[0,1,2,3],[387,386,385,384]])
mesh=b.data.meshes.new('Continuous upper enamel')
mesh.from_pydata(verts,[],faces)
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(mesh);bm.free()
mesh.materials.append(b.data.materials['Ivory'])
tooth.data=mesh;tooth.location=(0,0,0);tooth.rotation_euler=(0,0,0)
tooth.name='Upper tooth | continuous'
tooth.modifiers[0].width=.0018;tooth.modifiers[0].segments=4
for face in mesh.polygons:face.use_smooth=True
tooth.modifiers.new('Enamel normals','WEIGHTED_NORMAL')
# Close the globe behind the visible white and separate the iris layer.
for obj in list(s.objects):
 if not obj.name.startswith('Eye '):continue
 for iris_layer in (True,False):
  part=obj.copy() if iris_layer else obj
  if iris_layer:
   part.data=obj.data.copy();s.collection.objects.link(part)
   part.name='Iris '+obj.name[-2:].strip()
  bm=bmesh.new();bm.from_mesh(part.data)
  bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index!=int(iris_layer)],context='FACES')
  bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.00002)
  if not iris_layer:
   edge=[e for e in bm.edges if e.is_boundary]
   rim={v for e in edge for v in e.verts}
   center=sum((v.co for v in rim),Vector())/len(rim)
   back=bm.verts.new(center+Vector((0,.070,0)))
   for e in edge:
    face=bm.faces.new([e.verts[1],e.verts[0],back]);face.smooth=True
   bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
   assert all(e.is_manifold for e in bm.edges)
  bm.to_mesh(part.data);bm.free();part.data.update()
# Independent linear-space palette, with no input FBX textures.
palette=json.load(open('palette.json',encoding='utf-8-sig'))
for name,(base,emit,power) in palette.items():
 mt=b.data.materials[name];sh=shader(mt)
 for slot,col in [('Base Color',base),('Emission Color',emit)]:
  for link in list(sh.inputs[slot].links):mt.node_tree.links.remove(link)
  sh.inputs[slot].default_value=(*col,1)
 sh.inputs['Emission Strength'].default_value=power
 mt.diffuse_color=(*base,1)

