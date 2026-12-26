a = list(map(int,input().split()))
x = int(input())
for i in a:
    if i < x:
        a.remove(i)
print(*a)