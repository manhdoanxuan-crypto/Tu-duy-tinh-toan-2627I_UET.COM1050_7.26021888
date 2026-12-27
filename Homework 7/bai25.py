n = input()
k = int(input())
max = -10**18
for i in range (len(n)- k):
    if int(n[i:i+k]) > max:
        max = int(n[i:i+k])
print(max)