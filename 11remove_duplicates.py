def remove(s):
    result=""
    for ch in s:
        if ch not in result:
            result+=ch
    return result
print(remove("kanhunayak"))