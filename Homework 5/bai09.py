def tong(n):
    if n == 0:
        return 0
    t = 0
    while n:
        t+=n%10
        n//=10
    return t
n = int(input())
print(tong(n))