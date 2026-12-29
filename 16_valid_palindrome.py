def valid_palindrome(s):
    clean=""
    for ch in s:
        if ch.isalnum():
            clean+=ch.lower()
    return clean==clean[::-1]
print(valid_palindrome("A man, a plan, a canal: Panama"))