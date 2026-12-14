import os
f=os.listdir('/input')[0];L=open('/input/'+f).read().split();i=1;O=open('/output/'+f[:-2]+'out','w')
while L[i:]:
 r,c=int(L[i]),int(L[i+1]);w=c+1;i+=2;g='#'*w+'\n'.join(L[i:i+r]);i+=r;d={g.index('S'):0};q=[*d]
 for x in q:
  for y in(x-1,x+1,x-w,x+w):
   if g[y:y+1]not in'#\n'and y not in d:d[y]=d[x]+1;q+=[y]
 print(d.get(g.index('E'),-1),file=O)