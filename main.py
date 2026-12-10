from bisect import*
import os
f=os.listdir('/input')[0]
m=map(int,open('/input/'+f).read().split());w=open('/output/'+f[:-2]+'out','w')
for _ in range(next(m)):
 d=[]
 for _ in range(next(m)):
  x=next(m);d[bisect_left(d,x):bisect_left(d,x)+1]=x,
 print(len(d),file=w)