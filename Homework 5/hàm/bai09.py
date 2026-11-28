def tong(n):
    t = 0
    while n:
        t+=n%10
        n//=10
n = int(input())
print(tong(n))