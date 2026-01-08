def second_largest(arr):
    if len(arr)<2:
        return None
    largest=float('-inf')
    s_largest=float('-inf')
    for num in arr:
        if num>largest:
            s_largest=largest
            largest=num
        elif num<largest and num>s_largest:
            s_largest=num
    return s_largest
arr=[2,6,3,8,5,9]
print(second_largest(arr))