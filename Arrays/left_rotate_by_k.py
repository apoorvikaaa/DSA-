def reverse(arr,start,end):
    while start<end:
        arr[start],arr[end]=arr[end],arr[start]
        start+=1
        end-=1
    return arr
def left_rot_by_k(arr,k):
    n=len(arr)
    if n==0:
        return arr
    k=k%n
    reverse(arr,0,k-1)
    reverse(arr,k,n-1)
    reverse(arr,0,n-1)
    return arr
arr=[2,3,4,5,6,7]
print(left_rot_by_k(arr,2))