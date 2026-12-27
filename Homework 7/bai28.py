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
    for i in range(2,n):
        t = []
        for j in range(i+1,n):
            if snt(j) == False:
                t.append(j)
            else:
                a.append(t)
                i = j
                t = []
                break
print(a)