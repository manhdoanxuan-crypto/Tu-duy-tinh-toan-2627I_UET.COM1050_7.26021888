s = input().split()
a = []
for i in s:
    for j in range (len(i)):
        t = ''
        if s[j].isdigit():
            t+=s[j]
        else:
            a.append(int(t))
            t = '0'
print(a)