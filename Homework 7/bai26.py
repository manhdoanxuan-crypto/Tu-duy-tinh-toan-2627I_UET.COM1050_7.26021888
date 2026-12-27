import re
s = input()
a = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", s)]
print(sum(a))
print(sum(a) / len(a))
