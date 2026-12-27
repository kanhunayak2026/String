def reverse(s):
    result=""
    for i in range(len(s)-1,-1,-1):
        result+=s[i]
    return result
print(reverse("kanhu"))
"""- ime: O(n²) in Python because strings are immutable and concatenation creates new strings.
- Space: O(n)."""
