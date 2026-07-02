def last(arr,target,index=0):
    if len(arr)==0:
        return -1
    if arr[0]==target:
        remaining=last(arr[1:],target,index+1)
        if remaining==-1:
            return index    
    return last(arr[1:],target,index+1)
print(last([1,2,3,4,3,5], 3))