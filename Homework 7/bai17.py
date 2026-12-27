a = eval(input())
d = {}
l = []
bool = False
for i in a:
  if i not in d:
    d[i] = 1
  else:
    d[i]+=1
for key in d:
  if d[key] > len(a)//2:
    l.append(i)
    bool = True
if bool == False:
  print(" ")
else:
  for i in l:
    print(i,end= " ")