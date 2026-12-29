def first_repeat(s):
    for i in range(len(s)):
        for j in range(i+1,len(s)):
            if s[i]==s[j]:
                return s[i]
            
    return None
print(first_repeat("kanhuna"))
"""Complexity:
- Time: O(n²).
- Space: O(1)."""