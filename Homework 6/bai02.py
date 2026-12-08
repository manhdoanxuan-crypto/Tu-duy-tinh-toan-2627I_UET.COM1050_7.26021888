a = list(map(int,input().split()))
b = []
b.append(a[0])
for i in range (1,len(a)):
    t = 0
    for j in range (1,i):
        t+=a[i]
    b.append(t)
print(b)