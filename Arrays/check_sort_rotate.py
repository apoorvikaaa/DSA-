def check_sort_rotate(arr):
    n=len(arr)
    count=0
    for i in range(n):
        if arr[i]>arr[(i+1)%n]:
            count+=1
    return count<=1
arr1=[3,4,5,1,2]
print(check_sort_rotate(arr1))
arr2=[3,4,5,2,1]
print(check_sort_rotate(arr2))