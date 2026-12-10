from bisect import*
import os
f=os.listdir('/input')[0]
m=map(int,open('/input/'+f).read().split());w=open('/output/'+f[:-2]+'out','w')
for _ in range(next(m)):
 d=[]
 for _ in range(next(m)):
  x=next(m);j=bisect_left(d,x);d[j:j+1]=x,
 print(len(d),file=w)