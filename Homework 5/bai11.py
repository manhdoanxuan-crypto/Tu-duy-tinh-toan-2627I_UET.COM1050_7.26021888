def chia(a, b):
    return (a * b) % 10 == 0
a, b = map(int,input().split())
print(chia(a,b))
