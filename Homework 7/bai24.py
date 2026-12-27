s = input().split()
a = []
for w in s:
    if len(a) == 0 or w != a[-1]:
        a.append(w)
print(" ".join(a))