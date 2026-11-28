import math

def cp(a) -> bool:
    if a < 0:
        return False
    n = int(math.sqrt(a))
    return n*n == a
a = int(input())
print(cp(a))