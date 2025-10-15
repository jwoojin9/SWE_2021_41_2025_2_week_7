from typing import List

def twoSum(nums: List[int], target: int) -> List[int]:
    num_map = {}
    for index, num in enumerate(nums):
        complement = target - num
        if complement in num_map:
            return [num_map[complement], index]
        num_map[num] = index

# print(twoSum([2, 7, 11, 15], 9))  # Output: [0, 1]