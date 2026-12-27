n = input()
for i in range(len(n)):
    if n[0] == '0':
        n.replace(n[0], "")
k = int(input())
max = -10**18
for i in range (len(n)- k):
    if int(n[i:i+k]) > max:
        max = int(n[i:i+k])
print(max)