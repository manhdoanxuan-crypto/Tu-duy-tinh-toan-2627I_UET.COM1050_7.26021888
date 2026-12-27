n = int(input())
dem = {}
for _ in range(n):
  ho_ten = input().strip()
  ten = ho_ten.split()[-1]
  dem[ten] = dem.get(ten, 0) + 1
t = ""
max = -1
for ten, l in dem.items():
  if l > max or (l == max and ten < t):
    max = l
    t = ten
print(t)