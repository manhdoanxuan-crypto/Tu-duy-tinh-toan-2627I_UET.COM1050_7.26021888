a = list(map(int,input().split()))
b = []
b.append(a[0])
for i in range (2,len(a)):
    t = a[0]
    for j in range (2,i):
        t+=a[j]
    b.append(t)
print(b)