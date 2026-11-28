def hd(x: int, y: int) -> int:
    return (x ^ y).bit_count()
x,y = map(int,input().split())
print(hd(x,y))