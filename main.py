import os, bisect
n, = os.listdir('/input')
a = map(int, open('/input/'+n).read().split())
for i in range(next(a)):
    s = []
    for i in range(next(a)):
        i = bisect.bisect_left(s, y:=next(a));s[i: i + 1] = y,
    print(len(s), file = open('/output/'+n[:-2]+'out','a'))