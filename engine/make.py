exec(open('base.py').read())
import math
tag=sys.argv[-1];pop=tag=='B'
s.frame_set(1)
img=b.data.images.load(os.path.abspath('Knight_E.png'));img.pack()
import json,bmesh
d=json.load(open(tag+'.json'));keys=np.load(tag+'Keys.npy')
old=m;prev=old.shape_keys;action=prev.animation_data.action
m=b.data.meshes.new('SmartMesh '+tag+' | lip retopology');m.from_pydata(keys[0].tolist(),[],d['f'])
for mt in old.materials:m.materials.append(mt)
bl=b.data.materials.new('Cheek');bl.use_nodes=True;bl.node_tree.nodes.get('Principled BSDF').inputs[0].default_value=(.94,.073,.11,1)
m.materials.append(bl)
for f,mi in zip(m.polygons,d['m']):f.material_index=mi;f.use_smooth=True

keys[:,:,0]*=1-.08*np.clip((.13-keys[:,:,2])/.06,0,1)
for j,mi in enumerate(d['m']):
 if mi==2:
  pass
ix=list(set(i for f,mi in zip(d["f"],d["m"]) if mi==2 for i in f))
keys[:,ix,1]-=.003
keys[7,ix,1]-=.009
o.data=m
for k,q in zip(K,keys):
 new=o.shape_key_add(name=k.name,from_mix=False);new.data.foreach_set('co',np.ascontiguousarray(q.ravel(),'f'))
m.shape_keys.animation_data_create().action=action
m.shape_keys.animation_data.action_slot=prev.animation_data.action_slot
for group in [b.data.shape_keys,b.data.objects,b.data.materials,b.data.node_groups,[mt.node_tree for mt in m.materials]]:
 for item in group:
  if item.animation_data:
   for drv in item.animation_data.drivers:
    for var in drv.driver.variables:
     for tar in var.targets:
      if tar.id==prev:tar.id=m.shape_keys
for att in old.color_attributes:
 attr=m.color_attributes.new(name=att.name,type='FLOAT_COLOR',domain='POINT')
 for j,i in enumerate(d['src']):
  if i>=0:attr.data[j].color=att.data[i].color
  else:attr.data[j].color=att.data[500].color
uv=m.uv_layers.new(name='Knight UV')
for l in m.loops:
 i=d['src'][l.vertex_index];uv.data[l.index].uv=(.5,.5)
for ob in list(s.objects):
 if ob.name.startswith('Sclera'):b.data.objects.remove(ob,do_unlink=True)
par=b.data.objects.new('Oral fit '+tag,None);s.collection.objects.link(par);par.location=Vector(d['offset'])/1000;par.scale=d['scale']
for ob in s.objects:
 if 'tooth' in ob.name or ob.name.startswith(('Tongue','Inner mouth')):ob.parent=par
report=json.load(open('report.json'))
for sign in [-1,1]:
 pp=[];ff=[];uvs=[];mi=[]
 for iris in [False,True]:
  start=len(pp)
  for j in range(12):
   r=(j+.001)/11.001
   for i in range(64):
    a=i*math.tau/64
    dx=math.cos(a)*r*(42 if iris else 94)
    dz=math.sin(a)*r*(44 if iris else 82)
    x=(140 if report["calibrated"] else report["eyeX"])+dx;z=516+dz
    y=report["eyeDepth"]-251+.0043*(x-103)**2+.0065*dz**2+.016*max(0,x-163)**2-(2 if iris else 0)
    pp.append((sign*x/1000,y/1000,z/1000));uvs.append(((627+sign*(173+dx*1.13))/1254,1-(588-dz*1.085)/1254))
    if j:
     v=start+64*j+i;u=start+64*j+(i+1)%64
     ff.append([v-64,v,u,u-64][::sign]);mi.append(int(iris))
 eye=b.data.meshes.new('Eye surface');eye.from_pydata(pp,[],ff);eye.materials.append(b.data.materials['Sclera | Porcelain']);eye.materials.append(m.materials[1])
 eu=eye.uv_layers.new()
 for l in eye.loops:eu.data[l.index].uv=uvs[l.vertex_index]
 for f,idx in zip(eye.polygons,mi):f.material_index=idx;f.use_smooth=True
 ob=b.data.objects.new('Eye '+str(sign),eye);s.collection.objects.link(ob)
 dr=ob.driver_add('location',1).driver;var=dr.variables.new();var.name='blink';var.type='SINGLE_PROP';tar=var.targets[0];tar.id_type='KEY';tar.id=m.shape_keys;tar.data_path=m.shape_keys.key_blocks[-1].path_from_id('value');dr.expression='.035*blink**8' if report['calibrated'] else '.066*blink**5'
 # fine closed-lid line
 pts=[];faces=[]
 for j in range(49):
  u=j/48;x=68+178*u;y=-296+.0036*(x-108)**2;z=487+19*((x-134)/96)**2
  for k in range(8):
   a=k*math.tau/8;r=(math.sin(math.pi*u)**.74)*4.9
   pts.append((sign*x/1000,(y+r*math.cos(a))/1000,(z+r*math.sin(a))/1000))
   if j:
    v=j*8+k;w=j*8+(k+1)%8;faces.append([v-8,w-8,w,v])
 line=b.data.meshes.new('Lid margin');line.from_pydata(pts,[],faces);line.materials.append(m.materials[2])
 ob=b.data.objects.new('Lid margin '+str(sign),line);s.collection.objects.link(ob)
 dr=ob.driver_add('location',1).driver;var=dr.variables.new();var.name='blink';var.type='SINGLE_PROP';tar=var.targets[0];tar.id_type='KEY';tar.id=m.shape_keys;tar.data_path=m.shape_keys.key_blocks[-1].path_from_id('value');dr.expression='.14*(1-blink**3)'
s.frame_set(1)
o.name='Tripo Head'+' | E base'
def shader(mt):
 return next(n for n in mt.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
next(n for n in m.materials[1].node_tree.nodes if n.type=='TEX_IMAGE').image=img
shader(m.materials[1]).inputs['Emission Strength'].default_value=.48
hair=b.data.materials['tripo_mat_6de9895d']
def color(mt,col):
 for pin in ['Base Color','Emission Color']:shader(mt).inputs[pin].default_value=(*col,1)
if pop:
 color(m.materials[2],(.036,.006,.066));color(m.materials[3],(.65,.024,.14))
def grade(mt,palette):
 nt=mt.node_tree;sh=shader(mt)
 out=sh.inputs[0].links[0].from_socket
 n=nt.nodes.new('ShaderNodeValToRGB');n.location=(-320,-520)
 ramp=n.color_ramp;ramp.elements.remove(ramp.elements[1])
 for i,(t,c) in enumerate(palette):
  el=ramp.elements.new(t) if i else ramp.elements[0];el.position=t;el.color=(*c,1)
 nt.links.new(out,n.inputs[0])
 for pin in ['Base Color','Emission Color']:nt.links.new(n.outputs[0],sh.inputs[pin])
if pop:
 grade(hair,[(0,(.05,.003,.077)),(.16,(.27,.006,.115)),(.34,(.69,.029,.13)),(.38,(.99,.14,.24)),(.62,(1,.27,.29)),(.68,(1,.62,.32)),(1,(1,.89,.68))])
 grade(m.materials[0],[(0,(.1,.01,.03)),(.28,(.79,.14,.16)),(.52,(1,.39,.32)),(.8,(1,.57,.46)),(1,(1,.77,.58))])
else:
 grade(hair,[(0,(.04,.014,.012)),(.16,(.32,.109,.074)),(.4,(.72,.314,.212)),(.68,(1,.59,.44)),(1,(1,.86,.72))])
def metal(name,col):
 mt=b.data.materials.new(name);mt.use_nodes=True;sh=shader(mt);color(mt,col);sh.inputs['Metallic'].default_value=.74;sh.inputs['Roughness'].default_value=.3
 return mt
steel=metal('Gorget',(.045,.038,.18) if pop else (.115,.091,.089))
trim=metal('Fillet',(.95,.55,.105) if pop else (.59,.51,.47))
def ring(name,rows,mt):
 N=192;pts=[];faces=[]
 for z,r,dip in rows:
  for j in range(N):
   a=2*math.pi*j/N
   pts.append((r*1.08*math.sin(a),.082-r*1.15*math.cos(a),z+.033-dip*math.exp(-14*abs(math.sin(a/2)))))
   if len(pts)>N:
    v=len(pts)-1;w=v+1 if j<N-1 else v-N+1;faces.append((v-N,w-N,w,v))
 mesh=b.data.meshes.new(name);mesh.from_pydata(pts,[],faces);mesh.materials.append(mt)
 for f in mesh.polygons:f.use_smooth=True
 ob=b.data.objects.new(name,mesh);s.collection.objects.link(ob)
ring('Neck guard',[(-.48,.96,.04),(-.068,.34,.04),(-.014,.232,.042),(.015,.2,.045),(.13,.191,.127),(.14,.19,.127),(.14,.173,.127),(.115,.17,.127)],steel)
for z,r,d in [(.14,.187,.127),(.114,.194,.105),(.003,.216,.044),(-.025,.26,.048)]:
 ring('Inlay',[(z+.006*math.sin(a),r+.007*math.cos(a),d) for a in np.linspace(0,math.tau,13)],trim)
plate=metal('Brushed graphite',(.22,.192,.18))
def strip(name,fn,mat,N=96,L=36):
 vs=[fn(i/N,j/L) for i in range(N+1) for j in range(L+1)]
 faces=[]
 for i in range(N):
  for j in range(L):
   v=i*(L+1)+j;faces.append((v,v+1,v+L+2,v+L+1))
 mesh=b.data.meshes.new(name);mesh.from_pydata(vs,[],faces);mesh.materials.append(mat)
 for f in mesh.polygons:f.use_smooth=True
 obj=b.data.objects.new(name,mesh);s.collection.objects.link(obj)
 return obj
for side in (-1,1):
 def shell(u,v,dr=0):
  a=math.pi*(u-.5)*1.27
  h=.285-.045*v+.020*math.sin(v*math.pi)+dr
  return (side*(.306+.49*v+.034*math.cos(a)),.042+h*1.13*math.sin(a),-.287+h*math.cos(a)-.295*max(v,0)**1.8)
 strip('Shoulder guard',shell,plate)
 for t,r in [(.008,.016),(.09,.006),(.39,.01),(.42,.004),(.78,.012)]:
  strip('Rolled silver',lambda u,v:shell(u,t+math.sin(v*math.tau)*r*2,r*math.cos(v*math.tau)+.003),trim,96,12)
 for u in [.16,.254,.35]:
  b.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=.009,location=shell(u,.055,.005))
  b.context.object.data.materials.append(trim)
for z,r,dip in [(-.071,.333,.046)]:
 ring('Breastplate edge',[(z+.006*math.sin(a),r+.006*math.cos(a),dip) for a in np.linspace(0,math.tau,13)],trim)

h=next(a for a in s.objects if 'Hair' in a.name)
for v in h.data.vertices:
 x,y,z=v.co
 w=math.exp(-((x-.082)/.265)**2-((z-.854)/.288)**4-((y+.305)/.39)**4)
 v.co.x-=.101*w
 v.co.z+=.009*w
 v.co.y-=.033*w
h.data.update()
b.data.objects['Studio fill'].data.energy=3.2
b.data.objects['Area.001'].data.energy=19
b.data.objects['Catchlight'].data.energy=1.0
for ob in s.objects:
 if ob.type=='LIGHT' and ob.name=='Studio fill':ob.data.energy=2.8
s.camera=b.data.objects['Front']
for cam in s.objects:
 if cam.type=='CAMERA':
  cam.data.ortho_scale=1.44;cam.location.z=.45
exec(open('finish.py',encoding='utf-8-sig').read())
s.render.filepath='//frames/'
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Animation.blend'),compress=True)

