import math

def shh(n: int):
    if n <= 1:
        return "No"
    t = 1
    for i in range(2, int(math.isqrt(n)) + 1):
        if n % i == 0:
            t += i
            if i != n // i:
                t += n // i
    if t == n:
        return "Yes"
    else:
        return "No"
n = int(input())
print(shh(n))