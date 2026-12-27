s = input().strip()
words = s.split()

result = []
for w in words:
    if not result or w != result[-1]:
        result.append(w)

print(" ".join(result))
