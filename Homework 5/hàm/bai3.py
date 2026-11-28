def nt(a):
    t = 0
    if n <=1:
        return "No"
    if n == 2:
        return "Yes"
    for i in range(2,int(a**0.5)+1,1):
        if a%i==0:
            t+=1
    if t == 0:
        return "Yes"
    else:
        return "No"
a = int(input())
print(nt(a))