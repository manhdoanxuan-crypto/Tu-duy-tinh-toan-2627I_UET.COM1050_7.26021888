from typing import List

def tim(a: List[int], k: int) -> int:
    for i in range(len(a)):
        if a[i] == k:
            return i+1
    return -1
a = list(map(int,input().split()))
k = int(input())
print(tim(a,k))