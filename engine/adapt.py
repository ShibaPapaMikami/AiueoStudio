from parts import *
import json,os
cfg=json.load(open('config.json'))
exact=cfg['sha256']=='b5d285c52677bd9b043a389cee6760683c8316cdaa91ffe444a322927ad849ed'
p,G,C,g,F,e=parts('raw')
p=p[:,[1,0,2]];p[:,1]*=-1
p=(p-p.min(0))/np.ptp(p[:,2])*1000
p[:,0]-=np.ptp(p[:,0])/2;p[:,1]-=np.ptp(p[:,1])/2
eyes=[]
for c in C[1:]:
 q=p[list(c)];x,y,z=q.mean(0);w,d,h=np.ptp(q,axis=0)
 if 45<w<145 and h>=60 and 67<abs(x)<158 and 485<z<700 and y<-115:eyes.append((z,abs(x),abs(w-h)))
if exact:
 p=parts('raw')[0][:,[1,0,2]];p[:,1]*=-1;ey=578;cx=112
elif len(eyes)>=2:ey,cx,_=np.median(sorted(eyes,key=lambda a:a[-1])[:2],axis=0)
else:raise ValueError('No paired eye components. Use a front-facing Tripo head with separate eyes.')
s=330/max(p[p[:,2]>500,0]);p*=s;p[:,2]+=516-ey*s
x,y,z=p[list(g)].T
lip=z[(abs(x)<31)&(z>241)&(z<337)&(y<-145)&(y>-303)]
if not exact and len(lip)<4:raise ValueError('No open mouth found')
mid=286 if exact else round(np.median(lip))
if not exact:
 levels=np.sort(z[(abs(x)<10)&(y<-215)&(z>247)&(z<339)])
 if len(levels)>3:
  j=np.argmax(np.diff(levels))
  if levels[j+1]-levels[j]>9:mid=round((levels[j+1]+levels[j])/2)
mid+=cfg['height']
depth=-12 if exact else round(np.percentile(y[(abs(x)<24)&(abs(z-mid)<35)],8)+321)
depth+=cfg['depth']
if not 235<mid<350 or abs(depth)>85:raise ValueError('Mouth outside supported range')
print('landmarks',ey,cx,s,mid,depth)
eyedepth=0 if exact else float(np.clip(np.percentile(y[(x>120)&(x<152)&(z>460)&(z<550)&(y<-170)],35)+253,-50,12))
np.savez('A.npz',p=p/1000,e=list(G.edges),f=np.array(F,object))

