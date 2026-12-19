n = int(input())
a = []
for i in range(n):
    row = list(map(int, input().split()))
    a.append(row)
for i in range(n):
    print(a[i][i], end=" ")
print()
for i in range(n):
    print(a[i][n - 1 - i], end=" ")