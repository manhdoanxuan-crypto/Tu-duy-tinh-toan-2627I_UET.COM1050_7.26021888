import math

def are_collinear(x1: float, y1: float, x2: float, y2: float, x3: float, y3: float) -> bool:
  a = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
  return math.isclose(a, 0.0, abs_tol=1e-9)
x1, y1, x2, y2, x3 , y3 = map(float,input().split())
print(are_collinear(x1,y1,x2,y2,x3,y3))