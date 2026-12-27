import re
s = input()
a = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", s)]
print(sum(a))
if len(a) != 0:
    print(sum(a) / len(a))
