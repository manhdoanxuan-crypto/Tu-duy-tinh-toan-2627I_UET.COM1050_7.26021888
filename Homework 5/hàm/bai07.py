def tinh(a: float, b: float, operat: str) -> float:
    if operat == '+':
        res = a + b
    elif operat == '-':
        res = a - b
    elif operat == '*':
        res = a * b
    elif operat == '/':
        if b == 0:
            raise ValueError("Không thể chia cho 0")
        res = a / b
    else:
        raise ValueError("Toán tử không hợp lệ")
    return round(res, 2)
a , b = float(input())
operate = input()
print(tinh(a,b,operate))