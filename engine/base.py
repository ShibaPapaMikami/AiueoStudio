import bpy as b,numpy as np,sys,os
from mathutils import Vector
s=b.context.scene;o=b.data.objects['Knight | E base'];m=o.data;K=m.shape_keys.key_blocks
M=np.array(o.matrix_world);inv=np.linalg.inv(M)
def get(k):
 x=np.empty(len(m.vertices)*3,'f');k.data.foreach_get('co',x)
 return (x.reshape(-1,3)@M[:3,:3].T+M[:3,3])*1000
