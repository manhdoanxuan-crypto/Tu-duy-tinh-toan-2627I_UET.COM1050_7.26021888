a = list(map(int,input().split()))
c = {}
for x in a:
  if x in c:
    c[x]+=1
  else:
    c[x] = 1
y = 0
for x in c:
  f = c[x]
  if f > x:
    y+= (f-x)
  elif f < x:
    y +=f
if y == 0:
  print("YES")
else:
  print(y)