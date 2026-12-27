s = input()
for i in range(len(a)-1,0,-1):
    for j in range(i-1,0,-1):
        if a[i] == a[j]:
            s = s.replace(a[i], "")
        else:
            break
print(s)