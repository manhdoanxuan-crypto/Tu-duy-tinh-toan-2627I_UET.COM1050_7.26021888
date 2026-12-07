def inverted_triangle(n):
    rows = []
    for i in range(n // 2 + 1):
        spaces = " " * i
        stars = "*" * (n - 2 * i)
        rows.append(spaces + stars)
    return "\n".join(rows)

n = int(input())
print(inverted_triangle(n))