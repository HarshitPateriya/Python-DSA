def sort(arr):
    if len(arr)==0:
        return True
    if len(arr)<=1:
        return True
    if arr[0]>arr[1]:
        return False
    return sort(arr[1:])
print(sort([1,2,3,8,5]))
    
    