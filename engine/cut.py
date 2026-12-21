from parts import *
def cut(t,mid=286,R0=128,D0=62):
 P,G,C,g,F,edges=parts(t)
 x,y,z=P.T
 V=t=='V'
 Z=297 if V else mid-2
 R=105 if V else R0
 D=58 if V else D0
 centers=np.array([P[f].mean(0) for f in F])
 a,b,c=centers.T
 inn=(a/R)**2+((c-Z)/D)**2<1
 pick=inn & (b<-195)
 if V:pick|=np.load('V.npz',allow_pickle=True)['mat']==4
 def bounds(pick):
  L=nx.Graph()
  for f,u in zip(F,pick):
   if u:
    for i,j in zip(f,f[1:]+f[:1]):
     if L.has_edge(i,j):L.remove_edge(i,j)
     else:L.add_edge(i,j)
  return L
 L=bounds(pick)
 loops=nx.cycle_basis(L)
 for l in sorted(loops,key=len,reverse=True)[:5]:
  print(t,len(l),P[l].min(0).round(),P[l].max(0).round())
 l=max(loops,key=lambda l:np.ptp(P[l,0]))
 G2=G.copy();G2.remove_nodes_from(l)
 outer=nx.node_connected_component(G2,int(z.argmax()))
 pick=np.array([all(i not in outer for i in f) and f[0] in g for f in F])
 if V:print('mat missing',np.sum((np.load('V.npz',allow_pickle=True)['mat']==4)&~pick))
 print('final',sum(pick),[len(i) for i in nx.cycle_basis(bounds(pick))],[(round(x),round(y),round(z)) for x,y,z in P[l] if x>=0])
 return P,G,C,g,F,pick,l
if __name__=='__main__':
 for t in 'VAB':cut(t,mid=286,R0=128,D0=62)


