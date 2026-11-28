def armstrong(x: int) -> bool:
  if x < 0:
    return False
  st = str(x)
  n = len(st)
  total = sum(int(d) ** n for d in st)
  return total == x
x = int(input())
print(armstrong(x))