t = tuple(map(int,input().split()))
k = int(input())
k = k% len(t)
if k == 0:
    print(t)
else:
    print(t[k:]+t[0:k-1])