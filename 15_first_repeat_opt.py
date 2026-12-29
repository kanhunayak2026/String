def first_repeat(s):
    seen=set()
    for ch in s:
        if ch in seen:
            return ch
        seen.add(ch)
    return None
print(first_repeat("kanhu"))
"""Complexity:
- Time: O(n) average.
- Space: O(n)."""