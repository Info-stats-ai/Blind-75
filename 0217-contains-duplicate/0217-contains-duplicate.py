class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        hashset = {}
        for k, n in enumerate(nums):
            if n in hashset:
                return True
            hashset[n] = k
        return False