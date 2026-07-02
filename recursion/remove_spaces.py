def remove(s):
    if len(s) == 0:
        return s

    if s[0] == " ":
        return remove(s[1:])

    return s[0] + remove(s[1:])

print(remove("I love Python"))
