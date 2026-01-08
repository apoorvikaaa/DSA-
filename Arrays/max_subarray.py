def max_subarray(nums):
    curr_sum=0
    max_sum=float('-inf')
    for num in nums:
        curr_sum+=num[i]
        max_sum=max(max_sum,curr_sum)
        if curr_sum<0:
            curr_sum=0
    return max_sum