def Collatz(a):
    t = 0
    while a > 1:
        if a%2 == 0:
            a//=2
        else:
            a = a*3+1
        t+=1
    return t
n = int(input())
min = 0
x = 0
for i in range(1,n+1):
    if Collatz(i) > x and i < min:
        x = Collatz(i)
        min = i
print(min,x)