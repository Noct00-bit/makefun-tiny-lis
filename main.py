import os,bisect
t,=os.listdir('/input')
a=map(int,open('/input/'+t).read().split())
s=open('/output/'+t[:-2]+'out','w')
for i in range(next(a)):
 t=[]
 for i in range(next(a)):
  t[bisect.bisect_left(t,n):bisect.bisect_left(t,n)+1]=(n:=next(a)),
 print(len(t),file=s)