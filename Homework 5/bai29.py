def max_min_three(a, b, c):
    return [max(a, b, c), min(a, b, c)]

a, b, c = map(int,input().split())
print(max_min_three(a, b, c))