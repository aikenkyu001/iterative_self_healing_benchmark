import json
import heapq
from copy import deepcopy

def permute_unique(nums):
    result = []
    sorted_nums = sorted(nums)
    def backtrack(current_permutation, current_remaining_nums):
        if not current_remaining_nums:
            result.append(deepcopy(current_permutation))
        else:
            prev_num = None
            for i in range(len(current_remaining_nums)):
                num = current_remaining_nums[i]
                if i > 0 and num == prev_num:
                    continue
                current_permutation.append(num)
                next_remaining_nums = current_remaining_nums[:i] + current_remaining_nums[i+1:]
                backtrack(current_permutation, next_remaining_nums)
                current_permutation.pop()
                prev_num = num
    backtrack([], sorted_nums)
    return json.dumps(sorted(result))