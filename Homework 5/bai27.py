def count_non_zero_digits(a):
    d = 0
    for n in a:
        for ch in str(abs(n)):
            if ch != '0':
                d += 1
    return d

a = list(int,input().split())
print(count_non_zero_digits(a))