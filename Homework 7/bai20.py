a = list(map(int, input().split()))
k = int(input())
s = 0
for x in a:
    if len(str(x)) == k:
        s += x
print(s)
