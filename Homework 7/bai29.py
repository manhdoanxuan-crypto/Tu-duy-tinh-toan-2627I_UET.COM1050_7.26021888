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
print(t)