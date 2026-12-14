import os, bisect
n, = os.listdir('/input')
a = map(int, open('/input/'+n).read().split())
for i in range(next(a)):
    s = []
    for i in range(next(a)):
        i = bisect.bisect_left(s, x:=next(a));s[i: i + 1] = [x]
    print(len(s), file = open('/output/'+n[:-2]+'out','a'))