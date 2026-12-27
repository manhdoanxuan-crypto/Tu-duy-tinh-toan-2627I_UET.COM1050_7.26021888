s = input()
a = []
for w in s:
    if len(a) == 0 or w != a[-1]:
        a.append(w)
for i in a:
    print(i,end = "")