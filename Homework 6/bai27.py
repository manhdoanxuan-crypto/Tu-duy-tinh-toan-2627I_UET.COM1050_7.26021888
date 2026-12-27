a = list(map(int, input().split()))
tang = all(a[i] < a[i + 1] for i in range(len(a) - 1))
giam = all(a[i] > a[i + 1] for i in range(len(a) - 1))
if len(a) > 1 and tang:
    print("Day tang thuc su")
elif len(a) > 1 and giam:
    print("Day giam thuc su")
else:
    print("Day vo danh")
