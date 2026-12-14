import os,re
from collections import deque
p=next(os.scandir('/input')).path
o=open('/output/'+p[7:-2]+'out','w')
for m in re.findall('[^\d]*S[^\d]*',open(p).read()):
 a=m.strip().split('\n');w=len(a[0])+1;g='#'.join(a)+'#'*w
 d={g.find('E'):0};q=deque(d)
 while q:
  x=q.popleft()
  for y in x-1,x+1,x-w,x+w:
   if y not in d and g[y]!="#":d[y]=d[x]+1;q.append(y)
 print(d.get(g.find('S'),-1),file=o)
