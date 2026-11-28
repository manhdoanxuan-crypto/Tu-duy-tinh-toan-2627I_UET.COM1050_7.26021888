def quadratic_roots_count(a: float, b: float, c: float) :
  if a == 0:
    if b == 0:
      if c != 0:
        return 0 
      else:
        return "Vo so nghiem"
    return 1
  d = b**2 - 4 * a * c
  if d > 0:
    return 2
  elif d == 0:
    return 1
  else:
    return 0
a , b , c =map(float,input().split())
print(quadratic_roots_count(a,b,c))