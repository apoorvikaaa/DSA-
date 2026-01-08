def min_max(arr):
    if len(arr)==0:
        return None,None
    min_value=arr[0]
    max_value=arr[0]
    for i in range(1,len(arr)):
        if min_value>arr[i]:
            min_value=arr[i]
        if max_value<arr[i]:
            max_value=arr[i]
    return min_value,max_value
arr=[7,12,9,10,11,8]
answer=min_max(arr)
print(answer)