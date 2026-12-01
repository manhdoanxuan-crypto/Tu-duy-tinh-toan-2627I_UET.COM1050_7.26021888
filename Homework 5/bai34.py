def tong(n):
  if n <= 0:
    return 0

  t = 0
  for x in range(1, n + 1):
    s = str(x)
    if len(set(s)) == len(s):
      t += x
  return t
n = int(input())
print(tong(n))