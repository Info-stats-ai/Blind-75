class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hashmap = {}
        for k,v  in enumerate(nums):
            diff = target - v
            if diff in hashmap:
                return [hashmap[diff], k ]
            hashmap[v] = k
        