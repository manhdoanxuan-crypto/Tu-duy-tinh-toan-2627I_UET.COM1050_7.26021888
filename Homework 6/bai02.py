a = list(map(int,input().split()))
b = []
b.append(a[0])
for i in range (1,len(a)):
    t = a[0]
    for j in range (1,i):
        t+=a[j]
    b.append(t)
print(b)