def snt(a):
    if a < 2:
        return False
    if a == 2 or a == 3:
        return True
    for i in range(2,int(a**0.5+1)):
        if a%i == 0:
            return False
    return True

n = int(input())
if n <= 3:
    print(0)
else:
    a = []
    t = []
    for i in range(2,n):
        if snt(i) == False:
            t.append(i)
        else:
            if len(t) > 0:
                a.append(t)
                t = []
max = 0
t= 0
for i in range(len(a)):
    if len(a[i]) > max:
        t = i
        max = len(a[i])
print(*a[t])