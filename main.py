import glob
L=open(f:=glob.glob('/input/*')[0]).read().split()[1:];O=open('/output/'+f[7:-2]+'out','w')
while L:
 r,c=map(int,L[:2]);w=c+1;g='#'.join(L[2:r+2])+'#'*w;L=L[r+2:]
 d={g.find('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x-w,x+w:
   if y not in d and g[y]!='#':d[y]=d[x]+1;q+=y,
 print(d.get(g.find('E'),-1),file=O)