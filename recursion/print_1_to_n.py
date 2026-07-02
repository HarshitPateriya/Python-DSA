def counting(n):
    if n==0:
        return
    counting(n-1)
    print(n)

counting(5)

    