def dem_so_ten(s):
    ds = s.split()
    t = 0
    for i in ds:
        if len(i) >= 2 and i.isalpha() and i.istitle():
            t += 1
    return t

s = input()
print(dem_so_ten(s))
