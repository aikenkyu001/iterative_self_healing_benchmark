import json

def permute_unique(nums):
    """
    Given a collection of numbers that might contain duplicates,
    return all possible unique permutations.
    """
    result = []
    nums.sort() # Sort to handle duplicates easily
    
    def backtrack(current_permutation, remaining_nums):
        if not remaining_nums:
            result.append(current_permutation[:]) # Append a copy
            return
        
        for i in range(len(remaining_nums)):
            # Skip duplicates
            if i > 0 and remaining_nums[i] == remaining_nums[i-1]:
                continue
            
            num = remaining_nums[i]
            
            current_permutation.append(num)
            
            # Create a new list for remaining_nums without the chosen num
            next_remaining_nums = remaining_nums[:i] + remaining_nums[i+1:]
            
            backtrack(current_permutation, next_remaining_nums)
            
            current_permutation.pop() # Backtrack
            
    backtrack([], nums)
    
    # Sort the result for consistent output
    result.sort()
    return json.dumps(result)
