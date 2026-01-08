def remove_dupes(arr):
    if len(arr)==0:
        return arr
    i=0
    for j in range(1,len(arr)):
        if arr[j]!=arr[i]:
            i+=1
            arr[i]=arr[j]
    return arr[:i+1 ]
arr=[1,2,2,3,4,4,4,5,5,6]
print(remove_dupes(arr))