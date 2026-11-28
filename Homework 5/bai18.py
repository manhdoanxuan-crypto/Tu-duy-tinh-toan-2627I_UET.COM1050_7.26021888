def sdx(x: int) -> bool:
    if x < 0:
        return False
    a = x
    t = 0
    while x > 0:
        t = t * 10 + x % 10
        x //= 10
    return a == t
x = int(input())
print(sdx(x))
