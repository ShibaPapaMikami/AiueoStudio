import numpy as np,networkx as nx,collections
def parts(t):
 d=np.load(t+'.npz',allow_pickle=True);P=d['p']*1000;G=nx.Graph();G.add_edges_from(d['e']);C=sorted(nx.connected_components(G),key=len,reverse=True);g=C[0]
 F=[list(f) for f in d['f']]; edges=collections.Counter(tuple(sorted((a,b))) for f in F for a,b in zip(f,f[1:]+f[:1]))
 return P,G,C,g,F,edges
if __name__=='__main__':
 for t in 'AB':
  P,G,C,g,F,edges=parts(t)
  print(t,len(C))
  for c in C:
   p=P[list(c)]
   if p.mean(0)[0]>=-1 and len(c)>5:print(len(c),min(c),p.min(0).round().astype(int),p.max(0).round().astype(int))
  L=nx.Graph();L.add_edges_from(e for e,n in edges.items() if n==1 and e[0] in g)
  for c in nx.connected_components(L):
   p=P[list(c)]
   if len(c)>4 and p.mean(0)[0]>-1:print('bound',len(c),p.min(0).round().astype(int),p.max(0).round().astype(int))
  print('nose',[(i,round(P[i,1]),round(P[i,2])) for i in g if abs(P[i,0])<1 and 240<P[i,2]<390 and P[i,1]<-270])

