import math

def ktra(a, b, c):
    if a <= 0 or b <= 0 or c <= 0:
        return False
    sides = sorted([a, b, c])
    return math.isclose(sides[0]**2 + sides[1]**2, sides[2]**2)

a,b,c = map(float,input().split())
print(ktra(a,b,c))