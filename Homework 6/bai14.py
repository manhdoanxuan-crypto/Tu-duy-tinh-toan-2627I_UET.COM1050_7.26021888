a = list(map(int,input().split()))
b = list(map(int,input().split()))
d = []
if len(a) >= len(b):
    for i in a:
        if i in b and i not in d:
            d.append(i)
else:
    for i in b:
        if i in a and i not in d:
            d.append(i)
d.sort()
print(d)