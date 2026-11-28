def Max_Of_Two(a, b) -> int:
    if a > b:
        return a
    return b
a, b = map(int,input().split())
print(Max_Of_Two(a, b))