def first_occurence(arr,target):
    low=0
    high=len(arr)-1
    ans=-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==target:
            ans=mid
            high=mid-1
        elif arr[mid]>target:
            high=mid-1
        else:
            low=mid+1
    return mid
def last_occurence(arr,target):
    low=0
    high=len(arr)-1
    ans=-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==target:
            ans=mid
            low=mid+1
        elif arr[mid]>target:
            high=mid-1
        else:
            low=mid+1
    return mid
def first_last_occurence(arr,target):
    return first_occurence(arr,target),last_occurence(arr,target)
arr=[1,2,2,2,2,2,2,2,3,4,5,6]
print(first_last_occurence(arr,2))