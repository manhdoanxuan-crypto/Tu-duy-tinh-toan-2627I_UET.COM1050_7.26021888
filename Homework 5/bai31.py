def tong(n):
    return sum(i * i for i in range(1, n + 1))

n = int(input())
print(tong(n))