s = input().split()
a = []
for i in s:
    for r in i:
        for j in range (len(r)):
            t = ''
            if s[j].isdigit():
                t+=s[j]
            else:
                if t != '':
                    a.append(int(t))
                    t = ''
print(a)