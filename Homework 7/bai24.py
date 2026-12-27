s = input().strip()
tu = s.split()
a = []
for w in tu:
    if not a or w != a[-1]:
        a.append(w)
print(" ".join(a))
