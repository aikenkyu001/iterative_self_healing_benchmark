def find_kth_largest(nums, k):
    nums.sort(reverse=True)
    return nums[k-1]

# Test the function
nums = [3, 2, 1, 5, 6, 4]
k = 2
print(find_kth_largest(nums, k))  # Output: 5