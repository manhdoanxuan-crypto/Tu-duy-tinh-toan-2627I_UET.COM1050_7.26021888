def gt(n):
    t = 1
    for i in range (1,n+1,1):
        t= t*i
    return t
n = int(input())
print(gt(n))