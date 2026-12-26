a = list(map(int,input().split()))
m = -1
max = -10**18
for i in range (len(a)):
    if a[i] > max:
        max = a[i]
        m = i
print(m+1)