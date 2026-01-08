def left_rot_by_1(arr):
    if len(arr)==0:
        return arr
    temp=arr[0]
    for i in range(1,len(arr)):
        arr[i-1]=arr[i]
    arr[-1]=temp
    return arr
arr=[2,4,6,8]
print(left_rot_by_1(arr))