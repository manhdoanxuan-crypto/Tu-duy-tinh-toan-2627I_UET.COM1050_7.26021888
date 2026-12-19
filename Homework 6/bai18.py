n, m, k = map(int, input().split())
a = []
for _ in range(n):
    row = list(map(int, input().split()))
    a.append(row)
tong_cot_k = 0
if 0 <= k < m:
    for i in range(n):
        tong_cot_k += a[i][k]
tong_hang_k = 0
if 0 <= k < n:
    for j in range(m):
        tong_hang_k += a[k][j]
print(tong_cot_k)
print(tong_hang_k)
