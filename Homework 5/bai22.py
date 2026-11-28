def tong(s: str) -> int:
  first_half = int(s[:3])
  second_half = int(s[3:])
  return first_half + second_half
s = input()
print(tong(s))