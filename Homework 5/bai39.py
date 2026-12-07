def rectangle_of_char(n, m, c):
    row = str(c) * n
    return "\n".join([row] * m)
n,m,c = map(int,input().split())
print(rectangle_of_char(n, m, c))
