import os,bisect
t,=os.listdir('/input')
w=map(int,open('/input/'+t).read().split())
v=open('/output/'+t[:-2]+'out','w')
for i in range(next(w)):
 t=[]
 for i in range(next(w)):
  t[bisect.bisect_left(t,u):bisect.bisect_left(t,u)+1]=(u:=next(w)),
 print(len(t),file=v)