a = list(map(int,input().split()))
t = []
l = [a[0]]
for i in range(1,len(a)):
    if a[i-1] < a[i]:
        l.append(a[i])
    else:
        t.append(l)
        l = [a[i]]
t.append(l)
max = 0
vt= 0
for i in range(len(t)):
    if len(t[i]) > max:
        max = len(t[i])
        vt = i
print(*t[vt])