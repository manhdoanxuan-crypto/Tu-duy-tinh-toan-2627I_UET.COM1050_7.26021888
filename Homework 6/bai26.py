a = list(map(int, input().split()))
x = int(input())
vt = [i for i in range(len(a)) if a[i] < x]
if not vt:
    print(-1)
else:
    print(*vt)
