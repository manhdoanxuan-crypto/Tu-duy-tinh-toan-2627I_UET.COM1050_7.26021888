a = list(map(int,input().split()))
max = -10*18
vt = 0
for i in range(len(a)):
    if a[i] > max:
        max = a[i]
        vt = i
print(vt+1)