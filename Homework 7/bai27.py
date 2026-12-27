def isValidBracketString(s):
  bool = True
  stack = []
  pairs = {')': '(', ']':'[', '}':'{'}
  for a in s:
    if a in "([{":
      stack.append(a)
    elif a in ")]}":
      if not stack or stack[-1] != pairs[a]:
        bool = False
        break
      stack.pop()
  if bool and not stack:
    return "Valid"
  else:
    return "Invalid"
s = input().strip()
print(isValidBracketString(s))