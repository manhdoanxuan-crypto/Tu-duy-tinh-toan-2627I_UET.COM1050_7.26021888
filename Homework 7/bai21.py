n, t = map(int, input().split())
days_in_month = [0, 31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
if 1 <= t <= 12 and 1 <= n <= days_in_month[t]:
    day_of_year = sum(days_in_month[1:t]) + n
    print(day_of_year)
else:
    print("invalid")
