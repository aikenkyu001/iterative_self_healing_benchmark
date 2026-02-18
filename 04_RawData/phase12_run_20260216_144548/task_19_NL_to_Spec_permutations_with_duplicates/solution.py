import json
import copy

def permute_unique(nums: list[int]) -> str:
    results = []
    current_permutation = []
    nums.sort()
    used = [False] * len(nums)

    def backtrack():
        nonlocal current_permutation, used
        if len(current_permutation) == len(nums):
            results.append(copy.deepcopy(current_permutation))
            return

        for i in range(len(nums)):
            if used[i]:
                continue
            if i > 0 and nums[i] == nums[i-1] and not used[i-1]:
                continue
            current_permutation.append(nums[i])
            used[i] = True
            backtrack()
            current_permutation.pop()
            used[i] = False

    backtrack()
    return json.dumps(results)