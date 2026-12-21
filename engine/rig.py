from adapt import *
from cut import *
from scipy.spatial import cKDTree
V,VG,VC,vg,VF,vpick,vl=cut('V')
old=np.load('V.npz',allow_pickle=True);poses=old['poses']
for t in 'A':
 for radius,vertical in [(128,62),(133,65),(138,61),(126,66),(144,67),(121,62),(116,60),(112,56),(119,54),(116,68),(122,57)]:
  try:P,G,C,g,F,pick,l=cut(t,mid,radius,vertical)
  except (ValueError,IndexError):continue
  cutedges=collections.Counter(tuple(sorted((i,j))) for f,u in zip(F,pick) if not u for i,j in zip(f,f[1:]+f[:1]))
  if 65<pick.sum()<len(F)*.45 and all(cutedges[tuple(sorted((i,j)))]==1 for i,j in zip(l,l[1:]+l[:1])) and max(P[l,1])<-170 and min(P[l,0])<-85 and max(P[l,0])>85:break
 else:raise ValueError("No safe single mouth loop. Try height +/- 5 or another FBX")
 scale=np.array([.95*cfg['width'],.991,.948])
 offset=np.array([0,depth,mid-300*scale[2]])
 def comp(c):
  if c is g:return 0
  if not exact:
   q=P[list(c)];xx,yy,zz=q.mean(0);ww,dd,hh=np.ptp(q,axis=0)
   if len(c)>200 and zz<160:return 0
   if yy<-100 and abs(xx)>40:
    if zz>568 and ww>115 and hh<82:return 3
    if 435<zz<578 and not (abs(zz-516)<17 and 55<ww<175 and hh>72):return 2
   return -1
  if len(c)==64:return 3
  if len(c)>250 or (len(c) in [34,36] and P[list(c),2].mean()>480):return 2
  return -1
 mat={i:comp(c) for c in C for i in c}

 if not exact:
  tree=cKDTree(P)
  for c in C:
   if comp(c)==2 and len(c)>90:
    dd,jj=tree.query(P[list(c)]*[-1,1,1])
    for dist,j in zip(dd,jj):
     if dist<3:mat[j]=2
 FF=[];mm=[]
 for f,u in zip(F,pick):
  if u or mat[f[0]]<0:continue

  FF.append(f);mm.append(2 if sum(mat[j]==2 for j in f)>=len(f)-1 else 0 if f[0] in g else mat[f[0]])
 n=len(P)
 for i,u in enumerate(vpick):
  if u:FF.append([int(j+n) for j in VF[i]]);mm.append(int(old['mat'][i]))
 def loop(Q,L,z):
  L=list(L);k=np.argmax(Q[L,2]-abs(Q[L,0])*2);L=L[k:]+L[:k]
  if Q[L[1],0]<0:L=L[:1]+L[1:][::-1]
  return L
 a=loop(P,l,314);b=[i+n for i in loop(V,vl,297)]
 Q=np.vstack((P,V*scale+offset))
 def arc(L):
  x,y,z=Q[L].T;angle=np.unwrap(np.arctan2(x,(z-mid)*1.63));return np.r_[angle*.65+.35*np.arange(len(L))*2*np.pi/len(L),2*np.pi]
 A=arc(a);B=arc(b)
 i=j=0
 while i<len(a) or j<len(b):
  f=[a[i%len(a)],b[j%len(b)]]
  if j==len(b) or (i<len(a) and A[i+1]<B[j+1]):i+=1;f.append(a[i%len(a)])
  else:j+=1;f.append(b[j%len(b)])
  FF.append(f);mm.append(0)
 H=nx.Graph()
 for f in FF:H.add_edges_from(zip(f,f[1:]+f[:1]))
 seam=set(a+b);near=set.union(*(set(H[i]) for i in seam))-seam
 def smooth(q):
  for k in range(7):
   r=q.copy()
   for i in seam|near:
    w=.54 if i in seam else .15
    q[i]+=w*(r[list(H[i])].mean(0)-r[i])
  return q
 # distribute jaw and cheek motion by distance from the new boundary
 skin=list(set(j for i,f in enumerate(VF) if old['mat'][i]==0 for j in f))
 tree=cKDTree(V[skin]*scale+offset);dist,ids=tree.query(P,k=8)
 wt=1/(dist+5)**2;wt/=wt.sum(1)[:,None]
 motion=poses-poses[0]
 moves=(motion[:,np.array(skin)[ids]]*wt[None,:,:,None]).sum(2)*scale
 moves[:,P[:,2]>420]=0
 moves[:,P[:,2]<125]=0
 moves[7]=0
 x,y,z=P.T;x=abs(x)
 # upper/lower eyelids follow curved seam
 clip=lambda x:np.clip(x,0,1)
 target=487+19*((x-135)/97)**2
 w=clip((x-42)/28)*clip((263-x)/39)*clip((-y-100)/60)
 w*=clip((608-z)/65)*clip((z-422)/51)
 w[[i for i in range(n) if mat[i]!=0]]=0
 moves[7,:,2]=(target-z)*w*1.045
 moves[7,:,1]=(-285+.0032*(x-104)**2-y)*w*.74
 for c in C:
  if comp(c)==2:
   ix=list(c)
   moves[7,ix,2]=target[ix]-z[ix]+(z[ix]-521)*.114
   moves[7,ix,1]=(-288+.0035*(x[ix]-105)**2-y[ix])*.83

 if not exact:
  for i in g:
   if mat[i]==2:
    moves[7,i,2]=target[i]-z[i]+(z[i]-521)*.114
    moves[7,i,1]=(-288+.0035*(x[i]-105)**2-y[i])*.83
 for i in g:
  if 61<x[i]<220 and 465<z[i]<552 and y[i]<-156:
   moves[7,i,2]=target[i]-z[i]-.045*(z[i]-511)
   moves[7,i,1]=(-280+.0032*(x[i]-104)**2-y[i])*.78
 # move collar underneath the armor
 P[:,2]-=np.maximum(0,1-z/98)**1.5*193
 P[:,1]+=clip((160-z)/125)*42
 use=sorted(H);idx={j:i for i,j in enumerate(use)}
 keys=np.array([smooth(np.vstack((P+m,r*scale+offset)))[use] for m,r in zip(moves,poses)])
 for _ in range(6):
  rr=keys.copy()
  for j,(xx,yy,zz) in enumerate(rr[0]):
   if abs(xx)<46 and yy<-290 and 326<zz<370:
    w=.68*np.exp(-((zz-347)/16)**4-(xx/34)**4)
    keys[:,j]+=w*(rr[:,[idx[i] for i in H[use[j]]]].mean(1)-rr[:,j])
 print(t,'final',len(use),len(FF))
 import json
 json.dump(dict(f=[[idx[i] for i in f] for f in FF],m=mm,src=[int(i-n) for i in use],scale=scale.tolist(),offset=offset.tolist()),open(t+'.json','w'),default=int)
 out=json.load(open(t+'.json'))
 if exact and all(v in out['src'] for v in [-4803,-4804,-4806,-4805,-4809]):
  aa,bb,cc,dd,ee=[out['src'].index(v) for v in [-4803,-4804,-4806,-4805,-4809]]
  if [aa,bb,cc] in out['f']:out['f'][out['f'].index([aa,bb,cc])]=[aa,dd,ee,cc]
 edges=collections.Counter(tuple(sorted((i,j))) for f in out['f'] for i,j in zip(f,f[1:]+f[:1]))
 if any(edges[tuple(sorted((idx[i],idx[j])))]!=2 for h in (a,b) for i,j in zip(h,h[1:]+h[:1])):
  raise ValueError("Open or non-manifold seam")
 if not np.isfinite(keys).all():raise ValueError("Bad coordinates")
 json.dump(out,open(t+'.json','w'))
 json.dump(dict(source=cfg,calibrated=exact,eyeDepth=eyedepth,eyeX=float(cx*s),mouthZ=int(mid),offsetY=int(depth),radius=radius,vertical=vertical,vertices=len(use),faces=len(FF),seamEdges=len(a)+len(b),boundaryEdges=sum(k==1 for k in edges.values()),nonManifoldEdges=sum(k>2 for k in edges.values())),open('report.json','w'),indent=2)
 np.save(t+'Keys.npy',keys/1000)



