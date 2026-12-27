def merge_arrays(a, b):
    bool = True
    if len(a) > 1 and a[0] > a[-1]:
        bool = False
    elif len(b) > 1 and b[0] > b[-1]:
        bool = False
    i, j = 0, 0
    res = []
    while i < len(a) and j < len(b):
        if bool:
            if a[i] <= b[j]:
                res.append(a[i])
                i += 1
            else:
                res.append(b[j])
                j += 1
        else:
            if a[i] >= b[j]:
                res.append(a[i])
                i += 1
            else:
                res.append(b[j])
                j += 1
    while i < len(a):
        res.append(a[i])
        i += 1
    while j < len(b):
        res.append(b[j])
        j += 1
    return res

a = list(map(int, input().split()))
b = list(map(int, input().split()))
print(*merge_arrays(a, b))
