a,b,c,d = map(float, input().split())
if a == b == c == d == 0:
    print("Yes")
elif b%a == 0:
    q = b/a
    if q*b == c and q*c==d:
        print("Yes")
    else:
        print("No")
else:
    print("No")