def valid_palindrome(s):
    left=0
    right=len(s)-1
    while left<right:
        if not s[left].isalnum():
            left+=1
            continue
        if not s[right].isalnum():
            right-=1
            continue
        if s[left].lower() !=s[right].lower():
            return False
        left+=1
        right-=1
    return True
print(valid_palindrome("mad,=,am"))
"""Complexity:
- Time: O(n).
- Space: O(1).
the most important role play is continue statement"""