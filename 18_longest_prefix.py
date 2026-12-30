def longest_prefix(strs):
    first=strs[0]
    for i in range(len(first),0,-1):
        prefix=first[:i]
        found=True
        for words in strs:
            if not words.startswith(prefix):
                found=False
                break
        if found:
            return prefix
    return ""
print(longest_prefix(["flaower", "flaow", "flaight"]))