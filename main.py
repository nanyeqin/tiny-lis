import os
from bisect import*
f=os.listdir('/input')[0]
a=map(int,open('/input/'+f).read().split())
w=open('/output/'+f[:-2]+'out','w')
for _ in[0]*next(a):
 n=next(a);d=[]
 for _ in[0]*n:x=next(a);j=bisect_left(d,x);d[j:j+1]=x,
 w.write(f'{len(d)}\n')
