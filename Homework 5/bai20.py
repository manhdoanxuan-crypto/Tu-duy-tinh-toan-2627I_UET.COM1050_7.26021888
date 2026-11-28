def detect_number_type(s: str) -> str:
    s = s.strip()
    try:
        int(s)
        return 'int'
    except ValueError:
        try:
            float(s)
            return 'float'
        except ValueError:
            return 'neither'
s = input()
print(detect_number_type(s))