import os,bisect
n,=os.listdir('/input')
a=map(int,open('/input/'+n).read().split())
for i in range(next(a)):
 t=[]
 for i in range(next(a)):
  t[bisect.bisect_left(t,x):bisect.bisect_left(t,x)+1]=(x:=next(a)),
 print(len(t),file=open('/output/'+n[:-2]+'out','a'))