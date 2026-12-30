def longest_prefix(strs):
    if not strs:
        return ""
    for i in range(len(strs[0])):
        char=strs[0][i]
        for words in strs[1:]:
            if i>=len(words) or words[i]!=char:
                return strs[0][:i]
    return strs[0]
print(longest_prefix(["flower", "flow", "flight"]))
"""Complexity:
- Time: O(S × L) worst case.
- Space: O(1) auxiliary, excluding the returned prefix.
Important: Both approaches have the same worst-case Big-O complexity, but vertical scanning avoids repeatedly checking entire prefixes."""