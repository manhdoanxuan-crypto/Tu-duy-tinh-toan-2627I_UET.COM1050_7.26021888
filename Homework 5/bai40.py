def inverted_triangle(n):
    return "\n".join(["*" * i for i in range(n, 0, -2)])
n = int(input())
print(inverted_triangle(n))