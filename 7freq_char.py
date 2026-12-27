def char_freq(s):
    visited=set()
    for ch in s:
        if ch not in visited:
            count=0
            for c in s:
                if c==ch:
                    count+=1
            print(ch,count)
            visited.add(ch)
char_freq("banana")
#time complexity is n@2

