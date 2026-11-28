import math

def goc(x1, y1, x2, y2, x3, y3):
    bax, bay = x1 - x2, y1 - y2
    bcx, bcy = x3 - x2, y3 - y2
    a = bax * bcx + bay * bcy
    ba = math.hypot(bax, bay)
    bc = math.hypot(bcx, bcy)
    if ba == 0 or bc == 0:
        return 0.0
    cos = max(-1.0, min(1.0, a / (ba * bc)))
    return math.degrees(math.acos(cos))

x1, y1, x2, y2, x3, y3 = map(float, input().split())
print(goc(x1, y1, x2, y2, x3, y3))