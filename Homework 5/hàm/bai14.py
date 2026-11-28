def tinh(a, b, op):
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        return a / b
a, b = map(float,input().split())
op = input()
print(tinh(a,b,op))