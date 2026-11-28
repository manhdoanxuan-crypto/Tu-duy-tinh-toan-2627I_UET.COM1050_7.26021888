def divide_with_remainder(dividend, divisor):
    q = dividend // divisor
    r = dividend % divisor
    return (q, r)
dividend, divisor = map(float,input().split())
print(divide_with_remainder(dividend, divisor))