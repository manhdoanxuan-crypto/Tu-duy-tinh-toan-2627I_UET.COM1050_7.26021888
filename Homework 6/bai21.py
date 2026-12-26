a = input().split()
d = {}
for index, word in enumerate(a):
    if word not in d:
        d[word] = []
b = {word: tuple(indices) for word, indices in d.items()}
print(b)
