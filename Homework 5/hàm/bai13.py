def max_of_two(a, b):
    if a > b:
        return a
    return b
a, b = map(int,input().split())
print(max_of_two(a, b))