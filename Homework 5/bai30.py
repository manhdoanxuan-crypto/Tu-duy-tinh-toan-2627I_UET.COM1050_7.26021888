import math

def nt(n, k):
    if k < 0 or k > n:
        return 0
    return math.comb(n, k)

n , k = map(int,input().split())
print(nt(n, k))