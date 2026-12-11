import os
from bisect import*
f=os.listdir('/input')[0]
a=[*map(int,open('/input/'+f).read().split())]
i=1;o=[]
for _ in a[0]*[0]:
 n=a[i];i+=1;d=[]
 for x in a[i:i+n]:
  j=bisect_left(d,x);d[j:j+1]=[x]
 i+=n;o+=[f'{len(d)}']
open('/output/'+f[:-3]+'.out','w').write('\n'.join(o))
