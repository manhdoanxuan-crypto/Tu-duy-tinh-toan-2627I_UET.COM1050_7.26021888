def inverted_triangle(n):
    return "\n".join([" " * j + "*" * i for i in range(n, 0, -2) for j in range(0, n+1//2)])
n = int(input())
print(inverted_triangle(n))