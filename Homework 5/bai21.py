def is_one_product_of_others(a, b, c) -> bool:
  return (a == b * c) or (b == a * c) or (c == a * b)

a, b, c =map(int,input().split())
print(is_one_product_of_others(a, b, c))