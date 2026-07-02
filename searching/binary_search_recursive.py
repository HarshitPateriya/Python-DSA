def binary(arr,low,high, target):
    if low>high:
        return -1
    mid=(low+high)//2
    if arr[mid]==target:
        return mid
    elif arr[mid]>target:
        return binary(arr,low,mid-1,target)
    else:
        return binary(arr,mid+1,high,target)
    
print(binary([1,2,3,4,5],0,4,3))