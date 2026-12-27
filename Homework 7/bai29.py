a = list(map(int,input().split()))
t = [a[0]]
l = []
for i in range(1,len(a)):
    if a[i-1] < a[i]:
        l.append(a[i])
    else:
        t.append(l)
        l = []
print(t)