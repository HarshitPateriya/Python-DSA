def merge(arr):
    if len(arr)<=1:
        return arr
    mid=len(arr)//2
    left=merge(arr[:mid])
    right=merge(arr[mid:])
    result=[]
    i=0
    j=0
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    while i<len(left):
        result.append(left[i])
        i+=1
    while j<len(right):
        result.append(right[j])
        j+=1
    return result
print(merge([5,4,3,2,1]))    