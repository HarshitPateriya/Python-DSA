def dup(s):
    if len(s)==0:
        return s
    remaining=dup(s[1:])

    if s[0] in remaining:
        return remaining
    
    return s[0]+dup(s[1:])
print(dup("harshit"))