def move(a: list[int]) -> list[int]:
    write = len(a) - 1
    for read in range(len(a) - 1, -1, -1):
        if a[read] != 0:
            a[write] = a[read]
            write -= 1
    for i in range(write, -1, -1):
        a[i] = 0
    return a

a = list(map(int,input().split()))
print(move(a))  