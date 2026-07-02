def first(arr,target,index=0):
    if len(arr)==0:
        return -1
    if arr[0]==target:
        return index
    return first(arr[1:], target, index+1)
print(first([1,2,3,4,5], 3))