def move_zeroes(arr):
    pos=0
    for i in range(len(arr)):
        if arr[i]!=0:
            arr[pos]=arr[i]
            pos+=1
    for i in range(pos,len(arr)):
        arr[i]=0
    return arr
arr=[0,2,3,0,4,0,5]
print(move_zeroes(arr))