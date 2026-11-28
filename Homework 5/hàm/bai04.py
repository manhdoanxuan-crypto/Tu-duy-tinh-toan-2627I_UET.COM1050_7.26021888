import math

def shh(n: int) -> bool:
    if n <= 1:
        return False
    t = 1
    for i in range(2, int(math.isqrt(n)) + 1):
        if n % i == 0:
            t += i
            if i != n // i:
                total += n // i
    return t == n
n = int(input())
print(shh(n))