def is_palindrome(s):
    rev=""
    for i in range(len(s)-1,-1,-1):
        rev+=s[i]
    return s==rev
4