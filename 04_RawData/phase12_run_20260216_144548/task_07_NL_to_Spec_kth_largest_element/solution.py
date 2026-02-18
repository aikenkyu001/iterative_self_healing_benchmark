def find_kth_largest(nums, k):
    nums.sort(reverse=True)
    return str(nums[k-1]) if 0 <= k - 1 < len(nums) else "None"