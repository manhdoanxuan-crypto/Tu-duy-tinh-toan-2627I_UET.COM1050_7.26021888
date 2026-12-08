a = list(map(int,input().split()))
d = {'positive':[],'negatives':[], 'zeros':[]}
for i in a:
    if i < 0:
        d['negatives'].append(i)
    elif i == 0:
        d['zero'].append(i)
    else:
        d['positives'].append(i)
print(d)